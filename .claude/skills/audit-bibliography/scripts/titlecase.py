"""Deterministic American title-case formatter.

Never sent to Claude per-title -- this runs locally against every entry.
Protected terms (acronyms, domain vocabulary, and lowercase Latin terms
like "vivo"/"vitro"/"al") are preserved verbatim regardless of position;
everything else follows standard American title case (minor words
lowercase unless first/last word or after a colon).

Lowercase Latin phrases ("in vivo", "in vitro", "in situ", "ex vivo", "in
silico", "et al.") don't need dedicated phrase-matching: "in"/"ex"/"et" are
either already minor words or added as protected lowercase terms, and their
second half ("vivo", "vitro", "situ", "silico", "al") is a protected
lowercase term too -- see DEFAULT_PROTECTED_TERMS in audit_bib.py. A
protected term's stored casing always wins, at any position, including
first/last word of the title -- that's what makes a *lowercase* protected
entry force lowercase even where the position rule would otherwise
capitalize it.

Hyphenated compounds: the rule used here (documented because style guides
disagree) treats the compound like a miniature title of its own -- the
FIRST and LAST segments always capitalize (protected terms still win), and
any strictly-internal segment lowercases if it's a minor word, capitalizes
otherwise -- EXCEPT a segment immediately after a bound prefix ("anti",
"non", "pre", "re", "sub", ...) is always forced lowercase regardless of
position, since "anti-inflammatory" is one semantic unit, not "anti" + a
standalone word "inflammatory". This is why:
  - "state-of-the-art"   -> "State-of-the-Art"   (of/the internal, minor -> lowercase)
  - "up-to-date"          -> "Up-to-Date"         (up/date are the outer words -> both capitalize)
  - "mother-in-law"       -> "Mother-in-Law"      (in is internal, minor -> lowercase)
  - "non-invasive"        -> "Non-invasive"       (bound prefix overrides the last-segment rule)
"""
from __future__ import annotations

import re
from typing import Dict, Iterable, List

MINOR_WORDS = {
    "a", "an", "and", "as", "at", "but", "by", "for", "if", "in", "nor",
    "of", "on", "or", "per", "so", "the", "to", "up", "vs", "vs.", "via", "yet",
}

# Prefixes that don't stand alone as a word when hyphenated -- the segment
# after one of these is always lowercase, never subject to the normal
# capitalize-by-default rule. Edit this list directly; it's not yaml-driven
# (same as MINOR_WORDS).
BOUND_PREFIXES = {
    "anti", "bi", "co", "de", "ex", "inter", "intra", "mid", "mis", "multi",
    "non", "over", "post", "pre", "pro", "pseudo", "re", "semi", "sub",
    "super", "trans", "un", "under",
}

_WORD_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9'\-]*")

# A short all-caps token ("TE", "CNN", "GAN") is almost always a deliberate
# acronym, not an artifact of an all-caps title -- ALL_CAPS_MAX_LEN is the
# length cutoff past which an all-uppercase word is instead assumed to be
# title-wide caps noise (e.g. "MAGNETIC") that SHOULD be normalized.
ALL_CAPS_MAX_LEN = 5


def _has_intentional_casing(core: str) -> bool:
    """True if core's existing casing looks deliberate and should be left
    untouched rather than forced through capitalize-first/lowercase-rest.

    Catches two shapes without needing every term in protected_terms:
      - a short all-caps acronym: TE, CNN, GAN, SNR
      - genuine internal/mixed case: DropBlock, ResNet, DualGAN, PHU (in
        PHU-NET, once split on the hyphen)
    A long all-caps word (len > ALL_CAPS_MAX_LEN) is treated as ordinary
    title-wide caps noise, not an acronym, and IS normalized -- e.g. a title
    that arrived as "...FOR MAGNETIC RESONANCE..." still gets fixed.
    """
    if core.islower():
        return False
    if core.isupper():
        return len(core) <= ALL_CAPS_MAX_LEN
    return core != core[:1].upper() + core[1:].lower()


def build_protected_map(protected_terms: Iterable[str]) -> Dict[str, str]:
    return {t.lower(): t for t in protected_terms}


_MULTI_SPACE_RE = re.compile(r"\s+")
_SPACE_BEFORE_COLON_RE = re.compile(r"\s+:")


def clean_title_punctuation(title: str) -> str:
    """Fixes common reference-manager import artifacts -- chiefly Mendeley's
    habit of leaving a stray space before a colon ("word : Subtitle" instead
    of "word: Subtitle") -- plus collapsing any run of whitespace. Pure
    spacing cleanup; never touches casing or wording.
    """
    t = _MULTI_SPACE_RE.sub(" ", title).strip()
    return _SPACE_BEFORE_COLON_RE.sub(":", t)


def _split_core(word: str):
    m = re.match(r"^([A-Za-z0-9']+)(.*)$", word)
    return m.groups() if m else (word, "")


_FULL_WORD_RE = re.compile(r"^([A-Za-z0-9][A-Za-z0-9'\-]*)(.*)$")


def _cased_word(word: str, protected: Dict[str, str], force_cap: bool) -> str:
    # Check the WHOLE word (hyphens included) against protected_terms first,
    # so an explicit hyphenated entry like "U-Net" or "PHU-NET" wins outright
    # -- otherwise the hyphen-split logic below only ever checks individual
    # segments ("u", "net"), which a combined "u-net" key would never match.
    whole = _FULL_WORD_RE.match(word)
    if whole:
        whole_core, whole_trailing = whole.groups()
        if whole_core.lower() in protected:
            return protected[whole_core.lower()] + whole_trailing

    if "-" in word:
        pieces = word.split("-")
        last_i = len(pieces) - 1
        out_pieces: List[str] = []
        prev_core_lower = None
        for i, piece in enumerate(pieces):
            core, _trailing = _split_core(piece)
            core_lower = core.lower()
            if core_lower in protected:
                cased = _cased_word(piece, protected, True)  # protected term wins regardless
            elif i > 0 and prev_core_lower in BOUND_PREFIXES:
                cased = core_lower + _trailing
            elif i == 0 or i == last_i:
                # The first and last segments of a hyphenated compound act like
                # a title's own boundary words -- always capitalize -- which is
                # why "up-to-date" and "state-of-the-art" both capitalize their
                # outer words and lowercase only the strictly internal one(s).
                cased = _cased_word(piece, protected, True)
            else:
                cased = _cased_word(piece, protected, False)
            out_pieces.append(cased)
            prev_core_lower = core_lower
        return "-".join(out_pieces)

    core_match = re.match(r"^([A-Za-z0-9']+)(.*)$", word)
    if not core_match:
        return word
    core, trailing = core_match.groups()

    if core.lower() in protected:
        return protected[core.lower()] + trailing

    if not force_cap and core.lower() in MINOR_WORDS:
        return core.lower() + trailing

    if _has_intentional_casing(core):
        return core + trailing

    return core[:1].upper() + core[1:].lower() + trailing


def to_title_case(title: str, protected_terms: Iterable[str]) -> str:
    protected = build_protected_map(protected_terms)
    words = title.split(" ")
    out: List[str] = []
    for i, word in enumerate(words):
        if word == "":
            out.append(word)
            continue
        is_first = i == 0
        is_last = i == len(words) - 1
        after_colon = i > 0 and out and out[-1].endswith(":")
        out.append(_cased_word(word, protected, force_cap=is_first or is_last or after_colon))
    return " ".join(out)
