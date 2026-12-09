<!-- CONTEXT-SECTION (cabecera de navegación añadida en la reorganización; no es contenido del documento)
documento: zX — Technical architecture and design
documento_madre: ../zX_technical_architecture_and_design.md
seccion: 1 de 19  |  anterior: —  |  siguiente: zX-01_part1_context_and_architecture.md
origen: "Technical architecture and design.md", líneas 1-10 (corte literal, sin cambios)
autoridad: NO VINCULANTE: guía de apoyo, procedimientos candidatos, propuestas de aseguramiento futuro y reformulaciones de 00 ("binds nothing").
reglas: ver Context_Baseline/CONTEXT_INDEX.md (precedencia §6, modificación §7)
-->

**Definition ownership.** The acquisition capture plan, estimators, occupancy detector, calibration model, and release rule of the two admitted outputs are defined in `00_sdr_sensor_design`; their validity framework is the Admitted-Output Validity Matrix of `zV`. Where any other document of the set restates either of them differently, those owners prevail and the difference is a defect to be corrected.

**Scope fence.** This document supports the two admitted outputs of `00_sdr_sensor_design` and binds nothing for them. Parts II to V are candidate or future material: the reference carrier-frequency procedure, the capability and assurance framework, the decision logic, and the array-level material. A symbol, flag, state, or threshold of these parts that shares a name with one of `00_sdr_sensor_design` or `zV` (for example $\Delta_{\mathrm{det}}$, $V_{\min}$, or a validity flag) is defined for the admitted outputs by its owner, and its use here names a separate quantity of the candidate procedure unless the text points to the owner. A flag raised only by a candidate procedure is informational for the admitted outputs, as stated with the validity matrix of `zV`. No parameter set here changes the value, the validity state, or the release of an admitted output.

**Unverified statements.** (UNV-1) “The notebook” denotes the candidate reference implementation of the procedures of Part II; its name, path, and version are not recorded in the document set. Every statement that describes its behaviour (the percentile correction, the gain warning, the clipping and headroom definitions, the flag set, and the I/Q helper) specifies what it shall do and is not a verified description until the notebook source and version are supplied. (UNV-2) The following external facts are stated without a check against their published text: the tolerances of 47 CFR §73.1545(b), the attribution of the 400 kHz bandwidth and the MPX reference to ITU-R BS.412, and the MAX2837 datasheet figures behind the dynamic-range and SFDR values.

#### Regulatory evidence and future research interface

The candidate regulatory coverage/disposition matrix maintained in `00_sdr_sensor_design` includes possible transmitter-noise, PRA, audio/modulation, bandwidth, unwanted-emission and coverage-assessment obligations not implemented by the two admitted screening outputs. This repository may retain candidate methods, reference configurations and feasibility evidence for them, but no such work becomes a current measurand, threshold, validity gate, or compliance decision merely by appearing here. The effective Colombian source versions, amendments, applicability findings and scope dispositions are owned by the RSL and Ctx 00 review record; this document does not maintain an alternate authoritative source inventory. The R0-REG-01 separation of regulatory coverage and admitted outputs was ACCEPTED on 23 November 2026; candidate proposals retain their non-binding status until a controlled scope and requirements decision admits them.

