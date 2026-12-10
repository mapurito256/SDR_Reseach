# Ctx 00 — E-01 to E-05 evidence work and freeze assessment

**Review date:** 2026-11-23\
**Scope:** Colombian FM broadcast screening project; RGC-20261123 candidate sources\
**R0-REG-01:** ACCEPTED by the designated project authority\
**Ctx 00 freeze:** **NOT APPROVED / OPEN**

This records the current evidence review. It is **not** an independent human legal or metrology review. The evidence activities have been executed to the extent supportable with available public source text and the documents supplied for the review (the working copies of `00_sdr_sensor_design`, `Workflow`, `zV` and `zX` of RGC-20261123, listed in [`REGULATORY_CHANGELOG_RGC_20261123.md`](REGULATORY_CHANGELOG_RGC_20261123.md)); the formal closure criteria are not all met.

## E-01 — Effective-date amendment consolidation — PARTIAL / OPEN

- Confirmed source identifier of ANE Resolution 675/2026, which updates Appendix A of the FM technical plan; its declared publication date is 1 October 2026.
- The official MinTIC ANE index has Appendix A amendment entries in 2021, 2022, 2023, 2024 and 2025 missing from the earlier short RSL draft; for example Resolution 31/2025 recites multiple 2021–2024 updates. Relevant 2025 listed entries include 31, 484, 679, 775, and 1071.
- **Not achieved:** A complete, entry-by-entry effective-date version history; reconciliation of all Appendix A station records as of an approved Ctx 00 freeze date; independent source checks.
- Closure requires: final effective-date reference, authoritative full amendment ledger, station-level effective Appendix A, independent comparison and approval.

## E-02 — Clause-to-measurand inventory — PARTIAL / OPEN

The legal compilation of Resolution ANE 105/2020 contains at least these FM-plan provisions (part of Annex 2): 5.1.1 carrier frequency, 5.1.2 maximum deviation, 5.1.3 modulated carrier noise, 5.1.4.1–5.1.4.2 unwanted emissions, 5.1.5 necessary bandwidth and occupied-bandwidth condition, and 5.1.8 PRA. This establishes candidates for the M-01–M-16 inventory. It is not proof that the latter is exhaustive or that every later amendment was applied.

Do not conflate: the 200 kHz bandwidth used for $P_c$ channel integration with occupied bandwidth/necessary bandwidth; transmitted PRA/ERP with receiver-plane $P_c$; or station authorization with channel occupancy evidence.

- **Not achieved:** A complete current clause-to-requirement ledger, independent clause-text comparison, all technical methods and conditions mapped, and authoritative adopted/excluded/outside boundary dispositions.
- Closure requires: a complete clause-to-requirement ledger for the applicable sources, independent clause-text comparison, every technical method and condition mapped, and an authoritative adopted/excluded/outside disposition for each M-01–M-16 row and any added row.

## E-03 — Deployment assignment evidence — PARTIAL / OPEN

Current documentation defines the required provenance: station/authorization identifier, source and resolution revision, status (assigned / projected), authorized-operation evidence, channel and center frequency, service area, site context, valid-as-of date and monitoring record association.

- **Not achieved:** Verification of a complete deployment-specific station/authorization dataset. No active monitoring-site dataset and current authorized transmitter records were supplied for this review.
- Closure requires: a verified deployment-specific station/authorization dataset with the provenance fields above for every intended monitoring site, and its reconciliation against the effective Appendix A of E-01.
- A projected channel is not proof of authorization; a channel showing energy but absent from an assignment table is a screening trigger, not proof of unlawful operation.

## E-04 — Method and applicability — PARTIAL / OPEN

The official ANE Resolution 773/2023 addresses electromagnetic exposure requirements and measurement/DCER duties of responsible operators of generating radio stations. Its existence alone does not make this passive screening receiver an exposure-compliance measurement device. ITU-R SM.1268-5 is a published FM maximum-frequency-deviation measurement method, but that technique is not a current admitted output. Detector threshold guidance and laboratory standards require an explicit applicability decision rather than automatic regulatory adoption.

- **Not achieved:** Signed reviewer determinations for each applicability question and complete source-level method, uncertainty and calibration provenance.
- Closure requires: a signed reviewer determination for each applicability question (EMF exposure, measurement methods, detector-threshold guidance, laboratory standards) and complete source-level method, uncertainty and calibration provenance for each adopted method.

## E-05 — Independent source review / decision — OPEN

R0-REG-01 was accepted by the project authority. This acceptance is **not** E-05 closure. The RSL and M-01–M-16 coverage matrix have not been certified complete by an independent human source reviewer, and the separate project-authority Ctx 00 freeze approval has not occurred.

- Closure requires: certification by a named independent human source reviewer that the RSL and the M-01–M-16 coverage matrix are complete, and the project-authority decision on the Ctx 00 freeze.

## Gate assessment

| Gate element | Status | Basis |
|---|---|---|
| R0-REG-01 scope interpretation | ACCEPTED | Explicit project-authority instruction; decision record [`R0-REG-01_DECISION_ACCEPT_20261123.md`](R0-REG-01_DECISION_ACCEPT_20261123.md) |
| E-01 legal-source amendment consolidation | OPEN (partial progress) | Incomplete historical/effective-date reconciliation |
| E-02 complete clause/coverage record | OPEN (partial progress) | Only selected clauses source-checked |
| E-03 site-specific assignment evidence | OPEN (partial progress) | Site/source/authorization reconciliation not demonstrated |
| E-04 method/applicability determinations | OPEN (partial progress) | Need reviewed applicability decisions |
| E-05 independent completeness review | OPEN | No independent review certification |
| Ctx 00 freeze | **NOT APPROVED** | Mandatory regulatory evidence incomplete |

**Disposition:** Continue regulated source-closure work; do not represent Ctx 00 (Project Definition Baseline) as frozen and do not infer Ctx 01/02 or prototype acceptance from R0-REG-01 alone.

## Primary published source locators (reviewed on 2026-11-23)

1. ANE Resolution 105/2020, MinTIC legal compilation: <https://normograma.mintic.gov.co/mintic/compilacion/docs/resolucion_ane_0105_2020.htm>
2. ANE Resolution 675/2026, MinTIC legal compilation: <https://normograma.mintic.gov.co/mintic/compilacion/docs/resolucion_ane_0675_2026.htm>
3. MinTIC regulatory index for ANE resolutions: <https://normograma.mintic.gov.co/mintic/compilacion/cndstr_ane_agencia_nacional_espectro.html>
4. ANE Resolution 31/2025: <https://normograma.mintic.gov.co/mintic/compilacion/docs/resolucion_ane_0031_2025.htm>
5. ANE Resolution 773/2023: <https://normograma.mintic.gov.co/mintic/compilacion/docs/resolucion_ane_0773_2023.htm>
6. ITU-R SM.1268-5: <https://www.itu.int/rec/R-REC-SM.1268-5-201908-I/en>

**Evidence standard:** Official publication found/read is not a substitute for controlled legal consolidation or independent human verification; further source changes must be managed through R0/R1 in the workflow.

## Terms used

The glossary of the set is Table 1.1 of [`00_sdr_sensor_design.md`](00_sdr_sensor_design.md).

| Term | Meaning | Defined in |
|---|---|---|
| Ctx 00, Ctx 01, Ctx 02 | Lifecycle stages: project definition (output: Project Definition Baseline), requirements, architecture and design | `Workflow` |
| R0, R1 | `Workflow` return connectors for defects of problem/scope (R0) and of requirements (R1) | `Workflow` |
| RSL | Regulatory Source List | `00`, Regulatory Source List |
| M-01–M-16 | Rows of the candidate regulatory coverage/disposition matrix | `00`, Table 1.5 |
| PRA | *Potencia radiada aparente*, transmitter apparent radiated power (ERP) | `00`, Table 1.5 (M-08) |
| DCER | *Declaración de Conformidad de Emisión Radioeléctrica*, the exposure-conformity declaration required of operators by ANE Resolution 773/2023 | ANE Resolution 773/2023 |
