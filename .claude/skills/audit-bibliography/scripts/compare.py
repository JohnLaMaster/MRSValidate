"""Deterministic field-by-field comparison between a local BibTeX entry and
remote (Crossref) metadata. Produces PASS / AUTO_CORRECT / AMBIGUOUS checks
per field plus an overall status+confidence for the entry.

Confidence policy (see handover doc "Safety / conservatism"):
    HIGH   -> automatic correction permitted
    MEDIUM -> Claude / manual review
    LOW    -> flag only
Conflicting authoritative sources must never be silently resolved.
"""
from __future__ import annotations

import re
from typing import Any, Callable, Dict, List, Optional

import venues as venues_mod
from normalize import (
    compare_authors, normalize_doi, split_part_designator, title_similarity, unicode_to_tex, unwrap_braces,
)
from titlecase import clean_title_punctuation, to_title_case

CONFERENCE_ENTRY_TYPES = {"inproceedings", "proceedings", "conference"}

# Fields, besides booktitle, where a retired venue acronym (e.g. "NIPS",
# "Nips") turns up in practice -- checked on every entry regardless of
# entry_type, since e.g. a workshop paper filed as @article can still have
# "(NeurIPS 2018)" sitting in its journal field. booktitle is deliberately
# excluded here: for CONFERENCE_ENTRY_TYPES it already gets the fuller
# ordinal-pattern treatment below, which supersedes a plain rename.
VENUE_RENAME_SCAN_FIELDS = ("journal", "series", "number", "note")

PASS, AUTO_CORRECT, AMBIGUOUS = "PASS", "AUTO_CORRECT", "AMBIGUOUS"
HIGH, MEDIUM, LOW = "HIGH", "MEDIUM", "LOW"


def _pages_equivalent(a: str, b: str) -> bool:
    canon = lambda s: re.sub(r"[-‐-―]+", "-", s).replace(" ", "").lower()
    return canon(a) == canon(b)


_YEAR_RE = re.compile(r"^\d{4}$")
_NUMERIC_RE = re.compile(r"^\d+$")


def _year_format_check(local_fields: Dict[str, str]) -> Optional[Dict[str, Any]]:
    raw = local_fields.get("year")
    if not raw:
        return None
    val = unwrap_braces(raw).strip()
    if not val or _YEAR_RE.match(val):
        return None
    cleaned = val.strip(" .,")
    if cleaned != val and _YEAR_RE.match(cleaned):
        return {
            "field": "year_format", "status": AUTO_CORRECT, "local": val, "remote": cleaned,
            "confidence": HIGH, "reason": "year should be exactly 4 digits (stripped stray punctuation)",
            "target_field": "year",
        }
    return {
        "field": "year_format", "status": AMBIGUOUS, "local": val, "remote": None, "confidence": LOW,
        "reason": "year is not exactly 4 numeric digits",
    }


def _numeric_field_check(field_name: str, local_fields: Dict[str, str]) -> Optional[Dict[str, Any]]:
    raw = local_fields.get(field_name)
    if not raw:
        return None
    val = unwrap_braces(raw).strip()
    if not val or _NUMERIC_RE.match(val):
        return None
    cleaned = val.strip(" .,")
    if cleaned != val and _NUMERIC_RE.match(cleaned):
        return {
            "field": f"{field_name}_format", "status": AUTO_CORRECT, "local": val, "remote": cleaned,
            "confidence": HIGH, "reason": f"{field_name} should be purely numeric (stripped stray punctuation)",
            "target_field": field_name,
        }
    return {
        "field": f"{field_name}_format", "status": AMBIGUOUS, "local": val, "remote": None, "confidence": LOW,
        "reason": f"{field_name} is not purely numeric -- verify the correct value, or leave as-is if it's "
                  "intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)",
    }


_ISBN10_RE = re.compile(r"^\d{9}[\dXx]$")
_ISBN13_RE = re.compile(r"^\d{13}$")
_ISSN_RE = re.compile(r"^\d{7}[\dXx]$")
_HYPHEN_SPACE_RE = re.compile(r"[\s\-]")


def _isbn_issn_format_check(field_name: str, local_fields: Dict[str, str]) -> Optional[Dict[str, Any]]:
    """isbn/issn should be the bare identifier, no hyphens or spaces.

    Real-world isbn/issn fields (especially Mendeley/Zotero exports, which
    often dump an ISSN into the `isbn` field for journal articles) are
    messier than year/volume/number: multiple values concatenated with
    "(Print)"/"(Electronic)"/"(Linking)" annotations, semicolons, or literal
    embedded CR/LF, plus obvious placeholder junk ("0000000000"). Stripping
    hyphens/spaces is only auto-applied when what remains is unambiguously a
    single clean ISBN-10, ISBN-13, or ISSN -- anything else is flagged for
    manual review rather than mangled by a blind strip.
    """
    raw = local_fields.get(field_name)
    if not raw:
        return None
    val = unwrap_braces(raw).strip()
    if not val:
        return None
    stripped = _HYPHEN_SPACE_RE.sub("", val).upper()
    if stripped == val:
        return None
    if _ISBN10_RE.match(stripped) or _ISBN13_RE.match(stripped) or _ISSN_RE.match(stripped):
        return {
            "field": f"{field_name}_format", "status": AUTO_CORRECT, "local": val, "remote": stripped,
            "confidence": HIGH, "reason": f"{field_name} should not contain hyphens/spaces",
            "target_field": field_name,
        }
    return {
        "field": f"{field_name}_format", "status": AMBIGUOUS, "local": val, "remote": None, "confidence": LOW,
        "reason": f"{field_name} contains hyphens/spaces but isn't a single clean ISBN/ISSN once stripped "
                  "(multiple values, '(Print)'/'(Electronic)'/'(Linking)' annotations, or similar) -- review "
                  "manually rather than risk mangling it",
    }


def _multi_part_check(local_fields: Dict[str, str]) -> Optional[Dict[str, Any]]:
    """Flags one entry that combines several parts of a multi-part work
    (e.g. Theil 1950, published as parts I-III with separate page ranges).
    Combined entries make Crossref matching unreliable and can't be cited
    part by part. LOW/flag-only: some combined citations are deliberate, so
    reject this check via apply_decision.py when it is."""
    pages = unwrap_braces(local_fields.get("pages") or "").strip()
    ranges = [p for p in re.split(r"\s*[,;]\s*", pages) if p]
    _, parts = split_part_designator(local_fields.get("title") or "")
    reasons = []
    if len(parts) >= 2:
        reasons.append(f"title lists parts {', '.join(parts)}")
    if len(ranges) >= 2:
        reasons.append(f"pages lists {len(ranges)} separate ranges ({pages})")
    if not reasons:
        return None
    return {
        "field": "parts", "status": AMBIGUOUS, "local": pages or None, "remote": None, "confidence": LOW,
        "reason": "; ".join(reasons) + " -- looks like several parts of a multi-part work combined in one "
                  "entry; consider one entry per part, or reject this check if the combined citation is intended",
    }


def _venue_rename_scan(local_fields: Dict[str, str], venues: Optional[Dict[str, Any]]) -> List[Dict[str, Any]]:
    results: List[Dict[str, Any]] = []
    if not venues:
        return results
    for field_name in VENUE_RENAME_SCAN_FIELDS:
        raw = local_fields.get(field_name)
        if not raw:
            continue
        text = unwrap_braces(raw)
        for venue_key, venue_cfg in venues.items():
            rename_map = venue_cfg.get("rename_map") or {}
            if not rename_map:
                continue
            new_text = text
            for old, new in rename_map.items():
                new_text = re.sub(r"\b" + re.escape(old) + r"\b", new, new_text, flags=re.IGNORECASE)
            if new_text != text:
                results.append({
                    "field": f"venue_acronym:{field_name}", "status": AUTO_CORRECT,
                    "local": text, "remote": new_text, "confidence": HIGH,
                    "reason": f"renamed retired venue acronym ({venue_key})",
                    "target_field": field_name,
                })
    return results


def _simple_field_check(
    field: str, local_val: Optional[str], remote_val: Any, remote_is_authoritative: bool,
    equivalent: Optional[Callable[[str, str], bool]] = None,
):
    local_val = unwrap_braces(local_val or "").strip()
    remote_val = "" if remote_val in (None, "") else str(remote_val).strip()
    if not remote_val:
        return {"field": field, "status": PASS, "local": local_val, "remote": None, "confidence": None}
    if not local_val:
        return {
            "field": field, "status": AUTO_CORRECT if remote_is_authoritative else AMBIGUOUS,
            "local": None, "remote": remote_val,
            "confidence": HIGH if remote_is_authoritative else MEDIUM,
            "reason": "missing locally",
        }
    if local_val == remote_val or (equivalent and equivalent(local_val, remote_val)):
        return {"field": field, "status": PASS, "local": local_val, "remote": remote_val, "confidence": None}
    return {
        "field": field, "status": AUTO_CORRECT if remote_is_authoritative else AMBIGUOUS,
        "local": local_val, "remote": remote_val,
        "confidence": HIGH if remote_is_authoritative else MEDIUM,
        "reason": "mismatch",
    }


def compare_entry(
    local_fields: Dict[str, str],
    remote: Optional[Dict[str, Any]],
    provenance: str,
    protected_terms: List[str],
    config: Dict[str, Any],
    entry_type: Optional[str] = None,
    venues: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    checks: List[Dict[str, Any]] = []
    proposed: Dict[str, Any] = {}

    from_resolved_doi = provenance == "crossref:doi"

    # --- Title formatting: punctuation cleanup + case (always local, never sent anywhere) ---
    raw_title = local_fields.get("title", "")
    local_title = unwrap_braces(raw_title)
    had_protective_wrap = raw_title.strip() != local_title
    if local_title and config.get("title_case", {}).get("enabled", True):
        cleaned = clean_title_punctuation(local_title)
        formatted = to_title_case(cleaned, protected_terms)
        if formatted != local_title:
            new_value = f"{{{formatted}}}" if had_protective_wrap else formatted
            reason = "title-case normalization"
            if cleaned != local_title:
                reason += " + punctuation spacing cleanup (e.g. stray space before ':')"
            checks.append({
                "field": "title_case", "status": AUTO_CORRECT,
                "local": local_title, "remote": formatted, "confidence": HIGH,
                "reason": reason,
            })
            proposed["title"] = new_value

    # --- Retired venue acronyms (e.g. NIPS -> NeurIPS), any entry type ---
    venue_rename_checks = _venue_rename_scan(local_fields, venues)
    checks.extend(venue_rename_checks)
    venue_renamed_fields = {c["target_field"] for c in venue_rename_checks}

    # --- Format validation: year is 4 digits, volume/number are purely
    # numeric when filled in (skip a field already handled above -- e.g.
    # "number = {Nips}" gets renamed, not flagged as non-numeric too). ---
    year_check = _year_format_check(local_fields)
    if year_check:
        checks.append(year_check)
    for numeric_field in ("volume", "number"):
        if numeric_field in venue_renamed_fields:
            continue
        field_check = _numeric_field_check(numeric_field, local_fields)
        if field_check:
            checks.append(field_check)
    for id_field in ("isbn", "issn"):
        field_check = _isbn_issn_format_check(id_field, local_fields)
        if field_check:
            checks.append(field_check)
    multi_part_check = _multi_part_check(local_fields)
    if multi_part_check:
        checks.append(multi_part_check)

    # --- Conference-specific checks (always local, never sent anywhere) ---
    if entry_type in CONFERENCE_ENTRY_TYPES:
        local_booktitle = unwrap_braces(local_fields.get("booktitle", ""))
        if local_booktitle and venues:
            venue_key = venues_mod.find_venue(local_booktitle, venues)
            if venue_key:
                new_booktitle = venues_mod.canonicalize_venue_text(local_booktitle, venues[venue_key])
                if new_booktitle:
                    checks.append({
                        "field": "venue_name", "status": AUTO_CORRECT,
                        "local": local_booktitle, "remote": new_booktitle, "confidence": HIGH,
                        "reason": f"canonicalized venue name ({venue_key})", "target_field": "booktitle",
                    })
                elif venues[venue_key].get("use_ordinal_pattern"):
                    checks.append({
                        "field": "venue_name", "status": AMBIGUOUS, "local": local_booktitle, "remote": None,
                        "confidence": LOW,
                        "reason": f"recognized venue ({venue_key}) but no ordinal number ('34th') found in "
                                  "the booktitle to build the canonical 'Proceedings of the Nth ...' form -- "
                                  "look up the correct ordinal and fill in manually",
                    })
        if not (local_fields.get("address") or local_fields.get("location")):
            checks.append({
                "field": "address", "status": AMBIGUOUS, "local": None, "remote": None, "confidence": LOW,
                "reason": "conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py",
            })

    if remote is None or remote.get("error"):
        checks.append({
            "field": "lookup", "status": AMBIGUOUS, "local": None,
            "remote": remote.get("error") if remote else "no_match_found",
            "confidence": LOW, "reason": "could not retrieve remote metadata",
        })
        return _finalize(checks, proposed)

    thresholds = config.get("similarity", {})
    pass_ratio = thresholds.get("title_pass_ratio", 0.97)
    fuzzy_ratio = thresholds.get("title_fuzzy_ratio", 0.85)

    # --- DOI ---
    local_doi = normalize_doi(local_fields.get("doi"))
    remote_doi = normalize_doi(remote.get("doi"))
    if remote_doi:
        if not local_doi:
            checks.append({
                "field": "doi", "status": AUTO_CORRECT if from_resolved_doi else AMBIGUOUS,
                "local": None, "remote": remote_doi,
                "confidence": HIGH if from_resolved_doi else MEDIUM,
                "reason": "DOI available but missing locally",
            })
            proposed["doi"] = unicode_to_tex(remote_doi)
        elif local_doi != remote_doi:
            checks.append({
                "field": "doi", "status": AMBIGUOUS, "local": local_doi, "remote": remote_doi,
                "confidence": LOW, "reason": "DOI mismatch -- do not silently resolve",
            })
        else:
            checks.append({"field": "doi", "status": PASS, "local": local_doi, "remote": remote_doi, "confidence": None})

    # --- Title (content, not casing) ---
    remote_title = remote.get("title", "")
    if remote_title:
        sim = title_similarity(local_title, remote_title)
        if sim >= pass_ratio:
            checks.append({"field": "title", "status": PASS, "local": local_title, "remote": remote_title, "confidence": None, "similarity": round(sim, 3)})
        elif sim >= fuzzy_ratio:
            checks.append({
                "field": "title", "status": AMBIGUOUS, "local": local_title, "remote": remote_title,
                "confidence": MEDIUM, "similarity": round(sim, 3), "reason": "titles differ beyond formatting",
            })
        else:
            checks.append({
                "field": "title", "status": AMBIGUOUS, "local": local_title, "remote": remote_title,
                "confidence": LOW, "similarity": round(sim, 3), "reason": "titles substantially different -- possible wrong match",
            })

    # --- Authors ---
    remote_authors = remote.get("authors") or []
    if remote_authors:
        author_result = compare_authors(local_fields.get("author", ""), remote_authors)
        verdict = author_result["verdict"]
        status_map = {
            "MATCH": PASS, "LIKELY_MATCH": AMBIGUOUS, "PARTIAL_MATCH": AMBIGUOUS,
            "MISMATCH": AMBIGUOUS, "UNKNOWN": AMBIGUOUS,
        }
        conf_map = {"LIKELY_MATCH": MEDIUM, "PARTIAL_MATCH": MEDIUM, "MISMATCH": LOW, "UNKNOWN": LOW}
        reason = f"author verdict={verdict}"
        if author_result["mismatches"]:
            detail = "; ".join(
                (f"author {m['position'] + 1}: local=\"{m['local']}\" vs remote=\"{m['remote']}\" ({m['reason']})"
                 if m["position"] is not None else m["reason"])
                for m in author_result["mismatches"]
            )
            reason += f" -- {detail}"
        checks.append({
            "field": "author", "status": status_map[verdict], "local": local_fields.get("author"),
            "remote": " and ".join(remote_authors), "confidence": conf_map.get(verdict),
            "reason": reason,
        })

    # --- Year / journal (or booktitle for proceedings) / volume / issue / pages / publisher ---
    checks.append(_simple_field_check("year", local_fields.get("year"), remote.get("year"), from_resolved_doi))

    is_conference_entry = entry_type in CONFERENCE_ENTRY_TYPES
    if local_fields.get("booktitle") or (is_conference_entry and not local_fields.get("journal")):
        journal_target = "booktitle"
    else:
        journal_target = "journal"
    # Crossref's container-title for conference papers commonly repeats the
    # acronym+year as noise fore and aft (e.g. "ICASSP 2022 - 2022 IEEE
    # International Conference on ... (ICASSP)"); clean that up and route
    # the acronym+year to `series` instead of leaving it in journal/booktitle.
    cleaned_container, venue_acronym, venue_year = venues_mod.clean_conference_container_title(
        remote.get("container_title") or "", is_conference_entry,
    )
    journal_check = _simple_field_check(
        "journal", local_fields.get("journal") or local_fields.get("booktitle"),
        cleaned_container, from_resolved_doi,
    )
    journal_check["target_field"] = journal_target
    checks.append(journal_check)
    if venue_acronym and venue_year:
        checks.append(_simple_field_check(
            "series", local_fields.get("series"), f"{venue_acronym}'{venue_year[-2:]}", from_resolved_doi,
        ))

    checks.append(_simple_field_check("volume", local_fields.get("volume"), remote.get("volume"), from_resolved_doi))
    checks.append(_simple_field_check("number", local_fields.get("number"), remote.get("issue"), from_resolved_doi))
    checks.append(_simple_field_check("pages", local_fields.get("pages"), remote.get("pages"), from_resolved_doi, equivalent=_pages_equivalent))

    # Publisher acronyms: Crossref returns the formal name, e.g. "Institute of
    # Electrical and Electronics Engineers (IEEE)" or "Public Library of
    # Science (PLoS)" -- collapse to just the (uppercased) acronym.
    cleaned_publisher = venues_mod.simplify_publisher(remote.get("publisher") or "") or remote.get("publisher")
    checks.append(_simple_field_check("publisher", local_fields.get("publisher"), cleaned_publisher, from_resolved_doi))

    return _finalize(checks, proposed)


def _finalize(checks: List[Dict[str, Any]], proposed: Dict[str, Any]) -> Dict[str, Any]:
    # Harvest every AUTO_CORRECT check into proposed_changes here (not inline
    # in compare_entry) so it runs on EVERY return path, including the early
    # "remote is None" return -- checks appended before that point (title
    # formatting, venue name, ...) still need their corrections collected.
    # title_case is excluded: its proposed value is set separately, already
    # brace-wrapped to match the original field's convention, and its "local"
    # BibTeX text must not be re-run through unicode_to_tex (that's only
    # correct for values that originated as plain-Unicode remote text).
    for c in checks:
        if c["status"] == AUTO_CORRECT and c["field"] != "title_case" and c.get("remote") is not None:
            field = c.get("target_field", c["field"])
            proposed.setdefault(field, unicode_to_tex(c["remote"]))

    statuses = [c["status"] for c in checks]
    if AMBIGUOUS in statuses:
        confidences = [c["confidence"] for c in checks if c["status"] == AMBIGUOUS and c["confidence"]]
        order = {LOW: 0, MEDIUM: 1, HIGH: 2}
        overall_conf = min(confidences, key=lambda c: order[c]) if confidences else LOW
        overall_status = AMBIGUOUS
    elif AUTO_CORRECT in statuses:
        overall_status, overall_conf = AUTO_CORRECT, HIGH
    else:
        overall_status, overall_conf = PASS, None
    return {"checks": checks, "status": overall_status, "confidence": overall_conf, "proposed_changes": proposed}
