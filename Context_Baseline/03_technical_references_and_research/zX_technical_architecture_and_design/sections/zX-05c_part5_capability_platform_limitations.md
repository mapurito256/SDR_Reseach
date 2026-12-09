<!-- CONTEXT-SECTION (cabecera de navegación añadida en la reorganización; no es contenido del documento)
documento: zX — Technical architecture and design
documento_madre: ../zX_technical_architecture_and_design.md
seccion: 17 de 19  |  anterior: zX-05b_part5_array_level_coordination.md  |  siguiente: zX-05d_part5_uncertainty_budget_and_reporting.md
origen: "Technical architecture and design.md", líneas 3429-3650 (corte literal, sin cambios)
autoridad: NO VINCULANTE: guía de apoyo, procedimientos candidatos, propuestas de aseguramiento futuro y reformulaciones de 00 ("binds nothing").
reglas: ver Context_Baseline/CONTEXT_INDEX.md (precedencia §6, modificación §7)
-->

# Screening Measurement Guidance and Optional Future Compliance-Grade Framework

## Measurement Capability, Platform Limitations, and Suitability

The HackRF One was selected for large-scale deployment on the basis of cost and reconfigurability. Its use as a primary sensor node entails a trade-off between cost-efficiency and metrological rigour that must be explicitly characterised before measurements are used for screening or technical support to compliance assessment.

Regulatory emission masks for FM broadcast require out-of-band attenuation of several tens of dB; 70 dB is used in this document as an illustrative figure, with no instrument or clause cited for it, whereas the HackRF One’s 8-bit ADC offers a theoretical dynamic range of only $\approx$ 48 dB ($6.02 \times 8$ dB). In regulatory monitoring, the Effective Number of Bits (ENOB) is more critical than nominal bit depth: thermal noise, non-linearity, and input-power-dependent compression typically reduce practical resolution to $\approx$ 7 bits ($\approx$ 42 dB), with further degradation at the band edges of the 20 MHz observation window. This limitation renders ACLR measurements and any measurand dependent on high dynamic range unreliable without external filtering and strict gain-staging.

To maintain metrological integrity, gain staging shall be validated against clipping and linearity for the intended signal environment. A 6 dB headroom target may be used as a reference implementation, but it is not a universal current-baseline threshold. For the current occupancy and calibrated received-power baseline, acquisitions use a declared fixed receiver-gain configuration, with gain settings and amplifier state recorded in the acquisition record. Measurement validity still depends on measured clipping and other acquisition-integrity indicators; fixed gain alone is not evidence of a valid acquisition. AGC is retained only as a candidate alternative mode and is not part of the current Requirements Baseline unless separately validated and explicitly admitted.

If AGC is later admitted, its state shall be recorded and timestamped for every sample block; absence of this metadata shall trigger `AGC_STATE_MISSING` and shall preclude calibrated received-power reporting for the affected acquisition.

The hardware’s wideband nature introduces three DSP-level pathologies that affect different parts of the compliance measurand set:

- **DC spectral artifact.** The LO leakage produces a narrowband spike at DC in the baseband spectrum. Offset tuning (setting $f_\mathrm{LO} = f_\mathrm{target} + f_\mathrm{off}$, $f_\mathrm{off} = f_s/4$) displaces the spike away from the measurement band and is the required mitigation for the single-target carrier-frequency pipeline. For the wideband captures that produce the admitted outputs, the DC artefact is controlled by the capture-plan rules of `00_sdr_sensor_design` (DC guard and serving capture). This increases acquisition complexity: precise mapping between the LO frequency, applied offset, and true RF frequency must be maintained and recorded in metadata.

- **I/Q imbalance.** Amplitude imbalance $g$ and phase error $\varphi$ between the I and Q channels produce a mirror image of the desired signal at $-f_\mathrm{offset}$ in the baseband spectrum. The correction applied in the preprocessing stage (a $2{\times}2$ widely-linear matrix with scalar $g$ and $\varphi$) is frequency-independent. Across the 20 MHz observation bandwidth, the HackRF One’s imbalance parameters are frequency-dependent; the scalar correction leaves a residual imbalance at frequencies remote from the calibration tone. Nodes operating with channel targets more than approximately 5 MHz from the calibration tone frequency **shall** re-estimate $g$ and $\varphi$ at a tone within 500 kHz of the target channel, or shall bound the residual mirror power by measurement and record it as an uncertainty contributor. The corrected mirror power **shall** remain below $-$40 dBc after correction. Compliance- purpose occupied-bandwidth estimation shall require an explicit `VERIFIED_PASS` residual status at the target-channel frequency. Results exceeding the threshold shall trigger `IQ_RESIDUAL`; results for which the residual cannot be demonstrated shall trigger `IQ_RESIDUAL_UNVERIFIED`. Either condition shall invalidate occupied-bandwidth compliance estimation. For the admitted outputs in wideband captures, image contamination is controlled by the image-rejection characterization and the `IMAGE_SUSPECT` rule of `00_sdr_sensor_design`.

- **Frequency-dependent noise floor.** The receive chain exhibits a non-flat noise and gain profile across the observation bandwidth. For current occupancy screening, sufficient relative receiver-response and local noise-floor characterization is required to demonstrate that frequency-dependent response does not invalidate the detection rule. The Tier 2/Tier 3 labels used elsewhere in this document are optional organizational terminology rather than current baseline requirements. The detection margin $\Delta_\mathrm{det}$ shall be established by the validated occupancy procedure from the locally verified noise floor. A provisional default may be used only during commissioning and shall not be treated as a validated screening threshold until site verification is complete.

Local-oscillator phase noise and the nominal $\pm$ 20 ppm crystal reference accuracy constrain frequency stability. Carrier-frequency error is not a current required measurement output, so a GPSDO is not a system-level requirement for the present occupancy/power baseline. If carrier-frequency error is later admitted and its required accuracy/stability cannot be demonstrated with the baseline reference and verification method, an external GPSDO or equivalent disciplined reference may then become a measurand-specific requirement. The stricter GPSDO-based classification logic retained elsewhere therefore applies only to that candidate/future measurement objective.

The Stage 4 harmonic-rejection test is retained as a validity gate for broader or future measurement objectives that explicitly depend on that test. It does not suppress the two current occupancy/power screening outputs; the flag is informational on them (`zV`). Where the test is applicable but not yet implemented and validated, affected candidate outputs shall carry the `HARMONIC_UNVERIFIED` flag. Sites may be assessed for intermodulation risk by examining the wideband PSD for candidate energy at harmonic offsets from strong in-band carriers; such an assessment is supporting evidence and does not substitute for an applicable validated test.

The class-based suppression rule associated with Table 2 belongs only to the optional future measurand-classification framework. It shall not suppress the two current outputs merely because a broader candidate measurand is unsupported. For the present occupancy/power baseline, measurement release is governed by the Admitted-Output Validity Matrix of `zV`.

- **Stage 6 — Confidence Scoring and Result Assembly.** The notebook computes a composite confidence scalar

$$
C\in[0,1]
$$

from six normalized sub-scores:

$$
C
      =
      0.25\,c_{\mathrm{agree}}
      +
      0.25\,c_{\mathrm{block}}
      +
      0.15\,c_{\mathrm{geom}}
      +
      0.15\,c_{\mathrm{region}}
      +
      0.10\,c_{\mathrm{margin}}
      +
      0.10\,c_{\mathrm{cal}}.
$$

The six sub-scores are defined exactly as follows.

  - **Agreement score $c_{\mathrm{agree}}$.** The notebook computes the method spread as the range of the finite values among

$$
\hat{f}_{\mathrm{peak}},\quad
            \hat{f}_{\mathrm{cent}},\quad
            \hat{f}_{\mathrm{edge}},
$$

and then sets

$$
c_{\mathrm{agree}}
            =
            \exp\!\left(
            -\left(
            \frac{\Delta f_{\mathrm{spread}}}{1500\,\text{Hz}}
            \right)^2
            \right).
$$

- **Block-repeatability score $c_{\mathrm{block}}$.** Using the Stage 5 block-repeatability standard deviation,

$$
c_{\mathrm{block}}
            =
            \exp\!\left(
            -\left(
            \frac{\sigma_{\mathrm{block}}}{500\,\text{Hz}}
            \right)^2
            \right).
$$

- **Peak-geometry score $c_{\mathrm{geom}}$.** This score combines the local parabolic-peak prominence and the absolute sub-bin offset:

$$
c_{\mathrm{geom}}
            =
            \operatorname{clip}\!\left(
            \frac{\Pi_{\mathrm{local}}}{2\,\text{dB}},\,0,\,1
            \right)
            \cdot
            \exp\!\left(
            -\left(
            \frac{|\delta|}{0.7}
            \right)^4
            \right).
$$

- **Region-definition score $c_{\mathrm{region}}$.** The score starts at $1$ and is multiplied by $0.7$ for each missing edge, multiplied by another $0.7$ if the threshold-region width $W_{\mathrm{region}}$ lies outside the notebook ideal interval

$$
[80\,\text{kHz},\,250\,\text{kHz}],
$$

and finally multiplied by the asymmetry penalty

$$
\exp\!\left(
            -\left(
            \frac{|\,\hat{f}_{\mathrm{edge}}-\hat{f}_{\mathrm{cent}}\,|}
            {5000\,\text{Hz}}
            \right)^2
            \right).
$$

- **Baseline-margin score $c_{\mathrm{margin}}$.** The Stage 5 peak-above-baseline margin is mapped as

$$
c_{\mathrm{margin}}
            =
            \operatorname{clip}\!\left(
            \frac{\Pi_{\mathrm{baseline}} - 6\,\text{dB}}{10\,\text{dB}},
            0,1
            \right).
$$

- **Calibration score $c_{\mathrm{cal}}$.** The calibration-quality term is

$$
c_{\mathrm{cal}}
            =
            \exp\!\left(
            -\left(
            \frac{u_{\mathrm{cal}}}{1000\,\text{Hz}}
            \right)^2
            \right).
$$

The Stage 6 quality-flag word is assembled from the carrier estimate, the preprocessing result, and the acquisition result. The notebook may set:

  - `DC_PROXIMITY`,

  - `IQ_RESIDUAL`,

  - `IQ_RESIDUAL_UNVERIFIED`,

  - `LOW_SNR` when the peak-referenced $\mathrm{SNR}_{\mathrm{peak}}<10$ dB (diagnostic; not a release criterion),

  - `GAIN_SATURATION` when raw-sample clipping was detected (alias of the canonical `ADC_CLIP`),

  - `HEADROOM_LOW` when $H_{\mathrm{ADC}}<6$ dB,

  - `BLOCK_REPEATABILITY`,

  - `METHOD_DISAGREEMENT`,

  - `FALLBACK_ESTIMATOR_USED`,

  - `AGC_STATE_MISSING`,

  - `HARMONIC_UNVERIFIED`,

  - `UNCALIBRATED_REFERENCE`.

  A reference is treated as uncalibrated when the reference-source field is empty or one of {`uncalibrated`, `unknown`, `none`}, or when the calibration-state identifier is empty or one of {`default`, `unknown`, `none`}.

  When more than one flag is set on the same measurement record, the record shall log all set flags. For the admitted outputs the primary reported reason is selected by the rule of the Admitted-Output Validity Matrix of `zV` (the first active flag, in table order, of the class that fixed the state), and suppression follows that matrix. For other measurands the reason field shall list the independently suppressive flags in the order `GAIN_SATURATION`, `HEADROOM_LOW`, `AGC_STATE_MISSING`, `LOW_SNR`; this ordering selects the primary reported reason and does not by itself make a diagnostic flag a suppression criterion. In particular, the notebook $6$ dB headroom diagnostic shall not become a universal current-baseline rejection threshold solely by appearing in this flag list. For current FM occupancy release, `LOW_SNR` is informational only. Release of the Free state is governed by OCC-002 as defined in `00_sdr_sensor_design`: Free requires a valid observation with no detection, a release margin $M_c=P_{\mathrm{req},c}-P_{nf,c}\ge 10$ dB computed from the channel-integrated noise level, and a detection threshold not above $P_{\mathrm{req},c}$. That document holds the single statement of the ANE basis for the 10 dB value; this document does not restate it. The peak-referenced $\mathrm{SNR}_{\mathrm{peak}}$ of Stage 4 is not interchangeable with the channel-integrated quantities used there.

  When `HARMONIC_UNVERIFIED` is applicable under the active measurand or site-validation procedure of a non-admitted measurand, the affected output shall be suppressed and the suppression shall be recorded with the flag and the governing deployment-site assessment. On the two current occupancy/power screening outputs the flag is informational (`zV`) and does not suppress them. Under the optional future framework, regulatory-purpose outputs whose qualification requires the harmonic test remain suppressed until that test has been implemented and validated for the site and the site assessment has been archived.

  The flag may be cleared only when the harmonic test has been implemented and validated against a synthetic intermodulation case, and the validation record has been archived under the site’s evidence retention policy. The validation record shall state the test vector, the expected outcome, and the observed outcome.

  Where AGC is admitted under the optional future framework, a measurement record carrying the `AGC_STATE_MISSING` flag shall not be used for calibrated received power reporting. The suppression shall be recorded in the measurement record together with the flag, and the underlying acquisition shall be retained as evidence under the applicable retention policy. The `AGC_STATE_MISSING` flag shall be set automatically by the acquisition stage whenever AGC is enabled and the AGC state has not been recorded and timestamped for every sample block. In the current baseline AGC is not admitted: AGC enabled raises `CONFIG_INVALID` (`zV`), and `AGC_STATE_MISSING` is informational.

  The capability-class gate in this paragraph applies only when the optional future capability-classification framework has been activated by the documented scope change required by the Authoritative Project Boundary. It shall not be a current record-finalization condition for the two admitted occupancy/power screening outputs, whose release is governed by the Admitted-Output Validity Matrix of `zV`.

  Within the optional future framework, the declared capability class of each measurand (Compliance-Grade, Conditional Compliance-Grade, Screening-Grade, or Unsupported) shall be recorded in the measurement metadata. A measurand whose runtime state is `Screening-Grade` may be retained in the measurement record as screening evidence, but it shall be suppressed from formal regulatory-purpose decision outputs and shall not produce a compliance determination. A measurand whose declared class is `Unsupported` shall be suppressed from the applicable result output and logged with the value `UNSUPPORTED` and the reason. A Conditional Compliance-Grade measurand may be propagated to the future formal-decision path only when its current MCC is registry-valid and every condition and restriction stated by that MCC for conditional use is satisfied. Suppressed measurands shall not be propagated to that formal-decision path and shall not produce a compliance determination.

  Within the optional future capability-classification framework, when a measurand is suppressed by the capability-class gate and the suppression affects an active compliance case or an open alert, the system shall generate a state-change notification to the responsible operator. The notification shall record the measurand, the node, the affected case or alert identifier, the reason for suppression, and the timestamp. Suppression without notification is not permitted for any measurand that is currently referenced by an open case or alert.

  Before a current screening result leaves Stage 6, the result assembly shall attach the uncertainty or quality evidence required by its active validated procedure together with the applicable calibration, reference-source, and validity metadata. Capability-state and MCC-linked metadata are required only when the optional future capability-classification framework is active.

  Stage 6 shall not assign the authoritative combined standard uncertainty $u_c$, effective degrees of freedom $\nu_\mathrm{eff}$, coverage factor $k$, expanded uncertainty $U$, or final uncertainty-budget status.

  The Stage 6 output is a measurement-and-evidence record. Current-project records may proceed to screening reporting and personnel review without a `COMPLETE` formal-decision `UncertaintyBudget`, subject to the uncertainty/quality characterization required by their active screening procedure. Propagation to the optional future compliance-decision layer requires the uncertainty-budget procedure in Section “Measurement Capability, Platform Limitations, and Suitability” to have produced a `COMPLETE` controlled `UncertaintyBudget` for the measurand.

  The final Stage 6 result package described below belongs to this reference carrier-frequency/support pipeline. It does not redefine the two required current-project outputs established by the Current Practical Capability Baseline. Fields associated with non-admitted measurands are candidate or supporting outputs unless later admitted through the versioned Requirements Baseline.

  - the calibrated carrier estimate and its deviation from target,

  - SNR, threshold-region width $W_{\mathrm{region}}$, 99% occupied bandwidth $B_{99}$, occupied-bandwidth boundaries $f_L,f_H$, edge bandwidth, and noise-floor-at-peak,

  - the full confidence breakdown,

  - DC and I/Q diagnostics,

  - Stage 5 estimator details and disagreement fields,

  - FFT and averaging metadata,

  - calibration metadata and reference source,

  - measured ADC headroom $H_{\mathrm{ADC}}$ and the `ADC_CLIP`/`HEADROOM_LOW` validity state,

  - the uncertainty-evidence bundle required by Section “Measurement Capability, Platform Limitations, and Suitability”,

  - the capability class, when the optional future classification framework is active, and any applicable suppression flags,

  - an observation-window duration.

  When Stage 6 is supplied with explicit Stage 3 FFT size and averaging-frame count, the observation window is computed as

$$
T_{\mathrm{obs}}
      =
      \frac{N_{\mathrm{FFT}}\,M}{f_s};
$$

otherwise it defaults to the retained acquisition length divided by the sample rate.

