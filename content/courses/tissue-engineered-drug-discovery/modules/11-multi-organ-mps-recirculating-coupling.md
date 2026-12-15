# Multi-Organ MPS Coupling and Recirculating Compartment Mass Balances

**Course:** Tissue-Engineered Systems for Drug Discovery (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial, human dosing, regulatory approval, or commercialization claims.

## 1. Recirculating Loop Dynamics and Reservoir Dilution Buffering

Single-pass perfusion captures local extraction across one organ module, whereas **closed-loop recirculating MPS** connect gut, liver, kidney, and target parenchymal chambers via a shared reservoir of volume $V_{\text{res}}$ circulating at total flow $Q_{\text{tot}}$. Suppose a well-mixed recirculating system has total fluid volume $V_{\text{sys}} = V_{\text{res}} + \sum_i V_i$ and a hepatic clearance chamber with single-pass clearance $CL_H = Q_H E_H$ (and optionally renal clearance $CL_R$). Assuming rapid loop mixing compared to clearance timescale ($V_{\text{sys}} / CL_{\text{tot}} \gg V_{\text{sys}} / Q_{\text{tot}}$), systemic parent concentration decays exponentially from initial concentration $C_0$:

$$V_{\text{sys}}\,\frac{dC_P}{dt} = -(CL_H + CL_R)\,C_P \implies C_P(t) = C_0\,\exp\left(-k_{\text{elim}}\,t\right), \qquad k_{\text{elim}} = \frac{CL_H + CL_R}{V_{\text{sys}}}, \qquad t_{1/2} = \frac{\ln(2)\,V_{\text{sys}}}{CL_H + CL_R}.$$

Notice the critical role of **system fluid volume $V_{\text{sys}}$**: inflating $V_{\text{res}}$ to simplify robotic pipetting proportionally slows $k_{\text{elim}}$ and lengthens $t_{1/2}$, masking rapid hepatic turnover unless $V_{\text{sys}}$ is tightly minimized.

## 2. Coupled Parent-to-Metabolite Prodrug Activation Balance

Many drug-discovery toxicity screens require hepatic bioactivation of parent compound $P$ into an active or reactive metabolite $M$ (with stoichiometric conversion fraction $f_m$ of hepatic clearance) that then acts on a downstream cardiac or neural module, while $M$ is itself cleared at rate $CL_M$. Solving the coupled linear ODEs ($C_M(0) = 0$, $k_P = CL_H / V_{\text{sys}}$, $k_M = CL_M / V_{\text{sys}}$, $k_P \neq k_M$) yields the metabolite trajectory:

$$\frac{dC_M}{dt} = f_m\,k_P\,C_P(t) - k_M\,C_M(t) \implies C_M(t) = C_0\,\frac{f_m\,k_P}{k_M - k_P}\left(e^{-k_P t} - e^{-k_M t}\right).$$

Metabolite concentration peaks at $t_{\text{peak}} = \frac{\ln(k_M / k_P)}{k_M - k_P}$, reaching peak magnitude:

$$C_{M,\text{peak}} = C_0\,f_m\,\left(\frac{k_P}{k_M}\right)^{\frac{k_M}{k_M - k_P}}.$$

Both $t_{\text{peak}}$ and $C_{M,\text{peak}}$ depend sensitively on the clearance ratio $k_M / k_P$ and total reservoir volume $V_{\text{sys}}$ (because $t_{\text{peak}} \propto V_{\text{sys}}$ while $C_{M,\text{peak}}$ is invariant to $V_{\text{sys}}$ when $C_0$ and $CL_i$ are fixed).

## 3. Flow-Partitioning Stability in Parallel Branches

When $Q_{\text{tot}}$ splits across parallel liver ($Q_H$) and kidney ($Q_K$) branches, flow partitioning $f_{Q,H} = R_K / (R_H + R_K)$ is governed by Poiseuille hydraulic resistances $R_i = 12\mu L_i / (w_i h_i^3)$. Small height variations ($\Delta h$) or partial bubble occlusion shift $f_{Q,H}$ nonlinearly, altering downstream metabolite delivery.

## 4. Worked Example: Synthetic Recirculating Prodrug-Metabolite Coupling

Consider a recirculating two-organ chip ($V_{\text{sys}} = 2.00\text{ mL} = 2000\ \mu\text{L}$) dosed at $C_0 = 10.0\ \mu\text{M}$ parent $P$, with hepatic conversion $CL_H = 10.0\ \mu\text{L/min}$ ($f_m = 0.800$) and downstream metabolite clearance $CL_M = 30.0\ \mu\text{L/min}$:

1. **Elimination rate constants:** $k_P = 10.0 / 2000 = 0.00500\text{ min}^{-1}$ ($t_{1/2,P} = 138.6\text{ min}$) and $k_M = 30.0 / 2000 = 0.01500\text{ min}^{-1}$.
2. **Peak metabolite time:** $t_{\text{peak}} = \frac{\ln(0.01500 / 0.00500)}{0.01500 - 0.00500} = \frac{\ln(3)}{0.0100} = 109.9\text{ min}$.
3. **Peak metabolite concentration:** At $t_{\text{peak}}$, $C_M(t_{\text{peak}}) = 10.0 \times \frac{0.800 \times 0.00500}{0.0100}\left(e^{-0.5493} - e^{-1.6479}\right) = 4.00(0.5774 - 0.1925) = 1.540\ \mu\text{M}$.

## 5. Model Assumptions and Scope Boundaries

The lumped ODE system assumes well-mixed reservoir equilibration on timescales shorter than $1/k_P$, linear clearance without enzyme saturation, and zero PDMS sorption. These coupled trajectories model synthetic microfluidic loops only and do not predict human plasma pharmacokinetics or clinical dosing schedules.
