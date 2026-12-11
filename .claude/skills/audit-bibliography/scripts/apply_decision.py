#!/usr/bin/env python3
"""Record an adjudication decision for one AMBIGUOUS citation and
immediately regenerate corrected.bib / log.md / bibliography-review.md.

This is the "Claude adjudication" step from the architecture diagram: the
deterministic pipeline (audit_bib.py) cannot decide these on its own, so the
invoking Claude Code agent looks up the source itself (Crossref/OpenAlex/
publisher page via WebFetch, or WebSearch as a last resort per the authority
hierarchy) and then calls this script to record the decision.

Example (accepting a correction):
    python apply_decision.py Smith2023 --field author \\
        --value "Smith, John A. and Lee, Grace" \\
        --confidence HIGH --source "https://doi.org/10.xxxx/yyyy" \\
        --note "Crossref record lists a second author omitted locally"

Example (rejecting a flagged discrepancy -- local value is correct, the
remote candidate was a wrong match; no --value needed):
    python apply_decision.py Abragam1983 --field doi --reject \\
        --confidence HIGH --source "https://global.oup.com/academic/product/principles-of-nuclear-magnetism-9780198520146" \\
        --note "Crossref match was an unrelated 1961 Nuclear Physics journal article, not this book"
"""
from __future__ import annotations

import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import yaml

import audit_bib
import db as dbmod
import normalize
import parse_bib
import render_log


def main() -> None:
    ap = argparse.ArgumentParser(description="Record a Claude/human adjudication decision for one citation.")
    ap.add_argument("key", help="Citation key")
    ap.add_argument("--field", required=True, help="Field name being decided (e.g. author, title, doi, year)")
    ap.add_argument(
        "--value", default=None,
        help="The correct value, in plain natural spelling (e.g. \"Starcukova\" with a real "
             "unicode diacritic character, \"AT&T\"). It's auto-converted to proper BibTeX/LaTeX "
             "source (diacritics -> {\\v{c}}-style commands, & and _ backslash-escaped) before "
             "being written to corrected.bib -- don't hand-construct the TeX escaping yourself. "
             "Required unless --reject is given.",
    )
    ap.add_argument(
        "--reject", action="store_true",
        help="Record that this flagged discrepancy was reviewed and rejected: the local value is "
             "correct as-is (e.g. the remote candidate was a wrong match, as with a bibliographic "
             "search false positive). No value is written to corrected.bib; --value is not used.",
    )
    ap.add_argument("--confidence", required=True, choices=["HIGH", "MEDIUM", "LOW"])
    ap.add_argument("--source", required=True, help="Evidence: URL or description of where this was verified")
    ap.add_argument("--note", default="", help="Optional free-text reasoning")
    ap.add_argument("--bib", required=True, help="Path to the source .bib (needed to regenerate corrected.bib)")
    ap.add_argument("--state-dir", default=".bib-audit")
    ap.add_argument("--log-out", default="log.md")
    ap.add_argument("--review-out", default="bibliography-review.md")
    args = ap.parse_args()
    if args.reject and args.value is not None:
        ap.error("--value and --reject are mutually exclusive")
    if not args.reject and args.value is None:
        ap.error("--value is required unless --reject is given")

    conn = dbmod.connect(dbmod.db_path_for(args.state_dir, args.bib))
    rec = dbmod.get(conn, args.key)
    if rec is None:
        print(f"No audit record for key '{args.key}'. Run audit_bib.py first.", file=sys.stderr)
        sys.exit(1)

    decision = dict(rec.get("claude_decision") or {})
    applied = dict(rec.get("applied_changes") or {})
    if args.reject:
        decision[f"{args.field}__rejected"] = True
        decision[f"{args.field}__source"] = args.source
        decision[f"{args.field}__confidence"] = args.confidence
        if args.note:
            decision[f"{args.field}__note"] = args.note
        # Deliberately does not touch `applied` -- rejecting means "the local
        # value is correct as written," not "write something new."
    else:
        decision[args.field] = args.value
        decision[f"{args.field}__source"] = args.source
        decision[f"{args.field}__confidence"] = args.confidence
        if args.note:
            decision[f"{args.field}__note"] = args.note
        if audit_bib.CONFIDENCE_ORDER[args.confidence] >= audit_bib.CONFIDENCE_ORDER["MEDIUM"]:
            applied[args.field] = normalize.unicode_to_tex(args.value)

    # `decision` was already updated above with this call's field, and was
    # loaded (at the top of main()) from the record's accumulated
    # claude_decision -- so this naturally includes every field decided in
    # ANY previous apply_decision.py call for this key, not just this one.
    # Using only `args.field` here was a bug: resolving a 7-field entry one
    # field at a time never actually cleared AMBIGUOUS, since each call only
    # "forgot" about itself.
    new_status = audit_bib.resolved_status(rec.get("checks") or [], applied, decision)

    dbmod.upsert(
        conn, rec["key"], rec["entry_type"], rec["source_hash"], rec["metadata"],
        rec["source_provenance"], rec["checks"], new_status, rec["confidence"],
        rec["proposed_changes"], applied, decision,
    )

    entries = parse_bib.parse_file(args.bib)
    corrected_entries = audit_bib.build_corrected_entries(entries, conn)

    # A decided title/DOI can change the cross-entry picture (e.g. a combined
    # multi-part entry narrowed to one part), so refresh it like audit_bib.py.
    config = audit_bib.load_yaml(os.path.join(args.state_dir, "config.yaml"))
    overrides_file = audit_bib.load_yaml(os.path.join(args.state_dir, "overrides.yaml"))
    dbmod.clear_issues(conn)
    audit_bib.detect_duplicates(conn, corrected_entries, config, overrides_file.get("related_works"))
    corrected_out = os.path.splitext(args.bib)[0] + ".corrected.bib"
    with open(corrected_out, "w") as f:
        f.write(parse_bib.entries_to_bibtex(corrected_entries))

    with open(args.log_out, "w") as f:
        f.write(render_log.render_log_md(conn, len(entries)))
    with open(args.review_out, "w") as f:
        f.write(render_log.render_review_md(conn))

    if args.reject:
        outcome = f"REJECTED (local value kept as-is, confidence={args.confidence})"
    else:
        outcome = f"= {args.value!r} (confidence={args.confidence})"
    print(f"Recorded decision for {args.key}.{args.field} {outcome}. "
          f"Status now {new_status}. corrected.bib, log.md, and {args.review_out} regenerated.")


if __name__ == "__main__":
    main()
