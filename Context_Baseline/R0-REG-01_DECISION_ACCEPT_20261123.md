# R0-REG-01 — Project Authority Disposition

**Decision:** ACCEPT (scope interpretation only; see *Operative decision*)\
**Date:** 23 November 2026\
**Authority:** Designated project authority (name and role not recorded in this record; to be supplied)\
**Evidence of the instruction:** explicit instruction given on 23 November 2026 in a working session; the session transcript is not held with this record\
**Record:** R0-REG-01\
**Proposal from which the decided item is taken:** RGC-20261123 candidate quartet (the four revisions themselves are not accepted; see *What is not approved*)\
**Effect:** The scope interpretation is approved; this is **not** a Ctx 00 baseline freeze.

## Operative decision

The complete regulatory coverage inventory (source-derived compliance-relevant measurands and separately classified regulatory technical obligations) is distinct from the current set of required SDR-prototype outputs, **$\lbrace P_c, s_c \rbrace$**, consisting of calibrated receiver-plane channel power and three-valued channel occupancy. Non-admitted regulatory quantities remain inventoried with source evidence and disposition; they are not automatically imposed as prototype measurement requirements. Screening-only outputs need their own measurement, validity, and comparison contract and must not be mislabeled as numeric statutory compliance measurands.

No additional output, AOVM-2 revision, formal compliance determination, or Compliance-Grade / MQR / MCC obligation is admitted. Existing lower-level readiness and measurement-verification obligations are unaffected.

## What is not approved

The provisional M-01–M-16 coverage table is *not* a complete or approved regulatory measurand set; the RSL is not complete; evidence work E-01–E-05 remains open. This record is not independent confirmation of legal applicability, transmitter authorization, station parameters, laboratory competence, or prototype correctness. **Ctx 00 freeze remains OPEN.**

## Working-document consequences

- `Workflow`: accepted R0 distinction inserted into the working copy and Ctx 01 interface clarified.
- `00_sdr_sensor_design`: decision status and evidence-progress ledger updated, without admitting new outputs.
- `zV`: reference updated; AOVM-2 unchanged.
- `zX`: reference updated; research status unchanged.

The working revisions are not automatically an approved full engineering baseline merely because this single R0 decision was accepted.

## Terms used

Short definitions for reading this record alone. The defining document of each term is given; the glossary of the set is Table 1.1 of [`00_sdr_sensor_design.md`](00_sdr_sensor_design.md).

| Term | Meaning | Defined in |
|---|---|---|
| Ctx 00 | First lifecycle stage (project definition); its approved output is the Project Definition Baseline. Ctx 01 is the requirements stage. | `Workflow` |
| AOVM-2 | Identifier of the Admitted-Output Validity Matrix, the table that assigns the validity state of each admitted output | `zV` |
| MQR, MCC | Measurand Qualification Register and Measurand Capability Certificate, parts of the optional future Compliance-Grade framework | `zX` |
| RSL | Regulatory Source List, the list of regulatory sources of the set | `00`, Regulatory Source List |
| M-01–M-16 | Rows of the candidate regulatory coverage/disposition matrix | `00`, Table 1.5 |
| E-01–E-05 | Ctx 00 regulatory evidence-gap items | `00`; [`CTX00_E01-E05_EVIDENCE_ASSESSMENT_20261123.md`](CTX00_E01-E05_EVIDENCE_ASSESSMENT_20261123.md) |
| `Workflow`, `zV`, `zX` | Short forms of `zz_Workflow.pdf` (derived copy `Prototype-development Engine.md`), `Admitted-Output Validity.md` and `Technical architecture and design.md` | `00`, Table 1.2 |
