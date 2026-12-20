# Concentration-Response Curves, Hill Kinetics, and Functional Selectivity Windows

**Course:** Tissue-Engineered Systems for Drug Discovery (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial, human dosing, regulatory approval, or commercialization claims.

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

## 4. First-Principles Derivation: Four-Parameter Hill Inflection, Unbound $p\text{EC}_{50,u}$, Selectivity Margins, and AUC Cytotoxicity Shift

### 4.1 Four-Parameter Hill Curve, Log-Axis Inflection Slope, and Asymmetric Quantile Span

For concerted $n$-site binding $R + n L \rightleftharpoons RL_n$ with macroscopic dissociation constant $K_d^n = [R] C^n / [RL_n]$ and total receptor pool $R_T = [R] + [RL_n]$, mass conservation yields fractional occupancy $f_E(C) = C^n / (K_d^n + C^n)$. Mapping occupancy linearly onto an observable readout between vehicle baseline $E_0$ and saturating asymptote $E_{\max}$ gives the 4PL Hill curve with $EC_{50} = K_d$. Let $x = \ln(C / EC_{50})$, so $C^n / EC_{50}^n = e^{nx}$ and:

$$f_E(x) = \frac{e^{nx}}{1 + e^{nx}} = \frac{1}{1 + e^{-nx}}.$$

Differentiating twice with respect to $x = \ln C$ gives the log-concentration slope and curvature:

$$\frac{d f_E}{dx} = n\,f_E(1 - f_E), \qquad \frac{d^2 f_E}{dx^2} = n^2\,f_E(1 - f_E)(1 - 2 f_E).$$

Setting $\frac{d^2 f_E}{dx^2} = 0$ proves that the unique inflection point lies at $f_E = 1/2$ ($C = EC_{50}$), where the maximal slope equals $n/4$ per natural log unit (or $\frac{n\ln 10}{4} \approx 0.5756\,n$ per log-10 decade). Inverting $f_E = q$ yields $C_q = EC_{50}\left(\frac{q}{1 - q}\right)^{1/n}$, so the ratio between any symmetric quantiles $q$ and $1 - q$ is $C_q / C_{1-q} = \left(\frac{q}{1 - q}\right)^{2/n}$; at $q = 0.90$, $C_{90}/C_{10} = 9^{2/n} = 81^{1/n}$. Note that in intracellular signaling cascades, downstream amplification or receptor reserve can produce steep operational Hill slopes ($n > 1$) even for monomeric $1:1$ receptor binding.

### 4.2 Unbound Potency ($p\text{EC}_{50,u}$) and Multi-Module Selectivity Margin

Expressing unbound potency on the negative decimal logarithm scale ($p\text{EC}_{50,u} = -\log_{10}(\text{EC}_{50,u}/\text{M})$) transforms multiplicative free-fraction corrections $EC_{50,u} = f_{\text{free,app}}\,EC_{50,\text{nom}}$ into an additive offset:

$$p\text{EC}_{50,u} = p\text{EC}_{50,\text{nom}} - \log_{10}(f_{\text{free,app}}) = p\text{EC}_{50,\text{nom}} + \log_{10}\!\left(\frac{1}{f_{u,\text{med}}} + K_{\text{PDMS}}\,r_V\right).$$

Because $0 < f_{\text{free,app}} \le 1$, neglecting protein binding or PDMS sorption always biases $p\text{EC}_{50,\text{nom}}$ downward (falsely weak potency) by $|\log_{10}(f_{\text{free,app}})|$ log units.

In a two-tissue MPS screen pairing a target functional module (unbound potency $EC_{50,u}$, Hill slope $n_{\text{func}}$) against an off-target viability module (unbound cytotoxicity $IC_{50,u}$, Hill slope $n_{\text{tox}}$), the midpoint selectivity ratio $\text{SI}_{50} = IC_{50,u}/EC_{50,u}$ alone does **not** guarantee a clean working window if either curve is shallow! Evaluating the ratio of $10\%$ off-target toxicity ($IC_{10,u} = IC_{50,u}\,9^{-1/n_{\text{tox}}}$) to $90\%$ target efficacy ($EC_{90,u} = EC_{50,u}\,9^{+1/n_{\text{func}}}$) yields the **slope-corrected in vitro selectivity window**:

$$\mathcal{M}_{90/10} = \frac{IC_{10,u}}{EC_{90,u}} = \text{SI}_{50}\cdot 9^{-\left(\frac{1}{n_{\text{func}}} + \frac{1}{n_{\text{tox}}}\right)}.$$

When $n_{\text{func}} = n_{\text{tox}} = 1$, $9^{-2} = 1/81$: achieving $\mathcal{M}_{90/10} \ge 1$ requires $\text{SI}_{50} \ge 81$, whereas steeper cooperative curves ($n_{\text{func}} = n_{\text{tox}} = 2$) require only $\text{SI}_{50} \ge 9$. Furthermore, if target and off-target assays run in different chip polymers or media ($f_{\text{free,func}} \neq f_{\text{free,tox}}$), nominal $\text{SI}_{\text{nom}}$ is distorted by the free-fraction ratio $f_{\text{free,func}}/f_{\text{free,tox}}$.

### 4.3 Time-Dependent Cytotoxicity and Cumulative $\text{AUC}$ Shift

While rapid reversible signaling equilibrates within minutes, cell death reflects cumulative injury over assay duration $T$. Model viable cell fraction $S(t) = N(t)/N_0$ under a concentration-dependent hazard rate $k_d(C_u) = k_{\max}\,\frac{C_u^m}{K_c^m + C_u^m}$:

$$\frac{dS}{dt} = -k_d(C_u(t))\,S(t) \implies S(T) = \exp\!\left(-\int_0^T k_d(C_u(t))\,dt\right).$$

In the sub-saturating power-law regime ($C_u \ll K_c$), $k_d(C_u) \approx (k_{\max}/K_c^m)\,C_u^m$. Setting $S(T) = 0.50$ under constant unbound exposure $C_u$ gives $\frac{k_{\max}}{K_c^m} C_u^m T = \ln 2$, proving that apparent cytotoxic potency shifts leftward with incubation duration $T$:

$$IC_{50,\text{viab}}(T) = K_c\left(\frac{\ln 2}{k_{\max}\,T}\right)^{1/m} \propto T^{-1/m}.$$

For linear hazard kinetics ($m = 1$), cytotoxicity follows **Haber's law**, where viability depends solely on cumulative unbound exposure $\text{AUC}_u = \int_0^T C_u(t)\,dt$: doubling exposure time $T$ halves $IC_{50,\text{viab}}$ identically! Consequently, comparing an acute $2\text{ h}$ functional $EC_{50}$ against a chronic $48\text{ h}$ cytotoxicity $IC_{50}$ can compress $\text{SI}$ by an order of magnitude purely due to exposure-duration mismatch.

## 5. Worked Example: Synthetic Hill Potency, $p\text{EC}_{50,u}$, Selectivity Window, and Duration Shift

Suppose a synthetic cardiomyocyte contractility assay yields baseline $E_0 = 10.0$ units, $E_{\max} = 90.0$ units, Hill slope $n = 1.50$, and nominal $EC_{50,\text{nom}} = 4.00\ \mu\text{M}$ in medium with overall free fraction $f_{\text{free,app}} = 0.250$, while companion viability ($n_{\text{tox}} = 1.50$, $24\text{ h}$ incubation) shows $IC_{50,\text{nom}} = 120.0\ \mu\text{M}$:

1. **True unbound potency and $p\text{EC}_{50,u}$:** $EC_{50,\text{true}} = 0.250 \times 4.00 = 1.00\ \mu\text{M} = 1.00 \times 10^{-6}\text{ M}$, so $p\text{EC}_{50,u} = 6.000$ (versus biased nominal $p\text{EC}_{50,\text{nom}} = 5.398$, a $0.602$ log-unit underprediction). Companion $IC_{50,\text{true}} = 0.250 \times 120.0 = 30.0\ \mu\text{M}$, giving $\text{SI}_{50} = 30.0 / 1.00 = 30.0$.
2. **Response at $C_{\text{free}} = 2.00\ \mu\text{M}$:** $f_E = \frac{2.00^{1.50}}{1.00^{1.50} + 2.00^{1.50}} = \frac{2.8284}{3.8284} = 0.7388$, so $E = 10.0 + 80.0(0.7388) = 69.10$ units.
3. **Transition span and $\mathcal{M}_{90/10}$ margin:** $C_{90}/C_{10} = 81^{1/1.50} = 18.72$. The slope-corrected margin between $IC_{10,u}$ and $EC_{90,u}$ is $\mathcal{M}_{90/10} = 30.0 \times 9^{-(2/1.50)} = 30.0 / 18.72 = 1.602$ (a modest clean working gap despite $\text{SI}_{50} = 30$).
4. **Exposure-duration shift ($m = 1$):** Extending viability incubation $3$-fold from $24\text{ h}$ to $72\text{ h}$ under Haber's law lowers $IC_{50,\text{viab}}$ from $30.0\ \mu\text{M}$ to $10.0\ \mu\text{M}$, dropping $\text{SI}_{50}$ from $30.0$ to $10.0$ and collapsing $\mathcal{M}_{90/10}$ below $1$ ($0.534$).

## 6. Quantitative Scaling & Regime Comparison Table

| Concentration–Response Regime | Controlling Parameter / Criterion | Scaling Law | Screening Interpretation |
| --- | --- | --- | --- |
| Classical Michaelis–Langmuir | $n = 1.0$ | $C_{90}/C_{10} = 81$, max slope $0.576/\text{decade}$ | Broad two-decade transition; needs $\text{SI}_{50} \ge 81$ for non-overlapping $90/10$ window |
| Cooperative / ultrasensitive | $n = 2.0\text{–}4.0$ | $C_{90}/C_{10} = 81^{1/n} \approx 9.0\text{–}3.0$ | Steep switch-like activation; narrow $\mathcal{M}_{90/10}$ threshold requirement |
| Shallow heterogeneous response | $n < 0.7$ | $C_{90}/C_{10} > 530$ | Suggests mixed subpopulations, dual targets, or slow diffusive penetration |
| Sorption / protein-bound nominal fit | $f_{\text{free,app}} \ll 1$ | $p\text{EC}_{50,u} = p\text{EC}_{50,\text{nom}} - \log_{10}(f_{\text{free,app}})$ | Rightward nominal shift; distorts SAR across $\log P$ series |
| Linear-hazard cumulative toxicity | $m = 1$, $C_u \ll K_c$ | $IC_{50}(T) \propto T^{-1}$ ($\text{AUC}_u = \text{const}$) | Chronic $72\text{ h}$ viability appears much more toxic than acute $4\text{ h}$ readout |
| Threshold / $C_{\max}$-driven injury | $m \gg 1$ or rapid saturation | $IC_{50}(T) \propto T^{-1/m}$ (weak $T$ dependence) | Toxicity triggered primarily when peak $C_u$ exceeds $K_c$ |

## 7. Model Breakdown & Experimental Confounders

Static four-parameter Hill fits and midpoint selectivity ratios fail under five frequent assay confounders:

1. **Bell-shaped (hormetic) and biphasic curves:** High-concentration compound precipitation, micelle formation, or secondary off-target cytotoxicity causes responses to peak and fall back down, biasing unconstrained 4PL $E_{\max}$ and $EC_{50}$ estimates unless cytotoxic concentrations are masked out.
2. **Compound insolubility ceiling:** When nominal top concentrations exceed kinetic aqueous solubility $S_{\text{aq}}$, actual $C_{\text{free}}$ plateaus while nominal $x$-values keep rising, flattening the apparent Hill slope ($n_{\text{app}} < 1$) and inflating $EC_{50,\text{nom}}$.
3. **Time-varying concentration decay in static wells:** Rapid hepatocyte metabolism or progressive PDMS sorption lowers $C_u(t)$ during multi-day incubations, making nominal-dose $\text{AUC}$ overestimate true exposure and obscuring Haber's-law scaling.
4. **Receptor desensitization and irreversible covalent binding:** Internalization or covalent target modification breaks reversible binding equilibrium, causing potency and $E_{\max}$ to drift monotonically with pre-incubation time rather than obeying a static Hill isotherm.
5. **Non-operational scope boundaries:** All potency, selectivity-window, and cytotoxicity-shift metrics are strictly non-clinical in vitro benchmarks and provide no clinical therapeutic-index, human dosing, clinical trial, or FDA/EMA regulatory safety assertions.
