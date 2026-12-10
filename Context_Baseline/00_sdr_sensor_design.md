# Project Design Document

SDR-Based Spectrum Monitoring System for FM Broadcast Screening and Compliance Assessment Support 
Continuous Monitoring of FM Broadcast Using HackRF One

**Abstract.** The document defines the end-to-end design of a low-cost, continuously operating SDR spectrum-sensing system for calibrated screening of FM broadcast services and technical support to compliance assessment. Its current required measurement outputs are per-channel calibrated received power and occupancy; duty cycle, noise-floor estimates, timing information, and related quality indicators are supporting observables. Carrier-frequency error, field strength, occupied bandwidth, adjacent-channel/out-of-band emission, and modulation-related quantities are not current required measurands unless later admitted through a controlled Requirements Baseline revision. The system integrates a HackRF One receiver with signal processing, measurement storage, visualization, and monitoring services. Project development follows the controlled engineering lifecycle defined in `Workflow`: project definition, requirements baselining, architecture and design, build and verification specification, prototype construction, and measured verification. Within that lifecycle, the prototype implementation sequence progresses through hardware characterization and calibration, sensor construction, PSD estimation, channel-power integration, adaptive occupancy detection, database logging, dashboard visualization, field validation, and multi-sensor deployment. The design emphasizes fixed-gain calibrated sensing, quantitative detection and accuracy targets, reproducible validation, operational health monitoring, scalability, and mitigation of practical risks including overload, frequency drift, noise-floor errors, USB failures, and storage growth.

## Introduction

### Lifecycle Role of This Document

This document is a consolidated engineering source document for the SDR prototype project. It contains project-definition context, requirement material, architecture and design decisions, implementation planning, and verification material used by the staged lifecycle defined in `Workflow`. It does not by itself replace or approve the controlled lifecycle artifacts. Where applicable, the authoritative Project Definition Baseline, Requirements Baseline, Architecture and Design Baseline, and Build and Verification Specification are the approved outputs of Ctx 00–Ctx 03, respectively. The numbered phases in this document describe the prototype implementation sequence and shall not be interpreted as substitutes for those lifecycle stages or readiness gates.

#### Definition ownership

The acquisition capture plan, estimators, occupancy detector, calibration model, and release rule of the two admitted outputs are defined in `00_sdr_sensor_design`; their validity framework is the Admitted-Output Validity Matrix of `zV`. Where any other document of the set restates either of them differently, those owners prevail and the difference is a defect to be corrected. These definitions are subject to approval in the corresponding lifecycle baselines.

### Glossary and Document Set

Each term below has one spelling and one definition site in the document set. An alias in brackets is the only other permitted spelling. A reference to a document of the set means the revision listed in the second table; a change of revision is recorded there.

| **Term** | **Defined in** | **Meaning** |
|:----------------------------------------------------------|:------------------------------------------------------------------------------------------------------|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Project Definition Baseline | `Workflow` | Approved output of Ctx 00. The spelling “Problem Baseline” is retired. |
| Requirements Baseline | `Workflow` | Approved, versioned output of Ctx 01. |
| Admitted output \[required measurement output\] | `00`, Table 1.3 | A measurement output admitted into the Requirements Baseline as required. At present, calibrated channel power $P_c$ and released channel state $s_c$ only. |
| Supporting observable | `00`, Table 1.3 | A quantity retained only to validate and interpret the admitted outputs. |
| Calibration correction $C_{\text{cal}}$ | `00`, Phase 2 (Channel power) | The correction in dB, a function of frequency and declared gain state, applied to the estimated channel power. The spelling $C_{\text{amp}}$ is retired. |
| Duty cycle $D_c$ | `00`, Table 1.3 | Supporting statistic of the released states; $O_T$ and $P_{\text{occ}}$ are retired spellings. |
| Regulatory Source List | `00`, Regulatory Source List | The only list of regulatory sources in the document set; each entry has six fields. |
| Candidate measurand | `zX` | Any quantity described in the set that is not an admitted output. It is not a requirement unless admitted into the Requirements Baseline. |
| Measurement validity state | `zV` | The state assigned to one admitted output of a record by the Admitted-Output Validity Matrix; it decides the release of that output. |
| Admitted-Output Validity Matrix \[AOVM, validity matrix\] | `zV` | The controlled table (identifier AOVM-2) that assigns the validity state and the consequence of each flag for each admitted output. |
| Optional future assurance proposal | `zV`, source-role statement | The Compliance-Grade, Conditional Compliance-Grade, MQR and MCC framework with its certification, registry, certificate-validity, renewal, revocation, independent-qualification and formal-decision provisions. Measurement validity states and the Admitted-Output Validity Matrix are not part of it. |

**Table 1.1.** Terms of the document set.

| **Document** | **Short form** | **Role** | **Rev.** |
|:-----------------------------------------------|:---------------|:---------------------------------------------------------------------------------------------------------|:---------|
| `00_sdr_sensor_design` | `00` | Owner of the definitions of the two admitted outputs | A\* |
| `Admitted-Output Validity` | `zV` | Owner of the validity framework of the admitted outputs | A\* |
| `Technical architecture and design` | `zX` | Supporting guidance, candidate procedures, future assurance proposals, restatements of 00; binds nothing | A\* |
| [`zz_Workflow.pdf`](zz_Workflow.pdf) (canonical); derived Markdown copy `Prototype-development Engine` | `Workflow` | Lifecycle, baselines, change control | D5\* |

**Table 1.2.** Documents of the set and the revision each reference means.

*Revision marker \*: CGBS synchronized working copies of RGC-20261123; R0-REG-01 accepted, full baseline approval outstanding.* The referenced working copies are A\* for 00/zV/zX and D5\* for `Workflow`. Full engineering baseline approval remains outstanding.

The decision and evidence records cited by this document are kept beside the document set:

| **Record** | **Content** | **Used by** |
|:------------------------------------------|:------------------------------------------------------------|:---------------|
| [`R0-REG-01_DECISION_ACCEPT_20261123.md`](R0-REG-01_DECISION_ACCEPT_20261123.md) | R0-REG-01 decision record: ACCEPT, 23 November 2026 | E-05 |
| [`REGULATORY_CHANGELOG_RGC_20261123.md`](REGULATORY_CHANGELOG_RGC_20261123.md) | RGC-20261123 coordinated revision of the document set | Revision marker |
| [`CTX00_E01-E05_EVIDENCE_ASSESSMENT_20261123.md`](CTX00_E01-E05_EVIDENCE_ASSESSMENT_20261123.md) | E-01 to E-05 evidence work and Ctx 00 freeze assessment | E-01 to E-05 |
| [`E01_20261123_reconstruction_review.md`](E01_20261123_reconstruction_review.md) | Appendix A reconstruction and independent-verification readiness | E-01 |

### Objective

Design, build, and field-validate a continuously operating spectrum-sensing sensor that monitors FM broadcast services and records per-channel received power and occupancy over time. The system must be low-cost, reproducible, and scalable from one sensor to a network of geographically distributed sensors reporting to a central database.

### Intended User

The intended user is the Agencia Nacional del Espectro (ANE) of Colombia, with operational use by personnel responsible for FM broadcast spectrum monitoring and technical support to compliance assessment.

### Operational Environment

The system is intended for continuous field deployment at FM broadcast monitoring sites in Colombia. The operational context includes an individual sensing node and subsequent extension to geographically distributed sensing nodes whose measurements are reported to a central repository. Monitoring is performed from received RF signals together with site-specific reference information, including applicable FM station assignments and calibration or reference measurements.

### Authoritative Technical and Regulatory Sources

The regulatory baseline is the Colombian spectrum and FM sound-broadcasting framework administered by the Agencia Nacional del Espectro (ANE). The authoritative regulatory sources are the Cuadro Nacional de Atribución de Bandas de Frecuencias (CNABF) and the Plan Técnico Nacional de Radiodifusión Sonora en Frecuencia Modulada (FM), established within Resolución ANE 105 de 2020 and the amendments in force on the approval date of the Ctx 00 Project Definition Baseline \[1, 2, 3\]. Supporting technical sources include ITU-R BS.412, ITU-R SM.1268, and the official HackRF One documentation \[4, 5, 8\]. IEC 62106 and IEEE 802.22 are supporting references only where their respective RDS or spectrum-sensing content is applicable. Every regulatory instrument used by the project is recorded in the Regulatory Source List below, which is the only list of regulatory sources in the document set; the technical references (IEC 62106, IEEE 802.22, HackRF One documentation) are not entries (see the inclusion rule of the list).

#### Regulatory-evidence revision status (RGC-20261123)

The regulatory clauses and candidate coverage entries introduced below are proposed Ctx 00 evidence, not approved requirements. Resolution ANE 675/2026, dated 30 September 2026 and published in Diario Oficial 53.645 on 1 October 2026, updates Appendix A of the FM Technical Plan. The CNABF official publication identifies a 2026 edition. Neither finding establishes a fully consolidated, clause-reviewed and human-approved Regulatory Source List. The R0-REG-01 distinction between the full regulatory coverage inventory and the two operational screening outputs was ACCEPTED on 23 November 2026 under `Workflow`. No new measurand is admitted here.

### Regulatory Source Version Rule

Each authoritative regulatory source used by the project shall be recorded by issuing authority, instrument or resolution identifier, applicable version or amendment state together with its effective date (one field, *Edition or date applied*), the clauses used, the measurand or requirement it governs, and whether those clauses were read from the published text (Regulatory Source List). The approved Ctx 00 Project Definition Baseline freezes the regulatory baseline using the instruments in force on its approval date. A subsequent change to an authoritative regulatory source requires controlled reassessment of the Project Definition Baseline and any affected downstream requirements.

### Regulatory Source List

The entries below are the Regulatory Source List required by the Ctx 00 Project Definition Baseline of `Workflow`. It names every instrument that sets a limit, tolerance, or measurement method for the assessed emissions, or that governs how a measured value is expressed or relied on as evidence, and, as context entries, every regulatory instrument that frames such an entry or that the project relies on by a recorded choice (RSL-2, RSL-3, RSL-6, RSL-7 and RSL-8, whose *Measurand or requirement governed* field states that they set no limit). Each entry has six fields. Other documents of the set point to this list and keep no list of their own. IEC 62106, IEEE 802.22 and the HackRF One documentation are technical references: they set no limit, tolerance, or method for the assessed emissions, do not govern how a value is relied on, and do not frame an entry, so they are not entries. The list is a draft until the editions in force on the approval date are recorded and a person has compared the clauses with the published text; the last field of each entry states what has been read.

#### RSL-1

- **Issuing body:** Agencia Nacional del Espectro (ANE), Colombia
- **Identifier:** Anexo 2, Plan Técnico Nacional de Radiodifusión Sonora en Frecuencia Modulada (FM), of Resolución ANE 105 de 2020, as adopted by Resolución ANE 463 de 2020 and amended \[2, 9\]
- **Edition or date applied:** The text in force on the future Ctx 00 approval date, to be recorded then. Draft inventory includes Resoluciones 147/2022, 420/2022, 742/2023, 111/2026, 377/2026, 406/2026 and 581/2026; Resolución 675/2026 is verified as an Appendix A update (official publication 1 October 2026). The full amendment chain and scope/effect of every item have not been consolidated or independently reviewed.
- **Clauses used:** 5.1.1 (frequency tolerance); 5.1.2 and 3.42 (maximum deviation); 5.1.5 and 5.2.6 (necessary bandwidth, emission class); 5.1.4.1 and 5.1.4.2 (out-of-band and spurious emissions); 3.31 and 5.1.8.1 (minimum usable field strength, ERP classes). Candidate numerals cited by Table 1.5, not yet read: 5.1.3 (modulated-carrier noise), 5.1.8 (PRA), 5.1.12 (service-area coverage), 5.2.3 (stereo modulation), 5.2.4–5.2.5 (audio distortion and response), 3.53 (emission class).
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
- **Measurand or requirement governed:** Requirement PWR-001: how the expanded uncertainty of $P_c$ ($U_{\text{cal}}$, $U_{P,c}$) and its coverage factor are expressed. OCC-001 is reported with Clopper–Pearson intervals and is not governed by this entry.
- **Read from published text:** No: the clause number is not from a reading in this review.

#### Regulatory-source gap ledger (Ctx 00, OPEN)

E-01 — Amendment consolidation: 
Resolve the effective-date-specific ANE 105/2020 FM-plan and Appendix A amendment chain, including ANE 675/2026; retain published locators and a reviewer-confirmed list of changes and statuses. Current evidence ([CTX00](CTX00_E01-E05_EVIDENCE_ASSESSMENT_20261123.md), [E01 review](E01_20261123_reconstruction_review.md)): CTX00 found 2021–2025 Appendix A amendment entries missing from the RSL draft (for example Resoluciones 31, 484, 679, 775 and 1071 of 2025); RSL-1 and RSL-2 do not yet list them. The E01 reconstruction uses Resolución 111/2026 as baseline with 377/2026, 581/2026 and 675/2026. Resolución 406/2026 is listed in RSL-1 but not in RSL-2 or in the E01 sequence; whether it amends Appendix A is unresolved.

E-02 — Clause coverage: 
Compare every retained technical clause, annex and appendix with the published text; separate physical measurands from transmitter/configuration, planning and compatibility obligations.

E-03 — Deployment assignment evidence: 
Verify the station-assignment reference by location, authorization state, projected versus assigned channel, frequency, service area and reference-date/version; a projected channel is not by itself proof of authorized operation.

E-04 — Method and applicability: 
Decide if RSL-4 exposure provisions, RSL-5 measurement methods, and RSL-9 monitoring guidance govern the present prototype or are contextual, without inventing receiver-plane limits.

E-05 — Authority and approval: 
Complete the independent source review and obtain the Ctx 00 freeze decision from the designated project authority; R0-REG-01 was ACCEPTED on 23 November 2026 ([decision record](R0-REG-01_DECISION_ACCEPT_20261123.md)), but Ctx 00 freeze remains OPEN.

#### Primary-source locator and review trail (working register)

ANE 675/2026: 
Official MinTIC legal compilation at <https://normograma.mintic.gov.co/mintic/compilacion/docs/resolucion_ane_0675_2026.htm>. Located and read for identifier, date, publication and Appendix A amendment scope on 23 November 2026. Publication: Diario Oficial 53.645, 1 October 2026. This is a documentary locator check, not a human Ctx 00 review.

CNABF 2026: 
ANE publication at <https://www.ane.gov.co/Sliders/archivos/GestionTecnica/cnabf/CNABF2026.pdf>. Version/cover identified 23 November 2026; applicable allocation entries, national notes, later amendments and human review remain OPEN.

Amendment-chain cross-check: 
The pre-675 history listed in ANE 675/2026 recital (official locator above) is a discovery basis, not a clause-by-clause reconciliation. A reviewer name, independent read date, edition-to-clause mapping and approval record are still absent.

A missing or not-yet-applicable published requirement cannot be closed by a numerical default, by assuming that a 200-kHz power-integration window is a regulatory occupied-bandwidth limit, or by treating transmitter PRA/ERP or field strength as a receiver-plane $P_c$ threshold. Other supporting references remain subject to explicit requirements admission.

### System Overview

The sensor chain is:

*Antenna $\rightarrow$ HackRF One $\rightarrow$ GNU Radio DSP $\rightarrow$ measurement writer $\rightarrow$ time-series DB $\rightarrow$ web dashboard*

The end-to-end architecture figure shows the end-to-end architecture for both the single-sensor (Phases 0–5) and multi-sensor (Phase 6) configurations.

![End-to-end sensor architecture](Figures/End2End.png)

**End-to-end architecture figure.** End-to-end sensor architecture. Dashed box: one sensor site; solid nodes below the dashed box: central services activated in Phase 6. Source: [`info_sdr_pipeline_zn/Figures/End2End.tex`](../info_sdr_pipeline_zn/Figures/End2End.tex), rendered 2026-12-09.

### Scope

#### Authoritative Project Boundary — Current Scope

The project is limited to calibrated screening and technical support to compliance assessment. The system may provide calibrated measurements, monitoring records, quality indicators, uncertainty information, alerts, and other technical evidence to support review by the responsible regulatory personnel. It shall not independently establish formal regulatory compliance or non-compliance.

The complete Compliance-Grade / Conditional Compliance-Grade / MQR / MCC qualification framework is not required by the current project scope and shall not be incorporated as a system requirement. References to that framework in supporting technical sources shall be treated as design or assurance proposals outside the current Requirements Baseline unless a future documented stakeholder-approved scope change explicitly introduces formal compliance-grade measurement certification.

Calibration, traceability, uncertainty or quality characterization, acquisition integrity, measurement-validity checks, hardware limitations, and reviewable technical evidence remain applicable where source-supported and necessary for screening/support. This boundary does not establish any new operational facts or approve additional measurands.

#### Requirements-Admission Rule

Where supporting technical sources specify differing acquisition configurations, gain strategies, calibration procedures, hardware-capability claims, or additional measurands, those statements remain non-normative candidate evidence until explicitly admitted into the versioned Requirements Baseline. The current baseline shall define only the minimum controls necessary for FM channel occupancy and calibrated received-power screening and shall not inherit additional measurands, certification mechanisms, or implementation-specific controls solely because they appear in a supporting source.

- **In scope:** sensing and logging of FM broadcast occupancy and power; calibration against references; web visualization; multi-sensor aggregation.

- **Out of scope (v1):** demodulation/recording of audio content, transmitter geolocation, real-time regulatory enforcement actions.

## Phase 0 — Requirements, Measurand Definition, and Calibration

### Measurand Definition

The current required measurement outputs are defined per FM channel $c$ with centre frequency $f_c$ and channel bandwidth $B_c$. Supporting observables are retained only to validate and interpret those outputs:

| **Quantity** | **Symbol** | **Unit** | **Role / definition** |
|:-------------------------------|:-----------|:------------------------|:-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Calibrated channel power | $P_c$ | $\mathrm{dBm}$ | Required output; integrated power over $B_c=200$ kHz, by the estimator of Phase 2 (Channel power integration) |
| Released channel state | $s_c$ | enumerated | Required output; Occupied / Free / Uncertain per OCC-002 |
| Detector decision | $o_c$ | boolean | Supporting; documented detection rule applied to $P_c$ |
| Noise floor | $P_{nf,c}$ | $\mathrm{dBm}$ in $B_c$ | Supporting observable for threshold, release, and quality assessment |
| Duty cycle | $D_c$ | % | Supporting statistic over a reporting interval, defined below; it is not an output |
| Full-band scan timestamp | $t$ | UTC | Supporting acquisition metadata; start of scan, ms resolution |
| Validity states of the channel | $q_c$ | enumerated pair | Supporting quality metadata: the pair (`validity_state_occ`, `validity_state_pwr`) of the Admitted-Output Validity Matrix of `zV`, stored with `validity_flags`; the release of $s_c$ and $P_c$ is decided from the pair |

**Table 1.3.** Current measurement outputs and supporting observables.

The duty cycle is evaluated over a declared reporting interval of full-band scans, each contributing one released state $s_c$ per channel. With $N_{\text{Occ}}(c)$, $N_{\text{Free}}(c)$ and $N_{\text{Unc}}(c)$ the numbers of scans of the interval in which $s_c$ is Occupied, Free and Uncertain,

$$
D_c = \frac{N_{\text{Occ}}(c)}{N_{\text{Occ}}(c)+N_{\text{Free}}(c)},
 \qquad
 U_c = \frac{N_{\text{Unc}}(c)}{N_{\text{Occ}}(c)+N_{\text{Free}}(c)+N_{\text{Unc}}(c)},
$$

and $U_c$, the fraction of Uncertain scans, shall be reported with $D_c$. Uncertain scans are counted as neither Occupied nor Free. The record retains the three counts, the reporting interval, and the identifiers of the detector configuration and of the validity-matrix revision in force. $D_c$ and $U_c$ are statistics of the released states and do not replace $s_c$. When $N_{\text{Occ}}(c)+N_{\text{Free}}(c)=0$ in an interval, $D_c$ is not defined and is not reported for it, and the alert rule that reads the duty cycle has no input from that interval. This is the only definition of the occupancy statistic in the document set: the names $O_T$ and $P_{\text{occ}}$ used in `zX` are retired and denote $D_c$.

Table 1.4 records, for each measurand class considered, whether it is adopted, excluded, or outside the system boundary, and the Regulatory Source List entry on which the record rests.

| **Class** | **Record** | **Entry and clauses** | **Reason** |
|:-----------------------------------------------------------|:------------------------------------|:-------------------------------------------------------------------------------------------|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Carrier frequency and frequency error | Excluded | RSL-1, 5.1.1 ($\pm$2 kHz) | Not adopted: the current scope is calibrated screening of occupancy and received power, and the baseline has no frequency reference (Frequency-reference characterization). |
| Frequency deviation | Excluded | RSL-1, 5.1.2 and 3.42 ($\pm$75 kHz); RSL-5 as method | Not adopted: outside the current scope. |
| Occupied bandwidth | Excluded | RSL-1, 5.1.5 and 5.2.6 | Not adopted: outside the current scope. |
| Field strength at the measurement point | Outside the system boundary | RSL-1, 3.31 and 5.1.8.1 (66 dB$\mu$V/m); RSL-4, numerals 2 and 3.4, if it applies to FM | The baseline has no antenna-factor characterization or field-strength calibration (Candidate future field-strength estimation); RSL-4 prescribes a calibrated RMS probe and a multi-point layout. |
| Out-of-band and spurious emissions | Outside the system boundary | RSL-1, 5.1.4.1 (25 dB, 120–240 kHz) and 5.1.4.2 (35 dB, 240–600 kHz; $43+10\log P$ beyond) | The far limit exceeds the dynamic range the baseline receiver can demonstrate (about 48 dB for the 8-bit converter); the near limits are not adopted and have not been assessed against the receiver. |
| Channel occupancy and emission presence | Adopted: output $s_c$ | RSL-2 (assignment record) | $s_c$ is compared with the assignment of the channel; see RSL-2 for the basis of the entry. |
| Calibrated received power (not a class of the engine list) | Admitted output; no governing entry | None found in the list | No listed entry sets a limit, tolerance, or method for received channel power at the monitoring point, so $P_c$ is not a compliance-relevant measurand. The source, value, and direction of any threshold for it is item DI-10 of the deferred-item register; the comparison state is `NOT_CONFIGURED` until it closes (Output Package). |

**Table 1.4.** Measurand classes and their records.

#### Regulatory coverage and project disposition matrix (candidate)

This matrix is the Ctx 00 candidate *coverage register*, not a new Requirements Baseline. The RSL is the only source-list owner. Each row distinguishes a candidate source-related measurement or technical obligation from an admitted receiver output. “Evidence open” means the effective published clause, measurement conditions and applicability still require source-level human confirmation. The original minimum classes in Table 1.4 remain, and the additional categories below require no change to the two admitted outputs without a recorded R0/R1 decision.

| ID | Quantity or obligation | Source locator | Project disposition / evidence |
|:-----|:----------------------------------------------------|:-----------------------------------------------------|:-------------------------------------------------------------------------------------------------------------------------|
| M-01 | Carrier-frequency departure | RSL-1, 5.1.1 | Excluded; clause previously partly read; effective revision OPEN. |
| M-02 | Maximum FM frequency deviation | RSL-1, 5.1.2; RSL-5 | Excluded; method applicability and full clause review OPEN. |
| M-03 | Transmitter frequency-modulated noise | RSL-1, candidate 5.1.3 | Candidate technical-measurement obligation; source-level verification OPEN; outside current outputs. |
| M-04 | Transmitter amplitude-modulated noise | RSL-1, candidate 5.1.3 | Candidate technical-measurement obligation; source-level verification OPEN; outside current outputs. |
| M-05 | Necessary bandwidth / occupied-bandwidth conditions | RSL-1, 5.1.5, 5.2.6 | Excluded; distinct from the 200-kHz $P_c$ integration bandwidth; exact clause mapping OPEN. |
| M-06 | Out-of-band emissions | RSL-1, 5.1.4.1 | Outside the system boundary; effective-clause check OPEN. |
| M-07 | Spurious/unwanted emissions | RSL-1, 5.1.4.2 | Outside the system boundary; effective-clause check OPEN. |
| M-08 | Transmitter apparent radiated power (PRA) | RSL-1, candidate 5.1.8 | Outside system boundary, not receiver $P_c$; clause review OPEN. |
| M-09 | Service-area field-strength coverage | RSL-1, candidate 3.31/5.1.12 | Outside system boundary; planning/multi-point applicability OPEN. |
| M-10 | Aeronautical compatibility / interference products | RSL-1, candidate sections; other sources if admitted | Planning/compatibility obligation, not automatically a one-node measurand; verification OPEN. |
| M-11 | Stereo modulation percentage | RSL-1, candidate 5.2.3 | Transmitter/modulation obligation, outside current outputs; verification OPEN. |
| M-12 | Audio distortion and response | RSL-1, candidate 5.2.4–5.2.5 | Audio/transmitter obligations; outside current outputs; verification OPEN. |
| M-13 | Emission class and stereo pilot configuration | RSL-1, candidate 3.53/5.2.6 | Configuration obligations; not automatically numerical RF measurands; verification OPEN. |
| M-14 | Electromagnetic-field exposure | RSL-4, conditional | Outside current sensor boundary; applicability and exact method OPEN. |
| M-15 | Channel occupancy and emission presence $s_c$ | RSL-2; RSL-9 contextual | Admitted screening state; assignment comparison is not a statutory emission limit; formal measurand classification OPEN. |
| M-16 | Received channel power $P_c$ | No governing RSL limit found in draft | Admitted screening power; no regulatory receiver-plane limit identified; DI-10 and source-completeness OPEN. |

**Table 1.5.** Provisional regulatory coverage and scope dispositions (not an approved measurand set).

#### Coverage interpretation and approval boundary

The candidate rows are not a declaration that sixteen independent measurable compliance quantities are legally mandated. The reviewed sources must first distinguish regulatory measurands, equipment/transmitter requirements, and planning constraints. The distinction between the full regulatory coverage inventory and the operational output set $\{P_c,s_c\}$ was approved by R0-REG-01 on 23 November 2026; it does not approve the candidate inventory. The existence of an “excluded” or “outside” record preserves the regulatory trace; it does not establish a prototype verification obligation for that quantity. New obligations and changes of scope shall be routed through the appropriate `Workflow` connector, not propagated from this candidate table by default.

#### Output Package

Each required output is delivered as its output-specific package: numerical power includes its value, uncertainty and applicable limit comparison (or recorded absence of a limit); categorical occupancy includes its released state, assignment comparison and validity evidence; both packages carry the applicable validity states and record fields defined below. Table 1.6 traces each element to the section that produces it and the field that stores it. The package is defined only here; `zV` assigns the validity states it uses, and `zX` holds candidate and future guidance for other measurands.

| **Element** | **Definition** | **Produced in** | **Field** |
|:---------------------|:------------------------------------------------------------------------------------------------------------------------------|:-----------------------------------|:-------------------------------------------|
| Power value | $P_c$ in $\mathrm{dBm}$ at the receiver reference plane | Phase 2, Channel power integration | `power_dbm` |
| Power uncertainty | $U_{P,c}$, half-width in dB, with its basis | This paragraph | `power_unc_db`, `power_unc_basis` |
| Power limit | $T$ in $\mathrm{dBm}$ at the same plane, direction `UPPER` or `LOWER`, source identifier; absent while no limit is configured | This paragraph; configuration | `limit_dbm`, `limit_dir`, `limit_source` |
| Power comparison | One of five states | This paragraph | `power_comparison` |
| Occupancy output | $s_c$ | Phase 2, Released channel state | `state` |
| Assignment | Entry of the site-specific station-assignment reference for the channel | Station-assignment reference | `assigned` (bool) |
| Occupancy comparison | One of four states | This paragraph | `occupancy_comparison` |
| Validity states | Occupancy and power | `zV` | `validity_state_occ`, `validity_state_pwr` |

**Table 1.6.** Output package: elements, producers, and fields.

*Uncertainty of $P_c$.* $U_{P,c}=U_{\text{cal}}+r_c$. $U_{\text{cal}}$ is the half-width verified for $P_c$ under PWR-001 (Phase 2, Power accuracy); until it is verified, or when $u_{\text{ver}}$ of the verification source is not below the verified value (Power Calibration), the provisional 3 dB design target stands in for it, and `power_unc_basis` records `TARGET` instead of `VERIFIED`. The image term is $r_c=10\log_{10}\bigl(1+10^{(P_{\text{img},c}-P_c)/10}\bigr)$ when `IMAGE_SUSPECT` is active or the image test is not evaluated, except when `CAL_INVALID` is active, with $P_{\text{img},c}$ the expected image residual of the capture-plan rules, and $r_c=0$ otherwise. The linear sum is a conservative provisional choice. A `QUALIFIED` power value proceeds to the comparison with $r_c$ in $U_{P,c}$; other qualifying flags are carried in `validity_flags`. The uncertainty of $s_c$ is carried by the state Uncertain and by the statistic $U_c$ defined above.

*Limit.* A limit applies to $P_c$ only when it is stated in the quantity of $P_c$: received channel power in $B_c$, in $\mathrm{dBm}$ at the receiver reference plane, with a direction. A limit stated in another quantity (ERP, EIRP, field strength) applies to that quantity and not to $P_c$ (Table 1.4). The limit is a versioned configuration parameter that carries the identifier of its source; no value is built into the design. No listed source sets one, so the three limit fields are absent and the comparison is `NOT_CONFIGURED`. If the closure of DI-10 finds no source, the output remains a value with no limit by a recorded reviewer decision.

*Comparison of $P_c$.* The state is assigned in this order. (1) If the power validity state is `INVALID` or `NOT_EVALUABLE`, the state is `ASSESSMENT_UNAVAILABLE` and the value is not released. (2) If no limit is configured, the state is `NOT_CONFIGURED`. (3) Otherwise, with $P_c$ and $T$ in $\mathrm{dBm}$ and $U_{P,c}$ in dB, for an `UPPER` limit

$$
\text{state}=
 \begin{cases}
 \texttt{WITHIN\_LIMIT}, & P_c+U_{P,c}\le T,\\[2pt]
 \texttt{OUTSIDE\_LIMIT}, & P_c-U_{P,c}> T,\\[2pt]
 \texttt{INDETERMINATE}, & \text{otherwise,}
 \end{cases}
$$

and for a `LOWER` limit `WITHIN_LIMIT` when $P_c-U_{P,c}\ge T$, `OUTSIDE_LIMIT` when $P_c+U_{P,c}<T$, and `INDETERMINATE` otherwise. The states `INDETERMINATE`, `NOT_CONFIGURED` and `ASSESSMENT_UNAVAILABLE` are never converted to `WITHIN_LIMIT` or `OUTSIDE_LIMIT` by averaging, rounding, a small interval, or a default, and `NOT_CONFIGURED` is never displayed or counted as `WITHIN_LIMIT`; a state changes only through the result of a later scan. These states are screening observations for personnel review and are not compliance determinations. `INDETERMINATE` is distinct from the occupancy state Uncertain and from the formal decision states of the optional future framework in `zX`.

*Assignment-reference provenance (Ctx 00 issue).* The reference for $s_c$ must record the effective Appendix A amendment set, selected deployment date and area, channel-status terminology and source version. A planning entry marked projected is not automatically an authorized operating assignment. Until E-03 is closed, assignment comparisons remain technical screening indications for reviewer follow-up and shall not be used as findings of unauthorized transmission; the output states and equations below are unchanged.

*Comparison of $s_c$.* Each scan compares the released state with the assignment reference:

| $s_c$ | Assigned | `occupancy_comparison` |
|:----------|:---------|:-----------------------|
| Occupied | yes | `CONSISTENT` |
| Occupied | no | `UNASSIGNED_OCCUPIED` |
| Free | yes | `ASSIGNED_FREE` |
| Free | no | `CONSISTENT` |
| Uncertain | either | `INDETERMINATE` |

An Uncertain state is never counted as `CONSISTENT` or `ASSIGNED_FREE`.

*Screening and alert rules.* The screening rules of this system are the two comparisons above. Its alert rules are those of Phase 4 (Alerting Rules), which read the fields of this package. No other screening or alert rule is adopted for the admitted outputs; a rule that compares $P_c$ with a limit is added only when DI-10 closes.

Table 1.7 summarizes the top-level requirement material carried by this design document. These targets characterize screening/support performance; meeting them does not certify regulatory compliance. Their normative status is governed by the approved Requirements Baseline and its controlling Project Definition Baseline; this document does not independently admit, approve, or revise a requirement. Requirement identifiers shall match those of the approved Requirements Baseline. They are distinct from the R0–R3 change-control connectors of `Workflow`, and the bare form R$n$ shall not be used for requirements. Verification procedures and open-item status are mapped in Table 1.10.

| **ID** | **Requirement** | **Target** |
|:--------|:------------------------------------|:-----------------------------------------------------------------------------------------------------------------------------------------------|
| FRQ-001 | Frequency range | 87.5–108 $\mathrm{MHz}$ |
| SCN-001 | Full-band scan period | $\leq 10\,\mathrm{s}$ |
| OCC-001 | Occupancy detection | $P_{fa} \le 5\%$, $P_d \ge 95\%$ at SNR $\ge 0$ dB |
| OCC-002 | Free-state release guardrail | Sensitivity margin $\ge 10\,\mathrm{dB}$ (Section [Signal Processing Chain](#signal-processing-chain), “Released channel state (OCC-002)”) |
| PWR-001 | Absolute power accuracy | $\pm 3$ dB (provisional design target, post-calibration) |
| MAP-001 | Channel-frequency mapping integrity | $\pm 5\,\mathrm{kHz}$ across FRQ-001 (supporting acquisition criterion) |
| AVL-001 | Uptime | $\ge 95\%$ over a 30-day run |
| SCL-001 | Scalability | $\ge 5$ sensors feeding one central DB |

**Table 1.7.** Top-level requirements.

### HackRF One Hardware Characterization

Gain chain: 
The HackRF receiver path provides three digitally controlled gain stages: RF amplifier (AMP, 0/14 dB, fixed step), LNA (0–40 dB, 8 dB steps), and VGA (0–62 dB, 2 dB steps). The current calibrated-screening baseline uses declared **fixed** gains. Individual gain settings and amplifier state shall be recorded with each acquisition, and clipping/integrity checks remain mandatory because a fixed gain value alone does not demonstrate valid acquisition. AGC is not part of the current baseline; it may be evaluated as an alternative only after separate validation and explicit admission into the Requirements Baseline. Recommended starting point for a moderate-signal urban/rooftop site: RF amp off (0 dB), $\text{LNA}=16\,\mathrm{dB}$, $\text{VGA}=20\,\mathrm{dB}$, then adjust per site using the overload checks in Section [Risk Register](#risk-register).

Noise figure and dynamic range: 
The noise figure is estimated in bench tests using the *gain method*:

$$
NF \approx P_{n,\text{out}} \;(\text{integrated in } B) \;-\; (-174 +
 10\log_{10} B) \;-\; G_{\text{total}}
 \quad [\mathrm{dB}],
$$

where $P_{n,\text{out}}$ is the measured output noise power with the input terminated in 50 Ω, $B$ the measurement bandwidth, and $G_{\text{total}}$ the total applied gain. The usable dynamic range and compression behavior shall be characterized empirically for the deployed gain configuration. No universal 60 dB dynamic-range requirement is imposed by the current baseline; adequacy is established by validation of the admitted occupancy and calibrated-power outputs under the intended signal environment.

Frequency-reference characterization. 
The stock crystal is specified at roughly $\pm 20$ ppm; at 100 $\mathrm{MHz}$ this is up to $\pm 2\,\mathrm{kHz}$. For the current occupancy/power baseline, the frequency-reference state and any correction needed to preserve channel-frequency mapping shall be recorded per device. Carrier-frequency error is not a current required measurand. A TCXO, GPSDO, or equivalent disciplined reference becomes mandatory only if a later admitted measurement objective requires accuracy or stability that cannot be demonstrated with the baseline reference/verification method.

Power Calibration: 
HackRF reports uncalibrated digital power; calibrated received-power screening therefore requires an amplitude-correction model tied to a defined receiver reference plane and to the active fixed-gain configuration. The correction is written $C_{\text{cal}}(f,g)$, in dB, where $g$ denotes the declared gain state (gain stages and amplifier state); this is the only name used for it in the document set. It is applied in the estimator of Phase 2 (Channel power integration), which is the single definition of $P_c$. The correction shall be established at enough frequencies and gain conditions to demonstrate the required power accuracy over the operating band; using at least five frequencies is a reference implementation, not a universal requirement. The calibration record identifier, applicable hardware/firmware configuration, reference plane, reference source, and validity state shall be retained. The correction shall be established against a signal source or power meter whose level at the receiver reference plane is traceable to a national or international standard, and its identifier, calibration date, and uncertainty are recorded in the calibration record. This calibration reference shall not be the T3 reference used to verify PWR-001 (Phase 2): the two shall be different instruments with independent traceability, and PWR-001 is not verified when they coincide. The identity of the traceable source is item DI-09 of the deferred-item register. Periodic verification compares the calibrated power $P_c$ (by the estimator of Phase 2) of a continuous-wave source of known level at the receiver reference plane, placed at the centre of a channel, with that level. The operator performs it, on the bench or in place, at the active gain state and at intervals not exceeding the declared interval $T_{\text{ver}}$ (item DI-09), with at least one verified frequency inside the served span of each capture that uses the record. The capture of a verification is diagnostic: it is made outside the scan plan while the scan is stopped, carries a verification identifier in its capture metadata, writes no admitted-output record, and is exempt from `CAL_INVALID`; a capture without the identifier is never exempt. Every verification, passed or not, is retained in an append-only log of the calibration record with its time, capture, gain state, frequency, source identifier, known level, $u_{\text{ver}}$, $U_{\text{cal}}$ in force, $r_{\text{ver}}$ and outcome. The verification residual $r_{\text{ver}}$, in dB, is the calibrated power minus the known level. Let $U_{\text{cal}}$ be the calibration term of $U_{P,c}$ in force (Uncertainty of $P_c$) and $u_{\text{ver}}$ the uncertainty of the known level at the reference plane in that verification, including the repeatability of the reading; the source may be the calibration source or another. A verification at a frequency counts for every capture whose served span contains it and is logged against each; the verified frequencies of a capture are those declared for it in the record, at least one in a channel that it serves, outside the DC guard. A verification with $u_{\text{ver}}\ge U_{\text{cal}}$ cannot demonstrate the correction and counts as not performed. The active correction can no longer be demonstrated when $|r_{\text{ver}}|>U_{\text{cal}}-u_{\text{ver}}$ at a verified frequency, or when no verification that passes this criterion has been performed within $T_{\text{ver}}$ before the start of the scan, counted from the first passing verification of the record or from the last such verification, separately for each capture and gain state; `CAL_INVALID` is then raised for the captures whose served span contains a failing frequency or, for a lapse, whose interval has expired, and calibrated-power reporting is not evaluable (`zV`). A record that declares no $T_{\text{ver}}$, or a verification that states no $u_{\text{ver}}$, cannot show that the correction is verified, and `CAL_INVALID` is raised. It clears when a valid record is activated after verification or, for a drift or a lapse, when a verification that passes the criterion is performed at every frequency that failed (for a lapse, at the verified frequencies of the capture); the absence of an active valid correction clears only by the activation of a valid record, and the flag clears when no cause remains. A record is activated only at a scan boundary and after its plan check, which rejects the activation if it fails; a candidate record is applied by the verification capture only. A verification interrupts the scan; it is announced by a health point with the state verification, which suppresses the sensor-offline alert, and it counts as downtime for AVL-001. A record applies only to the hardware and firmware configuration stated in it, and any other configuration has no active valid record.

Candidate future field-strength estimation — outside current baseline: 
If field strength is later admitted as a required measurand, a calibrated antenna factor $AF(f)$ for the monitoring antenna may support:

$$
E\,[\mathrm{dB}\mu\mathrm{V/m}] = P_r\,[\mathrm{dBm}] + 107 + AF(f)\,[\mathrm{dB/m}],
$$

since a 0 dBm signal in a 50 Ω system corresponds to 107 dB$\mu$V. $AF(f)$ is taken from the antenna datasheet or measured in an open-area test against a reference field.

## Phase 1 – Sensor Build (HackRF One + GNU Radio)

#### Flowgraph

A capture-based flowgraph acquires a validated instantaneous bandwidth per capture; channel selection, filtering, and power integration happen in the DSP stage (Phase 2). The sample rate is a declared deployment parameter and shall be validated for sustained operation on the actual SDR/host configuration, including acceptable sample-loss and host-buffer-overrun performance. The flowgraph figure shows the block topology. Table 1.8 gives the current baseline and a non-normative 20 MS/s coverage example.

![Phase 1 GNU Radio flowgraph topology](Figures/Phase1.png)

**Flowgraph figure.** Phase 1 GNU Radio flowgraph topology. Source: [`info_sdr_pipeline_zn/Figures/Phase1.tex`](../info_sdr_pipeline_zn/Figures/Phase1.tex), rendered 2026-12-09.

| **Parameter** | **Value** | **Note** |
|:----------------|:-------------------------------------------|:-----------------------------------------------------------------------------|
| Sample rate | Validated deployment value | 20 MS/s is a candidate hardware setting, not a guaranteed sustained baseline |
| Capture centres | Derived from validated usable span | Example: LOs at 95/101 MHz with a usable span of at least 8 MHz on each side; the 93/103 MHz arrangement is not permitted (capture-plan rules below) |
| Baseband filter | Consistent with validated sample rate/span | Must preserve required FM analysis region |
| LNA gain | 16 dB starting point | Fixed, site-tunable, explicitly logged |
| VGA gain | 20 dB starting point | Fixed, site-tunable, explicitly logged |
| RF amp | Off (0 dB) starting point | Enable only after overload/linearity validation |

**Table 1.8.** HackRF source parameters (Phase 1).

The number of captures and their centre frequencies shall be derived from the validated usable span while covering 87.5–108 MHz with the required margin. If sustained 20 MS/s operation is demonstrated, the two-capture arrangement with LOs at 95 and 101 MHz is the reference implementation, provided the validated usable span is at least 8 MHz on each side of the LO; the 93/103 MHz arrangement cannot satisfy the capture-plan rules below and is not permitted; otherwise additional captures are used.

#### Capture-plan rules

The admitted outputs are produced from these wideband captures; the offset-tuned single-target acquisition of `zX` is the reference for the candidate carrier-frequency procedure only. The validated usable span of capture $j$ is the range of offsets $[-a_j,+b_j]$ about $f_{\text{LO},j}$ stated in the active calibration record, and its served span is the corresponding frequency range. Each capture $j$ has a DC guard of declared width $W_{\text{DC}}$ centred at its LO frequency $f_{\text{LO},j}$, and an I/Q image map $f \mapsto 2f_{\text{LO},j}-f$. A channel is *served* by capture $j$ only when its allocation $f_c\pm100\,\mathrm{kHz}$ lies inside the validated usable span and does not intersect the DC guard, and the image of the allocation, $2f_{\text{LO},j}-f_c\pm100\,\mathrm{kHz}$, also lies inside the validated usable span; serving is a property of the capture plan and does not depend on the signals present. The plan assigns each channel of FRQ-001 to exactly one capture that serves it, the *home capture* of the channel; the channel is evaluated, and enters the vacant set, in that capture only. *Image contamination* of channel $c$ in its home capture $j$ means that the expected image residual $P_{\text{img},c}=P_{c'}-\mathrm{IRR}_j(f_{c'}-f_{\text{LO},j})$, from the spectral content at the image location $f_{c'}=2f_{\text{LO},j}-f_c$, whether or not it lies in a channel of FRQ-001 (its estimate $P_{c'}$ is the uncorrected band power over $B_c$ centred at $f_{c'}$ in the spectrum of capture $j$ itself, before any validity gating, plus $C_{\text{cal}}(f_c,g)$ of the home channel, so that no correction is extrapolated outside the calibrated band), exceeds $P_{nf,c}-\Delta_{\text{img}}$; it is a condition of one scan, raised as `IMAGE_SUSPECT`, and not a property of the plan. The test is not evaluated, and `IMAGE_SUSPECT` is not raised, when the capture floor is not established ($|\mathcal{V}_j|<V_{\min}$, which includes an empty set, so that $P_{nf,c}$ is undefined) or `CAL_INVALID` is active; the matrix then gives the power value at least the state `QUALIFIED` through the flag that left the floor unestablished (`zV`), and, when the floor is unestablished, the image term $r_c$ of its uncertainty is still evaluated (not when `CAL_INVALID` is active, the power value being `NOT_EVALUABLE` then). $\mathrm{IRR}_j$ is the image-rejection ratio after I/Q correction, characterized across the usable span for the declared gain state and stored in the calibration record; between characterized offsets the lower of the two neighbouring values is taken; before item DI-02 closes the calibration record declares $\mathrm{IRR}_j$, and a capture for which it declares none serves no channel; `zX` supplies no bound. A channel that the plan assigns to a capture that does not serve it for the reason of the span or of the image is a plan failure, checked at the start of each scan (`CONFIG_INVALID`) and at each activation of a calibration record, and the plan is verified against FRQ-001 (i). A span or image failure is of scan scope, because the plan itself is not valid; a guard failure is a channel condition (`DC_GUARD`).

The capture plan shall serve every channel of FRQ-001 in every full-band scan. A channel that the plan assigns to a capture whose DC guard its allocation intersects (a plan that no longer serves it, for example after $W_{\text{DC}}$ is revised) raises `DC_GUARD` in that capture until the plan assigns it to a capture that serves it. Because the channel allocations are contiguous, any LO frequency inside the band falls within some allocation, so each channel whose allocation contains or abuts an in-band LO must be served by another capture. The 93/103 MHz example would need each capture to serve the channel at the other LO from an offset of more than 10 MHz, beyond the Nyquist edge of a 20 MS/s capture, so it cannot be met; two captures with LOs at 95 and 101 MHz and a usable span of at least 8 MHz on each side of the LO serve every channel; otherwise (a usable span below 8 MHz on either side), a third capture or shifted centres are required, and the resulting scan plan is verified against SCN-001. $W_{\text{DC}}$ and $\Delta_{\text{img}}$ (proposed 6 dB) are items DI-01 and DI-02 of the deferred-item register. Until they close, $\Delta_{\text{img}}$ has its proposed value and $W_{\text{DC}}$ the positive value that the capture-plan record declares, which the plan shall declare. The capture-plan record holds the LO frequencies, the assignment of channels to captures, and the values of $W_{\text{DC}}$, $\Delta_{\text{img}}$ and $V_{\min}$ in force.

#### Acquisition and calibration checks

The tests below raise the flags of the Admitted-Output Validity Matrix of `zV`, which holds their names, scopes, classes, clear conditions, and the order in which they are evaluated; this paragraph holds the tests only. For capture $j$, let $a_{\mathrm{pk},j}$ be the largest value of $|I[n]|/128$ and $|Q[n]|/128$ over the retained block and $H_{\mathrm{ADC},j}=-20\log_{10}a_{\mathrm{pk},j}$ dB, with $H_{\mathrm{ADC},j}=+\infty$ when $a_{\mathrm{pk},j}=0$; the value of $H_{\mathrm{ADC},j}$ is retained in the capture metadata.

`ADC_CLIP`. 
Any retained raw sample of the capture equals $127$ or $-128$.

`HEADROOM_LOW`. 
$H_{\mathrm{ADC},j}<6\,\mathrm{dB}$ and `ADC_CLIP` is not raised. The 6 dB value and the occupancy class of this flag are a proposal of the matrix and item DI-12 of the deferred-item register.

`GAIN_STATE_MISSING`. 
The LNA gain, the VGA gain, or the amplifier state of the capture is absent from its record, unknown, or not traceable to it.

`SPECTRUM_INVALID`. 
The averaged periodogram of the capture holds fewer than $M$ complete FFT frames, or a non-finite PSD value in the allocation of a channel assigned to the capture.

`CONFIG_INVALID`. 
Checked at the start of each scan: the sample rate, FFT size, window, or averaging count is not that of the active calibration record; AGC is enabled; or the configuration metadata are incomplete, which includes a capture-plan record that declares no positive value of $W_{\text{DC}}$, an active record that states no averaging count or no usable span, and a channel assigned to a capture that does not serve it for the reason of the span or of the image under the active record. With no active calibration record, the comparison with the record and the plan check are not made and are not counted as failed; the flags that need the record are raised as their triggers state (`CAL_INVALID`, `TEMPLATE_INVALID`), and the other checks of this item are still made.

`CAL_INVALID`. 
The capture has no active valid amplitude correction $C_{\text{cal}}(f,g)$ for its frequencies, gain state, and reference plane, or periodic verification has found that the active correction can no longer be demonstrated, including the lapse of the verification interval (criterion under Power Calibration).

`TEMPLATE_INVALID`. 
The capture has no active valid noise-response template $S_j(k)$ for its sample rate, FFT grid, window, and gain state.

The flags `DC_GUARD` and `IMAGE_SUSPECT` are raised by the capture-plan rules above, and `VACANT_SET_INSUFFICIENT` by the detector (Phase 2). `RX_OVERFLOW` and `FRAME_DROPPED` are raised by the writer rules (Section [Writer Service](#writer-service)). *Limitation.* The tests of this paragraph see the digitized samples only. An overload before the converter, such as compression of the front end by a strong signal inside or outside the band, does not necessarily clip or lower the headroom of the samples, and no flag detects it at run time. The states `VALID` and `QUALIFIED` hold only for input levels within those over which the usable dynamic range was characterized. The overload is bounded by the characterization of the usable dynamic range and compression behavior for the deployed gain configuration (Section [HackRF One Hardware Characterization](#hackrf-one-hardware-characterization)), by the validation of the admitted outputs under the intended signal environment, and by the overload checks of the risk register (Section [Risk Register](#risk-register)); it remains a limitation of the admitted outputs.

#### Bench Bring-up Checklist

1. `hackrf_info` and `hackrf_transfer -r` CLI smoke test (driver and USB integrity).

2. Flowgraph runs 60 s with no receive-overflow (sample-loss) indications reported by the driver stack and no dropped frames detected by the writer.

3. Log, per full-band scan, the receive-overflow count reported by the driver stack and the dropped-frame count detected by the writer (Section [Writer Service](#writer-service)) for watchdog and validity use (Section [Risk Register](#risk-register)).

## Phase 2 — DSP Pipeline and Validation

### Signal Processing Chain

PSD estimation. 
The averaged periodogram over $M$ FFT frames is

$$
\widehat{S}_{xx}(k) = \frac{1}{M}\sum_{m=1}^{M}
 \frac{1}{N_{FFT}\,f_s\,U} \left| \sum_{n=0}^{N_{FFT}-1}
 w(n)\,x_m(n)\,e^{-j2\pi kn/N_{FFT}} \right|^2,
 \qquad
 U = \frac{1}{N_{FFT}}\sum_{n} w^2(n),
$$

with the declared analysis window $w(n)$ and a validated FFT configuration. The default window is Blackman–Harris, matching the reference implementation in `zX`; the window, $N_{FFT}$, $M$, and $f_s$ used for measurement shall be those used to establish the active calibration record. For $N_{FFT}=8192$, the bin width is $\Delta f=f_s/N_{FFT}$; the familiar $\approx 2.44\,\mathrm{kHz}$ value applies only when $f_s=20\,\mathrm{MS/s}$. Likewise, the PSD update duration depends on $f_s$, $N_{FFT}$, and $M$. The selected combination and resulting full-band scan period shall be verified against SCN-001 on the deployed platform rather than inferred from a nominal sample rate.

Channel power integration. 
Channel power is the band-integrated PSD, not a peak pick. With $\Delta f = f_s/N_{FFT}$, with $\mathcal{K}_c$ the bins of the channel allocation $f_c \pm 100\,\mathrm{kHz}$, and with the correction $C_{\text{cal}}$ of Phase 0 applied per bin,

$$
P_c\,[\mathrm{dBm}] = 10\log_{10}\!\left( \sum_{k \in \mathcal{K}_c}
 \widehat{S}_{xx}(k)\,10^{C_{\text{cal}}(f_k,g)/10}\,\Delta f \right),
$$

and reduces to a single offset $C_{\text{cal}}(f_c,g)$ added to the uncorrected band power, in dB, when the active calibration record shows that $C_{\text{cal}}(f_k,g)$ varies by no more than a declared bound $\epsilon_C$ (proposed 0.1 dB) across $\mathcal{K}_c$. The form used and $\epsilon_C$ are recorded with the calibration record; $\epsilon_C$ is item DI-15 of the deferred-item register. This is the only formula for $P_c$ in the document set and the single definition of the quantity measured by PWR-001; `zX` points to it and restates none.

Occupancy detection. 
The detector runs separately on each capture $j$ of a full-band scan, in three steps, and uses no decision from a previous scan.

*(1) Per-bin normalization.* Let $S_j(k)$ be the receiver noise-response template for the capture’s sample rate, FFT grid, window, and gain state, normalized to unit mean over the usable span. It is measured on the bench with the input terminated in 50 Ω, in the same characterization as the noise-figure test, and is part of the active calibration record. The normalized spectrum

$$
R(k) = \widehat{S}_{xx}(k)/S_j(k)
$$

removes the receiver’s frequency-dependent noise shape, including passband ripple and filter roll-off, so that vacant channels anywhere in the capture share one noise distribution. The normalized power of channel $c$ is

$$
Z_c = 10\log_{10}\!\Bigl(\sum_{k\in\mathcal{K}_c} R(k)\,\Delta f\Bigr).
$$

*(2) Noise reference and per-bin threshold.* A provisional floor $Z^{(0)}_{n,j}$ is the median of $Z_c$ over the channels assigned to capture $j$ that are absent from the site-specific station-assignment reference and have $v^{(0)}_c=1$ (the pre-detector value defined under Released channel state). With $\lambda^{(0)}_j = 10^{Z^{(0)}_{n,j}/10}/B_c$, the per-bin threshold is

$$
T_j(k) = \lambda^{(0)}_j\,S_j(k)\,10^{\Delta_{\text{det}}/10},
$$

where $\Delta_{\text{det}}$ is the per-bin margin of this detector (provisional 8 dB; item DI-04 of the deferred-item register). It is defined and owned here, and this subsection is the single statement of its role; the same symbol in a candidate procedure of `zX` names a separate parameter of that procedure. The per-bin threshold has one role only: it excludes from the noise reference any channel that contains a bin with $\widehat{S}_{xx}(k)>T_j(k)$. It does not attribute a detection to the DC or image artefacts, which the capture-plan rules handle through `DC_GUARD` and `IMAGE_SUSPECT`, and it is not the occupancy decision, because an FM signal at 0 dB channel SNR, spread over $B_c$, raises individual bins only about 3 dB above the floor on average.

*(3) Cross-channel decision.* The vacant reference set $\mathcal{V}_j$ contains the channels assigned to capture $j$ that are absent from the assignment reference, have $v^{(0)}_c=1$, and contain no bin above $T_j(k)$. Then

$$
Z_{n,j} = \operatorname{median}_{c\in\mathcal{V}_j} Z_c,
 \qquad
 \hat\sigma_j = \max\!\bigl(1.4826\,\operatorname{MAD}_{c\in\mathcal{V}_j}(Z_c),\ \sigma_{\min}\bigr),
$$

$$
E_c = Z_c - Z_{n,j},
 \qquad
 o_c = \mathbb{1}\{E_c > \kappa\,\hat\sigma_j\}.
$$

$\sigma_{\min}$ is the larger of the theoretical spread of $Z_c$ for noise alone, $\sigma_{\text{th}}\approx(10/\ln 10)/\sqrt{N_{\text{ind}}M}$ dB with $N_{\text{ind}}$ the bandwidth $B_c$ divided by the equivalent noise bandwidth of the window and $M$ the number of independent frames averaged, and the spread of $Z_c$ measured on a terminated input at the configured $N_{FFT}$ and $M$ by the estimator $1.4826\,\mathrm{MAD}$ used for $\hat\sigma_j$ (item DI-03). The measured value includes the finite averaging of the template $S_j(k)$, which $\sigma_{\text{th}}$ omits, and until DI-03 closes $\sigma_{\min}$ is $\sigma_{\text{th}}$, a lenient bound. It prevents a degenerate MAD from producing false alarms. If $|\mathcal{V}_j|<V_{\min}$, the capture raises `VACANT_SET_INSUFFICIENT` and its channels are not evaluable for occupancy. When $\mathcal{V}_j$ is empty, $Z_{n,j}$ and $P_{nf,c}$ are undefined. The detector runs on capture $j$ only if at least one channel assigned to it has $v^{(0)}_c=1$; for any other capture neither `VACANT_SET_INSUFFICIENT` nor `IMAGE_SUSPECT` is evaluated, and its channels take their states from the first-pass flags of the matrix. A site supports $s_c$ from this detector only if every capture has at least $V_{\min}$ channels absent from the assignment reference; this is checked at site selection (Phase 5) and recorded, because at a site where nearly all channels are assigned every channel would be not evaluable and $s_c$ would be Uncertain throughout.

With $\lambda_j = 10^{Z_{n,j}/10}/B_c$, the calibrated noise level and the absolute detection threshold of channel $c$ are

$$
P_{nf,c}\,[\mathrm{dBm}] = 10\log_{10}\!\Bigl(\lambda_j\sum_{k\in\mathcal{K}_c} S_j(k)\,10^{C_{\text{cal}}(f_k,g)/10}\,\Delta f\Bigr),
 \qquad
 \gamma_c\,[\mathrm{dBm}] = P_{nf,c} + \kappa\,\hat\sigma_j.
$$

The decision $o_c$ depends only on ratios to the capture floor and is therefore independent of the amplitude calibration; $P_{nf,c}$ and $\gamma_c$ are calibrated and enter the release rule. $\kappa$ is fixed on the tuning set of the Phase 2 validation (Detector performance), with an initial range of 3–4. Whether this detector meets OCC-001 at 0 dB SNR depends on the residual spread $\hat\sigma_j$ after normalization and on $\kappa$; that evidence belongs to the Ctx 02 feasibility basis. $V_{\min}$ (proposed: 10 channels per capture), $\sigma_{\min}$, and the selected $\kappa$ are items DI-03 to DI-05 of the deferred-item register of Section [Requirement Verification Procedures](#requirement-verification-procedures). The detector decision $o_c$ is a supporting quantity; the released occupancy output is the channel state $s_c$ defined below.

Released channel state (OCC-002). 
<a id="sec:release"></a> The required occupancy output is the released state $s_c \in \{\text{Occupied}, \text{Free}, \text{Uncertain}\}$:

$$
s_c =
 \begin{cases}
 \text{Occupied}, & o_c = 1 \text{ and } v_c = 1,\\[2pt]
 \text{Free}, & o_c = 0,\ v_c = 1,\ M_c \ge 10\,\mathrm{dB},
 \text{ and } \gamma_c \le P_{\text{req},c},\\[2pt]
 \text{Uncertain}, & \text{otherwise},
 \end{cases}
 \qquad
 M_c = P_{\text{req},c} - P_{nf,c},
$$

where $v_c = 1$ when the final occupancy validity state of channel $c$ in that scan, assigned by the Admitted-Output Validity Matrix of `zV`, is `VALID` or `QUALIFIED`. The detector uses the pre-detector value $v^{(0)}_c$, which is 1 when the state assigned by the pass-1 flags of that matrix is `VALID` or `QUALIFIED`; the final $v_c$ is not fed back into $\mathcal{V}_j$ or $P_{nf,c}$. Receive overflow, dropped frames, clipping, a missing gain state, an invalid configuration or spectrum, DC-guard overlap, and image contamination make occupancy invalid there; an invalid calibration record, an invalid noise-response template, and an insufficient vacant set make it not evaluable. In every case $s_c$ is Uncertain unless $v_c=1$. When no matrix is applied or a condition is unresolved, `zV` assigns `NOT_EVALUABLE` and $s_c$ is Uncertain. $P_{nf,c}$ is the locally verified receiver noise level integrated over $B_c$, in $\mathrm{dBm}$ at the receiver reference plane; and $P_{\text{req},c}$ is the declared minimum received power, at the same reference plane, that the sensor is required to detect on channel $c$. A channel is released as Free only when a signal at the required level would lie at least 10 dB above the verified noise level and above the active detection threshold. Otherwise, the absence of a detection is not evidence of vacancy and the channel is released as Uncertain.

Because $\gamma_c = P_{nf,c}+\kappa\hat\sigma_j$ (Occupancy detection), the threshold condition $\gamma_c \le P_{\text{req},c}$ is equivalent to $\kappa\hat\sigma_j \le M_c$.

$P_{\text{req},c}$ is a site-configuration parameter admitted through the Requirements Baseline and recorded with the site configuration. Its value is not defined by this document and is item DI-07 of the deferred-item register. If $P_{\text{req},c}$ is derived from a field-strength value, the conversion is configuration data and does not admit field strength as a measurand.

The 10 dB margin is selected within the 8 dB–12 dB noise-margin range that, as quoted, ANE defines in the *Manual de Gestión Nacional del Espectro Radioeléctrico, Título V—Monitoreo del Espectro Radioeléctrico*, Sec. 3.3.3.4.5, *Configuración del umbral* \[12\] (RSL-9), for threshold configuration when the local noise level is known. As quoted (RSL-9 has not been read from the published text; item E-04), that section also identifies FM/BC 88 MHz–108 MHz as requiring band-specific background-noise treatment. ANE applies the margin to configure a detection threshold; this project applies the same margin as a sensitivity condition for releasing the Free state. The value is therefore a project selection supported by analogy with the ANE range, not a unique ANE-prescribed FM regulatory limit. It remains subject to FM-specific validation and controlled revision, and it does not replace the adaptive occupancy-detection threshold $\gamma_c$. It is also distinct from the per-bin margin $\Delta_{\text{det}}$, which serves only noise-reference protection. This paragraph is the single statement of the ANE basis for OCC-002; supporting documents reference it rather than paraphrasing the ANE source.

Upgrade path: cyclostationary detection 
FM broadcasts carry a 19 kHz stereo pilot, producing strong spectral correlation peaks at cyclic frequencies $\alpha = \pm 19\,\mathrm{kHz}$. An SCD (spectral correlation density) test on candidate channels discriminates true FM emissions from noise, interference, or intermodulation products — implemented as a Phase 5/6 refinement to reduce false alarms near strong transmitters.

Station identification (ground truth). 
Optional RDS demodulation (GNU Radio RDS blocks or the `redsea` CLI on narrowband-recorded IQ) extracts Program Identification (PI) codes and station names, giving positive station identification for validation in Phase 5.

### Validation Against Known References

Test signals. 
- **T1:** Recorded FM IQ replayed through a second SDR or RF playback path (known power, known frequency).

- **T2:** A locally receivable station with published parameters (frequency, ERP, site coordinates).

- **T3:** An independent reference receiver (RTL-SDR or spectrum analyzer) logging the same band. When T3 is used to verify PWR-001, its applicable amplitude calibration or characterization status, reference plane, and measurement uncertainty over the relevant frequencies and signal levels shall be documented and adequate to determine conformity with the $\pm3\,\mathrm{dB}$ PWR-001 target. An uncharacterized receiver may support qualitative comparison but shall not serve as the reference for PWR-001 acceptance.

Detector performance (OCC-001). 
The atomic OCC-001 validation observation is one annotated channel–scan pair, evaluated on the detector decision $o_c$; OCC-002 release behaviour is verified separately (Section [Requirement Verification Procedures](#requirement-verification-procedures)). Use all annotated observations in the declared validation set; do not select or discard observations after detector outcomes are known.

*Ground truth.* A ground-truth occupied observation is a channel–scan pair carrying a T1 signal, or a station whose presence in the same period is confirmed by a qualified T3 observation; RDS identification may support but not replace that confirmation. A ground-truth vacant observation is a channel without an assignment in the site-specific station-assignment reference whose vacancy in the same period is confirmed by a qualified T3 observation. Absence from the assignment reference alone is not vacant ground truth.

For each ground-truth occupied observation, estimate SNR from the reference observation, over the same 200 kHz channel allocation $\mathcal{K}_c$ used for $P_c$ and never from the sensor’s own $P_c$, so that the SNR that qualifies an observation is independent of the power estimate the detector acts on. Let

$$
Q_c = 10^{P^{\text{ref}}_c/10}, \qquad
 Q_n = \operatorname{median}_{v \in \mathcal{V}_{GT}}\!\left(10^{P^{\text{ref}}_v/10}\right),
 \qquad
 \text{SNR}_c = 10\log_{10}\!\left(\frac{Q_c-Q_n}{Q_n}\right),
$$

where powers are in mW; $P^{\text{ref}}_c$ is the power of channel $c$ over that bandwidth measured by the reference path, which is the T3 integrated power or, for a T1 signal, the injected power at the receiver reference plane; and $\mathcal{V}_{GT}$ is the set of ground-truth-vacant reference channels in the same scan, whose $P^{\text{ref}}_v$ are the T3 integrated powers over the same 200 kHz bandwidth. If $Q_c \le Q_n$, treat the observation as $\text{SNR}<0\,\mathrm{dB}$. Compute $P_d$ from all ground-truth occupied observations with $\text{SNR}\ge0\,\mathrm{dB}$ and compute $P_{fa}$ from all ground-truth-vacant observations in the same declared validation set:

$$
P_d = \frac{TP}{TP+FN}, \qquad P_{fa} = \frac{FP}{FP+TN}.
$$

*Observation diversity.* Consecutive scans of one channel are strongly correlated and shall not be treated as independent evidence. Each denominator shall: (i) contain at least 20 observations, the minimum count that resolves empirical rates in 5-percentage-point increments; (ii) draw on at least 10 distinct channels, with no single channel contributing more than 20% of the denominator; and (iii) separate observations of the same channel by at least a declared decorrelation interval $\tau_{\text{dec}}$. The values in (ii) and $\tau_{\text{dec}}$ are proposed defaults pending admission into the Requirements Baseline and are item DI-06 of the register of Section [Requirement Verification Procedures](#requirement-verification-procedures).

*Tuning and acceptance sets.* The declared validation observations are divided into a tuning set and an acceptance set before any detector outcome is known; the two sets share no channel–scan pair and no scan, and each satisfies the diversity constraints above. $\kappa$ and $\Delta_{\text{det}}$ are fixed on the tuning set, and their values, the set identifier, and the date are recorded before the first acceptance observation is acquired. OCC-001 is computed on the acceptance set only. A change of $\kappa$, $\Delta_{\text{det}}$ or $\sigma_{\min}$ after the acceptance set has been acquired voids that set, and a new acceptance set is acquired. $P_d$ and $P_{fa}$ are never reported from the tuning set.

*Acceptance statistic.* Record $TP$, $FN$, $FP$, $TN$, the two denominator counts, the number of distinct channels per denominator, and the acquisition configuration used for evaluation, together with the two-sided 95% Clopper–Pearson interval for $P_d$ and $P_{fa}$. OCC-001 is verified only when the point estimates satisfy $P_d \ge 95\%$ and $P_{fa} \le 5\%$ under this procedure. The reported interval states how strongly the evidence bounds the target; at 20 observations, 19 detections give a lower bound of approximately 75%. Acceptance on a confidence bound rather than a point estimate would be a Requirements Baseline change. The released state $s_c$ of each annotated observation shall also be recorded, so that the Uncertain fraction per ground-truth class is reported.

Power accuracy and channel-mapping integrity 
- Channel mapping (MAP-001): in the deployment configuration, apply a continuous-wave tone from a source whose frequency is traceable with expanded uncertainty $U_{\text{ref}}\le1\,\mathrm{kHz}$ at the centre frequencies of at least five channels, including the lowest and the highest channel of FRQ-001 and at least one channel assigned to each capture, at a level that gives $\text{SNR}\ge20\,\mathrm{dB}$ without clipping. For each tone the mapping error $\varepsilon_f$ is the frequency of the PSD peak, by three-point parabolic interpolation, minus the source frequency. MAP-001 is satisfied when $|\varepsilon_f|+U_{\text{ref}}\le5\,\mathrm{kHz}$ for every tone. The tone count, $U_{\text{ref}}$, and the SNR are proposals (DI-13). This is an acquisition-integrity criterion, not a current carrier-frequency measurand.

- Power: for each of at least 10 distinct channels, compute $\Delta_c = P_c - P_{c,\text{T3}}$ against the qualified T3 reference, per Section [HackRF One Hardware Characterization](#hackrf-one-hardware-characterization), and the expanded uncertainty $U_{\Delta,c}$ of that comparison, with its coverage factor stated. PWR-001 is satisfied only when every compared channel meets $|\Delta_c| \le 3\,\mathrm{dB} - U_{\Delta,c}$. A channel with $|\Delta_c| > 3\,\mathrm{dB} + U_{\Delta,c}$ fails PWR-001; a channel between these limits is inconclusive, and PWR-001 shall not be declared satisfied while any compared channel is inconclusive. The validation record shall identify the T3 reference and its applicable uncertainty. When PWR-001 is satisfied, $U_{\text{cal}}$ of the output package is the largest $|\Delta_c|+U_{\Delta,c}$ over the compared channels; until then the 3 dB target stands in for it. The $\pm3\,\mathrm{dB}$ target is provisional and is item DI-08 of the deferred-item register of Section [Requirement Verification Procedures](#requirement-verification-procedures).

Plausibility check via link budget. 
For station T2, expected received power:

$$
P_r = P_{\text{rad}} - \text{FSPL}(d,f) - L_{\text{clutter}},
 \qquad
 \text{FSPL}\,[\mathrm{dB}] = 20\log_{10}(d_{\text{km}}) + 20\log_{10}(f_{\mathrm{MHz}}) + 32.44.
$$

where $P_{\text{rad}}$ is the published radiated-power value normalized to one declared ERP/EIRP reference basis for all comparisons. Agreement within $\pm 10\,\mathrm{dB}$ (allowing clutter uncertainty) screens the calibration chain for gross errors such as a wrong gain state, a missing correction, or a unit error. It is a plausibility diagnostic and does not verify PWR-001.

## Phase 3 — Measurement Database

### Technology Choice

**InfluxDB 2.x** is the default: native time-series storage, downsampling (retention policies), and direct Grafana integration. PostgreSQL/TimescaleDB is an acceptable alternative if relational sensor metadata must be colocated.

### Schema

| **Measurement** | **Tags** | **Fields** |
|:----------------|:------------------------------------|:------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `channel_power` | `sensor_id`, `freq_mhz`, `location` | `power_dbm`, `state` (occupied/free/uncertain), `detector_occupied` (bool), `noise_floor_dbm`, `gamma_dbm`, `release_margin_db`, `gain_lna`, `gain_vga`, `amp_state`, `calibration_id`, `calibration_state`, `validity_flags`, `validity_state_occ`, `validity_state_pwr`, `validity_matrix_rev`, `capture_id`, `power_unc_db`, `power_unc_basis`, `limit_dbm`, `limit_dir`, `limit_source`, `power_comparison`, `assigned`, `occupancy_comparison`, `sw_version` |
| `spectrum` | `sensor_id` | `psd` (float array / blob sidecar) — optional waterfall history |
| `health` | `sensor_id` | `rx_overflows`, `frames_dropped`, `records_published`, `gain_lna`, `gain_vga`, `amp_state`, `temp_c`, `uptime_s` |

**Table 1.9.** InfluxDB measurements (line-protocol tags/fields).

The fields `limit_dbm`, `limit_dir` and `limit_source` are written only when a limit is configured; the other output-package fields are written for every record of a released value or state. Each calibrated `channel_power` record shall retain the gain state used for that measurement and the `calibration_id` of the applicable calibration record. That record shall resolve to the retained hardware/firmware applicability, receiver reference plane, and calibration validity information defined in Section [HackRF One Hardware Characterization](#hackrf-one-hardware-characterization). Historical provenance shall therefore be reconstructable directly from persistent data without relying on temporal proximity to a separate `health` record. Each `channel_power` record shall also retain the inputs of its released state (`detector_occupied`, `gamma_dbm`, `noise_floor_dbm`, `release_margin_db`, and `validity_flags`), so that every released Free state can be re-checked against OCC-002 from persistent data. `validity_flags` uses the canonical flag names of the Admitted-Output Validity Matrix of `zV` and the reserved name `UNRESOLVED_CONDITION`, `validity_matrix_rev` identifies the matrix revision that assigned the two validity states (`none` when no matrix was applied), and `capture_id` identifies the home capture of the channel. Every record is retained with its states and flags; the power value of a record whose power validity state is `INVALID` or `NOT_EVALUABLE` is retained and not released. The processing disposition of `zX` is not stored: it is derived, separately for each output, from `validity_state_occ` and `validity_state_pwr` under `validity_matrix_rev` (`zV`, Release and retention), so a record has an occupancy disposition and a power disposition. Every record is screening evidence by the Authoritative Project Boundary, so no per-record screening label is stored, and reports and dashboards identify the records as screening evidence. `sw_version` identifies the software and processing-method version that produced the record.

### Writer Service

A small Python daemon subscribes to the flowgraph’s ZMQ PUB socket, computes per-channel metrics (Phase 2 math lives here, keeping the flowgraph thin), and batch-writes line protocol (batch size 100, flush 1 s). It also emits the `health` measurement every full-band scan and includes a reconnect/backoff on ZMQ or DB failure. The flowgraph shall stamp every published frame with a monotonically increasing sequence number. Because a ZMQ PUB socket discards messages without notice when a subscriber falls behind, the writer shall count sequence gaps as dropped frames. A full-band scan during which a receive overflow or a dropped frame occurs shall carry `RX_OVERFLOW` or `FRAME_DROPPED` in `validity_flags`; its records are retained, are not used in the acceptance statistics, its power values are not released, and its occupancy states are released as Uncertain under OCC-002. The canonical flags are `RX_OVERFLOW` and `FRAME_DROPPED`; their invalidating class is assigned by the Admitted-Output Validity Matrix.

## Phase 4 — Web Dashboard

### Grafana Panels

1. **Occupancy heatmap** (primary view): frequency $\times$ time, colour = channel power. This is the key broadcast-monitoring display.

2. **Live spectrum trace**: current PSD with channel markers and RDS-derived station labels.

3. **Per-channel trends**: 24 h power and duty cycle for selected stations.

4. **Sensor table**: online status, last scan age, noise-floor drift, receive-overflow and dropped-frame counts (multi-sensor ready).

The heatmap and the per-channel trends draw released outputs only (`zV`, Release and retention): the power value of a channel whose power validity state is `VALID` or `QUALIFIED`, and the occupancy state $s_c$. A power value that is retained and not released is not drawn, and the panel shows the validity states and flags of the channel in its place. The live spectrum trace and the sensor table show supporting and health quantities and are labelled as such. The panels identify the records as screening evidence.

### Alerting Rules

Alerts identify screening observations for personnel review; they shall not independently establish formal regulatory compliance or non-compliance. The first two rules read the field `occupancy_comparison` of the output package; no alert rule for $P_c$ is adopted while the power limit (DI-10) is open.

- Channel silent: `occupancy_comparison` = `ASSIGNED_FREE` for $T_{\text{on-air}}$ hours on a station previously $>90\%$ duty cycle ($T_{\text{on-air}}$ and the 90% value are item DI-16). Uncertain observations do not count toward silence.

- Unexpected-channel/anomalous occupancy: `occupancy_comparison` = `UNASSIGNED_OCCUPIED` on monitored FM channels.

- Sensor offline: no `health` point for 3 scan periods.

- Calibration not demonstrated: `CAL_INVALID` active in any capture of a full-band scan, or the interval $T_{\text{ver}}$ expiring within a declared margin (item DI-16).

- Noise-floor drift: median of the defined noise floors $P_{nf,c}$ of records not `INVALID`, restarted at a change of the calibration record, shifts by $>6\,\mathrm{dB}$ over 24 h (possible gain fault or interference).

## Phase 5 — Field Validation

### Protocol

1. Select a site with a published FM station list and, for every capture of the plan, at least $V_{\min}$ channels absent from the site-specific station-assignment reference; record the count (regulator data: frequency, ERP, transmitter coordinates).

2. Run the sensor continuously for 72 h. This run is an implementation-progress check; AVL-001 is verified only by the 30-day procedure in Section [Requirement Verification Procedures](#requirement-verification-procedures).

3. Independently log the band with the reference receiver (T3) for at least 6 h overlapping the deployment.

4. Collect RDS identifications where possible for ground truth.

### Field-Validation Diagnostics

The following metrics are field-validation diagnostics. They are not acceptance criteria and are not part of the current Requirements Baseline; admitting any of them as an acceptance criterion requires a controlled Requirements Baseline revision. Their parameters, including the expected-station filter, shall be declared in the validation plan before the run.

- **Detection rate:** assigned stations detected / assigned stations expected at the site (the declared ERP-and-distance filter defines “expected”). Reference value $\ge 90\%$ of expected stations.

- **Ranking consistency:** Spearman’s $\rho$ between measured power ranking and predicted ranking ($P_{\text{rad}} - \text{FSPL}$), using the same declared radiated-power reference basis as the link-budget check. Reference value $\rho \ge 0.8$.

- **Stability:** no unrecovered crashes; watchdog restart count logged; disk usage within budget (see Section [Deployment](#deployment)).

- **Error sources documented:** multipath fading (slow power variation of $\pm 10\,\mathrm{dB}$ is normal for a fixed link over a day), intermodulation from strong FM signals (check phantom products at $2f_1-f_2$ combinations), and front-end overload (add attenuation and re-run if observed).

## Phase 6 — Multi-Sensor Deployment

### Architecture

Sensor nodes forward data to a central collector via MQTT (topic per sensor: `spectrum/<sensor_id>/channel_power`) with the telegraf/agent or the writer publishing directly over TLS. The central instance runs InfluxDB and Grafana; dashboards aggregate all sensors using the `sensor_id` tag. In the current scope aggregation is attribution by `sensor_id`; no inter-node calibration model, cross-node consistency analysis, or aggregation rule is part of the baseline (candidate material in `zX`, section [Array-Level Coordination for Distributed Regulatory Monitoring](Technical%20architecture%20and%20design.md#array-level-coordination-for-distributed-regulatory-monitoring)).

### Time Synchronization

Cross-sensor comparison requires aligned timestamps:

- Minimum: NTP (Chrony), keeping nodes within tens of ms.

- For interference/correlation studies: GPS PPS or a shared GPSDO; note scan start times with sub-ms precision.

### Deployment

Each node ships as a `docker-compose` stack: `flowgraph + writer + telegraf + (node exporter)`. Per-node configuration file holds sensor ID, location, validated sample rate/scan plan, calibration table reference, and fixed gains — identical images across sites, configuration via environment. Storage budget. The raw volume of `channel_power` is bounded from the schema of Table 1.9. The numeric fields (8 B each) are `power_dbm`, `noise_floor_dbm`, `gamma_dbm`, `release_margin_db`, `gain_lna`, `gain_vga`, `power_unc_db`, and `limit_dbm`; the boolean fields (1 B) are `detector_occupied` and `assigned`; every other field of the record is a string (declared bound 32 B). A record therefore has $n_{\text{num}}=8$, $n_{\text{bool}}=2$, and $n_{\text{str}}=15$ fields, so $R=8\cdot 8+2\cdot 1+15\cdot 32=546\,\mathrm{B}$ with the three limit fields written, and 474 B without them. With $N_c=103$ channels and one full-band scan per $T_s=5\,\mathrm{s}$ (17 280 scans per day), the bound is $N_c R\cdot 86400/T_s\approx0.97\,\mathrm{GB}$ per day per sensor (0.84 GB without the limit fields), before InfluxDB compression, which is not assumed. A 7-day raw retention bounds the raw store at about 6.8 GB per sensor, and 1 h downsampling beyond 7 days keeps long-term storage small. The disk growth measured in the 72 h field run replaces this bound (DI-14). Recalculate for site-specific channel count and scan rate, and whenever the schema changes.

## Requirement Verification Procedures

FRQ-001 (frequency range). 
Verified by (i) inspection: the declared capture plan places every channel allocation $f_c \pm 100\,\mathrm{kHz}$ in the FRQ-001 range inside a capture that serves it under the capture-plan rules (usable span, DC guard, image) and assigns it to exactly one such capture;

and (ii) test: a T1 signal at the lowest and at the highest channel of the range produces valid `channel_power` records with $o_c = 1$ in every full-band scan of a declared test run.

SCN-001 (scan period). 
The scan period is measured as the difference between consecutive full-band scan start timestamps $t$ over a declared run in the deployment configuration. SCN-001 is satisfied when every measured interval is $\le 10\,\mathrm{s}$ and every scan carries a record for every channel of FRQ-001; the benchmark on the deployment hardware verifies that this is sustained, and a shortfall is a failed SCN-001, not a result. An interval interrupted by a recorded watchdog restart is excluded from SCN-001 and counted against AVL-001. Acceptance on a percentile instead of every interval would be a Requirements Baseline change.

OCC-002 (Free-state release). 
Verified by inspection of the stored records of the OCC-001 validation set and of the 72 h field run. Every record with `state` = Free shall show `detector_occupied` = false, an occupancy validity state of `VALID` or `QUALIFIED`, `release_margin_db` $\ge 10$, and `gamma_dbm` $\le P_{\text{req},c}$. A single violating record fails OCC-002. The number of ground-truth-occupied observations released as Free shall be reported.

AVL-001 (uptime). 
Over a continuous 30-day window, the sensor is available at time $t$ when a complete full-band scan record exists within the preceding three declared scan periods, the same window length as that of the sensor-offline alert. A full-band scan record is complete as defined for SCN-001, with a record for every channel of FRQ-001; the validity states of the records are not a criterion of AVL-001, and the share of records in each state is reported with the result, together with the verification status of the calibration. AVL-001 is satisfied when the available time is at least 95% of the window. The 72 h field run does not verify AVL-001.

SCL-001 (scalability). 
At least five sensors concurrently deliver `channel_power` and `health` records to one central database over a declared verification period. SCL-001 is satisfied when, for every sensor, the records are attributable by `sensor_id` and the central record count equals the sensor’s `records_published` count for the period.

Validity matrix (AOVM-2). 
Verified by fault injection on the built prototype, in the deployment configuration. For each of the thirteen rows of the matrix, the triggering condition is produced once alone: receive overflow by throttling the host, a dropped frame by pausing the subscriber, clipping by a full-scale signal, low headroom by a signal below full scale that does not clip, a missing gain state by removing it from the record, a spectrum fault by truncating the frame set, an invalid calibration record by deactivating the amplitude correction alone, a drifted correction by offsetting the reading of the verification source by more than $U_{\text{cal}}-u_{\text{ver}}$ and, at the boundary, by just less, a lapsed verification by advancing the system clock used for the scan timestamps beyond $T_{\text{ver}}$, a source with $u_{\text{ver}}\ge U_{\text{cal}}$, the clearing of a drift and of a lapse by a passing verification at every frequency that failed, and of each by a new record, an invalid template by deactivating the template alone, a DC-guard condition by assigning to a capture a channel allocation that intersects its guard, an image condition by placing a tone at the image of a strong channel and a second by placing, above the level at which the expected image residual exceeds $P_{nf,c}-\Delta_{\text{img}}$, a tone outside the band of FRQ-001 at the image of an in-band channel, an insufficient vacant set by declaring all but fewer than $V_{\min}$ channels assigned, an invalid configuration by enabling AGC and, separately, by removing $W_{\text{DC}}$ from the capture-plan record, a plan failure by assigning a channel to a capture whose usable span does not hold its image, a capture with no $\mathrm{IRR}_j$, a record without averaging count, no active record, a capture without the verification identifier, a verification at a frequency in two spans, a passing verification at only some of the failing frequencies, and a passing verification offered against the absence of a correction (which must not clear it), and a candidate-pipeline flag by setting it. The fallback is produced as well: with the matrix deactivated, both states are `NOT_EVALUABLE` and `validity_matrix_rev` is `none`; with one condition made unresolvable, the stored states follow the precedence and `validity_flags` contains `UNRESOLVED_CONDITION`. The coupled conditions are produced as well: `ADC_CLIP` with `HEADROOM_LOW` (only `ADC_CLIP` is stored); each capture-scope first-pass flag that blocks the detector for its capture (`ADC_CLIP`, `GAIN_STATE_MISSING`, `SPECTRUM_INVALID`, `CAL_INVALID`, `TEMPLATE_INVALID`), injected into one capture while the other captures run, so that the stored flags of that capture contain neither `VACANT_SET_INSUFFICIENT` nor `IMAGE_SUSPECT`, and the scan-scope flags, which affect every capture; an insufficient vacant set together with a strong channel at the image of another, so that only `VACANT_SET_INSUFFICIENT` is stored, the power value is `QUALIFIED`, and the image term $r_c$ is in $U_{P,c}$; and, for a channel that two captures serve, an invalid calibration record in the capture that does not report it (the stored states of the channel do not change). The matrix is verified only when, for every injection, the stored `validity_flags`, `validity_state_occ`, `validity_state_pwr`, and `validity_matrix_rev` equal those the matrix prescribes, and the released state and power value follow the release rule. The `HEADROOM_LOW` row is closed (DI-12) by a test of equivalence, not by the overlap of two intervals, because two groups can have intersecting intervals while their rates differ by more than the occupancy decision can tolerate (at 20 observations per group, 20 detections of 20 and 14 of 20 give $95\%$ Clopper–Pearson intervals that intersect). The margins $\delta_H$, one for $P_d$ and one for $P_{fa}$, each the largest degradation that leaves the occupancy decision acceptable for screening, are declared with their justification from the OCC-001 targets in the Build and Verification Specification before the observations are acquired; the test is one-sided, because only a lower $P_d$ or a higher $P_{fa}$ matters. The groups are the observations with headroom under 6 dB and no clipping and those with 6 dB or more, taken from the acceptance observations at the fixed gain state of the deployment: each observation is assigned to a group by the headroom of its capture alone, before any detector outcome is known, no gain is changed for it, each group satisfies the observation diversity constraints, and a site that yields no low-headroom observation without clipping leaves the row open. The minimum count $n_{\min}$ of each of the four denominators is the smallest $n$ for which the $90\%$ interval of the difference of two rates by the method of Newcombe (Wilson score intervals combined), computed for two equal observed rates of one half and $n$ observations in each group, lies inside $(-\delta_H,+\delta_H)$; it fixes the width of the interval and not the probability of passing, and the count required is the larger of $n_{\min}$ and the count of diversity constraint (i). With the required counts, the occupancy class I stands when the adverse limit of that interval (the lower limit for $P_d$, the upper limit for $P_{fa}$) lies inside the margin, for $P_d$ and for $P_{fa}$ (two one-sided tests at $5\%$); when the whole interval of either rate lies beyond the margin on the adverse side, the occupancy class of the row is `NOT_EVALUABLE`; otherwise DI-12 stays open, the proposed class stands, and further observations are taken. The two groups share one scene only in part, so a difference of the scenes between them is reported with the result; the result of every test on the row is recorded, and a repetition uses a new set. A revision of the 6 dB value voids the observations. A change of the class is a new revision of the matrix, injected again for this row, and the power class Q of the row is not relaxed by this test. The class `NOT_EVALUABLE`, being of capture scope, withholds occupancy for every channel of the capture, and the acceptance statistics of OCC-001 and OCC-002 are then recomputed under the new revision. The test covers the detector decision; the Free release, which uses the absolute floor, is covered by OCC-002.

| **ID** | **Procedure** | **Open items (deferred-item register)** |
|:---------------|:-----------------------------------------------------------------------------------------------------------|:---------------------------------------------------------|
| FRQ-001 | Section [Requirement Verification Procedures](#requirement-verification-procedures) | DI-01, DI-02 |
| SCN-001 | Section [Requirement Verification Procedures](#requirement-verification-procedures) | – |
| OCC-001 | Phase 2, Detector performance | DI-03 to DI-06 |
| OCC-002 | Section [Requirement Verification Procedures](#requirement-verification-procedures) | DI-07, DI-12 |
| PWR-001 | Phase 2, Power accuracy | DI-08, DI-09, DI-15 (output-package items DI-10 and DI-11 bear on the reporting of $P_c$) |
| MAP-001 | Phase 2, Channel mapping | DI-13 |
| AVL-001 | Section [Requirement Verification Procedures](#requirement-verification-procedures) | Closed by the 30-day run (verification activity) |
| SCL-001 | Section [Requirement Verification Procedures](#requirement-verification-procedures) | Closed by the $\ge 5$-sensor run (verification activity) |
| AOVM-2 | Section [Requirement Verification Procedures](#requirement-verification-procedures), Validity matrix | DI-09, DI-12 |
| Storage budget | Phase 5, Stability | DI-14 |

**Table 1.10.** Requirement verification map.

#### Deferred-item register

The register below holds every open item of this document. Under the register rule of `Workflow`, items whose responsible stage is Ctx 02 are closed or rerouted to a later stage before the Ctx 02 to Ctx 03 gate, items whose responsible stage is Ctx 03 are closed before build readiness, and only items whose responsible stage is verification and whose closure condition is a verification activity remain open when the prototype is built. A value in this document marked proposed or provisional has an entry here.

| **ID** | **Item** | **Governs** | **Stage** | **Closure condition** | **Status** |
|:-------|:--------------------------------------------------------------------------------------------|:---------------|:-------------|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:-----------|
| DI-01 | $W_{\text{DC}}$ | FRQ-001 | Verification | DC-artefact width measured on the built prototype in the bench characterization; value recorded in the capture-plan record | open |
| DI-02 | $\Delta_{\text{img}}$ (proposed 6 dB) | FRQ-001 | Verification | $\mathrm{IRR}_j$ measured across the usable span for the declared gain state; value fixed from it and recorded | open |
| DI-03 | $\sigma_{\min}$ | OCC-001 | Verification | Spread of $Z_c$ measured on a terminated input at the configured $N_{FFT}$ and $M$; $\sigma_{\min}$ fixed as the larger of the measured and the theoretical spread | open |
| DI-04 | $\kappa$ (initial 3–4) and $\Delta_{\text{det}}$ (provisional 8 dB) | OCC-001 | Verification | Fixed on the tuning set and recorded before the acceptance set is acquired (Detector performance) | open |
| DI-05 | $V_{\min}$ (proposed 10 per capture) | OCC-001 | Verification | Site check of Phase 5 on the intended sites, a verification activity of the Build and Verification Specification; the value is then recorded by the reviewer. The proposed value applies until then. (Responsible stage set to Verification on 2026-12-09: $V_{\min}$ is a detector parameter confirmed on the built prototype at its sites, so it cannot close before the Ctx 02 to Ctx 03 gate) | open |
| DI-06 | Diversity values (ii) and $\tau_{\text{dec}}$ | OCC-001 | Ctx 02 | Admitted by the reviewer into the Requirements Baseline | open |
| DI-07 | $P_{\text{req},c}$ values | OCC-002 | Ctx 02 | Declared per channel in the configuration with the source of each value | open |
| DI-08 | $\pm3\,\mathrm{dB}$ target | PWR-001 | Ctx 02 | Confirmed or revised by the reviewer in the Requirements Baseline | open |
| DI-09 | Identity of the traceable calibration source and the verification interval $T_{\text{ver}}$ | PWR-001 | Ctx 03 | Named in the Build and Verification Specification with its certificate and uncertainty, independent of the T3 reference, and $T_{\text{ver}}$ declared with its basis and $u_{\text{ver}}$ below the 3 dB target | open |
| DI-10 | Source, value, and direction of the power limit $T$ (D2-OI-1) | Output package | Ctx 02 | A document that names the threshold and the quantity it applies to, read from its published text; or a recorded reviewer decision that no limit is set | open |
| DI-11 | Form of $U_{P,c}$ | Output package | Ctx 02 | Form admitted by the reviewer, or replaced by the combined uncertainty of the calibration record | open |
| DI-12 | 6 dB `HEADROOM_LOW` value, its occupancy class, and the margin $\delta_H$ | Matrix | Verification | AOVM-2 verification above: equivalence of $P_d$ and of $P_{fa}$ at headroom under 6 dB without clipping and at 6 dB or more, within the margins $\delta_H$ declared before the observations | open |
| DI-13 | MAP-001 tone count, $U_{\text{ref}}$, and SNR | MAP-001 | Ctx 03 | Fixed in the Build and Verification Specification | open |
| DI-14 | Disk allotment against the storage bound | Operation | Verification | Disk growth of the 72 h run measured and compared with the bound of the storage budget | open |
| DI-15 | $\epsilon_C$ (proposed 0.1 dB) | PWR-001 | Ctx 03 | Fixed in the Build and Verification Specification from the constancy of $C_{\text{cal}}(f_k,g)$ measured in the calibration record | open |
| DI-16 | Alert parameters: $T_{\text{on-air}}$ and the 90% duty-cycle value of *Channel silent*; the declared margin of *Calibration not demonstrated* | Alerting rules | Ctx 03 | Fixed in the Build and Verification Specification with their basis | open |

**Table 1.11.** Deferred-item register.

## Risk Register

| **Risk** | **Severity** | **Mitigation** |
|:--------------------------------------------------------------|:-------------|:--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Absolute power inaccuracy (HackRF uncalibrated) | High | Per-device calibration table (Sec. [HackRF One Hardware Characterization](#hackrf-one-hardware-characterization)); fixed gains; periodic verification against a known-level source (Power Calibration). |
| Front-end overload near transmitters | High | Monitor for intermod products at $2f_1-f_2$; reduce LNA/VGA; add external attenuator; AMP stays off by default. |
| USB dropouts and sample loss on long runs | Medium | Log receive overflows and dropped frames in `health`; mark affected scans invalid; watchdog (systemd Restart=always); alert on missing health points. |
| Frequency-reference drift affecting channel mapping (MAP-001) | Low | Characterize per-device offset/state; re-check the offset with the MAP-001 procedure at each periodic verification and record it in the verification record; use a disciplined reference only when a later admitted objective requires it. |
| Noise-floor mis-estimation causing $P_{fa}$ violations | Medium | Receiver-response normalization; cross-channel MAD over an assignment-excluded, per-bin-protected vacant reference set; $\sigma_{\min}$ floor; `VACANT_SET_INSUFFICIENT` when the reference is too small. |
| DC artefact and I/Q image in wideband captures | High | Capture-plan rules (DC guard, image control, home capture); image rejection characterized across the usable span. |
| Database disk growth | Medium | Retention policies and downsampling (Sec. [Deployment](#deployment)); growth measured in the 72 h run against the bound of the storage budget (DI-14). |

**Table 1.12.** Top risks and mitigations.

## Prototype Implementation Milestones

Milestone completion criteria are implementation-progress criteria. Prototype acceptance is decided only against the Requirements Baseline identifiers, using the procedures referenced in Table 1.10.

| **Phase** | **Milestone** | **Completion criteria** |
|:----------|:------------------------------|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 0 | Spec & calibration signed off | Occupancy/power outputs approved; amplitude calibration/verification and occupancy-threshold validation defined |
| 1 | Sensor online | 60 s clean run, zero receive overflows and zero dropped frames, ZMQ streaming |
| 2 | DSP validated | OCC-001, PWR-001, MAP-001 verified on T1–T3; OCC-001 uses the declared channel–scan/SNR evaluation contract, diversity constraints, and recorded confusion-matrix counts |
| 3 | Logging live | $\ge 1$ h of queryable DB data |
| 4 | Dashboard live | Heatmap + alerts firing in Grafana |
| 5 | Field validated | Field-validation diagnostics evaluated against their declared reference values; 72 h continuous run with no unrecovered failures. AVL-001 is verified by the 30-day procedure (Section [Requirement Verification Procedures](#requirement-verification-procedures)). |
| 6 | Network live | $\ge 2$ sensors aggregated centrally; SCL-001 ($\ge 5$ sensors) verified by the procedure in Section [Requirement Verification Procedures](#requirement-verification-procedures). |

**Terminology**

The terms below are processing terms used in this document; they complement the glossary (Table 1.1), and each is defined only here, except *Served channel*, defined in the capture-plan rules and restated here for reference.

- *FFT frame:* one $N_{FFT}$-sample block.

- *PSD update:* averaged periodogram over $M$ FFT frames.

- *Capture:* one contiguous IQ block at a single centre frequency.

- *Full-band scan:* one complete measurement across the FM band (one or more captures, depending on coverage).

- *Scan period:* time between consecutive full-band scans.

- *$\mathrm{SNR}_c$:* channel-integrated SNR over $B_c$, used to evaluate OCC-001 (Phase 2 validation); obtained from the reference observation, not from the sensor’s $P_c$.

- *$E_c$:* detector excess of channel $c$ over its capture floor, in dB, compared with $\kappa\hat\sigma_j$.

- *$M_c$:* OCC-002 release margin, $P_{\text{req},c}-P_{nf,c}$.

- *$\mathrm{SNR}_{\text{peak}}$:* peak PSD minus regional median floor, a diagnostic of the carrier pipeline in `zX` (flag `LOW_SNR`); it does not enter occupancy detection or release.

- *Served channel:* a channel that lies inside the validated usable span of a capture, with its image also inside it, and does not intersect its DC guard (capture-plan rules); the plan assigns each channel to one such capture, its home capture.

## References

1. Agencia Nacional del Espectro (ANE), Colombia, *Resolución No. 105 de 2020*, as amended and in force at the approval date of the Ctx 00 Project Definition Baseline.

2. Agencia Nacional del Espectro (ANE), Colombia, *Plan Técnico Nacional de Radiodifusión Sonora en Frecuencia Modulada (FM)*, Anexo 2 de la Resolución ANE 105 de 2020, current amendment state at the approval date of the Ctx 00 Project Definition Baseline.

3. Agencia Nacional del Espectro (ANE), Colombia, *Cuadro Nacional de Atribución de Bandas de Frecuencias (CNABF)*, version in force at the approval date of the Ctx 00 Project Definition Baseline.

4. ITU-R Recommendation BS.412-9, *Planning standards for terrestrial FM sound broadcasting at VHF*, 1998.

5. ITU-R Recommendation SM.1268-5, *Method of measuring the maximum frequency deviation of FM broadcast emissions at monitoring stations*, 2019.

6. IEC 62106, *Radio data system (RDS) for VHF/FM sound broadcasting*.

7. IEEE 802.22, *Sensing methods overview; energy and cyclostationary detection*.

8. Great Scott Gadgets, *HackRF One documentation*.

9. Agencia Nacional del Espectro (ANE), Colombia, *Resolución No. 463 de 2020*, adopting the Anexo 2 of Resolución ANE 105 de 2020, as amended.

10. Agencia Nacional del Espectro (ANE), Colombia, *Resolución No. 773 de 2023*, exposure of persons to electromagnetic fields.

11. United States, Code of Federal Regulations, Title 47, §73.1545, *Carrier frequency departure tolerances*.

12. Agencia Nacional del Espectro (ANE), Colombia, *Manual de Gestión Nacional del Espectro Radioeléctrico*, Título V, *Monitoreo del Espectro Radioeléctrico*.

13. ISO/IEC 17025, *General requirements for the competence of testing and calibration laboratories*.

14. Joint Committee for Guides in Metrology, *Evaluation of measurement data — Guide to the expression of uncertainty in measurement*, JCGM 100:2008.
