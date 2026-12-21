# Measurement System Analysis (MSA): Crossed Gage R&R, Precision-to-Tolerance, and Discrimination Ratio

**Course:** Engineering Design and Experimental Methods (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or commercialization claims.

## 1. Why Measurement Capability Must Precede Process Capability

Observed manufacturing or experimental variability $\sigma_{\text{total}}^2$ is never purely physical part-to-part variation; it is the orthogonal sum of true product variance $\sigma_{\text{part}}^2$ and measurement system variance $\sigma_{\text{GRR}}^2$:

$$\sigma_{\text{total}}^2 = \sigma_{\text{part}}^2 + \sigma_{\text{GRR}}^2, \qquad \sigma_{\text{GRR}}^2 = \sigma_{\text{repeat}}^2 + \sigma_{\text{reprod}}^2.$$

In a **crossed Gage R&R** study, $p$ representative production parts are measured $r$ times each by $o$ operators in randomized, blind order (commonly $p \ge 10$, $o \ge 3$, $r \ge 2$):

- **Repeatability ($\sigma_{\text{repeat}}^2$):** Equipment variation—within-operator scatter observed when the *same* operator measures the *same* part repeatedly under identical setup conditions ($MS_E$ in two-way random-effects ANOVA).
- **Reproducibility ($\sigma_{\text{reprod}}^2$):** Appraiser variation—between-operator variance $\sigma_O^2$ plus any operator-by-part interaction variance $\sigma_{PO}^2$ arising when operators align or clamp specific parts differently.

If $\sigma_{\text{GRR}}$ is large relative to $\sigma_{\text{part}}$ or print tolerance width, observed process capability $C_{pk,\text{obs}}$ is artificially attenuated, SPC control charts lose shift-detection power, and inspection gates suffer elevated false rejection (producer risk $\alpha$) and false acceptance (consumer risk $\beta$).

## 2. Key MSA Acceptance Metrics: %GRR, %Tolerance, and ndc

Three standard metrics summarize gage adequacy under NIST/SEMATECH and AIAG conventions:

1. **Percent Study Variation ($\%GRR_{\text{study}}$):**
   $$\%GRR_{\text{study}} = 100\,\frac{\sigma_{\text{GRR}}}{\sigma_{\text{total}}} = 100\,\frac{\sigma_{\text{GRR}}}{\sqrt{\sigma_{\text{part}}^2 + \sigma_{\text{GRR}}^2}}.$$
   Standard benchmarks classify $< 10\%$ as acceptable, $10\%\text{–}30\%$ as marginally acceptable depending on application cost/risk, and $> 30\%$ as unacceptable for process discrimination.
2. **Percent Tolerance ($\% \text{Tol}_{GRR}$):** Compares the $6\sigma_{\text{GRR}}$ measurement spread ($99.73\%$ normal width; equivalently $3\sigma_{\text{GRR}}$ relative to half-tolerance $\Delta_{\text{allow}} = (USL - LSL)/2$) against full engineering specification width $USL - LSL$:
   $$\% \text{Tol}_{GRR} = 100\,\frac{6\,\sigma_{\text{GRR}}}{USL - LSL}.$$
   Notice that $\%GRR_{\text{study}}$ shifts whenever the sampled part spread $\sigma_{\text{part}}$ changes, whereas $\% \text{Tol}_{GRR}$ anchors gage capability directly to immutable drawing tolerances.
3. **Number of Distinct Categories ($ndc$):** Counts non-overlapping confidence intervals the gage resolves across the part distribution:
   $$ndc = \left\lfloor 1.41\,\frac{\sigma_{\text{part}}}{\sigma_{\text{GRR}}} \right\rfloor \qquad (\text{target } ndc \ge 5).$$

## 3. First-Principles Derivation: Two-Way Random-Effects ANOVA, $ndc$ Coupling, and Capability Attenuation

### 3.1 Random-Effects Crossed ANOVA Variance Components

Model measurement $k \in \{1, \dots, r\}$ on part $i \in \{1, \dots, p\}$ by operator $j \in \{1, \dots, o\}$ as a balanced two-way random-effects linear model:

$$y_{ijk} = \mu + P_i + O_j + (PO)_{ij} + \varepsilon_{ijk},$$

where $P_i \sim \mathcal{N}(0, \sigma_P^2)$, $O_j \sim \mathcal{N}(0, \sigma_O^2)$, $(PO)_{ij} \sim \mathcal{N}(0, \sigma_{PO}^2)$, and $\varepsilon_{ijk} \sim \mathcal{N}(0, \sigma_{\text{repeat}}^2)$ are mutually independent zero-mean random effects. Partitioning total sum of squares across $N = p o r$ observations produces four orthogonal mean squares with exact expectations:

$$\begin{aligned}
E[MS_E] &= \sigma_{\text{repeat}}^2, && \nu_E = p\,o\,(r - 1), \\
E[MS_{PO}] &= \sigma_{\text{repeat}}^2 + r\,\sigma_{PO}^2, && \nu_{PO} = (p - 1)(o - 1), \\
E[MS_O] &= \sigma_{\text{repeat}}^2 + r\,\sigma_{PO}^2 + p\,r\,\sigma_O^2, && \nu_O = o - 1, \\
E[MS_P] &= \sigma_{\text{repeat}}^2 + r\,\sigma_{PO}^2 + o\,r\,\sigma_P^2, && \nu_P = p - 1.
\end{aligned}$$

Inverting this triangular linear system yields the exact unbiased ANOVA variance-component estimators (truncating any small negative noise estimate to zero via $\max(0, \cdot)$):

$$\begin{aligned}
\hat{\sigma}_{\text{repeat}}^2 &= MS_E, \qquad & \hat{\sigma}_{PO}^2 &= \max\!\left(0,\; \frac{MS_{PO} - MS_E}{r}\right), \\
\hat{\sigma}_O^2 &= \max\!\left(0,\; \frac{MS_O - MS_{PO}}{p\,r}\right), \qquad & \hat{\sigma}_{\text{part}}^2 &= \max\!\left(0,\; \frac{MS_P - MS_{PO}}{o\,r}\right),
\end{aligned}$$

with combined reproducibility $\hat{\sigma}_{\text{reprod}}^2 = \hat{\sigma}_O^2 + \hat{\sigma}_{PO}^2$ and $\hat{\sigma}_{\text{GRR}}^2 = \hat{\sigma}_{\text{repeat}}^2 + \hat{\sigma}_{\text{reprod}}^2$. Note two critical modeling subtleties: (1) if the interaction $F$-test $F_{PO} = MS_{PO} / MS_E$ is insignificant (typically $p > 0.25$), standard MSA protocols pool $SS_{PO}$ and $SS_E$ into a reduced model without $(PO)_{ij}$ so $\sigma_O^2$ and $\sigma_P^2$ gain degrees of freedom; (2) unlike the older average-and-range ($\bar{X}$–$R$) approximation, ANOVA explicitly isolates $\sigma_{PO}^2$—omitting a real operator-by-part interaction biases reproducibility downward!

### 3.2 Exact Algebraic Link Between $ndc$ and $\%GRR_{\text{study}}$

Wheeler and AIAG define $ndc$ as the number of non-overlapping $97\%$ confidence intervals ($\pm 2.17\,\sigma_{\text{GRR}}$ around a single measurement, width $4.34\,\sigma_{\text{GRR}}$) spanning the $99.73\%$ part distribution ($6\,\sigma_{\text{part}}$), closely approximated by the exact geometric ratio $\sqrt{2} \approx 1.414$ (rounded to $1.41$ in AIAG MSA 4th ed.):

$$ndc = \left\lfloor \sqrt{2}\,\frac{\sigma_{\text{part}}}{\sigma_{\text{GRR}}} \right\rfloor \approx \left\lfloor 1.41\,\frac{\sigma_{\text{part}}}{\sigma_{\text{GRR}}} \right\rfloor.$$

Let $f = \%GRR_{\text{study}} / 100 = \sigma_{\text{GRR}} / \sqrt{\sigma_{\text{part}}^2 + \sigma_{\text{GRR}}^2}$. Solving for the signal-to-noise ratio $\sigma_{\text{part}} / \sigma_{\text{GRR}}$ yields:

$$\frac{\sigma_{\text{part}}}{\sigma_{\text{GRR}}} = \frac{\sqrt{1 - f^2}}{f} \implies ndc = \left\lfloor 1.41\,\frac{\sqrt{1 - f^2}}{f} \right\rfloor.$$

Setting $1.41\,\frac{\sqrt{1 - f^2}}{f} \ge 5$ solves directly to $f \le 1 / \sqrt{1 + (5 / 1.41)^2} = 0.2714$ ($27.14\%$). Thus $ndc \ge 5$ is mathematically impossible whenever $\%GRR_{\text{study}} > 27.14\%$, and at the $10\%$ benchmark ($f = 0.10$), $ndc = \lfloor 1.41 \times 9.95 \rfloor = 14$ categories.

### 3.3 Observed Capability Attenuation and Misclassification Guardbands

Because observed readings carry inflated variance $\sigma_{\text{obs}}^2 = \sigma_{\text{part}}^2 + \sigma_{\text{GRR}}^2$, a process with true potential capability $C_{p,\text{true}} = (USL - LSL)/(6\sigma_{\text{part}})$ appears degraded to:

$$\frac{C_{p,\text{obs}}}{C_{p,\text{true}}} = \frac{\sigma_{\text{part}}}{\sqrt{\sigma_{\text{part}}^2 + \sigma_{\text{GRR}}^2}} = \sqrt{1 - f^2}.$$

Even at $\%GRR_{\text{study}} = 30\%$ ($f = 0.30$), observed capability drops by $1 - \sqrt{0.91} = 4.6\%$, while at $\%GRR_{\text{study}} = 60\%$ it plunges by $20\%$. Near specification boundaries $[LSL, USL]$, measurement noise creates two opposing misclassification errors: **producer risk** (rejecting a conforming part whose noisy reading crosses $USL$) and **consumer risk** (shipping a nonconforming part whose noisy reading falls inside $USL$). Under ISO 14253-1 conformance rules, tightening acceptance gates inward by a **measurement guardband** $g = k\,\sigma_{\text{GRR}}$ (giving acceptance zone $[LSL + g,\, USL - g]$) bounds consumer risk at the cost of narrowing usable manufacturing margin by $2g / (USL - LSL) = \frac{k}{3}(\% \text{Tol}_{GRR}/100)$. When $k = 2$ and $\% \text{Tol}_{GRR} = 15\%$, guardbanding immediately consumes $10\%$ of total print tolerance—quantifying directly why metrology capability must be verified before manufacturing tolerances are frozen.

Furthermore, under **destructive testing** (tensile rupture, solder ball shear, burst pressure), a part cannot be measured twice; crossed designs are physically impossible, forcing a **nested Gage R&R** model $y_{ijk} = \mu + O_j + P_{i(j)} + \varepsilon_{ijk}$ where homogeneous batches of matched specimens are nested inside each operator (with between-specimen batch heterogeneity inevitably confounded into repeatability unless tightly matched). Comparing ANOVA against legacy $\bar{X}$–$R$ average-and-range formulas also confirms why ANOVA is preferred whenever $\sigma_{PO}^2 > 0$: average-and-range spreadsheets omit the interaction row entirely, biasing $\hat{\sigma}_{\text{reprod}}$ downward whenever operators disagree differently on smooth versus rough parts.

## 4. Quantitative Scaling and Regime Comparison

| MSA Adequacy Tier | $\%GRR_{\text{study}}$ | $\% \text{Tol}_{GRR}$ | Implied $ndc$ (from $\%GRR_{\text{study}}$) | Capability Attenuation $C_{p,\text{obs}} / C_{p,\text{true}}$ | Recommended Metrology Action |
| --- | --- | --- | --- | --- | --- |
| Capable (green) | $< 10\%$ | $< 10\%$ | $\ge 14$ | $> 0.995$ ($< 0.5\%$ loss) | Approved for SPC, capability audits, and pass/fail sorting |
| Marginal (amber, upper half) | $10\%\text{–}20\%$ | $10\%\text{–}20\%$ | $6\text{–}13$ | $0.980\text{–}0.995$ | Acceptable if cost/risk permits; monitor dominant R or R term |
| Marginal (amber, lower half) | $20\%\text{–}27.1\%$ | $20\%\text{–}30\%$ | $5\text{–}6$ | $0.962\text{–}0.980$ | Guardband tight print limits; plan fixture/training upgrade |
| Borderline discrimination | $27.1\%\text{–}30\%$ | $25\%\text{–}30\%$ | $4$ ($< 5$ target) | $0.954\text{–}0.962$ | Insufficient for SPC control; upgrade before DOE/capability runs |
| Unacceptable (red) | $> 30\%$ | $> 30\%$ | $\le 4$ | $< 0.954$ | Halt capability/DOE claims; diagnose repeatability vs. reproducibility |

## 5. Worked Example: Synthetic Micrometer Gage R&R Audit

A fictional CNC bore inspection study yields $\sigma_{\text{part}} = 0.0800\text{ mm}$, $\sigma_{\text{repeat}} = 0.0090\text{ mm}$, and $\sigma_{\text{reprod}} = 0.0120\text{ mm}$ against a two-sided specification width $USL - LSL = 0.900\text{ mm}$:

1. **Combined Gage R&R & bottleneck diagnosis:**
   $$\sigma_{\text{GRR}} = \sqrt{0.0090^2 + 0.0120^2} = \sqrt{0.000081 + 0.000144} = 0.0150\text{ mm}.$$
   Notice variance shares: repeatability accounts for $0.000081 / 0.000225 = 36\%$ of $\sigma_{\text{GRR}}^2$, whereas reproducibility accounts for $64\%$, pointing engineering remediation toward operator fixture alignment and SOP standardization before buying a higher-resolution micrometer!
2. **Total Study Variation, $\%GRR_{\text{study}}$, and Capability Attenuation:**
   $$\sigma_{\text{total}} = \sqrt{0.0800^2 + 0.0150^2} = 0.081394\text{ mm} \implies \%GRR_{\text{study}} = 100 \times \frac{0.0150}{0.081394} = 18.43\%.$$
   Observed potential capability retains $C_{p,\text{obs}}/C_{p,\text{true}} = 0.0800 / 0.081394 = 0.9829$ ($1.7\%$ attenuation).
3. **Percent Tolerance & Distinct Categories:**
   $$\% \text{Tol}_{GRR} = 100 \times \frac{6 \times 0.0150}{0.900} = 10.00\%, \qquad ndc = \left\lfloor 1.41 \times \frac{0.0800}{0.0150} \right\rfloor = \lfloor 7.52 \rfloor = 7 \ge 5.$$
   Even though $\%GRR_{\text{study}} = 18.43\%$ sits in the marginal band, $\% \text{Tol}_{GRR} = 10.00\%$ and $ndc = 7$ confirm the gage is well anchored to print tolerances and discriminates process parts adequately.

## 6. Model Breakdown and Experimental Confounders

1. **Unblinded Operator Memory Bias:** If operators can identify part numbers across repeated trials, they unconsciously round or adjust readings toward their prior value, artificially shrinking $\hat{\sigma}_{\text{repeat}}$ and masking true equipment scatter. Always mask part IDs and randomize run order.
2. **Inadequate Resolution (Quantization Collapse):** When a digital readout's least count exceeds $\sim 0.1\,\sigma_{\text{part}}$, repeated measurements frequently record identical digits ($R_i = 0$), artificially producing $\hat{\sigma}_{\text{repeat}} \approx 0$ on small samples while destroying discrimination ($ndc$ collapses to the discrete count of readout steps across the process).
3. **Cherry-Picked Part Spread ($\sigma_{\text{part}}$ Inflation):** Deliberately selecting extreme outlier parts to pad $\sigma_{\text{part}}$ drives $\%GRR_{\text{study}}$ down and $ndc$ up without improving actual gage precision—always cross-check $\% \text{Tol}_{GRR}$, which is immune to part-selection gaming.
4. **Non-Linearity, Drift, and Part Wear:** Standard Gage R&R assumes constant bias and homoscedastic repeatability across the full operating span. Fixture wear, elastic scratching of soft polymer surfaces across $o \times r$ re-clampings, or thermal warm-up drift violates stationarity and inflates apparent interaction $\sigma_{PO}^2$.

## 7. Assumptions and Scope Boundaries

Random-effects crossed Gage R&R assumes blind randomized re-measurement, normal independent random components, homoscedastic repeatability across the measurement span, and non-destructive inspection. Nested destructive MSA requires independently justified batch uniformity. All examples here are synthetic industrial metrology models and exclude clinical diagnostic assay validation, FDA/CLIA medical device qualification, PE sign-off, or accredited quality-system compliance claims.
