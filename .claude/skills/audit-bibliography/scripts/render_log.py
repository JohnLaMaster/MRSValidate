"""Renders log.md and bibliography-review.md from the current SQLite state.
Called after every batch (and after every apply_decision.py call) so the log
is a real-time record, not a final-only summary."""
from __future__ import annotations

from typing import Any, Dict, List

import db as dbmod


def render_log_md(conn, total_entries: int) -> str:
    records = dbmod.all_records(conn)
    passed = sum(1 for r in records if r["status"] == "PASS")
    auto = sum(1 for r in records if r["status"] == "AUTO_CORRECT")
    ambiguous = sum(1 for r in records if r["status"] == "AMBIGUOUS")
    resolved_by_claude = sum(1 for r in records if r.get("claude_decision"))
    issues = dbmod.all_issues(conn)
    open_issues = [i for i in issues if i["status"] == "OPEN"]

    lines = [
        "# Bibliography Audit Log",
        "",
        f"Last run: {dbmod.now_iso()}",
        "",
        "## Summary",
        "",
        f"- References in .bib: {total_entries}",
        f"- Audited so far: {len(records)}",
        f"- Passed: {passed}",
        f"- Automatically corrected: {auto}",
        f"- Flagged ambiguous: {ambiguous}",
        f"- Resolved by Claude/manual adjudication: {resolved_by_claude}",
        f"- Cross-entry issues (duplicates, etc.): {len(open_issues)}",
        f"- Informational cross-entry notes (series parts, related works): {len(issues) - len(open_issues)}",
        "",
        "## Current progress",
        "",
    ]
    for i, r in enumerate(records, 1):
        lines.append(f"[{i}/{len(records)}] {r['key']} ({r['entry_type']}) — {r['status']}"
                     + (f" [{r['confidence']}]" if r.get("confidence") else ""))

    if issues:
        lines += ["", "## Cross-entry issues", ""]
        for iss in issues:
            lines.append(f"- **{iss['kind']}** ({iss['status']}): {', '.join(iss['keys'])} — {iss['detail']}")

    lines += ["", "## Field-level changes this run", ""]
    for r in records:
        applied = r.get("applied_changes") or {}
        if not applied:
            continue
        lines.append(f"### {r['key']}")
        for field, new_val in applied.items():
            checks = {c["field"]: c for c in (r.get("checks") or [])}
            c = checks.get(field, {})
            old_val = c.get("local")
            lines.append("```diff")
            if old_val:  # None or "" means the field is newly added, not changed
                lines.append(f"- {field} = {{{old_val}}}")
            lines.append(f"+ {field} = {{{new_val}}}")
            lines.append("```")
        lines.append("")

    return "\n".join(lines) + "\n"


def render_review_md(conn) -> str:
    records = [r for r in dbmod.all_records(conn) if r["status"] == "AMBIGUOUS"]
    # INFO issues (separate parts of one multi-part work, related_works
    # groups) are recorded in log.md only -- nothing to review.
    issues = [i for i in dbmod.all_issues(conn) if i["status"] == "OPEN"]
    lines = ["# Bibliography Review — Ambiguous Cases", "", f"Generated: {dbmod.now_iso()}", ""]
    if not records and not issues:
        lines.append("No ambiguous cases or open cross-entry issues. Nothing pending review.")
        return "\n".join(lines) + "\n"

    lines.append(f"{len(records)} entries need review; {len(issues)} cross-entry issues open.")
    lines.append("")
    lines.append(
        "For each item below, follow the authority hierarchy (publisher/DOI record > Crossref > "
        "specialized databases > OpenAlex/Semantic Scholar > general web) before recording a decision "
        "with `python scripts/apply_decision.py <key> --field <field> --value <value> --confidence "
        "<HIGH|MEDIUM|LOW> --source <url-or-description>`. Never invent metadata; if sources conflict, "
        "record the conflict instead of guessing."
    )
    lines.append("")

    for r in records:
        lines.append(f"## {r['key']}")
        lines.append("")
        lines.append(f"- Source of remote metadata: `{r.get('source_provenance')}`")
        decided = {k.split("__", 1)[0] for k in (r.get("claude_decision") or {})}
        for c in r.get("checks") or []:
            if c["status"] != "AMBIGUOUS":
                continue
            if ("title" if c["field"] == "title_case" else c["field"]) in decided:
                continue
            local_display = c.get("local") if c.get("local") else "(missing)"
            remote_display = c.get("remote") if c.get("remote") else "(none found)"
            lines.append(f"- **{c['field']}** ({c.get('confidence')}): local=`{local_display}` vs remote=`{remote_display}`"
                         + (f" — {c['reason']}" if c.get("reason") else ""))
        lines.append("")

    if issues:
        lines.append("## Cross-entry issues")
        lines.append("")
        for iss in issues:
            lines.append(f"- **{iss['kind']}**: {', '.join(iss['keys'])} — {iss['detail']}")
        lines.append("")

    return "\n".join(lines) + "\n"
