# Capstone Worked Example (Separate from Learner Guide)

This worked example uses only `synthetic-original` inputs from `assignments/capstone-rehearsal.csv` and summarizes the verified outputs for `assignments/capstone-candidates.csv`. It lays out every arithmetic step and SI unit conversion so learners can audit their own spreadsheets or Python scripts independently. This material is part of an AI-assisted personal hobby and learning project; it is unreviewed, formative-only, and strictly non-operational. Passing these five algebraic screens confers NO UL/IEC safety certification, NO grid-tie/utility interconnection sign-off, NO high-voltage bench authorization, no academic credit, and no HR credentialing.

## Screening thresholds summary

Every candidate represents a synthetic 48 V open-hardware robotic BLDC/PMSM actuator power stage delivering $P_{\mathrm{out}} = V_{\mathrm{out}} I_{\mathrm{out}} = 24.0 \times 10.0 = 240.0\ \mathrm{W}$ from a $48.0\ \mathrm{V}$ DC bus ($D = 0.500$). The five synthetic teaching screens are:

1. **Link 1 — Magnetics ripple & core flux saturation (`magnetics`):** $\Delta I_L = V_{\mathrm{out}}(1 - D) / (L f_{\mathrm{sw}})$, ripple ratio $r_I = 100\,\Delta I_L / I_{\mathrm{out}} \le 35.0\%$ **and** peak flux density $B_{\mathrm{pk}} = L (I_{\mathrm{out}} + \Delta I_L / 2) / (N A_e) \le 300.0\ \mathrm{mT}$.
2. **Link 2 — Power-stage loss & conversion efficiency (`efficiency`):** $I_{\mathrm{rms}}^2 = I_{\mathrm{out}}^2 + \Delta I_L^2 / 12$, $P_{\mathrm{cond}} = I_{\mathrm{rms}}^2 R_{DS(\mathrm{on})}$, $P_{\mathrm{sw}} = \frac{1}{2} V_{\mathrm{in}} I_{\mathrm{out}} t_{\mathrm{sw}} f_{\mathrm{sw}}$, $P_{\mathrm{gate}} = 2 Q_g V_{\mathrm{drv}} f_{\mathrm{sw}}$, $P_{\mathrm{semi}} = P_{\mathrm{cond}} + P_{\mathrm{sw}} + P_{\mathrm{gate}}$, $P_{\mathrm{loss}} = P_{\mathrm{semi}} + P_{\mathrm{core}}$, and $\eta = 100\,P_{\mathrm{out}} / (P_{\mathrm{out}} + P_{\mathrm{loss}}) \ge 96.0\%$.
3. **Link 3 — Steady-state MOSFET thermal junction (`thermal`):** $T_J = T_{\mathrm{amb}} + P_{\mathrm{semi}}(R_{\theta JC} + R_{\theta CS} + R_{\theta SA}) \le 383.15\ \mathrm{K}$ ($110.0\ ^\circ\mathrm{C}$).
4. **Link 4 — Control-loop margin & PMSM FOC torque (`control_drive`):** crossover ratio $f_c / f_{\mathrm{sw}} \le 0.125$ **and** phase margin $\mathrm{PM} \ge 45.0^\circ$ **and** $q$-axis torque $T_{\mathrm{em}} = \frac{3}{2} p\,\psi_f\,I_q \ge 2.40\ \mathrm{N\cdot m}$.
5. **Link 5 — Synthetic BOM cost & volumetric power density (`economics`):** $C_{\mathrm{BOM}} = C_{\mathrm{semi}} + C_{\mathrm{mag}} + C_{\mathrm{ctrl\_pcb}} + C_{\mathrm{mech\_th}} \le 65.0\ \mathrm{CU}$ **and** $\rho_P = P_{\mathrm{out}} / V_{\mathrm{pcb}} \ge 2.50\ \mathrm{W/cm^3}$.

## Rehearsal candidate R_DRV_1

Inputs: $V_{\mathrm{in}} = 48.0\ \mathrm{V}$, $V_{\mathrm{out}} = 24.0\ \mathrm{V}$, $I_{\mathrm{out}} = 10.0\ \mathrm{A}$, $f_{\mathrm{sw}} = 100.0\ \mathrm{kHz}$, $L = 48.0\ \mu\mathrm{H}$, $N = 16$, $A_e = 150.0\ \mathrm{mm^2}$, $R_{DS(\mathrm{on})} = 0.020\ \Omega$, $t_{\mathrm{sw}} = 60.0\ \mathrm{ns}$, $Q_g = 40.0\ \mathrm{nC}$, $V_{\mathrm{drv}} = 10.0\ \mathrm{V}$, $P_{\mathrm{core}} = 1.20\ \mathrm{W}$, $T_{\mathrm{amb}} = 313.15\ \mathrm{K}$, $R_{\theta JC} = 1.20$, $R_{\theta CS} = 0.60$, $R_{\theta SA} = 6.20\ \mathrm{K/W}$, $f_c = 10.0\ \mathrm{kHz}$, $\mathrm{PM} = 56.0^\circ$, $p = 7$, $\psi_f = 0.025\ \mathrm{Wb}$, $I_q = 12.0\ \mathrm{A}$, $C_{\mathrm{BOM}} = 14.0 + 9.5 + 18.0 + 11.5 = 53.00\ \mathrm{CU}$, $V_{\mathrm{pcb}} = 75.0\ \mathrm{cm^3}$.

- **Link 1 (`magnetics`):** Duty $D = 0.500$, ripple $\Delta I_L = 24.0(0.500) / (48.0 \times 10^{-6} \times 10^5) = 2.500\ \mathrm{A}$ ($r_I = 25.00\% \le 35.0\%$). Peak current $I_{\mathrm{pk}} = 11.25\ \mathrm{A}$ gives:
  $$
  B_{\mathrm{pk}} = \frac{(48.0 \times 10^{-6})(11.25)}{(16)(150.0 \times 10^{-6})} = 0.2250\ \mathrm{T} = 225.00\ \mathrm{mT} \quad (\text{pass}, \le 300.0\ \mathrm{mT}).
  $$
- **Link 2 (`efficiency`):** $I_{\mathrm{rms}}^2 = 100 + 2.50^2 / 12 = 100.521\ \mathrm{A^2}$, so $P_{\mathrm{cond}} = 2.010\ \mathrm{W}$, $P_{\mathrm{sw}} = 0.5(48)(10)(60 \times 10^{-9})(10^5) = 1.440\ \mathrm{W}$, $P_{\mathrm{gate}} = 2(40 \times 10^{-9})(10)(10^5) = 0.080\ \mathrm{W}$, giving $P_{\mathrm{semi}} = 3.530\ \mathrm{W}$ and $P_{\mathrm{loss}} = 3.530 + 1.200 = 4.730\ \mathrm{W}$:
  $$
  \eta = 100 \times \frac{240.0}{240.0 + 4.730} = 98.07\% \quad (\text{pass}, \ge 96.0\%).
  $$
- **Link 3 (`thermal`):** Series resistance $R_{\theta JA} = 1.20 + 0.60 + 6.20 = 8.00\ \mathrm{K/W}$:
  $$
  T_J = 313.15 + (3.5304)(8.00) = 341.39\ \mathrm{K} \quad (\text{pass}, \le 383.15\ \mathrm{K}).
  $$
- **Link 4 (`control_drive`):** $f_c / f_{\mathrm{sw}} = 10.0 / 100.0 = 0.100$ ($\le 0.125$), $\mathrm{PM} = 56.0^\circ$ ($\ge 45.0^\circ$), and $T_{\mathrm{em}} = 1.5(7)(0.025)(12.0) = 3.150\ \mathrm{N\cdot m}$ ($\ge 2.40\ \mathrm{N\cdot m}$) (**pass**).
- **Link 5 (`economics`):** $C_{\mathrm{BOM}} = 53.00\ \mathrm{CU}$ ($\le 65.0$) and $\rho_P = 240.0 / 75.0 = 3.20\ \mathrm{W/cm^3}$ ($\ge 2.50$) (**pass**).

`R_DRV_1` clears all five synthetic power-drive screens with balanced magnetics, thermal, control, and BOM margins.

## Rehearsal candidate R_DRV_2

Inputs differing from `R_DRV_1`: $f_{\mathrm{sw}} = 80.0\ \mathrm{kHz}$, $L = 50.0\ \mu\mathrm{H}$, $N = 10$, $A_e = 140.0\ \mathrm{mm^2}$, $R_{DS(\mathrm{on})} = 0.055\ \Omega$, $t_{\mathrm{sw}} = 180.0\ \mathrm{ns}$, $Q_g = 85.0\ \mathrm{nC}$, $V_{\mathrm{drv}} = 12.0\ \mathrm{V}$, $P_{\mathrm{core}} = 2.40\ \mathrm{W}$, $R_{\theta JA} = 1.50 + 0.80 + 7.70 = 10.00\ \mathrm{K/W}$, $f_c = 8.0\ \mathrm{kHz}$, $\mathrm{PM} = 52.0^\circ$, $I_q = 11.0\ \mathrm{A}$, $C_{\mathrm{BOM}} = 69.50\ \mathrm{CU}$, $V_{\mathrm{pcb}} = 85.0\ \mathrm{cm^3}$.

- **Link 1 (`magnetics`):** $\Delta I_L = 3.000\ \mathrm{A}$ ($r_I = 30.00\%$ passes $\le 35\%$), but $I_{\mathrm{pk}} = 11.50\ \mathrm{A}$ on only $N = 10$ turns drives $B_{\mathrm{pk}} = 410.71\ \mathrm{mT}$ (**fails**, $> 300.0\ \mathrm{mT}$ core saturation!).
- **Link 2 (`efficiency`):** $P_{\mathrm{cond}} = 5.541\ \mathrm{W}$, $P_{\mathrm{sw}} = 3.456\ \mathrm{W}$, $P_{\mathrm{gate}} = 0.163\ \mathrm{W}$ ($P_{\mathrm{semi}} = 9.160\ \mathrm{W}$), $P_{\mathrm{loss}} = 11.560\ \mathrm{W}$, giving $\eta = 95.40\%$ (**fails**, $< 96.0\%$).
- **Link 3 (`thermal`):** $T_J = 313.15 + (9.160)(10.00) = 404.75\ \mathrm{K}$ (**fails**, $> 383.15\ \mathrm{K}$).
- **Link 4 (`control_drive`):** $f_c / f_{\mathrm{sw}} = 0.100$, $\mathrm{PM} = 52.0^\circ$, $T_{\mathrm{em}} = 2.888\ \mathrm{N\cdot m}$ (**pass**).
- **Link 5 (`economics`):** $\rho_P = 2.82\ \mathrm{W/cm^3}$ passes, but $C_{\mathrm{BOM}} = 69.50\ \mathrm{CU}$ (**fails**, $> 65.0\ \mathrm{CU}$).

`R_DRV_2` passes control/FOC torque yet fails magnetics saturation, efficiency, thermal junction ceiling, and BOM cost.

## Candidate dataset summary

| Candidate | $r_I$ (%) | $B_{\mathrm{pk}}$ (mT) | $\eta$ (%) | $T_J$ (K) | $f_c / f_{\mathrm{sw}}$ | PM (°) | $T_{\mathrm{em}}$ (N·m) | $C_{\mathrm{BOM}}$ (CU) | $\rho_P$ (W/cm³) | Screens failed |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| P_DRV_1 | 40.00 | 327.27 | 97.00 | 392.01 | 0.100 | 54.0 | 3.150 | 47.00 | 3.53 | magnetics, thermal |
| P_DRV_2 | 22.22 | 215.52 | 98.33 | 335.50 | 0.100 | 58.0 | 3.412 | 54.50 | 3.33 | none |
| P_DRV_3 | 25.00 | 225.00 | 97.85 | 344.16 | 0.180 | 34.0 | 3.150 | 54.50 | 2.00 | control_drive, economics |
| P_DRV_4 | 23.08 | 201.39 | 94.03 | 424.00 | 0.100 | 55.0 | 3.150 | 72.00 | 3.00 | efficiency, thermal, economics |

## Scope and limitations reminder

Only `R_DRV_1` (rehearsal) and `P_DRV_2` (evaluation) satisfy all five synthetic screens. Notice how `P_DRV_3` clears BOM cost ($54.50\ \mathrm{CU} \le 65.0$) yet still fails Link 5 because its oversized $120\ \mathrm{cm^3}$ enclosure drops power density to $2.00\ \mathrm{W/cm^3} < 2.50$. Passing a desktop algebraic audit never constitutes UL/IEC safety certification, grid-tie interconnection sign-off, high-voltage bench authorization, or academic credit.
