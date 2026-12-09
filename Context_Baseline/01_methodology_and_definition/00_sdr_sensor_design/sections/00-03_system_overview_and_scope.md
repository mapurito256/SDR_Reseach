<!-- CONTEXT-SECTION (cabecera de navegación añadida en la reorganización; no es contenido del documento)
documento: 00_sdr_sensor_design — Project Design Document
documento_madre: ../00_sdr_sensor_design.md
seccion: 3 de 11  |  anterior: 00-02_regulatory_sources.md  |  siguiente: 00-04_phase0_requirements_measurand_calibration.md
origen: "00_sdr_sensor_design(1).md", líneas 206-233 (corte literal, sin cambios)
autoridad: AUTORITATIVO (dueño): definiciones de las salidas admitidas P_c y s_c, plan de captura, estimadores, detector de ocupación, modelo de calibración, regla de liberación y Regulatory Source List.
reglas: ver Context_Baseline/CONTEXT_INDEX.md (precedencia §6, modificación §7)
-->

### System Overview

The sensor chain is:

*Antenna $\rightarrow$ HackRF One $\rightarrow$ GNU Radio DSP $\rightarrow$ measurement writer $\rightarrow$ time-series DB $\rightarrow$ web dashboard*

The end-to-end architecture figure shows the end-to-end architecture for both the single-sensor (Phases 0–5) and multi-sensor (Phase 6) configurations.

> **End-to-end architecture figure.** The source file references `Figures/End2End.tex`, which was not included in the upload.

### Scope

#### Authoritative Project Boundary — Current Scope

The project is limited to calibrated screening and technical support to compliance assessment. The system may provide calibrated measurements, monitoring records, quality indicators, uncertainty information, alerts, and other technical evidence to support review by the responsible regulatory personnel. It shall not independently establish formal regulatory compliance or non-compliance.

The complete Compliance-Grade / Conditional Compliance-Grade / MQR / MCC qualification framework is not required by the current project scope and shall not be incorporated as a system requirement. References to that framework in supporting technical sources shall be treated as design or assurance proposals outside the current Requirements Baseline unless a future documented stakeholder-approved scope change explicitly introduces formal compliance-grade measurement certification.

Calibration, traceability, uncertainty or quality characterization, acquisition integrity, measurement-validity checks, hardware limitations, and reviewable technical evidence remain applicable where source-supported and necessary for screening/support. This boundary does not establish any new operational facts or approve additional measurands.

#### Requirements-Admission Rule

Where supporting technical sources specify differing acquisition configurations, gain strategies, calibration procedures, hardware-capability claims, or additional measurands, those statements remain non-normative candidate evidence until explicitly admitted into the versioned Requirements Baseline. The current baseline shall define only the minimum controls necessary for FM channel occupancy and calibrated received-power screening and shall not inherit additional measurands, certification mechanisms, or implementation-specific controls solely because they appear in a supporting source.

- **In scope:** sensing and logging of FM broadcast occupancy and power; calibration against references; web visualization; multi-sensor aggregation.

- **Out of scope (v1):** demodulation/recording of audio content, transmitter geolocation, real-time regulatory enforcement actions.

