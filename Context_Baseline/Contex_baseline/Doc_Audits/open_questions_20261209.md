# Open questions and pending issues — `Context_Baseline/`

**Created:** 2026-12-09
**Source:** findings of the ln-53 documentation audit ([`ln-53_documentation_audit_20261209_EN.md`](ln-53_documentation_audit_20261209_EN.md)) that are still open after the corrections of 2026-12-09.
**State:** every item below is OPEN. None blocks current work.

## Summary

| ID | Topic | Priority | What is needed to close it |
|---|---|---|---|
| Q-01 (H-04) | Undefined term "CGBS" and revision labels A\*, D5\*, H6 D5\* | Low | A decision: rewrite the sentence without the term, or supply its meaning |
| Q-02 (H-06) | Role of `01Predesign03-3.pdf` | Low | A decision: base input, historical reference, or remove from the folder |
| Q-03 (H-10) | Size and mixed content of `zX` | Low | A decision: split it, or leave it as it is |
| Q-04 (H-12) | Same "boundary" text copied in two documents | Low | A decision: keep both copies, or keep one and link to it |
| Q-05 (H-13) | LaTeX source of `zz_Workflow.pdf` is missing | Low | The `.tex` file, when found |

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

## Closed items (for reference)

| ID | Resolution |
|---|---|
| H-07 | The workbook `E01_20261123_amendment_evidence_register.xlsx` does not exist (user, 2026-12-09). E01 carries an availability note. |
| H-11 | The UNV-1 marker in `zX` stays. No reference notebook was identified. |
| H-01, H-02, H-03, H-05, H-08, H-09 | Fixed on 2026-12-09. See §6 of the audit report. |
