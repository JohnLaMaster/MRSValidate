"""Conference/proceedings venue canonicalization, driven by .bib-audit/venues.yaml.

Two independent, deterministic operations per venue (local text -- rewrites
whatever the .bib file already says):
  - rename_map: a straight substring substitution (e.g. "NIPS" -> "NEURIPS"),
    for venues whose name/acronym changed but old citations/search results
    still use the retired form.
  - use_ordinal_pattern: reformat the whole booktitle into
    "Proceedings of the {ordinal} {canonical_base_name}" (e.g. NeurIPS, which
    is conventionally cited by ordinal -- "34th Conference on ..." -- rather
    than by year), by extracting a numeric ordinal ("34th") already present
    in the raw text. If no ordinal can be found, this returns None rather
    than guessing one -- the caller should flag the entry for review instead
    of silently leaving it or fabricating a number.

A third, venue-independent operation (remote text -- cleans up Crossref's
container-title before it's ever compared/proposed as a correction):
  - clean_conference_container_title: most IEEE-style conferences are cited
    by YEAR, not ordinal ("2022 IEEE International Conference on ..."), and
    Crossref's container-title commonly repeats the acronym+year as noise
    fore and aft ("ICASSP 2022 - 2022 IEEE International Conference on
    Acoustics, Speech and Signal Processing (ICASSP)"). This strips that
    noise, routes the acronym+year to `series` instead of leaving it in the
    journal/booktitle name, and prepends "Proceedings of the" for entries
    that are actually conference papers.
"""
from __future__ import annotations

import re
from typing import Any, Dict, Optional, Tuple

ORDINAL_RE = re.compile(r"\b(\d+)(st|nd|rd|th)\b", re.IGNORECASE)

_LEADING_ACRONYM_YEAR_RE = re.compile(r"^([A-Z][A-Z0-9]{1,9})\s+(\d{4})\s*[-–—:]\s*")
_TRAILING_PAREN_ACRONYM_RE = re.compile(r"\s*\(([A-Z][A-Za-z0-9]{1,9})\)\s*$")
_TRAILING_DASH_ACRONYM_YEAR_RE = re.compile(r"\s*[-–—]\s*([A-Z][A-Z0-9]{1,9})\s+(\d{4})\s*$")
_ALREADY_PROCEEDINGS_STYLE_RE = re.compile(r"^(proceedings of|advances in|lecture notes)", re.IGNORECASE)


def clean_conference_container_title(raw_title: str, is_conference_entry: bool) -> Tuple[str, Optional[str], Optional[str]]:
    """Returns (cleaned_title, acronym_or_None, year_or_None).

    Only strips patterns that are structurally unambiguous (a bare
    ALLCAPS-ish token immediately next to a 4-digit year, as a prefix,
    parenthetical suffix, or dash suffix) -- never guesses at messier or
    unrecognized formatting, which should fall through to AMBIGUOUS review
    instead.
    """
    title = (raw_title or "").strip()
    if not title:
        return title, None, None

    acronym = None
    year = None

    m = _LEADING_ACRONYM_YEAR_RE.match(title)
    if m:
        acronym, year = m.group(1), m.group(2)
        title = title[m.end():].strip()

    m2 = _TRAILING_PAREN_ACRONYM_RE.search(title)
    if m2:
        acronym = acronym or m2.group(1)
        title = title[: m2.start()].strip()
    else:
        m3 = _TRAILING_DASH_ACRONYM_YEAR_RE.search(title)
        if m3:
            acronym = acronym or m3.group(1)
            year = year or m3.group(2)
            title = title[: m3.start()].strip()

    if is_conference_entry and title and not _ALREADY_PROCEEDINGS_STYLE_RE.match(title):
        title = f"Proceedings of the {title}"

    return title, acronym, year


_PUBLISHER_ACRONYM_RE = re.compile(r"^.+\(([A-Za-z][A-Za-z&]{1,6})\)\s*$")


def simplify_publisher(raw_publisher: str) -> Optional[str]:
    """"Long Name (ACRONYM)" -> "ACRONYM", uppercased (publisher acronyms are
    conventionally all-caps: IEEE, PLOS, ACM, SPIE, ...). Returns None if the
    trailing parenthetical doesn't look like a short bare acronym -- e.g.
    "Ovid Technologies (Wolters Kluwer Health)" is a different pattern
    (owner/imprint, not "Full Name (Acronym)") and is left alone.
    """
    if not raw_publisher:
        return None
    m = _PUBLISHER_ACRONYM_RE.match(raw_publisher.strip())
    if not m:
        return None
    acronym = m.group(1)
    if acronym.islower():
        return None
    return acronym.upper()


def find_venue(text: str, venues: Dict[str, Any]) -> Optional[str]:
    if not text:
        return None
    text_lower = text.lower()
    for key, cfg in venues.items():
        for alias in cfg.get("aliases", []):
            if re.search(r"\b" + re.escape(alias.lower()) + r"\b", text_lower):
                return key
    return None


def canonicalize_venue_text(raw_text: str, venue_cfg: Dict[str, Any]) -> Optional[str]:
    """Returns the canonicalized text, or None if no (confident) change applies."""
    if venue_cfg.get("use_ordinal_pattern"):
        m = ORDINAL_RE.search(raw_text)
        base_name = venue_cfg.get("canonical_base_name")
        if not m or not base_name:
            return None
        return f"Proceedings of the {m.group(0)} {base_name}"

    out = raw_text
    for old, new in (venue_cfg.get("rename_map") or {}).items():
        out = re.sub(r"\b" + re.escape(old) + r"\b", new, out, flags=re.IGNORECASE)
    return out if out != raw_text else None
