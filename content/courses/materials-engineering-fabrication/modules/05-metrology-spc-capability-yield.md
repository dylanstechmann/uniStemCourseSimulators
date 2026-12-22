# Metrology, measurement systems, monitoring, capability and yield

**Status:** Original reading in partial Materials Engineering for Fabrication 0.4.0; unreviewed and formative-only. All gauges, processes, subgroups, and values are fictional and synthetic. This lesson supplies no instrument setup, acceptance-sampling plan, calibration procedure, feeds/speeds, standard-specific compliance checklist, or production disposition.

## Learning objectives

1. Derive Gauge R&R variance decomposition and observed capability inflation, distinguishing resolution, bias, repeatability, reproducibility, and repeated-reading dependence.
2. Derive Shewhart $\bar{X}$ control limits, capability indices ($C_p$, $C_{pk}$), and centering offset relations strictly under declared statistical stability and rational subgrouping boundaries.
3. Assemble traceable inspection and yield evidence while withholding capability indices for unstable or improperly pooled lots.

## 1. Measurement is a structured evidence process

Every inspection record mixes physical part geometry with measurement-system behavior. **Resolution** ($\Delta_{\text{res}}$) is the smallest displayed or detectable increment under a stated convention; it is never accuracy. **Bias** is systematic offset between observed measurement mean and a traceable reference artifact under defined environmental conditions. **Repeatability** (equipment variation, $\sigma_{\text{EV}}$) captures spread when the same appraiser measures the same part repeatedly under fixed conditions; **reproducibility** (appraiser or setup variation, $\sigma_{\text{AV}}$) captures shift across operators, fixtures, or environmental setups.

A preliminary **tolerance-to-resolution ratio** screens display adequacy:

$$R_{\text{res}} = \frac{\text{USL} - \text{LSL}}{\Delta_{\text{res}}}.$$

Conventional metrology screening expects $R_{\text{res}} \ge 10$, yet even $R_{\text{res}} = 20$ proves nothing about bias, clamping deflection, thermal drift, or repeatability. Crucially, **repeated readings on one part never create independent parts**: ten caliper readings on part `P01` probe $\sigma_{\text{EV}}$ alone and remain $N_{\text{part}} = 1$. Every record must preserve part ID, lot ID, drawing revision, gauge ID, calibration status, reading sequence, and subgroup membership.

## 2. First-principles derivations: Gauge R&R, Shewhart limits, and capability

### A. Gauge R&R variance decomposition and observed capability attenuation

Model a single observed measurement $Y_{ijk}$ of part $i$ by operator $j$ on replicate $k$ as an additive sum of true part value $P_i$, operator/setup bias $O_j$, and random equipment error $E_{ijk}$ (assuming zero part-by-operator interaction in this baseline crossed model):

$$Y_{ijk} = \mu + P_i + O_j + E_{ijk}.$$

Under declared statistical independence among true part variation ($\sigma_{\text{part}}^2$), appraiser reproducibility ($\sigma_{\text{AV}}^2$), and repeatability ($\sigma_{\text{EV}}^2$), variances add strictly in quadrature:

$$\sigma_{\text{GRR}}^2 = \sigma_{\text{EV}}^2 + \sigma_{\text{AV}}^2, \qquad \sigma_{\text{obs}}^2 = \sigma_{\text{part}}^2 + \sigma_{\text{GRR}}^2.$$

This gives two standard metrology adequacy diagnostics: percentage of tolerance consumed by measurement noise and the **number of distinct categories** ($\text{ndc}$) resolvable across part spread:

$$\%\text{GRR}_{\text{tol}} = \frac{6\,\sigma_{\text{GRR}}}{\text{USL} - \text{LSL}} \times 100\%, \qquad \text{ndc} = \left\lfloor \sqrt{2}\,\frac{\sigma_{\text{part}}}{\sigma_{\text{GRR}}} \right\rfloor \approx \left\lfloor 1.41\,\frac{\sigma_{\text{part}}}{\sigma_{\text{GRR}}} \right\rfloor.$$

Now examine how measurement noise directly degrades observed process capability $C_{p,\text{obs}} = (\text{USL} - \text{LSL}) / (6\,\sigma_{\text{obs}})$ relative to true part capability $C_{p,\text{true}} = (\text{USL} - \text{LSL}) / (6\,\sigma_{\text{part}})$:

$$C_{p,\text{obs}} = \frac{\text{USL} - \text{LSL}}{6\sqrt{\sigma_{\text{part}}^2 + \sigma_{\text{GRR}}^2}} = \frac{C_{p,\text{true}}}{\sqrt{1 + \left(\sigma_{\text{GRR}} / \sigma_{\text{part}}\right)^2}}.$$

Because $\sigma_{\text{GRR}} > 0$, observed capability is *strictly smaller* than true part capability. Ignoring Gauge R&R by substituting $\sigma_{\text{part}}$ for $\sigma_{\text{obs}}$ overstates what inspection can demonstrate, while using an excessively noisy gauge ($\sigma_{\text{GRR}} / \sigma_{\text{part}} \gtrsim 0.5$) triggers both false scrap rejections of good parts and false escapes of out-of-spec parts near tolerance boundaries.

### B. Rational subgrouping and Shewhart $\bar{X}$ control limits

**Rational subgrouping** groups observations taken close enough in time, machine, cavity, and lot that within-subgroup standard deviation $\sigma_w$ captures inherent short-term common-cause variation, while between-subgroup comparisons expose shifts, tool wear, or lot changes. For independent observations of subgroup size $n$ drawn from an in-control process with mean $\mu$ and within-subgroup standard deviation $\sigma_w$, the sample mean $\bar{X} = \frac{1}{n}\sum_{r=1}^n X_r$ has variance $\operatorname{Var}(\bar{X}) = \sigma_w^2 / n$, giving standard error $\sigma_{\bar{X}} = \sigma_w / \sqrt{n}$. Placing $3\sigma_{\bar{X}}$ action limits around the grand centerline $\bar{\bar{X}}$ yields the Shewhart control bounds:

$$\text{UCL}_{\bar{X}} = \bar{\bar{X}} + \frac{3\,\sigma_w}{\sqrt{n}}, \qquad \text{LCL}_{\bar{X}} = \bar{\bar{X}} - \frac{3\,\sigma_w}{\sqrt{n}}.$$

Control limits derive purely from *process behavior* ($\sigma_w, n$); specification limits ($\text{LSL}, \text{USL}$) derive purely from *functional requirements*. Substituting specification limits onto a control chart is a fundamental SPC error: an in-control process can produce nonconforming parts if $\sigma_w$ is too large, and an out-of-control shift can temporarily lie inside wide specifications while signaling an assignable failure mechanism.

### C. Capability indices ($C_p$, $C_{pk}$), centering offset, and observed yield

Only after control charts confirm statistical stability and appropriate pooling within a single rational population may short-term capability indices be evaluated:

$$C_p = \frac{\text{USL} - \text{LSL}}{6\,\sigma_w}, \qquad C_{pk} = \min\!\left(\frac{\text{USL} - \mu}{3\,\sigma_w},\;\frac{\mu - \text{LSL}}{3\,\sigma_w}\right).$$

Defining the specification midpoint $M = \frac{\text{USL} + \text{LSL}}{2}$, half-width $T = \frac{\text{USL} - \text{LSL}}{2}$, and normalized off-center fraction $k = \frac{|\mu - M|}{T} \in [0, \infty)$ connects $C_{pk}$ and $C_p$ through the exact algebraic identity:

$$C_{pk} = C_p\,(1 - k).$$

Whenever $\mu = M$, $k = 0$ and $C_{pk} = C_p$. As the mean drifts halfway to a specification edge ($k = 0.5$), $C_{pk}$ drops to half of $C_p$ even though spread $\sigma_w$ has not changed. Separately, observed accepted lot yield under an explicit inspection rule is:

$$Y_{\text{obs}} = \frac{N_{\text{accepted}}}{N_{\text{inspected}}} \times 100\%,$$

where unknown or missing outcomes remain explicitly open rather than silently counted as accepted.

## 3. Quantitative metrology and SPC regime comparison

| Metrology / SPC Regime | Quantitative Criterion | Governing Relationship | Valid Engineering Interpretation |
| --- | --- | --- | --- |
| Adequate metrology system | $\%\text{GRR}_{\text{tol}} < 10\%$, $\text{ndc} \ge 5$, $R_{\text{res}} \ge 10$ | $\sigma_{\text{obs}} \approx \sigma_{\text{part}}$ | Measurement noise minimally distorts $C_p$ |
| Marginal metrology system | $10\% \le \%\text{GRR}_{\text{tol}} \le 30\%$ | $C_{p,\text{obs}} = C_{p,\text{true}}/\sqrt{1 + (\sigma_{\text{GRR}}/\sigma_{\text{part}})^2}$ | Risk-dependent; requires guardbanding & review |
| Inadequate metrology system | $\%\text{GRR}_{\text{tol}} > 30\%$ or $\text{ndc} < 5$ | Gauge noise masks part variation | Hold capability claims; upgrade method first |
| Stable, centered process | In control, $k \approx 0$ | $C_{pk} \approx C_p$ | Both tails symmetric under verified normality |
| Stable, off-center process | In control, $k > 0$ | $C_{pk} = C_p(1 - k) < C_p$ | Mean centering dominates one-sided defect risk |
| Special-cause / multi-lot pool | Out-of-control signal or mixed lots | $C_p, C_{pk}$ **withheld** | Investigate assignable cause; never average over shift |

## 4. Worked synthetic examples

1. **Resolution screening, $C_p$, and $C_{pk}$:** For tolerance band $0.20\text{ mm}$ and resolution $0.01\text{ mm}$, $R_{\text{res}} = 0.20 / 0.01 = 20$. For a declared stable model with $\text{LSL} = 9.8\text{ mm}$, $\text{USL} = 10.2\text{ mm}$, and $\sigma_w = 0.05\text{ mm}$, $C_p = (10.2 - 9.8) / (6 \times 0.05) = 1.3333$. If mean shifts to $\mu = 10.1\text{ mm}$ with $\sigma_w = 0.04\text{ mm}$, $M = 10.0\text{ mm}$, $T = 0.20\text{ mm}$, $k = 0.10 / 0.20 = 0.50$, and $C_{pk} = \min[(10.2 - 10.1)/(3 \times 0.04),\;(10.1 - 9.8)/(3 \times 0.04)] = \min(0.8333,\;2.5000) = 0.8333 = C_p(1 - 0.50)$.
2. **Observed capability attenuation under Gauge R&R:** Suppose a declared stable process has $\sigma_{\text{part}} = 0.04\text{ mm}$, specification width $\text{USL} - \text{LSL} = 0.45\text{ mm}$, $\sigma_{\text{EV}} = 0.018\text{ mm}$, and $\sigma_{\text{AV}} = 0.024\text{ mm}$ (all independent). Then:
   $$\sigma_{\text{GRR}} = \sqrt{0.018^2 + 0.024^2} = 0.03\text{ mm}, \qquad \sigma_{\text{obs}} = \sqrt{0.04^2 + 0.03^2} = 0.05\text{ mm},$$
   giving $C_{p,\text{obs}} = 0.45 / (6 \times 0.05) = 1.50$, noticeably below the true part capability $C_{p,\text{true}} = 0.45 / (6 \times 0.04) = 1.875$.

## 5. Fabrication failure modes and model-boundary limits

1. **Computing $C_p / C_{pk}$ on unstable or multi-lot records:** Pooling shifted lots inflates apparent $\sigma$ and destroys the stationary probability link between $C_{pk}$ and nonconforming fraction; unstable lots (like `L04` in Lesson 7) must withhold capability entirely.
2. **Non-normal and bounded distributions:** Geometric callouts such as flatness, concentricity, and true position are strictly non-negative and right-skewed; Gaussian $C_{pk}$-to-ppm tables fail systematically on skewed features.
3. **Pseudo-replication from repeat gauge readings:** Treating repeated measurements of the same artifact as independent parts artificially shrinks $\sigma_w$ and inflates $C_{pk}$ while hiding true lot variation.
4. **Traceability boundary:** A numerical $C_{pk}$ without unbroken drawing/BOM revision, calibrated MSA, lot identity, and named authorized human release grants zero production authorization.

## 6. Scope and sources

The [MIT 2.830J Control of Manufacturing Processes Spring 2008 calendar](https://ocw.mit.edu/courses/2-830j-control-of-manufacturing-processes-sma-6303-spring-2008/pages/calendar/) spans probability models, Shewhart SPC, capability, variance components, and DOE. The [NIST/SEMATECH process monitoring and control handbook chapter](https://www.itl.nist.gov/div898/handbook/pmc/pmc.htm) is a link-only reference for monitoring and capability boundaries, alongside prerequisite statistics links. No source exercise, table, or dataset is imported, and this partial survey remains unreviewed and formative-only.
