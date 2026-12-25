# Capstone Worked Example (Separate from Learner Guide)

This worked example uses exclusively `synthetic-original` data from `assignments/capstone-rehearsal.csv` and summarizes the expected five-link screening table for `assignments/capstone-candidates.csv`. Every intermediate SI value is displayed explicitly so learners can audit their spreadsheets or scripts independently. This material belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance; all outputs are strictly educational, unreviewed, and formative-only, conferring **no potable-water regulatory certification, municipal permit approval, Professional Engineer (PE) stamp, clinical/pharmaceutical Water for Injection (WFI) release, academic credit, or HR credentialing**.

## Synthetic screening thresholds summary

Across all candidates: $H_{\mathrm{yr}} = 6000\ \mathrm{h/yr}$ ($V_{\mathrm{yr}} = 6000\,Q_p$), $k_{\mathrm{UV}} = 0.0100\ \mathrm{m^2/J}$, $p_{\mathrm{elec}} = 0.15\ \mathrm{CU/(kW\cdot h)}$, and $c_{\mathrm{brine}} = 1.20\ \mathrm{CU/m^3}$.

1. **Pretreatment clarification & scaling (`pretreatment`):** $v_c = Q_p / (Y\,A_{\mathrm{clar}}) \le 1.20\ \mathrm{m/h}$ and $\mathrm{LSI}_{\mathrm{brine}} = (\mathrm{pH}_f - \mathrm{pH}_{s,0}) + 2\log_{10}(\mathrm{CF}) \le +1.50$, where $\mathrm{CF} = 1/(1 - Y)$.
2. **Reverse osmosis membrane margin & rejection (`membrane`):** $J_{\mathrm{nom}} = 1000\,Q_p / A_{\mathrm{mem}}$, $\mathrm{CP} = \exp(J_{\mathrm{nom}}/k_m)$, $\Pi_m = \mathrm{CP}\,\Pi_f\,(1 + \mathrm{CF})/2$, $J_{\mathrm{cap}} = A_w(\Delta P_f - \Pi_m) \ge J_{\mathrm{nom}}$, and $R_{\mathrm{obs}} = 100\,J_{\mathrm{nom}} / (J_{\mathrm{nom}} + \mathrm{CP}\,B_s) \ge 98.50\%$.
3. **UV-C germicidal disinfection (`disinfection`):** $\alpha_e = -\ln(\mathrm{UVT}_{1\mathrm{cm}})$, $E_{\mathrm{avg}} = E_0(1 - e^{-\alpha_e b})/(\alpha_e b)$, $F_{\mathrm{UV}} = E_{\mathrm{avg}}(3600\,V_{\mathrm{UV}}/Q_p) \ge 400.0\ \mathrm{J/m^2}$, and $\mathrm{LRV} = 0.0100\,F_{\mathrm{UV}} \ge 4.00$.
4. **Closed-loop water closure & brine (`closure`):** $R_{\mathrm{loop}} = r_{\mathrm{gw}}\,Y \ge 0.60$ and $q_{\mathrm{brine}} = (1 - Y)/Y \le 0.45\ \mathrm{m^3/m^3}$.
5. **Energy & levelized cost (`energy_cost`):** $\mathrm{SEC}_{\mathrm{RO}} = \frac{\Delta P_f}{3.6\,\eta_p}\frac{1 - \eta_{\mathrm{ERD}}(1 - Y)}{Y}$, $\mathrm{SEC}_{\mathrm{tot}} = \mathrm{SEC}_{\mathrm{RO}} + \mathrm{SEC}_{\mathrm{aux}} \le 2.50\ \mathrm{kW\cdot h/m^3}$, and $\mathrm{LCOW} = C_{\mathrm{fixed,yr}} / V_{\mathrm{yr}} + 0.15\,\mathrm{SEC}_{\mathrm{tot}} + c_{\mathrm{cart}} + 1.20\,q_{\mathrm{brine}} \le 4.00\ \mathrm{CU/m^3}$.

## Rehearsal candidate R_WTR_1 (all five screens pass)

Inputs: $Q_p = 2.00\ \mathrm{m^3/h}$, $Y = 0.75$, $A_{\mathrm{clar}} = 3.00\ \mathrm{m^2}$, $\mathrm{pH}_f = 6.90$, $\mathrm{pH}_{s,0} = 7.30$, $A_{\mathrm{mem}} = 100.0\ \mathrm{m^2}$, $k_m = 80.0\ \mathrm{LMH}$, $\Pi_f = 0.250\ \mathrm{MPa}$, $A_w = 25.0\ \mathrm{LMH/MPa}$, $\Delta P_f = 1.75\ \mathrm{MPa}$, $B_s = 0.150\ \mathrm{LMH}$, $\mathrm{UVT}_{1\mathrm{cm}} = 0.94$, $E_0 = 130.0\ \mathrm{W/m^2}$, $b = 2.50\ \mathrm{cm}$, $V_{\mathrm{UV}} = 0.0020\ \mathrm{m^3}$, $r_{\mathrm{gw}} = 0.90$, $\eta_p = 0.78$, $\eta_{\mathrm{ERD}} = 0.80$, $\mathrm{SEC}_{\mathrm{aux}} = 0.65\ \mathrm{kW\cdot h/m^3}$, $C_{\mathrm{fixed,yr}} = 18{,}000\ \mathrm{CU/yr}$, $c_{\mathrm{cart}} = 1.20\ \mathrm{CU/m^3}$.

- **Pretreatment:** $Q_{\mathrm{feed}} = 2.667\ \mathrm{m^3/h}$, $v_c = 0.889\ \mathrm{m/h}$ ($\le 1.20$); $\mathrm{CF} = 4.00$, $\mathrm{LSI}_{\mathrm{brine}} = -0.400 + 1.204 = +0.804$ ($\le +1.50$) — **PASS**.
- **Membrane:** $J_{\mathrm{nom}} = 20.00\ \mathrm{LMH}$, $\mathrm{CP} = 1.2840$, $\Pi_m = 1.2840(0.250)(2.50) = 0.8025\ \mathrm{MPa}$, $J_{\mathrm{cap}} = 25.0(1.75 - 0.8025) = 23.69\ \mathrm{LMH}$ ($\ge 20.00$), $R_{\mathrm{obs}} = 99.046\%$ ($\ge 98.50\%$) — **PASS**.
- **Disinfection:** $\alpha_e = 0.061875\ \mathrm{cm^{-1}}$, $E_{\mathrm{avg}} = 120.44\ \mathrm{W/m^2}$, $\tau_{\mathrm{UV}} = 3.60\ \mathrm{s}$, $F_{\mathrm{UV}} = 433.6\ \mathrm{J/m^2}$ ($\ge 400.0$), $\mathrm{LRV} = 4.34$ ($\ge 4.00$) — **PASS**.
- **Closure:** $R_{\mathrm{loop}} = 0.675$ ($\ge 0.60$), $q_{\mathrm{brine}} = 0.333\ \mathrm{m^3/m^3}$ ($\le 0.45$) — **PASS**.
- **Energy & cost:** $\mathrm{SEC}_{\mathrm{RO}} = 0.665\ \mathrm{kW\cdot h/m^3}$, $\mathrm{SEC}_{\mathrm{tot}} = 1.315\ \mathrm{kW\cdot h/m^3}$ ($\le 2.50$), $\mathrm{LCOW} = 1.500 + 0.197 + 1.200 + 0.400 = 3.297\ \mathrm{CU/m^3}$ ($\le 4.00$) — **PASS**.

## Rehearsal candidate R_WTR_2 (fails membrane, disinfection, and energy_cost)

Inputs: $Q_p = 2.00\ \mathrm{m^3/h}$, $Y = 0.75$, $A_{\mathrm{clar}} = 3.00\ \mathrm{m^2}$, $\mathrm{pH}_f = 7.00$, $\mathrm{pH}_{s,0} = 7.30$, $A_{\mathrm{mem}} = 60.0\ \mathrm{m^2}$, $k_m = 55.0\ \mathrm{LMH}$, $\Pi_f = 0.250\ \mathrm{MPa}$, $A_w = 22.0\ \mathrm{LMH/MPa}$, $\Delta P_f = 2.40\ \mathrm{MPa}$, $B_s = 0.400\ \mathrm{LMH}$, $\mathrm{UVT}_{1\mathrm{cm}} = 0.72$, $E_0 = 120.0\ \mathrm{W/m^2}$, $b = 3.50\ \mathrm{cm}$, $V_{\mathrm{UV}} = 0.0020\ \mathrm{m^3}$, $r_{\mathrm{gw}} = 0.85$, $\eta_p = 0.65$, $\eta_{\mathrm{ERD}} = 0.00$, $\mathrm{SEC}_{\mathrm{aux}} = 1.25\ \mathrm{kW\cdot h/m^3}$, $C_{\mathrm{fixed,yr}} = 24{,}000\ \mathrm{CU/yr}$, $c_{\mathrm{cart}} = 2.10\ \mathrm{CU/m^3}$.

- **Pretreatment:** $v_c = 0.889\ \mathrm{m/h}$, $\mathrm{LSI}_{\mathrm{brine}} = -0.300 + 1.204 = +0.904$ — **PASS**.
- **Membrane:** $J_{\mathrm{nom}} = 33.33\ \mathrm{LMH}$, $\mathrm{CP} = \exp(33.333/55.0) = 1.8332$, $\Pi_m = 1.1458\ \mathrm{MPa}$, $J_{\mathrm{cap}} = 22.0(2.40 - 1.1458) = 27.59\ \mathrm{LMH}$ ($< 33.33$), $R_{\mathrm{obs}} = 97.848\%$ ($< 98.50\%$) — **FAIL**.
- **Disinfection:** $\alpha_e = 0.32850\ \mathrm{cm^{-1}}$, $\alpha_e b = 1.1498$, $E_{\mathrm{avg}} = 71.30\ \mathrm{W/m^2}$, $F_{\mathrm{UV}} = 256.7\ \mathrm{J/m^2}$ ($< 400.0$), $\mathrm{LRV} = 2.57$ ($< 4.00$) — **FAIL**.
- **Closure:** $R_{\mathrm{loop}} = 0.638$, $q_{\mathrm{brine}} = 0.333\ \mathrm{m^3/m^3}$ — **PASS**.
- **Energy & cost:** $\mathrm{SEC}_{\mathrm{RO}} = 2.40 / (3.6 \times 0.65 \times 0.75) = 1.368\ \mathrm{kW\cdot h/m^3}$, $\mathrm{SEC}_{\mathrm{tot}} = 2.618\ \mathrm{kW\cdot h/m^3}$ ($> 2.50$), $\mathrm{LCOW} = 2.000 + 0.393 + 2.100 + 0.400 = 4.893\ \mathrm{CU/m^3}$ ($> 4.00$) — **FAIL**.

## Evaluation candidate summary (`assignments/capstone-candidates.csv`)

| Candidate | $v_c$ (m/h) | $\mathrm{LSI}_{\mathrm{brine}}$ | $J_{\mathrm{nom}} / J_{\mathrm{cap}}$ (LMH) | $R_{\mathrm{obs}}$ (%) | $F_{\mathrm{UV}}$ ($\mathrm{J/m^2}$) | $R_{\mathrm{loop}}$ | $q_{\mathrm{brine}}$ | $\mathrm{SEC}_{\mathrm{tot}}$ ($\mathrm{kW\cdot h/m^3}$) | $\mathrm{LCOW}$ ($\mathrm{CU/m^3}$) | Screens failed |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---|
| P_WTR_1 | 1.481 | +1.754 | 20.00 / 44.94 | 99.046 | 428.0 | 0.660 | 0.333 | 2.753 | 4.796 | pretreatment, energy_cost |
| P_WTR_2 | 0.916 | +0.815 | 19.05 / 25.15 | 99.089 | 456.1 | 0.702 | 0.282 | 1.257 | 3.127 | none |
| P_WTR_3 | 0.889 | +0.854 | 30.77 / 9.12 | 97.505 | 236.5 | 0.660 | 0.333 | 1.262 | 3.289 | membrane, disinfection |
| P_WTR_4 | 1.070 | +0.294 | 20.00 / 44.57 | 99.046 | 433.6 | 0.468 | 0.818 | 2.608 | 4.573 | closure, energy_cost |

## Engineering interpretation and scope boundary

Candidate `P_WTR_2` is the unique all-pass design, combining ample clarifier area ($v_c = 0.916\ \mathrm{m/h}$), acidified non-scaling feed ($\mathrm{LSI}_{\mathrm{brine}} = +0.815$), moderate flux with low concentration polarization ($R_{\mathrm{obs}} = 99.089\%$), high-clarity UV-C disinfection ($456.1\ \mathrm{J/m^2}$), $70.2\%$ closed-loop reuse, and an $82\%$ ERD holding total energy at $1.257\ \mathrm{kW\cdot h/m^3}$ and cost at $3.127\ \mathrm{CU/m^3}$. By contrast, `P_WTR_1` fails pretreatment (undersized clarifier + unacidified scaling brine) and energy-cost (zero ERD), `P_WTR_3` fails membrane hydraulics/rejection and UV disinfection (fouled undersized membrane + turbid $\mathrm{UVT} = 0.70$), and `P_WTR_4` fails water closure and energy-cost (low $55\%$ recovery producing $0.818\ \mathrm{m^3/m^3}$ brine without an ERD). Passing these synthetic teaching screens confers no potable-water regulatory certification, municipal permit approval, PE stamp, or pharmaceutical WFI release.
