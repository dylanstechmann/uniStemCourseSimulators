# Statistical QC Control Charts, Lot-to-Lot Drift, and Assay Reproducibility Metrics

**Course:** Cell-Culture and Stem-Cell Laboratory Concepts (partial version 0.1.0; unreviewed and formative-only). **Status:** original quantitative instructional reading; provides no clinical laboratory Westgard validation or regulatory diagnostic QC compliance.

## 1. Assay Screening Quality: The $Z'$-Factor

Before trusting a pluripotency or viability readout to flag biological differences, the assay window between positive ($p$) and negative ($n$) controls must exceed combined control noise. Zhang's $Z'$-factor provides a dimensionless measure of assay separation:

$$Z' = 1 - \frac{3\,(\sigma_p + \sigma_n)}{|\mu_p - \mu_n|}.$$

An ideal noiseless separation yields $Z' \to 1$, values $0.50 \le Z' < 1.00$ indicate a robust assay window ($6\sigma$-separated tails), $0 < Z' < 0.50$ indicates marginal overlap, and $Z' \le 0$ means the $\pm 3\sigma$ control bands overlap completely.

## 2. Shewhart $\bar{X}$ Control Charts and Multi-Rule Flags

Longitudinal laboratory monitoring tracks process stability (such as passage doubling time $t_d$, buffer $\text{pH}$, or post-thaw recovery) across batches of $n$ replicates with baseline mean $\bar{X}_0$ and known in-control standard deviation $\sigma$. Because sample-mean standard error narrows as $\sigma / \sqrt{n}$, the $\pm 3\sigma$ Shewhart upper and lower control limits are

$$\text{UCL} = \bar{X}_0 + \frac{3\,\sigma}{\sqrt{n}}, \qquad \text{LCL} = \bar{X}_0 - \frac{3\,\sigma}{\sqrt{n}}.$$

Under a stationary Gaussian baseline, a single sample exceeding $\pm 3\sigma$ (the $1_{3s}$ rule) occurs by chance only $\sim 0.27\%$ of the time. By contrast, sustained small reagent-lot shifts ($1\text{–}2\sigma$) rarely breach $3\sigma$ immediately; multi-rule diagnostics such as $2_{2s}$ (two consecutive points beyond $+2\sigma$ or $-2\sigma$ on the same side) detect systematic lot drift far sooner without excessive false alarms.

## 3. Variance Decomposition: Biological vs. Analytical Noise

Observed total variation across independent cultures blends biological heterogeneity ($\text{CV}_{\text{bio}}$) with measurement noise ($\text{CV}_{\text{assay}}$). Under independent zero-mean noise sources, relative variances add in quadrature:

$$\text{CV}_{\text{tot}} = \sqrt{\text{CV}_{\text{bio}}^2 + \text{CV}_{\text{assay}}^2}.$$

If biological line-to-line variability is $6.0\%$ and assay measurement CV is $8.0\%$, $\text{CV}_{\text{tot}} = 10.0\%$. Tightening instrument precision alone from $8.0\%$ to $1.0\%$ cannot drive total variation below the $6.0\%$ biological floor.

## 4. Worked Example: $Z'$-Factor, Control Limits, and Variance Budget

1. **$Z'$-factor:** Positive control $\mu_p = 85.0$, $\sigma_p = 3.0$ and negative control $\mu_n = 15.0$, $\sigma_n = 2.0$ yield $Z' = 1 - \frac{3(3.0 + 2.0)}{|85.0 - 15.0|} = 1 - \frac{15}{70} = 0.7857$.
2. **Shewhart limits:** For $\bar{X}_0 = 22.0\text{ h}$, $\sigma = 1.60\text{ h}$, and $n = 4$ replicates, $\sigma/\sqrt{n} = 0.80\text{ h}$, giving $\text{UCL} = 24.4\text{ h}$ and $\text{LCL} = 19.6\text{ h}$.
3. **Total CV:** $\text{CV}_{\text{tot}} = \sqrt{6.0^2 + 8.0^2} = 10.0\%$.

## 5. Model Assumptions and Scope Boundaries

$Z'$-factor and Shewhart rules assume approximately symmetric unimodal control distributions and statistically independent replicates—correlated serial passage defects violate independence assumptions. All values are synthetic teaching benchmarks.
