<!-- CONTEXT-SECTION (cabecera de navegación añadida en la reorganización; no es contenido del documento)
documento: zX — Technical architecture and design
documento_madre: ../zX_technical_architecture_and_design.md
seccion: 18 de 19  |  anterior: zX-05c_part5_capability_platform_limitations.md  |  siguiente: zX-06_references_and_footnotes.md
origen: "Technical architecture and design.md", líneas 3651-3876 (corte literal, sin cambios)
autoridad: NO VINCULANTE: guía de apoyo, procedimientos candidatos, propuestas de aseguramiento futuro y reformulaciones de 00 ("binds nothing").
reglas: ver Context_Baseline/CONTEXT_INDEX.md (precedencia §6, modificación §7)
-->

## Uncertainty Budget and Reporting

Uncertainty evaluation, calibration traceability, evidence completeness, and re-evaluation remain screening/support guidance. The detailed Compliance-Grade budget contract, MCC dependencies, and formal-decision handoff below are optional future assurance provisions, not mandatory screening certification. Missing or unreliable uncertainty shall remain visible and shall limit screening claims appropriately. <a id="sec:uncertainty-budget"></a>

#### Uncertainty Classification

Measurement uncertainty shall be evaluated and reported in accordance with the *Guide to the Expression of Uncertainty in Measurement* (GUM, JCGM 100:2008). Every reported compliance measurand shall be accompanied by a documented, itemised uncertainty budget that identifies all contributing sources, their type, their standard uncertainty value, and the calibration tier from which they are derived. The budget shall be archived with the measurement record and shall be traceable to the calibration certificate of the node that produced the result.

Uncertainty contributions are classified as follows.

- **Type A uncertainty ($u_A$).** Evaluated by statistical analysis of repeated observations under repeatability conditions. Type A contributions include thermal noise, digitisation jitter, environmental fluctuations, and algorithmic repeatability. The standard uncertainty is the experimental standard deviation of the mean of $n$ repeated observations:

$$
\label{eq:type-a}
          u_A = \frac{s}{\sqrt{n}},
          \quad
          s = \sqrt{\frac{1}{n-1}\sum_{i=1}^{n}(x_i - \bar{x})^2}.
$$

The number of observations $n$ shall be sufficient to make the Type A contribution statistically meaningful; a minimum of $n=10$ independent estimates is recommended for compliance-grade measurands.

- **Type B uncertainty ($u_B$).** Evaluated by means other than statistical analysis, including calibration certificates, manufacturer specifications, prior measurement data, engineering judgement, and physical modelling. Type B contributions include calibration residuals, reference-standard uncertainty, gain non-linearity, frequency-response flatness, and temperature drift. The standard uncertainty for a Type B contributor with stated limits $\pm a$ and assumed distribution $p$ is:

$$
\label{eq:type-b}
          u_B =
          \begin{cases}
              a / \sqrt{3}, & \text{rectangular distribution,} \\
              a / \sqrt{6}, & \text{triangular distribution,} \\
              a / 2, & \text{normal distribution at } k=2.
          \end{cases}
$$

The assumed distribution shall be stated and justified in the uncertainty budget for each contributor.

When a finite effective number of degrees of freedom is required for coverage-factor selection, the Welch–Satterthwaite relationship shall be applied to mutually independent standard-uncertainty contributions $v_i=c_i u_i$, where $u_i$ is the standard uncertainty of the corresponding input quantity and $c_i$ is its sensitivity coefficient:

$$
\nu_\mathrm{eff}
=
\frac{u_c^4}
{\displaystyle\sum_i \frac{v_i^4}{\nu_i}},
$$

where $u_c^2=\sum_i v_i^2$ for the independent case. Contributions having $\nu_i=\infty$ contribute zero to the denominator. When material correlations are present, the covariance model defined below shall be used and the simple independent-component Welch–Satterthwaite expression shall not be applied without a documented correlation treatment.

For a Type A standard uncertainty obtained from $n$ independent observations using the sample standard deviation,

$$
\nu_i=n-1.
$$

For a Type B standard uncertainty, $\nu_i$ shall not be assigned from the assumed probability-distribution shape alone. The following rules shall apply:

1.  If the source calibration or reference record provides an applicable number of degrees of freedom, that value shall be used and its source recorded.

2.  If the evaluator assigns a documented relative uncertainty $r_i$ to the evaluated standard uncertainty itself,

$$
r_i=\frac{\Delta u_i}{u_i},
$$

then the associated degrees of freedom may be estimated as

$$
\nu_i\approx\frac{1}{2r_i^2}.
$$

The basis for $r_i$ shall be recorded in the uncertainty budget.

3.  When a Type B standard uncertainty obtained from an assumed distribution and fixed bounds is treated as exactly known for the purpose of the uncertainty model,

$$
\nu_i=\infty.
$$

4.  If neither a source value nor a defensible estimate of $\nu_i$ is available, the system shall not invent an arbitrary degrees-of-freedom value. The uncertainty budget shall instead be flagged `INCOMPLETE` until the treatment is documented.

The previous fixed fallback value $\nu_i=3$ shall not be used unless that value is explicitly supported by the source calibration record or by a documented uncertainty evaluation.

#### Combined and Expanded Uncertainty

The combined standard uncertainty $u_c$ is obtained by combining all Type A and Type B standard uncertainty components. When all contributions are mutually independent, the combination reduces to a root-sum-square:

$$
\label{eq:combined-uncertainty}
    u_c = \sqrt{\sum_{i} (c_{A,i}u_{A,i})^2 + \sum_{j} (c_{B,j}u_{B,j})^2}.
$$

When two or more Type B contributors share a common physical cause — for example, gain non-linearity and frequency-response flatness both arising from the same front-end hardware — the independence assumption is not valid. In such cases the full GUM covariance form shall be used:

$$
\label{eq:combined-uncertainty-covariance}
    u_c^2 = \sum_{i} (c_i u_i)^2
    + 2\sum_{i}\sum_{j>i} r(u_i, u_j)\,c_i c_j\,u_i\,u_j,
$$

where $c_i$ and $c_j$ are the applicable sensitivity coefficients and $r(u_i, u_j)$ is the estimated correlation coefficient between contributions $u_i$ and $u_j$. The presence and magnitude of significant correlations shall be assessed and documented in the uncertainty budget. If correlations are unknown, they shall be assumed to be zero with a documented justification; this assumption shall be flagged as a limitation in the associated compliance record.

The expanded uncertainty $U$ is obtained by multiplying the combined standard uncertainty by a coverage factor $k$:

$$
\label{eq:expanded-uncertainty}
    U = k \cdot u_c.
$$

For regulatory reporting, $k = 2$ shall be used as the default, corresponding to an approximately 95% confidence interval under a normal distribution. When a finite effective number of degrees of freedom is required, $\nu_\mathrm{eff}$ shall be evaluated using the independent-component Welch–Satterthwaite expression above, or a documented covariance-aware extension when material correlations are present. The coverage factor $k$ shall then be selected from the $t$-distribution at the 95.45% level for $\nu_\mathrm{eff}$ degrees of freedom. Where the applicable Type B contributors are treated as having $\nu_i=\infty$, their terms vanish from the Welch–Satterthwaite denominator. The value of $k$ actually used shall be recorded in every compliance report alongside $U$.

#### Authoritative Uncertainty-Budget Construction

The uncertainty-budget procedure shall consume the Stage 6 measurement-and-evidence record and construct one controlled `UncertaintyBudget` for each measurand.

The budget shall contain, at minimum:

- measurand identifier and measured value $x$;

- component identifier for every uncertainty contribution;

- standard uncertainty $u_i$ and its units;

- Type A or Type B classification;

- assumed distribution where applicable;

- sensitivity coefficient $c_i$;

- degrees of freedom $\nu_i$, including $\nu_i=\infty$ where justified;

- correlation or covariance information;

- evidence or calibration-record reference;

- combined standard uncertainty $u_c$;

- effective degrees of freedom $\nu_\mathrm{eff}$, where finite;

- coverage factor $k$;

- expanded uncertainty

$$
U=k\,u_c;
$$

- budget identifier and status.

The budget status shall be exactly one of

$$
\{
\texttt{COMPLETE},
\texttt{INCOMPLETE},
\texttt{INVALID}
\}.
$$

`INCOMPLETE` denotes missing mandatory evidence or an unresolved uncertainty treatment. `INVALID` denotes an internally inconsistent, failed, or otherwise unusable budget.

A final regulatory-purpose compliance determination shall require

$$
\texttt{budget\_status}=\texttt{COMPLETE}.
$$

If a mandatory uncertainty contribution, sensitivity coefficient, degrees-of-freedom treatment, correlation treatment, or source record is unavailable, the measurement may be retained as evidence but shall not be propagated as a final compliance determination.

The completed uncertainty budget shall be attached to the Stage 6 measurement-and-evidence record to form the decision-ready measurement record.

The value of $U$ propagated to the decision layer shall be the expanded uncertainty stored in that same controlled budget snapshot. A Stage 5 diagnostic such as $u_f$ shall not be substituted for $U$.

#### Periodic Re-Evaluation

The uncertainty budget for each deployed node and each reported measurand shall be re-evaluated whenever any of the following conditions occurs:

- A Tier 1 or Tier 2 calibration is performed or a calibration certificate is renewed;

- A hardware change is made to any component of the receive chain, including antenna, feedline, LNA, filter, or SDR unit;

- A software or firmware update affects any stage of the processing pipeline that contributes to the measurand estimate;

- Tier 2 field verification reveals a drift exceeding the defined warning limit;

- Environmental conditions at the deployment site change in a way that may affect any Type B contributor (e.g., seasonal temperature range, installation of nearby transmitters).

Re-evaluation results shall be archived with a timestamp, the triggering condition, and the revised uncertainty budget. If the revised expanded uncertainty $U$ exceeds the guard-band width for any compliance-grade measurand, the affected measurand shall be downgraded to Screening-Grade until the uncertainty is reduced to an acceptable level or the decision rule is revised under documented authority.

Table 5 provides the normative summary view for the uncertainty budget of any compliance-grade measurand. All displayed entries shall be populated for measurands classified as Compliance-Grade or Conditional Compliance-Grade. The controlled `UncertaintyBudget` record defined in this subsection is the authoritative budget artifact and shall additionally retain, for each component, the assumed distribution where applicable, degrees of freedom, correlation/covariance treatment, units, and evidence reference, together with the budget identifier and status. The absence of those fields from the compact display table does not waive the controlled-budget requirements defined above. Screening-grade measurands may report a simplified qualitative assessment, provided it is clearly marked as such.

| **Uncertainty Source**                               | **Type** | **Standard Uncertainty** | **Sensitivity Coeff.** | **Contribution to $u_c$**                                                                                                                                                                                                                                                                                         |
|:-----------------------------------------------------|:---------|:------------------------:|:----------------------:|:------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Measurement repeatability                            | A        |   $u_{\text{repeat}}$    |           1            | $u_{\text{repeat}}$                                                                                                                                                                                                                                                                                               |
| Thermal noise                                        | A        |    $u_{\text{noise}}$    |           1            | $u_{\text{noise}}$                                                                                                                                                                                                                                                                                                |
| Calibration uncertainty                              | B        |     $u_{\text{cal}}$     |           1            | $u_{\text{cal}}$                                                                                                                                                                                                                                                                                                  |
| Frequency reference drift                            | B        |     $u_{\text{ref}}$     |           1            | $u_{\text{ref}}$                                                                                                                                                                                                                                                                                                  |
| Gain quantization                                    | B        |    $u_{\text{gain}}$     |   $c_{\text{gain}}$    | $c_{\text{gain}} \cdot u_{\text{gain}}$                                                                                                                                                                                                                                                                           |
| Temperature effect                                   | B        |    $u_{\text{temp}}$     |   $c_{\text{temp}}$    | $c_{\text{temp}} \cdot u_{\text{temp}}$                                                                                                                                                                                                                                                                           |
| Algorithm resolution                                 | B        |    $u_{\text{algo}}$     |           1            | $u_{\text{algo}}$                                                                                                                                                                                                                                                                                                 |
| **Combined standard uncertainty $u_c$:**             |          |                          |                        | Eqs. [eq:combined-uncertainty]–[eq:combined-uncertainty-covariance] |
| **Effective degrees of freedom $\nu_\mathrm{eff}$:** |          |                          |                        | Welch-Satterthwaite                                                                                                                                                                                                                                                                                               |
| **Coverage factor $k$:**                             |          |                          |                        | $t$-distribution at 95.45%                                                                                                                                                                                                                                                                                        |
| **Expanded uncertainty $U$ (95.45%):**               |          |                          |                        | $k \cdot u_c$                                                                                                                                                                                                                                                                                                     |

Uncertainty Budget Template for Compliance Measurands

For each Type B contributor, the assumed probability distribution (rectangular, triangular, or normal) shall be stated and justified in the budget. The value of $k$ actually used shall be recorded alongside $U$ in every compliance report, together with $\nu_\mathrm{eff}$ when the Welch-Satterthwaite formula is applied.

#### Worked Example: Carrier-Frequency Error Uncertainty

The numeric values in this example are illustrative only. They are not defaults and shall not be adopted without node-specific characterisation. Every compliance-grade uncertainty budget shall use the values from the applicable MCC and shall cite the corresponding Tier 1 and Tier 2 calibration records.

For the carrier-frequency measurand on a GPSDO-disciplined node with $f_s = 2$ MHz and $N_{\mathrm{FFT}} = 8192$ (bin spacing $\Delta f_{\mathrm{bin}} = 244$ Hz), the following budget applies.

| **Source**                                          | **Type** |       **Value (Hz)**        |      **Contribution (Hz)**      |
|:----------------------------------------------------|:---------|:---------------------------:|:-------------------------------:|
| Block repeatability ($u_{\text{block}}$)            | A        |             500             |               500               |
| Thermal noise at SNR $>$ 20 dB ($u_{\text{noise}}$) | A        |             200             |               200               |
| Frequency reference (GPSDO) ($u_{\text{ref}}$)      | B        |             10              |               10                |
| Calibration residual ($u_{\text{cal}}$)             | B        |             100             |               100               |
| Interpolation resolution ($u_{\text{interp}}$)      | B        | $0.05 \cdot 244 \approx 12$ |               12                |
| Environmental drift ($u_{\text{drift}}$)            | B        |             50              |               50                |
| Combined standard uncertainty $u_c$:                |          |                             | $\sqrt{\sum u_i^2} \approx 550$ |
| Coverage factor $k$:                                |          |                             |                2                |
| Expanded uncertainty $U$:                           |          |                             |   $2 \cdot 550 \approx 1100$    |

The carrier-frequency error shall be reported as, for example, $\Delta f_c = +2.3$ kHz, $U = 1.1$ kHz (coverage factor $k = 2$, approximately 95% confidence level). Metadata shall include the individual uncertainty components, the calibration-state identifier, the reference source, the observation timestamp, and the processing-software version.

