"""Minimal Crossref client. First in the authority hierarchy after the
publisher/DOI registration record itself -- Crossref *is* that registration
metadata for the vast majority of DOIs, so it's queried first and cached
aggressively (see db.py) so a re-run never re-hits the API for an entry
whose source text hasn't changed.
"""
from __future__ import annotations

import html
import re
import time
from typing import Any, Dict, List, Optional

import requests

_TAG_RE = re.compile(r"<[^>]+>")


def _strip_html(s: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(_TAG_RE.sub("", s))).strip()

API_BASE = "https://api.crossref.org"


class CrossrefClient:
    def __init__(self, mailto: Optional[str] = None, timeout: float = 15.0, delay: float = 1.0):
        self.timeout = timeout
        self.delay = delay
        ua = "MRSValidate-BibAudit/0.1 (https://github.com/; mailto:{})".format(
            mailto or "no-reply@example.com"
        )
        self.session = requests.Session()
        self.session.headers["User-Agent"] = ua
        self._last_call = 0.0

    def _throttle(self) -> None:
        elapsed = time.time() - self._last_call
        if elapsed < self.delay:
            time.sleep(self.delay - elapsed)
        self._last_call = time.time()

    def by_doi(self, doi: str) -> Optional[Dict[str, Any]]:
        self._throttle()
        url = f"{API_BASE}/works/{doi}"
        try:
            resp = self.session.get(url, timeout=self.timeout)
        except requests.RequestException as exc:
            return {"error": f"request_failed: {exc}"}
        if resp.status_code == 404:
            return None
        if resp.status_code != 200:
            return {"error": f"http_{resp.status_code}"}
        message = resp.json().get("message", {})
        return _normalize_message(message)

    def search_bibliographic(self, query: str, rows: int = 3) -> List[Dict[str, Any]]:
        self._throttle()
        url = f"{API_BASE}/works"
        try:
            resp = self.session.get(
                url, params={"query.bibliographic": query, "rows": rows}, timeout=self.timeout
            )
        except requests.RequestException as exc:
            return [{"error": f"request_failed: {exc}"}]
        if resp.status_code != 200:
            return [{"error": f"http_{resp.status_code}"}]
        items = resp.json().get("message", {}).get("items", [])
        return [_normalize_message(m) for m in items]


def _normalize_message(m: Dict[str, Any]) -> Dict[str, Any]:
    title_list = m.get("title") or [""]
    container = m.get("container-title") or [""]
    authors = []
    for a in m.get("author", []) or []:
        given = a.get("given", "")
        family = a.get("family", "")
        name = _strip_html(f"{given} {family}".strip())
        if name:
            authors.append(name)
    year = None
    for date_field in ("published-print", "published-online", "issued", "created"):
        parts = (m.get(date_field) or {}).get("date-parts")
        if parts and parts[0]:
            year = parts[0][0]
            break
    return {
        "doi": (m.get("DOI") or "").lower() or None,
        "title": _strip_html(title_list[0]) if title_list and title_list[0] else "",
        "authors": authors,
        "year": year,
        "container_title": _strip_html(container[0]) if container and container[0] else "",
        "volume": m.get("volume"),
        "issue": m.get("issue"),
        "pages": m.get("page"),
        "publisher": _strip_html(m["publisher"]) if m.get("publisher") else None,
        "type": m.get("type"),
        "url": m.get("URL"),
        "score": m.get("score"),
        "is_retracted": (m.get("update-to") or None) is not None
        and any(u.get("type") == "retraction" for u in m.get("update-to", [])),
    }
