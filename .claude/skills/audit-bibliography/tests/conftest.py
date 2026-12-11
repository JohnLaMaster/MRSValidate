"""Shared fixtures for the audit-bibliography skill tests. No network: every
test that needs Crossref gets a FakeClient with canned records."""
from __future__ import annotations

import os
import sys
from typing import Any, Dict, List, Optional

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))


def crossref_record(**fields: Any) -> Dict[str, Any]:
    """A record shaped like crossref._normalize_message output."""
    record = {
        "doi": None, "title": "", "authors": [], "year": None, "container_title": "",
        "volume": None, "issue": None, "pages": None, "publisher": None, "type": "journal-article",
        "url": None, "score": None, "is_retracted": False,
    }
    record.update(fields)
    return record


class FakeClient:
    def __init__(self, by_doi: Optional[Dict[str, Dict[str, Any]]] = None,
                 search: Optional[Dict[str, List[Dict[str, Any]]]] = None):
        self.by_doi_records = by_doi or {}
        self.search_results = search or {}
        self.calls: List[str] = []

    def by_doi(self, doi: str) -> Optional[Dict[str, Any]]:
        self.calls.append(f"doi:{doi}")
        return self.by_doi_records.get(doi)

    def search_bibliographic(self, query: str, rows: int = 3) -> List[Dict[str, Any]]:
        self.calls.append(f"search:{query}")
        for needle, results in self.search_results.items():
            if needle.lower() in query.lower():
                return results
        return []


@pytest.fixture
def memory_db():
    import db as dbmod
    conn = dbmod.connect(":memory:")
    yield conn
    conn.close()
