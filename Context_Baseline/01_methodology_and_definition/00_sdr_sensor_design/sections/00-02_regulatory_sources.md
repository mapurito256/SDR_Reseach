<!-- CONTEXT-SECTION (cabecera de navegación añadida en la reorganización; no es contenido del documento)
documento: 00_sdr_sensor_design — Project Design Document
documento_madre: ../00_sdr_sensor_design.md
seccion: 2 de 11  |  anterior: 00-01_front_matter_and_introduction.md  |  siguiente: 00-03_system_overview_and_scope.md
origen: "00_sdr_sensor_design(1).md", líneas 61-205 (corte literal, sin cambios)
autoridad: AUTORITATIVO (dueño): definiciones de las salidas admitidas P_c y s_c, plan de captura, estimadores, detector de ocupación, modelo de calibración, regla de liberación y Regulatory Source List.
reglas: ver Context_Baseline/CONTEXT_INDEX.md (precedencia §6, modificación §7)
-->

### Authoritative Technical and Regulatory Sources

The regulatory baseline is the Colombian spectrum and FM sound-broadcasting framework administered by the Agencia Nacional del Espectro (ANE). The authoritative regulatory sources are the Cuadro Nacional de Atribución de Bandas de Frecuencias (CNABF) and the Plan Técnico Nacional de Radiodifusión Sonora en Frecuencia Modulada (FM), established within Resolución ANE 105 de 2020 and the amendments in force on the approval date of the Ctx 00 Project Definition Baseline \[1, 2, 3\]. Supporting technical sources include ITU-R BS.412, ITU-R SM.1268, and the official HackRF One documentation \[4, 5, 8\]. IEC 62106 and IEEE 802.22 are supporting references only where their respective RDS or spectrum-sensing content is applicable. Every instrument used by the project is recorded in the Regulatory Source List below, which is the only list of regulatory sources in the document set.

#### Regulatory-evidence revision status (RGC-20261123)

The regulatory clauses and candidate coverage entries introduced below are proposed Ctx 00 evidence, not approved requirements. Resolution ANE 675/2026, dated 30 September 2026 and published in Diario Oficial 53.645 on 1 October 2026, updates Appendix A of the FM Technical Plan. The CNABF official publication identifies a 2026 edition. Neither finding establishes a fully consolidated, clause-reviewed and human-approved Regulatory Source List. The R0-REG-01 distinction between the full regulatory coverage inventory and the two operational screening outputs was ACCEPTED on 23 November 2026 under `Workflow`. No new measurand is admitted here.

### Regulatory Source Version Rule

Each authoritative regulatory source used by the project shall be recorded by issuing authority, instrument or resolution identifier, applicable version or amendment state, effective date, the clauses used, the measurand or requirement it governs, and whether those clauses were read from the published text (Regulatory Source List). The approved Ctx 00 Project Definition Baseline freezes the regulatory baseline using the instruments in force on its approval date. A subsequent change to an authoritative regulatory source requires controlled reassessment of the Project Definition Baseline and any affected downstream requirements.

### Regulatory Source List

The entries below are the Regulatory Source List required by the Ctx 00 Project Definition Baseline of `Workflow`. It names every instrument that sets a limit, tolerance, or measurement method for the assessed emissions, or that governs how a measured value is expressed or relied on as evidence, with six fields for each entry. Other documents of the set point to this list and keep no list of their own. IEC 62106, IEEE 802.22 and the HackRF One documentation are technical references: they set no limit, tolerance, or method for the assessed emissions and do not govern how a value is relied on, so they are not entries. The list is a draft until the editions in force on the approval date are recorded and a person has compared the clauses with the published text; the last field of each entry states what has been read.

#### RSL-1

- **Issuing body:** Agencia Nacional del Espectro (ANE), Colombia
- **Identifier:** Anexo 2, Plan Técnico Nacional de Radiodifusión Sonora en Frecuencia Modulada (FM), of Resolución ANE 105 de 2020, as adopted by Resolución ANE 463 de 2020 and amended \[2, 9\]
- **Edition or date applied:** The text in force on the future Ctx 00 approval date, to be recorded then. Draft inventory includes Resoluciones 147/2022, 420/2022, 742/2023, 111/2026, 377/2026, 406/2026 and 581/2026; Resolución 675/2026 is verified as an Appendix A update (official publication 1 October 2026). The full amendment chain and scope/effect of every item have not been consolidated or independently reviewed.
- **Clauses used:** 5.1.1 (frequency tolerance); 5.1.2 and 3.42 (maximum deviation); 5.1.5 and 5.2.6 (necessary bandwidth, emission class); 5.1.4.1 and 5.1.4.2 (out-of-band and spurious emissions); 3.31 and 5.1.8.1 (minimum usable field strength, ERP classes).
- **Measurand or requirement governed:** Carrier frequency and error, frequency deviation and occupied bandwidth (excluded); field strength at the measurement point and out-of-band and spurious emissions (outside the system boundary); records in Table 1.4. The ERP classes govern the transmitter, not received power, and are not a measurand of this system.
- **Read from published text:** Partly: numerals up to 6.5.5 of the text adopted by Resolución 463 de 2020, and the amendments listed, were read through an extraction tool; numerals 7 to 12 and the Apéndices were not read; not yet compared by a person with the Annex as published by ANE.

#### RSL-2

- **Issuing body:** ANE, Colombia
- **Identifier:** Apéndice A (channel assignments) of the Anexo 2 of RSL-1, as modified
- **Edition or date applied:** In force on the future approval date, not yet frozen. Existing draft records Resoluciones 147/2022, 111/2026, 377/2026 and 581/2026; Resolución ANE 675/2026 (30 September; published 1 October 2026) also updates Appendix A. The historical amendment chain and final channel table remain to be reconciled.
- **Clauses used:** Per-channel assignment record (frequency, class, power, service area, channel state).
- **Measurand or requirement governed:** Channel occupancy and emission presence: $s_c$ is compared with the assignment of the channel (Phase 4 alerts; the site-specific station-assignment reference of this document records the assignments of the monitored site). The assignment list is not a limit, tolerance, or method; it is listed by a recorded choice.
- **Read from published text:** Partly: the published text of Resolución 675/2026 and its amendment to Appendix A were located; the complete effective Appendix A, earlier revisions, station-status interpretation and site-specific assignments have not been reconciled or human-verified.

#### RSL-3

- **Issuing body:** ANE, Colombia
- **Identifier:** Resolución No. 105 de 2020 (body), art. 1.5.1, as amended \[1\]
- **Edition or date applied:** As amended and in force on the approval date, to be recorded then.
- **Clauses used:** 1.5.1 (the national technical plans are part of the CNABF).
- **Measurand or requirement governed:** None: frames RSL-1, RSL-2 and RSL-8 and sets no limit.
- **Read from published text:** Partly.

#### RSL-4

- **Issuing body:** ANE, Colombia
- **Identifier:** Resolución No. 773 de 2023 (exposure to electromagnetic fields) \[10\]
- **Edition or date applied:** 31 October 2023.
- **Clauses used:** Numeral 2 (reference levels, Table 1); numeral 3.4 (measurement method).
- **Measurand or requirement governed:** Field strength or exposure at the measurement point, if the resolution applies to FM broadcast (not confirmed): outside the system boundary (Table 1.4).
- **Read from published text:** Partly: Table 1 was not readable; applicability to FM broadcast is not confirmed.

#### RSL-5

- **Issuing body:** International Telecommunication Union, Radiocommunication Sector (ITU-R)
- **Identifier:** Recommendation SM.1268-5, method of measuring the maximum frequency deviation of FM broadcast emissions at monitoring stations \[5\]
- **Edition or date applied:** 21 August 2019.
- **Clauses used:** The whole recommendation (a method).
- **Measurand or requirement governed:** Measurement method for frequency deviation (excluded; Table 1.4).
- **Read from published text:** Title and status only.

#### RSL-6

- **Issuing body:** ITU-R
- **Identifier:** Recommendation BS.412-9, planning standards for terrestrial FM sound broadcasting at VHF \[4\]
- **Edition or date applied:** December 1998.
- **Clauses used:** None identified.
- **Measurand or requirement governed:** None: planning reference; no limit of this recommendation is used.
- **Read from published text:** Title and status only.

#### RSL-7

- **Issuing body:** United States Federal Communications Commission (FCC)
- **Identifier:** 47 CFR §73.1545(b), carrier frequency departure tolerances \[11\]
- **Edition or date applied:** Current edition of the eCFR, date to be recorded.
- **Clauses used:** Paragraph (b)(1).
- **Measurand or requirement governed:** None in Colombia: comparative reference for the carrier-frequency tolerance only.
- **Read from published text:** Paragraph (b) read.

#### RSL-8

- **Issuing body:** ANE, Colombia
- **Identifier:** Cuadro Nacional de Atribución de Bandas de Frecuencias (CNABF) \[3\]
- **Edition or date applied:** ANE CNABF, Versión 2026 identified at the official publisher; whether it is the complete version in force on the future Ctx 00 freeze date and any later amendments are pending review.
- **Clauses used:** Specific allocation-table entries and Colombia notes for the monitored frequencies: pending extraction and review.
- **Measurand or requirement governed:** National frequency allocation context for FRQ-001; it does not by itself define FM Plan operating-channel assignments.
- **Read from published text:** Partly: official CNABF 2026 publication and cover identified; applicable allocation provisions and notes not verified clause-by-clause.

#### RSL-9

- **Issuing body:** ANE, Colombia
- **Identifier:** Manual de Gestión Nacional del Espectro Radioeléctrico, Título V, Monitoreo del Espectro Radioeléctrico \[12\]
- **Edition or date applied:** Edition not recorded.
- **Clauses used:** Sec. 3.3.3.4.5, Configuración del umbral.
- **Measurand or requirement governed:** Requirement OCC-002 (the 10 dB margin, selected within the 8 dB–12 dB range of the Manual by analogy; not an FM limit).
- **Read from published text:** No: cited as quoted in the Released-channel-state paragraph; not read in this review.

#### RSL-10

- **Issuing body:** ISO and IEC
- **Identifier:** ISO/IEC 17025, general requirements for the competence of testing and calibration laboratories \[13\]
- **Edition or date applied:** Edition not recorded.
- **Clauses used:** None used yet; supporting reference for traceability and uncertainty methods. Accreditation is not required.
- **Measurand or requirement governed:** Requirement PWR-001, as a supporting reference for the traceability of the calibration reference source.
- **Read from published text:** No.

#### RSL-11

- **Issuing body:** Joint Committee for Guides in Metrology (JCGM)
- **Identifier:** JCGM 100:2008, Evaluation of measurement data — Guide to the expression of uncertainty in measurement \[14\]
- **Edition or date applied:** 2008\.
- **Clauses used:** Clause 6 (expanded uncertainty and coverage factor).
- **Measurand or requirement governed:** Requirement PWR-001 and the OCC-001 reporting: how the expanded uncertainty $U_c$ and its coverage factor are expressed.
- **Read from published text:** No: the clause number is not from a reading in this review.

#### Regulatory-source gap ledger (Ctx 00, OPEN)

E-01 — Amendment consolidation: 
Resolve the effective-date-specific ANE 105/2020 FM-plan and Appendix A amendment chain, including ANE 675/2026; retain published locators and a reviewer-confirmed list of changes and statuses.

E-02 — Clause coverage: 
Compare every retained technical clause, annex and appendix with the published text; separate physical measurands from transmitter/configuration, planning and compatibility obligations.

E-03 — Deployment assignment evidence: 
Verify the station-assignment reference by location, authorization state, projected versus assigned channel, frequency, service area and reference-date/version; a projected channel is not by itself proof of authorized operation.

E-04 — Method and applicability: 
Decide if RSL-4 exposure provisions, RSL-5 measurement methods, and RSL-9 monitoring guidance govern the present prototype or are contextual, without inventing receiver-plane limits.

E-05 — Authority and approval: 
Complete the independent source review and obtain the Ctx 00 freeze decision from the designated project authority; R0-REG-01 was ACCEPTED on 23 November 2026, but Ctx 00 freeze remains OPEN.

#### Primary-source locator and review trail (working register)

ANE 675/2026: 
Official MinTIC legal compilation at <https://normograma.mintic.gov.co/mintic/compilacion/docs/resolucion_ane_0675_2026.htm>. Located and read for identifier, date, publication and Appendix A amendment scope on 23 November 2026. Publication: Diario Oficial 53.645, 1 October 2026. This is a documentary locator check, not a human Ctx 00 review.

CNABF 2026: 
ANE publication at <https://www.ane.gov.co/Sliders/archivos/GestionTecnica/cnabf/CNABF2026.pdf>. Version/cover identified 23 November 2026; applicable allocation entries, national notes, later amendments and human review remain OPEN.

Amendment-chain cross-check: 
The pre-675 history listed in ANE 675/2026 recital (official locator above) is a discovery basis, not a clause-by-clause reconciliation. A reviewer name, independent read date, edition-to-clause mapping and approval record are still absent.

A missing or not-yet-applicable published requirement cannot be closed by a numerical default, by assuming that a 200-kHz power-integration window is a regulatory occupied-bandwidth limit, or by treating transmitter PRA/ERP or field strength as a receiver-plane $P_c$ threshold. Other supporting references remain subject to explicit requirements admission.

