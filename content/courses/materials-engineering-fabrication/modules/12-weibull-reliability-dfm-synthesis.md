# Lot reliability, Weibull bounds, environmental margin and DFM synthesis

**Status:** Original reading in partial Materials Engineering for Fabrication 0.3.0; unreviewed and formative-only. All Weibull parameters, corrosion rates, subsystem reliabilities and dossiers are fictional and synthetic. Fabrication readiness is the review objective, never an achieved claim. No standard-specific compliance checklist, qualification sign-off or production release is supplied.

## Learning objectives

1. Evaluate two-parameter Weibull survival probabilities ($S(\sigma) = \exp[-(\sigma/\sigma_0)^m]$) and interpret Weibull modulus $m$ as a scatter and defect-population indicator.
2. Recompute bounded environmental wall-loss margins ($t_{\text{rem}} - t_{\min}$) while identifying galvanic area-ratio pitfalls where uniform corrosion rates fail.
3. Synthesize end-to-end digital-thread DFM evidence—combining series-system survival bounds with R0–R5 readiness caps and fail-closed `evidence_gaps_remain` holds.

## Two-parameter Weibull modulus and survival bounds

Brittle ceramics, cast flaws, composite delamination and defect-governed fatigue lives rarely follow symmetric Gaussian scatter; weak-link extreme-value statistics govern failure when the largest flaw in a stressed volume triggers fracture. Under a declared two-parameter Weibull survival model at applied stress $\sigma$, scale strength $\sigma_0$ (the stress at which survival is $e^{-1} \approx 36.79\%$) and shape parameter (Weibull modulus) $m$:

> Weibull survival probability: `S(σ) = exp[ −(σ / σ_0)^m ]`

Higher $m$ indicates tighter strength scatter and more uniform flaw control; low $m$ signals wide scatter and dangerous low-stress tail failures.

Consider a fictional ceramic-composite insulator lot with synthetic Weibull modulus $m = 4$, characteristic scale strength $\sigma_0 = 300\text{ MPa}$ and applied service stress $\sigma = 150\text{ MPa}$:

> `(σ / σ_0)^m = (150 / 300)^4 = 0.5^4 = 0.0625`
> `S(150 MPa) = exp(−0.0625) ≈ 0.9394` (about 93.94% survival)

Omitting the exponent $m$ and computing $\exp(-150/300) = \exp(-0.5) \approx 0.6065$ treats the Weibull distribution as memoryless exponential ($m = 1$), drastically misstating survival. In an alternate synthetic lot with $m = 5$, $\sigma_0 = 250\text{ MPa}$ and $\sigma = 125\text{ MPa}$, $(125/250)^5 = 0.03125$ and $S = \exp(-0.03125) \approx 0.9692$.

In design review, point estimates of $(m, \sigma_0)$ from small sample counts carry wide confidence intervals, especially when run-out (right-censored) specimens are present or when multiple flaw populations (surface machining scratches vs internal pores) coexist. Never extrapolate high-reliability tail bounds from small unverified sample sets without lower-confidence-bound analysis.

## Environmental corrosion-allowance margin and galvanic area-ratio hazards

Fabricated parts operate in thermal, chemical and electrochemical environments that degrade thickness and notch acuity over time. Under a declared bounded uniform recession rate $r$ over service duration $t_{\text{life}}$, an initial wall $t_0$ retains end-of-life thickness $t_{\text{rem}} = t_0 - r\,t_{\text{life}}$, giving a structural thickness margin above minimum required wall $t_{\min}$:

> Remaining structural wall margin: `margin = (t_0 − r × t_life) − t_min`

For a fictional manifold wall with $t_0 = 6.0\text{ mm}$, bounded synthetic recession rate $r = 0.08\text{ mm/yr}$, service span $t_{\text{life}} = 15\text{ yr}$ and minimum structural wall $t_{\min} = 4.0\text{ mm}$:

> `t_rem = 6.0 − (0.08 × 15) = 6.0 − 1.2 = 4.8 mm`
> `margin = 4.8 − 4.0 = 0.8 mm`

Reporting $4.8\text{ mm}$ forgets to subtract the required minimum structural wall $t_{\min}$, confusing total remaining wall with excess margin. In an alternate synthetic case with $t_0 = 8.0\text{ mm}$, $r = 0.12\text{ mm/yr}$, $t_{\text{life}} = 10\text{ yr}$ and $t_{\min} = 5.5\text{ mm}$, $t_{\text{rem}} = 8.0 - 1.2 = 6.8\text{ mm}$ and $\text{margin} = 6.8 - 5.5 = 1.3\text{ mm}$.

Crucially, uniform recession models fail catastrophically in localized corrosion regimes: pitting, crevice attack under gasketed flanges, stress-corrosion cracking under tensile residual stress, and **galvanic coupling**. Coupling a *small* active anode (such as an aluminum fastener or weldment) to a *large* noble cathode (such as a stainless or carbon-fiber panel) in an electrolyte concentrates cathodic reduction current onto the small anodic area, multiplying penetration rates far above coupon-immersion averages.

## Series-system survival bounds and digital-thread DFM synthesis

Across Modules 1 through 12, a fabricated assembly integrates casting/forming history, polymer/composite consolidation, surface integrity, joining/NDE inspection, geometric tolerance stacks, metrology/SPC capability and lot reliability. When $k$ critical failure modes or subsystems act in series and are declared statistically independent at the reference load cycle, the assembly survives only if *every* critical link survives simultaneously:

> Series-system survival bound: `R_sys = R_1 × R_2 × ... × R_k`

Suppose three declared independent critical interfaces—a cast housing ($R_1 = 0.96$), a bonded lap joint ($R_2 = 0.95$) and a notched machined lug ($R_3 = 0.98$)—are screened in a synthetic design review:

> `R_sys = 0.96 × 0.95 × 0.98 × 100 = 89.376%`

Taking the minimum single-component value ($95\%$) or arithmetic average ($96.33\%$) overstates assembly survival because independent failure risks accumulate across series interfaces. In an alternate synthetic review with $R_1 = 0.94$, $R_2 = 0.97$ and $R_3 = 0.95$, $R_{\text{sys}} = 0.94 \times 0.97 \times 0.95 \times 100 = 86.621\%$.

Even when every equation in Modules 8–12 closes cleanly, digital-thread synthesis enforces the same fail-closed governance established in Modules 6–7: arithmetic models establish at most analytical screening or **R2** tool bounds, physical R3–R4 records require role-only zero-PII attribution with explicit measurement uncertainty, any missing evidence or instability forces `evidence_gaps_remain`, and **R5** remains strictly a manual, named-human authorization outside all automated software and coursework.

## Common mistakes and review boundaries

Do not omit the Weibull exponent $m$, confuse remaining wall $t_{\text{rem}}$ with excess margin above $t_{\min}$, apply uniform corrosion rates to unfavorable small-anode/large-cathode galvanic couples, or substitute weakest-link single values for series-system survival products. Comparator context is linked from the [NIST/SEMATECH Assessing Product Reliability chapter](https://www.itl.nist.gov/div898/handbook/apr/apr.htm) and [MIT OCW 2.002 Mechanics and Materials II](https://ocw.mit.edu/courses/2-002-mechanics-and-materials-ii-spring-2004/pages/syllabus/) without importing datasets, qualification plans or release authority.
