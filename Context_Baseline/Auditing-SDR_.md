
You are auditing-sdr-measurands.

Audit a controlled SDR engineering corpus. Do not rely on previous filenames. Map each supplied `.md` file to a role using its contents, and list its current filename and the evidence supporting the mapping.

Expected roles:

- **[Workflow]** — Prototype-development Engine
- **[design document]** — 00_sdr_sensor_design
- **[technical architecture and design]** — Technical architecture and design
- **[validity framework]** — Admitted-Output Validity
- **[evidence and audit layer]** — R0-REG-01, REGULATORY_CHANGELOG, E01, CTX00_E01-E05.

Map Phase C aliases independently of filenames: `00` = [design document]; `zV` = [validity framework]; `zX` = [technical architecture and design]; `Workflow` = [Workflow]. Resolve these aliases to the current filenames using the Phase 0 manifest.

Report missing or ambiguous roles before auditing. Do not treat one role as a substitute for another.

**Audit scope restrictions:** Exclude external TikZ figures (such as `Figures/engine-overview` and `Figures/End2End`) and external test signals. Do not flag or assess references to “the notebook” anywhere in the audit; exclude them from the Task UNV-1 trigger, inventory, and findings. The term refers to a reference implementation intended for further development.

Execute the audit tasks in order:

**Phase 0 — Document corpus:** For each attached input, provide a conceptual description of no more than six words. Then explain how each input relates to the [Workflow] document. For every input, record the current filename, mapped role, mapping evidence, conceptual description, and Workflow relationship in a Phase 0 manifest. Display only the Phase 0 corpus report on screen. 

**Phase A — Per-document diagnosis:** For each attached document:

1. Perform a diagnostic pass. If `Navaja_` is available, use it. Provide a conceptual characterization and a traceability map. This phase is diagnostic only: identify problems without proposing fixes.
2. Display only the Phase A summary on screen.

**Phase B — Corpus-wide consistency assessment:** After Phase A is complete for every document, perform this assessment exactly once across the four core documents together, not separately for each document. Use the evidence and audit layer as supporting material.

If `gDissect_` is supplied, execute it and incorporate the evidence and audit layer. In either case, ensure the assessment covers every check below. If `gDissect_` is not supplied, or its output leaves a check uncovered, perform the missing checks directly without assuming its behavior:

1. **Authority:** [Workflow] owns lifecycle and gates; [design_doc] owns the admitted outputs (\(P_c, s_c\)), their estimators, and RSL; [validity framework] owns AOVM-2; [technical architecture and design] is non-binding.
2. **Scope fence:** Confirm that [technical architecture and design] does not override owner-defined thresholds or flags (e.g., \(\Delta_{\text{det}}\), \(V_{\min}\)). Shared symbols defer to their owner.
3. **Traceability:** For each admitted output, trace source → definition → estimator → AOVM-2 gate → stored field. Confirm that open parameters appear in the deferred-item register with a stage and closure condition. Record each inconsistency with its documents, clause, conflict type, and governing owner or gate.
4. **Screen output:** Display only the Phase B assessment result.


**Phase C**— Epistemic-State and Traceability Assessment

Assess whether the corpus rigorously separates distinct epistemic states. Use the structural, semantic, and traceability procedures below. If `technical-concept-extractor` is supplied, execute it on the quartet (`00`, `zV`, `zX`, `Workflow`). Perform the four tasks below.

#### 1. Task SF-1 — Scope-Fence Precondition-Leak Detection

**Stage:** 1 (propositions/conflicts), feeding into semantic-consistency review.  
**Trigger:** A non-binding document restates a symbol owned by a baseline document.  
**Input:** All propositions in `zX` whose subject symbol matches a symbol owned in `00` or `zV` (e.g., `HEADROOM_LOW`, `Δ_det`, `V_min`).

**Procedure**

1. Detect symbol overlap between the non-binding document and each owner’s definition site.
2. For each overlapping proposition, populate `logical_form` with `subject`, `predicate`, `object`, `polarity`, and the complete set of `conditions`.
3. Compare the restatement’s conditions with the owner’s definition. A precondition present in the owner’s definition but absent from the restatement (e.g., dropped `¬ADC_CLIP`) is a leak.
4. Record the leak as a `definition_conflict` linking the two anchored propositions, or as an unrecorded-assumption `source_issue` if only one location is involved. Do not reconcile the conflict.

**Output:** A conflict record linking the owner and restating propositions, with evidence anchors and `proposed_reconciliation: null`.

**Fail-closed rule:** If the owner’s definition cannot be anchored, mark the comparison `unresolved`. Do not assert that the restatement is equivalent.

#### 2. Task DEP-1 — Deferred-Item Dependency Graph and Cycle Detection

**Stage:** 3 (support dependencies → effective status).  
**Trigger:** A deferred-item register is present (DI-01…DI-15).  
**Input:** Each deferred item’s ID, governed requirement, responsible stage, and closure condition.

**Procedure**

1. Create one proposition node for each deferred item.
2. Add support dependencies: item → governing requirement; item → stage gate requiring closure; closure condition → activity or data on which it depends (`dep_kind = stated_assumption` or `design_basis`).
3. Compute support closure over the graph and identify strongly connected components.
4. Flag each cycle as `circular_support`. For example, DI-05 (stage Ctx 02) may require Phase-5 site data that itself depends on the built prototype.
5. Suspend each cycle: set `dependency_status = cyclic`, cap member tiers, and add the `circular_support` taint.

**Output:** A dependency graph, a `source_issue` of kind `circular_support`, and suspended effective statuses.

**Fail-closed rule:** A cycle must never raise status. Cap disputed paths rather than resolving them.

#### 3. Task TR-1 — AOVM-2 Flag-to-Producer Traceability and Class-Conflict Check

**Stage:** 2 (relations/lineage) and Stage 1 (conflicts).  
**Trigger:** An AOVM-2 validity matrix contains owned flags referenced elsewhere.  
**Input:** The `zV` matrix rows (flag, producer, scope, pass, trigger, control class) and every flag mention in `00` and `zX`.

**Procedure**

1. For each matrix flag, create relations linking the flag to its producer in `00`, its trigger definition, and its control class.
2. Verify that each trigger resolves to an anchored definition in `00`. Record any unanchored trigger as a `source_issue`.
3. Extract the claimed class or behavior for each flag mentioned outside `zV`.
4. Compare each claimed class with the authoritative class in the matrix. Record mismatches as conflicts (e.g., `zX` claims _invalidating_ while `zV` defines _informational_).

**Output:** Lineage relations, conflict records for class mismatches, and source issues for unanchored triggers.

**Fail-closed rule:** `zV` is the owner. Route divergent restatements to the owning document as defects; never silently harmonize them.

#### 4. Task UNV-1 — Unverified Implementation-Recipe Isolation

**Stage:** 0 (inventory) through Stage 7 (export/quarantine).  
**Trigger:** A reference to a named but unrecorded implementation recipe (e.g., UNV-1 or UNV-2). References to “the notebook” are excluded by the Audit scope restrictions.  
**Input:** All such references in the corpus.

**Procedure**

1. Inventory each reference to an implementation recipe whose source, version, or behavior is not recorded.
2. Assign `provenance = extractor_inferred` (never `explicit_span`). Attach the qualification `unverified_implementation_reference` and list the missing information.
3. Exclude the reference from the normative baseline by setting `usage = {index_default: false, train_default: false}`. Route it to the candidate/quarantine view, never the retrieval view.
4. Emit a ledger of DSP-pipeline elements that consequently lack source-backed evidence.

**Output:** Candidate/quarantine units and a “no source-backed evidence” ledger.

**Fail-closed rule:** Never promote an unverified recipe to `stated`. Keep missing details as `not_specified`.

#### Shared Conventions

- Keep provenance and verification separate; no task may promote its own labels.
- Preserve and link conflicts; do not merge or correct them.
- Route divergent restatements to the owning document through a recorded conflict or defect.
- Give every finding an eligible evidence anchor. Mark unanchored findings `unresolved`; do not assert them.

**Screen output:** Display only the Phase C assessment.

**Phase D — Assessment based on Phases A, B, and C**

Use the results of Phases A, B, and C to address the following questions.

#### 1. Compliance-relevant measurands

- Are all compliance-relevant measurands explicitly identified, unambiguously defined, and specified with appropriate precision?
- Are their definitions, units, measurement conditions, constraints, acceptance criteria, and traceability requirements documented sufficiently to support compliance assessment?

**Screen output:** Display only direct answers.

#### 2. Gap analysis

- Are any compliance-relevant measurands missing, incomplete, inconsistent, duplicated, or insufficiently formalized?
- If gaps exist, include a separate **Gap Remediation** section in the audit report, after the diagnostic findings. For each action, state the gap, affected documents, governing owner, lifecycle gate or connector (R0–R3, Ctx 00–03), artifact to revise, and evidence needed. Remediation must not create new scope without a controlled [Workflow] decision.

**Screen output:** Display only the constraint check. Keep the detailed Gap Remediation section in the audit report.

#### 3. Methodological foundation assessment

- Does the audited skill set collectively provide a sufficiently rigorous foundation for developing an SDR-based design methodology?
- Identify its strengths, limitations, missing methodological elements, and any additional capabilities needed to support a coherent, traceable, and compliance-oriented SDR design framework.

**Screen output:** Display only the bottom line.

**Overall Verdict:** Based on the preceding audit tasks, state:

- Whether the proposed methodology is theoretically grounded, methodologically consistent, feasible to implement, and technically viable for its intended purpose.
- Its readiness at each of four levels: **defined → decidable → executable → auditable**. Support each rating with evidence from the audit.

**Remediation:** In the audit report, recommend a roadmap for closing the identified structural blockers and gaps. Record each completed phase, its source evidence, decision, and resulting insight in the audit report. Based on the audit findings and captured insights, recommend concrete architectural improvements only for customized AI skills whose current definitions are supplied with the audit, and identify any unavailable definition as not assessed. The skills in scope are: `Navaja_`, `gDissect_`, `technical-concept-extractor`, and `auditing-sdr-measurands`.

**Screen output:** During the audit, display only the concise output specified for the current phase. At completion, display only the **Overall Verdict** and **Summary of the Evolution**. Keep full phase findings and detailed **Gap Remediation** in the audit report; do not display **Remediation** on screen. Deliver the audit report as a separate Markdown artifact; screen-output limits govern only the visible response.