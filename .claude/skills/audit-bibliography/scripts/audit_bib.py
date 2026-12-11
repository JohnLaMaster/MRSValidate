#!/usr/bin/env python3
"""Main entry point for the bibliography audit skill.

    python audit_bib.py dissertation.bib                # full audit
    python audit_bib.py dissertation.bib --changed       # only new/modified entries
    python audit_bib.py dissertation.bib --review        # only re-check AMBIGUOUS entries
    python audit_bib.py dissertation.bib --dry-run       # report only, no file writes
    python audit_bib.py dissertation.bib --apply         # promote reviewed decisions into corrected.bib

See SKILL.md for the full pipeline description and the adjudication workflow
for AMBIGUOUS entries (that part is done by the invoking Claude Code agent,
not by this script -- this script only does the deterministic pass).
"""
from __future__ import annotations

import argparse
import os
import re
import sys
from collections import OrderedDict
from typing import Any, Dict, List, Optional, Tuple

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import yaml

import compare
import crossref
import db as dbmod
import normalize
import parse_bib
import render_log

CONFIDENCE_ORDER = {"LOW": 0, "MEDIUM": 1, "HIGH": 2}

DEFAULT_CONFIG = {
    "crossref": {"mailto": "REPLACE_ME@example.com", "request_delay_seconds": 1.0, "timeout_seconds": 15},
    "confidence": {"auto_apply_threshold": "HIGH", "apply_flag_threshold": "MEDIUM"},
    "title_case": {"enabled": True},
    "similarity": {
        "title_pass_ratio": 0.97,
        "title_fuzzy_ratio": 0.85,
        "duplicate_title_ratio": 0.95,
        "query_match_ratio": 0.90,
    },
    # A title-search match more than this many years from the local year is
    # treated as a reprint/later edition, not the cited work. Set to null to
    # disable.
    "matching": {"max_year_gap": 2},
}

DEFAULT_PROTECTED_TERMS = {
    "protected_terms": [
        "MRI", "MRS", "MRSI", "fMRI", "AI", "CNN", "CNNs", "DL", "ML", "GAN",
        "GABA", "GSH", "NAA", "NAAG", "2-HG", "3T", "7T", "DOI", "SNR", "TE",
        "TR", "CT", "1D", "2D", "3D", "CRLB", "LCModel", "SPM", "FSL",
        # Mixed-case model/method names: titlecase.py's own casing-preservation
        # heuristic (see _has_intentional_casing) catches most of these
        # automatically when the source text already has them right, but list
        # explicitly-reported ones here too as a backstop / canonical spelling.
        "DropBlock", "ResNet", "U-Net", "PHU-NET", "DualGAN",
        # Lowercase Latin terms: a protected term's stored casing always wins,
        # at any position -- so a *lowercase* entry forces lowercase even
        # where the first/last-word title-case rule would otherwise
        # capitalize it. This is what keeps "in vivo", "in vitro", "in situ",
        # "ex vivo", "in silico", "et al." lowercase without needing
        # dedicated multi-word phrase matching: "in"/"ex" are already minor
        # words (lowercase unless first/last word of the title), and these
        # cover the second half of each phrase plus "et al.".
        "vivo", "vitro", "situ", "utero", "silico", "et", "al",
    ]
}

DEFAULT_TITLE_EXCEPTIONS = {"keys": []}
DEFAULT_VENUES = {
    "venues": {
        # use_ordinal_pattern reformats the whole booktitle to "Proceedings
        # of the {Nth} {canonical_base_name}" from a FIXED base name -- only
        # safe when that base name is actually stable across years. CVPR's
        # sponsoring society genuinely changed over time (real entries in
        # this bib read both "...32nd IEEE/CVF Conference..." AND "...32nd
        # IEEE Computer Society Conference..."), so forcing one fixed name
        # would silently destroy a real, meaningful distinction -- same risk
        # for MICCAI's naming. Both are left to the venue-independent
        # clean_conference_container_title() (venues.py) instead, which only
        # strips clearly-redundant acronym+year noise and never invents or
        # overwrites the substantive name Crossref actually returned.
        "CVPR": {
            "aliases": [
                "CVPR", "Computer Vision and Pattern Recognition",
                "IEEE Conference on Computer Vision and Pattern Recognition",
                "IEEE/CVF Conference on Computer Vision and Pattern Recognition",
            ],
            "use_ordinal_pattern": False,
            "publisher": "IEEE",
        },
        "MICCAI": {
            "aliases": ["MICCAI", "Medical Image Computing and Computer-Assisted Intervention"],
            "use_ordinal_pattern": False,
            "publisher": "Springer",
        },
        "ISMRM": {
            # Cited by year, not ordinal ("Proceedings of ISMRM 2021"), so no
            # use_ordinal_pattern here -- add a rename_map entry if a stale
            # acronym ever needs correcting, same as NEURIPS below.
            "aliases": ["ISMRM", "ISMRM & SMRT Annual Meeting"],
            "canonical_base_name": "Annual Meeting of the International Society for Magnetic Resonance in Medicine",
            "use_ordinal_pattern": False,
            "publisher": None,
        },
        "NEURIPS": {
            # Real booktitle entries in this bib already read "Proceedings of
            # the Nth Conference on Neural Information Processing Systems",
            # so this uses the ordinal pattern too. The retired "NIPS"
            # acronym (renamed a few years ago; still common in older search
            # results, and shows up in this bib's series/number/journal
            # fields, e.g. "NeurIPS'17", "Nips") is fixed by the separate
            # rename-map scan below, which isn't limited to booktitle.
            "aliases": ["NIPS", "NeurIPS", "NEURIPS", "Neural Information Processing Systems"],
            "canonical_base_name": "Conference on Neural Information Processing Systems",
            "use_ordinal_pattern": True,
            "rename_map": {"NIPS": "NeurIPS", "NEURIPS": "NeurIPS"},
            "publisher": None,
        },
    }
}
# related_works: groups of citation keys that are deliberately separate
# entries for related works (e.g. the parts of a multi-part paper), so the
# near-duplicate-title check reports them as informational instead of open.
DEFAULT_OVERRIDES = {"overrides": {}, "related_works": []}


def ensure_state_dir(state_dir: str) -> None:
    os.makedirs(os.path.join(state_dir, "evidence"), exist_ok=True)
    defaults = {
        "config.yaml": DEFAULT_CONFIG,
        "protected_terms.yaml": DEFAULT_PROTECTED_TERMS,
        "title_exceptions.yaml": DEFAULT_TITLE_EXCEPTIONS,
        "venues.yaml": DEFAULT_VENUES,
        "overrides.yaml": DEFAULT_OVERRIDES,
    }
    for name, content in defaults.items():
        path = os.path.join(state_dir, name)
        if not os.path.exists(path):
            with open(path, "w") as f:
                yaml.safe_dump(content, f, sort_keys=False)


def load_yaml(path: str) -> Dict[str, Any]:
    with open(path) as f:
        return yaml.safe_load(f) or {}


def year_gap(entry: parse_bib.Entry, remote: Dict[str, Any]) -> Optional[int]:
    local = re.search(r"\d{4}", normalize.unwrap_braces(entry.get("year") or ""))
    remote_year = remote.get("year")
    if not local or not remote_year:
        return None
    try:
        return abs(int(local.group()) - int(remote_year))
    except (TypeError, ValueError):
        return None


def year_gap_rejection(entry: parse_bib.Entry, remote: Dict[str, Any], max_gap: Optional[int]) -> Optional[Dict[str, Any]]:
    """Returns a lookup-error record when a title-search match is too far from
    the local year to be the cited work -- typically a reprint or a later
    edition (e.g. a 1992 collected-works reprint matched for a 1950 paper).
    Proposing its year/journal/pages would overwrite correct metadata."""
    if max_gap is None:
        return None
    gap = year_gap(entry, remote)
    if gap is None or gap <= max_gap:
        return None
    local_year = normalize.unwrap_braces(entry.get("year") or "")
    return {"error": (
        f"year_gap: closest title match is a {remote.get('year')} record "
        f"(doi {remote.get('doi') or 'none'}) vs local year {local_year} -- likely a reprint or later "
        "edition, not used"
    )}


def pick_best_candidate(
    candidates: List[Dict[str, Any]], entry: parse_bib.Entry, min_ratio: float,
    max_year_gap: Optional[int] = None,
) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    local_title = entry.get("title", "")
    rejected = None
    for c in candidates:
        if c.get("error") or not c.get("title"):
            continue
        if normalize.title_similarity(local_title, c["title"]) >= min_ratio:
            rejection = year_gap_rejection(entry, c, max_year_gap)
            if rejection:
                rejected = rejected or rejection
                continue
            return c, "crossref:query"
    if rejected:
        return rejected, "none"
    return None, None


def detect_duplicates(
    conn, entries: List[parse_bib.Entry], config: Dict[str, Any],
    related_works: Optional[List[List[str]]] = None,
) -> None:
    # Duplicate CITATION KEYS are a hard BibTeX correctness bug, not just a
    # "maybe the same paper twice" heuristic: BibTeX/BibLaTeX silently keeps
    # only one entry per key, so \cite{Kim} can resolve to the wrong paper
    # throughout the whole document with no compile error. Check this first
    # and flag it as the most severe duplicate-type issue.
    by_key: Dict[str, List[parse_bib.Entry]] = {}
    for e in entries:
        by_key.setdefault(e.key, []).append(e)
    duplicate_keys = sorted(k for k, es in by_key.items() if len(es) > 1)
    if duplicate_keys:
        for key in duplicate_keys:
            occurrences = "; ".join(
                f"{e.entry_type} \"{normalize.unwrap_braces(e.get('title', '') or '')[:70]}\" ({e.get('year', '?')})"
                for e in by_key[key]
            )
            dbmod.add_issue(
                conn, "duplicate_citation_key", [key],
                f"key '{key}' used by {len(by_key[key])} entries: {occurrences} -- BibTeX will silently "
                "keep only one per key, so \\cite{} for these can resolve to the wrong paper. Rename one "
                "occurrence to make it unique and update any \\cite{} calls to match (cannot be auto-fixed).",
            )

    doi_to_keys: Dict[str, List[str]] = {}
    for e in entries:
        d = normalize.normalize_doi(e.get("doi"))
        if d:
            doi_to_keys.setdefault(d, []).append(e.key)
    for doi, keys in doi_to_keys.items():
        if len(keys) > 1:
            dbmod.add_issue(conn, "duplicate_doi", keys, f"DOI {doi} used by {len(keys)} entries")

    threshold = config.get("similarity", {}).get("duplicate_title_ratio", 0.95)
    groups = [set(g) for g in (related_works or []) if g]
    titled = [e for e in entries if e.get("title")]
    for i in range(len(titled)):
        for j in range(i + 1, len(titled)):
            a, b = titled[i], titled[j]
            ratio = normalize.title_similarity(a.get("title", ""), b.get("title", ""))
            if ratio < threshold:
                continue
            keys = [a.key, b.key]
            if any(a.key in g and b.key in g for g in groups):
                dbmod.add_issue(
                    conn, "related_works", keys,
                    f"Titles {ratio:.2f} similar, but listed together under related_works in overrides.yaml",
                    status="INFO",
                )
                continue
            kind, detail, status = _classify_similar_titles(a, b, threshold)
            dbmod.add_issue(conn, kind, keys, f"Titles {ratio:.2f} similar" + detail, status=status)


def _first_author_surname(entry: parse_bib.Entry) -> Optional[str]:
    authors = normalize.split_bibtex_authors(entry.get("author") or "")
    return normalize.parse_author_name(authors[0])[0] if authors else None


def _classify_similar_titles(a: parse_bib.Entry, b: parse_bib.Entry, threshold: float) -> Tuple[str, str, str]:
    """Near-identical titles that differ only in a part designator ("... I"
    vs "... II") by the same first author are separate parts of one
    multi-part work, not duplicates. A combined entry ("..., I, II, III")
    next to one of its own parts still cites that part twice."""
    base_a, parts_a = normalize.split_part_designator(a.get("title", ""))
    base_b, parts_b = normalize.split_part_designator(b.get("title", ""))
    surname_a, surname_b = _first_author_surname(a), _first_author_surname(b)
    if (
        parts_a and parts_b and parts_a != parts_b
        and normalize.title_similarity(base_a, base_b) >= threshold
        and (surname_a is None or surname_b is None or surname_a == surname_b)
    ):
        shared = [p for p in parts_a if p in parts_b]
        if not shared:
            return (
                "series_parts",
                f" -- separate parts ({', '.join(parts_a)} vs {', '.join(parts_b)}) of one multi-part work, "
                "not a duplicate",
                "INFO",
            )
        return (
            "duplicate_title",
            f" -- parts overlap ({', '.join(parts_a)} vs {', '.join(parts_b)}): part {', '.join(shared)} is "
            "cited twice; keep either the combined entry or the separate parts",
            "OPEN",
        )
    return "duplicate_title", "", "OPEN"


def audit_entry(
    entry: parse_bib.Entry,
    client: crossref.CrossrefClient,
    protected_terms: List[str],
    title_exceptions: set,
    overrides: Dict[str, Any],
    config: Dict[str, Any],
    venues: Optional[Dict[str, Any]] = None,
    cached: Optional[Dict[str, Any]] = None,
) -> Tuple[Optional[Dict[str, Any]], str, Dict[str, Any]]:
    override = overrides.get(entry.key, {})
    max_year_gap = config.get("matching", {}).get("max_year_gap", 2)
    local_doi = normalize.normalize_doi(override.get("doi") or entry.get("doi"))

    # Reuse a previously-successful remote lookup instead of re-querying
    # Crossref when the entry's own text hasn't changed -- this is what lets
    # a full scan re-run compare_entry (e.g. after a code/config change, so
    # every entry gets the current logic) without redoing 1000+ network
    # calls. A prior "none" (no match found) or an error IS retried, since
    # that's exactly the case where trying again might succeed.
    if (
        cached and cached.get("source_hash") == entry.source_hash()
        and cached.get("source_provenance") in ("crossref:doi", "crossref:query")
        and cached.get("metadata") and not cached["metadata"].get("error")
    ):
        remote, provenance = cached["metadata"], cached["source_provenance"]
    elif local_doi:
        remote = client.by_doi(local_doi)
        provenance = "crossref:doi"
    else:
        title = entry.get("title", "")
        remote, provenance = None, "none"
        if title:
            candidates = client.search_bibliographic(normalize.strip_tex(title))
            min_ratio = config.get("similarity", {}).get("query_match_ratio", 0.90)
            remote, provenance = pick_best_candidate(candidates, entry, min_ratio, max_year_gap)
            provenance = provenance or "none"

    # Also re-checks a CACHED title-search match, so records cached before
    # this guard existed (or under a looser max_year_gap) are re-judged too.
    if provenance == "crossref:query" and remote and not remote.get("error"):
        rejection = year_gap_rejection(entry, remote, max_year_gap)
        if rejection:
            remote, provenance = rejection, "none"

    active_protected = [] if entry.key in title_exceptions else protected_terms
    result = compare.compare_entry(
        dict(entry.fields), remote, provenance, active_protected, config,
        entry_type=entry.entry_type, venues=venues,
    )
    return remote, provenance, result


def decided_field(check: Dict[str, Any]) -> str:
    """The field name a decision for this check is recorded under
    (apply_decision.py --field): title-casing is decided as "title"."""
    return "title" if check["field"] == "title_case" else check["field"]


def decided_fields(decision: Dict[str, Any]) -> set:
    return {k.split("__", 1)[0] for k in decision}


def decision_values(decision: Dict[str, Any]) -> Dict[str, str]:
    """Accepted (non-rejected) decision values at MEDIUM+ confidence, as TeX,
    i.e. what apply_decision.py writes into applied_changes."""
    return {
        field: normalize.unicode_to_tex(decision[field])
        for field in decided_fields(decision)
        if field in decision
        and CONFIDENCE_ORDER[decision.get(f"{field}__confidence", "LOW")] >= CONFIDENCE_ORDER["MEDIUM"]
    }


def resolved_status(checks: List[Dict[str, Any]], applied: Dict[str, Any], decision: Dict[str, Any]) -> str:
    """Entry status once recorded decisions are taken into account: still
    AMBIGUOUS while any ambiguous check has no decision for its field."""
    decided = decided_fields(decision)
    if any(c["status"] == "AMBIGUOUS" and decided_field(c) not in decided for c in checks):
        return "AMBIGUOUS"
    return "AUTO_CORRECT" if applied else "PASS"


def carry_over_decision(
    cached: Optional[Dict[str, Any]], source_hash: str, checks: List[Dict[str, Any]]
) -> Dict[str, Any]:
    """Which recorded decisions still apply after re-auditing an entry.

    Unchanged entry text: all of them -- a re-scan (e.g. after a code or
    config change) must not undo adjudication. Edited entry: only rejections
    ("local value is correct, the remote candidate is wrong") whose field
    still has a check with the same remote value as when it was rejected;
    edits elsewhere in the entry don't make a wrong remote match right.
    Accepted values are dropped on an edit and need a fresh decision.
    """
    decision = (cached or {}).get("claude_decision") or {}
    if not decision:
        return {}
    if cached.get("source_hash") == source_hash:
        return dict(decision)
    old_remote = {decided_field(c): c.get("remote") for c in cached.get("checks") or []}
    new_remote = {decided_field(c): c.get("remote") for c in checks}
    kept: Dict[str, Any] = {}
    for field in decided_fields(decision):
        if (
            decision.get(f"{field}__rejected")
            and field in new_remote and field in old_remote
            and new_remote[field] == old_remote[field]
        ):
            kept.update({k: v for k, v in decision.items() if k.split("__", 1)[0] == field})
    return kept


def promote_applied_changes(record: Dict[str, Any], config: Dict[str, Any]) -> Dict[str, Any]:
    threshold = config.get("confidence", {}).get("apply_flag_threshold", "MEDIUM")
    applied = dict(record.get("applied_changes") or {})
    decision = record.get("claude_decision") or {}
    for c in record.get("checks") or []:
        field = "title" if c["field"] == "title_case" else c.get("target_field", c["field"])
        if field in applied:
            continue
        conf = c.get("confidence")
        if not conf or CONFIDENCE_ORDER[conf] < CONFIDENCE_ORDER[threshold]:
            continue
        if field in decision:
            applied[field] = decision[field]
        elif field in (record.get("proposed_changes") or {}):
            applied[field] = record["proposed_changes"][field]
    return applied


def build_corrected_entries(entries: List[parse_bib.Entry], conn) -> List[parse_bib.Entry]:
    corrected = []
    for e in entries:
        rec = dbmod.get(conn, e.key)
        new_fields: "OrderedDict[str, str]" = OrderedDict(e.fields)
        if rec:
            for field, val in (rec.get("applied_changes") or {}).items():
                new_fields[field] = val
        corrected.append(parse_bib.Entry(key=e.key, entry_type=e.entry_type, fields=new_fields))
    return corrected


def main() -> None:
    ap = argparse.ArgumentParser(description="Audit a dissertation .bib file for bibliographic accuracy.")
    ap.add_argument("bib", help="Path to the source .bib file")
    ap.add_argument("--state-dir", default=".bib-audit", help="Directory for config/cache (default: .bib-audit)")
    ap.add_argument("--changed", action="store_true", help="Only (re)audit entries whose source text changed")
    ap.add_argument("--review", action="store_true", help="Only reprocess entries currently AMBIGUOUS")
    ap.add_argument("--dry-run", action="store_true", help="Report proposed changes without writing files")
    ap.add_argument("--apply", action="store_true", help="Promote reviewed decisions into corrected.bib")
    ap.add_argument(
        "--prune", action="store_true",
        help="On a full scan, delete cached records for keys no longer in this .bib. Off by default -- "
             "confirm the extra keys really are stale (not another .bib sharing this --state-dir) before using.",
    )
    ap.add_argument("--limit", type=int, default=None, help="Only process the first N entries (testing)")
    ap.add_argument("--corrected-out", default=None)
    ap.add_argument("--log-out", default="log.md")
    ap.add_argument("--review-out", default="bibliography-review.md")
    args = ap.parse_args()

    ensure_state_dir(args.state_dir)
    config = load_yaml(os.path.join(args.state_dir, "config.yaml"))
    protected_terms = load_yaml(os.path.join(args.state_dir, "protected_terms.yaml")).get("protected_terms", [])
    title_exceptions = set(load_yaml(os.path.join(args.state_dir, "title_exceptions.yaml")).get("keys", []))
    overrides_file = load_yaml(os.path.join(args.state_dir, "overrides.yaml"))
    overrides = overrides_file.get("overrides") or {}
    venues = load_yaml(os.path.join(args.state_dir, "venues.yaml")).get("venues", {})

    if config.get("crossref", {}).get("mailto") == "REPLACE_ME@example.com":
        print(
            f"NOTE: edit {args.state_dir}/config.yaml crossref.mailto before relying on this "
            "for real audits (Crossref's polite pool wants a contact address).",
            file=sys.stderr,
        )

    db_path = dbmod.db_path_for(args.state_dir, args.bib)
    conn = dbmod.connect(db_path)

    entries = parse_bib.parse_file(args.bib)
    if args.limit:
        entries = entries[: args.limit]

    if args.review:
        scan_mode = "review"
    elif args.changed:
        scan_mode = "changed"
    elif args.apply:
        scan_mode = "none"
    else:
        scan_mode = "full"

    to_process: List[parse_bib.Entry] = []
    if scan_mode == "review":
        to_process = [e for e in entries if (dbmod.get(conn, e.key) or {}).get("status") == "AMBIGUOUS"]
    elif scan_mode == "changed":
        for e in entries:
            cached = dbmod.get(conn, e.key)
            if not cached or cached["source_hash"] != e.source_hash():
                to_process.append(e)
    elif scan_mode == "full":
        to_process = list(entries)

    client = crossref.CrossrefClient(
        mailto=config["crossref"]["mailto"],
        timeout=config["crossref"]["timeout_seconds"],
        delay=config["crossref"]["request_delay_seconds"],
    )

    auto_threshold = config.get("confidence", {}).get("auto_apply_threshold", "HIGH")
    for i, entry in enumerate(to_process, 1):
        print(f"[{i}/{len(to_process)}] auditing {entry.key} ...", file=sys.stderr)
        cached = dbmod.get(conn, entry.key)
        remote, provenance, result = audit_entry(
            entry, client, protected_terms, title_exceptions, overrides, config,
            venues=venues, cached=cached,
        )

        applied = {}
        for c in result["checks"]:
            if c["status"] == "AUTO_CORRECT" and c.get("confidence") and CONFIDENCE_ORDER[c["confidence"]] >= CONFIDENCE_ORDER[auto_threshold]:
                field = "title" if c["field"] == "title_case" else c.get("target_field", c["field"])
                applied[field] = result["proposed_changes"].get(field, c.get("remote"))

        decision = carry_over_decision(cached, entry.source_hash(), result["checks"])
        status = result["status"]
        if decision:
            applied.update(decision_values(decision))
            status = resolved_status(result["checks"], applied, decision)

        dbmod.upsert(
            conn, entry.key, entry.entry_type, entry.source_hash(),
            remote, provenance, result["checks"], status,
            result["confidence"] or "", result["proposed_changes"], applied, decision,
        )

    # NOTE: does NOT auto-prune stale cache rows. A shared --state-dir can
    # legitimately hold records for more than one .bib file (or a file that
    # briefly had fewer entries mid-edit) -- deleting anything automatically
    # here risks destroying real data for a reason that has nothing to do
    # with this run. Only warn; pruning is a separate, deliberate step via
    # --prune (see below), which the user should confirm before running.
    # Each .bib gets its own db file (db_path_for), so "extra" keys here mean
    # entries removed/renamed within THIS SAME .bib's own history -- not
    # cross-contamination from a different .bib file sharing --state-dir.
    if scan_mode == "full":
        current_keys = {e.key for e in entries}
        db_keys = {r["key"] for r in conn.execute("SELECT key FROM citations").fetchall()}
        extra = db_keys - current_keys
        if extra:
            print(
                f"NOTE: {db_path} has {len(extra)} cached record(s) for keys not in {args.bib} "
                f"(e.g. {', '.join(sorted(extra)[:5])}) -- likely entries removed/renamed since the last "
                "full scan. Re-run with --prune to remove them once you've confirmed that's intended.",
                file=sys.stderr,
            )
        if args.prune:
            pruned_keys = dbmod.prune_missing(conn, list(current_keys))
            if pruned_keys:
                print(
                    f"Pruned {len(pruned_keys)} cached record(s) for keys no longer in {args.bib}: "
                    f"{', '.join(pruned_keys[:10])}{', ...' if len(pruned_keys) > 10 else ''}",
                    file=sys.stderr,
                )

    if args.apply:
        for rec in dbmod.all_records(conn):
            applied = promote_applied_changes(rec, config)
            if applied != (rec.get("applied_changes") or {}):
                dbmod.upsert(
                    conn, rec["key"], rec["entry_type"], rec["source_hash"], rec["metadata"],
                    rec["source_provenance"], rec["checks"], rec["status"], rec["confidence"],
                    rec["proposed_changes"], applied, rec.get("claude_decision"),
                )

    # Duplicate detection runs on the CORRECTED entries, so it sees what will
    # actually be cited: decided titles (e.g. a combined entry narrowed to one
    # part) and DOIs added by the audit (which can reveal duplicate DOIs).
    corrected_entries = build_corrected_entries(entries, conn)
    dbmod.clear_issues(conn)
    detect_duplicates(conn, corrected_entries, config, overrides_file.get("related_works"))

    corrected_out = args.corrected_out or (os.path.splitext(args.bib)[0] + ".corrected.bib")
    if not args.dry_run:
        with open(corrected_out, "w") as f:
            f.write(parse_bib.entries_to_bibtex(corrected_entries))

    with open(args.log_out, "w") as f:
        f.write(render_log.render_log_md(conn, len(entries)))
    with open(args.review_out, "w") as f:
        f.write(render_log.render_review_md(conn))

    ambiguous = sum(1 for r in dbmod.all_records(conn) if r["status"] == "AMBIGUOUS")
    print(
        f"Done. {len(to_process)}/{len(entries)} entries scanned this run; {ambiguous} AMBIGUOUS "
        f"pending review in {args.review_out}."
        + (" [DRY RUN -- corrected.bib not written]" if args.dry_run else f" corrected.bib -> {corrected_out}")
    )


if __name__ == "__main__":
    main()
