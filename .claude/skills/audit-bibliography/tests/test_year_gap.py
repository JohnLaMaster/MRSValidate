"""Title-search matches far from the local year (reprints, later editions)
must not be used as the remote record."""
from __future__ import annotations

import audit_bib
import parse_bib
from conftest import FakeClient, crossref_record

TITLE = "A Rank-Invariant Method of Linear and Polynomial Regression Analysis"
REPRINT = crossref_record(doi="10.1007/978-94-011-2546-8_20", title=TITLE, year=1992,
                          container_title="Advanced Studies in Theoretical and Applied Econometrics",
                          pages="345-381", publisher="Springer Netherlands")
ORIGINAL = crossref_record(doi="10.9999/original", title=TITLE, year=1950, pages="386-392")


def _entry(year="1950", **fields):
    return parse_bib.Entry(key="Theil1950", entry_type="article",
                           fields={"author": "Theil, Henri", "title": TITLE, "year": year, **fields})


def test_reprint_rejected_with_explanation():
    remote, provenance = audit_bib.pick_best_candidate([REPRINT], _entry(), 0.9, max_year_gap=2)
    assert provenance == "none"
    assert remote["error"].startswith("year_gap:")
    assert "1992" in remote["error"] and "10.1007/978-94-011-2546-8_20" in remote["error"]


def test_later_candidate_within_gap_is_used():
    remote, provenance = audit_bib.pick_best_candidate([REPRINT, ORIGINAL], _entry(), 0.9, max_year_gap=2)
    assert (remote, provenance) == (ORIGINAL, "crossref:query")


def test_small_gap_accepted():
    # Online-first vs print year commonly differs by one.
    remote, provenance = audit_bib.pick_best_candidate([ORIGINAL], _entry(year="1951"), 0.9, max_year_gap=2)
    assert provenance == "crossref:query"


def test_gap_check_can_be_disabled():
    remote, provenance = audit_bib.pick_best_candidate([REPRINT], _entry(), 0.9, max_year_gap=None)
    assert (remote, provenance) == (REPRINT, "crossref:query")


def test_missing_local_year_does_not_reject():
    entry = parse_bib.Entry(key="X", entry_type="article", fields={"title": TITLE})
    assert audit_bib.pick_best_candidate([REPRINT], entry, 0.9, max_year_gap=2)[1] == "crossref:query"


def _audit(entry, client, cached=None, config=None):
    config = config or {"title_case": {"enabled": False}, "matching": {"max_year_gap": 2}}
    return audit_bib.audit_entry(entry, client, [], set(), {}, config, cached=cached)


def test_fresh_search_reprint_becomes_lookup_flag_only():
    client = FakeClient(search={"Rank-Invariant": [REPRINT]})
    remote, provenance, result = _audit(_entry(), client)
    fields = {c["field"] for c in result["checks"]}
    assert provenance == "none"
    assert "lookup" in fields
    assert not fields & {"doi", "year", "journal", "pages", "publisher"}
    assert result["status"] == "AMBIGUOUS" and result["confidence"] == "LOW"


def test_cached_reprint_match_is_rejudged_without_network():
    entry = _entry()
    cached = {"source_hash": entry.source_hash(), "source_provenance": "crossref:query", "metadata": REPRINT}
    client = FakeClient()
    remote, provenance, result = _audit(entry, client, cached=cached)
    assert client.calls == []
    assert provenance == "none" and remote["error"].startswith("year_gap:")


def test_doi_resolved_record_is_never_year_gated():
    # A DOI the author cited is authoritative even if its year differs.
    entry = _entry(doi="10.1007/978-94-011-2546-8_20")
    client = FakeClient(by_doi={"10.1007/978-94-011-2546-8_20": REPRINT})
    remote, provenance, result = _audit(entry, client)
    assert provenance == "crossref:doi" and remote is REPRINT
