# Handover: Claude Code Skill for Automated Dissertation BibTeX Auditing

## Goal

Build a **Claude Code skill** that systematically audits a doctoral dissertation `.bib` file (~900 references) for bibliographic accuracy, consistency, and dissertation-specific formatting.

The skill must be **extremely token-efficient**. Do not send all references to Claude for independent web research. Use deterministic/API-based checks first and invoke Claude only for ambiguous cases.

The tool will be run locally from an IDE via Claude Code, with access to the local project files. It must maintain a **real-time `log.md`** documenting progress, findings, corrections, and unresolved issues.

---

## Core architecture

```text
dissertation.bib
      │
      ▼
Python BibTeX parser + normalization
      │
      ├── Crossref / DOI metadata
      ├── OpenAlex
      ├── Semantic Scholar where useful
      ├── Retraction Watch / retraction sources
      ├── Publisher / conference sources when necessary
      │
      ▼
Deterministic comparison
      │
      ├── PASS
      ├── AUTO-CORRECT
      └── AMBIGUOUS
              │
              ▼
        Claude adjudication
              │
              ▼
        SQLite audit cache
              │
        ┌─────┴──────┐
        ▼            ▼
 corrected.bib    log.md
```

Claude should be the **decision layer for difficult cases**, not the primary metadata retrieval engine.

---

## Checks

For every entry, where applicable, check:

### Bibliographic metadata

- DOI exists and resolves
- DOI is correct
- title is correct
- authors are correct and in the correct order
- publication year is correct
- journal/proceedings name is correct
- volume
- issue
- pages / article number
- publisher
- publication type
- URL where relevant

### Retraction / publication status

Determine whether the work is:

```text
CLEAR
RETRACTED
EXPRESSION_OF_CONCERN
CORRECTED
WITHDRAWN
RETRACTED_AND_REPLACED
UNKNOWN
```

Retraction status must be independently checked rather than inferred from ordinary metadata.

### Preprints

Detect cases where:

```text
preprint → subsequently published paper
```

and identify the likely published version, DOI, and confidence.

Do not automatically replace a preprint unless the evidence is sufficiently strong and the configured rules permit it.

### Conference / proceedings entries

For `@inproceedings` and related entries, check:

- proceedings name
- conference/meeting name
- conference number
- ordinal formatting
- city
- country where desired
- publisher
- publication year
- series name
- series formatting
- DOI
- authors
- title

The user will provide a **non-comprehensive canonical venue list**. The system must support aliases and canonical names.

Example configuration concept:

```yaml
venues:
  MICCAI:
    canonical_name: "..."
    aliases:
      - "MICCAI"
      - "..."
    publisher: "Springer"

  ISMRM:
    canonical_name: "..."
    aliases:
      - "..."
```

Do not invent missing conference metadata.

---

## Title capitalization

All dissertation BibTeX titles should follow a consistent **American title-case policy**.

Implement this primarily as a deterministic formatter rather than asking Claude to capitalize 900 titles individually.

The system must preserve scientific terminology and capitalization, including acronyms and domain-specific terms.

Maintain a configurable protected-term dictionary, e.g.:

```yaml
protected_terms:
  - MRI
  - MRS
  - MRSI
  - fMRI
  - AI
  - CNN
  - GABA
  - GSH
  - NAA
  - NAAG
  - 2-HG
  - 3T
  - 7T
```

The exact list should be configurable and expanded during auditing.

Maintain an exceptions file for titles that must be preserved exactly.

Never silently lowercase scientific acronyms or proper nouns.

---

## Important comparison rules

Normalize metadata before comparison.

Examples:

```text
https://doi.org/10.xxxx/abc
doi:10.xxxx/abc
10.xxxx/abc
```

should compare as the same DOI.

Author comparison should tolerate:

```text
LaMaster, John T.
John T. LaMaster
LaMaster JT
```

but should distinguish:

- missing authors
- additional authors
- changed author order
- genuinely ambiguous matches

Use statuses such as:

```text
MATCH
LIKELY_MATCH
PARTIAL_MATCH
MISMATCH
UNKNOWN
```

Never silently "correct" metadata based on weak fuzzy matching.

---

## Authority hierarchy

Use an explicit source hierarchy.

Prefer:

1. Publisher / DOI registration metadata
2. Crossref
3. Specialized authoritative databases
4. OpenAlex / Semantic Scholar
5. Other scholarly sources
6. General web search
7. Claude adjudication when sources conflict

Claude must **not invent metadata**.

When sources disagree, preserve the conflicting evidence and explain the decision.

---

## Token-efficiency requirements

This is critical.

### Do NOT do:

```text
for each reference:
    send entire reference to Claude
    ask Claude to search the web
```

### Instead:

```text
1. Parse all entries locally.
2. Extract DOIs and identifiers.
3. Query metadata APIs in batches where possible.
4. Cache all responses.
5. Perform deterministic comparisons locally.
6. Automatically resolve obvious cases.
7. Send only ambiguous cases to Claude.
8. Cache Claude's decision.
```

If 900 references contain 850 unambiguous DOI matches, Claude should not need to process those 850 individually.

Only exceptions should consume significant LLM context.

---

## Persistent cache

Use SQLite.

Suggested structure:

```text
.bib-audit/
├── audit.sqlite
├── config.yaml
├── venues.yaml
├── title_rules.yaml
├── protected_terms.yaml
├── overrides.yaml
└── evidence/
```

Each citation should have:

- citation key
- source hash
- last audit timestamp
- metadata retrieved
- source provenance
- check results
- Claude decision if applicable
- confidence
- status
- proposed changes
- applied changes

If a BibTeX entry has not changed, do not repeat expensive checks unnecessarily.

Support targeted rechecking of stale information such as retraction status.

---

## `log.md`

Maintain a human-readable real-time log.

Example:

```markdown
# Bibliography Audit Log

Last run: YYYY-MM-DD HH:MM

## Summary

- References scanned: 913
- Passed: 781
- Automatically corrected: 82
- Claude review: 41
- Unresolved: 9
- Retractions: 1
- Preprints subsequently published: 14

## Current progress

[123/913] Smith2023 — PASS
[124/913] Jones2022 — REVIEW REQUIRED
```

For each issue, record:

- citation key
- check
- original value
- verified value
- source
- confidence
- action
- timestamp

For changes, use a diff:

```diff
- title = {deep learning for MRI reconstruction}
+ title = {Deep Learning for MRI Reconstruction}
```

Write to the log **during execution**, not only at the end.

---

## Output files

Do not overwrite the original `.bib` by default.

Generate:

```text
dissertation.corrected.bib
bibliography-review.md
log.md
```

Use git so all modifications are independently reviewable.

Support:

```text
/audit-bib
```

Full audit.

```text
/audit-bib --changed
```

Audit only new/modified entries.

```text
/audit-bib --review
```

Process only unresolved/ambiguous cases.

```text
/audit-bib --dry-run
```

Report proposed changes without modifying the BibTeX.

```text
/audit-bib --apply
```

Apply only changes meeting the configured confidence threshold.

---

## Safety / conservatism

The system should favor **flagging uncertainty over making a questionable correction**.

Suggested policy:

```text
HIGH confidence
    → automatic correction permitted

MEDIUM confidence
    → Claude review / manual review

LOW confidence
    → flag only

CONFLICTING AUTHORITATIVE SOURCES
    → never silently resolve
```

Every automatic change must have provenance.

---

## Additional checks worth implementing

Also detect:

- duplicate DOI
- duplicate title
- same publication under multiple citation keys
- preprint + published article both present
- conference paper + journal extension
- incorrect BibTeX entry type
- missing DOI where one is readily available
- malformed DOI
- malformed BibTeX
- inconsistent journal/proceedings naming
- inconsistent publisher naming
- inconsistent series naming
- inconsistent conference-number formatting
- inconsistent city/country formatting

---

## Suggested project structure

```text
project/
├── dissertation.bib
├── dissertation.corrected.bib
├── bibliography-review.md
├── log.md
├── CLAUDE.md
│
└── .claude/
    └── skills/
        └── audit-bibliography/
            ├── SKILL.md
            ├── scripts/
            │   ├── parse_bib.py
            │   ├── audit_bib.py
            │   ├── crossref.py
            │   ├── openalex.py
            │   ├── semantic_scholar.py
            │   ├── retractions.py
            │   ├── preprints.py
            │   ├── titlecase.py
            │   ├── compare.py
            │   └── render_log.py
            │
            └── schemas/
                └── audit.schema.json
```

Keep the actual skill instructions short. Put implementation logic in Python and dissertation-specific rules in configuration files.

---

## First implementation milestone

Build a minimal working version that can:

1. Parse the `.bib`.
2. Normalize entries.
3. Query DOI/Crossref metadata.
4. Compare title/authors/year/journal/publisher/DOI.
5. Apply title capitalization.
6. Detect obvious duplicate DOI/title entries.
7. Produce `dissertation.corrected.bib`.
8. Produce a real-time `log.md`.
9. Store results in SQLite.
10. Run incrementally so unchanged entries are not reprocessed.

Then add:

- conference/proceedings verification
- retraction checking
- preprint → publication matching
- specialized venue rules
- Claude adjudication
- broader publisher/web verification.

The implementation should be **modular**, so additional verification sources can be added without redesigning the pipeline.