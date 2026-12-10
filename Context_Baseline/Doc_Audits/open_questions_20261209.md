# Open questions and pending issues — `Context_Baseline/`

**Created:** 2026-12-09
**Source:** findings of the ln-53 documentation audit ([`ln-53_documentation_audit_20261209_EN.md`](ln-53_documentation_audit_20261209_EN.md)) that are still open after the corrections of 2026-12-09 (Q-01 to Q-05), and findings of the internal-consistency audit ([`hai-audit-docs_internal_audit_20261209.md`](hai-audit-docs_internal_audit_20261209.md)) that change meaning or structure and need a human decision (Q-06 to Q-27, added 2026-12-10).
**State:** every item below is OPEN. None blocks current work.

## Summary

| ID | Topic | Priority | What is needed to close it |
|---|---|---|---|
| Q-01 (H-04) | Undefined term "CGBS" and revision labels A\*, D5\*, H6 D5\* | Low | A decision: rewrite the sentence without the term, or supply its meaning |
| Q-02 (H-06) | Role of `01Predesign03-3.pdf` | Low | A decision: base input, historical reference, or remove from the folder |
| Q-03 (H-10) | Size and mixed content of `zX` | Low | A decision: split it, or leave it as it is |
| Q-04 (H-12) | Same "boundary" text copied in two documents | Low | A decision: keep both copies, or keep one and link to it |
| Q-05 (H-13) | LaTeX source of `zz_Workflow.pdf` is missing | Low | The `.tex` file, when found |
| Q-06 (IA-5.1) | `zV` points to parts it does not contain | High | A decision: remove the references, point to `zX`, or declare `zV` an extract |
| Q-07 (IA-5.3) | Two owners of the release rule (`00` and `zV`) | Medium | A decision: which document owns the release rule |
| Q-08 (IA-5.2) | Gate A7 is an input of $\Phi_{\mathrm{valid}}$ and also excluded from validity | Medium | A decision: is A7 an input of measurement validity or not |
| Q-09 (IA-5.4) | Matrix rows that depend on open values are not marked provisional | Medium | A decision: mark them, or widen the rule |
| Q-10 (IA-5.5, 5.6) | `SUPPRESSED` for an occupancy state that is released; two meanings of "AOVM-2" | Medium | A decision: rename, or clarify |
| Q-11 (IA-6.1, 9.3) | Invalidation after an R0/R1 return: with or without the reviewer exception | Medium | A decision: which rule governs |
| Q-12 (IA-9.2) | Stage-output names in the `Workflow` figures differ from the text | Medium | A decision: relabel the figures, or declare the equivalence |
| Q-13 (IA-7.1, 7.2) | RSL inclusion rule is applied unevenly | Medium | A decision: widen the rule, or split the list |
| Q-14 (IA-7.3, 7.4) | Capture plan: 93/103 MHz is shown as permitted and as impossible; the 95/101 MHz sentence contradicts itself | High | A decision: the reference arrangement and what the sentence means |
| Q-15 (IA-7.6) | DI-05 can only close after the gate where it must be closed | High | A decision: new closure condition, or new stage |
| Q-16 (IA-7.7) | Clause numbers of M-09 and other rows are not in RSL-1 | Medium | A source check, then a decision |
| Q-17 (IA-7.8) | OCC-002 rests on a source the document says it has not read | Medium | Read the source, or reword |
| Q-18 (IA-8.1, 8.8) | Carrier-frequency procedure described twice with different rules; Stage 6 separated | High | A decision: which rules govern, and whether to merge |
| Q-19 (IA-8.2) | Estimator order forbidden in one place and specified in another | Medium | A decision: status of the notebook order |
| Q-20 (IA-8.4) | Meaning of Conditional Compliance-Grade | Medium | A decision: baseline ceiling without MCC, or state with MCC |
| Q-21 (IA-8.5, 8.6, 8.9, 8.10, 8.26) | "Shall" text and titles in `zX` that read as binding on the current scope | Medium | A decision: qualify each passage, or rely on the scope fence |
| Q-22 (IA-8.11, 8.12) | Gaps in the state rules of `zX` (validation states, node state) | Low | A decision: precedence order and default state |
| Q-23 (IA-1.1, 1.2) | R0-REG-01: unnamed authority; header suggests the whole quartet was accepted | Medium | The authority's name or role and the evidence of the instruction |
| Q-24 (IA-2.1–2.3) | Changelog: stale status line and files that cannot be told apart | Low | A decision: annotate the historical record or not; file identities |
| Q-25 (IA-3.1) | E-02 to E-05 have no closure criterion | Medium | The closure criteria, from the project authority |
| Q-26 (IA-4.1–4.3) | E01: F01 classified with the method F02 rejects; 11 vs 6 findings; deliverables that do not exist | Medium | A decision on each of the three points |
| Q-27 (IA-10.1, 10.2, 10.4) | Internal conflicts of `01Predesign03-3.pdf` | Low | Depends on Q-02 |

*IA-n.m* = section *n*, row *m* of the internal audit report (rows counted from the top of each section's table).

## Background: short names used in this document

The document `00_sdr_sensor_design.md` defines these short names in its table "Documents of the set":

| Short name | File | Role stated in `00` |
|---|---|---|
| `00` | `00_sdr_sensor_design.md` | Main design document. Owns the definitions of the two outputs $P_c$ and $s_c$. |
| `zV` | `Admitted-Output Validity.md` | Owns the rules that decide when an output is valid. |
| `zX` | `Technical architecture and design.md` | Supporting guidance. It states that it "binds nothing". |
| `Workflow` | `zz_Workflow.pdf` (canonical); `Prototype-development Engine.md` is a derived copy | Development lifecycle and change control. |

---

## Q-01 (H-04) — What does "CGBS" mean?

**Where:** `00_sdr_sensor_design.md`, the paragraph after Table 1.2:

> *Revision marker \*: CGBS synchronized working copies of RGC-20261123; R0-REG-01 accepted, full baseline approval outstanding.* The referenced working copies are A\* for 00/zV/zX and H6 D5\* for `Workflow`.

**Facts:**
- "CGBS" appears only once in the repository, in that sentence. It also appears in the LaTeX file it came from (`~/.local/share/Trash/files/00_sdr_sensor_design(5).tex`).
- No document, reference, or skill file defines it.
- The revision labels A\*, D5\*, and "H6 D5\*" are not defined either. No document carries them in its own header.
- RGC-20261123 is defined: it is the coordinated revision of 23 November 2026 ([`REGULATORY_CHANGELOG_RGC_20261123.md`](../REGULATORY_CHANGELOG_RGC_20261123.md)).

**Why it matters:** the "Rev." column says which version of each document a reference means. Nobody can check those labels, so that column says nothing a reader can verify.

**Inference (unverified):** the term and the labels were probably introduced by whoever produced revision RGC-20261123.

**Options:**
1. Rewrite the sentence without the term, for example: "*Revision marker \*: working copies synchronized by revision RGC-20261123; R0-REG-01 accepted, full baseline approval outstanding.*" Replace A\*, D5\*, and H6 D5\* with "RGC-20261123".
2. Keep the sentence and add the meaning of CGBS and of the labels, if someone knows them.
3. Leave it as it is and accept the gap.

**Recommendation:** option 1. It removes only text that nobody can explain.

---

## Q-02 (H-06) — What is `01Predesign03-3.pdf` for?

**Where:** `Context_Baseline/01Predesign03-3.pdf` (13 pages, created 22 June 2026).

**What it describes:** a general spectrum-sensing node, not the FM project:
- frequency range 70 MHz to 6 GHz;
- HackRF One R10 with a Raspberry Pi 5;
- GNU Radio, SoapySDR, and SigMF metadata;
- an RF front-end with filters and preselectors;
- about USD 1000 per node.

**What the project documents describe:** FM broadcast screening in 87.5–108 MHz, stored in InfluxDB and shown in Grafana.

**Is it contradictory?** No, not with the documents that bind the project (`00` and `zV`):

| Topic | Predesign | Project documents | Assessment |
|---|---|---|---|
| GPSDO | Optional for occupancy monitoring | `00`: mandatory only if a carrier-frequency measurement is admitted later | Consistent |
| Sample rate | 10–15 Msps practical | `zX`: 10–16 Msps practical guidance | Small difference, in a document that binds nothing |
| Scope | 70 MHz – 6 GHz, general sensing | FM band, screening | Different scope, not a conflict |

*Correction:* the audit report listed the GPSDO point as a difference with `zX`. That overstated it: the two documents talk about different measurements.

**Why it is still an open question:**
- No document mentions the predesign.
- It sits in `Context_Baseline/`, the folder used as project context.
- A reader, or an AI agent that loads the folder, cannot tell whether it is part of the project base or only background.

**Options:**
1. Add one line to `00` that states its role, for example "historical hardware predesign; not part of the baseline".
2. Move it out of `Context_Baseline/`, keeping its file name.
3. Leave it as it is. This is acceptable if the folder is not loaded as context for agents.

**Recommendation:** option 1 or 2, only if `Context_Baseline/` is used as agent context. Otherwise, option 3.

---

## Q-03 (H-10) — Should `zX` be split?

**Where:** `Technical architecture and design.md` (`zX`), 3857 lines.

**Structure (top-level headings):**
1. Part I — Context and architecture
2. Part II — Candidate procedures and guidance (includes "Controlled Measurement and Compliance Assessment Support Lifecycle")
3. Part III — Future assurance framework
4. Part IV — Restatements of 00 and text with no owner
5. Part V — Mixed text
6. Screening Measurement Guidance and Optional Future Compliance-Grade Framework
7. References

**Why it matters:**
- Part IV repeats rules of `00` using "shall".
- A reader or an AI agent may take those copies as binding, although the document states that it "binds nothing".
- If `00` changes, the copies in `zX` can become outdated without anyone noticing.
- The "Scope fence" section of `zX` reduces this risk.

**Options:**
1. Move the future framework (Part III and the last section) to a separate file, and replace the Part IV restatements with links to `00`.
2. Replace only the Part IV restatements with links to `00`.
3. Leave it as it is.

**Recommendation:** option 3, unless `zX` will be loaded as agent context. Splitting it is a large edit and gives little benefit to a human reader.

---

## Q-04 (H-12) — Should the "boundary" text exist in one place only?

**Where:**
- `00_sdr_sensor_design.md`, section "Authoritative Project Boundary — Current Scope";
- `Admitted-Output Validity.md` (`zV`), section with the same title.

**Facts:**
- The three paragraphs of the boundary are identical, word for word, in both documents.
- `zV` adds two paragraphs of its own ("Source role and interpretation").
- `zV` itself attributes the boundary to `00` (`zV`, line ≈198).
- `zX` says it is "subject to the Authoritative Project Boundary and the source-role statement of `zV`". The sentence is ambiguous, not wrong: the source-role statement exists only in `zV`.

**Does it change anything today?** No. Both copies say the same thing.

**When it would matter:** if someone edits one copy and forgets the other. Then two documents would state different boundaries, and a reader could not tell which one governs.

**Options:**
1. Keep the text in `00` only. In `zV`, replace the three copied paragraphs with a link to `00`. The documents already point to `00` as the owner.
2. Keep both copies and accept the risk.

**Recommendation:** option 2 for now. Apply option 1 the next time either document is edited.

---

## Q-05 (H-13) — LaTeX source of `zz_Workflow.pdf`

**Facts:**
- `zz_Workflow.pdf` is the canonical source of `Workflow`, by user decision of 2026-12-09.
- Its `.tex` source is not in the repository.
- `~/.local/share/Trash/files/zz_Workflow.tex` is not that source: it covers only the definition phase.

**User decision (2026-12-09):**
- Do not modify the PDF.
- Record its pending changes in a separate file and apply them when the `.tex` is found.

**Pending changes:** W-01 to W-03 (spelling), listed in [`zz_Workflow_pending_changes.md`](zz_Workflow_pending_changes.md).

**To close:** find the `.tex`, apply W-01 to W-03, and recompile.

---

# Questions from the internal-consistency audit (added 2026-12-10)

**How these were selected.** Every finding of [`hai-audit-docs_internal_audit_20261209.md`](hai-audit-docs_internal_audit_20261209.md) was checked against the current text of its document on 2026-12-10. The cited lines still say what the report quotes, with one nuance noted in Q-21. A finding became a question only if fixing it changes what a document means (a rule, an owner, a state, a value) or how it is organised, so that someone with authority has to choose. Typos, broken links, and symbol renames with only one sensible fix are not questions; they are listed at the end under "Findings applicable without a decision".

Line numbers (`L<n>`) are those of the `.md` files at commit `58234f1`.

---

## `Admitted-Output Validity.md` (`zV`)

## Q-06 (IA-5.1, P1) — `zV` points to parts it does not contain

**Where:** `zV` L17 ("additional measurands described in this document"), L212 ("the remaining parts of this document (the carrier-frequency procedure, the validation program V1–V10, commissioning, the Verification Profile, operational eligibility, evidence integrity, and the assessment states)"), L222 ("All other quantities discussed below"). The document ends at L222.

**Facts (verified):**
- None of those parts are in `zV`.
- Most of them are in `zX`: *Verification Profile* (L1131), *Commissioning* (L1203), *Operational Measurement Eligibility* (L1343), *Evidence Integrity* (L1485), the carrier-frequency procedure (Part II).
- "V1–V10" appears in no document of the set.
- It looks as if `zV` was cut out of a larger document and these references were not updated.

**Why it matters:** this is the only P1 of the audit. `zV` labels as "candidate guidance" content that a reader cannot find, so nobody can tell what is excluded.

**Options:**
1. Delete the three references. `zV` then speaks only about what it contains.
2. Replace "this document" with `zX` and name the sections. Drop "V1–V10", or say where it is if someone knows.
3. Declare in the header that `zV` is an extract of a larger document, and say where the rest is.

**Recommendation:** option 2. It keeps the meaning ("these parts are candidate guidance") and makes it checkable.

---

## Q-07 (IA-5.3) — Who owns the release rule: `00` or `zV`?

**Where:** `zV` L27 says the release rule of the two outputs is "defined in `00_sdr_sensor_design`". `zV` L25 says `zV` owns the matrix "that decides whether each admitted output is released". `zV` L194–202 then defines release with its own conditions ("In this document an output is *released* when…").

**Why it matters:** two documents claim the same rule. While they agree, nothing happens. If one changes, nobody can tell which one governs.

**Options:**
1. `00` owns the rule. Add to `zV` L194 a sentence like the one in L172 for triggers: "This section restates the release rule of `00`; where it differs, `00` prevails and the difference is a defect."
2. `zV` owns the rule. Change L27 and the corresponding sentence of `00`.

**Recommendation:** option 1. It matches L27 and the ownership pattern that L172 already uses.

---

## Q-08 (IA-5.2) — Is Gate A7 an input of measurement validity?

**Where:** `zV` L82–88: $S_{\mathrm{meas}} = \Phi_{\mathrm{valid}}(G_{A1},\ldots,G_{A7},F_1,\ldots,F_q)$, and L45 lists A7 among the validity gates. `zV` L150: "A7 is a separate state domain and is not an input to measurement validity." That sentence is general, not limited to the admitted outputs.

**Options:**
1. Limit L150 to the admitted outputs ("For the admitted outputs, A7 … is not an input"). A7 stays in the generic contract.
2. Remove $G_{A7}$ from $\Phi_{\mathrm{valid}}$ and from the gate list. A7 becomes a separate domain everywhere.

**Recommendation:** option 1. It is the smaller change, and the first half of L150 already talks only about the admitted outputs.

---

## Q-09 (IA-5.4) — Should the matrix mark rows whose thresholds are still open?

**Where:** `zV` L144: "a row whose Basis is Proposal is provisional until validated". Only `HEADROOM_LOW` has Basis = Proposal (L159). But L204–206 say that $\Delta_{\mathrm{img}}$ (`IMAGE_SUSPECT`, DI-02) and $V_{\min}$ (`VACANT_SET_INSUFFICIENT`, DI-05) are only proposed values, and $W_{\mathrm{DC}}$ (`DC_GUARD`, DI-01) has no proposed value at all.

**Why it matters:** the Basis column suggests that only one row is provisional, while four depend on open numbers.

**Options:**
1. Mark the three rows, for example Basis "`00` + DI-02 open".
2. Widen the rule of L144: "a row is provisional while its Basis is Proposal or a threshold it uses is an open deferred item".
3. Leave it. L204–206 already state the open items.

**Recommendation:** option 2. One sentence, and it stays correct when items close.

---

## Q-10 (IA-5.5, IA-5.6) — Names: `SUPPRESSED` and "AOVM-2"

**Where:**
- `zV` L202: the disposition `SUPPRESSED` means "the power value is withheld and/or the occupancy state is released as `Uncertain`". L196 and L198 say $s_c$ is released in every record. So an occupancy state can be "suppressed" and "released" at the same time.
- "AOVM-2" names the matrix revision (L168, L21) and also the fault-injection procedure (L144, L200).

**Why it needs a decision:** `SUPPRESSED` is a value stored in the records. Renaming it changes the data contract, not only the text.

**Options for `SUPPRESSED`:**
1. Split it: `SUPPRESSED` for power, `RELEASED_UNCERTAIN` (or similar) for occupancy.
2. Keep the value and add to L202: "for occupancy, `SUPPRESSED` refers to the determined state, not to the record; the record is released as `Uncertain`."

**Options for "AOVM-2":** use "AOVM-2" for the matrix and "AOVM-2 fault-injection verification" for the procedure (text only), or leave it.

**Recommendation:** option 2 for `SUPPRESSED` (no change to stored data), and the text change for "AOVM-2".

---

## `Workflow` (`zz_Workflow.pdf`, canonical; `Prototype-development Engine.md`, derived)

## Q-11 (IA-6.1, IA-9.3) — After an R0/R1 return, can the reviewer confirm that an artifact is unaffected?

**Where:** PDF p. 2 / `.md` L47: after a return through R0 or R1, every dependent Ctx 02/03 artifact "shall be marked invalid and shall satisfy its readiness conditions again"; prototypes and evidence "shall likewise be … re-established". PDF p. 3 / `.md` L87: an invalidated artifact stays invalid "until it is re-established … **or** the human reviewer, who is not the author of the correction, confirms that it is unaffected".

**Why it matters:** depending on the section read, rework after a deferred item returns is mandatory, or can be avoided with a reviewer confirmation. This changes the cost of every return.

**Options:**
1. The exception applies to every return. Add to p. 2 / L47: "subject to the confirmation rule for connectors R0–R3".
2. No exception for returns of deferred items. Add to p. 3 / L87: "except for the returns of deferred items, which always require re-establishment".

**Constraint:** the PDF is not modified until its `.tex` is found (Q-05). The decision would go to [`zz_Workflow_pending_changes.md`](zz_Workflow_pending_changes.md) as a new W-item, and to the `.md` copy only if it stays a faithful copy.

**Recommendation:** option 1. L87 is the general rule, and it already demands an independent reviewer and a recorded basis.

---

## Q-12 (IA-9.2) — Do the figure names and the text names refer to the same artifacts?

**Where:** in the text, Ctx 02 produces the "Architecture and Design Baseline" (p. 8) and Ctx 03 the "Build and Verification Specification", which connector A carries (pp. 1, 3). In Fig. 2 (p. 6), Ctx 02 produces "Selected Architecture + Implementation Plan", Ctx 03 is called "Executable Implementation Contract", and its output, carried by connector A, is the "Executable Prototype Build Package". The caption of Fig. 1 (p. 4) says "see Figures 2–3 for the full output names".

**Why it matters:** the artifact names are the interface between stages. If they are different artifacts, the chain has a gap; if they are the same, the names should match.

**Options:**
1. Relabel the figures with the names used in the text (needs the figure sources; the engine TikZ styles exist only in `~/.local/share/Trash`).
2. Add a table of equivalences ("Build and Verification Specification = Executable Prototype Build Package"), and remove "full output names" from the caption.
3. The names describe different artifacts: then the text must define the missing ones.

**Recommendation:** option 2 now, as a pending W-item; option 1 when the sources are recovered.

---

## `00_sdr_sensor_design.md` (`00`)

## Q-13 (IA-7.1, IA-7.2) — What belongs in the Regulatory Source List?

**Where:** L84: the RSL "names every instrument that sets a limit, tolerance, or measurement method … or that governs how a measured value is expressed or relied on"; on that basis IEC 62106, IEEE 802.22 and the HackRF documentation "are not entries". But RSL-3 (L110, "sets no limit"), RSL-6 (L137, "planning reference; no limit … is used"), RSL-7 (L146, "None in Colombia"), RSL-8 (L155, allocation context) and RSL-2 (L101, "listed by a recorded choice") do not meet that criterion either, and they are entries. L72 also says "Every instrument used by the project is recorded in the Regulatory Source List", two lines before L84 excludes three of them.

**Options:**
1. Widen the criterion of L84: "… or that frames or gives context to an entry, by a recorded choice". Change L72 to "Every regulatory instrument used…".
2. Keep the strict criterion and move RSL-3, RSL-6, RSL-7 and RSL-8 to a separate list of context references (RSL numbers change; references to them must follow).

**Recommendation:** option 1. It changes two sentences and no RSL numbers.

---

## Q-14 (IA-7.3, IA-7.4) — Which capture plan is the reference?

**Where:**
- Table 1.8 (L425) and L433: the 93/103 MHz two-capture arrangement "remains a permitted reference implementation only if it also satisfies the capture-plan rules".
- L439 shows that 93/103 MHz "cannot be met" (each capture would have to serve the channel at the other LO from more than 10 MHz, beyond the Nyquist edge at 20 MS/s).
- The same L439 then says: "two captures with LOs at 95 and 101 MHz and a usable span of at least 8 MHz on each side of the LO serve every channel; **a third capture or shifted centres are then required**". The first half says two captures are enough; the second half requires a third.

**Why it matters:** the capture plan is a condition of FRQ-001. Today the document keeps an impossible example as permitted, and the sentence about the alternative contradicts itself.

**Questions:**
1. Should 93/103 MHz be removed as an example (or marked "not permitted"), and 95/101 MHz become the reference in Table 1.8 and L433?
2. What does the end of L439 mean? The likely reading is: "otherwise (usable span below 8 MHz on either side), a third capture or shifted centres are required".

**Recommendation:** yes to 1, and the reading above for 2, after the author confirms it.

---

## Q-15 (IA-7.6) — DI-05 cannot close before the gate where it must be closed

**Where:** Table 1.11, L771: DI-05 ($V_{\min}$, proposed 10 per capture) has stage **Ctx 02** and closes "after the site check of **Phase 5** on the intended sites". L763: Ctx 02 items are closed or rerouted before the Ctx 02→03 gate. Phase 5 is field validation, after the build.

**Facts:** the changelog (L52) already calls this "a separate, previously identified DI-05 lifecycle dependency issue", left outside that revision. It has been open since at least 23 November 2026.

**Options:**
1. Keep stage Ctx 02 and change the closure condition to a check that can run before the build, for example a count of vacant channels in the assignment records of the intended sites.
2. Change the stage to verification, and record why a value that the detector needs can be closed only in the field (the register rule allows only verification items to stay open at build time).

**Recommendation:** option 1. $V_{\min}$ is a design value of the detector; option 2 would build the prototype with an unvalidated detector parameter.

---

## Q-16 (IA-7.7) — Which clause governs field strength, and should RSL-1 list the candidate clauses?

**Where:** Table 1.5, M-09 (L301): "candidate 3.31/**5.1.12**". Table 1.4 (L280): field strength → "3.31 and **5.1.8.1**". Table 1.5 also cites 5.1.3, 5.2.3, 5.2.4–5.2.5 and 3.53, which RSL-1 "Clauses used" (L91) does not list. L289 says the RSL is "the only source-list owner".

**Why it needs a person:** choosing between 5.1.12 and 5.1.8.1 needs a reading of Resolution 105/2020 as amended. That is evidence work (E-02), not editing.

**Options:**
1. Add the candidate clauses to RSL-1 marked "candidate, not read", and leave M-09 as is until E-02.
2. Read the clauses and align M-09 with Table 1.4 (or the opposite).

**Recommendation:** option 1 now; option 2 within E-02.

---

## Q-17 (IA-7.8) — OCC-002 rests on a source the document has not read

**Where:** L573 says the ANE *Manual de Gestión Nacional del Espectro* "defines" an 8–12 dB range and "also identifies FM/BC 88 MHz–108 MHz as requiring band-specific background-noise treatment". RSL-9 (L165): "Read from published text: **No** … not read in this review". The audit report lists this among its unresolved decisions.

**Options:**
1. Read Sec. 3.3.3.4.5 of the Manual (part of E-04) and keep or correct L573.
2. Until then, reword L573 conditionally ("as quoted in …, the Manual gives an 8–12 dB range …").

**Recommendation:** option 2 now (it does not change the 10 dB value), option 1 within E-04.

---

## `Technical architecture and design.md` (`zX`)

## Q-18 (IA-8.1, IA-8.8) — The carrier-frequency procedure is described twice, with different rules

**Where:** Part II, L176–754 ("Reference Processing Sequence"), and L1983–2562 plus L3432–3626 ("Reference Carrier-Frequency Estimation Procedure"). They disagree on two rules:

| Rule | Part II | Later description |
|---|---|---|
| Amplitude calibration | Not required: "Absolute power calibration is not required solely to estimate carrier center frequency" (L224); "spectral amplitudes may remain in relative units" (L419) | Required: Stage 3 "computes the calibrated wideband PSD" (L2170); conversion to dBm/Hz with the active calibration record (L2200) |
| Percentile baseline | No small-sample correction (L363) | "shall be divided by $c_K(p)$ … Without this correction, noise-only bins … are masked as occupied" (L2156) |

Stage 6 (L3432–3626) is also separated from Stages 1–5 by Parts III, IV and V.

**Why it matters:** this is a candidate procedure (it binds nothing on $P_c$ and $s_c$). But anyone who implements it gets a different result depending on which description they follow. By its own argument (L2156), the uncorrected version marks noise as occupied.

**Questions:**
1. Is amplitude calibration required for carrier-frequency estimation? The physics supports Part II (a frequency estimate does not need absolute power), unless the calibrated PSD is reused by other measurands.
2. Should the $c_K(p)$ correction apply? The later text proves it is needed; Part II looks like an older version.
3. Should the two descriptions be merged into one, with Stage 6 after Stage 5? This overlaps with Q-03.

**Recommendation:** calibration optional for frequency (Part II), correction applied (later text), one merged description. If Q-03 stays "leave it as it is", at least add to Part II a note that the later description governs on these two points.

---

## Q-19 (IA-8.2) — Does the notebook estimator order apply without a contract?

**Where:** L602: "No implementation-default estimator order shall be used when a validated estimator-selection contract is absent … no estimator shall be selected". L2507–2513: the notebook selects peak → centroid → edge; L7 (UNV-1) says descriptions of the notebook state "what it shall do".

**Options:**
1. Mark L2507–2513 as the proposed content of $\mathcal{S}_{\text{est}}$, which does not apply until validated. L602 governs.
2. Adopt the notebook order as the default, and change L602.

**Recommendation:** option 1. It keeps the stricter rule and the notebook's unverified status (UNV-1).

---

## Q-20 (IA-8.4) — What is Conditional Compliance-Grade?

**Where (Part III, future framework):**
- L2578: CCG = "the required qualification has not yet been completed or certified".
- L2632: records with invalid qualification become "Conditional Compliance-Grade or Screening-Grade".
- Table 2 (L2781, L2784): occupied bandwidth and occupancy have CCG as their **baseline** class.
- L2810: "Conditional Compliance-Grade shall **never be entered without a current valid MCC**".
- L2744: without a valid MCC the measurand is Screening-Grade.
- L3290 requires an MCC only for the "Conditional path"; L2742 always.

**Why it matters:** the definition says "not certified" and the state machine demands a certificate. The framework cannot assign the class. It affects nothing in the current scope; the audit lists it among the unresolved decisions.

**Options:**
1. CCG is a baseline **ceiling**: the best class a measurand can reach on this hardware, with no MCC. Align L2810 and L2744 with that.
2. CCG is a runtime **state** that requires an MCC. Align L2578, L2632 and Table 2 with that (Table 2 would then use another word for the baseline class).

**Recommendation:** none: this is a design choice of the future framework. If the framework will not be developed soon, record the choice as open and add a note at L2578 that the two readings coexist.

---

## Q-21 (IA-8.5, 8.6, 8.9, 8.10, 8.26) — Text in `zX` that reads as binding on the current scope

**Where:**

| Line | Text | Problem |
|---|---|---|
| L2774 | Table 2 items for Screening-Grade measurands "must be satisfied before the measurand output is used for any monitoring purpose" | $P_c$ is Screening-Grade in Table 2 and is an admitted output; read literally, this conditions its current use |
| L3332–3340 | "Array-level screening aggregation **shall** use only nodes…" | L3328 says the array material "bind[s] nothing" |
| L3424 | "The detection margin $\Delta_\mathrm{det}$ shall be established by the validated occupancy procedure" (for "current occupancy screening") | L2244–2250 says the admitted detector's margin is owned by `00` and not restated here |
| L53 | Pipeline "Implemented … to enable automated regulatory assessment" | L144 and L1337 forbid automated regulatory conclusions; UNV-1 says it is not verified |
| L1, L17 | Title "… FM Broadcast Compliance Assessment"; "compliance monitoring system" | L5 and L27: a supporting screening document |

*Verification nuance:* the report also cites L2784 (the 8 dB "Stage 4 default margin"). That passage names the candidate Stage 4 value, which L2244 keeps separate from the admitted detector, so it does not mix the two. Only L3424 does.

**Why it is a question:** the scope fence (L5) already says that nothing in `zX` changes an admitted output, so legally these passages are harmless. Fixing them is a choice between relying on the fence and making each passage say what it means. The title change is visible to every reader.

**Options:**
1. Qualify each passage ("under the optional future framework", "would", "candidate"), point L3424 to `00`, and change the title to something like "… FM Broadcast Screening and Compliance-Assessment Support".
2. Qualify the passages and keep the title.
3. Leave them; the fence covers them.

**Recommendation:** option 1 if `zX` will be loaded as agent context (an agent reads "shall" literally); otherwise option 2.

---

## Q-22 (IA-8.11, IA-8.12) — Gaps in the state rules of `zX`

**Where:**
- L1089–1095: a procedure with one unmet criterion and one untested criterion is both `NOT_VALIDATED` and `VALIDATION_INCOMPLETE`. There is no precedence order (the node and verification states have one; L1981).
- L1257: `DEGRADED` requires that the affected capability "is declared by the active monitoring profile"; otherwise the node is `OPERATIONAL`. A node with an active `MEASUREMENT_BLOCKING` condition on an undeclared capability is therefore `OPERATIONAL`.

**Options:**
1. Add a precedence order: `NOT_VALIDATED` > `VALIDATION_INCOMPLETE` > `CONDITIONALLY_VALIDATED` > `VALIDATED`. For the node, keep `OPERATIONAL` and state it on purpose ("a condition on an undeclared capability does not change the node state"), or make it `DEGRADED`.
2. Leave both: they are candidate rules of a document that binds nothing.

**Recommendation:** option 1, with the order above (a known failure outranks a missing test) and "`OPERATIONAL`, stated on purpose" for the node (the profile defines what the node is for).

---

## Dated records

## Q-23 (IA-1.1, IA-1.2) — R0-REG-01: who decided, and what exactly was accepted?

**Where:** `R0-REG-01_DECISION_ACCEPT_20261123.md` L5: "Authority: Designated project authority, by explicit instruction in this conversation". No name, role or reference; "this conversation" does not exist outside a chat. L3 "Decision: ACCEPT" next to L7 "Referenced proposal: RGC-20261123 candidate quartet", while L8 and L27 say only the scope interpretation was accepted.

**Why it matters:** this is the only decision record of the set, and other documents cite it as accepted. Today it cannot be traced to a person.

**What is needed:**
1. The name or role of the authority, and the date and medium of the instruction.
2. A decision on the header: "Decision: ACCEPT (scope interpretation only)".

**Recommendation:** supply 1; apply 2. Editing a decision record should itself be noted in it (for example a dated correction line), not done silently.

---

## Q-24 (IA-2.1–2.3) — Should the changelog, a historical record, be annotated further?

**Where:** `REGULATORY_CHANGELOG_RGC_20261123.md`.
- L3 still says "R0-REG-01: proposed; no approval presumed", and the status note at L5 (2026-12-09) says it was accepted.
- L7–19: "Original files" and "Generated candidate revisions" list the same four names, with nothing to tell them apart.
- L21–26: the revisions are named "Workflow", "Design", "Validity", "Future R&D/archive"; the file list has no "Future R&D/archive", and the mapping is implicit.

**Options:**
1. Prefix L3 with "Historical status (pre-decision):" and add a small table revision ↔ file ↔ alias (`Design` = `00`, `Validity` = `zV`, `Future R&D/archive` = `zX`). The original/candidate copies stay unidentified if nobody knows where they are.
2. Leave it. The L5 note already says the record describes the earlier state.

**Recommendation:** option 1. The mapping is certain from the content of each revision item, and the prefix prevents a quick reader from taking the old status.

---

## Q-25 (IA-3.1) — What closes E-02 to E-05?

**Where:** `CTX00_E01-E05_EVIDENCE_ASSESSMENT_20261123.md`. Only E-01 has a "Closure requires" line (L15). E-02 (L23), E-03 (L29), E-04 (L36) and E-05 list only what was "Not achieved".

**Why it matters:** the Ctx 00 freeze depends on these gates. Without a closure criterion, nobody can decide that one is closed.

**What is needed:** a closure criterion for each, from the project authority. Drafts derived from the "Not achieved" lines could be proposed, for example E-03: "a deployment-specific station and authorization dataset for each intended site, with reference date, checked against the official register". Writing them is a decision, not an edit.

---

## Q-26 (IA-4.1–4.3) — `E01_20261123_reconstruction_review.md`: three inconsistencies

1. **F01 is classified with the method that F02 rejects.** E01-F01 (HIGH) treats HJE83/HJE79/HJA28 as a conflict by comparing February (111) directly with 675. E01-F02 says "do not directly compare 111 against 675 as consecutive versions" until 377/581 are validated. *Options:* add the same caveat to F01, or reclassify F01 as "needs evidence".
2. **QA Findings: 11 in the sheet table, 6 in the text** (F01–F06). The workbook does not exist (H-07), so the other five cannot be recovered. *Options:* add a note "five findings of the sheet are not reproduced in this record and cannot be recovered", or change the count.
3. **The review protocol (L68) expects deliverables that the document says do not exist** (full February CSV, patch log, consolidated register, conflict list). *Options:* mark them "to be produced", with an owner, or split "existing" and "to be produced".

**Recommendation:** caveat for F01, the note for the count, "to be produced" for the deliverables. None of them changes a finding's content; each makes the record say what is actually known.

---

## `01Predesign03-3.pdf`

## Q-27 (IA-10.1, 10.2, 10.4) — Fix the predesign's internal conflicts?

**Where:**
- p. 8: "A 5 V/5 A USB-C supply … is recommended for the complete node" (25 W), while Table 8 gives a 26.5 W peak and p. 9 says the supply "should be sized above the estimated peak load".
- The target range is 70 MHz–6 GHz, but the LNA in the common path (ZX60-33LN-S+) covers 0.5–4 GHz; there is no LNA for 70–500 MHz (which includes the FM band) or 4–6 GHz, and the gap is not declared.
- p. 12: the GPSDO is "optional", while pp. 5–6, Fig. 1, Table 8 and the BOM include it in the prototype.

**Depends on Q-02.** If the predesign is a historical reference outside the baseline, these do not need fixing; a note is enough. If it is a base input, the LNA gap matters directly for the FM project.

**Options:**
1. Fix them (supply ≥ 30 W, declare or fill the LNA gap, "included in the reference configuration; optional for basic surveys").
2. Add only a note listing them.
3. Nothing, if Q-02 removes the file from the folder.

**Recommendation:** decide Q-02 first.

---

## Findings applicable without a decision

These findings of the internal audit have a single sensible fix and do not change meaning. They can be applied the next time each document is edited, without a question:

- **`00`:** $U_c$ in RSL-11 → $U_{P,c}$, and limit RSL-11 to PWR-001 (IA-7.5, 7.19); multiplier $k$ → $\kappa$ (7.12); merge the *Terminology* list into the glossary and give $C_{\text{cal}}$ one definition site (7.11); unify "H6 D5\*"/"D5\*" (7.10, tied to Q-01); effective-date field of the RSL (7.9); PWR-001 → DI mapping (7.13); "outside the system boundary" (7.14); value or DI for the "Channel silent" alert (7.15); "assigned stations" (7.16); drift field in `health` (7.17); "±5 kHz across FRQ-001" (7.18); "periodic periodic" (7.20).
- **`zX`:** the 9 misdirected cross-references and the empty reference to Annex A (IA-8.3, 8.16); "carrier-frequency error" instead of "frequency deviation" (8.7); repeated sentence at L2156 (8.13); `NON_COMPLIANT`/`UNRESOLVED` spelling (8.14); "defined below" → "defined in Part III" (8.15); orphan notes d and e (8.17); GPSDO wording (8.18); "reaches or exceeds" (8.19); "∞ (ideal)" (8.20); symbol unification (8.21); `HEADROOM_LOW` definition (8.22); `LOW_SNR` wording (8.23); ν in the worked example (8.24); undefined terms (8.27). The structural reorganisation of IA-8.25 belongs to Q-03 and Q-18.
- **`zV`:** declare the `zV` alias (IA-5.7); boundary citation (5.8, tied to Q-04); align Gate A3 with the flag (5.9); map "corrupted acquisition" (5.10); "required for occupancy; qualifying for power" (5.11); relate the two baselines (5.12); mark A5/A6 "candidate pipeline only" (5.13).
- **`Workflow` (`.md` now; PDF through `zz_Workflow_pending_changes.md`):** the list "and" (IA-6.2, 9.5); move "This paragraph replaces…" to a changelog (6.3, 9.6); one name for the closing step (6.4, 9.4); artifact-chain names (6.5, 9.7); "responsible stage is verification" (6.6, 9.8); undefined aliases (6.7, 9.10). PDF only: the development chain cut at the right margin on p. 1 (9.1), lost underscores in "00 sdr sensor design" (9.9), and no revision identifier or date (9.10). These PDF items are not yet in `zz_Workflow_pending_changes.md`.
- **Dated records:** wording and self-containment items IA-1.3, 1.4, 2.4–2.6, 3.2–3.6, 4.4–4.6, 4.8 (IA-4.7, the missing workbook, is H-07, closed).
- **`01Predesign03-3.pdf`:** cut table text and missing document control block (IA-10.3, 10.5); subject to Q-02.

---

## Closed items (for reference)

| ID | Resolution |
|---|---|
| H-07 | The workbook `E01_20261123_amendment_evidence_register.xlsx` does not exist (user, 2026-12-09). E01 carries an availability note. |
| H-11 | The UNV-1 marker in `zX` stays. No reference notebook was identified. |
| H-01, H-02, H-03, H-05, H-08, H-09 | Fixed on 2026-12-09. See §6 of the audit report. |
