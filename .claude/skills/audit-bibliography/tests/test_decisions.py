"""Recorded decisions must survive re-scans: all of them on a full scan of
unchanged entries, and rejections (with an unchanged remote) after an edit."""
from __future__ import annotations

import sys

import pytest

import apply_decision
import audit_bib
import db as dbmod
import parse_bib
import render_log
from conftest import FakeClient, crossref_record

LINNET_TITLE = "Evaluation of regression procedures for methods comparison studies"
THEIL_TITLE = "A Rank-Invariant Method of Linear and Polynomial Regression Analysis. {I}"

BIB = f"""@article{{Linnet1993,
  author  = {{Linnet, Kristian}},
  title   = {{{LINNET_TITLE}}},
  journal = {{Clinical Chemistry}},
  volume  = {{39}}, number = {{3}}, pages = {{424--432}}, year = {{1993}}
}}
@article{{Theil1950,
  author  = {{Theil, Henri}},
  title   = {{{THEIL_TITLE}}},
  journal = {{Proceedings of the Royal Netherlands Academy of Sciences, Series A}},
  volume  = {{53}}, pages = {{386--392}}, year = {{1950}}
}}
"""

LINNET = crossref_record(doi="10.1093/clinchem/39.3.424", title=LINNET_TITLE, authors=["K Linnet"], year=1993,
                         container_title="Clinical Chemistry", volume="39", issue="3", pages="424-432",
                         publisher="Oxford University Press (OUP)")
THEIL_REPRINT = crossref_record(doi="10.1007/978-94-011-2546-8_20",
                                title="A Rank-Invariant Method of Linear and Polynomial Regression Analysis",
                                authors=["Henri Theil"], year=1992, pages="345-381")


# --- unit: carry_over_decision / resolved_status ---------------------------

def _check(field, remote, status="AMBIGUOUS"):
    return {"field": field, "status": status, "local": "x", "remote": remote, "confidence": "MEDIUM"}


def test_unchanged_entry_keeps_every_decision():
    decision = {"doi": "10.1/x", "doi__confidence": "HIGH", "year__rejected": True, "year__confidence": "HIGH"}
    cached = {"source_hash": "h1", "claude_decision": decision, "checks": []}
    assert audit_bib.carry_over_decision(cached, "h1", []) == decision


def test_edited_entry_keeps_rejection_with_same_remote_only():
    decision = {
        "year__rejected": True, "year__confidence": "HIGH", "year__note": "reprint",
        "pages__rejected": True, "pages__confidence": "HIGH",
        "doi": "10.1/x", "doi__confidence": "HIGH",
    }
    cached = {"source_hash": "old", "claude_decision": decision,
              "checks": [_check("year", "1992"), _check("pages", "345-381"), _check("doi", "10.1/x")]}
    new_checks = [_check("year", "1992"), _check("pages", "1-10"), _check("doi", "10.1/x")]
    kept = audit_bib.carry_over_decision(cached, "new", new_checks)
    assert kept == {"year__rejected": True, "year__confidence": "HIGH", "year__note": "reprint"}


def test_no_cached_decision_gives_empty():
    assert audit_bib.carry_over_decision(None, "h", []) == {}
    assert audit_bib.carry_over_decision({"source_hash": "h", "claude_decision": None}, "h", []) == {}


def test_resolved_status():
    checks = [_check("doi", "10.1/x"), _check("title_case", "T", status="AUTO_CORRECT"), _check("year", "1992")]
    assert audit_bib.resolved_status(checks, {}, {"doi": "10.1/x"}) == "AMBIGUOUS"
    decision = {"doi": "10.1/x", "year__rejected": True}
    assert audit_bib.resolved_status(checks, {"doi": "x"}, decision) == "AUTO_CORRECT"
    assert audit_bib.resolved_status(checks, {}, decision) == "PASS"


def test_decision_values_skip_rejections_and_low_confidence():
    decision = {"doi": "10.1/a_b", "doi__confidence": "HIGH",
                "title": "Guess", "title__confidence": "LOW",
                "year__rejected": True, "year__confidence": "HIGH"}
    assert audit_bib.decision_values(decision) == {"doi": r"10.1/a\_b"}


# --- integration: audit -> decide -> re-audit ------------------------------

@pytest.fixture
def workspace(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "refs.bib").write_text(BIB)
    client = FakeClient(search={"Evaluation of regression": [LINNET], "Rank-Invariant": [THEIL_REPRINT]})
    monkeypatch.setattr(audit_bib.crossref, "CrossrefClient", lambda **kwargs: client)
    return tmp_path


def _run(monkeypatch, module, *args):
    monkeypatch.setattr(sys, "argv", [module.__name__, *args])
    module.main()


def _record(key):
    return dbmod.get(dbmod.connect(dbmod.db_path_for(".bib-audit", "refs.bib")), key)


def _decide(monkeypatch):
    common = ["--confidence", "HIGH", "--source", "test", "--bib", "refs.bib"]
    _run(monkeypatch, apply_decision, "Linnet1993", "--field", "doi", "--value", "10.1093/clinchem/39.3.424", *common)
    _run(monkeypatch, apply_decision, "Linnet1993", "--field", "publisher", "--value", "Oxford University Press", *common)
    _run(monkeypatch, apply_decision, "Theil1950", "--field", "lookup", "--reject", *common)


def test_full_rescan_keeps_decisions(workspace, monkeypatch):
    _run(monkeypatch, audit_bib, "refs.bib")
    assert _record("Linnet1993")["status"] == "AMBIGUOUS"
    assert _record("Theil1950")["checks"][-1]["remote"].startswith("year_gap:")
    _decide(monkeypatch)

    _run(monkeypatch, audit_bib, "refs.bib")

    assert _record("Linnet1993")["status"] == "AUTO_CORRECT"
    assert _record("Theil1950")["status"] == "PASS"
    corrected = (workspace / "refs.corrected.bib").read_text()
    assert "doi = {10.1093/clinchem/39.3.424}" in corrected
    assert "publisher = {Oxford University Press}" in corrected
    assert "Nothing pending review" in (workspace / "bibliography-review.md").read_text()


def test_prune_on_full_scan_keeps_decisions(workspace, monkeypatch):
    _run(monkeypatch, audit_bib, "refs.bib")
    _decide(monkeypatch)
    _run(monkeypatch, audit_bib, "refs.bib", "--prune")
    assert "doi = {10.1093/clinchem/39.3.424}" in (workspace / "refs.corrected.bib").read_text()


def test_edit_keeps_rejection_but_drops_accepted_value(workspace, monkeypatch):
    _run(monkeypatch, audit_bib, "refs.bib")
    _decide(monkeypatch)

    edited = BIB.replace("volume  = {53}", "volume  = {53}, note = {Series A}") \
                .replace("{Clinical Chemistry}", "{Clin. Chem.}")
    (workspace / "refs.bib").write_text(edited)
    _run(monkeypatch, audit_bib, "refs.bib", "--changed")

    theil = _record("Theil1950")
    assert theil["status"] == "PASS" and theil["claude_decision"]["lookup__rejected"] is True
    linnet = _record("Linnet1993")
    assert linnet["status"] == "AMBIGUOUS" and linnet["claude_decision"] == {}
    assert "clinchem" not in (workspace / "refs.corrected.bib").read_text()


# --- reports / output format ----------------------------------------------

def test_review_lists_only_open_issues(memory_db):
    dbmod.add_issue(memory_db, "series_parts", ["A", "B"], "separate parts", status="INFO")
    review = render_log.render_review_md(memory_db)
    assert "Nothing pending review" in review and "series_parts" not in review
    log = render_log.render_log_md(memory_db, 2)
    assert "- Cross-entry issues (duplicates, etc.): 0" in log
    assert "- Informational cross-entry notes (series parts, related works): 1" in log
    assert "series_parts" in log

    dbmod.add_issue(memory_db, "duplicate_title", ["C", "D"], "Titles 0.99 similar")
    review = render_log.render_review_md(memory_db)
    assert "0 entries need review; 1 cross-entry issues open." in review
    assert "duplicate_title" in review and "series_parts" not in review


def test_review_hides_already_decided_checks(memory_db):
    checks = [_check("lookup", "year_gap: ..."), _check("parts", None)]
    dbmod.upsert(memory_db, "Theil1950", "article", "h", None, "none", checks, "AMBIGUOUS", "LOW", {}, {},
                 {"lookup__rejected": True, "lookup__confidence": "HIGH"})
    review = render_log.render_review_md(memory_db)
    assert "**parts**" in review and "**lookup**" not in review


def test_corrected_bib_has_no_blank_lines_between_entries():
    entries = parse_bib.parse_string(BIB)
    text = parse_bib.entries_to_bibtex(entries)
    assert "\n\n" not in text
    assert "}\n@article{Theil1950," in text
