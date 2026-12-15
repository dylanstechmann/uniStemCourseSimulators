# Cumulative Quantitative Synthesis: Coupled Transport, Sorption, Clearance, and Assay Quality

**Course:** Tissue-Engineered Systems for Drug Discovery (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial, human dosing, regulatory approval, or commercialization claims.

## 1. End-to-End Quantitative Chaining in a Synthetic Gut–Liver MPS

Real microphysiological platforms chain fluidics, hydrogel oxygenation, polymer sorption, barrier transport, enzymatic clearance, and statistical detection into a single physical pipeline. Propagating outputs sequentially from upstream geometry to downstream assay metrics reveals how small upstream errors compound:
1. **Fluidic conditioning & Peclet:** Flow $Q$, width $w$, and height $h$ set $\tau_w = 6\mu Q / (w h^2)$ and transverse Peclet $\text{Pe}_h = Q / (w D)$.
2. **Hydrogel oxygenation:** Gel thickness $L$ and respiration $R_{\max}$ fix $\text{Da} = R_{\max} L^2 / (D_{\text{eff}} C_0)$.
3. **PDMS free-fraction shift:** Polymer ratio $r_V$ and $K_{\text{PDMS}}$ transform nominal $C_{\text{nom}}$ into $C_{\text{free}} = f_{\text{free}} C_{\text{nom}}$.
4. **Barrier & hepatic clearance:** Sorption-corrected donor concentration drives receiver flux ($P_{\text{app}}$) and well-stirred vs. parallel-tube hepatic extraction ($E_H$).
5. **Statistical detectability:** Biological effect size vs. technical noise yields $Z' = 1 - 3(\sigma_p + \sigma_n)/|\mu_p - \mu_n|$.

## 2. Limiting Asymptotic Verification Checks

Before trusting any coupled numerical model, verify four exact asymptotic limits:
- **Zero-flow limit ($Q \to 0$):** $\tau_w \to 0$, residence time $\tau \to \infty$, and extraction ratio $E_H \to 1$ while total cleared mass rate $CL_H = Q E_H \to 0$.
- **Zero-thickness / infinite-diffusivity limit ($L \to 0$ or $D_{\text{eff}} \to \infty$):** $\text{Da} \to 0$ and Thiele effectiveness $\eta \to 1$.
- **Zero-sorption / glass-chip limit ($r_V \to 0$ or $K_{\text{PDMS}} \to 0$):** $f_{\text{free}} \to f_{u,\text{med}}$.
- **Low-extraction equivalence ($f_u CL_{\text{int}} \ll Q_H$):** Well-stirred and parallel-tube models converge to $CL_H \approx f_u CL_{\text{int}}$.

## 3. Worked Example: Synthetic Integrated Gut–Liver MPS Audit

Consider an integrated synthetic chip with $Q = 12.0\ \mu\text{L/min}$ ($w = 500\ \mu\text{m}$, $h = 100\ \mu\text{m}$, $\mu = 8.00 \times 10^{-4}\text{ Pa}\cdot\text{s}$), hydrogel $L = 150\ \mu\text{m}$ ($R_{\max} = 6.00 \times 10^{-3}\text{ mol}\cdot\text{m}^{-3}\cdot\text{s}^{-1}$, $D_{\text{eff}} = 1.80 \times 10^{-9}\text{ m}^2/\text{s}$, $C_0 = 0.200\text{ mol}/\text{m}^3$), $K_{\text{PDMS}} = 1.50$ ($r_V = 0.40$, $f_{u,\text{med}} = 1.0$), hepatic $f_u CL_{\text{int}} = 18.0\ \mu\text{L/min}$, and assay controls $\mu_p = 900$, $\mu_n = 100$, $\sigma_p = 50$, $\sigma_n = 30$:

1. **Shear & hypoxia:** $\tau_w = 0.1920\text{ Pa}$; $\text{Da} = \frac{6.00 \times 10^{-3}(1.50 \times 10^{-4})^2}{1.80 \times 10^{-9}(0.200)} = 0.3750$.
2. **Sorption correction:** $f_{\text{free}} = 1 / (1 + 1.50 \times 0.40) = 0.6250$, so $C_{\text{free}} = 0.6250\,C_{\text{nom}}$.
3. **Well-stirred clearance:** $\kappa = 18.0 / 12.0 = 1.50$, giving $E_{H,\text{WS}} = 1.50 / 2.50 = 0.6000$ ($CL_{H,\text{WS}} = 7.20\ \mu\text{L/min}$), whereas parallel-tube predicts $E_{H,\text{PT}} = 1 - e^{-1.50} = 0.7769$.
4. **Assay $Z'$:** $Z' = 1 - \frac{3(50 + 30)}{800} = 0.7000$.

## 4. Model Assumptions and Scope Boundaries

Chaining lumped algebraic equations assumes steady isothermal flow, negligible crosstalk between barrier degradation and hepatic enzyme kinetics, and exact parameter independence. This integrated audit serves purely for mathematical verification and establishes no clinical translation protocol, human dosing schedule, or regulatory submission evidence.
