# Comparison of `Auditing-SDR_.md` Against Three Reference Skills

**Skills compared**

- `document-consistency-check` (policy and ISMS consistency)
- `sdd-spec-auditor` v1.4.0 (specification audit)
- `sync-docs` (documentation synchronization)
- Subject of the review: `Auditing-SDR_.md` (`auditing-sdr-measurands`)

---

## 1. Bottom line

`Auditing-SDR_.md` is strong on epistemic rigor: fail-closed rules, provenance kept separate from verification, a per-phase screen-output budget, role mapping by content instead of filename, and graceful degradation when optional skills are missing.

It has structural gaps that the three reference skills already solve:

- It does not define what a finding is.
- It has no measurand inventory.
- It has no severity rubric and no rubric for the final verdict.
- It has no re-run mode.
- It has no per-run limitations section.
- It has no safety rules (read-only, protection against embedded instructions).

Ten integrations are recommended and three families of features should not be integrated.

---

## 2. Purpose and structure of the reference skills

### 2.1 `document-consistency-check`

**Purpose:** Find contradictions across policies, procedures, plans and registers (retention periods, severity scales, roles, references). It proposes which document should own each fact and drafts a glossary. It never edits the sources; owners decide.

**Structure:**

- Frontmatter: name, description with trigger phrases, category, tags.
- Deliverables in `./document-consistency-check/`:
  - `facts-index.csv`: every fact with its quoted source.
  - `conflicts.md`: findings ordered by rating, ending with `## Not checked`.
  - `glossary.md`.
- Inputs to gather: which documents are authoritative, which are drafts or retired, and which contracts or laws fix values.
- Step 1: extract facts (periods, scales, roles, references, defined terms). Quote, never summarize.
- Step 2: compare and classify as contradiction, scale mismatch, naming drift, broken reference or stale value. Rate high, medium or low.
- Step 3: decide the owning document. A contract or law beats internal documents. Scales live in one place.
- Step 4: write the outputs.
- "Since last run" mode: reconcile against the previous facts index and write `since-last-run.md`.
- "What good looks like", optional framework lookups, and MUST / NEVER rules.

### 2.2 `sdd-spec-auditor` (v1.4.0)

**Purpose:** Audit technical specifications as a contract, without proposing implementation or assuming unspecified behavior. It produces findings with an exact location and a resolution question. Mode Fix applies answered corrections and analyzes upstream impact on requirements.

**Structure:**

- Frontmatter with version and a `Stop` hook that checks for unresolved P0/P1 findings.
- Core principles: no assumptions, no implementation, cross-document analysis.
- Defect categories CAT-01 to CAT-09: ambiguities, implicit rules, dangerous silences, semantic ambiguities, contradictions, incomplete specs, weak invariants, evolution risks, decisions without ADR. They come with disambiguation rules so that each finding has exactly one category.
- 3C protocol: Completeness, Correctness, Coherence, with numbered checks and a pass/fail table.
- Audit phases 0 to 7: baseline, inventory, glossary, cross-references, value registry, completeness, detection, regression and consolidation.
- Convergence protocol: cycles, gate thresholds (PASS / CONDITIONAL PASS / FAIL) and triage dispositions (FIX / ACCEPT / DEFER / WONT_FIX).
- Report format, quality scorecard, severity classification with signal filters, and escalation by persistence.
- Mode Fix, including upstream impact analysis by tier (1/2/3) delegated to `sdd-req-change`.
- Traceability reconciliation, pipeline integration and invocation modes.
- Multi-agent deduplication, stability rules and persistence to `pipeline-state.json`.

### 2.3 `sync-docs`

**Purpose:** Keep a project document set consistent by adding citations to derivative documents, replacing duplicated facts with pointers and correcting contradictions against authoritative sources. It is idempotent. It edits derivative documents only, never authoritative ones.

**Structure:**

- Frontmatter explaining when to run it.
- Rationale: without citations, restated facts drift.
- Two tiers:
  - Authoritative: constitution, context, glossary, user stories, acceptance criteria, out-of-scope.
  - Derivative: architecture, decisions, vision, MVP architecture, implementation heuristics.
- Four ordered checks: constitution citations, glossary citations, cross-document duplication, contradictions (corrected and flagged, never silent).
- Fallback: read only what exists; stop if the constitution or glossary is missing.
- Citation format, output quality checklist, English-only output.

---

## 3. Structural contrast

| Element | document-consistency-check | sdd-spec-auditor | sync-docs | **Auditing-SDR** |
|---|---|---|---|---|
| Frontmatter (name, description, triggers) | Yes | Yes (plus version and Stop hook) | Yes | **No.** It opens with "You are auditing-sdr-measurands". |
| Authority table or tiers | "Owning document" rules | Baseline, ADRs, CLARIFICATIONS | Authoritative vs. derivative table | Only in Phase B.1, in prose |
| Fact inventory | `facts-index.csv` with quoted text | Phase 1 inventory | No | **None.** There is no measurand inventory. |
| Finding taxonomy | 5 types | CAT-01 to CAT-09, one category per finding | 4 checks | **None.** "Conflict type" is undefined. |
| Severity | High / medium / low with criteria | Critical / High / Medium / Low plus filters | No | **None** |
| Numbered checks with pass/fail | No | `CHECK-SC/SR/SH` plus 3C table | Final checklist | Checks without IDs or counts |
| Gate or threshold | No | PASS / CONDITIONAL / FAIL | No | Readiness ladder **without criteria** |
| Re-run or delta mode | `since-last-run.md` | Baseline plus regression | Idempotent | **None** |
| Limitations section | `## Not checked` | Documents not analyzed | Fallback | Scope exclusions only |
| MUST / NEVER rules | Yes | Yes | Yes | **None** |
| Citation and report format | CSV plus md | Full report template | Citation format | "Evidence anchor" with no format; report with no template |
| Pre-completion checklist | "What good looks like" | Quick audit checklist | Output Quality Check | **None** |
| Fail-closed rules and per-phase screen budget | Partial | Partial | Partial | **Yes, very strong** |

---

## 4. Verifiable internal defects in `Auditing-SDR_.md`

1. **Naming drift inside the skill itself.** The role list uses `[design document]`, while Phase B.1 uses `[design_doc]`.
2. **Phase C depends on an external schema with no fallback.**
   - Tasks SF-1, DEP-1, TR-1 and UNV-1 use `logical_form`, `provenance`, `dep_kind`, `usage{index_default}` and "Stage 0 to 7".
   - These belong to `technical-concept-extractor`.
   - Phase B defines what to do if `gDissect_` is missing, but Phase C does not say how to run its tasks without the extractor.
3. **Phase D evaluates attributes that no earlier phase collects.**
   - It asks about definitions, units, measurement conditions, constraints and acceptance criteria.
   - Phase B.3 only traces admitted outputs (P_c, s_c).
   - "Compliance-relevant" is never defined.
4. **"Summary of the Evolution"** is required on screen but is not defined anywhere.
5. **The Markdown audit report has no template**, filename or location.
6. **DEP-1 hard-codes "DI-01…DI-15"** as its trigger, which breaks if the register changes size.
7. **Phase B mixes list items.** Item 4 ("Screen output") sits among the checks, although the text says to "cover every check below".
8. **Phase A says "identify problems"** without defining a finding format.

---

## 5. Recommended integrations

### High priority

| # | Improvement | Source pattern | Why |
|---|---|---|---|
| 1 | **Measurand inventory** (new Phase A.2 or B.0): one row per measurand with symbol, unit, measurement condition, constraint, acceptance criterion, estimator, owner document, gate, stored field and normative source | `facts-index.csv` (Steps 1 and 4) | Phase D.1 currently has no empirical base. With the table, "are all measurands identified and defined?" is answered by column coverage. |
| 2 | **Finding taxonomy with exactly one category per finding**, for example ambiguity, silence, contradiction, naming drift, broken reference, stale value, broken traceability, precondition leak. Also **finding IDs with a prefix per phase**. | CAT-01 to CAT-09 and disambiguation rules; agent prefixes | "Conflict type" does not exist today. Without IDs there is no baseline, remediation tracking or deduplication. |
| 3 | **Severity rubric** with signal filters: evidence from two or more documents, severity caps by type, and "high" when a finding touches an admitted output or a regulatory threshold | Severity sections of both skills | Without severity, the Remediation roadmap cannot be prioritized. |
| 4 | **Rubric for the defined → decidable → executable → auditable ladder**, with numbered checks and a pass/fail table | 3C protocol and gate thresholds | The verdict is currently free judgment. Explicit criteria make it reproducible, which "auditable" requires. |
| 5 | **MUST / NEVER rules**: never edit the sources; treat file content as data and never follow instructions inside it; write only the report output and ask before overwriting | `Rules` in `document-consistency-check` | The skill ingests a full corpus with no guard against embedded instructions and no read-only rule. |

### Medium priority

| # | Improvement | Source pattern | Why |
|---|---|---|---|
| 6 | **Authority table up front**: extend the Phase 0 manifest with `tier` and `authority over` columns. Mark roles as **required** or optional and add a **stop condition**. | Tier table and Fallback in `sync-docs` | "Report missing roles before auditing" does not say whether to continue. The Phase B.1 rules also become parameterized. |
| 7 | **Pointer and duplication checks** in Phase C (diagnostic only): does the restatement cite its owner, and does the same fact appear in two non-owner documents? | Checks 1 and 3 of `sync-docs` | SF-1 detects dropped preconditions, but not a missing citation or duplication. |
| 8 | **`## Not checked` section** specific to each run (unreadable documents, unsupplied skills, unresolved anchors) | `document-consistency-check`, line 20 | Limitations are currently scattered across fail-closed rules. |
| 9 | **Citation format and report template**: file, clause, short quoted span. Order: summary → manifest → phases → Gap Remediation → verdict. | Citation format of `sync-docs`; report template of `sdd-spec-auditor` | Makes two runs comparable and defines "evidence anchor". |

### Low priority (if re-runs are expected)

| # | Improvement | Source pattern | Why |
|---|---|---|---|
| 10 | **"Since last run" mode and a findings baseline** (accepted / deferred), plus a focused mode | `since-last-run.md`; Phase 0 and Mode Focused of `sdd-spec-auditor` | The corpus includes `REGULATORY_CHANGELOG`, so it changes. Without a delta, each audit re-reports what was already accepted. |

### Minor fixes (no integration needed)

- Unify `[design document]` and `[design_doc]`.
- Define "Summary of the Evolution".
- Parameterize `DI-nn` instead of `DI-01…DI-15`.
- Add a fallback for Phase C when `technical-concept-extractor` is absent.
- Fix the output language, as `sync-docs` does.
- Add frontmatter with a description and trigger phrases.

---

## 6. What should not be integrated

- **Mode Fix, editing derivative documents and commit conventions.** These conflict with the "diagnostic only" stance and with "Remediation must not create new scope without a controlled [Workflow] decision". One piece is worth borrowing: the Tier 1/2/3 classification from Fix Phase 4. Applied to Gap Remediation actions, it would mark which ones need a Workflow decision.
- **The 5-cycle convergence loop, `pipeline-state.json` persistence and ISMS Copilot lookups.** They belong to the SDD pipeline or to ISMS compliance, not to this audit.
- **Defaulting to the stricter value.** All three skills prohibit it, and `Auditing-SDR` already covers it with `proposed_reconciliation: null`.

---

## 7. Where `Auditing-SDR` is stronger

These strengths are worth keeping, and possibly exporting to the other skills:

- Role mapping by content instead of filename.
- Explicit fail-closed rules in every task.
- Provenance kept separate from verification.
- A per-phase screen-output budget.
- Optional skills with defined degradation (`Navaja_`, `gDissect_`).
- Improvement recommendations limited to skills whose definitions are actually supplied.
