# Statistical Tolerance Intervals, Process Capability, and Gage R&R Metrology

**Course:** Biomedical Engineering Design (partial version 0.1.0; unreviewed and formative-only). **Status:** original quantitative design instruction; excludes clinical trials, regulatory submissions, and human dosing.

## 1. Statistical Tolerance Intervals vs. Confidence Intervals

A common verification error confuses confidence intervals for a population mean with **statistical tolerance intervals** for individual manufactured units. A two-sided normal tolerance interval takes sample mean $\bar{x}$ and sample standard deviation $s$ from $n$ independent parts to bound at least proportion $p$ of the entire population with statistical confidence $1 - \alpha$:

$$\left[\bar{x} - k_{(n, p, 1-\alpha)}\,s,\; \bar{x} + k_{(n, p, 1-\alpha)}\,s\right],$$

where $k$ is the exact two-sided normal tolerance factor (always larger than $z_{(1+p)/2}$ for finite $n$ because both $\mu$ and $\sigma$ are estimated from sample data). Whereas a confidence interval for $\mu$ shrinks toward zero as $n \to \infty$, a tolerance interval converges toward $\mu \pm z_{(1+p)/2}\sigma$ because population spread remains finite.

## 2. Process Capability Indices ($C_p$ and $C_{pk}$)

Given bilateral specification limits $[\text{LSL}, \text{USL}]$, process potential capability $C_p$ compares total specification width against $6\sigma$ natural spread, while actual centered capability $C_{pk}$ accounts for mean offset from the nearest limit:

$$C_p = \frac{\text{USL} - \text{LSL}}{6\sigma}, \qquad C_{pk} = \min\left(\frac{\text{USL} - \mu}{3\sigma},\; \frac{\mu - \text{LSL}}{3\sigma}\right).$$

Thus $C_{pk} \le C_p$ always, with equality only when $\mu$ sits exactly at the specification midpoint.

## 3. Crossed ANOVA Gage R&R and Distinct Categories ($ndc$)

Before qualifying a manufacturing process, measurement system variance must be separated from true part-to-part variation. Crossed Analysis of Variance (ANOVA) decomposes observed variance $\sigma_{\text{total}}^2$ into true part variance $\sigma_{\text{part}}^2$, within-operator equipment repeatability $\sigma_{\text{repeat}}^2$, and between-operator reproducibility $\sigma_{\text{reprod}}^2$:

$$\sigma_{\text{GRR}} = \sqrt{\sigma_{\text{repeat}}^2 + \sigma_{\text{reprod}}^2}, \qquad \sigma_{\text{total}} = \sqrt{\sigma_{\text{part}}^2 + \sigma_{\text{GRR}}^2}.$$

Two standard metrology metrics summarize adequacy:
$$\%GRR = 100 \cdot \frac{\sigma_{\text{GRR}}}{\sigma_{\text{total}}}, \qquad ndc = \left\lfloor 1.41\,\frac{\sigma_{\text{part}}}{\sigma_{\text{GRR}}} \right\rfloor.$$

Metrology guidelines typically require $\%GRR \le 10\%$ and $ndc \ge 5$ to resolve part variation reliably.

## 4. Worked Example: Microfluidic Channel Capability and Gage R&R

Evaluate a synthetic molded microfluidic channel ($\text{LSL} = 195.0\ \mu\text{m}$, $\text{USL} = 205.0\ \mu\text{m}$) with $\mu = 200.4\ \mu\text{m}$ and $\sigma = 1.20\ \mu\text{m}$:

1. **Process capability:**
   $$C_p = \frac{205.0 - 195.0}{6(1.20)} = 1.389, \qquad C_{pk} = \min\left(\frac{205.0 - 200.4}{3.60},\; \frac{200.4 - 195.0}{3.60}\right) = \min(1.278, 1.500) = 1.278.$$
2. **Gage R&R audit:** With $\sigma_{\text{part}} = 1.15\ \mu\text{m}$, $\sigma_{\text{repeat}} = 0.060\ \mu\text{m}$, and $\sigma_{\text{reprod}} = 0.080\ \mu\text{m}$:
   $$\sigma_{\text{GRR}} = \sqrt{0.060^2 + 0.080^2} = 0.100\ \mu\text{m}, \qquad \sigma_{\text{total}} = \sqrt{1.15^2 + 0.100^2} = 1.1543\ \mu\text{m},$$
   $$\%GRR = 100 \cdot \frac{0.100}{1.1543} = 8.663\%, \qquad ndc = \left\lfloor 1.41 \times \frac{1.15}{0.100} \right\rfloor = 16.$$

## 5. Model Assumptions and Scope Boundaries

Parametric tolerance intervals and $C_{pk}$ formulas assume approximate normality, statistical stability (in-control process without drift), and negligible part-by-operator interaction in the Gage R&R model. Non-normal skewed distributions require nonparametric order-statistic tolerance bounds. All calculations represent synthetic metrology exercises with no regulatory audit certification.
