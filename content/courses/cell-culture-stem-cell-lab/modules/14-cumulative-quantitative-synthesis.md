# Cumulative Quantitative Synthesis: End-to-End Culture-QC and Lineage Conservation Audit

**Course:** Cell-Culture and Stem-Cell Laboratory Concepts (partial version 0.2.0; unreviewed and formative-only). **Status:** original quantitative instructional reading; provides no clinical release specification or regulatory authorization.

## 1. End-to-End Conservation and Scaling Chain

Across Weeks 1–13, every laboratory measurement and quality-control gate obeys explicit conservation or equilibrium laws rather than isolated heuristics:
1. **Aseptic & sampling uncertainty:** Downflow channel Reynolds number ($Re < 2100$) preserves laminar streamlines, while Poisson counting CV ($1/\sqrt{N}$) sets the floor on hemocytometer concentration precision before growth balances begin.
2. **Lineage & buffer balances:** Seeded-to-harvested viable cell counts conserve cumulative doublings ($\text{PDL}_{k+1} = \text{PDL}_k + \log_2(N_f/N_0)$), while open gas-liquid equilibration sets $\text{pH} = \text{p}K_a' + \log_{10}([\text{HCO}_3^-]/(K_H p_{\text{CO}_2}))$.
3. **Diffusion, authentication & recovery:** Clump geometry trades dissociation stress against oxygen diffusion ($R_{\max} = 10^4\sqrt{6D_{O_2}C_0/q_{O_2}}$), molecular/genomic QC balances Bayesian prevalence weighting against mosaic sample size, and cryopreservation balances osmotic dehydration against intracellular ice.

## 2. Asymptotic Limiting Checks

Every algebraic laboratory equation can be sanity-checked at its physical limits:
- **Zero metabolic demand ($q_{O_2} \to 0$):** $R_{\max} \to \infty$ (diffusion imposes no size ceiling without consumption).
- **Zero prior prevalence ($\pi \to 0$):** $\text{PPV} \to 0$ and $P_{\text{res}} = 1 - \text{NPV} \to 0$ (all positive screens are false positives, and no false negatives occur).
- **Extreme cooling rates ($B \to 0$ or $B \to \infty$):** $R_{\text{thaw}} = e^{-\alpha/B - \beta B} \to 0$ on both branches, bracketing the unique optimum $B^* = \sqrt{\alpha/\beta}$.
- **Infinite hypertonic osmolality ($\Pi \to \infty$):** Boyle–van 't Hoff volume $V/V_0 \to v_b$ rather than zero.

## 3. Worked Example: Integrated Synthetic Audit

Check a coupled synthetic run with $C_0 = 0.210\text{ mM}$, $q_{O_2} = 5.25 \times 10^{-2}\text{ mM/s}$, $[\text{HCO}_3^-] = 26.0\text{ mM}$, $p_{\text{CO}_2} = 0.0520\text{ atm}$, $N_0 = 1.60 \times 10^5$, $N_f = 2.56 \times 10^6$, $25/26$ STR alleles, and cryo parameters $\alpha = 0.12$, $\beta = 0.060$ at $B = 1.20\text{ }^\circ\text{C/min}$:
1. $R_{\max} = 10^4\sqrt{6(2.00 \times 10^{-5})(0.210)/0.0525} = 219.1\text{ }\mu\text{m}$.
2. $\text{pH} = 6.10 + \log_{10}(26.0 / (30.0 \times 0.0520)) = 7.322$.
3. $\Delta\text{PDL} = \log_2(16) = 4.00$; $S_{\text{Tanabe}} = 50/52 = 0.9615$; $R_{\text{thaw}} = \exp(-0.100 - 0.072) = 0.8420$.

## 4. Model Assumptions and Scope Boundaries

Chaining lumped analytical models propagates input errors additively in logarithmic or quadratic form; uncalibrated pipetting bias or correlated incubator drift degrades downstream predictions simultaneously. All figures are synthetic pedagogical exercises.
