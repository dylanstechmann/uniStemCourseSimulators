# Lot reliability, Weibull bounds, environmental margin and DFM synthesis

**Status:** Original reading in partial Materials Engineering for Fabrication 0.4.0; unreviewed and formative-only. All Weibull parameters, corrosion rates, subsystem reliabilities, and dossiers are fictional and synthetic. Fabrication readiness is the review objective, never an achieved claim. No feeds/speeds, standard-specific compliance checklist, qualification sign-off, or production release is supplied.

## Learning objectives

1. Derive two-parameter Weibull survival ($S(\sigma) = \exp[-(\sigma/\sigma_0)^m]$), weakest-link volume scaling ($\sigma_2 / \sigma_1 = (V_1/V_2)^{1/m}$), and $B_p$ stress quantiles, interpreting Weibull modulus $m$ as a defect-scatter metric.
2. Quantify uniform environmental wall-loss margins while deriving the galvanic cathode-to-anode area-ratio acceleration hazard where uniform coupon rates fail.
3. Synthesize series-system survival products and additive hazard rates with R0–R5 readiness ceilings and fail-closed `evidence_gaps_remain` governance holds.

## 1. First-principles derivation: weakest-link Weibull statistics and volume scaling

Brittle ceramics, cast alloys with shrinkage pores, composite delaminations, and defect-controlled fatigue lives fail at the *single worst flaw* inside the stressed volume rather than at the spatial average strength. Gaussian bell curves—which arise from sums of many small effects—therefore mispredict low-stress failure tails.

Subdivide a uniformly stressed component of volume $V$ into $N = V / V_0$ statistically independent, identically distributed reference volume elements $V_0$, each obeying a two-parameter Weibull element survival probability at applied stress $\sigma$ with Weibull modulus (shape parameter) $m > 0$ and characteristic scale strength $\sigma_0$ (at which survival equals $e^{-1} \approx 36.79\%$):

$$S_0(\sigma) = \exp\!\left[-\left(\frac{\sigma}{\sigma_0}\right)^m\right].$$

Because the entire component survives *if and only if* every single volume element survives simultaneously (weakest-link series logic), total component survival is:

$$S(\sigma, V) = \left[S_0(\sigma)\right]^{V / V_0} = \exp\!\left[-\frac{V}{V_0}\left(\frac{\sigma}{\sigma_0}\right)^m\right].$$

Setting two components of uniformly stressed volumes $V_1$ and $V_2$ to the exact same target survival probability $S(\sigma_1, V_1) = S(\sigma_2, V_2)$ equates their exponents:

$$\frac{V_1}{V_0}\left(\frac{\sigma_1}{\sigma_0}\right)^m = \frac{V_2}{V_0}\left(\frac{\sigma_2}{\sigma_0}\right)^m \implies \frac{\sigma_2}{\sigma_1} = \left(\frac{V_1}{V_2}\right)^{1/m}.$$

This exact **Weibull size-effect law** carries profound consequences for fabrication scale-up: larger parts sample a bigger defect volume and therefore exhibit *lower* equal-survival strength than small laboratory coupons—especially when Weibull modulus $m$ is low ($m \approx 3\text{–}8$ in ceramics or poorly controlled castings). Conversely, inverting $S(\sigma) = 1 - p$ gives the exact **$B_p$ allowable stress quantile** (where failure fraction equals $p$) and the double-logarithmic Weibull plotting transformation:

$$\sigma_p = \sigma_0 \left[-\ln(1 - p)\right]^{1/m}, \qquad \ln\ln\!\left(\frac{1}{S(\sigma)}\right) = m\ln\sigma - m\ln\sigma_0.$$

Plotting $\ln\ln(1/S)$ versus $\ln\sigma$ yields a straight line of slope $m$ when a single flaw population governs failure; curvature or bimodal kinks immediately reveal competing surface-machining and internal-volume defect populations.

## 2. Environmental wall-loss margin and galvanic area-ratio acceleration

Fabricated hardware degrades chemically and electrochemically over service duration $t_{\text{life}}$. Under a declared bounded **uniform recession rate** $r$ ($\text{mm/yr}$), an initial wall thickness $t_0$ retains end-of-life thickness $t_{\text{rem}} = t_0 - r\,t_{\text{life}}$, providing excess structural margin above minimum required wall $t_{\min}$:

$$t_{\text{margin}} = (t_0 - r\,t_{\text{life}}) - t_{\min}.$$

Reporting $t_{\text{rem}}$ without subtracting $t_{\min}$ confuses remaining metal with available safety margin.

Uniform recession models fail catastrophically whenever **galvanic coupling**, pitting, crevice attack, or stress-corrosion cracking dominates. Consider an active anodic fastener or weldment of wetted surface area $A_a$ electrically coupled in an electrolyte to a large noble cathode (such as a stainless housing or carbon-fiber laminate) of area $A_c$. Under diffusion-limited cathodic oxygen reduction at current density $j_c$, charge conservation forces total anodic dissolution current to balance both local self-corrosion and total cathodic current ($I_a = j_0 A_a + j_c A_c$). Dividing by anodic area $A_a$ (for $j_c \approx j_0$) shows that galvanic penetration rate amplifies by the cathode-to-anode area ratio:

$$r_{\text{galv}} \approx r_0\left(1 + \frac{A_c}{A_a}\right).$$

When a small aluminum bolt ($A_a$) sits inside a huge noble plate ($A_c / A_a = 20$), localized wall-loss rate accelerates by more than an order of magnitude above uniform coupon immersion rates, destroying the joint rapidly even when nominal corrosion allowance looks generous.

## 3. Series-system survival bounds and digital-thread DFM synthesis

End-to-end fabrication design integrates Modules 1 through 12—service constraints, microstructure/defects, route yields, tolerance stacks, metrology/SPC, solidification, polymer cure, surface integrity, joining/NDE, and lot reliability. When $k$ critical interfaces or failure modes act in series and are declared statistically independent at the reference load cycle with individual survivals $R_1, R_2, \dots, R_k$, system survival is the product:

$$R_{\text{sys}} = \prod_{i=1}^{k} R_i.$$

Expressing each survival via its cumulative hazard $H_i = -\ln R_i$ ($R_i = e^{-H_i}$) shows that independent series hazard rates sum additively:

$$H_{\text{sys}} = -\ln R_{\text{sys}} = \sum_{i=1}^{k} H_i \implies R_{\text{sys}} \le \min_{i} R_i.$$

Taking the arithmetic average or even the single weakest link $\min_i R_i$ systematically *overestimates* multi-interface reliability because every series link adds nonzero failure probability.

Digital-thread synthesis joins these quantitative models directly to the **R0–R5 readiness ladder** and **nine-gate governance chain** from Modules 6–7:

- Analytical derivations and slicer bounds cap strictly at **R2** (`evidence_gaps_remain` for hardware readiness).
- Physical hardware verification at **R3–R4** demands positive balance and caliper uncertainties ($u(m_m) > 0$, $u(L_m) > 0$), stable SPC without improper cross-lot pooling, unbroken lot/revision traceability, and strictly role-only zero-PII metadata.
- Any missing qualification, unverified NCR closure, unstable SPC lot (`L04`), missing uncertainty (`RL08`), PII entry (`RL09`), or automated R5 claim (`RL10`) locks the disposition fail-closed to `evidence_gaps_remain`.
- Passing every fictional educational gate produces `synthetic_review_complete` solely within this course—never `production_approved`, which remains a manual **R5** **named authorized human release** outside all software.

## 4. Quantitative reliability and DFM synthesis regime comparison

| Reliability / Synthesis Regime | Governing Analytical Law | Dominant Risk Sensitivity | Required Governance Action |
| --- | --- | --- | --- |
| Low-$m$ brittle / porous lot | $S(\sigma) = \exp[-(\sigma/\sigma_0)^m]$, $\sigma_2/\sigma_1 = (V_1/V_2)^{1/m}$ | Wide low-stress tail & severe size knockdown | Proof testing, NDE $a_{90/95} < a_c$, LCB bounds |
| High-$m$ wrought metallic lot | High $m$ ($\gtrsim 15\text{–}25$), tight scatter | Weak volume sensitivity; surface notches dominate | Fatigue $K_f$ & surface-integrity audit |
| Uniform environmental recession | $t_{\text{margin}} = (t_0 - r t_{\text{life}}) - t_{\min}$ | Linear exposure duration $t_{\text{life}}$ | Verify no crevice, pit, or SCC mechanism |
| Small-anode galvanic couple | $r_{\text{galv}} \approx r_0(1 + A_c / A_a)$ | Unfavorable area ratio $A_c / A_a \gg 1$ | Electrical isolation, coating cathode, alloy match |
| Independent series assembly | $R_{\text{sys}} = \prod_{i=1}^{k} R_i$ ($H_{\text{sys}} = \sum H_i$) | Risk compounds across every critical interface | Budget per-link reliability well above $R_{\text{sys}}$ |
| Digital-thread R0–R5 release | Fail-closed conjunction $\prod g_j$ & R2 tool cap | Any single missing gate, PII, or R5 claim | Hold at `evidence_gaps_remain`; manual R5 outside tool |

## 5. Worked synthetic examples

1. **Weibull survival, corrosion margin, and series survival:** A fictional lot with $m = 4$ and $\sigma_0 = 300\text{ MPa}$ at $\sigma = 150\text{ MPa}$ has $(\sigma / \sigma_0)^4 = 0.5^4 = 0.0625$ and $S(150) = \exp(-0.0625) \approx 0.9394$ (omitting $m$ gives $\exp(-0.5) \approx 0.6065$). A manifold wall with $t_0 = 6.0\text{ mm}$, $r = 0.08\text{ mm/yr}$ over $15\text{ yr}$, and $t_{\min} = 4.0\text{ mm}$ retains $t_{\text{rem}} = 4.8\text{ mm}$ and margin $4.8 - 4.0 = 0.8\text{ mm}$. Three independent series interfaces ($0.96$, $0.95$, $0.98$) give $R_{\text{sys}} = 0.96 \times 0.95 \times 0.98 \times 100\% = 89.376\%$ (below the single weakest link $95\%$).
2. **Weibull weakest-link volume scaling:** Suppose coupon specimens of stressed volume $V_1 = 10\text{ cm}^3$ from a brittle lot ($m = 4$) achieve equal-survival reference stress $\sigma_1 = 240\text{ MPa}$. Scaling up to a component of uniformly stressed volume $V_2 = 160\text{ cm}^3$:
   $$\sigma_2 = \sigma_1 \left(\frac{V_1}{V_2}\right)^{1/m} = 240 \left(\frac{10}{160}\right)^{1/4} = 240 \left(\frac{1}{16}\right)^{1/4} = 240 \times 0.5 = 120.0\text{ MPa}.$$
   Scaling linearly with volume ratio ($240 \times 10/160 = 15.0\text{ MPa}$) ignores the $1/m$ extreme-value exponent, while forgetting size scaling altogether overestimates allowable component stress by a factor of two!

## 6. Fabrication failure modes and model-boundary limits

1. **Small-sample Weibull confidence inflation:** Point estimates $(\hat{m}, \hat{\sigma}_0)$ from fewer than $20\text{–}30$ fractured coupons carry wide sampling uncertainty; extrapolating $B_{0.1}$ or $B_1$ tails without lower confidence bounds and right-censoring analysis understates fleet risk.
2. **Common-cause series coupling:** Shared environmental transients, thermal overloads, or defective material heats correlate subsystem failures, altering both series and redundant reliability predictions.
3. **Bimodal defect populations:** Mixing surface-grinding damage with internal casting pores breaks single-slope Weibull linearity and demands fractographic separation before fitting.
4. **Release authority boundary:** No calculation in this survey authorizes production release, standards certification, or supplier approval.

## 7. Scope and sources

Comparator context is linked from the [NIST/SEMATECH Assessing Product Reliability chapter](https://www.itl.nist.gov/div898/handbook/apr/apr.htm) and [MIT OCW 2.002 Mechanics and Materials II](https://ocw.mit.edu/courses/2-002-mechanics-and-materials-ii-spring-2004/pages/syllabus/) without importing datasets, qualification plans, or release authority. This package remains partial, unreviewed, and formative-only.
