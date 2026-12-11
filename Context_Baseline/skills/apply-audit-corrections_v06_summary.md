# `apply-audit-corrections` v06 — Summary

Summary of the content, structure and flow of `apply-audit-corrections_v06.skill`, the English
line of the skill (formerly `aplicar-correcciones-auditoria`, Spanish, up to v05).

## Purpose

Applies to a Markdown document (or one convertible to Markdown) the corrections from a
**coherence and consistency audit**: contradictions, mismatched data or terms, broken
references, ambiguities, numbering/format issues and omissions that break coherence. It extracts
findings from a report in any format, checks each against the real document, groups them by root
cause, decides and logs every correction with evidence, applies minimal patches through a script
and verifies the result. Output: the corrected document plus a decision log the person can adjust
with short instructions (`D-03: choose option B`). Non-coherence observations are *out of scope*.

## Package structure

```
apply-audit-corrections/
├── SKILL.md                         # Procedure (315 lines)
├── references/
│   ├── formats.md                   # patches.json schema (v5) + decisions.md template + worked example
│   └── finding-extraction.md        # Recognising findings in tables, lists, prose
└── scripts/
    └── apply_patches.py             # Validates, counts and applies patches
```

## Principles

| Principle | Meaning |
|---|---|
| The audit is evidence, not authority | Every finding is checked against the actual text. |
| Ask only at the start | One batch of questions before touching anything; afterwards decide and log. Every decision and diagnosis must be reversible with a short instruction. |
| Minimal changes | Fix what the finding points to plus its propagation; nothing else. |
| Full traceability | finding → decision → patch → result, IDs F-01, G-01, D-01, P-01. |
| The original is never touched | The corrected file is always regenerated from original + `patches.json`. |

## Vocabulary

| Term | Values |
|---|---|
| class | contradiction · inconsistent term · broken reference · divergent data · omission · ambiguity · numbering or format · other |
| severity | critical · high · medium · low |
| diagnosis | confirmed · partial · false positive · duplicate · already fixed · out of scope · not locatable · incomplete |
| extent | point · local · cross-cutting |
| resolution | direct · with decision · manual edit (adjustment only) |
| confidence | high · medium · low |
| origin | skill · person · manual-edit |
| mode | full correction · adjustment |
| match | unique · all |
| status | active · void |
| result | resolved · partially resolved · pending · not corrected · not applicable |

Three log lines record what the person asked, each with one meaning:
`Other (person): <value>` (a choice, propagated), `Wording (person)` (rewording of one patch; data
and choice unchanged), `Exception (person)` (one location keeps a value different from the choice).

## Inputs and outputs

- **Inputs:** the document (non-Markdown converted with `pandoc … -t gfm` or
  `pdftotext -layout -nopgbrk` into `<base>.original.md`), the audit report in any format,
  optional sources of truth and instructions.
- **Outputs:** `<base>.corrected.md`, `<base>.decisions.md`, `<base>.patches.json`
  (patches + `record`), and `<base>.original.md` if converted.

## Question gate (one moment per run)

- **Full correction** (after A1): no recognisable findings; an incomplete finding; ≥ ⅓ of locatable
  findings not found (different version); an inconsistent report.
- **Adjustment** (step 1): missing original or `patches.json` (stop); missing `decisions.md`
  (rebuild); manual edits (kept by default); ambiguous instruction (not applied by default):
  content instruction mapping to 0 or several decisions, `do not correct` on a finding whose group
  has other (non-duplicate) findings, patch replacement that changes the unified datum, `correct`
  whose correction cannot be derived, `correct` of a whole-decision "do not correct" with no prior
  choice in history, choosing an option of a rebuilt decision.
- No-ops (logged, no question): `do not correct` on an already uncorrected finding; `correct` on a
  duplicate whose original is resolved. Instructions on a duplicate apply to the finding it
  duplicates.

## Full-correction flow

```
A. Understand ─► B. Decide ─► C. Correct ─► D. Close
```

- **A1** Extract findings (own audit ID ⇒ own finding), locate with `grep -n -F`, retry
  case-insensitive on a 3–6 word fragment, then by section. Evaluate the question gate.
- **A2** Diagnose against the real text. *Incomplete vs out of scope*: if it asks for something
  other than coherence → out of scope; if it is about coherence but lacks what/where → incomplete
  (would an answer lead to a coherence patch?).
- **A3** Group by root cause; record *same text* and *dependency* relations.
- **A4** Classify severity, extent, resolution.
- **B1–B3** Formulate options; resolve by authority (person → sources → document → audit →
  least impact, not for critical). Ties fall to level 5, else `[PENDING: A or B]`. Critical
  groups unresolved by levels 1–4 get `[PENDING]` everywhere. Direct decisions: rationale by
  authority level or uniqueness evidence, never level 5. Review first = critical without high
  confidence, low confidence, any `[PENDING]`.
- **C1** Plan patches (verbatim `find`, minimal change, full propagation, `all` only without
  exceptions, merge same-text patches).
- **C2** `--check`, plus coverage, **propagation counted in the result before applying**
  (`apply_patches.py ORIGINAL PATCHES --count "old value"`), side effects, fidelity.
- **C3** Apply with `--output` and `--diff`.
- **D1** Result per finding, `--count` on the corrected file, single-value check (except
  `[PENDING]` and person exceptions, recorded or rebuilt), regressions. One correction round,
  which **never undoes a person decision, patch or exception**; a conflict becomes pending with a
  warning.
- **D2** Write the log and the full `record`; short final message.

## Adjustment flow

1. Gather inputs, regenerate and diff to detect manual edits, map instructions, evaluate the gate.
2. Integrate manual edits as *manual edit* decisions and `manual-edit` patches.
3. Update decisions: own value → `Other (person)`; wording-only patch text → `Wording (person)`
   (choice never changes); data-changing patch text → ask (location exception vs whole datum);
   `F-xx: correct` → re-diagnose a skill diagnosis, follow the original for a duplicate, undo a
   location exclusion, or restore the previous choice of a whole-decision "do not correct";
   do not correct → void patches, or a location `Exception (person)`.
4. Recompute patches (void + replace, never modify; keep covering unaffected decisions).
5. Repeat C2, C3, D1; update the log, history and `record`; D2.

## Reference files

- **`formats.md`** — worked example (telework policy: 5 findings, 3 groups, 3 decisions,
  6 patches); `patches.json` schema **version 5**: patch fields (`id`, `decisions`, `findings`,
  `find`, `replace`, `match`, `expected`, `status`, `origin`, `location`, `note`) and `record`
  (`findings` with `by` when not corrected, `groups`, `decisions` with `exceptions` of type
  `location`/`wording`, `history`); Spanish legacy keys accepted; `decisions.md` template;
  adjustment examples (choose option, do not correct, ambiguous location exclusion and its
  reversal with `F-05: correct`, wording change, data-changing single-patch replacement,
  `F-04: correct` on a false positive, manual edit).
- **`finding-extraction.md`** — fields, recognition per format, non-findings, the
  incomplete/out-of-scope rule.
- **`apply_patches.py`** — `--check`; `--count` on the original or, with a patch file, on the
  result in memory; `--output`/`--diff`. Lines split only at `\n` (page breaks `\f` and Unicode
  separators no longer shift the text shown or the diff). Keeps CRLF/LF per line, refuses to
  overwrite the original or the patch file, accepts Spanish legacy keys and values.

## Changes from v05

| Finding | Change |
|---|---|
| 4 (high) | `record` stores exceptions, wording lines, who left a finding uncorrected and the history (schema 5); reconstruction without `record` treats adjustment traces as person exceptions "(rebuilt)"; D1's correction round never undoes person decisions. |
| 1 | Script splits lines only at `\n` (correct text in `--count` and correct diff hunks with `\f`); `pdftotext -nopgbrk`. |
| 2 | Two-question rule to separate incomplete from out of scope (SKILL A2 and extraction guide). |
| 3 | `Other (person)` reserved for data values; new `Wording (person)` line; definitions of the three lines. |
| 5 | Duplicates in adjustment defined; `F-xx: correct` reverses a person's location exclusion or whole-decision "do not correct". |
| 7 | `--count` with a patch file counts in the result without writing; C2 uses it. |
