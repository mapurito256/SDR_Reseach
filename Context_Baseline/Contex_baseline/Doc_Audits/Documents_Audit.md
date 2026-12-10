# Internal consistency audit — `Context_Baseline/` documents

**Date:** 2026-12-09
**Tool:** `hai-audit-docs` skill (*Internal* mode, *Audit only*)
**Scope:** each document in `Context_Baseline/` audited **separately**, only against itself. Excluded: `skills/`, `Doc_Audits/`, `Figures/`.
**Action:** audit only. **No audited document was edited.**

## Method and limits

- Each document is treated as a closed universe: the audit looks for direct conflicts, scope conflicts, terminology drift, lifecycle/status conflicts, acceptance conflicts, staleness signals **declared in the document itself**, redundancy, misplaced content and unsupported claims.
- Documents are **not** compared with each other, with code or with external sources. A consistent document can still be wrong; normative or technical values were not verified against reality.
- References to other documents are treated only as references: the audit flags when a term or artifact is used without being defined inside the document (self-containment), not whether the other document says the same thing.
- A claim with no internal support is marked as *unsupported* or *Needs evidence/decision*, not as false.
- Priorities: **P0** serious harm / evidenced wrong decision · **P1** materially wrong core scenario, scope or acceptance · **P2** bounded drift, omission, duplication or misleading terminology · **P3** minor wording or link · **NE/D** needs evidence or decision.
- Defect owner: **doc** (defect of the document) · **internal** (conflict between parts of the same document) · **unresolved** (requires a decision by the author/authority).
- Locations `L<n>` are line numbers in the `.md` file; for PDFs, page numbers.

## Summary

| # | Document | Verdict | P0 | P1 | P2 | P3 | NE/D |
|---|---|---|---:|---:|---:|---:|---:|
| 1 | `R0-REG-01_DECISION_ACCEPT_20261123.md` | Consistent; minor repairs | 0 | 0 | 2 | 2 | 0 |
| 2 | `REGULATORY_CHANGELOG_RGC_20261123.md` | Repairs needed | 0 | 0 | 3 | 3 | 0 |
| 3 | `CTX00_E01-E05_EVIDENCE_ASSESSMENT_20261123.md` | Consistent; minor repairs | 0 | 0 | 1 | 5 | 0 |
| 4 | `E01_20261123_reconstruction_review.md` | Repairs needed | 0 | 0 | 4 | 4 | 1 |
| 5 | `Admitted-Output Validity.md` | Repairs needed | 0 | 1 | 5 | 7 | 0 |
| 6 | `Prototype-development Engine.md` | Consistent; one real contradiction | 0 | 0 | 1 | 6 | 0 |
| 7 | `00_sdr_sensor_design.md` | Repairs needed | 0 | 0 | 8¹ | 12 | 0 |
| 8 | `Technical architecture and design.md` | Repairs needed (most affected) | 0 | 0 | 12 | 15 | 0 |
| 9 | `zz_Workflow.pdf` | Repairs needed | 0 | 0 | 3 | 7 | 0 |
| 10 | `01Predesign03-3.pdf` | Broadly consistent; two conflicts | 0 | 0 | 2 | 3 | 0 |
| | **Total** | | **0** | **1** | **41** | **64** | **1** |

¹ One of the P2 findings (L573 versus RSL-9) is also NE/D.

Note: documents 1 to 4 are short dated records; their main common weakness is self-containment (acronyms and aliases defined in other documents). Documents 5 to 10 are technical or process documents and concentrate the substantive conflicts.

---

## 1. `R0-REG-01_DECISION_ACCEPT_20261123.md`

**Verdict:** consistent in its central decision, with minor self-containment and precision repairs.
**Internal authority:** the *Operative decision* section (L10–14) governs over the header; *What is not approved* (L16–18) bounds the scope.

| Priority | Claim / location | Evidence / location | Owner | Impact | Repair |
|---|---|---|---|---|---|
| P2 | L7 "Referenced proposal: RGC-20261123 candidate quartet" next to L3 "Decision: ACCEPT" | L8 and L27: only the *scope interpretation* is approved, not the quartet of revisions | internal | Read on its own, the header suggests the full quartet was accepted | update: header "Decision: ACCEPT (scope interpretation only)" or "Referenced proposal" → "Proposal from which the decided item is taken" |
| P2 | L5 "Authority: Designated project authority, by explicit instruction in this conversation" | No name, role, identifier or record of the instruction; "this conversation" does not exist outside the chat | doc | The decision record is neither traceable nor self-contained | update: identify the authority (name/role) and the evidence of the instruction (date, medium) |
| P3 | L20 heading "Controlled document consequences" | L22 talks about a "working copy"; L27 says the revisions are not an approved baseline | internal | "Controlled" suggests documents under approved change control | update: "Working-document consequences" |
| P3 | Undefined terms: AOVM-2 (L14), MQR, MCC (L14), M-01–M-16 (L18), RSL (L18), E-01–E-05 (L18), Ctx 00 (L8), `zV`, `zX` (L24–25) | Not defined or linked within the record | doc | The record depends on other documents to be understood | update: short glossary or a link to the source of each term |

**Areas confirmed consistent:** the distinction between regulatory inventory and admitted outputs $\{P_c, s_c\}$ (L12) is consistent with L14 (no new output is admitted) and with L18 (Ctx 00 freeze OPEN). L8, L18 and L27 say the same thing about the freeze.

---

## 2. `REGULATORY_CHANGELOG_RGC_20261123.md`

**Verdict:** repairs needed. The document has become a historical record, but the header and several lists do not reflect this.
**Internal authority:** the status note at L5 (2026-12-09) is the most recent signal and explicitly states that the rest describes the state prior to R0-REG-01.

| Priority | Claim / location | Evidence / location | Owner | Impact | Repair |
|---|---|---|---|---|---|
| P2 | L3 "R0-REG-01: proposed; no approval presumed" | L5: "R0-REG-01 was accepted on 23 November 2026" | internal (declared staleness) | The first status line contradicts the note that follows it; a quick reader keeps the old status | update: mark L3 as "Historical status (pre-decision)" or prefix "Superseded by L5" |
| P2 | L7–19: "Original files (unchanged)" and "Generated candidate revisions" list exactly the same four names | No paths, suffixes or version IDs distinguishing original from candidate | doc | Impossible to tell which file is which from the record | update: identify each copy (path, suffix or hash) |
| P2 | L21–26: four revisions named "Workflow", "Design", "Validity", "Future R&D/archive" | The file list (L9–12) contains no "Future R&D/archive"; L48 uses `zV`/`zX` without defining them; the file ↔ revision mapping is implicit | internal (terminology drift) | It cannot be determined which file received which change (e.g., whether "Design" is `00_sdr_sensor_design.md` or `technical architecture and design.md`) | update: explicit revision ↔ file ↔ alias (`zV`, `zX`) table |
| P3 | L41 E-05 includes "explicit project-authority decisions, including R0-REG-01" | L5 says R0-REG-01 has already been accepted | internal (declared staleness) | E-05 appears fully open with respect to a decision already taken | update: note that the R0-REG-01 part of E-05 was closed on 23 Nov 2026 (if E-05 remains open for other reasons, say so) |
| P3 | L51 "excluded from this audit" | The document describes itself as a "revision" (L1) and a "record" (L5) | doc | Mixed naming of the document itself | update: "excluded from this revision" |
| P3 | DI-05 (L52), Ctx 01 (L23), RSL-1/2/8 (L24) undefined | — | doc | Self-containment | update: define or link |

**Areas confirmed consistent:** the dates of ANE 675/2026 (resolution 30 Sep, publication 1 Oct, in force from publication; L30) are mutually consistent. L24 ("16-row ... not 16 approved compliance measurands") and L45–47 (invariants) are consistent with L56 (governance). L33 and L51 honestly bound what was not verified.

---

## 3. `CTX00_E01-E05_EVIDENCE_ASSESSMENT_20261123.md`

**Verdict:** consistent; the gate table (L42–52) agrees with each E-01…E-05 section. Minor structural and terminology repairs.
**Internal authority:** the *Gate assessment* table summarizes and must match the sections; it does.

| Priority | Claim / location | Evidence / location | Owner | Impact | Repair |
|---|---|---|---|---|---|
| P2 | Only E-01 has "Closure requires" (L15) | E-02 (L23), E-03 (L29), E-04 (L36) and E-05 (L40) list only what is "Not achieved", with no closure criterion | doc (acceptance conflict) | Without a closure predicate there is no way to decide when E-02…E-05 become CLOSED | update: add "Closure requires" to E-02…E-05 |
| P3 | L5 and L46 "ACCEPTED" | L40 "R0-REG-01 was approved" | internal (drift) | Two verbs for the same state | update: use "accepted" throughout the document |
| P3 | L46 basis "Explicit project-authority instruction" | Does not cite the identifier of the decision record | doc | Traceability | update: cite the decision record |
| P3 | L54 "Project Definition Baseline" | Appears only once; its relationship to "Ctx 00" is not stated | doc (terminology) | Ambiguity as to whether it is the same as Ctx 00 | update: "Ctx 00 (Project Definition Baseline)" at first mention |
| P3 | L8 "uploaded documents"; L56 "reviewed in this turn" | Conversation artifacts; it does not say which documents were uploaded | doc | The record is not self-contained | update: list the documents used and replace "this turn" with the date |
| P3 | RSL, M-01–M-16, PRA, DCER, R0/R1 (L13, L19, L34, L65) undefined | — | doc | Self-containment | update: glossary or link |

**Areas confirmed consistent:** the states E-01…E-04 = PARTIAL/OPEN and E-05 = OPEN match between sections and table. L21 (do not confuse 200 kHz integration with occupied bandwidth, PRA/ERP with $P_c$, authorization with occupancy) is consistent with L30. All resolutions cited in the text (105/2020, 675/2026, 31/2025, 773/2023, SM.1268-5) have a locator in L58–63.

---

## 4. `E01_20261123_reconstruction_review.md`

**Verdict:** repairs needed. Two findings apply the method that the document itself advises against, and one figure does not add up.
**Internal authority:** the deterministic checks (L39–50) and the findings (L52–64) depend on the workbook `E01_20261123_amendment_evidence_register.xlsx`; the note at L13 states that this workbook is not available, so everything not reproduced remains declared content.

| Priority | Claim / location | Evidence / location | Owner | Impact | Repair |
|---|---|---|---|---|---|
| P2 | L54 E01-F01 (HIGH): HJE83/HJE79 "new" in the recitals but in the power-modification table; HJA28 "incorporation" although it was already present in February | L56 E01-F02: "Resolution 377/581 may contain intermediate changes … do not directly compare 111 against 675 as consecutive versions"; L49: HJE83/HJE79 were not found in February; L58/L60: the operative tables of 377 Arts. 1–7 and 581 were not extracted | internal | F01 is classified as a HIGH conflict by comparing February (111) directly with 675, exactly what F02 forbids. If 377/581 incorporated HJE83/HJE79 or withdrew HJA28, the "conflict" disappears | update: apply to F01 the same caveat as F02 (validate 377/581 before classifying it) or reclassify as NE/D |
| P2 | L24 sheet "QA Findings", count **11** | The document presents only six findings, E01-F01 to E01-F06 (L54–64) | internal | It is unknown what the other five are or whether any is relevant | update: list all 11 or explain the difference |
| P2 | L68 the reviewer must receive "a full February CSV, chronological amendment patch log, final consolidated row register, and machine-generated conflict list" | L62: the baseline was not exported or parsed; L79: "full national final state not assembled"; L13: the workbook is not available | internal (lifecycle) | The protocol presupposes deliverables that the document itself says do not exist | update: mark those artifacts as "to be produced" with an owner, or separate "existing deliverables" from "pending deliverables" |
| P2 | "Independent" with two meanings: L24 "Independent cross-document/computational checks"; L13 "reproduced independently"; L7/L82 "independent human source review not performed" | — | internal (terminology drift) | A reader may believe there was independent verification in the gate's sense | update: reserve "independent" for the human review; use "automated" or "self-check" for the computational checks |
| P3 | L80 "Automated transcription/count QA: PASS … and the four selected February status checks" | L44: those four records were "separately looked-up" (one-off lookup) | internal | It is unclear whether check 4 was automated or manual | update: "Transcription/count QA" without "Automated", or specify the method |
| P3 | L20 sheet "Feb Samples", count 10 | L49: ten of the 12 call signs of 675 were found in February; L44–48: four February records for 377 | doc | It is unknown whether the four from check 4 are among the ten | update: clarify the composition of the sheet |
| P3 | HIGH/CRITICAL severities in L54–64 | The scale is not defined | doc | Severities are neither comparable nor auditable | update: define the scale |
| NE/D | L11–24 workbook contents and L54 values for HJA28 (103.1 MHz, 1 kW, projected) | L13: the workbook is not available; check 5 and F01–F06 not reproduced | unresolved | The table figures and the findings cannot be verified from the document | resolve: recover or rebuild the workbook (as L13 already indicates) |
| P3 | CTX00-FRZ-01 (L84), RSL (L86), `zV`/`zX` (L86) undefined | — | doc | Self-containment | update: define or link |

**Areas confirmed consistent:** 81 + 17 = 98 (L41–43) matches the "377 Status" sheet (L17); 98 − 4 = 94 (L21) is correct; check 4 brings two cases in each direction, as L21 states; the 12 entries of 675 (L18) match L49; the 19 call signs of 581 (L19) match L60. The amendment sequence base → 377 → 581 → 675 is the same in L5 and L72, and the reference date (L3) matches L74.

---

## 5. `Admitted-Output Validity.md`

**Verdict:** repairs needed. The logic of the AOVM-2 matrix (classes, precedence, passes, primary reason) is consistent; the problems lie in references to content that does not exist in the document, in the ownership of the release rule, and in terms with two meanings.
**Internal authority:** Table 1 (AOVM-2, L152–168) and the transition contract (L77–144) govern over the generic gate sections; L172 states that the condensed triggers yield to the flag's own definition.

| Priority | Claim / location | Evidence / location | Owner | Impact | Repair |
|---|---|---|---|---|---|
| P1 | L17 "additional measurands described in this document"; L212 "the remaining parts of this document (the carrier-frequency procedure, the validation program V1–V10, commissioning, the Verification Profile, operational eligibility, evidence integrity, and the assessment states)"; L222 "All other quantities discussed below" | The document ends at L222: it contains none of those parts nor anything "below" | doc | The document declares as "candidate guidance" content that is not there; the reader cannot know what is excluded or where it is. It looks like an excerpt of a larger document whose references were not adjusted | update: remove the references or state the document where that content lives; if the excerpt is intentional, declare it in the header |
| P2 | L82–88: $S_{\mathrm{meas}} = \Phi_{\mathrm{valid}}(G_{A1},\ldots,G_{A7},F_1,\ldots,F_q)$ | L150: "A7 is a separate state domain and is not an input to measurement validity" (a general statement, not limited to admitted outputs) | internal | The generic contract includes A7 as an input and another sentence excludes it generally | update: either limit L150 to the admitted outputs, or remove $G_{A7}$ from $\Phi$ and from the list of validity gates (L45) |
| P2 | L27 "The … release rule of the two admitted outputs are defined in `00_sdr_sensor_design`"; L25 the document "owns … the Admitted-Output Validity Matrix that decides whether each admitted output is released" | L194–202 define release ("In this document an output is *released* when…") with their own conditions | internal (ownership) | Two declared owners of the release rule; if they differ, it is unknown which governs | update: state explicitly that L194–202 reproduce the rule from `00` and yield to it (as L172 does for the triggers), or assign ownership to this document |
| P2 | L144: "a row whose Basis is Proposal is provisional until validated" and only `HEADROOM_LOW` has Basis = Proposal (L159) | L204: $\Delta_{\mathrm{img}}$ (`IMAGE_SUSPECT`, DI-02) and $V_{\min}$ (`VACANT_SET_INSUFFICIENT`, DI-05) are *proposed* values; L206: $W_{\mathrm{DC}}$ (`DC_GUARD`, DI-01) has no proposed value | internal | Three rows depend on unvalidated numbers but are not marked provisional; the Basis column understates what is open | update: mark those rows (e.g., "`00` … + DI-02 open") or extend the L144 rule to rows with open thresholds |
| P2 | L202 disposition `SUPPRESSED` "meaning that the power value is withheld and/or that the occupancy state is released as `Uncertain`" | L196: occupancy $s_c$ is released "in every record"; L198 "The occupancy state $s_c$ is always released" | internal (terminology) | An output that is "SUPPRESSED" and at the same time "released" is contradictory on first reading | update: rename the occupancy disposition (e.g., `RELEASED_UNCERTAIN`) or clarify that `SUPPRESSED` refers to the determined value, not the record |
| P2 | "AOVM-2" with two meanings: revision of the matrix (L168 "revision AOVM-2", L21 "AOVM-2 classes") and fault-injection procedure (L144 "fault-injection procedure … (AOVM-2)", L200 "AOVM-2 injections") | — | internal (drift) | Ambiguity between the artifact and its verification method | update: e.g., "AOVM-2" for the matrix and "AOVM-2 fault-injection verification" for the procedure |
| P3 | L27 "their validity framework is the Admitted-Output Validity Matrix of `zV`" | L148: "This subsection is the controlled validity matrix" — the document refers to itself with an undeclared alias | doc | The reader does not know that `zV` is this document | update: declare the alias in the header or use the document's name |
| P3 | L198 "every record is screening evidence by the Authoritative Project Boundary (`00_sdr_sensor_design`)" | L3–13: the document itself has an "Authoritative Project Boundary — Current Scope" section | internal | It is unclear whether the boundary belongs to this document or to `00` | update: cite its own section or state that it is a copy of the one in `00` |
| P3 | L37 Gate A3: template valid "for the frequency, gain state, and reference plane" | L162 `TEMPLATE_INVALID`: "for the capture's sample rate, FFT grid, window, and gain state" | internal | Different template validity conditions in the gate and in the flag | update: align the gate text with the flag (L172 already gives precedence to the flag) |
| P3 | L35 Gate A2 includes "corrupted acquisition" | The table has no flag for corrupted acquisition (it does for overflow, frames, clipping, headroom) | internal | Gate condition with no flag to materialize it | update: map "corrupted acquisition" to a flag or remove it from the gate for the admitted outputs |
| P3 | L37 "required" for the noise template | L162: for power, `TEMPLATE_INVALID` is only Q (power is still released) | internal | "Required" suggests an invalidity that the table does not apply to power | update: "required for occupancy; qualifying for power" |
| P3 | "Requirements Baseline" (L7, L17, L216) and "Project Definition Baseline" (L11, L13) | The relationship between the two is not stated | doc (terminology) | Self-containment | update: one sentence relating both baselines |
| P3 | Gates A5 and A6 (L41–43) | L150: they do not apply to the admitted outputs, which are the only ones in the current scope (L17) | doc (misplaced content) | Definitions with no use in the current scope | move: to the candidate part, or mark them "candidate pipeline only" |

**Areas confirmed consistent:** the precedence `INVALID > NOT_EVALUABLE > QUALIFIED > VALID` is identical in L61–71 and L120–127 and is applied the same way in L132–138. The 13 rows of the table match the pass rule (rows 1–10 = pass 1; 11–12 = pass 2; row 13 = none) of L178–184. The gate → flag mapping of L150 matches the producers in the table. The example in L202 (occupancy `INVALID` due to `IMAGE_SUSPECT` with power `QUALIFIED`) matches row L165. `HEADROOM_LOW`/DI-12 is consistent in L144, L159, L204 and L208.

---

## 6. `Prototype-development Engine.md`

**Verdict:** consistent in its lifecycle structure; one real contradiction about the invalidation rule and minor terminology drift.
**Internal authority:** the document itself states (L3) that it is a derived copy of `zz_Workflow.pdf` and that the PDF governs; here only the consistency of the `.md` with itself is audited (the PDF is audited in section 9).

| Priority | Claim / location | Evidence / location | Owner | Impact | Repair |
|---|---|---|---|---|---|
| P2 | L47: after a return via R0/R1, "every Ctx 02 or Ctx 03 artifact that depends on the item **shall be marked invalid and shall satisfy its readiness conditions again**"; the same for prototypes and evidence | L87: an invalidated artifact remains invalid "until it is re-established … **or** the human reviewer, who is not the author of the correction, confirms that it is unaffected" | internal | L47 does not allow the reviewer-confirmation exception that L87 does allow; depending on which section is read, rework is mandatory or optional | update: add to L47 "subject to the confirmation rule for connectors R0–R3" or refer to L87 |
| P3 | L125–131: "shall contain: 1. …; **and** 2. …; 3. …" | The "and" after item 1 indicates that the list had two items and a third was added | doc | Wording; can be read as a list closed at item 2 | update: remove the "and" after 1 and place it before 3 |
| P3 | L123 "This paragraph replaces the earlier all-measurands output obligation …" | The earlier text is not in the document; it is change history inside normative text | doc (misplaced content) | The reader cannot know which obligation was replaced | move: to a changelog or footnote |
| P3 | L83 Figure 3 "closing with a formal post-verification review step" | L149 Figure 3 caption: "closing with critical reflection on the verified prototype" | internal (drift) | Two names for the same final step | update: a single name |
| P3 | Names of the artifact chain: L16–26 (6 links: … Prototype → Measured Verification); L155–163 (5 items: "Prototype and recorded verification evidence"); L175 Table 1 "Prototype Verification Evidence"; L20 "Architecture and Design" vs L159 "Architecture and Design Baseline" | — | internal (drift) | Chain with a different number of links and names depending on the section | update: unify the names and explain that "Prototype" and "Measured Verification" are grouped into artifact 5 |
| P3 | L63 "an item may remain open only if its responsible stage is verification" | L7 and L59: the responsible stages are Ctx 00–03; "verification" is not defined as a stage | doc | "Responsible stage" value outside the defined set | update: "responsible stage is the build-and-verification phase (Figure 3)" |
| P3 | Undefined aliases and acronyms: `Workflow` (L3), `zV` (L117), RSL (L137, without "(RSL)" at L127), E-01–E-05 and M-01–M-16 (L137), AOVM-2 / MQR / MCC (L123), $P_d/P_{fa}$ (L183) | — | doc | Self-containment | update: define at first mention |

**Areas confirmed consistent:** the deferral rules (L41–47), register rules (L59–65) and build-readiness rules (L69–81) are mutually consistent: what goes through R0/R1 is not "rerouted" (L61) and Ctx 03 only leaves verification items open (L63, L79). The proportionality exception for the regulatory list (L133) is stated explicitly against the proportional check of L141. R0-REG-01 is described identically in L51, L123 and L137 (it approves the two-output interpretation; Ctx 00 remains OPEN). $\mathcal{O}_{\mathrm{adm}}=\{P_c,s_c\}$ is consistent in L117 and L121.

---

## 7. `00_sdr_sensor_design.md`

**Verdict:** repairs needed, but the technical core is sound. The definitions of $P_c$, $s_c$, the detector, the release rule, the output package, the deferred-items register and the AOVM-2 verification are mutually consistent, and the internal calculations that were checked add up. The defects lie in the inclusion rule of the regulatory list, in the capture-plan example, in a symbol collision and in an impossible closure stage.
**Internal authority:** the glossary (L18–47) sets the rule "one term, one spelling, one definition site"; the Phase 2 formulas are declared single definitions (L501, L524, L573); the deferred-items register (L761–783) is the destination of every "proposed/provisional" value (L763).

| Priority | Claim / location | Evidence / location | Owner | Impact | Repair |
|---|---|---|---|---|---|
| P2 | L84: the RSL "names every instrument that **sets a limit, tolerance, or measurement method** … or that governs how a measured value is expressed or relied on"; IEC 62106, IEEE 802.22 and the HackRF documentation are left out "so they are not entries" for not meeting that criterion | RSL-3 (L110 "sets no limit"), RSL-6 (L137 "None: planning reference; no limit … is used"), RSL-7 (L146 "None in Colombia"), RSL-8 (L155 allocation context) and RSL-2 (L101 "listed by a recorded choice") do not meet it either, yet they are entries | internal | The inclusion rule is applied unevenly: it excludes technical references and includes others that set nothing | update: broaden the L84 criterion (e.g., "or that frames/contextualizes an entry") or move RSL-3/6/7/8 to a list of context references |
| P2 | L72: "Every instrument used by the project is recorded in the Regulatory Source List below" | Same paragraph, L72: ITU-R BS.412, SM.1268, HackRF documentation, IEC 62106 and IEEE 802.22 are sources used; L84 excludes three of them from the RSL | internal | Absolute statement contradicted two lines later | update: "Every regulatory instrument used…" |
| P2 | L433 and Table 1.8 (L425): the 93/103 MHz arrangement "remains a permitted reference implementation only if it also satisfies the capture-plan rules" | L439: "The 93/103 MHz example … cannot be met" | internal (staleness demonstrated in the document itself) | The document keeps as a permitted example an arrangement that it itself proves impossible | update: replace the L425/L433 example with the 95/101 MHz one, or say "not permitted (see capture-plan rules)" |
| P2 | L439: "two captures with LOs at 95 and 101 MHz and a usable span of at least 8 MHz on each side of the LO serve every channel; **a third capture or shifted centres are then required**" | The first half states that two captures suffice; the second requires a third | internal | Contradictory instruction on the capture plan, which is a requirement of FRQ-001 | update: the final sentence probably meant "otherwise (usable span below 8 MHz), a third capture…"; fix the logical connective |
| P2 | L182 RSL-11 governs "how the expanded uncertainty $U_c$ and its coverage factor are expressed" | L268–271: $U_c$ is the **fraction of Uncertain scans**; the power uncertainty is $U_{P,c}$ (L333) | internal (symbol collision) | The same symbol names two different quantities, in a document whose glossary requires a single spelling per term | update: in RSL-11 use $U_{P,c}$ (or $U_{\text{cal}}$) |
| P2 | Table 1.11 DI-05 ($V_{\min}$): Stage **Ctx 02**; closure "after the site check of **Phase 5** on the intended sites" | L763: Ctx 02 items are closed or rerouted before the Ctx 02→03 gate; L682–686: Phase 5 is field validation, after construction | internal (lifecycle) | The closure condition can only be met after the gate at which the item must be closed | update: either change the condition to a pre-build site check (e.g., inventory of assignments at the intended sites), or change the stage and justify the rerouting |
| P2 | Table 1.5: M-09 "candidate 3.31/**5.1.12**"; M-03/M-04 "5.1.3"; M-08 "5.1.8"; M-11 "5.2.3"; M-12 "5.2.4–5.2.5"; M-13 "3.53/5.2.6" | RSL-1 "Clauses used" (L91) does not include 5.1.3, 5.1.12, 5.2.3, 5.2.4–5.2.5 or 3.53; Table 1.4 (L280) assigns field strength to "3.31 and **5.1.8.1**" | internal | Two clause assignments for the same quantity, and Table 1.5 cites clauses that the RSL, declared "the only source-list owner" (L289), does not record | update: add the candidate clauses to RSL-1 as "candidate, not read" or align M-09 with Table 1.4 |
| P2 / NE-D | L573: the ANE Manual "defines" an 8–12 dB range and "also identifies FM/BC 88 MHz–108 MHz as requiring band-specific background-noise treatment" | L165 RSL-9: "Read from published text: **No**: cited as quoted …; not read in this review" | internal (unsupported claim) | The only declared basis of OCC-002 describes in detail the content of a source that the document itself says it has not read | resolve: read the source (E-04) or phrase L573 conditionally ("as quoted in …") until RSL-9 is read |
| P3 | L30 and L84: each RSL entry has **six** fields | L80 (Version Rule) requires **seven** attributes (authority, identifier, version, **effective date**, clauses, quantity, whether it was read) | internal | "Effective date" has no field of its own in the entries | update: add the field or explicitly merge it with "Edition or date applied" in L80 |
| P3 | L47 "H6 D5\*" for `Workflow` | L43 Table 1.2: "D5\*" | internal | Two revision identifiers for the same document | update: unify |
| P3 | L20: "Each term below has one spelling and **one definition site**" | L28: $C_{\text{cal}}$ "Defined in `00`, Phase 0 **and** Phase 2"; L813–833: a second terminology list within the same document (redefines e.g. "Served channel", already defined at L437) | internal | The glossary rule is not met within the document itself | update: merge the *Terminology* list into the glossary and give $C_{\text{cal}}$ a single site |
| P3 | Symbol $k$ used as bin index (L484, L506–521: $S_j(k)$, $T_j(k)$) and as threshold multiplier (L537 $k\hat\sigma_j$, DI-04) | Same block of equations | internal (symbol collision) | Ambiguous reading of the detector equations | update: rename the multiplier (e.g., $\kappa$) |
| P3 | Table 1.10 PWR-001 → "DI-08 to DI-11, DI-15" | Table 1.11: DI-10 and DI-11 govern "Output package", not PWR-001 | internal | Imprecise verification ↔ deferred-items mapping | update: align the "Governs" column or the range in Table 1.10 |
| P3 | Table 1.5: M-06 "Outside **receiver capability** boundary", M-07 "Outside **current system** boundary" | Table 1.4 (L280–281): both "Outside the system boundary" | internal (drift) | Three names for a single disposition | update: use "outside the system boundary" |
| P3 | L672 "Channel silent" uses $T_{\text{on-air}}$ and ">90% duty cycle"; L678 "declared margin" | No value and no entry in the deferred-items register (L763 requires every unset value to be recorded) | doc | Alert without parameters | update: give a value or create a DI |
| P3 | L698 "licensed stations" | L350 and L101: assignment, projected status and authorization are distinguished; "licensed" is not defined | internal (terminology) | Reintroduces the confusion that L350 warns about | update: "assigned stations" (or define "licensed") |
| P3 | L792 "log drift trend in `health`" | Table 1.9 (L644): the `health` schema has no frequency/drift field | internal | Mitigation with no field to record it in | update: add the field or change the mitigation |
| P3 | Table 1.7 MAP-001 "±5 kHz **at 100 MHz**" | L617: the procedure verifies it on ≥5 channels, including the lowest and highest in the band | internal | The target states one frequency while the verification covers the band | update: "±5 kHz across FRQ-001" |
| P3 | L182 RSL-11 governs "the OCC-001 reporting" | L614: OCC-001 is reported with Clopper–Pearson intervals, not with GUM expanded uncertainty | internal | Imprecise attribution of the standard | update: limit RSL-11 to PWR-001 / $U_{P,c}$ |
| P3 | L789 "periodic periodic verification"; L47 "CGBS" and L776 "D2-OI-1" undefined | — | doc | Wording / self-containment | update |

**Areas confirmed consistent (checked):** the storage budget (L722): 25 fields = 8 numeric + 2 boolean + 15 strings; R = 546 B (474 B without the limit fields); 103 × 546 B × 17,280 ≈ 0.97 GB/day (0.84 GB without limits); 7 days ≈ 6.8 GB, all correct. The Clopper–Pearson figures (L614: 19/20 → lower bound ≈ 75 %; L744: 20/20 and 14/20 overlap) are also correct. The five power-comparison states and the four occupancy states match Table 1.6. The 15 DI entries in Table 1.11 cover every value marked as proposed/provisional in the body (Δ_img, V_min, Δ_det, ε_C, 6 dB, ±3 dB, MAP-001, form of $U_{P,c}$); the exception is the L672 alert. The Free release conditions (L559, L569, L735) match. The document itself discloses the RSL gaps (L188: 2025 resolutions and 406/2026). All internal anchors (`#signal-processing-chain`, `#risk-register`, `#writer-service`, `#deployment`, `#requirement-verification-procedures`, `#hackrf-one-hardware-characterization`) exist, and the figure sources (`../info_sdr_pipeline_zn/Figures/End2End.tex`, `Phase1.tex`) are in the repository.

---

## 8. `Technical architecture and design.md`

**Verdict:** repairs needed. This is the document with the most internal defects. The equations that were checked are correct, and the clauses that bound the scope (L3–11) are clear. The problems are structural: the same procedure is described twice with different rules, Stage 6 is separated from the others by three parts of the document, there are cross-references pointing to the wrong section, and the future framework (Part III) contradicts itself about when the Conditional Compliance-Grade class exists.
**Internal authority:** the *Scope fence* (L5) and the ownership clause (L3) govern the entire document: nothing it says binds the admitted outputs. L7 (UNV-1/UNV-2) states that every description of the *notebook* is a specification of what it *shall* do, not a verified description.

| Priority | Claim / location | Evidence / location | Owner | Impact | Repair |
|---|---|---|---|---|---|
| P2 | Carrier-frequency procedure described twice: L176–754 (Part II, "Reference Processing Sequence") and L1983–2562 + L3432–3626 ("Reference Carrier-Frequency Estimation Procedure"), with different rules: (a) L224 "Absolute power calibration is not required solely to estimate carrier center frequency" and L419 "spectral amplitudes may remain in relative units", versus L2170/L2200/L2216, where Stage 3 "computes the calibrated wideband PSD" and $C_{\text{cal}}$ "shall be obtained from a valid calibration record"; (b) L363 percentile baseline **without** correction, versus L2156: "The provisional baseline **shall be divided by $c_K(p)$**… Without this correction, noise-only bins … are masked as occupied" | — | internal (duplication with conflict) | Depending on which description is followed, amplitude calibration is optional or mandatory, and the baseline is corrected or not (without correction, according to L2156, the method itself marks noise as occupied) | merge: a single description of the procedure; resolve (a) and (b) explicitly |
| P2 | L602: "No implementation-default estimator order shall be used when a validated estimator-selection contract is absent … no estimator shall be selected" | L2507–2513: fixed *notebook* order (peak → centroid → edge); L2491 uses the same cascade; L7 (UNV-1) says those descriptions specify "what it shall do" | internal | The document forbids a default order and at the same time specifies one | update: have L2507–2513 state that this order is the proposed content of $\mathcal{S}_{\text{est}}$ and does not apply without a validated contract |
| P2 | 9 cross-references to "Section 'Measurement Capability, Platform Limitations, and Suitability'" point to content that is in another section: array fusion rules (L2840, L3048) and array coordination procedure (L2948, L3022), which are in *Array-Level Coordination* (L3326); destination of the decision logic (L2962, L2964), which is in *Compliance Decision Logic and Uncertainty Handling* (L2966); escalation (L3021), which is in *Policy Override and Escalation* (L3036); uncertainty-budget procedure (L3592, L3612), which is in *Uncertainty Budget and Reporting* (L3628) | The other 7 references to the same title (L59, L2734, L2790–2796, L2850) do point to content in that section | doc (broken links) | The reader reaches a section that does not contain what was promised; it looks like an error when converting LaTeX references | update: fix the 9 targets |
| P2 | Part III: L2578 Conditional Compliance-Grade = "the required qualification **has not yet been completed or certified**"; L2632: records with invalid qualification move to "Conditional Compliance-Grade or Screening-Grade"; Table 2 (L2781, L2784) assigns the CCG class **as baseline** to occupied bandwidth and occupancy | L2810: "Conditional Compliance-Grade shall **never be entered without a current valid MCC**"; L2744/L2814: "the absence … of the applicable MCC shall place the affected measurand in **Screening-Grade**"; L3290 requires an MCC only if Compliance-Grade was reached "through the Conditional path", while L2742 always requires it | internal | The future framework does not allow deciding when a quantity is CCG: the definition says "not certified" and the state machine requires a certificate | resolve: choose one semantics (CCG as a baseline ceiling without MCC, or as an execution state with MCC) and align L2578, L2632, L2744, L2810 and L3290 |
| P2 | L2774: for Screening-Grade quantities, the Table 2 items "are mandatory qualifications that must be satisfied before the measurand output is used **for any monitoring purpose**" | Calibrated received power is Screening-Grade in Table 2 (L2779) and is an admitted output; L5: "No parameter set here changes the value, the validity state, or the release of an admitted output"; L2779 refers to `zV` | internal | Read literally, L2774 makes the current use of $P_c$ conditional on requirements of the future framework | update: add "under the optional future framework" to L2774 |
| P2 | L2784 (Table 2, occupancy): "the **Stage 4 default margin of 8 dB** shall not be used for compliance reporting…"; L3424: "The detection margin $\Delta_\text{det}$ shall be established by the validated occupancy procedure" (in the context of "current occupancy screening") | L2244–2250: the Stage 4 $\Delta_\text{det}$ belongs only to the candidate procedure, and that of the admitted detector "is stated only in `00_sdr_sensor_design`; this document does not restate it"; L3170 repeats it | internal | Mixes the candidate procedure's margin with that of the admitted occupancy detector, exactly what L5 and L2244 forbid | update: in L2784 and L3424 name the candidate parameter and refer the admitted detector to its owner |
| P2 | "Frequency deviation" / "deviation" for the carrier's offset from the assigned frequency: L192 "the corresponding frequency deviation is $\Delta f_c$", L626, L2527 | L3222: $\Delta f_c$ = "Carrier frequency error"; L3200 and L3227: "peak deviation" $\Delta f_{\max}$ = FM modulation deviation | internal (terminology collision) | In FM, "frequency deviation" is the modulation deviation; using the term for the carrier error conflates two quantities of the catalogue | update: "frequency offset" or "carrier-frequency error" in L192, L626, L2527 |
| P2 | Stage 6 of the procedure (L3432–3626) | Stages 1–5 are in L1983–2562; Parts III, IV and V lie between them; Stage 6 appears inside "Measurement Capability, Platform Limitations, and Suitability" | doc (misplaced content) | The procedure cannot be read continuously | move: place Stage 6 right after Stage 5 |
| P2 | L3328: the array material is "candidate material and bind nothing" | L3332: "Array-level screening aggregation **shall** use only nodes whose residual mismatch remains within predefined acceptance limits"; L3334, L3338, L3340 impose "shall" on current *screening* aggregation | internal | Material declared non-binding but worded as a requirement for the current scope | update: mark L3330–3340 as candidate ("would", or "under a future aggregation rule") |
| P2 | L53: pipeline "Implemented … to enable **automated regulatory assessment**" | L144: "explicit boundaries between automated technical processing and subsequent authorized regulatory action"; L1337 "shall not independently establish formal regulatory compliance"; L7: the reference implementation is not verified (UNV-1) | internal | The figure caption claims implementation and automatic regulatory assessment, against the boundary the document itself declares | update: "Candidate … pipeline … supporting personnel review" |
| P2 | L1089–1095: procedure validation states (`VALIDATED`, `CONDITIONALLY_VALIDATED`, `NOT_VALIDATED`, `VALIDATION_INCOMPLETE`) | A procedure with one unmet criterion and another untested one satisfies both `NOT_VALIDATED` and `VALIDATION_INCOMPLETE`; there is no precedence order (unlike the node states, L1257, and verification states, L1814); L1981 says only node and verification have a rule | doc (lifecycle conflict) | Ambiguous state assignment | update: add a precedence order |
| P2 | L1257: `DEGRADED` requires "the affected capability is declared by the active monitoring profile"; if it is not, "`OPERATIONAL`: otherwise" | — | doc | A node with an active `MEASUREMENT_BLOCKING` condition on an undeclared capability remains `OPERATIONAL` | update: define the state for that case (e.g., `DEGRADED` by default or `OUT_OF_SERVICE`) |
| P3 | L2156: the sentence "A time percentile also cannot remove a continuously transmitting FM station, … `00_sdr_sensor_design`." is **repeated verbatim** twice in a row | — | doc | Editing error | remove: one of the two |
| P3 | Formal decision states: L2688 canon `COMPLIANT`, `NON_COMPLIANT`, `UNCERTAIN`, `UNABLE_TO_CONCLUDE` | L2913, L2980, L2999: `NON-COMPLIANT` (hyphen); L2918, L3018, L3021, L3042: `UNRESOLVED`, which is not in the canon | internal (drift) | Spellings and states outside the canonical set | update |
| P3 | L3108 and L3324: "the Uncertainty Budget Contract and Compliance Decision Logic Contract **defined below**" | They are **above**, in Part III (L2634, L2668) | doc | Stale positional reference | update: "defined in Part III" |
| P3 | L2772: "An optional future MCC template … is provided in “”." | Empty reference; the template is in Annex A (L3054) | doc (broken link) | — | update: "Annex A" |
| P3 | L2794 and L2796: notes "**d**" and "**e**" of Table 2 | The table only invokes notes a, b and c | doc | Orphan notes | update: link them or remove them |
| P3 | L2790: the target section contains "the full GPSDO requirement" | L3426: "a GPSDO is not a system-level requirement for the present occupancy/power baseline" | internal | The cross-reference promises a requirement that the target denies for the current scope | update: "the conditional GPSDO rule" |
| P3 | L62: ±2 kHz at 100 MHz "**exceeds** carrier-frequency compliance tolerance" | L2891: the reference tolerance is 2000 Hz; ±2 kHz **equals** it | internal | Imprecise wording | update: "reaches or exceeds" or "leaves no margin" |
| P3 | L59: ideal image rejection "0 dB mirror rejection (ideal)" | L59 practical "<−40 dBc"; ideal rejection is infinite, not 0 dB | doc | Inverted ideal value | update: "∞ (ideal)" |
| P3 | Symbols: $k$ as bin index (L386 ff.) and as coverage factor (L1070, L3726); $\varepsilon_\text{ref}$ (L621) versus $\varepsilon_\text{cal}$ (L2522); $f_\text{assigned}$ (L629) versus $f_\text{target}$ (L2530) for the same difference; $B_\text{occ}$ (L3225) versus $B_{99}$ (L2338); $f_\text{left}/f_\text{right}$ (L528) versus $f[k_s]/f[k_e]$ (L463) | — | internal (drift) | Ambiguous reading of the equations | update: unify notation |
| P3 | L3558 `HEADROOM_LOW` "when $H_\text{ADC}<6$ dB" | L2064: definition "if $H_\text{ADC}<6$ dB **and** $\neg$`ADC_CLIP`" | internal | Incomplete definition in the second mention | update |
| P3 | L3574: "the reason field shall list the **independently suppressive flags** in the order … `LOW_SNR`" | L3554: `LOW_SNR` is "diagnostic; not a release criterion" | internal | `LOW_SNR` appears both as "suppressive" and as diagnostic | update: "the flags, in the order…" |
| P3 | Worked example (L3833–3847): $k=2$ with Type A block repeatability | L2491: 4 blocks by default (ν = 3); L3729: with finite ν_eff, $k$ is taken from Student's t at 95.45 %; L3646 recommends n ≥ 10 | internal | The example does not apply the document's own coverage rule | update: state the assumed ν (or n ≥ 10) in the example |
| P3 | Structure: level-1 heading L176 inside Part II and L3406 inside Part V; pipeline-stage bullets split between L148–174 (Part II) and L3132–3158 (Part IV); heading "### 99% Occupied-Bandwidth Estimation" (L2290) inserted in the middle of Stage 4, which continues at L2351 | — | doc | Hard to navigate | move: reorganize (fits with the reconstruction of the procedure) |
| P3 | L1 title "… FM Broadcast **Compliance Assessment**"; L17 "compliance monitoring system" | L5, L27: support document, *screening*, binding nothing | internal | The title contradicts the declared role | update: title aligned with "screening and compliance-assessment support" |
| P3 | Undefined or unreferenced: "Measurement Processing Engine" (L180), $P_\text{excess}$ and $\mathcal{R}$ (L541), AFP used (L3340) before being defined (L3346), ISO 14253-1 (L2992) missing from the references (L3849–3853), commented-out architecture figure (L37, declared) | — | doc | Self-containment | update |

**Areas confirmed consistent (checked):** the parabolic interpolation ($\delta=\tfrac12(p_{-1}-p_{+1})/d$, L506 and L2450) is correct. $c_K(p)$ for K = 16, p = 0.1 gives 0.1649 → −7.8 dB, and the population figure −ln(0.9) = 0.105 → −9.8 dB (L2156) is also correct. The density normalization $-10\log_{10}(f_s N_\text{noise})$ with a unit-RMS window (L2236) is consistent with L2191. In the worked example, $u_c$ ≈ 550 Hz and $U$ ≈ 1100 Hz, and the 244 Hz bin spacing for 2 MHz / 8192, are correct. The GUM formulas (L3641–3729) are correct as well. The decision rule in L1657–1677 partitions without gaps; `GB-01` (L2694–2724) and the *Conservative Guard-Band Rule* (L2992–3006) match. The anchors `#compliance-decision-logic-and-uncertainty-handling`, `#fm-measurement-catalogue-and-traceability-requirements` and `#combined-and-expanded-uncertainty` exist. The caveats about the *notebook* (UNV-1) and about unread external sources (UNV-2, L3194, L3412) are stated consistently.

---

## 9. `zz_Workflow.pdf`

**Verdict:** repairs needed. The PDF text matches its Markdown copy in content (section 6), so it inherits its text findings. It also has its own layout defects and inconsistencies between figures and text.
**Internal authority:** the normative text (pp. 1–5, 8–10) defines artifacts and rules; the figures (pp. 4, 6, 7) illustrate them and their caption (p. 4) says they refer to "the full output names".
*Locations by PDF page number (10 pages). Text extracted with `pdftotext` and visually verified on pp. 1 and 6.*

| Priority | Claim / location | Evidence / location | Owner | Impact | Repair |
|---|---|---|---|---|---|
| P2 | p. 1, "Engineering lifecycle backbone. The engine **shall preserve** the following development chain: Project Definition → … → Prototype → Meas" | The line is cut off at the right margin: the last link ("Measured Verification") is not printed (verified on the rendered page) | doc (layout) | The chain the document requires to be preserved appears incomplete in the canonical source | update: split the equation into two lines or shrink it |
| P2 | Names of stage outputs in the text: Ctx 02 → "Architecture and Design Baseline" (p. 8), Ctx 03 → "Build and Verification Specification" (pp. 1, 3: "Connector A carries the Ctx 03 Build and Verification Specification") | Fig. 2 (p. 6): Ctx 02 → "Selected Architecture + Implementation Plan"; Ctx 03 is called "Executable Implementation Contract" and its output "Executable Prototype Build Package", which is also what connector A carries (pp. 6–7); Fig. 1 (p. 4) "Build Package", and its caption says "see Figures 2–3 for the full output names" | internal (text ↔ figures) | The "full" names referred to by the caption do not match the artifacts defined in the text; it is unknown whether they are the same artifact | update: label the figures with the names from the text, or state the equivalence |
| P2 | p. 2: after a return via R0/R1, the dependent artifacts "shall be marked invalid and shall satisfy its readiness conditions again" | p. 3: they remain invalid "until … re-established … **or** the human reviewer, who is not the author of the correction, confirms that it is unaffected" | internal | Same as in section 6: one invalidation rule without an exception and another with an exception | update: refer the p. 2 rule to the p. 3 rule |
| P3 | p. 3 "closing with a formal post-verification review step" | Fig. 3 (p. 7): "Critical Reflection" box; caption "closing with critical reflection" | internal (drift) | — | update: a single name |
| P3 | p. 4: list "shall contain: 1. …; and 2. …; 3. …" | — | doc | Same as in section 6 | update |
| P3 | p. 4: "This paragraph replaces the earlier all-measurands output obligation" | Change history inside normative text; the replaced text is not present | doc | — | move: to a changelog |
| P3 | Artifact chain: p. 1 (6 links), p. 8 list (5) and Table 1 ("Prototype Verification Evidence") | — | internal (drift) | — | update |
| P3 | p. 2: "an item may remain open only if its responsible stage is verification" | The defined stages are Ctx 00–03 (p. 1) | doc | — | update |
| P3 | pp. 3 and 5: "00 sdr sensor design" | The underscores of the document name were lost during typesetting (the other names keep their form) | doc (layout) | The cited document name does not match the actual identifier | update: escape the `_` in LaTeX |
| P3 | Undefined aliases and acronyms: `zV` (p. 3), RSL (p. 5), E-01–E-05, M-01–M-16 (p. 5), AOVM-2, MQR, MCC (p. 4), $P_d/P_{fa}$ (p. 9); the document carries no revision identifier or date | — | doc | Self-containment; a canonical document without a revision cannot be cited precisely | update |

**Areas confirmed consistent:** the same as in section 6 (deferral, register and build-readiness rules; explicit proportionality exception for the RSL; uniform description of R0-REG-01). In addition, the defect paths of Fig. 3 (R0 → Ctx 00 problem/scope, R1 requirement, R2 design, R3 implementation) match the text on p. 3, and Fig. 2 draws only the Ctx 01→02 and Ctx 02→03 gates, as the text states (p. 1).

---

## 10. `01Predesign03-3.pdf`

**Verdict:** broadly consistent; two real conflicts (power supply and LNA coverage) and minor layout and identification defects.
**Internal authority:** the specification tables (Tables 1–9) and the power design section (p. 8) govern over the design notes.
*Locations by PDF page number (13 pages).*

| Priority | Claim / location | Evidence / location | Owner | Impact | Repair |
|---|---|---|---|---|---|
| P2 | p. 8: "A **5 V/5 A USB-C supply** or a properly rated PoE+ power path is recommended **for the complete node**" | p. 8, Table 8: total **peak** power 26.5 W, while 5 V × 5 A = 25 W; p. 8: recommended envelope 25–30 W; p. 9: "The supply should be sized **above the estimated peak load**"; p. 3 (Table 2) and p. 4: the 5 V/5 A supply is for the Pi, and "system-level power should be budgeted separately" | internal | The supply recommended for the complete node falls below the peak the document itself estimates, contradicting its own sizing rule | update: recommend a ≥ 30 W supply for the node (or separate the Pi's supply from the front-end's) |
| P2 | p. 1 (properties table): target range **70 MHz–6 GHz**; Fig. 1 places the ZX60-33LN-S+ LNA in the common path | p. 5, Table 5: ZX60-33LN-S+ covers **0.5–4 GHz**; the optional AGLNA035082 LNA covers 3–4 GHz | internal (omission) | There is no LNA for 70–500 MHz (including the 88–108 MHz FM band) nor for 4–6 GHz, and the document does not state this | update: declare the gap in Table 5 / Table 10 or add an LNA for VHF and for 4–6 GHz |
| P3 | p. 5, Table 4, 4.0–6.0 GHz row: "…bands below 6 GH"; p. 6, Table 6, 10 MHz row: "verify SDR lock and res…" | Text cut off at the right margin (verified on rendered page 6) | doc (layout) | Part of the validation requirement for the 10 MHz reference is lost | update: adjust the column width |
| P3 | p. 12: "A GPSDO is **optional** for basic indoor spectral surveys and occupancy monitoring" | pp. 5–6: "In the proposed laboratory prototype, the GPSDO provides a stable 10 MHz reference…"; the GPSDO appears in Fig. 1, Table 8 and the BOM (Table 9) | internal | It is unclear whether the laboratory prototype includes the GPSDO or not | update: say "included in the reference configuration; optional for basic surveys" |
| P3 | Document without date, revision, author or status (only the file name "03-3" suggests a version) | — | doc | The revision cannot be cited or controlled | update: document control block |

**Areas confirmed consistent (checked):** Table 8 adds up correctly (typical 7 + 2 + 0.5 + 0.1 + 0.1 + 1 + 0.5 + 1 = 12.2 W; peak 15 + 3 + 0.8 + 0.2 + 0.5 + 2 + 2 + 3 = 26.5 W), and so does Table 9 (core 300 + 80 + 5 = 385 USD; total 1,030 USD, consistent with the "~$1,000" on p. 1). The antennas (70–700 MHz and 0.7–6 GHz) and the preselector bank (p. 5) cover the target range without gaps. The 10–15 Msps recommendation is the same on pp. 2, 3, 4 and 11, and the ">6 GHz" limitation (Table 10) is consistent with the declared range. The conclusion ("laboratory-grade … rather than … compliance-grade", p. 13) matches Table 10.

---

## Suggested repair order

1. **`Admitted-Output Validity.md`, P1:** resolve the references to non-existent content (L17, L212, L222). Today the document declares as "candidate guidance" parts it does not contain.
2. **Conflicts that change a technical decision:** the 93/103 and 95/101 MHz capture plan and the DI-05 closure stage in `00_sdr_sensor_design.md`; the double description of the carrier procedure and the estimator order in `Technical architecture and design.md`; the R0/R1 invalidation rule (Workflow `.md` and PDF); the node power supply in `01Predesign03-3.pdf`.
3. **Ownership and authority:** the owner of the release rule (`Admitted-Output Validity.md`), the RSL inclusion rule (`00`) and the semantics of Conditional Compliance-Grade (Part III of `Technical architecture…`).
4. **Links and references:** the 9 misdirected cross-references and the empty reference in `Technical architecture…`; the stale header of `REGULATORY_CHANGELOG…`.
5. **Terminology and symbol drift** ($U_c$, $k$, "deviation", "independent", AOVM-2, `SUPPRESSED`) and, last, the P3 wording and layout items.

## Unresolved decisions (require author or authority)

- `E01_20261123_reconstruction_review.md`: recover or rebuild the `.xlsx` workbook; without it, the sheet table and E01-F01…F06 cannot be verified.
- `00_sdr_sensor_design.md` L573 / RSL-9: read the ANE Manual before keeping the description of its content as the sole basis of OCC-002.
- `Technical architecture and design.md`, Part III: choose the semantics of Conditional Compliance-Grade (baseline ceiling without MCC or state with MCC).
- `R0-REG-01_DECISION_ACCEPT_20261123.md`: identify the project authority and the evidence of its instruction.

## Changes made

In the audit (*audit only* mode), none: the only file created was this report. Subsequent repairs are recorded in the next section.

## Repairs applied (2026-12-09, *check and fix* mode)

After this audit, each document's repairs were applied with exact-text patches (each replaced fragment had to appear exactly once). They were then validated with a per-finding check script (text removed or present), relative links and `$$` balance. Result: all checks pass; the two initial alerts were false positives of the script itself.

| # | Document | Status | Notes |
|---|---|---|---|
| 1 | `R0-REG-01_DECISION_ACCEPT_20261123.md` | Repaired | The authority's identity remains "to be supplied" (pending decision) |
| 2 | `REGULATORY_CHANGELOG_RGC_20261123.md` | Repaired | Revision ↔ file ↔ alias table; there is no hash or path distinguishing original from candidate, and this is stated |
| 3 | `CTX00_E01-E05_EVIDENCE_ASSESSMENT_20261123.md` | Repaired | Closure criteria for E-02…E-05 derived from the "Not achieved" lists |
| 4 | `E01_20261123_reconstruction_review.md` | Repaired | F01 marked as provisional; the other 5 of the 11 QA Findings and the severity scale cannot be recovered without the `.xlsx` workbook |
| 5 | `Admitted-Output Validity.md` | Repaired (including the P1) | `SUPPRESSED` is clarified rather than renamed, because `zX` also uses the name |
| 6 | `Prototype-development Engine.md` | Repaired | Derived copy: the changes are recorded for the PDF as W-04…W-15 in `zz_Workflow_pending_changes.md` |
| 7 | `00_sdr_sensor_design.md` | Repaired | DI-05 moves to the Verification stage (user decision); new DI-16 for the alert parameters; threshold $k$ → $\kappa$ |
| 8 | `Technical architecture and design.md` | Repaired with bounded resolution (user decision) | Both descriptions of the procedure are kept, with an explicit resolution note; Stage 6 was moved right after Stage 5; CCG = baseline ceiling without MCC (user decision) |
| 9 | `zz_Workflow.pdf` | Pending at source | No LaTeX source; changes W-04…W-15 in `zz_Workflow_pending_changes.md` |
| 10 | `01Predesign03-3.pdf` | Pending at source | No source; changes P-01…P-05 in `01Predesign03-3_pending_changes.md` |

**Not applied (outside the bounded repair or without evidence):**
- `Technical architecture…`: full merge of the two descriptions of the procedure and reorganization of the level-1 headings (L176, L3406) and of the pipeline bullets split between Parts II and IV. Requires a reconstruction (`hai-rewrite-doc`).
- `Technical architecture…`: the symbols $k$ (bin index and coverage factor) and $f_{\text{target}}$/$f_{\text{assigned}}$ are clarified with notes, not renamed throughout the document.
- `00_sdr_sensor_design.md`: "CGBS" (still open as Q-01) and "D2-OI-1" are not defined; there is no source for their meaning.
- The identity of the R0-REG-01 authority, the E-01 `.xlsx` workbook, the reading of RSL-9 (L573 remains conditional, "as quoted"), the revision identifier of `Workflow` and the document control block of `01Predesign03-3.pdf` remain pending with the author.
