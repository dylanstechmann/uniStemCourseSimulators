# Cumulative Quantitative Synthesis: Coupled Receptor, Clearance, and Turnover Conservation

**Course:** Pharmacology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic quantitative reading with no therapeutic, clinical, or regulatory claims.

## 1. End-to-End Quantitative Chain Across Scales

Quantitative pharmacology integrates four mathematical layers into one dimensionally consistent chain: (1) ionization and pH-partitioning governing free unionized transfer across barriers, (2) linear or saturable compartmental mass balance governing unbound steady-state concentration $C_{u,\text{ss}}$ and bi-exponential $\text{AUC}$, (3) equilibrium or operational receptor occupancy mapping $C_{u,\text{ss}}$ onto receptor activation $\theta$ or $E$, and (4) indirect-response turnover ($k_{\text{in}}/k_{\text{out}}$) propagating receptor drive into downstream state variables $R_{\text{ss}}$.

Checking limiting cases and dimensional units prevents silent algebra errors. In every linear compartmental balance, $\text{AUC}_{0\to\infty} = M_0/CL$ must stay independent of distribution volume $V_{\text{ss}}$, unbound steady-state concentration $C_{u,\text{ss}} = R_0 / CL_{\text{int}}$ in low-extraction chambers must stay independent of plasma-protein free fraction $f_u$, and reversible DDI exposure ratio $\text{AUCR}$ must obey $1 \le \text{AUCR} \le 1/(1 - f_m)$.

## 2. Multi-Layer Conservation Audit

When evaluating coupled synthetic perturbations, propagate changes sequentially rather than guessing signs:
1. If an enzyme inhibitor reduces metabolic clearance along fraction $f_m$ by factor $(1 + [I]_u/K_i)$, total clearance drops by $1/\text{AUCR}$, scaling $C_{u,\text{ss}}$ upward by $\text{AUCR}$.
2. Passing elevated $C_{u,\text{ss}}' = \text{AUCR} \cdot C_{u,\text{ss}}$ into a Hill response curve shifts effect nonlinearly: near saturation ($C_{u,\text{ss}} \gg \text{EC}_{50}$), response barely rises; near the steep inflection ($C_{u,\text{ss}} \approx \text{EC}_{50}$) with $n_H > 1$, small exposure jumps produce large downstream shifts.
3. Passing receptor drive into an indirect-response turnover system shifts steady state $R_{\text{ss}}$ on timescale $1/k_{\text{out}}$ independent of central half-life $t_{1/2}$ whenever $k_{\text{out}} \ll k_e$.

## 3. Worked Example: End-to-End Synthetic Chain

Consider a synthetic chamber with $V_1 = 10.0\text{ L}$, $k_{12} = 0.60\text{ h}^{-1}$, $k_{21} = 0.40\text{ h}^{-1}$, $CL = 8.0\text{ L/h}$, $f_u = 0.25$, and steady inflow $R_0 = 120.0\text{ nmol/h}$. First, $V_{\text{ss}} = 10.0(1 + 0.60/0.40) = 25.0\text{ L}$ and $C_{u,\text{ss}} = 0.25(120.0/8.0) = 3.75\text{ nM}$. Passing $C_{u,\text{ss}}$ into a Hill receptor with $\text{EC}_{50} = 1.25\text{ nM}$ and $n_H = 2.0$ yields fractional activation:

$$\frac{E}{E_{\max}} = \frac{3.75^2}{1.25^2 + 3.75^2} = \frac{9.0}{1.0 + 9.0} = 0.900.$$

If a reversible inhibitor ($[I]_u/K_i = 4.0$, $f_m = 0.60$) is co-applied, $\text{AUCR} = 1 / (0.60/5.0 + 0.40) = 1.923$, elevating $C_{u,\text{ss}}'$ to $7.212\text{ nM}$ and driving activation to $0.971$.

## 4. Model Assumptions and Scope Boundaries

End-to-end linear chaining assumes unsaturated binding at target sites ($[R]_T \ll K_d$), non-saturable elimination ($C \ll K_m$), and constant turnover parameters ($k_{\text{in}}, k_{\text{out}}$). All calculations represent abstract synthetic systems with zero clinical or regulatory validity.
