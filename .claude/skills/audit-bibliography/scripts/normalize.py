"""Normalization + fuzzy comparison helpers for DOIs, authors, and titles."""
from __future__ import annotations

import difflib
import re
import unicodedata
from typing import Any, Dict, List, Optional, Tuple

_DOI_PREFIX_RE = re.compile(r"^\s*(https?://(dx\.)?doi\.org/|doi:\s*)", re.IGNORECASE)
_BRACE_RE = re.compile(r"[{}]")
_TEX_ESCAPES = {r"\&": "&", r"\%": "%", r"\_": "_", r"\$": "$", "~": " ", r"\textquotesingle{}": "'"}

# --- TeX diacritic <-> Unicode conversion -----------------------------------
# BibTeX/LaTeX source (when not using a UTF-8-native biblatex backend) needs
# accented letters written as commands, e.g. "Starcukova" -> "Star{\v{c}}ukov{\'{a}}".
# tex_to_unicode() is used for COMPARISON (so a locally-escaped name matches an
# API's plain Unicode text); unicode_to_tex() is used when WRITING a value that
# originated as plain Unicode (e.g. from Crossref) into a corrected .bib field.

_ACCENT_CMD_TO_COMBINING = {
    "'": "\u0301", "`": "\u0300", "^": "\u0302", "~": "\u0303",
    '"': "\u0308", "v": "\u030C", "c": "\u0327", "=": "\u0304",
    ".": "\u0307", "r": "\u030A", "k": "\u0328", "H": "\u030B",
    "u": "\u0306",
}
_COMBINING_TO_ACCENT_CMD = {v: k for k, v in _ACCENT_CMD_TO_COMBINING.items()}

# Letters that aren't base+combining-mark under Unicode NFD decomposition, so
# they need a direct lookup instead (both directions).
_DIRECT_LATEX_TO_UNICODE = {
    "o": "\u00F8", "O": "\u00D8",    # ø  Ø
    "ae": "\u00E6", "AE": "\u00C6",  # æ  Æ
    "oe": "\u0153", "OE": "\u0152",  # œ  Œ
    "ss": "\u00DF",                  # ß
    "l": "\u0142", "L": "\u0141",    # ł  Ł
    "dj": "\u0111", "DJ": "\u0110",  # đ  Đ
}
_UNICODE_TO_DIRECT_LATEX = {v: k for k, v in _DIRECT_LATEX_TO_UNICODE.items()}

# Characters that need a backslash in BibTeX/LaTeX source (e.g. a DOI or
# journal name containing "_" or "&"), unescaped for comparison / re-escaped
# when writing a value sourced from plain-text API output.
_ESCAPE_SPECIAL_CHARS = {"&": r"\&", "%": r"\%", "_": r"\_", "$": r"\$", "#": r"\#"}
_UNESCAPE_SPECIAL_CHARS = {v: k for k, v in _ESCAPE_SPECIAL_CHARS.items()}

_ACCENT_RE = re.compile(
    r"\\([\'`^~\"vcrkH=.])\{\\?([ij]|[a-zA-Z])\}"
    r"|\\([\'`^~\"vcrkH=.])(?!\{)([a-zA-Z])(?![a-zA-Z])"
)
_DIRECT_MACRO_RE = re.compile(r"\\(ae|AE|oe|OE|ss|dj|DJ|o|O|l|L)\{\}")


def _accent_replace(m: "re.Match") -> str:
    cmd = m.group(1) or m.group(3)
    letter = m.group(2) or m.group(4)
    combining = _ACCENT_CMD_TO_COMBINING.get(cmd)
    if combining is None:
        return m.group(0)
    return unicodedata.normalize("NFC", letter + combining)


def tex_to_unicode(s: str) -> str:
    """Best-effort: TeX accent commands + escaped punctuation -> plain Unicode.

    Self-contained (also strips the protective brace pair BibTeX conventionally
    wraps around each converted accent command, e.g. "{\\v{c}}" -> "c" -> "č",
    not just "{c}") -- callers should not need a separate brace-stripping pass
    for this to round-trip with unicode_to_tex().
    """
    out = _ACCENT_RE.sub(_accent_replace, s)
    out = _DIRECT_MACRO_RE.sub(lambda m: _DIRECT_LATEX_TO_UNICODE.get(m.group(1), m.group(0)), out)
    for esc, plain in _UNESCAPE_SPECIAL_CHARS.items():
        out = out.replace(esc, plain)
    return _BRACE_RE.sub("", out)


def unicode_to_tex(s: str) -> str:
    """Reverse of tex_to_unicode(): plain Unicode -> TeX-safe BibTeX source.

    Only apply this to text that originated as plain Unicode (e.g. an API
    response) and is about to be written into a .bib field -- never to text
    already read from the .bib file, which may already be TeX-escaped.
    """
    out_chars: List[str] = []
    for ch in s:
        if ch in _UNICODE_TO_DIRECT_LATEX:
            out_chars.append("\\" + _UNICODE_TO_DIRECT_LATEX[ch] + "{}")
            continue
        decomp = unicodedata.normalize("NFD", ch)
        if len(decomp) >= 2:
            base, marks = decomp[0], decomp[1:]
            piece = base
            ok = True
            for mark in marks:
                cmd = _COMBINING_TO_ACCENT_CMD.get(mark)
                if cmd is None:
                    ok = False
                    break
                piece = "{\\%s{%s}}" % (cmd, piece)
            out_chars.append(piece if ok else ch)
        else:
            out_chars.append(ch)
    result = "".join(out_chars)
    for plain, esc in _ESCAPE_SPECIAL_CHARS.items():
        result = result.replace(plain, esc)
    return result


def normalize_doi(doi: Optional[str]) -> Optional[str]:
    if not doi:
        return None
    d = tex_to_unicode(doi.strip())
    d = _DOI_PREFIX_RE.sub("", d)
    d = d.strip().rstrip(".").strip()
    return d.lower() or None


def unwrap_braces(value: str) -> str:
    """Strip a fully-spanning outer {...} wrap, repeatedly.

    BibTeX field values commonly get an extra brace layer as a
    case-protection idiom (Zotero-style `title = {{Some Title}}`). The
    parser keeps that layer as literal content (it's the correct raw
    parse), so anything treating the value as plain text must unwrap it
    first -- otherwise a leading '{' breaks word-boundary logic like
    title-casing.
    """
    v = value.strip()
    while len(v) >= 2 and v[0] == "{" and v[-1] == "}":
        depth = 0
        fully_spans = True
        for i, c in enumerate(v):
            if c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
                if depth == 0 and i != len(v) - 1:
                    fully_spans = False
                    break
        if fully_spans and depth == 0:
            v = v[1:-1].strip()
        else:
            break
    return v


def strip_tex(s: str) -> str:
    out = tex_to_unicode(s)
    out = _BRACE_RE.sub("", out)
    for k, v in _TEX_ESCAPES.items():
        out = out.replace(k, v)
    return re.sub(r"\s+", " ", out).strip()


def normalize_title_for_compare(title: str) -> str:
    t = strip_tex(title).lower()
    t = re.sub(r"[^a-z0-9 ]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def title_similarity(a: str, b: str) -> float:
    na, nb = normalize_title_for_compare(a), normalize_title_for_compare(b)
    if not na or not nb:
        return 0.0
    return difflib.SequenceMatcher(None, na, nb).ratio()


# Trailing part designator of a multi-part work, e.g. "... Analysis. II",
# "..., Part 3", or a combined list "..., I, II, III". Roman numerals must be
# uppercase and plain numbers at most two digits, so a title ending in a year
# ("... in 2019") or a lowercase word is never mistaken for a part number.
_PART_TOKEN = r"(?:[IVX]{1,5}|\d{1,2})"
_PART_LIST_SEP = r"\s*(?:,|&|\band\b)\s*"
_PART_SUFFIX_RE = re.compile(
    rf"(?:[,.:;]\s*|\s+)(?:(?i:part|pt\.?)\s*)?({_PART_TOKEN}(?:{_PART_LIST_SEP}{_PART_TOKEN})*)\s*\.?$"
)


def split_part_designator(title: str) -> Tuple[str, List[str]]:
    """Returns (base_title, [part, ...]) for a title ending in a part
    designator, or (title, []) when there is none. A combined entry such as
    "Method, I, II, III" returns all three parts."""
    t = strip_tex(title or "")
    m = _PART_SUFFIX_RE.search(t)
    if not m:
        return t, []
    parts = [p for p in re.split(_PART_LIST_SEP, m.group(1)) if p]
    return t[: m.start()].strip(), parts


def split_bibtex_authors(raw: str) -> List[str]:
    if not raw:
        return []
    raw = strip_tex(raw)
    parts = re.split(r"\s+\band\b\s+", raw, flags=re.IGNORECASE)
    return [p.strip() for p in parts if p.strip()]


SURNAME_PARTICLES = {
    "de", "van", "von", "der", "den", "la", "le", "du", "das", "dos",
    "di", "el", "al", "bin", "ibn", "ter", "ten", "van't",
}

# Crossref/API author names occasionally use a Unicode hyphen variant
# (U+2010 HYPHEN, U+2011 NON-BREAKING HYPHEN, U+2012 FIGURE DASH, U+2013 EN
# DASH) where a hyphenated name would normally have a plain ASCII "-". Left
# alone, this makes a genuinely-matching hyphenated surname (or given name)
# compare as different text. Normalize before any comparison.
_UNICODE_HYPHENS_RE = re.compile("[‐‑‒–]")


def _normalize_hyphens(s: str) -> str:
    return _UNICODE_HYPHENS_RE.sub("-", s)


def parse_author_name(s: str) -> Tuple[str, List[str]]:
    """Returns (last_name_lower, [first_initial_lower, ...]).

    Handles both "Family, Given" (BibTeX convention) and "Given Family"
    (the form most APIs, including Crossref, return) -- including
    lowercase-particle surnames like "de Graaf" or "van der Berg" in the
    no-comma form, where a naive last-token split would only capture
    "Graaf"/"Berg".
    """
    s = _normalize_hyphens(s).strip().strip(",")
    if "," in s:
        last, first = s.split(",", 1)
    else:
        toks = s.split()
        if len(toks) <= 1:
            return s.lower(), []
        i = len(toks) - 1
        surname_toks = [toks[i]]
        i -= 1
        while i >= 0 and toks[i].lower() in SURNAME_PARTICLES:
            surname_toks.insert(0, toks[i])
            i -= 1
        last = " ".join(surname_toks)
        first = " ".join(toks[: i + 1])
    last = last.strip().lower()
    initials = [w[0].lower() for w in re.split(r"[\s.]+", first.strip()) if w]
    return last, initials


def compare_authors(local_raw: str, remote_names: List[str]) -> "Dict[str, Any]":
    """remote_names: list of "Given Family" strings from an API.

    Returns {
        "verdict": one of MATCH, LIKELY_MATCH, PARTIAL_MATCH, MISMATCH, UNKNOWN,
        "local_count": int, "remote_count": int,
        "mismatches": [{"position": int|None, "local": str, "remote": str, "reason": str}, ...],
    }
    A pure "Family, Given" <-> "Given Family" reordering (the common
    Mendeley-vs-Crossref case) matches with zero entries in "mismatches" --
    with many authors, a single genuinely differing name (a typo, a
    mis-split hyphenated surname, ...) is what actually drives a
    PARTIAL_MATCH verdict, and "mismatches" says exactly which one and why,
    instead of leaving the caller to diff the whole list by hand.
    """
    local = split_bibtex_authors(local_raw)
    result: Dict[str, Any] = {"local_count": len(local), "remote_count": len(remote_names), "mismatches": []}
    if not local or not remote_names:
        result["verdict"] = "UNKNOWN"
        return result

    local_parsed = [parse_author_name(a) for a in local]
    remote_parsed = [parse_author_name(_normalize_hyphens(a)) for a in remote_names]

    if len(local_parsed) != len(remote_parsed):
        local_lasts = {l for l, _ in local_parsed}
        remote_lasts = {l for l, _ in remote_parsed}
        overlap = local_lasts & remote_lasts
        result["verdict"] = "MISMATCH" if not overlap else "PARTIAL_MATCH"
        result["mismatches"].append({
            "position": None, "local": " and ".join(local), "remote": " and ".join(remote_names),
            "reason": f"{len(local)} local author(s) vs {len(remote_names)} remote -- different count",
        })
        return result

    surname_mismatch = False
    exact = 0
    likely = 0
    for i, ((l_last, l_init), (r_last, r_init)) in enumerate(zip(local_parsed, remote_parsed)):
        if l_last != r_last:
            surname_mismatch = True
            result["mismatches"].append({
                "position": i, "local": local[i], "remote": remote_names[i],
                "reason": f'surname differs: "{l_last}" vs "{r_last}"',
            })
            continue
        if l_init and r_init:
            shorter, longer = (l_init, r_init) if len(l_init) <= len(r_init) else (r_init, l_init)
            if shorter == longer[: len(shorter)]:
                exact += 1
            else:
                likely += 1
                result["mismatches"].append({
                    "position": i, "local": local[i], "remote": remote_names[i],
                    "reason": f"given-name initials differ: {''.join(l_init)} vs {''.join(r_init)}",
                })
        else:
            likely += 1

    if surname_mismatch:
        result["verdict"] = "PARTIAL_MATCH"
    elif exact == len(local_parsed):
        result["verdict"] = "MATCH"
    elif exact + likely == len(local_parsed):
        result["verdict"] = "LIKELY_MATCH"
    else:
        result["verdict"] = "PARTIAL_MATCH"
    return result
