# Capstone Worked Example (Separate from Learner Guide)

This worked example uses exclusively `synthetic-original` data from `assignments/capstone-rehearsal.csv` and summarizes the expected five-link screening table for `assignments/capstone-candidates.csv`. Every intermediate SI value is displayed explicitly so learners can audit their spreadsheets or Python scripts independently. This material belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance; all outputs are strictly educational, unreviewed, and formative-only, conferring **no hazardous chemical synthesis instructions, industrial plant or pressure-vessel ASME approval, emergency relief sizing, Professional Engineer (PE) stamp, academic credit, or HR credentialing**.

## Synthetic screening thresholds summary

Standardized constants across all candidates: $R_g = 8.3145\ \mathrm{J/(mol\cdot K)}$, $c_{\mathrm{cat}} = 40.0\ \mathrm{CU/kg}$, $p_{\mathrm{elec}} = 0.15\ \mathrm{CU/(kW\cdot h)}$, and $c_{\mathrm{solv}} = 2.00\ \mathrm{CU/kg}$.

1. **Catalytic pellet transport (`transport`):** $\phi = R_p\sqrt{k_v/D_e}$, $\eta = (3/\phi^2)(\phi\coth\phi - 1)$, $\mathrm{Da}_{\mathrm{ext}} = \eta k_v R_p / (3 k_c) \le 0.15$, and $\eta_{\mathrm{ov}} = \eta/(1 + \mathrm{Da}_{\mathrm{ext}}) \ge 0.55$.
2. **Packed-bed conversion & Ergun drop (`reactor`):** $\bar{a}_{\mathrm{run}} = (1 - e^{-k_d t_{\mathrm{run}}})/(k_d t_{\mathrm{run}})$, $\mathrm{Da}_{\mathrm{eff}} = \eta_{\mathrm{ov}}\bar{a}_{\mathrm{run}} k_v (1-\varepsilon)(L_{\mathrm{bed}}/u_s)$, $X_{\mathrm{rxn}} = 100[1 - (1 + \mathrm{Da}_{\mathrm{eff}}/N_{\mathrm{TIS}})^{-N_{\mathrm{TIS}}}] \ge 80.0\%$, and $\Delta P_{\mathrm{bed}} \le 25{,}000\ \mathrm{Pa}$.
3. **Thermal sensitivity margin (`thermal`):** $\Delta T_{\mathrm{crit}} = R_g T_a^2 / E_a$, $\dot{Q}_{\mathrm{rxn},0} = V_{\mathrm{bed}}(1-\varepsilon)\eta_{\mathrm{ov}} k_v C_{A0}(-\Delta H_{\mathrm{rxn}})$, and $\psi_{\mathrm{th}} = \dot{Q}_{\mathrm{rxn},0}/(UA\,\Delta T_{\mathrm{crit}}) \le 0.300$.
4. **Adsorption breakthrough & solvent recovery (`separation`):** $t_{\mathrm{st}} = \rho_{\mathrm{ads}} q_0 L_{\mathrm{ads}} / (u_{\mathrm{ads}} C_{\mathrm{imp},0})$, $t_b = t_{\mathrm{st}}(1 - \mathrm{LUB}/L_{\mathrm{ads}}) \ge 48.0\ \mathrm{h}$, and $R_{\mathrm{solv}} \ge 92.0\%$.
5. **Energy & levelized cost (`economics`):** $\mathrm{SEC}_{\mathrm{tot}} = \mathrm{SEC}_{\mathrm{rxn}} + \mathrm{SEC}_{\mathrm{sep}} \le 2.00\ \mathrm{kW\cdot h/kg}$ and $\mathrm{LPRC} = (C_{\mathrm{fixed,yr}} + 40 m_{\mathrm{cat}})/M_{\mathrm{prod,yr}} + 0.15\,\mathrm{SEC}_{\mathrm{tot}} + 2.00\,s_{\mathrm{ratio}}(1 - R_{\mathrm{solv}}/100) \le 4.50\ \mathrm{CU/kg}$.

## Rehearsal candidate R_CAT_1 (all five screens pass)

- **Transport:** $\phi = 2.191$, $\eta = 0.7790$, $C_{\mathrm{WP}} = 3.739$, $\mathrm{Da}_{\mathrm{ext}} = 0.0249$ ($\le 0.15$), $\eta_{\mathrm{ov}} = 0.7600$ ($\ge 0.55$) — **PASS**.
- **Reactor:** $\bar{a}_{\mathrm{run}} = 0.8242$, $\mathrm{Da}_{\mathrm{eff}} = 3.007$, $X_{\mathrm{rxn}} = 92.21\%$ ($\ge 80.0\%$), $\Delta P_{\mathrm{bed}} = 1677.0\ \mathrm{Pa}$ ($\le 25{,}000\ \mathrm{Pa}$) — **PASS**.
- **Thermal:** $\Delta T_{\mathrm{crit}} = 23.95\ \mathrm{K}$, $\dot{Q}_{\mathrm{rxn},0} = 49{,}250\ \mathrm{W}$, $\psi_{\mathrm{th}} = 0.2285$ ($\le 0.300$) — **PASS**.
- **Separation:** $t_{\mathrm{st}} = 75.00\ \mathrm{h}$, $t_b = 62.50\ \mathrm{h}$ ($\ge 48.0\ \mathrm{h}$), $R_{\mathrm{solv}} = 95.0\%$ ($\ge 92.0\%$) — **PASS**.
- **Economics:** $\mathrm{SEC}_{\mathrm{tot}} = 1.300\ \mathrm{kW\cdot h/kg}$ ($\le 2.00$), $\mathrm{LPRC} = 2.333 + 0.195 + 0.500 = 3.028\ \mathrm{CU/kg}$ ($\le 4.50$) — **PASS**.

## Rehearsal candidate R_CAT_2 (fails transport, reactor, and economics)

Key altered inputs relative to `R_CAT_1`: $R_p = 0.0050\ \mathrm{m}$ (oversized $10\ \mathrm{mm}$ spheres), $k_c = 0.010\ \mathrm{m/s}$, $k_d = 0.0080\ \mathrm{h^{-1}}$, $N_{\mathrm{TIS}} = 4.0$, $\mathrm{SEC}_{\mathrm{rxn}} = 0.95$, $\mathrm{SEC}_{\mathrm{sep}} = 1.35$, $C_{\mathrm{fixed,yr}} = 42{,}000\ \mathrm{CU/yr}$, $R_{\mathrm{solv}} = 93.0\%$.

- **Transport:** $\phi = 5.477$, $\eta = 0.4477$, $\mathrm{Da}_{\mathrm{ext}} = 0.0895$, $\eta_{\mathrm{ov}} = 0.4109$ ($< 0.55$) — **FAIL**.
- **Reactor:** $\bar{a}_{\mathrm{run}} = (1 - e^{-1.60})/1.60 = 0.4988$, $\mathrm{Da}_{\mathrm{eff}} = 0.9839$, $X_{\mathrm{rxn}} = 58.51\%$ ($< 80.0\%$), $\Delta P_{\mathrm{bed}} = 480.9\ \mathrm{Pa}$ — **FAIL**.
- **Thermal:** $\dot{Q}_{\mathrm{rxn},0} = 26{,}628\ \mathrm{W}$, $\psi_{\mathrm{th}} = 0.1236$ ($\le 0.300$) — **PASS**.
- **Separation:** $t_b = 62.50\ \mathrm{h}$, $R_{\mathrm{solv}} = 93.0\%$ — **PASS**.
- **Economics:** $\mathrm{SEC}_{\mathrm{tot}} = 2.300\ \mathrm{kW\cdot h/kg}$ ($> 2.00$), $\mathrm{LPRC} = 3.833 + 0.345 + 0.700 = 4.878\ \mathrm{CU/kg}$ ($> 4.50$) — **FAIL**.

## Evaluation candidate summary (`assignments/capstone-candidates.csv`)

| Candidate | $\phi$ | $\eta_{\mathrm{ov}}$ | $X_{\mathrm{rxn}}$ (%) | $\Delta P_{\mathrm{bed}}$ (Pa) | $\psi_{\mathrm{th}}$ | $t_b$ (h) | $R_{\mathrm{solv}}$ (%) | $\mathrm{SEC}_{\mathrm{tot}}$ (kW·h/kg) | $\mathrm{LPRC}$ (CU/kg) | Screens failed |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| P_CAT_1 | 4.930 | 0.4688 | 67.81 | 550.0 | 0.1410 | 62.50 | 95.0 | 1.300 | 3.028 | transport, reactor |
| P_CAT_2 | 2.091 | 0.7764 | 95.10 | 1960.9 | 0.2364 | 68.75 | 96.0 | 1.200 | 2.813 | none |
| P_CAT_3 | 0.632 | 0.9643 | 94.08 | 26957.8 | 0.6959 | 62.50 | 95.0 | 1.300 | 3.028 | reactor, thermal |
| P_CAT_4 | 2.191 | 0.7600 | 92.21 | 1677.0 | 0.2285 | 28.12 | 82.0 | 2.150 | 4.956 | separation, economics |

## Engineering interpretation and scope boundary

Candidate `P_CAT_2` is the unique all-pass design, balancing $1.80\ \mathrm{mm}$ pellets ($\eta_{\mathrm{ov}} = 0.7764$, $\Delta P_{\mathrm{bed}} = 1960.9\ \mathrm{Pa}$), high plug-flow discipline ($N_{\mathrm{TIS}} = 10$), generous cooling conductance ($UA = 10{,}000\ \mathrm{W/K}$, $\psi_{\mathrm{th}} = 0.2364$), $68.75\ \mathrm{h}$ adsorber run time, $96.0\%$ solvent recovery, and lowest cost ($\mathrm{LPRC} = 2.813\ \mathrm{CU/kg}$). By contrast, `P_CAT_1` suffers pore-diffusion starvation and rapid coking (`transport`, `reactor`), `P_CAT_3` crushes pellets to $0.50\ \mathrm{mm}$—eliminating pore diffusion ($\eta_{\mathrm{ov}} = 0.9643$) at the catastrophic cost of blowing Ergun $\Delta P = 26{,}957.8\ \mathrm{Pa}$ and thermal runaway $\psi_{\mathrm{th}} = 0.6959$ (`reactor`, `thermal`)—and `P_CAT_4` uses an undersized adsorber ($t_b = 28.12\ \mathrm{h}$) and degraded $82.0\%$ pervaporation recovery that drives excessive fresh solvent makeup and $\mathrm{LPRC} = 4.956\ \mathrm{CU/kg}$ (`separation`, `economics`). Passing these synthetic teaching screens confers no hazardous synthesis protocol, industrial plant or pressure-vessel approval, PE stamp, academic credit, or HR credentialing.
