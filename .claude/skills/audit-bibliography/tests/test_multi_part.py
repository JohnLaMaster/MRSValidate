"""Multi-part works: part-designator parsing, the combined-entry check, and
series-aware near-duplicate detection (including related_works groups)."""
from __future__ import annotations

import pytest

import audit_bib
import compare
import db as dbmod
import normalize
import parse_bib

THEIL_BASE = "A Rank-Invariant Method of Linear and Polynomial Regression Analysis"


def _entry(key, title, author="Theil, Henri", **fields):
    return parse_bib.Entry(key=key, entry_type="article",
                           fields={"author": author, "title": title, "year": "1950", **fields})


def _issues(conn):
    return [(i["kind"], i["keys"], i["status"]) for i in dbmod.all_issues(conn)]


@pytest.mark.parametrize("title, base, parts", [
    (f"{THEIL_BASE}. {{II}}", THEIL_BASE, ["II"]),
    (f"{THEIL_BASE}, {{I}}, {{II}}, {{III}}", THEIL_BASE, ["I", "II", "III"]),
    ("Spectral Fitting, Part 3", "Spectral Fitting", ["3"]),
    ("Spectral Fitting: Pt. 2", "Spectral Fitting", ["2"]),
    ("Spectral Fitting I and II", "Spectral Fitting", ["I", "II"]),
])
def test_split_part_designator_finds_parts(title, base, parts):
    assert normalize.split_part_designator(title) == (base, parts)


@pytest.mark.parametrize("title", [
    "Theory of Rank Tests",
    "Deep Learning for MRS in 2019",   # a year is not a part number
    "Imaging at 7 T",
    "Type I and II Errors in Spectroscopy",  # designators mid-title
    "Methods for a MIX",
])
def test_split_part_designator_ignores_ordinary_titles(title):
    assert normalize.split_part_designator(title) == (title, [])


def _parts_check(fields):
    result = compare.compare_entry(fields, None, "none", [], {"title_case": {"enabled": False}})
    return [c for c in result["checks"] if c["field"] == "parts"]


def test_combined_entry_flagged_from_page_ranges():
    checks = _parts_check({"title": THEIL_BASE, "pages": "386--392, 521--525, 1397--1412"})
    assert len(checks) == 1
    assert checks[0]["status"] == "AMBIGUOUS" and checks[0]["confidence"] == "LOW"
    assert "3 separate ranges" in checks[0]["reason"]


def test_combined_entry_flagged_from_title_parts():
    checks = _parts_check({"title": f"{THEIL_BASE}, {{I}}, {{II}}, {{III}}", "pages": "386--392"})
    assert len(checks) == 1
    assert "title lists parts I, II, III" in checks[0]["reason"]


def test_single_part_entry_not_flagged():
    assert _parts_check({"title": f"{THEIL_BASE}. {{II}}", "pages": "521--525"}) == []


def test_separate_parts_are_informational_not_duplicates(memory_db):
    entries = [_entry("Theil1950", f"{THEIL_BASE}. {{I}}"),
               _entry("Theil1950b", f"{THEIL_BASE}. {{II}}"),
               _entry("Theil1950c", f"{THEIL_BASE}. {{III}}")]
    audit_bib.detect_duplicates(memory_db, entries, {})
    issues = _issues(memory_db)
    assert len(issues) == 3
    assert all(kind == "series_parts" and status == "INFO" for kind, _, status in issues)


def test_combined_entry_next_to_its_own_part_is_still_a_duplicate(memory_db):
    entries = [_entry("Theil1950", f"{THEIL_BASE}, {{I}}, {{II}}, {{III}}"),
               _entry("Theil1950b", f"{THEIL_BASE}. {{II}}")]
    audit_bib.detect_duplicates(memory_db, entries, {})
    (issue,) = dbmod.all_issues(memory_db)
    assert issue["kind"] == "duplicate_title" and issue["status"] == "OPEN"
    assert "part II is cited twice" in issue["detail"]


def test_parts_by_different_first_authors_stay_open(memory_db):
    entries = [_entry("A", f"{THEIL_BASE}. {{I}}"),
               _entry("B", f"{THEIL_BASE}. {{II}}", author="Sen, Pranab K.")]
    audit_bib.detect_duplicates(memory_db, entries, {})
    assert _issues(memory_db) == [("duplicate_title", ["A", "B"], "OPEN")]


def test_genuine_duplicate_title_still_open(memory_db):
    entries = [_entry("A", "Better Bootstrap Confidence Intervals"),
               _entry("B", "Better bootstrap confidence intervals")]
    audit_bib.detect_duplicates(memory_db, entries, {})
    assert _issues(memory_db) == [("duplicate_title", ["A", "B"], "OPEN")]


def test_related_works_group_downgrades_to_info(memory_db):
    entries = [_entry("A", "Better Bootstrap Confidence Intervals"),
               _entry("B", "Better bootstrap confidence intervals"),
               _entry("C", "Better Bootstrap Confidence Intervals!")]
    audit_bib.detect_duplicates(memory_db, entries, {}, related_works=[["A", "B"]])
    issues = _issues(memory_db)
    assert ("related_works", ["A", "B"], "INFO") in issues
    assert ("duplicate_title", ["A", "C"], "OPEN") in issues
    assert ("duplicate_title", ["B", "C"], "OPEN") in issues


def test_related_works_never_hides_duplicate_doi(memory_db):
    entries = [_entry("A", "Some Title", doi="10.1000/x"), _entry("B", "Another Title", doi="10.1000/X")]
    audit_bib.detect_duplicates(memory_db, entries, {}, related_works=[["A", "B"]])
    assert _issues(memory_db) == [("duplicate_doi", ["A", "B"], "OPEN")]
