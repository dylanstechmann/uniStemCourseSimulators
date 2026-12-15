# Cumulative Quantitative Synthesis: End-to-End Structure–Property–Activity Audit in Synthetic Lead Series

**Course:** Medicinal Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, synthesis-recipe, or dosing claims.

## 1. Chaining Biochemical Assays, Ionization, and ADME Balances

An end-to-end medicinal chemistry audit traces raw experimental observables through coupled thermodynamic, physical organic, and clearance equations without dropping units or standard-state conventions:

1. **Assay $\to$ Thermodynamics $\to$ Efficiency:**
   $$\text{IC}_{50}, [S], K_m \xrightarrow{\text{Cheng–Prusoff}} K_i \xrightarrow{R T \ln K_i} \Delta G^\circ_{\text{bind}} \xrightarrow{/N_{\text{HA}}} \text{LE}.$$
2. **Ionization $\to$ Lipophilicity $\to$ LLE & Solubility:**
   $$\log P, \text{p}K_a, \text{pH} \xrightarrow{\text{Henderson–Hasselbalch}} \log D_{7.4} \xrightarrow{\text{p}K_i - \log D_{7.4}} \text{LLE}.$$
3. **Depletion $\to$ Unbound Clearance $\to$ Well-Stirred Extraction:**
   $$t_{1/2}, C_{\text{prot}}, f_{u,\text{inc}} \xrightarrow{1000\ln 2/(t_{1/2} C_{\text{prot}} f_{u,\text{inc}})} CL_{\text{int,u}} \xrightarrow{SF, f_{u,b}, Q_H} E_H = \frac{f_{u,b}\,CL_{\text{int,u,liver}}}{Q_H + f_{u,b}\,CL_{\text{int,u,liver}}}.$$

Every handoff preserves strict dimensional integrity: $\text{nM}$ must convert to $\text{M}$ inside $\Delta G^\circ$ and $\text{p}K_i$, and $\mu\text{L}\cdot\text{min}^{-1}\cdot\text{mg}^{-1}$ must convert via physiological microsomal protein scaling factors before entering $E_H$.

## 2. Asymptotic Limiting Regimes Across Coupled Equations

Checking extreme asymptotic limits immediately catches algebraic inversions and unit errors:
- **Zero-substrate limit ($[S] \ll K_m$):** Competitive $\text{IC}_{50} \to K_i$, whereas uncompetitive $\text{IC}_{50} \to \infty$ because no $E\cdot S$ complex forms.
- **Extreme ionization ($|\text{pH} - \text{p}K_a| \gg 2$):** A monoprotic base at $\text{pH} \ll \text{p}K_a$ loses $1.0$ unit of $\log D$ per pH unit, whereas at $\text{pH} \gg \text{p}K_a$ it becomes completely neutral ($\log D \to \log P$).
- **High-extraction ceiling ($f_{u,b} CL_{\text{int,u,liver}} \gg Q_H$):** Hepatic extraction saturates at $E_H \to 1$ (flow-limited clearance), so further lowering $CL_{\text{int,u}}$ yields little improvement in $F_H$ until $f_{u,b} CL_{\text{int,u,liver}}$ drops near or below $Q_H$.
- **High-concentration covalent saturation ($[I] \gg K_I$):** $k_{\text{obs}} \to k_{\text{inact}}$ rather than growing linearly without bound.

## 3. Worked Example: Complete Synthetic Candidate Audit

Consider a basic synthetic analog ($N_{\text{HA}} = 26$, $\log P = 3.60$, $\text{p}K_a = 8.40$) evaluated at $298.15\text{ K}$ and $\text{pH} = 7.40$ with $\text{IC}_{50} = 50.0\text{ nM}$ at $[S] = 4.0\,K_m$, microsomal $t_{1/2} = 46.21\text{ min}$ at $C_{\text{prot}} = 0.50\text{ mg/mL}$ and $f_{u,\text{inc}} = 0.50$, liver scaling factor $SF = 1.80\ (\text{mL}/\text{kg})/(\mu\text{L}\cdot\text{min}^{-1}\cdot\text{mg}^{-1})$, $f_{u,b} = 0.100$, and $Q_H = 20.0\text{ mL}/(\text{min}\cdot\text{kg})$:

1. **Competitive $K_i$ and $\Delta G^\circ$:** $K_i = \frac{50.0}{1 + 4.0} = 10.0\text{ nM}$ ($\text{p}K_i = 8.000$), $\Delta G^\circ = -45.66\text{ kJ/mol}$, $\text{LE} = \frac{1.36426 \times 8.000}{26} = 0.4198$.
2. **Distribution and LLE:** $\log D_{7.4} = 3.60 - \log_{10}(1 + 10^{1.0}) = 2.5586$, giving $\text{LLE} = 8.000 - 2.5586 = 5.441$.
3. **Clearance cascade:** $CL_{\text{int,u}} = \frac{1000 \ln 2}{46.21 \times 0.50 \times 0.50} = 60.00\ \mu\text{L}\cdot\text{min}^{-1}\cdot\text{mg}^{-1}$, so $CL_{\text{int,u,liver}} = 1.80 \times 60.00 = 108.0\text{ mL}/(\text{min}\cdot\text{kg})$, yielding $E_H = \frac{0.100 \times 108.0}{20.0 + 10.80} = 0.3506$ ($F_H = 0.6494$).

## 4. Model Assumptions and Scope Boundaries

Chaining equilibrium $K_i$ into lumped well-stirred $E_H$ ignores slow-binding kinetics, active hepatic uptake transporters, and non-CYP elimination routes. All metrics represent synthetic nonclinical auditing frameworks without human pharmacokinetic, regulatory, or dosing validity.
