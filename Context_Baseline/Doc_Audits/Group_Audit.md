# ln-53 Documentation Audit — `Context_Baseline/`

**Date:** 2026-12-09
**Skill:** `ln-53-documentation-auditor` (commit `8098459`, read-only)
**Audited baseline:** current working tree. It includes the formatting fixes of 2026-12-09, not yet committed.

---

## 1. Result

**`CONCERNS`**. The set is consistent on the essentials: decisions, evidence states, admitted outputs, AOVM-2 matrix, and deferred-item register. The findings are trust gaps that do not block work. None is P0 or P1. There are 8 P2 findings and 5 P3 findings.

## 2. Scope

**Reviewed (10 surfaces):**

| File | Short name in the set | Type |
|---|---|---|
| `00_sdr_sensor_design.md` | `00` | Canonical reference (owner of the admitted outputs and the RSL) |
| `Admitted-Output Validity.md` | `zV` | Canonical reference (owner of validity, AOVM-2) |
| `Technical architecture and design.md` | `zX` | Explanation and candidate proposals; states that it "binds nothing" |
| `Prototype-development Engine.md` | `Workflow` | Explanation and process (Ctx 00–03 lifecycle, change control) |
| `zz_Workflow.pdf` | — | Generated output (LaTeX) of `Workflow` |
| `01Predesign03-3.pdf` | — | Hardware pre-design (June 2026) |
| `R0-REG-01_DECISION_ACCEPT_20261123.md` | — | Decision record |
| `REGULATORY_CHANGELOG_RGC_20261123.md` | — | Change log |
| `CTX00_E01-E05_EVIDENCE_ASSESSMENT_20261123.md` | — | Evidence record |
| `E01_20261123_reconstruction_review.md` | — | Evidence record |

**Excluded:** all of `Context_Baseline/skills/`, per the user's instruction.

**Assumptions:**
- The audit does not assess the legal applicability of the ANE regulations.
- The audit does not assess the technical correctness of the design.
- The audit assesses whether a reader can find, trust, and act on what is written.

**Audiences and tasks:**

| Audience | Concrete task |
|---|---|
| Human reviewer / project authority | Decide the Ctx 00 freeze and close E-01 to E-05. |
| Prototype engineer | Implement $P_c$ and $s_c$, the validity matrix, and calibration. |
| LLM agent that loads `Context_Baseline` as context | Tell binding content apart from candidate or historical content. |

## 3. Evidence

### 3.1 Claims verified with no defect (`PROVEN` / `CLEARED`)

| Claim | Evidence |
|---|---|
| R0-REG-01 was accepted on 2026-11-23. | The 7 documents that cite it agree. The exception is the change log (see H-03). |
| E-01 to E-05 remain open, and the Ctx 00 freeze remains open. | `00`, `zV`, `Workflow`, CTX00, E01, and R0 agree. Nothing declares a closure. |
| The admitted outputs are $\{P_c, s_c\}$ and the matrix is AOVM-2. | `00`, `zV`, `zX`, `Workflow`, R0, and the change log agree. |
| The deferred-item values (DI-01, 02, 05, 09, 12) are the same in `zV` and `00`. | `00` §Deferred-item register matches `zV` §Release and retention: 6 dB, 6 dB, 10 per capture, $W_{DC}$ with no value, and $T_{ver}$. |
| The 15 flags of `zV` exist in `00`. | Checked by search. Only `zV`, as owner, defines the aliases `SAMPLE_LOSS` and `GAIN_SATURATION`. |
| The candidate matrix has 16 rows (M-01 to M-16). | Counted in `00` §Regulatory coverage. It matches the change log. |
| The consequences declared by R0 are applied in `Workflow` (MD and PDF), `00`, `zV`, and `zX`. | The section "Ctx 01 interface under R0-REG-01" was found in the MD and in the PDF. The references were found in `00`, `zV`, and `zX`. |
| The 10 cited URLs respond. | All 10 returned HTTP 200 on 2026-12-09. |
| ANE 675/2026 is dated 2026-09-30 and was published in Diario Oficial 53.645 on 2026-10-01. | Read on the official MinTIC page. |
| E01: Art. 9 of Res. 377/2026 has 81 call signs, Art. 10 has 17, and their union is 98. | Reproduced independently from the official HTML. There is no overlap. HKG34 and HJW73 are in Art. 9; HJZ69 and HJD51 are in Art. 10. |
| Every `[n]` citation in `00` exists in its reference list. | [1–5] and [8–14] are cited. [6] and [7] are cited by name in the text. |
| `zX` defers to `zV` for release and primary reason of the admitted outputs. | `zX` was sampled at two points (lines ≈2777 and ≈3570). |

### 3.2 Findings

| ID | Prio. | Location | Evidence | Affected audience | Impact | Minimal correction / owner |
|---|---|---|---|---|---|---|
| H-01 | P2 | `00` (whole document) | `00` has ≈38 numbered references: "Table 1.3/1.4/1.6–1.10", "Section 1.9/1.10/5". It also has 9 unresolved labels: `[sec:cal]` ×4, `[sec:writer]` ×2, `[sec:deploy]` ×2, `[sec:release]`. The Markdown tables and sections are not numbered. The glossary sets "Defined in: `00`, Table 1.3" as the single definition site. | Engineer, LLM agent | The reader cannot locate the definition site that the glossary rule requires. An agent may resolve the reference wrongly. | Number the table captions of `00`, or replace the references with links to the heading. Owner: `00`. |
| H-02 | P2 | `00` §Glossary and Document Set and §Regulatory-source gap ledger | No document links to CTX00, E01, R0-REG-01_DECISION, or the change log. They cite only each other. The document-set table in `00` lists only 4 documents. The E-05 ledger states "R0-REG-01 was ACCEPTED" without citing the record. | Reviewer, agent | The Ctx 00 reviewer cannot find the decision evidence from the owning document. `Workflow` §Ctx 00 regulatory-evidence closure requires a locator, reviewer, and date. | Add an "Evidence records" table to `00`, or links from the E-01 to E-05 ledger. Owner: `00`. |
| H-03 | P2 | `REGULATORY_CHANGELOG_RGC_20261123.md` lines 3 and 5–15 | 1) It says "R0-REG-01: proposed; no approval presumed" with no note that this was superseded; the decision record has the same date. 2) It lists `Workflow.md` and `technical architecture and design.md`, which do not exist: the actual files are `Prototype-development Engine.md` and `Technical architecture and design.md`. 3) It claims LaTeX checks ("balanced braces", "longtable", `Figures/`) on files that are Markdown in this set. | Reviewer, agent | A reader may believe R0 is still pending. They may also look for files that do not exist, or assume checks that do not apply to the Markdown. | Add a "Superseded by R0-REG-01_DECISION_ACCEPT" note and fix the file names. Otherwise, mark the record as historical. Owner: the change log. |
| H-04 | P2 | `00` §Glossary, "Documents of the set" table | It assigns revisions `A*` to 00, zV, and zX and `D5*` to Workflow; the table footnote says "H6 D5*". No document carries a revision identifier. "CGBS" is not defined. | Reviewer | The rule "a reference means the listed revision" cannot be checked. There is no way to tell whether the file being read is the cited revision. | Put the revision in the header of each document, define CGBS, and reconcile "D5*" with "H6 D5*". Owner: `00` and each document. |
| H-05 | P2 | `00` lines 214 and 407; `Workflow` lines 105, 139, and 143; `zX` lines 37 and 51 | 7 figures appear only as the note "was not included in the upload". The TikZ sources do exist in `info_sdr_pipeline_zn/Figures/` (End2End, Phase1, engine-overview, engine-definition, engine-verification, processing_pipeline). `fig:Architecture` may be `SDRArchitecture.tex`, unverified. | Engineer, reviewer | The Markdown reader loses the diagrams of the gates, the R0–R3 connectors, and the flowgraph. The note states something false in this repository. | Insert the figures as images, or link the source and change the note. Owner: each document. |
| H-06 | P2 | `01Predesign03-3.pdf` | No document links to it. Its scope is 70 MHz–6 GHz, Raspberry Pi 5, SigMF, a preselector bank, and about USD 1000 per node. It recommends 10–15 Msps; `zX` says 10–16 Msps. It says the GPSDO is optional for occupancy; `zX` requires a GPSDO for carrier frequency. | LLM agent, engineer | An agent that loads `Context_Baseline` may take it as the baseline of the FM project. Its status (input, historical, or discarded) is not recorded anywhere. | Declare its status in `00`, or move it out of `Context_Baseline`. User decision. |
| H-07 | P2 | `E01_20261123_reconstruction_review.md` line 11 | The deliverable `E01_20261123_amendment_evidence_register.xlsx` is not in the repository. Only checks 1 to 4 could be reproduced (see §3.1). The 675 counts (12 call signs) and findings E01-F01 to F06 remain unverified. | Reviewer | The E01 independent-review protocol requires that workbook. Without it, the reviewer cannot audit E-01. | Add the xlsx, or state where it is stored. Owner: E01. |
| H-08 | P2 | `00` RSL-1 line 81 and RSL-2 line 90; CTX00 line 13; E01 line 5 | CTX00 reports 2021–2025 Appendix A amendments (e.g., Res. 31/2025, 484, 679, 775, 1071) missing from the RSL draft. The RSL-1 and RSL-2 lists still omit them. RSL-1 lists 406/2026, 420/2022, and 742/2023. RSL-2 and the E01 sequence (377, 581, 675) do not mention 406/2026. No text explains the difference. | Reviewer | Someone reconstructing the E-01 chain from `00` may omit amendments. They may also include one that does not modify Appendix A. | Record in RSL-2 or in the E-01 ledger what CTX00 and E01 found, and the status of 406/2026. Owner: `00` (RSL). |
| H-09 | P3 | `zX` line 2591 and MCC row "Measurand" (≈3091) | The link "Section Node-Level DSP Pipeline…" points to a section that does not define the *Capability Validation & Suppression Gate*. That gate sits under "FM Measurement Catalogue and Traceability Requirements". The MCC row points to "Functional Decomposition…", which does not define measurand names. | Engineer | The reader lands on a section that does not contain what is cited. It applies only to the future framework, which is non-binding. | Change the target of the two links. Owner: `zX`. |
| H-10 | P3 | `zX` (3855 lines, 9 `#` headings) | It mixes guidance, candidate procedures, a future framework, "Part IV — Restatements of 00 and text with no owner", and "Part V — Mixed text". Its title says "…Compliance Assessment"; the project says "Screening and Compliance Assessment Support". | LLM agent | It is costly to read, and there is a risk of treating the "shall" of restatements as binding. The "Scope fence" section mitigates this. | Split out the future framework and replace the restatements of `00` with links. Owner: `zX`. |
| H-11 | P3 | `zX` line 5 (UNV-1) and Part II | It describes the behavior of the reference "notebook". There is no `.ipynb` in the repository. The document itself declares it unverified. | Engineer | The Part II claims cannot be checked against the implementation. | Link the notebook or keep the UNV-1 marker. Owner: `zX`. |
| H-12 | P3 | `00` §Authoritative Project Boundary and `zV` §Authoritative Project Boundary | The text is copied word for word in both; `zV` adds "Source role". `zV` (line 198) attributes the boundary to `00`; `zX` (line 27) attributes it to `zV`. The "Definition ownership" paragraph is copied in `00`, `zV`, and `zX`. | Reviewer | They match today, but two copies of a rule tend to diverge, and the owner is ambiguous. | Keep a single owner and have the other copies link to it. Owner: user decision (`00` or `zV`). |
| H-13 | P3 | `Prototype-development Engine.md` versus `zz_Workflow.pdf` | The text is equivalent (similarity 0.93; the difference is the figures). Neither was declared canonical. **User decision (2026-12-09): the canonical source of `Workflow` is `zz_Workflow.pdf`.** The main LaTeX source of the PDF is not in the repository; only the sources of its figures are (`info_sdr_pipeline_zn/Figures/engine-*.tex`). | Reviewer, agent | The Markdown becomes an unmarked derived copy. A reader or agent may take it as canonical. Without the `.tex` source, the canonical document cannot be edited under change control. | Mark the Markdown as a non-canonical derived copy, or remove it. In `00` ("Documents of the set" table), map `Workflow` to the file `zz_Workflow.pdf`. Add the PDF's `.tex` source to the repository. Owner: `Workflow`. |

### 3.3 Classification per surface

| Surface | Action | Reason |
|---|---|---|
| `00_sdr_sensor_design.md` | `UPDATE` | H-01, H-02, H-04, H-05, H-08 |
| `Admitted-Output Validity.md` | `KEEP` | It is consistent. Only H-12 (owner attribution). |
| `Technical architecture and design.md` | `UPDATE` | H-05, H-09, H-10, H-11 |
| `Prototype-development Engine.md` | `MERGE` | H-13: by user decision it is a derived copy of the canonical `zz_Workflow.pdf`. Mark it as such or remove it. Its part of H-05 is covered, because the PDF does include the figures. |
| `zz_Workflow.pdf` | `KEEP` | It is the canonical source of `Workflow` (decision of 2026-12-09). Pending: add its `.tex` source to the repository (H-13). |
| `01Predesign03-3.pdf` | `UPDATE` | H-06: declare its status or relocate it. Requires a decision. |
| `R0-REG-01_DECISION_ACCEPT_20261123.md` | `KEEP` | It is consistent, and its consequences are verified. |
| `REGULATORY_CHANGELOG_RGC_20261123.md` | `UPDATE` | H-03 |
| `CTX00_E01-E05_EVIDENCE_ASSESSMENT_20261123.md` | `KEEP` | It is correct. The defect is in the owner, which does not link to it (H-02 and H-08). |
| `E01_20261123_reconstruction_review.md` | `UPDATE` | H-07 |

### 3.4 Facts, inferences, and unverified claims

- **Facts:** every row of §3.1 and the "Evidence" column of §3.2.
- **Inferences:** that `fig:Architecture` corresponds to `SDRArchitecture.tex` (H-05). That the pre-design was an earlier input to the project (H-06).
- **Unverified:** the normative content of ITU-R BS.412-9, SM.1268-5, JCGM 100, ISO/IEC 17025, and 47 CFR §73.1545. The CNABF 2026 cover: the extracted text only contains "2026"; the "VERSIÓN 2026" legend may be an image. The E01 claims that depend on the xlsx (H-07).

## 4. Verification

| Check | Result |
|---|---|
| Inventory and classification of 10 surfaces | Done. `skills/` excluded. |
| Text comparison of `zz_Workflow.pdf` with the Markdown | Similarity 0.93. The differences are the figures. |
| Cross-document claim ledger: decisions, E-01 to E-05, AOVM-2, M-01–M-16, DI, and flags | Consistent, except H-03. |
| Numbered references and labels in `00` | About 38 references and 9 unresolved labels (H-01). |
| Cross-document links to the evidence records | None (H-02). |
| Figure sources in the repository | 7 notes; 6 sources found (H-05). |
| Cited files: xlsx, notebook, `Workflow.md` | They do not exist (H-03, H-07, H-11). |
| 10 external URLs | 10/10 with HTTP 200. |
| Identity of ANE 675/2026 | `PROVEN` against the official source. |
| Reproduction of the E01 count (377 Arts. 9 and 10) | `PROVEN`: 81 + 17 = 98, with no overlap. |
| `[n]` citations in `00` | All exist. |

**Unavailable evidence:** `pandoc` is not available to render the Markdown. The TikZ figures were not rendered. The full text of the external regulations was not read.

**Cleanup and external state:** no audited document was modified. Temporary downloads remained in the session scratchpad. Nothing was published.

## 5. Completion

**Checklist: 46/49 complete.**

**Incomplete:**
1. **Exhaustive verification of every claim in `zX` (Parts II to V).** It is `UNPROVEN`. Parameters were sampled (window, $N_{FFT}$, flags, sample rate, thresholds) instead of reading all 3855 lines. *Impact:* there may be undetected divergences between the `zX` restatements and `00`. *Next action:* compare Part IV of `zX` against `00`, section by section.
2. **Content of the external regulations.** It is `UNPROVEN`. Only access and the identity of 675/2026 and Res. 377 were checked. *Impact:* the RSL clause numbers (5.1.1, 5.1.2, …) are not confirmed against the published text. This is already recorded as E-02, open. *Next action:* human review of E-02.
3. **Correspondence of the figure sources.** It is `UNPROVEN`. The `.tex` files were not compiled, and `fig:Architecture` ↔ `SDRArchitecture.tex` was not confirmed. *Impact:* the H-05 fix could insert the wrong figure. *Next action:* compile the TikZ sources and compare them with `zz_Workflow.pdf`.

**Residual risks:**
- The regulatory evidence (E-01 to E-05) is open by design. The audit does not validate it.
- The formatting fixes of 2026-12-09 are not committed.

**Decisions required from the user:**
- Status of `01Predesign03-3.pdf` (H-06). Pending.
- Single owner of the "Authoritative Project Boundary" (H-12). Pending.

**Decisions taken:**
- 2026-12-09: the canonical source of `Workflow` is `zz_Workflow.pdf` (H-13). The consequence is recorded in H-13 and in §3.3.

---

## 6. Correction status (2026-12-09)

Corrections were applied after the audit. The audited documents changed only where a finding required it. `Context_Baseline/skills/` was not modified.

| ID | Status | Change |
|---|---|---|
| H-01 | FIXED | `00`: the 12 table captions are numbered **Table 1.1** to **Table 1.12**, in the order of the LaTeX source. Every `Table 1.x` reference resolves. The references "Section 1.9", "Section 1.10", `[sec:cal]`, `[sec:writer]`, `[sec:deploy]`, and `[sec:release]` are now links to the headings. The `zX` "Section 5" is a link to "Array-Level Coordination for Distributed Regulatory Monitoring". |
| H-02 | FIXED | `00`: an evidence-records table follows the document-set table. It links the four records. The E-01 and E-05 ledger entries link CTX00, E01, and the R0-REG-01 decision record. |
| H-03 | FIXED | Change log: a status note states that R0-REG-01 was accepted. It maps `Workflow.md` and `technical architecture and design.md` to the files of this set. It limits the LaTeX checks to the working copies. The historical record is kept unchanged. |
| H-04 | OPEN | Needs the user: the meaning of "CGBS", and whether the current files are revisions A\* and H6 D5\*. |
| H-05 | FIXED (6 of 7) | Six figures are inserted as PNG files in `Context_Baseline/Figures/`. End2End, Phase1, and processing_pipeline were compiled from their TikZ sources with pdflatex. The three `Workflow` figures were cropped from the canonical `zz_Workflow.pdf`. The `zX` architecture figure stays out because its input is commented out in the source. Its note now links `SDRArchitecture.tex`; the label `fig:Architecture` confirms the match. |
| H-06 | OPEN | Needs a user decision on the status of `01Predesign03-3.pdf`. |
| H-07 | CLOSED (not available) | User confirmed that the workbook does not exist. E01 now carries an availability note: checks 1 to 3 and the Res. 377 side of check 4 were reproduced; check 5 and E01-F01 to F06 were not. |
| H-08 | FIXED (record) | `00` E-01 ledger: it records the CTX00 amendment findings, the E01 sequence, and the unresolved status of 406/2026. RSL-1 and RSL-2 were not changed; that belongs to the E-01 closure. |
| H-09 | FIXED | `zX`: both links now point to "FM Measurement Catalogue and Traceability Requirements". |
| H-10 | OPEN | It is a restructuring of `zX`. It needs user confirmation. |
| H-11 | NO CHANGE | The UNV-1 marker stays. No reference notebook was identified. |
| H-12 | OPEN | Needs a user decision on the single owner (`00` or `zV`). |
| H-13 | FIXED (partial) | The Markdown copy carries a "Derived copy" note. The `00` document-set table maps `Workflow` to `zz_Workflow.pdf`. By user decision, the PDF is not modified until its `.tex` source is found; the changes it needs are recorded in [`zz_Workflow_pending_changes.md`](zz_Workflow_pending_changes.md) (W-01 to W-03). `zz_Workflow.tex` in the system trash is not that source: it covers only the definition phase. |

**Validation:**
- A word-level diff against the pre-correction copies shows only the changes above.
- 51 relative links and anchors resolve.
- No residual `[sec:…]`, "Section 1.9/1.10", or "not included in the upload" remains.
- The structural checks report no new defect.

**Observation:** in `End2End`, the label "USB 20 MS/s" overlaps the "GNU Radio" box. This comes from the TikZ source, not from the rendering.

**Open items:** H-04, H-06, H-10, H-12, and the missing `.tex` of H-13 are explained, with options and recommendations, in [`open_questions_20261209.md`](open_questions_20261209.md).
