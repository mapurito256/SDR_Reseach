<!-- CONTEXT-SECTION (cabecera de navegación añadida en la reorganización; no es contenido del documento)
documento: zX — Technical architecture and design
documento_madre: ../zX_technical_architecture_and_design.md
seccion: 4 de 19  |  anterior: zX-02a_part2_candidate_functions_and_estimation_pipeline.md  |  siguiente: zX-02c_part2_validation_and_performance.md
origen: "Technical architecture and design.md", líneas 762-845 (corte literal, sin cambios)
autoridad: NO VINCULANTE: guía de apoyo, procedimientos candidatos, propuestas de aseguramiento futuro y reformulaciones de 00 ("binds nothing").
reglas: ver Context_Baseline/CONTEXT_INDEX.md (precedencia §6, modificación §7)
-->

## Reference-Implementation Parameters and Acceptance Specification

The reference implementation shall distinguish:

1.  externally imposed requirements;

2.  platform constraints;

3.  validated criteria;

4.  implementation defaults;

5.  diagnostic thresholds.

Every parameter shall belong to exactly one authority class. Implementation status is orthogonal to authority class; `UNIMPLEMENTED` shall not be used as an authority class.

- **`EXTERNAL_REQUIREMENT`:** Imposed by an identified external regulatory or measurement source.

- **`PLATFORM_CONSTRAINT`:** Determined by hardware, firmware, driver, or device interface.

- **`VALIDATED_CRITERION`:** Established through documented validation and used in measurement-validity logic.

- **`REFERENCE_DEFAULT`:** Nominal setting for the reference implementation.

- **`DIAGNOSTIC_THRESHOLD`:** Used for warnings, ranking, or diagnostic interpretation.

- **Implementation status `UNIMPLEMENTED`:** Tracked separately from authority class when a mechanism is represented in the design or interface but is not active as a validated measurement mechanism. This status may accompany any applicable authority class.

Each controlled parameter shall identify:

$$
\boxed{
        \text{identifier}
        +
        \text{value}
        +
        \text{units}
        +
        \text{authority class}
        +
        \text{range}
        +
        \text{source/validation}
        +
        \text{version}
    }
$$

Reference parameters may include:

- offset-tuning rule;

- DC separation;

- receiver gain limits;

- warm-up duration;

- FFT lengths;

- averaging counts;

- spectral-window selection;

- baseline percentile;

- baseline smoothing;

- detection margin;

- region-width limits;

- prominence threshold;

- mirror-test tolerance;

- candidate-ranking weights;

- interpolation-validity thresholds;

- repeatability warning limits;

- diagnostic confidence parameters.

