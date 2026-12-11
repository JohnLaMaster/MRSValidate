---
name: audit-bib
description: Audit the dissertation .bib file (MyDissertation.bib) for bibliographic accuracy, retractions, and formatting consistency. Deterministic checks run in Python; Claude only adjudicates genuinely ambiguous cases. Use when the user asks to audit, check, or verify the bibliography/references/.bib file, or invokes /audit-bib.
---

# Bibliography auditor

Audits a dissertation `.bib` file against Crossref (and, once implemented,
OpenAlex/Semantic Scholar/retraction databases) without spending tokens on
the ~90% of entries that are already correct. All deterministic work
(parsing, normalization, comparison, title-casing, duplicate detection,
caching) happens in `scripts/`. You are the decision layer for the
remainder: entries the scripts could not resolve on their own.

**Never send every reference to yourself for independent web research.**
Run the script first; it does the bulk lookup and comparison locally and
tells you exactly which entries need judgment.

## Running it

All commands run from the repo root (`/home/john/Documents/Repositories/MRSValidate`).
Use the `python3.11` conda env (or `python3.9a`) -- **not** the `base` env,
which is Python 3.7 and not what this project standardizes on:

```bash
conda run -n python3.11 python .claude/skills/audit-bibliography/scripts/audit_bib.py MyDissertation.bib
```

**`MyDissertation.bib` is the real dissertation bibliography (1086 entries)
-- that's the file to run this against.** `mybibliography.bib` (256
entries) is a separate, smaller file that exists in this same repo; it was
used only to build/test this skill and is unrelated to the dissertation.
Don't assume which one the user means from "the bib file" alone if it's
ever ambiguous -- confirm, since results and corrected.bib are file-specific
(each .bib gets its own cache database; see below).

Modes (map directly to the user-facing `/audit-bib` variants):

| Command | What it does |
|---|---|
| `audit_bib.py MyDissertation.bib` | Full audit of every entry (also reuses a cached remote lookup instead of re-querying Crossref for any entry whose text hasn't changed since last time -- so re-running after a code/config change is fast, not a full re-fetch). Recorded decisions are kept -- see "Decisions across re-scans" below |
| `audit_bib.py MyDissertation.bib --changed` | Only entries whose text changed since last run (hash-based) |
| `audit_bib.py MyDissertation.bib --review` | Re-run only entries currently flagged AMBIGUOUS |
| `audit_bib.py MyDissertation.bib --dry-run` | Report proposed changes, write no files |
| `audit_bib.py MyDissertation.bib --apply` | Promote already-decided MEDIUM+ confidence changes into corrected.bib (no network calls) |
| `audit_bib.py MyDissertation.bib --prune` | On a full scan, delete cached records for keys no longer in this .bib. **Off by default and rarely needed** -- confirm with the user first; see the cache-safety note below before ever using this |
| `--limit N` | Only process the first N entries -- use this for a quick smoke test before a full run |

First run creates `.bib-audit/` (config, protected-terms list, venue
aliases, per-key overrides). **Before relying on this for a real audit**,
edit `.bib-audit/config.yaml` and replace the placeholder `crossref.mailto`
with a real address -- Crossref's polite API pool wants one, and the script
will keep warning until you do.

**Cache safety**: each source `.bib` gets its OWN SQLite cache file --
`.bib-audit/audit-<bib-filename-without-extension>.sqlite` (e.g.
`audit-MyDissertation.sqlite`) -- even though they share the same
`--state-dir` (and therefore the same config files, which genuinely should
be shared/reused). This exists because of a near-miss: auditing the smaller
test file against a shared `audit.sqlite` almost triggered automatic
deletion of ~800 real cached records belonging to `MyDissertation.bib`, mid-
session, before that was caught. Per-file db files make that specific
failure mode structurally impossible now. Never manually point `--state-dir`
at a location shared with a DIFFERENT project's `.bib-audit` in a way that
defeats this. `--prune` (off by default) deletes cache rows for keys
absent from the CURRENT run's .bib -- only intended for the case where
entries were genuinely removed from that same file's own history; confirm
with the user before using it, since a wrong assumption about which .bib is
"real" is exactly what caused the near-miss.

## What happens automatically (no LLM involvement)

- DOI normalization and resolution via Crossref.
- Title, author, year, journal, volume, issue, pages, publisher comparison
  against Crossref's record, with PASS / AUTO_CORRECT / AMBIGUOUS + a
  HIGH/MEDIUM/LOW confidence per field.
- Title-case reformatting to American title case, preserving every term in
  `.bib-audit/protected_terms.yaml` (MRI, MRS, GABA, NAA, 3T, and lowercase
  Latin terms like "vivo"/"vitro"/"al" that keep "in vivo"/"et al." lowercase
  even at a title boundary) and any citation key listed in
  `.bib-audit/title_exceptions.yaml`. Also fixes stray reference-manager
  artifacts like a space before a colon ("word : Subtitle" -> "word:
  Subtitle"). Hyphenated-compound rules (bound prefixes like "non-"/"anti-",
  first/last segment always capitalizing) are documented in
  `scripts/titlecase.py`'s docstring. A casing-preservation heuristic
  (`_has_intentional_casing`) also leaves alone any word whose *existing*
  casing looks deliberate -- a short (<=5 char) all-caps token ("TE", "CNN",
  "GAN") or genuine mixed case ("DropBlock", "ResNet", "DualGAN") -- so most
  model/method names and acronyms survive title-casing without needing to be
  individually listed in protected_terms. It only helps when the source text
  already has the right casing, though; it can't reconstruct "U-Net" from an
  all-lowercase "u-net" -- for that you still need an explicit protected_terms
  entry (checked as a whole hyphenated unit before any hyphen-splitting).
  One known false-positive: in a title that's *entirely* uppercase, a short
  real word (<=5 letters, e.g. "STUDY") can be mistaken for an acronym and
  left uppercase -- rare in practice, not worth a more complex heuristic.
- DOI/text-field TeX escaping is round-tripped correctly: a locally-escaped
  `\_`/`\&` unescapes for comparison, and diacritics convert both ways
  (`Starčuková` <-> `Star{\v{c}}ukov{\'{a}}`) via `scripts/normalize.py`'s
  `tex_to_unicode`/`unicode_to_tex` -- `apply_decision.py` auto-converts a
  plain-Unicode `--value` for you, so never hand-construct the TeX escaping.
- Venue-name canonicalization against `.bib-audit/venues.yaml`
  (`scripts/venues.py`), on ANY entry type: a straight rename-map
  substitution (e.g. the retired "NIPS" acronym -> "NeurIPS") is checked in
  `journal`/`series`/`number`/`note`/`booktitle`, since real exports stuff a
  conference nickname into all sorts of fields (`number = {Nips}` is a real
  example this catches). A venue configured with `use_ordinal_pattern`
  (currently only NeurIPS, whose real entries in this bib already cite by
  ordinal -- "Proceedings of the 34th Conference on...") gets its LOCAL
  `booktitle` fully reformatted from a fixed `canonical_base_name`, by
  extracting an ordinal already present in the text (never fabricating one --
  if none is found, flagged AMBIGUOUS instead). CVPR/MICCAI deliberately do
  NOT use this: their real sponsoring-society name genuinely changes across
  years (this bib has both "...32nd IEEE/CVF Conference..." and "...32nd IEEE
  Computer Society Conference..." for CVPR), so forcing one fixed name would
  silently destroy a real distinction -- don't add `use_ordinal_pattern` for
  a new venue without checking whether its name is actually stable.
- Conference container-title cleanup (`venues.clean_conference_container_title`,
  venue-independent, works for ANY conference regardless of `venues.yaml`):
  Crossref's `container-title` for IEEE-style (year-cited, not ordinal-cited)
  conferences commonly repeats the acronym+year as noise fore and aft, e.g.
  "ICASSP 2022 - 2022 IEEE International Conference on Acoustics, Speech and
  Signal Processing (ICASSP)". This strips that noise (only unambiguous
  structural patterns -- a bare acronym token directly adjacent to a 4-digit
  year, as prefix, parenthetical suffix, or dash suffix -- never guesses at
  messier formatting), routes the acronym+year to `series` as "ACRONYM'YY"
  instead of leaving it in journal/booktitle, and prepends "Proceedings of
  the" when the entry is a conference paper (skipped if the cleaned name
  already reads like a proceedings series, e.g. "Advances in ..."). This is
  the REMOTE-side counterpart to the venues.yaml mechanism above -- it never
  invents a name, only removes redundant Crossref-added wrapping, so it's
  safe to run unconditionally.
- Publisher-name simplification (`venues.simplify_publisher`): Crossref
  returns the formal name, e.g. "Institute of Electrical and Electronics
  Engineers (IEEE)" or "Public Library of Science (PLoS)" -- collapsed to
  just the (uppercased) acronym, "IEEE"/"PLOS". Only fires on a clean "Name
  (ACRONYM)" pattern where the parenthetical is a short bare word -- e.g.
  "Ovid Technologies (Wolters Kluwer Health)" is a different pattern (owner
  vs. imprint) and is deliberately left alone.
- `@inproceedings`/`@proceedings`/`@conference` entries get flagged
  AMBIGUOUS/LOW when `address`/`location` is missing, since there's no
  reliable local source for the city -- add real venues/aliases to
  `venues.yaml` as they come up, don't assume coverage.
- Format validation, any entry type: `year` must be exactly 4 digits,
  `volume`/`number` must be purely numeric when filled in -- stray
  punctuation/whitespace auto-corrects (HIGH), anything else (a month name
  or page range misfiled into `number`, an LNCS volume suffix, a supplement
  issue like "sup1") flags AMBIGUOUS/LOW rather than guessing, since some of
  these are legitimately non-numeric.
- `isbn`/`issn` should be the bare identifier with no hyphens or spaces --
  auto-corrects (HIGH) only when what remains after stripping them is
  unambiguously a single clean ISBN-10/ISBN-13/ISSN; a real-world `isbn`
  field (this bib, like most Mendeley/Zotero exports, sometimes dumps an
  ISSN into `isbn` for journal articles) can also hold multiple concatenated
  values with "(Print)"/"(Electronic)"/"(Linking)" annotations, or obvious
  placeholder junk ("0000000000") -- those are flagged AMBIGUOUS/LOW rather
  than mangled by a blind strip. Validity (real checksum, not just shape) is
  NOT checked -- a placeholder like "0000000000" already has no
  hyphen/space to strip, so it silently passes this specific check.
- Author comparison (`normalize.compare_authors`) already treats "Family,
  Given" (Mendeley/BibTeX convention) and "Given Family" (what Crossref
  returns) as equivalent -- a pure reordering is never flagged. When a
  multi-author entry IS flagged, don't assume it's an order problem: with
  5-10+ authors it's overwhelmingly one genuinely differing name (a typo, a
  Unicode hyphen variant, a name mis-split locally -- e.g. "Bahaei, Nasim
  Sheikh" instead of the real hyphenated surname "Sheikh-Bahaei"), and the
  check's `reason` names exactly which author position and why (surname
  differs / initials differ) rather than leaving you to diff the whole
  list by hand. Authors are never auto-corrected regardless of confidence,
  per the "never silently correct on weak fuzzy matching" policy -- always
  AMBIGUOUS, always your/the user's call.
- Multi-part works. An entry that combines several parts of one work in a
  single entry -- a title ending in a part list ("..., I, II, III") or a
  `pages` field with several comma-separated ranges -- gets a `parts` check,
  AMBIGUOUS/LOW, suggesting one entry per part (reject it with
  `apply_decision.py --field parts --reject` when the combined citation is
  intended). Part designators are parsed by `normalize.split_part_designator`:
  uppercase Roman numerals or 1-2 digit numbers at the end of the title,
  optionally after "Part"/"Pt.", so a trailing year or "7 T" never counts.
- Title-search year guard (`matching.max_year_gap` in config.yaml, default
  2, `null` disables). When an entry has no DOI, a Crossref title match more
  than that many years from the local year is NOT used -- it is almost
  always a reprint or later edition (Theil 1950 matched a 1992 Springer
  collected-works reprint, which proposed a wrong year/journal/pages/DOI for
  every part). The entry gets a `lookup` flag whose remote value starts with
  `year_gap:` and names the rejected record; cached title-search matches are
  re-judged on every scan too. DOI-resolved records are never year-gated.
- Duplicate detection across the whole file: duplicate DOI, near-duplicate
  title, AND duplicate citation KEY (the same `key` used by more than one
  `@entry{key,...}` -- a hard BibTeX bug, not just a "maybe the same paper
  twice" heuristic, since BibTeX/BibLaTeX silently keeps only one entry per
  key, so `\cite{}` for a colliding key can resolve to the wrong paper with
  no compile error. This can't be auto-fixed -- it needs a human to pick
  which entry keeps the key and update the `\cite{}` calls to match).
  Detection runs on the CORRECTED entries (after decisions), so a combined
  entry narrowed to one part by a decision is judged as that part, and DOIs
  added by the audit are checked for duplicates too. Near-identical titles
  that differ only in their part designator, by the same first author, are
  recorded as `series_parts` with status INFO (in `log.md`, not in the
  review); a combined entry next to one of its own parts stays an OPEN
  `duplicate_title`, since that part is cited twice. To dismiss any other
  near-duplicate-title pair that is deliberate, list the keys together in
  `.bib-audit/overrides.yaml`:

  ```yaml
  related_works:
    - [Smith2020a, Smith2020b]
  ```

  Those pairs become INFO `related_works` notes. Duplicate DOIs and duplicate
  keys are hard errors and are never downgraded.
- HIGH-confidence corrections are written straight into
  `<bibname>.corrected.bib` (never the original file). MEDIUM/LOW go to
  `bibliography-review.md` for you to adjudicate.
- Unchanged entries are skipped entirely on `--changed` runs, and reuse
  their cached Crossref lookup (no network call) on a plain full run too --
  re-running after editing one entry, or after a code/config change, does
  not re-query Crossref for every other entry.

## Your job: adjudicating AMBIGUOUS entries

After running the script, **read `bibliography-review.md`, not the raw
database** -- it's already filtered to just the entries needing judgment,
with the conflicting local/remote values and confidence per field. Do not
read `log.md` in full for a large audit; its "Current progress" section
lists every entry and can be long -- read its "Summary" section instead
unless you need to trace one specific key.

For each flagged field, follow the authority hierarchy before deciding:

1. Publisher / DOI registration metadata
2. Crossref (already queried by the script)
3. Specialized databases relevant to the field (e.g. Retraction Watch for
   retraction status once that check exists)
4. OpenAlex / Semantic Scholar
5. Other scholarly sources
6. General web search
7. Your own adjudication, only when sources conflict

Use WebFetch/WebSearch for steps 3-6. **Never invent metadata** -- if you
cannot find authoritative confirmation, leave the entry flagged rather than
guessing, and say so in the note.

Record every decision (including "leave as-is, evidence confirms local
value") with:

```bash
conda run -n python3.11 python .claude/skills/audit-bibliography/scripts/apply_decision.py <key> \
    --field <field> --value "<correct value>" \
    --confidence <HIGH|MEDIUM|LOW> \
    --source "<url or description of where you verified this>" \
    --note "<why>" \
    --bib MyDissertation.bib
```

This immediately regenerates `MyDissertation.corrected.bib`, `log.md`, and
`bibliography-review.md` (including the cross-entry checks) -- no need to
re-run `audit_bib.py` afterward unless you also want to re-scan other
entries. Checks that already have a decision are left out of the review.

### Decisions across re-scans

- Entry text unchanged (any full scan, `--review`, `--prune`): every
  recorded decision is kept and re-applied, so re-running after a code or
  config change never undoes adjudication.
- Entry edited (picked up by `--changed` or a full scan): rejections are
  kept when their field's check still has the same remote value as when it
  was rejected -- an edit elsewhere doesn't make a wrong remote match right.
  Accepted values are dropped and need a fresh decision, since the edit may
  have changed what the right value is.
- Renaming a citation key starts a new record with no decisions; carry a
  decision over by re-recording it under the new key, then remove the old
  record with a full scan plus `--prune`.

If two authoritative sources conflict, do not pick one silently: record the
conflict in `--note`, use `--confidence LOW`, and tell the user directly.

## Tests

Offline tests (a fake Crossref client, no network) live in `tests/`:

```bash
~/anaconda3/envs/python3.11/bin/python -m pytest .claude/skills/audit-bibliography/tests -q -p no:cacheprovider
```

## Files this produces

- `MyDissertation.corrected.bib` -- the original file is never modified in place
- `log.md` -- real-time run log (summary + per-entry status + applied diffs)
- `bibliography-review.md` -- only what needs your or the user's attention
- `.bib-audit/audit-MyDissertation.sqlite` -- full history/cache for this .bib specifically (read via `db.py` helpers if you need to inspect it directly; don't dump the whole table into context). Note "Audited so far" in `log.md` counts unique KEYS, not raw entries -- with duplicate citation keys present, that number will legitimately be lower than "References in .bib".

Use `git diff MyDissertation.bib MyDissertation.corrected.bib` (or `diff`)
to show the user a reviewable change set rather than describing it from
memory.

## Current scope vs. the full design

Implemented: parsing/normalization, Crossref lookup (with the title-search
year guard), field comparison, title-casing (+ punctuation cleanup), TeX
escaping/diacritic round-trip, duplicate DOI/title detection (series-part
and related_works aware), combined multi-part entry check, conference venue-name canonicalization +
address/city check, SQLite caching, incremental `--changed` runs,
corrected.bib + log.md + bibliography-review.md generation, Claude
adjudication workflow via `apply_decision.py`.

`.bib-audit/venues.yaml` currently only has CVPR, MICCAI, ISMRM, NEURIPS --
add more venues (with their `aliases`) as they come up in the bibliography;
don't assume a venue is covered just because the mechanism exists.

Not yet implemented (extend `scripts/` following the same pattern -- add a
`<source>.py` client, feed its result into `compare.py`, add a field to the
schema): retraction status (Retraction Watch), preprint-to-published-version
matching, OpenAlex/Semantic Scholar as secondary sources, malformed
BibTeX/entry-type checks. Mention this scope explicitly if the user asks
about any of these checks specifically -- don't imply they already run.
