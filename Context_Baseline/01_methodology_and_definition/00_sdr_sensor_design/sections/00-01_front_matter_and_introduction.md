<!-- CONTEXT-SECTION (cabecera de navegación añadida en la reorganización; no es contenido del documento)
documento: 00_sdr_sensor_design — Project Design Document
documento_madre: ../00_sdr_sensor_design.md
seccion: 1 de 11  |  anterior: —  |  siguiente: 00-02_regulatory_sources.md
origen: "00_sdr_sensor_design(1).md", líneas 1-60 (corte literal, sin cambios)
autoridad: AUTORITATIVO (dueño): definiciones de las salidas admitidas P_c y s_c, plan de captura, estimadores, detector de ocupación, modelo de calibración, regla de liberación y Regulatory Source List.
reglas: ver Context_Baseline/CONTEXT_INDEX.md (precedencia §6, modificación §7)
-->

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
| Calibration correction $C_{\text{cal}}$ | `00`, Phase 0 and Phase 2 | The correction in dB, a function of frequency and declared gain state, applied to the estimated channel power. The spelling $C_{\text{amp}}$ is retired. |
| Duty cycle $D_c$ | `00`, Table 1.3 | Supporting statistic of the released states; $O_T$ and $P_{\text{occ}}$ are retired spellings. |
| Regulatory Source List | `00`, Regulatory Source List | The only list of regulatory sources in the document set; each entry has six fields. |
| Candidate measurand | `zX` | Any quantity described in the set that is not an admitted output. It is not a requirement unless admitted into the Requirements Baseline. |
| Measurement validity state | `zV` | The state assigned to one admitted output of a record by the Admitted-Output Validity Matrix; it decides the release of that output. |
| Admitted-Output Validity Matrix \[AOVM, validity matrix\] | `zV` | The controlled table (identifier AOVM-2) that assigns the validity state and the consequence of each flag for each admitted output. |
| Optional future assurance proposal | `zV`, source-role statement | The Compliance-Grade, Conditional Compliance-Grade, MQR and MCC framework with its certification, registry, certificate-validity, renewal, revocation, independent-qualification and formal-decision provisions. Measurement validity states and the Admitted-Output Validity Matrix are not part of it. |

Terms of the document set.

| **Document** | **Short form** | **Role** | **Rev.** |
|:-----------------------------------------------|:---------------|:---------------------------------------------------------------------------------------------------------|:---------|
| `00_sdr_sensor_design` | `00` | Owner of the definitions of the two admitted outputs | A\* |
| `Admitted-Output Validity` | `zV` | Owner of the validity framework of the admitted outputs | A\* |
| `Technical architecture and design` | `zX` | Supporting guidance, candidate procedures, future assurance proposals, restatements of 00; binds nothing | A\* |
| `Prototype-development Engine` | `Workflow` | Lifecycle, baselines, change control | D5\* |

Documents of the set and the revision each reference means.

*Revision marker \*: CGBS synchronized working copies of RGC-20261123; R0-REG-01 accepted, full baseline approval outstanding.* The referenced working copies are A\* for 00/zV/zX and H6 D5\* for `Workflow`. Full engineering baseline approval remains outstanding.

### Objective

Design, build, and field-validate a continuously operating spectrum-sensing sensor that monitors FM broadcast services and records per-channel received power and occupancy over time. The system must be low-cost, reproducible, and scalable from one sensor to a network of geographically distributed sensors reporting to a central database.

### Intended User

The intended user is the Agencia Nacional del Espectro (ANE) of Colombia, with operational use by personnel responsible for FM broadcast spectrum monitoring and technical support to compliance assessment.

### Operational Environment

The system is intended for continuous field deployment at FM broadcast monitoring sites in Colombia. The operational context includes an individual sensing node and subsequent extension to geographically distributed sensing nodes whose measurements are reported to a central repository. Monitoring is performed from received RF signals together with site-specific reference information, including applicable FM station assignments and calibration or reference measurements.

