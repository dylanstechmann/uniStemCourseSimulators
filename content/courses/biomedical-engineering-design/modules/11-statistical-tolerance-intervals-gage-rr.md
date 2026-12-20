# Statistical Tolerance Intervals, Process Capability, and Gage R&R Metrology

**Course:** Biomedical Engineering Design (partial version 0.2.0; unreviewed and formative-only). **Status:** original quantitative design instruction; excludes clinical trials, regulatory submissions, and human dosing.

## 1. Separating Measurement Variability from True Part Variation

Before qualifying a machined housing, molded microfluidic cartridge, or calibrated optical sensor against engineering specifications, verification engineers must verify two distinct statistical questions: (1) *Does our measurement system resolve true part-to-part differences without drowning them in gage noise?* and (2) *Given a finite sample of $n$ parts, what fraction of the entire manufactured population safely satisfies the bilateral limits $[\text{LSL}, \text{USL}]$?*

Conflating confidence intervals for a sample mean with population coverage intervals—or evaluating process capability $C_{pk}$ using an unqualified gage whose variance inflates apparent spread—leads directly to false passes or needless scrapping of good hardware. Crossed ANOVA **Gage Repeatability and Reproducibility (Gage R&R)**, exact **normal statistical tolerance intervals**, and **capability uncertainty bounds** provide the rigorous quantitative foundation for engineering verification metrology.

## 2. First-Principles Derivation: ANOVA Gage R&R, Tolerance-Interval $k$-Factors, and $C_{pk}$ Uncertainty

### 2.1 Crossed Two-Factor Random-Effects ANOVA Gage R&R Decomposition

In a balanced crossed Gage R&R study, $o$ operators each measure $p$ representative parts $r$ replicate times in randomized order (total observations $N = p\,o\,r$). The two-factor random-effects linear model partitions observation $y_{ijk}$ (part $i$, operator $j$, replicate $k$) into independent zero-mean Gaussian random components:

$$y_{ijk} = \mu + P_i + O_j + (PO)_{ij} + \varepsilon_{ijk},$$

where $P_i \sim \mathcal{N}(0, \sigma_{\text{part}}^2)$ is true part-to-part variation, $O_j \sim \mathcal{N}(0, \sigma_O^2)$ is operator main-effect bias, $(PO)_{ij} \sim \mathcal{N}(0, \sigma_{PO}^2)$ is part-by-operator interaction (e.g., an operator holding only larger parts differently), and $\varepsilon_{ijk} \sim \mathcal{N}(0, \sigma_{\text{repeat}}^2)$ is pure within-operator equipment repeatability. Because all random terms are mutually independent, total observed variance decomposes strictly additively:

$$\sigma_{\text{total}}^2 = \sigma_{\text{part}}^2 + \sigma_{\text{repeat}}^2 + \sigma_{\text{reprod}}^2, \qquad \sigma_{\text{reprod}}^2 = \sigma_O^2 + \sigma_{PO}^2, \qquad \sigma_{\text{GRR}}^2 = \sigma_{\text{repeat}}^2 + \sigma_{\text{reprod}}^2.$$

Evaluating the expected mean squares ($\text{MS} = \text{SS}/\text{df}$) from the crossed ANOVA table links observable sums of squares directly to the four variance components:

$$\mathbb{E}[\text{MS}_E] = \sigma_{\text{repeat}}^2, \qquad \mathbb{E}[\text{MS}_{PO}] = \sigma_{\text{repeat}}^2 + r\,\sigma_{PO}^2,$$

$$\mathbb{E}[\text{MS}_O] = \sigma_{\text{repeat}}^2 + r\,\sigma_{PO}^2 + r\,p\,\sigma_O^2, \qquad \mathbb{E}[\text{MS}_P] = \sigma_{\text{repeat}}^2 + r\,\sigma_{PO}^2 + r\,o\,\sigma_{\text{part}}^2.$$

Solving this upper-triangular linear system (truncating any negative variance estimate to zero) isolates each component cleanly:

$$\hat{\sigma}_{\text{repeat}}^2 = \text{MS}_E, \qquad \hat{\sigma}_{PO}^2 = \frac{\text{MS}_{PO} - \text{MS}_E}{r}, \qquad \hat{\sigma}_O^2 = \frac{\text{MS}_O - \text{MS}_{PO}}{r\,p}, \qquad \hat{\sigma}_{\text{part}}^2 = \frac{\text{MS}_P - \text{MS}_{PO}}{r\,o}.$$

(If the interaction $F$-test $\text{MS}_{PO}/\text{MS}_E$ is statistically insignificant, $\text{SS}_{PO}$ is pooled into $\text{SS}_E$.) Two headline metrology adequacy metrics follow directly:

$$\%GRR = 100 \cdot \frac{\sigma_{\text{GRR}}}{\sigma_{\text{total}}} = 100 \cdot \frac{\sqrt{\sigma_{\text{repeat}}^2 + \sigma_{\text{reprod}}^2}}{\sqrt{\sigma_{\text{part}}^2 + \sigma_{\text{repeat}}^2 + \sigma_{\text{reprod}}^2}}, \qquad ndc = \left\lfloor \sqrt{2}\,\frac{\sigma_{\text{part}}}{\sigma_{\text{GRR}}} \right\rfloor = \left\lfloor 1.41\,\frac{\sigma_{\text{part}}}{\sigma_{\text{GRR}}} \right\rfloor.$$

Here $ndc$ (number of distinct categories, rounded down to an integer) counts how many non-overlapping $97\%$ measurement-error confidence bands fit across the part-variation span. Standard engineering guidelines target $\%GRR \le 10\%$ (acceptable) and $ndc \ge 5$, whereas $\%GRR > 30\%$ indicates an unacceptably noisy metrology system that masks true process shifts.

### 2.2 One-Sided and Two-Sided Normal Tolerance-Interval $k$-Factors

A $(1 - \alpha)$ **confidence interval** $\bar{x} \pm t_{n-1,\,1-\alpha/2}\,s/\sqrt{n}$ bounds only the *population mean* $\mu$ and shrinks to zero width as $n \to \infty$. By contrast, a **$P / (1 - \alpha)$ statistical tolerance interval** bounds at least proportion $P$ of *individual population units* with statistical confidence $1 - \alpha$:

- **One-sided upper tolerance bound ($\bar{x} + k_1 s$):** We require $P_{\bar{x}, s}\!\left[\Phi\!\left(\frac{\bar{x} + k_1 s - \mu}{\sigma}\right) \ge P\right] = 1 - \alpha$, which is equivalent to requiring $\frac{\bar{x} + k_1 s - \mu}{\sigma} \ge z_P$ with probability $1 - \alpha$, where $z_P = \Phi^{-1}(P)$. Rearranging isolates a ratio of a shifted standard normal $Z = \frac{\sqrt{n}(\mu - \bar{x})}{\sigma}$ plus noncentrality $\delta = z_P\sqrt{n}$ divided by $\sqrt{\chi^2_{n-1}/(n-1)} = s/\sigma$:
  $$\frac{Z + z_P\sqrt{n}}{s/\sigma} \le k_1\sqrt{n}.$$
  By definition, the left-hand side follows a **noncentral $t$-distribution** with $\nu = n - 1$ degrees of freedom and noncentrality parameter $\delta = z_P\sqrt{n}$, proving the exact one-sided factor:
  $$k_1(n, P, 1 - \alpha) = \frac{1}{\sqrt{n}}\,t_{n-1,\,1-\alpha}\!\left(\delta = z_P\sqrt{n}\right).$$
  For $n \ge 10$, Natrella's closed-form quadratic normal approximation matches exact noncentral-$t$ tables to within $\sim 0.3\%$:
  $$k_1 \approx \frac{z_P + \sqrt{z_P^2 - a\,b}}{a}, \qquad a = 1 - \frac{z_{1-\alpha}^2}{2(n - 1)}, \qquad b = z_P^2 - \frac{z_{1-\alpha}^2}{n}.$$
- **Two-sided tolerance interval ($\bar{x} \pm k_2 s$):** Howe's high-accuracy analytical approximation separates the mean-estimation factor $\sqrt{1 + 1/n}$ from the variance-chi-square inflation factor:
  $$k_2(n, P, 1 - \alpha) \approx z_{(1 + P)/2}\,\sqrt{\frac{(n - 1)(1 + 1/n)}{\chi^2_{\alpha,\,n-1}}}.$$
  As $n \to \infty$, both $k_1 \to z_P$ and $k_2 \to z_{(1+P)/2}$—never shrinking to zero because finite population spread $\sigma$ remains! Comparing against $[\text{LSL}, \text{USL}]$ directly verifies that at least fraction $P$ of parts meets specification at $1-\alpha$ confidence.

### 2.3 Process Capability ($C_p$, $C_{pk}$) and Sampling Uncertainty of $\hat{C}_{pk}$

Given bilateral limits $[\text{LSL}, \text{USL}]$, potential spread capability $C_p$ and centered actual capability $C_{pk}$ are:

$$C_p = \frac{\text{USL} - \text{LSL}}{6\sigma}, \qquad C_{pk} = \min\!\left(\frac{\text{USL} - \mu}{3\sigma},\;\frac{\mu - \text{LSL}}{3\sigma}\right) = (1 - k_{\text{off}})\,C_p,$$

where $k_{\text{off}} = \frac{|\mu - (\text{USL} + \text{LSL})/2|}{(\text{USL} - \text{LSL})/2}$ is fractional mean off-centering, proving $C_{pk} \le C_p$ always. Because $\hat{C}_{pk}$ is computed from finite sample estimates $(\bar{x}, s)$ of size $n$, it is itself a random variable! Applying the delta method to $\hat{C}_{pk} = (\text{USL} - \bar{x})/(3s)$ using $\mathrm{Var}(\bar{x}) = \sigma^2 / n$, $\mathrm{Var}(s) \approx \sigma^2 / (2(n - 1))$, and independence of $\bar{x}$ and $s$ in normal samples gives the **Bissell–Zhang asymptotic standard error** and one-sided $(1 - \alpha)$ lower confidence bound:

$$\mathrm{SE}\!\left(\hat{C}_{pk}\right) \approx \sqrt{\frac{1}{9n} + \frac{\hat{C}_{pk}^2}{2(n - 1)}}, \qquad C_{pk,\text{LCB}} = \hat{C}_{pk} - z_{1-\alpha}\,\mathrm{SE}\!\left(\hat{C}_{pk}\right).$$

Notice that the second term $\hat{C}_{pk}^2 / (2(n-1))$ dominates whenever $\hat{C}_{pk} \ge 1$: for $n = 30$ and $\hat{C}_{pk} = 1.33$, $\mathrm{SE} \approx 0.185$, so a $95\%$ lower confidence bound plunges to $1.03$—showing why small-sample point estimates of $\hat{C}_{pk}$ without confidence bounds give dangerous false assurance.

## 3. Quantitative Scaling & Regime Comparison Table

| Metrology / Statistical Metric | Governing Formula | Finite-$n$ / Noise Scaling | Target Threshold | Primary Engineering Failure Mode |
| --- | --- | --- | --- | --- |
| Confidence interval for $\mu$ | $\bar{x} \pm t_{n-1,\,1-\alpha/2}\,s/\sqrt{n}$ | Width $\propto n^{-1/2} \to 0$ | Estimates mean shift only | Misused to claim individual parts fall inside $[\text{LSL}, \text{USL}]$ |
| Normal tolerance interval | $\bar{x} \pm k_2 s$ or $\bar{x} + k_1 s$ | $k \to z_P > 0$ as $n \to \infty$ | Interval $\subset [\text{LSL}, \text{USL}]$ | Applying normal $k$ to heavily skewed/bimodal lots undercovers tails |
| Process capability $\hat{C}_{pk}$ | $\min\!\left(\frac{\text{USL}-\bar{x}}{3s}, \frac{\bar{x}-\text{LSL}}{3s}\right)$ | $\mathrm{SE}(\hat{C}_{pk}) \approx \sqrt{\frac{1}{9n} + \frac{\hat{C}_{pk}^2}{2(n-1)}}$ | $C_{pk,\text{LCB}} \ge 1.33$ | Reporting raw $\hat{C}_{pk}$ at $n < 30$ hides true $C_{pk} < 1.0$ |
| Crossed ANOVA $\%GRR$ | $100\,\sigma_{\text{GRR}} / \sqrt{\sigma_{\text{part}}^2 + \sigma_{\text{GRR}}^2}$ | Observed $C_{pk,\text{obs}} = \frac{C_{pk,\text{true}}}{\sqrt{1 + (\sigma_{\text{GRR}}/\sigma_{\text{part}})^2}}$ | $\%GRR \le 10\%$ ($ndc \ge 5$) | Pooling $\sigma_{\text{repeat}}$ and $\sigma_{\text{reprod}}$ hides operator fixturing bias |
| Part-by-operator interaction | $\hat{\sigma}_{PO}^2 = (\text{MS}_{PO} - \text{MS}_E)/r$ | Inflates $\sigma_{\text{reprod}}^2 = \sigma_O^2 + \sigma_{PO}^2$ | $F = \text{MS}_{PO}/\text{MS}_E$ insignificant | Average-and-Range method misses interaction variance entirely |

## 4. Worked Example: Microfluidic Channel Capability, Tolerance Factor, and Gage R&R

Evaluate a synthetic molded microfluidic channel ($\text{LSL} = 195.0\ \mu\text{m}$, $\text{USL} = 205.0\ \mu\text{m}$) characterized from a verification batch of $n = 30$ parts with $\bar{x} = 200.4\ \mu\text{m}$ and $s = 1.20\ \mu\text{m}$:

1. **Process capability and $95\%$ lower confidence bound:**
   $$C_p = \frac{205.0 - 195.0}{6(1.20)} = 1.389, \qquad \hat{C}_{pk} = \min\!\left(\frac{205.0 - 200.4}{3.60},\;\frac{200.4 - 195.0}{3.60}\right) = \min(1.278, 1.500) = 1.278.$$
   Accounting for $n = 30$ sampling uncertainty ($z_{0.95} = 1.6449$):
   $$\mathrm{SE}(\hat{C}_{pk}) = \sqrt{\frac{1}{270} + \frac{1.278^2}{58}} = 0.1785, \qquad C_{pk,\text{LCB}} = 1.278 - 1.6449(0.1785) = 0.984,$$
   proving that $n = 30$ is insufficient to confirm true $C_{pk} \ge 1.00$ at $95\%$ confidence despite the attractive point estimate $1.278$.
2. **One-sided $95\%/95\%$ tolerance factor ($n = 30$):** With $z_{0.95} = 1.6449$, Natrella's formula gives $a = 1 - \frac{1.6449^2}{58} = 0.95335$, $b = 1.6449^2 - \frac{1.6449^2}{30} = 2.6154$, and $k_1 = \frac{1.6449 + \sqrt{2.7055 - 2.4934}}{0.95335} = 2.209$, placing the upper $95/95$ tolerance limit at $200.4 + 2.209(1.20) = 203.05\ \mu\text{m} < 205.0\ \mu\text{m}$.
3. **Crossed ANOVA Gage R&R audit:** With $\sigma_{\text{part}} = 1.15\ \mu\text{m}$, $\sigma_{\text{repeat}} = 0.060\ \mu\text{m}$, and $\sigma_{\text{reprod}} = 0.080\ \mu\text{m}$:
   $$\sigma_{\text{GRR}} = \sqrt{0.060^2 + 0.080^2} = 0.100\ \mu\text{m}, \qquad \sigma_{\text{total}} = \sqrt{1.15^2 + 0.100^2} = 1.1543\ \mu\text{m},$$
   $$\%GRR = 100 \cdot \frac{0.100}{1.1543} = 8.663\%, \qquad ndc = \left\lfloor 1.41 \times \frac{1.15}{0.100} \right\rfloor = 16.$$

## 5. Model Breakdown & Engineering Confounders

1. **Non-normal and bimodal manufacturing distributions:** Injection-molded multi-cavity tools or truncated sorted lots produce skewed or multi-modal distributions where normal $k$-factors and $C_{pk}$ severely underestimate tail defect rates; Box–Cox transformation or nonparametric order-statistic tolerance bounds are required instead.
2. **Unrepresentative part range in Gage R&R:** Selecting $p$ parts from a narrow single-cavity run artificially shrinks $\sigma_{\text{part}}$, inflating $\%GRR$ and making a capable gage appear inadequate; conversely, using artificially extreme parts hides poor repeatability.
3. **Destructive testing breaks crossed ANOVA:** Burst-pressure or pull-to-failure tests destroy each specimen on first measurement, forcing nested (rather than crossed) variance-component designs using matched adjacent batch specimens.
4. **Statistical instability (process drift):** Computing $C_{pk}$ or tolerance intervals on a drifting, out-of-control process confuses transient tool wear with stationary random spread, invalidating forward population predictions.

All metrology and capability exercises in this module are original synthetic teaching examples and do not constitute ISO 13485 quality-management system audits or regulatory process-validation submissions.
