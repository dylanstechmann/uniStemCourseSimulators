# Capstone Worked Example (Separate from Learner Guide)

This worked example uses only `synthetic-original` inputs from `assignments/capstone-rehearsal.csv` and summarizes verified outputs for `assignments/capstone-candidates.csv`. Every arithmetic step and unit conversion is documented explicitly so learners can audit their spreadsheets or Python scripts independently. This material belongs to an AI-assisted personal hobby and learning open-source STEM project; it is unreviewed, formative-only, and strictly non-operational. Passing these five algebraic screens confers NO ISO 10218 or ISO/TS 15066 cobot safety certification, NO functional-safety STO/SLS sign-off, NO physical robot actuation authorization, no academic credit, and no HR credentialing.

## Screening thresholds summary

1. **Link 1 — Control stability & QP latency (`control_margins`):** $\tau_{\mathrm{eff}} = T_s / 2 + \tau_{\mathrm{comp}}$, $\mathrm{PM}_{\mathrm{eff}} = \mathrm{PM}_0 - \omega_c \tau_{\mathrm{eff}} (180 / \pi) \ge 40.0^\circ$ **and** $u_{\mathrm{QP}} = 100\,t_{\mathrm{qp}} / T_s \le 70.0\%$.
2. **Link 2 — Steady-state Kalman estimation (`estimation`):** $L_\infty = -a_e + \sqrt{a_e^2 + q_w / r_v} \ge 10.0\ \mathrm{s^{-1}}$ **and** $\sigma_x = \sqrt{r_v L_\infty} \le 1.50\ \mathrm{mm}$.
3. **Link 3 — Compliant contact & damping (`compliance`):** $K_{\mathrm{eq}} = K_v K_e / (K_v + K_e)$, $F_{\mathrm{ss}} = K_{\mathrm{eq}} x_d \le 25.0\ \mathrm{N}$ **and** $\zeta_{\mathrm{imp}} = B_v / (2\sqrt{M_x K_v}) \ge 0.700$.
4. **Link 4 — Grasp friction cone & coupled torque (`grasp_actuation`):** $\mathrm{SF}_{\mathrm{slip}} = \mu_s F_n / F_t \ge 1.50$ **and** $\tau_{\mathrm{req}} = \tau_{\mathrm{ext}} + L_{\mathrm{arm}} F_{\mathrm{ss}}$, $u_\tau = 100\,\tau_{\mathrm{req}} / \tau_{\max} \le 80.0\%$.
5. **Link 5 — Synthetic QDD BOM & torque density (`economics`):** $C_{\mathrm{BOM}} = C_{\mathrm{qdd\_act}} + C_{\mathrm{sensors}} + C_{\mathrm{compute}} + C_{\mathrm{struct}} \le 950.0\ \mathrm{CU}$ **and** $\rho_\tau = \tau_{\max} / m_{\mathrm{arm}} \ge 4.00\ \mathrm{N\cdot m/kg}$.

## Rehearsal candidate R_MAN_1

Inputs: $\omega_c = 25.0\ \mathrm{rad/s}$, $\mathrm{PM}_0 = 60.0^\circ$, $T_s = 4.00\ \mathrm{ms}$, $\tau_{\mathrm{comp}} = 3.00\ \mathrm{ms}$, $t_{\mathrm{qp}} = 2.00\ \mathrm{ms}$, $a_e = 5.00\ \mathrm{s^{-1}}$, $q_w = 30.00\ \mathrm{mm^2/s}$, $r_v = 0.0500\ \mathrm{mm^2\cdot s}$, $M_x = 2.00\ \mathrm{kg}$, $K_v = 800.0\ \mathrm{N/m}$, $B_v = 64.0\ \mathrm{N\cdot s/m}$, $K_e = 2400.0\ \mathrm{N/m}$, $x_d = 25.0\ \mathrm{mm}$, $F_n = 20.0\ \mathrm{N}$, $F_t = 6.00\ \mathrm{N}$, $\mu_s = 0.600$, $L_{\mathrm{arm}} = 0.300\ \mathrm{m}$, $\tau_{\mathrm{ext}} = 2.50\ \mathrm{N\cdot m}$, $\tau_{\max} = 10.0\ \mathrm{N\cdot m}$, $C_{\mathrm{BOM}} = 360 + 210 + 140 + 110 = 820.0\ \mathrm{CU}$, $m_{\mathrm{arm}} = 2.00\ \mathrm{kg}$.

- **Link 1 (`control_margins`):** $\tau_{\mathrm{eff}} = 2.00 + 3.00 = 5.00\ \mathrm{ms}$ ($0.00500\ \mathrm{s}$):
  $$
  \mathrm{PM}_{\mathrm{eff}} = 60.0 - 25.0(0.00500)\frac{180}{\pi} = 60.0 - 7.16 = 52.84^\circ \quad (\text{pass}), \qquad u_{\mathrm{QP}} = 100\frac{2.00}{4.00} = 50.0\% \quad (\text{pass}).
  $$
- **Link 2 (`estimation`):** $a_e^2 + q_w / r_v = 25.0 + 600.0 = 625.0$:
  $$
  L_\infty = -5.00 + 25.0 = 20.00\ \mathrm{s^{-1}} \quad (\text{pass}), \qquad \sigma_x = \sqrt{0.0500 \times 20.00} = 1.000\ \mathrm{mm} \quad (\text{pass}).
  $$
- **Link 3 (`compliance`):** $K_{\mathrm{eq}} = 600.0\ \mathrm{N/m}$:
  $$
  F_{\mathrm{ss}} = 600.0(0.0250) = 15.00\ \mathrm{N} \quad (\text{pass}), \qquad \zeta_{\mathrm{imp}} = \frac{64.0}{2\sqrt{1600}} = 0.800 \quad (\text{pass}).
  $$
- **Link 4 (`grasp_actuation`):** $\mathrm{SF}_{\mathrm{slip}} = 0.600(20.0) / 6.00 = 2.00$ (**pass**), $\tau_{\mathrm{req}} = 2.50 + 0.300(15.00) = 7.00\ \mathrm{N\cdot m}$, giving $u_\tau = 70.00\%$ (**pass**).
- **Link 5 (`economics`):** $C_{\mathrm{BOM}} = 820.0\ \mathrm{CU}$ (**pass**), $\rho_\tau = 10.0 / 2.00 = 5.00\ \mathrm{N\cdot m/kg}$ (**pass**).

`R_MAN_1` clears all five synthetic screens cleanly.

## Rehearsal candidate R_MAN_2

Inputs differing from `R_MAN_1`: $\omega_c = 45.0\ \mathrm{rad/s}$, $\mathrm{PM}_0 = 56.0^\circ$, $T_s = 5.00\ \mathrm{ms}$, $\tau_{\mathrm{comp}} = 6.00\ \mathrm{ms}$, $t_{\mathrm{qp}} = 3.90\ \mathrm{ms}$, $r_v = 0.3000\ \mathrm{mm^2\cdot s}$, $K_v = 1800.0\ \mathrm{N/m}$, $B_v = 60.0\ \mathrm{N\cdot s/m}$, $K_e = 3600.0\ \mathrm{N/m}$, $F_n = 24.0\ \mathrm{N}$, $L_{\mathrm{arm}} = 0.250\ \mathrm{m}$, $\tau_{\mathrm{ext}} = 2.00\ \mathrm{N\cdot m}$, $\tau_{\max} = 14.0\ \mathrm{N\cdot m}$, $C_{\mathrm{BOM}} = 1020.0\ \mathrm{CU}$, $m_{\mathrm{arm}} = 2.80\ \mathrm{kg}$.

- **Link 1 (`control_margins`):** $\tau_{\mathrm{eff}} = 8.50\ \mathrm{ms} \implies \Delta\phi = 21.92^\circ$, $\mathrm{PM}_{\mathrm{eff}} = 34.08^\circ$ (**fails** $< 40.0^\circ$) and $u_{\mathrm{QP}} = 78.0\%$ (**fails** $> 70.0\%$).
- **Link 2 (`estimation`):** $L_\infty = -5.00 + \sqrt{25.0 + 100.0} = 6.18\ \mathrm{s^{-1}}$ (**fails** $< 10.0\ \mathrm{s^{-1}}$), even though $\sigma_x = \sqrt{1.854} = 1.362\ \mathrm{mm}$ passes $\le 1.50\ \mathrm{mm}$.
- **Link 3 (`compliance`):** $K_{\mathrm{eq}} = 1200.0\ \mathrm{N/m} \implies F_{\mathrm{ss}} = 30.00\ \mathrm{N}$ (**fails** $> 25.0\ \mathrm{N}$) and $\zeta_{\mathrm{imp}} = 60.0 / 120.0 = 0.500$ (**fails** $< 0.700$).
- **Link 4 (`grasp_actuation`):** $\mathrm{SF}_{\mathrm{slip}} = 2.40$ (**pass**) and $\tau_{\mathrm{req}} = 2.00 + 0.250(30.00) = 9.50\ \mathrm{N\cdot m} \implies u_\tau = 67.86\%$ (**pass**).
- **Link 5 (`economics`):** $\rho_\tau = 5.00\ \mathrm{N\cdot m/kg}$ passes, but $C_{\mathrm{BOM}} = 1020.0\ \mathrm{CU}$ (**fails** $> 950.0\ \mathrm{CU}$).

## Candidate dataset summary

| Candidate | $\mathrm{PM}_{\mathrm{eff}}$ (°) | $u_{\mathrm{QP}}$ (%) | $\sigma_x$ (mm) | $L_\infty$ (s⁻¹) | $F_{\mathrm{ss}}$ (N) | $\zeta_{\mathrm{imp}}$ | $\mathrm{SF}_{\mathrm{slip}}$ | $u_\tau$ (%) | $C_{\mathrm{BOM}}$ (CU) | $\rho_\tau$ (N·m/kg) | Screens failed |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| P_MAN_1 | 37.37 | 65.0 | 1.000 | 20.00 | 30.00 | 0.601 | 2.20 | 77.50 | 865.0 | 5.00 | control_margins, compliance |
| P_MAN_2 | 53.81 | 45.0 | 0.894 | 20.00 | 14.06 | 0.852 | 2.20 | 63.04 | 850.0 | 5.00 | none |
| P_MAN_3 | 54.33 | 47.5 | 1.000 | 20.00 | 15.00 | 0.800 | 1.10 | 88.02 | 820.0 | 3.20 | grasp_actuation, economics |
| P_MAN_4 | 52.84 | 55.0 | 1.581 | 10.00 | 16.88 | 0.801 | 2.00 | 93.33 | 1010.0 | 4.09 | estimation, grasp_actuation, economics |

## Scope and limitations reminder

Only `R_MAN_1` (rehearsal) and `P_MAN_2` (evaluation) satisfy all five synthetic screens. Notice how `P_MAN_3` clears BOM cost ($820.0\ \mathrm{CU} \le 950.0$) yet still fails Link 5 because its heavy $3.00\ \mathrm{kg}$ arm drops torque density to $3.20\ \mathrm{N\cdot m/kg} < 4.00$. Passing this desktop algebraic audit never constitutes ISO 10218 / ISO/TS 15066 cobot safety certification, STO/SLS functional-safety sign-off, physical robot actuation authorization, or academic credit.
