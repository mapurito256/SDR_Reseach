# `aplicar-correcciones-auditoria` v05 — Summary

Summary of the content, structure and flow of `aplicar-correcciones-auditoria_v05.skill`.
The skill itself is written in Spanish; terms in *italics* are the skill's own Spanish vocabulary.

## Purpose

Applies to a Markdown document (or one convertible to Markdown) the corrections from a
**coherence and consistency audit**: contradictions, mismatched data or terms, broken
references, ambiguities, numbering/format issues and omissions that break coherence.

It extracts findings from an audit report in any format (table, list, prose), checks each one
against the real document, groups them by root cause, decides and records every correction with
its evidence, applies minimal patches through a script, and verifies the result. The output is
the corrected document plus a decision log that the person can adjust with short instructions
such as `D-03: elegir la opción B`.

Observations that are not about coherence (new content, style, policy changes) are recorded as
*fuera de alcance* (out of scope).

## Package structure

```
aplicar-correcciones-auditoria/
├── SKILL.md                              # Procedure (299 lines)
├── references/
│   ├── formatos.md                       # parches.json schema + decisiones.md template + worked example
│   └── extraccion-hallazgos.md           # How to recognise findings in tables, lists, prose
└── scripts/
    └── aplicar_parches.py                # Validates and applies patches (unchanged since v03)
```

## Core principles

| Principle | Meaning |
|---|---|
| The audit is evidence, not authority | Every finding is checked against the actual text before correcting. |
| Ask only at the start | One single batch of questions, before touching anything; afterwards decide and log. |
| Minimal changes | Fix only what the finding points to plus its propagation; no unrequested rewording. |
| Full traceability | Chain finding → decision → patch → result, with stable IDs: H-01, G-01, D-01, P-01. |
| The original is never touched | The corrected file is always regenerated from original + `parches.json` by the script. |

## Controlled vocabulary

Each word has exactly one meaning:

| Term | Describes | Values |
|---|---|---|
| *clase* | Defect type | contradiction · inconsistent term · broken reference · divergent data · omission · ambiguity · numbering/format · other |
| *gravedad* | Severity | critical · high · medium · low |
| *diagnóstico* | Outcome of checking a finding (A2) | confirmed · partial · false positive · duplicate · already fixed · out of scope · not locatable · incomplete |
| *extensión* | How much text is touched | point · local · cross-cutting |
| *resolución* | How a group is decided | direct · with decision · manual edit (adjustment mode only) |
| *confianza* | Support for a decision | high · medium · low |
| *origen* | Who created a decision/patch | `skill` · `persona` · `edicion-manual` |
| *modo* | Execution type | full correction · adjustment |
| *coincidencia* | Patch matching | `unica` · `todas` |
| *estado* | Patch status | `activo` · `anulado` |
| *resultado* | Final state of a finding (D1) | resolved · partially resolved · pending · not corrected · not applicable |

## Inputs and outputs

**Inputs**
- The audited document in Markdown. Other formats are converted (`pandoc … -t gfm`,
  `pdftotext -layout`) into `<base>.original.md`, which becomes the patch source; a format-loss
  warning is issued.
- The audit report in any format (file, pasted text, .docx/.pdf extracted to text).
- Optional: sources of truth and instructions from the person.

**Outputs** (next to the original or in the output folder)
- `<base>.corregido.md` — corrected document.
- `<base>.decisiones.md` — human-readable decision log.
- `<base>.parches.json` — machine-readable patches (reapply/adjust).
- `<base>.original.md` — only if the document was converted.

Intermediate files (extraction, diff) go to a separate working folder.

## Two modes

1. **Full correction** (default): phases A → D.
2. **Adjustment**: the person changes a previous correction (by skill ID, audit ID, or content).

## Question gate (single moment per run)

**Full correction** — evaluated after A1:
1. No recognisable findings / report not about this document → if unanswered, change nothing and stop.
2. Incomplete finding (no what/where) → if unanswered, diagnose *incompleto*.
3. Different version: ≥ ⅓ of findings that cite text or a section cannot be found even after
   A1's retries → if unanswered, fix only what is verifiable; rest *no ubicable*.
4. Internally inconsistent report → if unanswered, follow what the document can verify.

**Adjustment** — evaluated in adjustment step 1:
1. Missing input: no original or no `parches.json` → stop and request. Missing `decisiones.md`
   → reconstruct it: from the `registro` key of `parches.json` if present; otherwise from the
   patches plus a re-run of A1 and A2 on the original (diagnoses marked "(reconstruido)").
   Decisions are marked *Reconstruida* (no question/options); unrecoverable fields are written
   `— (no recuperable)` and listed in "Input validation".
2. Manual edits detected → kept as `edicion-manual` patches by default.
3. Ambiguous instruction → not applied by default. Ambiguous when a content instruction maps to
   zero or several decisions; `H-xx: no corregir` on a multi-finding group; `P-xx: reemplazar`
   whose new text changes the unified datum (whatever the number of patches, since the datum also
   lives in unpatched occurrences); `H-xx: corregir` whose correction cannot be derived (or an
   out-of-scope finding without text); choosing an option of a reconstructed decision.
   `no corregir` on a finding already *no aplica* / *no corregido* is a logged no-op, not ambiguous.

**Not reasons to ask** (logged, no stop): a single unlocatable finding, non-Markdown input,
competing recommendations, summary counts that don't match, generic recommendations, missing
`corregido.md` in an adjustment.

Questions are sent in one numbered message, each stating the problem, affected IDs and the
default if unanswered. Without a human available, defaults are applied and logged.

## Full-correction flow

```
A. Understand ─► B. Decide ─► C. Correct ─► D. Close
```

### Phase A — Understand
- **A1. Normalise findings.** Read the report and `extraccion-hallazgos.md`. Build one record per
  finding: H-ID, audit ID, declared location, quoted text, problem, class, audit severity,
  suggested fix, audit excerpt. Each entry with its own audit ID is a separate finding (even if
  repeated). Locate each with `grep -n -F`, retrying with `grep -n -i -F` on a 3–6 word fragment
  and by section before declaring it missing. Audit IDs shaped like skill IDs (`H-03`) must be
  written as `auditoría H-03` in instructions. Then evaluate the question gate.
- **A2. Diagnose.** Read the real text; assign a diagnosis with a reason and proof quote for
  anything not *confirmado*. Omissions are corrected only when the document itself requires the
  missing content. Record unreported occurrences of the same data/term.
- **A3. Group by root cause.** Confirmed/partial findings sharing a root cause form a group
  (G-ID); duplicates follow their original. Record inter-group relations: *same text* (one shared
  patch) and *dependency* (decide upstream group first).
- **A4. Classify each group** by severity, extent and resolution type; keep the audit's severity
  and log changes.

### Phase B — Decide
Every group gets a decision (D-ID). Direct ones skip B1 and never use level 5. Their rationale is
the authority level that backs them, if any, or else the evidence that makes the correction unique
(e.g. the section exists under another number). Confidence is high when the document itself
verifies the single correction, medium when it must be inferred.

- **B1. Formulate** a closed question with 2–4 options, each with evidence and knock-on effects.
- **B2. Resolve by authority order:**
  1. Person's instructions
  2. Provided sources of truth
  3. What the document declares or implies prevails (precedence clauses, definitions,
     normative over examples, specific over general, change log)
  4. Audit recommendation
  5. Least impact — **not** for critical groups

  Frequency is not correctness. A critical group unresolved by levels 1–4 gets
  `[PENDIENTE: A o B, ver D-xx]` on every occurrence, choice "pendiente: ninguna fuente decide",
  low confidence. Missing data is never invented: `[PENDIENTE: definir …]`.
  **Tie**: two or more options equally backed at the highest level that separates them. Non-critical
  groups fall to level 5; if level 5 does not separate them either, the `[PENDIENTE: A o B]` rule
  applies.
  Confidence: high (levels 1–3 explicit, or verified direct), medium (inference), low (level 5 or a
  tie ending in `[PENDIENTE]`).
  **Review first** = critical without high confidence, any low confidence, any `[PENDIENTE]`.
- **B3. Record and cross-check** with the template (full form for *con decisión*; short form for
  direct and manual-edit). Ensure no two decisions assume incompatible facts.

### Phase C — Correct
- **C1. Plan patches** in `parches.json`: copy `buscar` verbatim from the file; minimal change
  preserving Markdown structure; propagate every variant (numerals, words, singular/plural,
  capitalisation, synonyms) including unreported ones; keep historical mentions;
  `todas` only when every occurrence changes, with `esperado` fixed via `--contar`; merge
  same-text patches; update anchors when headings are renamed.
- **C2. Validate** with `aplicar_parches.py ORIGINAL BASE.parches.json --comprobar`, then manually
  check coverage, propagation, side effects (agreement, numbering, meaning) and fidelity. Repeat
  until clean.
- **C3. Apply** with `--salida BASE.corregido.md --diff <work>/cambios.diff`. Never hand-edit the
  output.

### Phase D — Close
- **D1. Verify** each finding's result (resolved / partially / pending / not corrected / not
  applicable; duplicates inherit), count old values with `--contar`, check each changed datum has
  one value (except `[PENDIENTE]` and person-requested exceptions), review the diff for
  regressions. One correction round only; remaining issues become pending.
- **D2. Deliver** `decisiones.md`, fill the `registro` key of `parches.json`, and deliver outputs. Short final message: counts per result, number of
  "Review first" decisions, warnings (assumptions, conversion, undetectable manual edits), and an
  adjustment example.

## Adjustment-mode flow

Example instructions: `D-03: elegir la opción B`, `H-12: no corregir` / `A-07: no corregir`,
`P-07: reemplazar por "colaborador"`, `El plazo correcto es 20 días hábiles`, `H-04: corregir`.

1. **Gather inputs**, regenerate the corrected file in the work folder and diff it against the
   delivered one to detect manual edits; map each instruction to IDs; evaluate the question gate.
2. **Integrate manual edits** as new *edición manual* decisions; non-overlapping → new
   `edicion-manual` patch with `hallazgos: []`; overlapping → void the old patch and create a
   replacement that inherits its findings/decisions.
3. **Update decisions** (origin `persona`, high confidence, dated, previous choice kept in history):
   - own value → "Otra (persona): <value>", propagated everywhere;
   - patch text → first check whether it changes the unified datum (then ambiguous: ask "this
     location only" vs "whole datum"). Wording-only → only that patch; "Otra (persona)" if it is the
     decision's only patch, else an `Excepción (persona)` line;
   - correct a finding (`H-xx: corregir`) → diagnosis becomes "confirmado (persona)", A3–A4 are
     redone for it (joins a group or forms a new one with a new decision), then B onwards;
   - do not correct → patches voided, findings *no corregido*; single-location exclusion adds an
     `Excepción (persona)` line.
4. **Recompute patches**: never modify an active patch; mark it `anulado` and create a new one
   (new ID, origin `persona`, note "reemplaza a P-xx") that keeps covering unaffected
   findings/decisions; review dependent groups.
5. **Repeat C2, C3, D1** from the original; update log sections, "Historial de ajustes" and the
   `registro` key; close
   with D2 stating which instructions were applied and why others were not.

## Reference files

### `references/formatos.md`
- **Worked example** (telework policy, 5 findings H-01…H-05, 3 groups, 3 decisions, 6 patches)
  shared by both formats so IDs match.
- **`parches.json` schema** (`version: 4`): patch fields `id`, `decisiones`, `hallazgos` (empty
  only for `edicion-manual`), `buscar`, `reemplazar`, `coincidencia`, `esperado`, `estado`,
  `origen`, `ubicacion`, `nota`; plus an optional top-level `registro` (findings with diagnosis,
  group and result; groups with cause, severity, extent, resolution; decisions with choice,
  confidence, origin) used only to rebuild the log — the script ignores it. Newlines as `\n`;
  legacy field names (`decision`, `modo`, `alcance`) and files without `registro` accepted.
- **`decisiones.md` template** sections: header (incl. "Original convertido") → Summary table (received = sum of the five
  result columns) → Review first → How to adjust → 1. Input validation → 2. Findings (+ detail
  and diagnosis reasons) → 3. Groups → 4. Decisions → 5. Patches → 6. Result (+ propagation
  searches, regressions, pending) → 7. Adjustment history.
- **Adjustment examples**: choose option B, do-not-correct a single-finding group, ambiguous
  do-not-correct in a multi-finding group, wording-only patch replacement, ambiguous single-patch
  replacement that changes the datum (`P-06 … o su delegado`), `H-04: corregir` on a false
  positive, manual edit. Also an example of a direct decision justified by evidence (typo).

### `references/extraccion-hallazgos.md`
- Fields to extract (same as A1).
- Recognition rules per format: table rows, top-level list items, prose trigger phrases, mixed
  reports (deduplicate only repeats without their own audit ID).
- What is not a finding: methodology, statistical summaries (used to check counts), positives.
- Distinguishes generic recommendations (→ out of scope) from incomplete findings (→ question).
- Notes issues that feed the question gate without asking yet.

### `scripts/aplicar_parches.py`
- `--comprobar`: validates required fields, origins, states, uniqueness (`unica`), exact count
  (`todas`, whole-word), and overlaps between patches.
- `--contar "text"`: counts occurrences (substring and whole word) with line numbers.
- `--salida` / `--diff`: applies active patches, skips voided ones, preserves each line's
  CRLF/LF ending (also for inserted lines), refuses to overwrite the original or the patch file.

## Changes from v04

- **A-01** — `P-xx: reemplazar` is ambiguous whenever the new text changes the unified datum, even
  with a single patch; the "Cómo ajustar" example now uses a wording-only replacement.
- **A-02** — new `H-xx: corregir` instruction to override a diagnosis; diagnoses are reversible
  (principle updated); `no corregir` on an already uncorrected finding is a no-op.
- **A-03** — explicit rationale and confidence rules for direct decisions; "tie" defined.
- **A-04** — `registro` key in `parches.json` (schema 4) and a defined reconstruction procedure
  with `— (no recuperable)` markers.
- Minor: *edición manual* listed in A4; "Original convertido" header line in the log.
- `scripts/aplicar_parches.py` and `references/extraccion-hallazgos.md` unchanged.
