# Capstone Worked Example (Separate from Learner Guide)

This worked example uses only synthetic data from `assignments/capstone-rehearsal.csv` and summarizes expected screening outputs for `assignments/capstone-candidates.csv`. It demonstrates every arithmetic link so learners can audit their own scripts or spreadsheets. All records are `synthetic-original` and formative only; they do not establish CNC machine-safety authorization, production release approval, calibrated CMM traceability, or structural sign-off.

## Screening thresholds summary

The five synthetic teaching screens are:
1. CNC milling gross spindle power $P_m \le 1500\ \mathrm{W}$ and static cantilever tool deflection $\delta_{\mathrm{tool}} \le 15.0\ \mu\mathrm{m}$ (with $E_{\mathrm{tool}} = 600\ \mathrm{GPa}$, effective core diameter $D_{\mathrm{eff}} = 0.80 D$, and radial force $F_r = 0.50 F_t$);
2. Monolithic parallel-blade flexure safety factor $\mathrm{SF}_{\mathrm{flex}} = \sigma_y / \sigma_{\mathrm{max}} \ge 2.00$;
3. Combined quadrature positioning error budget $\varepsilon_{\mathrm{RSS}} = \sqrt{\varepsilon_{\mathrm{Abbe}}^2 + \Delta L_{\mathrm{th}}^2 + \delta_{\mathrm{tool}}^2 + u_{\mathrm{CMM}}^2} \le 25.0\ \mu\mathrm{m}$;
4. Critical dowel-bore process capability index $C_{pk} = (T_{\mathrm{bore}} - |\Delta\mu|) / (3 \sigma_p) \ge 1.33$;
5. Open-hardware yield-adjusted cost-reduction factor $F_{\mathrm{cost}} = P_{\mathrm{buy}} / c_{\mathrm{unit}} \ge 3.00\ \text{fold}$.

## Rehearsal candidate R_STAGE_1

Inputs: $D = 10.0\ \mathrm{mm}$, $L_o = 25.0\ \mathrm{mm}$, $z = 3$, $V_c = 220.0\ \mathrm{m/min}$, $f_z = 0.050\ \mathrm{mm/tooth}$, $w = 4.0\ \mathrm{mm}$, $d = 3.0\ \mathrm{mm}$, $u_c = 720.0\ \mathrm{MPa}$, $\eta_m = 0.80$, $L_f = 40.0\ \mathrm{mm}$, $b_f = 12.0\ \mathrm{mm}$, $t_f = 1.0\ \mathrm{mm}$, $E_f = 69.0\ \mathrm{GPa}$, $\sigma_y = 276.0\ \mathrm{MPa}$, $\Delta x_{\mathrm{req}} = 0.80\ \mathrm{mm}$, $L_{\mathrm{Abbe}} = 60.0\ \mathrm{mm}$, $\theta = 80.0\ \mu\mathrm{rad}$, $L_{\mathrm{th}} = 120.0\ \mathrm{mm}$, $\Delta\alpha = 11.5\ \mu\mathrm{m/(m\cdot K)}$, $\Delta T = 4.0\ \mathrm{K}$, $u_{\mathrm{CMM}} = 2.5\ \mu\mathrm{m}$, $T_{\mathrm{bore}} = 25.0\ \mu\mathrm{m}$, $|\Delta\mu| = 3.0\ \mu\mathrm{m}$, $\sigma_p = 4.5\ \mu\mathrm{m}$, $N_{\mathrm{batch}} = 12$, $C_{\mathrm{fix}} = 1200.0\ \mathrm{CU}$, $c_{\mathrm{var}} = 180.0\ \mathrm{CU}$, $Y = 0.90$, $P_{\mathrm{buy}} = 1200.0\ \mathrm{CU}$.

- **Machining power and tool deflection:** Spindle speed $N = 1000(220.0)/(\pi \times 10.0) = 7002.82\ \mathrm{min}^{-1}$, table feed $v_f = 7002.82 \times 3 \times 0.050 = 1050.42\ \mathrm{mm/min}$, and material removal rate $\mathrm{MRR} = 4.0 \times 3.0 \times 1050.42 / 1000 = 12.605\ \mathrm{cm^3/min}$. Net cutting power is $P_c = 720.0 \times 12.605 / 60 = 151.26\ \mathrm{W}$, so gross spindle power is
  $$
  P_m = \frac{151.26}{0.80} = 189.08\ \mathrm{W} \quad (\text{pass}, \le 1500\ \mathrm{W}).
  $$
  Tangential force $F_t = 60(151.26)/220.0 = 41.25\ \mathrm{N}$, radial force $F_r = 20.63\ \mathrm{N}$, and $D_{\mathrm{eff}} = 8.0\ \mathrm{mm}$ give static cantilever deflection
  $$
  \delta_{\mathrm{tool}} = \frac{64 (20.63)(25.0)^3}{3 \pi (600{,}000)(8.0)^4} \times 1000 = 0.89\ \mu\mathrm{m} \quad (\text{pass}, \le 15.0\ \mu\mathrm{m}).
  $$
- **Monolithic flexure safety factor:** Stage stiffness $k_x = 4(69{,}000)(12.0)(1.0)^3 / 40.0^3 = 51.75\ \mathrm{N/mm}$, peak bending stress $\sigma_{\mathrm{max}} = 3(69{,}000)(1.0)(0.80)/40.0^2 = 103.50\ \mathrm{MPa}$, giving
  $$
  \mathrm{SF}_{\mathrm{flex}} = \frac{276.0}{103.50} = 2.667 \quad (\text{pass}, \ge 2.00).
  $$
- **Combined positioning error budget:** $\varepsilon_{\mathrm{Abbe}} = 60.0 \times 80.0 \times 10^{-3} = 4.80\ \mu\mathrm{m}$ and $\Delta L_{\mathrm{th}} = 11.5 \times 120.0 \times 4.0 \times 10^{-3} = 5.52\ \mu\mathrm{m}$, combining with $\delta_{\mathrm{tool}} = 0.89\ \mu\mathrm{m}$ and $u_{\mathrm{CMM}} = 2.50\ \mu\mathrm{m}$ in quadrature:
  $$
  \varepsilon_{\mathrm{RSS}} = \sqrt{4.80^2 + 5.52^2 + 0.89^2 + 2.50^2} = 7.78\ \mu\mathrm{m} \quad (\text{pass}, \le 25.0\ \mu\mathrm{m}).
  $$
- **Bore capability index:**
  $$
  C_{pk} = \frac{25.0 - 3.0}{3(4.5)} = 1.630 \quad (\text{pass}, \ge 1.33).
  $$
- **Open-hardware unit cost reduction:** $c_{\mathrm{unit}} = 1200.0/12 + 180.0/0.90 = 100.0 + 200.0 = 300.00\ \mathrm{CU}$, giving
  $$
  F_{\mathrm{cost}} = \frac{1200.0}{300.00} = 4.00\ \text{fold} \quad (\text{pass}, \ge 3.00).
  $$

`R_STAGE_1` satisfies all five synthetic screens with balanced margins.

## Rehearsal candidate R_STAGE_2

`R_STAGE_2` retains the identical CNC milling setup ($P_m = 189.08\ \mathrm{W}$, $\delta_{\mathrm{tool}} = 0.89\ \mu\mathrm{m}$) and batch economics ($c_{\mathrm{unit}} = 300.00\ \mathrm{CU}$, $F_{\mathrm{cost}} = 4.00\ \text{fold}$), so machining and cost both pass. However, thickening and shortening the flexure blades ($L_f = 30.0\ \mathrm{mm}$, $t_f = 1.4\ \mathrm{mm}$) drives peak stress to $\sigma_{\mathrm{max}} = 257.60\ \mathrm{MPa}$ and collapses $\mathrm{SF}_{\mathrm{flex}} = 1.071$ (fails, $< 2.00$). Simultaneously, increasing Abbe offset to $180\ \mathrm{mm}$ ($\varepsilon_{\mathrm{Abbe}} = 21.60\ \mu\mathrm{m}$) and leaving an uncompensated $200\ \mathrm{mm}$ aluminum thermal loop ($\Delta L_{\mathrm{th}} = 23.00\ \mu\mathrm{m}$) pushes $\varepsilon_{\mathrm{RSS}} = 31.71\ \mu\mathrm{m}$ (fails, $> 25.0\ \mu\mathrm{m}$), while a $12.0\ \mu\mathrm{m}$ tool-wear mean shift cuts $C_{pk} = (25.0 - 12.0)/(3 \times 5.0) = 0.867$ (fails, $< 1.33$).

## Candidate dataset summary

| Candidate | $P_m$ (W) | $\delta_{\mathrm{tool}}$ ($\mu\mathrm{m}$) | $\mathrm{SF}_{\mathrm{flex}}$ | $\varepsilon_{\mathrm{RSS}}$ ($\mu\mathrm{m}$) | $C_{pk}$ | $F_{\mathrm{cost}}$ (fold) | Screens failed |
|---|---:|---:|---:|---:|---:|---:|---|
| P_STAGE_1 | 945.38 | 97.82 | 2.940 | 98.03 | 1.704 | 4.44 | machining, error_budget |
| P_STAGE_2 | 275.74 | 0.81 | 3.000 | 6.49 | 1.786 | 4.05 | none |
| P_STAGE_3 | 170.17 | 0.80 | 1.072 | 7.45 | 0.848 | 1.87 | flexure, capability, cost |
| P_STAGE_4 | 180.48 | 1.25 | 3.227 | 27.36 | 1.630 | 1.85 | error_budget, cost |

## Uncertainty and scope reminder

Cutter stickout ($L_o^3$), blade length ($L_f^{-2}$), Abbe offset, thermal loop mismatch, and process mean centering control pass/fail flips across the five links. Both `R_STAGE_1` and `P_STAGE_2` pass all five synthetic screens, yet passing simplified algebraic checks never constitutes CNC machine-safety authorization, fatigue qualification, production release approval, or structural sign-off.
