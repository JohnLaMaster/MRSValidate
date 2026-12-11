"""SQLite audit cache. One row per citation key; unchanged source_hash means
the entry is skipped on --changed runs instead of re-querying Crossref."""
from __future__ import annotations

import json
import os
import sqlite3
from contextlib import closing
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional


def db_path_for(state_dir: str, bib_path: str) -> str:
    """Each source .bib gets its OWN cache file within the shared state-dir --
    config (protected_terms.yaml, venues.yaml, ...) is still shared/reused
    across every .bib in a project, but the per-entry cache never is. Two
    different .bib files (e.g. a subset file alongside the real dissertation
    file) must never be able to prune or overwrite each other's records just
    because they happened to share one audit.sqlite.
    """
    stem = os.path.splitext(os.path.basename(bib_path))[0]
    return os.path.join(state_dir, f"audit-{stem}.sqlite")

SCHEMA = """
CREATE TABLE IF NOT EXISTS citations (
    key TEXT PRIMARY KEY,
    entry_type TEXT,
    source_hash TEXT,
    last_audit_ts TEXT,
    metadata_json TEXT,
    source_provenance TEXT,
    checks_json TEXT,
    status TEXT,
    confidence TEXT,
    proposed_changes_json TEXT,
    applied_changes_json TEXT,
    claude_decision_json TEXT
);

CREATE TABLE IF NOT EXISTS issues (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    kind TEXT,
    keys_json TEXT,
    detail TEXT,
    status TEXT,
    created_ts TEXT
);
"""


def connect(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    with closing(conn.cursor()) as cur:
        cur.executescript(SCHEMA)
    conn.commit()
    return conn


def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def get(conn: sqlite3.Connection, key: str) -> Optional[Dict[str, Any]]:
    row = conn.execute("SELECT * FROM citations WHERE key = ?", (key,)).fetchone()
    if row is None:
        return None
    d = dict(row)
    for f in ("metadata_json", "checks_json", "proposed_changes_json", "applied_changes_json", "claude_decision_json"):
        d[f[: -len("_json")]] = json.loads(d.pop(f) or "null")
    return d


def upsert(
    conn: sqlite3.Connection,
    key: str,
    entry_type: str,
    source_hash: str,
    metadata: Optional[Dict[str, Any]],
    source_provenance: Optional[str],
    checks: List[Dict[str, Any]],
    status: str,
    confidence: str,
    proposed_changes: Dict[str, Any],
    applied_changes: Dict[str, Any],
    claude_decision: Optional[Dict[str, Any]] = None,
) -> None:
    existing = get(conn, key)
    if claude_decision is None and existing:
        claude_decision = existing.get("claude_decision")
    conn.execute(
        """
        INSERT INTO citations (
            key, entry_type, source_hash, last_audit_ts, metadata_json,
            source_provenance, checks_json, status, confidence,
            proposed_changes_json, applied_changes_json, claude_decision_json
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(key) DO UPDATE SET
            entry_type=excluded.entry_type,
            source_hash=excluded.source_hash,
            last_audit_ts=excluded.last_audit_ts,
            metadata_json=excluded.metadata_json,
            source_provenance=excluded.source_provenance,
            checks_json=excluded.checks_json,
            status=excluded.status,
            confidence=excluded.confidence,
            proposed_changes_json=excluded.proposed_changes_json,
            applied_changes_json=excluded.applied_changes_json,
            claude_decision_json=excluded.claude_decision_json
        """,
        (
            key,
            entry_type,
            source_hash,
            now_iso(),
            json.dumps(metadata),
            source_provenance,
            json.dumps(checks),
            status,
            confidence,
            json.dumps(proposed_changes),
            json.dumps(applied_changes),
            json.dumps(claude_decision),
        ),
    )
    conn.commit()


def prune_missing(conn: sqlite3.Connection, valid_keys: List[str]) -> List[str]:
    """Deletes cached records for citation keys no longer in the source .bib
    (entries removed/renamed since the last full scan). Only call this from
    a FULL scan -- valid_keys must be the complete current key set, not a
    partial one (--changed/--review), or it will delete live records that
    simply weren't part of this run's subset. Returns the deleted keys.
    """
    existing = {r["key"] for r in conn.execute("SELECT key FROM citations").fetchall()}
    stale = sorted(existing - set(valid_keys))
    if stale:
        conn.executemany("DELETE FROM citations WHERE key = ?", [(k,) for k in stale])
        conn.commit()
    return stale


def all_records(conn: sqlite3.Connection) -> List[Dict[str, Any]]:
    keys = [r["key"] for r in conn.execute("SELECT key FROM citations").fetchall()]
    return [get(conn, k) for k in keys]


def by_status(conn: sqlite3.Connection, status: str) -> List[Dict[str, Any]]:
    keys = [r["key"] for r in conn.execute("SELECT key FROM citations WHERE status = ?", (status,)).fetchall()]
    return [get(conn, k) for k in keys]


def clear_issues(conn: sqlite3.Connection) -> None:
    conn.execute("DELETE FROM issues")
    conn.commit()


def add_issue(conn: sqlite3.Connection, kind: str, keys: List[str], detail: str, status: str = "OPEN") -> None:
    conn.execute(
        "INSERT INTO issues (kind, keys_json, detail, status, created_ts) VALUES (?, ?, ?, ?, ?)",
        (kind, json.dumps(keys), detail, status, now_iso()),
    )
    conn.commit()


def all_issues(conn: sqlite3.Connection) -> List[Dict[str, Any]]:
    rows = conn.execute("SELECT * FROM issues ORDER BY id").fetchall()
    out = []
    for r in rows:
        d = dict(r)
        d["keys"] = json.loads(d.pop("keys_json"))
        out.append(d)
    return out
