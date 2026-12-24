# Capstone Worked Example (Separate from Learner Guide)

This worked example uses only synthetic data from `assignments/capstone-rehearsal.csv` and summarizes expected screening outputs for `assignments/capstone-candidates.csv`. It demonstrates every arithmetic link so learners can audit their own spreadsheets or Python scripts. All records are `synthetic-original` and formative only; they do not establish UL 9540 or UL 1973 compliance, NFPA 855 fire-safety clearance, battery-pack certification, or IEEE 1547 grid-interconnection authorization.

## Screening thresholds summary

Every candidate serves a fictional off-grid laboratory load of $E_{\mathrm{day}} = 120.0\ \mathrm{kW\cdot h/day}$ for $N_{\mathrm{aut}} = 2.0\ \mathrm{days}$ ($E_{\mathrm{req}} = 240.0\ \mathrm{kW\cdot h}$), peak AC load $P_{\mathrm{peak}} = 40.0\ \mathrm{kW}$, DC bus $V_{\mathrm{bus}} = 400.0\ \mathrm{V}$, and ambient temperature $T_{\mathrm{amb}} = 298.15\ \mathrm{K}$. The five synthetic teaching screens are:

1. **Autonomy energy margin:** $\Psi_E = E_{\mathrm{usable}} / (E_{\mathrm{day}} N_{\mathrm{aut}}) \ge 1.00$, where $E_{\mathrm{usable}} = E_{\mathrm{nameplate}}\,\mathrm{DoD}_{\max}\,\eta_{\mathrm{inv}}\,\mathrm{SOH}_{\mathrm{EOL}}$.
2. **Peak-power C-rate and ohmic voltage-sag margin:** $C_{\mathrm{peak}} = P_{\mathrm{peak}} / (\eta_{\mathrm{inv}} E_{\mathrm{nameplate}}) \le C_{\max}$ and $\delta V_{\mathrm{sag}} = 100 \times (I_{\mathrm{peak}} R_{\mathrm{pack}} / V_{\mathrm{bus}}) \le 8.0\%$, where $I_{\mathrm{peak}} = 1000\,P_{\mathrm{peak}} / (\eta_{\mathrm{inv}} V_{\mathrm{bus}})$.
3. **Round-trip AC-to-AC efficiency:** $\eta_{\mathrm{RT,AC}} = 100 \times \eta_C (\bar{V}_d / \bar{V}_c) \eta_{\mathrm{inv}}^2 \ge 70.0\%$.
4. **Steady-state peak thermal rise:** $\Delta T_{\mathrm{ss}} = \dot{Q}_{\mathrm{peak}} / G_{\mathrm{th}} \le 15.0\ \mathrm{K}$, where $\dot{Q}_{\mathrm{peak}} = I_{\mathrm{peak}}^2 R_{\mathrm{pack}} - I_{\mathrm{peak}} T_{\mathrm{amb}} (\partial E_{\mathrm{pack}} / \partial T)$.
5. **End-of-life retention and synthetic LCOS:** $\mathrm{SOH}_{\mathrm{pred}} = 100 - k_{\mathrm{cyc}}\sqrt{N_{\mathrm{life}}} \ge 80.0\%$ and $\mathrm{LCOS} = C_{\mathrm{capex}} / E_{\mathrm{life}} \le 0.350\ \mathrm{CU/(kW\cdot h)}$, where $E_{\mathrm{life}} = N_{\mathrm{life}} E_{\mathrm{nameplate}} \mathrm{DoD}_{\max} \eta_{\mathrm{inv}}\,\overline{\mathrm{SOH}}$ with $\overline{\mathrm{SOH}} = (1 + \mathrm{SOH}_{\mathrm{pred}}/100)/2$.

## Rehearsal candidate R_ESS_1

Inputs: $E_{\mathrm{nameplate}} = 400.0\ \mathrm{kW\cdot h}$, $\mathrm{DoD}_{\max} = 0.85$, $\eta_{\mathrm{inv}} = 0.94$, $\mathrm{SOH}_{\mathrm{EOL}} = 0.80$, $R_{\mathrm{pack}} = 0.120\ \Omega$, $C_{\max} = 0.50\ \mathrm{h}^{-1}$, $\eta_C = 0.995$, $\bar{V}_d = 3.22\ \mathrm{V}$, $\bar{V}_c = 3.38\ \mathrm{V}$, $\partial E_{\mathrm{pack}}/\partial T = -0.020\ \mathrm{V/K}$, $G_{\mathrm{th}} = 220.0\ \mathrm{W/K}$, $k_{\mathrm{cyc}} = 0.25\ \%/\sqrt{\mathrm{cycle}}$, $N_{\mathrm{life}} = 3600$, $C_{\mathrm{capex}} = 220{,}000\ \mathrm{CU}$.

- **Autonomy energy margin:**
  $$
  E_{\mathrm{usable}} = 400.0 \times 0.85 \times 0.94 \times 0.80 = 255.68\ \mathrm{kW\cdot h}, \qquad \Psi_E = \frac{255.68}{240.0} = 1.0653 \quad (\text{pass}, \ge 1.00).
  $$
- **Peak C-rate and voltage sag:** Peak DC current is $I_{\mathrm{peak}} = 40{,}000 / (0.94 \times 400.0) = 106.38\ \mathrm{A}$. Effective peak C-rate is $C_{\mathrm{peak}} = 40.0 / (0.94 \times 400.0) = 0.1064\ \mathrm{h}^{-1}$ ($\le 0.50$). Fractional ohmic sag is
  $$
  \delta V_{\mathrm{sag}} = 100 \times \frac{106.383 \times 0.120}{400.0} = 3.19\% \quad (\text{pass}, \le 8.0\%).
  $$
- **Round-trip AC-to-AC efficiency:**
  $$
  \eta_{\mathrm{RT,AC}} = 100 \times 0.995 \times \frac{3.22}{3.38} \times (0.94)^2 = 83.76\% \quad (\text{pass}, \ge 70.0\%).
  $$
- **Peak thermal rise:** Ohmic heating is $(106.383)^2 (0.120) = 1358.08\ \mathrm{W}$ and reversible entropic heating is $-106.383 \times 298.15 \times (-0.020) = +634.36\ \mathrm{W}$, giving total $\dot{Q}_{\mathrm{peak}} = 1992.44\ \mathrm{W}$ and
  $$
  \Delta T_{\mathrm{ss}} = \frac{1992.44}{220.0} = 9.06\ \mathrm{K} \quad (\text{pass}, \le 15.0\ \mathrm{K}).
  $$
- **End-of-life retention and synthetic LCOS:** $\mathrm{SOH}_{\mathrm{pred}} = 100 - 0.25\sqrt{3600} = 85.00\%$ (pass, $\ge 80.0\%$), average retention $\overline{\mathrm{SOH}} = 0.9250$, lifetime delivered AC energy $E_{\mathrm{life}} = 3600 \times 400.0 \times 0.85 \times 0.94 \times 0.9250 = 1{,}064{,}332.8\ \mathrm{kW\cdot h}$, and
  $$
  \mathrm{LCOS} = \frac{220{,}000}{1{,}064{,}332.8} = 0.2067\ \mathrm{CU/(kW\cdot h)} \quad (\text{pass}, \le 0.350).
  $$

`R_ESS_1` satisfies all five synthetic teaching screens with comfortable margins.

## Rehearsal candidate R_ESS_2

Inputs: $E_{\mathrm{nameplate}} = 420.0\ \mathrm{kW\cdot h}$, $\mathrm{DoD}_{\max} = 0.85$, $\eta_{\mathrm{inv}} = 0.88$, $\mathrm{SOH}_{\mathrm{EOL}} = 0.80$, $R_{\mathrm{pack}} = 0.300\ \Omega$, $\eta_C = 0.960$, $\bar{V}_d = 3.05\ \mathrm{V}$, $\bar{V}_c = 3.55\ \mathrm{V}$, $\partial E_{\mathrm{pack}}/\partial T = -0.015\ \mathrm{V/K}$, $G_{\mathrm{th}} = 350.0\ \mathrm{W/K}$, $k_{\mathrm{cyc}} = 0.40\ \%/\sqrt{\mathrm{cycle}}$, $N_{\mathrm{life}} = 3600$, $C_{\mathrm{capex}} = 360{,}000\ \mathrm{CU}$.

- **Autonomy energy margin:** $E_{\mathrm{usable}} = 420.0 \times 0.85 \times 0.88 \times 0.80 = 251.33\ \mathrm{kW\cdot h}$, giving $\Psi_E = 1.0472$ (pass).
- **Peak C-rate and voltage sag:** $I_{\mathrm{peak}} = 40{,}000 / (0.88 \times 400.0) = 113.64\ \mathrm{A}$, $C_{\mathrm{peak}} = 0.1082\ \mathrm{h}^{-1}$ (pass), but $\delta V_{\mathrm{sag}} = 100 \times (113.636 \times 0.300) / 400.0 = 8.52\%$ (fails, $> 8.0\%$).
- **Round-trip AC-to-AC efficiency:** $\eta_{\mathrm{RT,AC}} = 100 \times 0.960 \times (3.05 / 3.55) \times (0.88)^2 = 63.87\%$ (fails, $< 70.0\%$).
- **Peak thermal rise:** $\dot{Q}_{\mathrm{peak}} = (113.636)^2(0.300) + 113.636(298.15)(0.015) = 3873.97 + 508.21 = 4382.18\ \mathrm{W}$, giving $\Delta T_{\mathrm{ss}} = 4382.18 / 350.0 = 12.52\ \mathrm{K}$ (pass, $\le 15.0\ \mathrm{K}$).
- **End-of-life retention and synthetic LCOS:** $\mathrm{SOH}_{\mathrm{pred}} = 100 - 0.40(60) = 76.00\%$ (fails, $< 80.0\%$), $\overline{\mathrm{SOH}} = 0.880$, $E_{\mathrm{life}} = 995{,}266.6\ \mathrm{kW\cdot h}$, and $\mathrm{LCOS} = 0.3617\ \mathrm{CU/(kW\cdot h)}$ (fails, $> 0.350$).

`R_ESS_2` passes autonomy and thermal rise yet fails voltage sag, round-trip efficiency, and both longevity/LCOS checks, illustrating why every physical link must be reported separately.

## Candidate dataset summary

| Candidate | $\Psi_E$ | $I_{\mathrm{peak}}$ (A) | $\delta V_{\mathrm{sag}}$ (%) | $\eta_{\mathrm{RT,AC}}$ (%) | $\Delta T_{\mathrm{ss}}$ (K) | $\mathrm{SOH}_{\mathrm{pred}}$ (%) | LCOS (CU/kW·h) | Screens failed |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| P_ESS_1 | 0.7990 | 106.38 | 4.79 | 83.21 | 19.92 | 82.00 | 0.2674 | autonomy, thermal |
| P_ESS_2 | 1.2112 | 105.26 | 2.63 | 86.68 | 6.69 | 86.80 | 0.1964 | none |
| P_ESS_3 | 1.2960 | 111.11 | 8.61 | 62.11 | 10.40 | 91.00 | 0.3871 | power_sag, efficiency, lifecycle_lcos |
| P_ESS_4 | 1.0881 | 107.53 | 8.60 | 80.59 | 12.30 | 74.80 | 0.2824 | power_sag, lifecycle_lcos |

## Uncertainty and scope reminder

Current measurement uncertainty enters ohmic heating quadratically ($2\times$ sensitivity coefficient), while internal resistance drift simultaneously worsens voltage sag, round-trip efficiency, and steady-state heating. Both `R_ESS_1` and `P_ESS_2` pass all five synthetic teaching screens, yet passing an algebraic audit never establishes thermal-runaway propagation containment, UL 9540A cell-fire compliance, NFPA 855 siting approval, battery-pack certification, or IEEE 1547 grid-interconnection readiness.
