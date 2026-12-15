# Measurement System Analysis (MSA): Crossed Gage R&R, Precision-to-Tolerance, and Discrimination Ratio

**Course:** Engineering Design and Experimental Methods (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or commercialization claims.

## 1. Why Measurement Capability Must Preceded Process Capability

Observed manufacturing or experimental variability $\sigma_{\text{total}}^2$ is never purely physical product variation; it is the sum of true part-to-part variance $\sigma_{\text{part}}^2$ and measurement system variance $\sigma_{\text{GRR}}^2$:

$$\sigma_{\text{total}}^2 = \sigma_{\text{part}}^2 + \sigma_{\text{GRR}}^2, \qquad \sigma_{\text{GRR}}^2 = \sigma_{\text{repeat}}^2 + \sigma_{\text{reprod}}^2.$$

In a **crossed Gage R&R** study, $p$ representative parts are measured $r$ times each by $o$ operators in randomized blind order (typically $p \ge 10$, $o \ge 3$, $r \ge 2$):
- **Repeatability ($\sigma_{\text{repeat}}^2$):** Equipment variation—within-operator scatter when the same operator measures the same part repeatedly under identical conditions ($MS_E$ in two-way random-effects ANOVA).
- **Reproducibility ($\sigma_{\text{reprod}}^2$):** Appraiser variation—between-operator variance $\sigma_{\text{op}}^2$ plus any statistically significant operator-by-part interaction $\sigma_{\text{op}\times\text{part}}^2$.

If $\sigma_{\text{GRR}}$ is large relative to $\sigma_{\text{part}}$, observed process capability $C_{pk,\text{obs}}$ is artificially attenuated and good parts near specification limits suffer false rejection while marginal parts suffer false acceptance.

## 2. Key MSA Acceptance Metrics: %GRR, %Tolerance, and ndc

Three standard metrics summarize measurement adequacy (NIST/SEMATECH and AIAG conventions):
1. **Percent Study Variation ($\%GRR_{\text{study}}$):**
   $$\%GRR_{\text{study}} = 100\,\frac{\sigma_{\text{GRR}}}{\sigma_{\text{total}}} = 100\,\frac{\sigma_{\text{GRR}}}{\sqrt{\sigma_{\text{part}}^2 + \sigma_{\text{GRR}}^2}}.$$
   Common engineering benchmarks classify $< 10\%$ as acceptable, $10\%\text{–}30\%$ as marginally acceptable depending on cost/risk, and $> 30\%$ as unacceptable for process discrimination.
2. **Percent Tolerance ($\% \text{Tol}_{GRR}$):** Compares the $6\sigma_{\text{GRR}}$ measurement spread ($99.73\%$ normal interval) to the full specification width $USL - LSL$:
   $$\% \text{Tol}_{GRR} = 100\,\frac{6\,\sigma_{\text{GRR}}}{USL - LSL}.$$
   Notice that $\%GRR_{\text{study}}$ depends on the sample part spread $\sigma_{\text{part}}$ chosen for the study, whereas $\% \text{Tol}_{GRR}$ anchors the gage directly to engineering print tolerances.
3. **Number of Distinct Categories ($ndc$):** Counts non-overlapping $97\%$ confidence intervals the gage can resolve across the part distribution:
   $$ndc = \left\lfloor 1.41\,\frac{\sigma_{\text{part}}}{\sigma_{\text{GRR}}} \right\rfloor \qquad (\text{target } ndc \ge 5).$$

## 3. Attenuated Observed Variation and ANOVA Bounds

When variance components are estimated from ANOVA mean squares ($MS_P$ for parts, $MS_O$ for operators, $MS_{PO}$ for interaction, $MS_E$ for repeatability), $\hat{\sigma}_{\text{repeat}}^2 = MS_E$, and negative variance estimates from small random noise are truncated to zero ($\hat{\sigma}^2 = \max(0, \dots)$). Note that crossed studies require non-destructive measurements; destructive tests (tensile rupture, solder shear) require **nested Gage R&R** designs assuming uniform part batches within each operator's subgroup.

## 4. Worked Example: Synthetic Micrometer Gage R&R Audit

A fictional CNC bore inspection study yields $\sigma_{\text{part}} = 0.0800\text{ mm}$, $\sigma_{\text{repeat}} = 0.0090\text{ mm}$, and $\sigma_{\text{reprod}} = 0.0120\text{ mm}$ against a specification width $USL - LSL = 0.900\text{ mm}$:

1. **Combined Gage R&R:** $\sigma_{\text{GRR}} = \sqrt{0.0090^2 + 0.0120^2} = 0.0150\text{ mm}$.
2. **Total Study Variation & %GRR:** $\sigma_{\text{total}} = \sqrt{0.0800^2 + 0.0150^2} = 0.081394\text{ mm}$, so $\%GRR_{\text{study}} = 100 \times (0.0150 / 0.081394) = 18.43\%$ (marginal study variation).
3. **%Tolerance & ndc:** $\% \text{Tol}_{GRR} = 100 \times (6 \times 0.0150 / 0.900) = 10.00\%$, and $ndc = \lfloor 1.41 \times (0.0800 / 0.0150) \rfloor = \lfloor 7.52 \rfloor = 7$ distinct categories ($\ge 5$).

## 5. Assumptions and Scope Boundaries

Random-effects Gage R&R assumes blind randomization, homoscedastic repeatability across the measurement range, and non-destructive re-measurement. Selecting artificially wide part spreads inflates $\sigma_{\text{part}}$ and masks poor gage precision in $\%GRR_{\text{study}}$ without improving $\% \text{Tol}_{GRR}$. All examples are synthetic industrial metrology exercises with no clinical diagnostic or regulatory compliance claims.
