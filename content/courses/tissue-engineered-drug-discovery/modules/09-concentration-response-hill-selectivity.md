# Concentration-Response Curves, Hill Kinetics, and Functional Selectivity Windows

**Course:** Tissue-Engineered Systems for Drug Discovery (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial, human dosing, regulatory approval, or commercialization claims.

## 1. Four-Parameter Hill/Emax Concentration–Response Modeling

Quantitative compound profiling in engineered tissue constructs maps graded functional or viability readouts $E(C)$ across logarithmic concentration series. The canonical four-parameter logistic (Hill/Emax) model relates response to free unbound compound concentration $C$:

$$E(C) = E_0 + \frac{(E_{\max} - E_0)\,C^n}{EC_{50}^n + C^n},$$

where $E_0$ is baseline vehicle response, $E_{\max}$ is asymptotic maximal response, $EC_{50}$ is the half-maximal effective concentration, and $n$ is the Hill slope coefficient. Rearranging into fractional effect $f_E = (E - E_0) / (E_{\max} - E_0)$ yields the linearizable logit relation:

$$\ln\left(\frac{f_E}{1 - f_E}\right) = n\,\ln(C) - n\,\ln(EC_{50}).$$

The steepness of the transition spans an $81$-fold concentration window between $10\%$ and $90\%$ maximal effect when $n = 1$ ($C_{90}/C_{10} = 9^{2/n} = 81^{1/n}$), narrowing to a $9$-fold switch-like transition at $n = 2$.

## 2. Unbound Concentration Correction and Apparent Potency Artifacts

In serum-supplemented culture media or PDMS devices, nominal added concentration $C_{\text{nom}}$ overestimates unbound active concentration $C_{\text{free}} = f_{\text{free,app}}\,C_{\text{nom}}$. Because receptor binding responds only to $C_{\text{free}}$, fitting the Hill curve against nominal $C_{\text{nom}}$ produces an artificially elevated apparent potency:

$$EC_{50,\text{nom}} = \frac{EC_{50,\text{true}}}{f_{\text{free,app}}}.$$

Ignoring $10\%$ unbound media fraction ($f_{u,\text{med}} = 0.10$) or $80\%$ PDMS sorption shifts apparent $EC_{50}$ upward by $5\times$ to $10\times$, creating false potency rankings between hydrophilic and lipophilic scaffold-tested analogues.

## 3. In Vitro Selectivity Index and Exposure-Duration Coupling

When comparing desired functional modulation ($EC_{50,\text{func}}$) against construct cytotoxicity ($IC_{50,\text{viab}}$, e.g., ATP or LDH release in a cardiac or hepatic MPS), the non-clinical **in vitro selectivity index** (SI) measures the separation between functional efficacy and cellular toxicity:

$$\text{SI} = \frac{IC_{50,\text{viab}}}{EC_{50,\text{func}}}.$$

Both endpoints should be evaluated on the same unbound concentration scale and over matched incubation durations, because cumulative cytotoxicity often scales with the time-concentration area under the curve ($\text{AUC} = \int_0^T C_{\text{free}}(t)\,dt$) rather than instantaneous $C_{\text{max}}$.

## 4. Worked Example: Synthetic Hill Potency, Span Ratio, and Free-Fraction Correction

Suppose a synthetic cardiomyocyte contractility assay yields baseline $E_0 = 10.0$ units, $E_{\max} = 90.0$ units, Hill slope $n = 1.50$, and nominal $EC_{50,\text{nom}} = 4.00\ \mu\text{M}$ in medium with overall free fraction $f_{\text{free,app}} = 0.250$, while companion viability shows $IC_{50,\text{nom}} = 120.0\ \mu\text{M}$:

1. **True unbound potency and toxicity:** $EC_{50,\text{true}} = 0.250 \times 4.00 = 1.00\ \mu\text{M}$, and $IC_{50,\text{true}} = 0.250 \times 120.0 = 30.0\ \mu\text{M}$, giving $\text{SI} = 30.0 / 1.00 = 30.0$.
2. **Response at $C_{\text{free}} = 2.00\ \mu\text{M}$:** $f_E = \frac{2.00^{1.50}}{1.00^{1.50} + 2.00^{1.50}} = \frac{2.8284}{3.8284} = 0.7388$, so $E = 10.0 + 80.0(0.7388) = 69.10$ units.
3. **Transition span:** $C_{90}/C_{10} = 81^{1/1.50} = 81^{2/3} = 18.72$.

## 5. Model Assumptions and Scope Boundaries

The static Hill equation assumes rapid reversible binding equilibrium, monotonic response without bell-shaped hormesis or receptor desensitization, and constant cell viability across the functional readout window. All selectivity indices are strictly non-clinical in vitro benchmarks and provide no therapeutic-index, human dosing, or clinical safety assertions.
