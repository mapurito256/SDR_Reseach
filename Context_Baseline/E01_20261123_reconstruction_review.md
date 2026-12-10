# E-01: Appendix A reconstruction and independent-verification readiness

**Reference date:** 2026-11-23 (provisional)\
**Baseline:** ANE Appendix A as updated through ANE Resolution 111/2026 (561-page PDF)\
**Amendment sequence:** ANE 377/2026 (published 2026-06-02), 581/2026 (Diario Oficial 2026-07-30; online publication noted 2026-07-31), 675/2026 (published 2026-10-01)\
**Scope:** FM Appendix A; not an authorization/license register\
**Status:** PARTIAL RECONSTRUCTION; **E-01 OPEN**; **independent human source review not performed**.

## Deliverable scope

The workbook `E01_20261123_amendment_evidence_register.xlsx` holds these separate and explicitly provenance-marked extracts:

> **Availability note (2026-12-09).** The workbook is not in the repository and is not available. The table below records its declared content only. Checks 1 to 3, and the Resolution 377 side of check 4, were re-checked by the ln-53 audit of 2026-12-09 against the official Resolution 377 text (a self-check of this record, not the independent human review). Check 5 and findings E01-F01 to E01-F06 have not been reproduced. The independent review must rebuild the extracts from the sources listed below.

| Sheet | Count | Basis | Limit |
|---|---:|---|---|
| 377 Status | 98 | Resolution 377 Arts. 9–10 operative HTML text | Full February-basis joins were not checked for all 98 |
| 675 Operative | 12 | Resolution 675 Arts. 1–8, full row parameters | Article/recital conflicts; intermediate amendment joins not proved |
| 581 Recitals | 19 | Resolution 581 published recitals | These are not the complete operative tables |
| Feb Samples | 10 | February ANE PDF, call-sign text finds | Not a complete 561-page extraction. Its composition is not recorded: the ten 675 call signs found in February (check 5) and the four February records of check 4 may or may not overlap |
| 377 Sample Audit | 4 | PDF matches of previous states (2 each direction) | Non-statistical sample; 94 calls not individually joined |
| 377 Erratum | 1 | Resolution 377 Art. 8 | HJC50 service-area code 54009→54099 |
| Operation Tallies | 3 | Resolution recitals | Counts of field operations, not unique stations |
| QA Findings | 11 | Automated cross-document/computational self-checks | No independent human review. Only six findings (E01-F01 to E01-F06) are presented below; the other five are not recorded in this document and cannot be recovered while the workbook is unavailable |

**This is not a country-wide November 2026 channel register.** Most of the February PDF's channel rows are not present in the workbook. No assertion of total station count, completeness, or independently validated effective legal status is warranted.

## Sources

- ANE February baseline: <https://www.ane.gov.co/Sliders/Publicaciones/ApendiceAResolucion000111de2026.pdf>
- ANE 377/2026, Arts. 1–10: <https://normograma.mintic.gov.co/mintic/compilacion/docs/resolucion_ane_0377_2026.htm>
- ANE 581/2026, Arts. 1–5 and recitals: <https://normograma.mintic.gov.co/mintic/compilacion/docs/resolucion_ane_0581_2026.htm>
- ANE 675/2026, Arts. 1–8 and recitals: <https://normograma.mintic.gov.co/mintic/compilacion/docs/resolucion_ane_0675_2026.htm>

### Extraction and source-access constraint

The 561-page ANE baseline was viewable as indexed PDF text, and selected records were cross-checked with it. The source PDF bytes could not be downloaded into the processing environment. The 377 and 581 operative parameter tables, except for 377 status changes, appear in the accessible MinTIC HTML as embedded GIF images. The available extraction route did not yield the complete machine-readable operative tables. Consequently a bulk merge or full 561-page checksum/unique-key audit could not be performed. **No data were invented to bridge the gap.**

## Deterministic checks performed

1. Resolution 377 Art. 9 list contains exactly **81** distinct call signs with prescribed state `PROYECTADO→ASIGNADO`.
2. Resolution 377 Art. 10 list contains exactly **17** distinct call signs with prescribed state `ASIGNADO→PROYECTADO`.
3. Their union has **98 unique call signs**, without duplicate or contradictory target state within those two lists.
4. Four separately looked-up ANE February PDF records were consistent with the Resolution 377 old states:
   - HKG34: February `PROYECTADO` → ANE 377 `ASIGNADO` (baseline PDF p. 276).
   - HJW73: February `PROYECTADO` → ANE 377 `ASIGNADO` (PDF p. 336).
   - HJZ69: February `ASIGNADO` → ANE 377 `PROYECTADO` (PDF p. 167).
   - HJD51: February `ASIGNADO` → ANE 377 `PROYECTADO` (PDF p. 302).
5. Resolution 675 operative tables contain **12 distinct call signs**. Ten were located in the February PDF; HJE83 and HJE79 were not found using textual call-sign searches.
6. Revision dates and source URLs are recorded per sheet.

## Source discrepancy and conflict findings

Severity labels (HIGH, CRITICAL) are carried from the workbook; their scale is not recorded in it or in this document. Read them as an ordering only. Descriptively, in the six findings below CRITICAL is used for missing source ingestion (F04, F05) and HIGH for discrepancies or coverage gaps that need a reviewer disposition (F01–F03, F06).

**E01-F01 (HIGH, provisional): 675 article headings versus recitals.** Resolution 675 describes HJE83 and HJE79 as *new* in the recitals, yet includes them in a table under Art. 2 labeled power modification. HJA28 appears under Art. 1 labeled incorporation although it already appears in the February snapshot (103.1 MHz, 1 kW, projected) and the recitals describe updating its frequency and service area. **Caveat:** this compares the February 111 baseline directly with 675; per E01-F02, Resolutions 377/581 may have incorporated HJE83/HJE79 or changed HJA28, so the classification is provisional until the 377/581 operative tables are validated. **Action:** validate the 377/581 operative tables first; then legal-document reconciliation; do not auto-insert or duplicate.

**E01-F02 (HIGH): operative field/heading mismatch and intermediate state uncertainty.** For HJPV (Art. 3) and HJC40/HJR58 (Art. 5), the February power values and the 675 operative power values differ even though the article headings focus on service area/frequency. HJK32's February service area includes four codes, versus two in the 675 table. Resolution 377/581 may contain intermediate changes. **Action:** validate the 377/581 operative tables before classifying these as genuine source inconsistencies; do not directly compare 111 against 675 as consecutive versions.

**E01-F03 (HIGH): 377 parameter-table coverage.** Resolution 377 Arts. 1–7 are represented in the accessible legal index by image-backed tables, and their full changes were not extracted. Art. 8 is a clear HJC50 service-code correction. Arts. 9–10 were extracted completely as lists. **Action:** retrieve and double-key the complete Arts. 1–7 tables.

**E01-F04 (CRITICAL): 581 operative-table coverage.** Resolution 581 reports 33 incorporations and numerous changes. Nineteen call signs with partial requested alterations are extracted from the recitals, but Arts. 1–5 are image-backed in the accessible legal compilation. **Action:** obtain and independently transcribe the authoritative operative rows; do not apply recitals as though complete legal tables.

**E01-F05 (CRITICAL): incomplete baseline ingestion.** The 561-page February Appendix A was accessed, but not exported and parsed into a complete, uniquely keyed register. **Action:** obtain the official PDF or a source-authorized digital table and perform full row and page-count QC.

**E01-F06 (HIGH): authorization semantics.** `ASIGNADO` in Appendix A is a channel planning state. It is not, by itself, a complete, current license/authorization finding; obtain any separately applicable authorization records for operational legality assessments.

## Independent review protocol and acceptance predicates

The designated independent human reviewer should receive:

- **Existing:** the official 561-page PDF and the original published Resolutions 377/581/675 (including embedded tables).
- **To be produced** (they do not exist yet; see E01-F03 to E01-F05 and the availability note; owner: the E-01 reconstruction task, before review): a full February CSV, a chronological amendment patch log, a final consolidated row register, and a machine-generated conflict list.

The reviewer must independently verify at least:

1. **Baseline completeness** — every PDF page/row recovered; no duplicated call-sign/territory keys; service-area lists retained without losing leading zeros.
2. **Operative amendment completeness** — each parameter table and 81+17 status changes represented; all 33 reported 581 incorporations reconciled against actual operative rows; every later 675 row addressed.
3. **Chronological application** — base → 377 → 581 → 675; all changed fields and unchanged fields distinguished, predecessor values checked, no silent conflicting updates.
4. **Conflict resolution** — E01-F01 and E01-F02 have dated reviewer dispositions with source evidence.
5. **Version completeness** — confirm no later applicable amendments through 23 November 2026 and legal effective dates.
6. **Independent review certification** — named reviewer, review date, exceptions, disposition, retained source snapshots and audit evidence.

### Formal E-01 gate

- **Reconstruction:** PARTIAL — changeset documented; full national final state not assembled.
- **Transcription/count QA:** PASS for the narrow 377 Arts. 9–10 lists (automated count) and the four selected February status checks (manual look-up).
- **Full row-level and legal validation:** NOT DEMONSTRATED.
- **Independent human validation:** NOT PERFORMED.
- **E-01 closure:** **OPEN**.
- **CTX00-FRZ-01:** **HOLD**.

No amendments to `00_sdr_sensor_design`, `Workflow`, `zV`, or `zX` are represented as approved by this extraction. Add this evidence record to the controlled RSL annex only after the source-level review and project document change-control disposition.

## Terms used

In this record, "independent" means only the human source review of the E-01 gate; automated or self-checks are named as such. The glossary of the set is Table 1.1 of [`00_sdr_sensor_design.md`](00_sdr_sensor_design.md).

| Term | Meaning | Defined in |
|---|---|---|
| CTX00-FRZ-01 | The Ctx 00 freeze decision (approval of the Project Definition Baseline), held until E-01 to E-05 close | [`CTX00_E01-E05_EVIDENCE_ASSESSMENT_20261123.md`](CTX00_E01-E05_EVIDENCE_ASSESSMENT_20261123.md) |
| RSL | Regulatory Source List | `00`, Regulatory Source List |
| `Workflow`, `zV`, `zX` | Short forms of `zz_Workflow.pdf` (derived copy `Prototype-development Engine.md`), `Admitted-Output Validity.md` and `Technical architecture and design.md` | `00`, Table 1.2 |
