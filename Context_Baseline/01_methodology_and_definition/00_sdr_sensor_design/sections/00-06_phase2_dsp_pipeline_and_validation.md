<!-- CONTEXT-SECTION (cabecera de navegación añadida en la reorganización; no es contenido del documento)
documento: 00_sdr_sensor_design — Project Design Document
documento_madre: ../00_sdr_sensor_design.md
seccion: 6 de 11  |  anterior: 00-05_phase1_sensor_build.md  |  siguiente: 00-07_phase3-4_database_and_dashboard.md
origen: "00_sdr_sensor_design(1).md", líneas 463-618 (corte literal, sin cambios)
autoridad: AUTORITATIVO (dueño): definiciones de las salidas admitidas P_c y s_c, plan de captura, estimadores, detector de ocupación, modelo de calibración, regla de liberación y Regulatory Source List.
reglas: ver Context_Baseline/CONTEXT_INDEX.md (precedencia §6, modificación §7)
-->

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
 o_c = \mathbb{1}\{E_c > k\,\hat\sigma_j\}.
$$

$\sigma_{\min}$ is the larger of the theoretical spread of $Z_c$ for noise alone, $\sigma_{\text{th}}\approx(10/\ln 10)/\sqrt{N_{\text{ind}}M}$ dB with $N_{\text{ind}}$ the bandwidth $B_c$ divided by the equivalent noise bandwidth of the window and $M$ the number of independent frames averaged, and the spread of $Z_c$ measured on a terminated input at the configured $N_{FFT}$ and $M$ by the estimator $1.4826\,\mathrm{MAD}$ used for $\hat\sigma_j$ (item DI-03). The measured value includes the finite averaging of the template $S_j(k)$, which $\sigma_{\text{th}}$ omits, and until DI-03 closes $\sigma_{\min}$ is $\sigma_{\text{th}}$, a lenient bound. It prevents a degenerate MAD from producing false alarms. If $|\mathcal{V}_j|<V_{\min}$, the capture raises `VACANT_SET_INSUFFICIENT` and its channels are not evaluable for occupancy. When $\mathcal{V}_j$ is empty, $Z_{n,j}$ and $P_{nf,c}$ are undefined. The detector runs on capture $j$ only if at least one channel assigned to it has $v^{(0)}_c=1$; for any other capture neither `VACANT_SET_INSUFFICIENT` nor `IMAGE_SUSPECT` is evaluated, and its channels take their states from the first-pass flags of the matrix. A site supports $s_c$ from this detector only if every capture has at least $V_{\min}$ channels absent from the assignment reference; this is checked at site selection (Phase 5) and recorded, because at a site where nearly all channels are assigned every channel would be not evaluable and $s_c$ would be Uncertain throughout.

With $\lambda_j = 10^{Z_{n,j}/10}/B_c$, the calibrated noise level and the absolute detection threshold of channel $c$ are

$$
P_{nf,c}\,[\mathrm{dBm}] = 10\log_{10}\!\Bigl(\lambda_j\sum_{k\in\mathcal{K}_c} S_j(k)\,10^{C_{\text{cal}}(f_k,g)/10}\,\Delta f\Bigr),
 \qquad
 \gamma_c\,[\mathrm{dBm}] = P_{nf,c} + k\,\hat\sigma_j.
$$

The decision $o_c$ depends only on ratios to the capture floor and is therefore independent of the amplitude calibration; $P_{nf,c}$ and $\gamma_c$ are calibrated and enter the release rule. $k$ is fixed on the tuning set of the Phase 2 validation (Detector performance), with an initial range of 3–4. Whether this detector meets OCC-001 at 0 dB SNR depends on the residual spread $\hat\sigma_j$ after normalization and on $k$; that evidence belongs to the Ctx 02 feasibility basis. $V_{\min}$ (proposed: 10 channels per capture), $\sigma_{\min}$, and the selected $k$ are items DI-03 to DI-05 of the deferred-item register of Section 1.9. The detector decision $o_c$ is a supporting quantity; the released occupancy output is the channel state $s_c$ defined below.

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

Because $\gamma_c = P_{nf,c}+k\hat\sigma_j$ (Occupancy detection), the threshold condition $\gamma_c \le P_{\text{req},c}$ is equivalent to $k\hat\sigma_j \le M_c$.

$P_{\text{req},c}$ is a site-configuration parameter admitted through the Requirements Baseline and recorded with the site configuration. Its value is not defined by this document and is item DI-07 of the deferred-item register. If $P_{\text{req},c}$ is derived from a field-strength value, the conversion is configuration data and does not admit field strength as a measurand.

The 10 dB margin is selected within the 8 dB–12 dB noise-margin range defined by ANE in the *Manual de Gestión Nacional del Espectro Radioeléctrico, Título V—Monitoreo del Espectro Radioeléctrico*, Sec. 3.3.3.4.5, *Configuración del umbral* \[12\] (RSL-9), for threshold configuration when the local noise level is known. That section also identifies FM/BC 88 MHz–108 MHz as requiring band-specific background-noise treatment. ANE applies the margin to configure a detection threshold; this project applies the same margin as a sensitivity condition for releasing the Free state. The value is therefore a project selection supported by analogy with the ANE range, not a unique ANE-prescribed FM regulatory limit. It remains subject to FM-specific validation and controlled revision, and it does not replace the adaptive occupancy-detection threshold $\gamma_c$. It is also distinct from the per-bin margin $\Delta_{\text{det}}$, which serves only noise-reference protection. This paragraph is the single statement of the ANE basis for OCC-002; supporting documents reference it rather than paraphrasing the ANE source.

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
The atomic OCC-001 validation observation is one annotated channel–scan pair, evaluated on the detector decision $o_c$; OCC-002 release behaviour is verified separately (Section 1.9). Use all annotated observations in the declared validation set; do not select or discard observations after detector outcomes are known.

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

*Observation diversity.* Consecutive scans of one channel are strongly correlated and shall not be treated as independent evidence. Each denominator shall: (i) contain at least 20 observations, the minimum count that resolves empirical rates in 5-percentage-point increments; (ii) draw on at least 10 distinct channels, with no single channel contributing more than 20% of the denominator; and (iii) separate observations of the same channel by at least a declared decorrelation interval $\tau_{\text{dec}}$. The values in (ii) and $\tau_{\text{dec}}$ are proposed defaults pending admission into the Requirements Baseline and are item DI-06 of the register of Section 1.9.

*Tuning and acceptance sets.* The declared validation observations are divided into a tuning set and an acceptance set before any detector outcome is known; the two sets share no channel–scan pair and no scan, and each satisfies the diversity constraints above. $k$ and $\Delta_{\text{det}}$ are fixed on the tuning set, and their values, the set identifier, and the date are recorded before the first acceptance observation is acquired. OCC-001 is computed on the acceptance set only. A change of $k$, $\Delta_{\text{det}}$ or $\sigma_{\min}$ after the acceptance set has been acquired voids that set, and a new acceptance set is acquired. $P_d$ and $P_{fa}$ are never reported from the tuning set.

*Acceptance statistic.* Record $TP$, $FN$, $FP$, $TN$, the two denominator counts, the number of distinct channels per denominator, and the acquisition configuration used for evaluation, together with the two-sided 95% Clopper–Pearson interval for $P_d$ and $P_{fa}$. OCC-001 is verified only when the point estimates satisfy $P_d \ge 95\%$ and $P_{fa} \le 5\%$ under this procedure. The reported interval states how strongly the evidence bounds the target; at 20 observations, 19 detections give a lower bound of approximately 75%. Acceptance on a confidence bound rather than a point estimate would be a Requirements Baseline change. The released state $s_c$ of each annotated observation shall also be recorded, so that the Uncertain fraction per ground-truth class is reported.

Power accuracy and channel-mapping integrity 
- Channel mapping (MAP-001): in the deployment configuration, apply a continuous-wave tone from a source whose frequency is traceable with expanded uncertainty $U_{\text{ref}}\le1\,\mathrm{kHz}$ at the centre frequencies of at least five channels, including the lowest and the highest channel of FRQ-001 and at least one channel assigned to each capture, at a level that gives $\text{SNR}\ge20\,\mathrm{dB}$ without clipping. For each tone the mapping error $\varepsilon_f$ is the frequency of the PSD peak, by three-point parabolic interpolation, minus the source frequency. MAP-001 is satisfied when $|\varepsilon_f|+U_{\text{ref}}\le5\,\mathrm{kHz}$ for every tone. The tone count, $U_{\text{ref}}$, and the SNR are proposals (DI-13). This is an acquisition-integrity criterion, not a current carrier-frequency measurand.

- Power: for each of at least 10 distinct channels, compute $\Delta_c = P_c - P_{c,\text{T3}}$ against the qualified T3 reference, per Section [sec:cal], and the expanded uncertainty $U_{\Delta,c}$ of that comparison, with its coverage factor stated. PWR-001 is satisfied only when every compared channel meets $|\Delta_c| \le 3\,\mathrm{dB} - U_{\Delta,c}$. A channel with $|\Delta_c| > 3\,\mathrm{dB} + U_{\Delta,c}$ fails PWR-001; a channel between these limits is inconclusive, and PWR-001 shall not be declared satisfied while any compared channel is inconclusive. The validation record shall identify the T3 reference and its applicable uncertainty. When PWR-001 is satisfied, $U_{\text{cal}}$ of the output package is the largest $|\Delta_c|+U_{\Delta,c}$ over the compared channels; until then the 3 dB target stands in for it. The $\pm3\,\mathrm{dB}$ target is provisional and is item DI-08 of the deferred-item register of Section 1.9.

Plausibility check via link budget. 
For station T2, expected received power:

$$
P_r = P_{\text{rad}} - \text{FSPL}(d,f) - L_{\text{clutter}},
 \qquad
 \text{FSPL}\,[\mathrm{dB}] = 20\log_{10}(d_{\text{km}}) + 20\log_{10}(f_{\mathrm{MHz}}) + 32.44.
$$

where $P_{\text{rad}}$ is the published radiated-power value normalized to one declared ERP/EIRP reference basis for all comparisons. Agreement within $\pm 10\,\mathrm{dB}$ (allowing clutter uncertainty) screens the calibration chain for gross errors such as a wrong gain state, a missing correction, or a unit error. It is a plausibility diagnostic and does not verify PWR-001.

