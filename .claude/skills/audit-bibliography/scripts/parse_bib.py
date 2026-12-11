"""Dependency-free BibTeX parser.

Handles brace-delimited and quote-delimited field values, including the
common Zotero-style double-brace title ({{Title}}) used to protect case.
Not a full BibTeX grammar (no @string macro expansion, no @comment
handling beyond skipping) -- built to match the entries actually found in
this project's .bib files.
"""
from __future__ import annotations

import hashlib
import json
from collections import OrderedDict
from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Entry:
    key: str
    entry_type: str
    fields: "OrderedDict[str, str]" = field(default_factory=OrderedDict)

    def get(self, name: str, default: Optional[str] = None) -> Optional[str]:
        return self.fields.get(name.lower(), default)

    def set(self, name: str, value: str) -> None:
        self.fields[name.lower()] = value

    def source_hash(self) -> str:
        payload = json.dumps(
            {"type": self.entry_type, "key": self.key, "fields": dict(self.fields)},
            sort_keys=True,
        )
        return hashlib.sha256(payload.encode("utf-8")).hexdigest()

    def to_bibtex(self) -> str:
        lines = [f"@{self.entry_type}{{{self.key},"]
        names = list(self.fields.keys())
        for i, name in enumerate(names):
            comma = "," if i < len(names) - 1 else ""
            lines.append(f"  {name} = {{{self.fields[name]}}}{comma}")
        lines.append("}")
        return "\n".join(lines)


def parse_file(path: str) -> List[Entry]:
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    return parse_string(text)


def parse_string(text: str) -> List[Entry]:
    entries: List[Entry] = []
    n = len(text)
    i = 0
    while True:
        idx = text.find("@", i)
        if idx == -1:
            break
        j = idx + 1
        while j < n and (text[j].isalnum() or text[j] == "_"):
            j += 1
        etype = text[idx + 1:j].lower()
        k = j
        while k < n and text[k] in " \t\r\n":
            k += 1
        if k >= n or text[k] not in "{(":
            i = j
            continue
        if etype in ("comment", "preamble", "string"):
            # Skip these blocks entirely; find matching close and move on.
            depth = 1
            p = k + 1
            while p < n and depth > 0:
                if text[p] == "{":
                    depth += 1
                elif text[p] == "}":
                    depth -= 1
                p += 1
            i = p
            continue
        depth = 1
        body_start = k + 1
        p = body_start
        while p < n and depth > 0:
            if text[p] == "{":
                depth += 1
            elif text[p] == "}":
                depth -= 1
            p += 1
        body_end = p - 1
        body = text[body_start:body_end]
        entries.append(_parse_entry_body(etype, body))
        i = body_end + 1
    return entries


def _parse_entry_body(etype: str, body: str) -> Entry:
    depth = 0
    comma_idx = None
    for idx, c in enumerate(body):
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
        elif c == "," and depth == 0:
            comma_idx = idx
            break
    if comma_idx is None:
        return Entry(key=body.strip(), entry_type=etype)
    cite_key = body[:comma_idx].strip()
    rest = body[comma_idx + 1:]
    fields: "OrderedDict[str, str]" = OrderedDict()
    n = len(rest)
    pos = 0
    while pos < n:
        while pos < n and rest[pos] in " \t\r\n,":
            pos += 1
        if pos >= n:
            break
        eq = rest.find("=", pos)
        if eq == -1:
            break
        name = rest[pos:eq].strip().lower()
        pos = eq + 1
        while pos < n and rest[pos] in " \t\r\n":
            pos += 1
        if pos >= n:
            break
        if rest[pos] == "{":
            d = 1
            start = pos + 1
            p = start
            while p < n and d > 0:
                if rest[p] == "{":
                    d += 1
                elif rest[p] == "}":
                    d -= 1
                p += 1
            value = rest[start:p - 1]
            pos = p
        elif rest[pos] == '"':
            start = pos + 1
            p = start
            while p < n and rest[p] != '"':
                p += 1
            value = rest[start:p]
            pos = p + 1
        else:
            start = pos
            d = 0
            p = pos
            while p < n:
                if rest[p] == "{":
                    d += 1
                elif rest[p] == "}":
                    d -= 1
                elif rest[p] == "," and d == 0:
                    break
                p += 1
            value = rest[start:p].strip()
            pos = p
        if name:
            fields[name] = value.strip()
    return Entry(key=cite_key, entry_type=etype, fields=fields)


def entries_to_bibtex(entries: List[Entry]) -> str:
    return "\n".join(e.to_bibtex() for e in entries) + "\n"
