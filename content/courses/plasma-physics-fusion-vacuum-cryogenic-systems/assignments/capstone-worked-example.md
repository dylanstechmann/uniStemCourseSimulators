# Capstone Worked Example (Separate from Learner Guide)

This worked example uses exclusively `synthetic-original` inputs from `assignments/capstone-rehearsal.csv` and summarizes the expected five-link screening outcomes for `assignments/capstone-candidates.csv`. Every intermediate SI quantity is stated explicitly so learners can audit their spreadsheets or Python scripts independently. This material belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance; all outputs are strictly unclassified, educational, unreviewed, and formative-only, conferring **no nuclear or NRC reactor licensing, no tritium-handling clearance, no ASME BPVC pressure-vessel or vacuum-vessel approval, no high-voltage or cryogen-safety operational authorization, no Professional Engineer (PE) stamp, no academic credit, and no HR credentialing**.

## Synthetic screening thresholds summary

Standardized constants across all candidates: $e = 1.60217663 \times 10^{-19}\ \mathrm{C}$, $\mu_0 = 4\pi \times 10^{-7}\ \mathrm{H/m}$, $E_{\mathrm{DT}} = 17.6\ \mathrm{MeV}$, $Z_{\mathrm{imp}} = 6$ ($f_{\mathrm{DT}} = (6 - Z_{\mathrm{eff}})/5$), and $T_{\mathrm{amb}} = 300.0\ \mathrm{K}$.

1. **MHD equilibrium & stability (`mhd_stability`):** $q_{95} \ge 3.00$, $\beta_N \le 2.80$, and $f_G \le 0.85$.
2. **Fusion power balance & divertor (`fusion_divertor`):** $Q_{\mathrm{fus}} = P_{\mathrm{fus}} / P_{\mathrm{aux,req}} \ge 10.0$ and $q_{\mathrm{div}} \le 10.0\ \mathrm{MW/m^2}$.
3. **UHV conductance & base pressure (`vacuum`):** $P_{\mathrm{base}} \le 10.0\ \mu\mathrm{Pa}$ and $\tau_{\mathrm{vac}} = V_{\mathrm{vac}} / S_{\mathrm{eff}} \le 30.0\ \mathrm{s}$.
4. **Superconducting magnets & cryogenics (`magnet_cryo`):** $\Delta T_{\mathrm{marg}} \ge 5.0\ \mathrm{K}$, $e_{\mathrm{quench}} \le 250.0\ \mathrm{J/cm^3}$, and $P_{\mathrm{cryo}} \le 12.0\ \mathrm{MW}$.
5. **Plant power balance & economics (`plant_econ`):** $f_{\mathrm{recirc}} \le 30.0\%$, $P_{\mathrm{net}} \ge 150.0\ \mathrm{MW}$, and $\mathrm{SLEC} \le 90.0\ \mathrm{CU/(MW\cdot h)}$.

## Rehearsal candidate R_TOK_1 (all five screens pass)

- **MHD stability:** $q_{95} = 3.498$ ($\ge 3.00$), $V_p = 141.87\ \mathrm{m^3}$, $p = 0.8075\ \mathrm{MPa}$, $\beta_t = 2.506\%$, $\beta_N = 2.480$ ($\le 2.80$), $f_G = 0.684$ ($\le 0.85$) — **PASS**.
- **Fusion & divertor:** $W_{\mathrm{th}} = 171.84\ \mathrm{MJ}$, $f_{\mathrm{DT}} = 0.900$, $P_{\mathrm{fus}} = 629.95\ \mathrm{MW}$, $P_\alpha = 125.99\ \mathrm{MW}$, $P_{\mathrm{Br}} = 13.80\ \mathrm{MW}$, $P_{\mathrm{trans}} = 145.63\ \mathrm{MW}$, $P_{\mathrm{aux,req}} = 33.44\ \mathrm{MW}$, $Q_{\mathrm{fus}} = 18.84$ ($\ge 10.0$), $q_{\mathrm{div}} = 4.854\ \mathrm{MW/m^2}$ ($\le 10.0$) — **PASS**.
- **Vacuum:** $S_{\mathrm{eff}} = 6.857\ \mathrm{m^3/s}$, $P_{\mathrm{base}} = 7.583\ \mu\mathrm{Pa}$ ($\le 10.0$), $\tau_{\mathrm{vac}} = 20.42\ \mathrm{s}$ ($\le 30.0$) — **PASS**.
- **Magnet & cryo:** $\Delta T_{\mathrm{marg}} = 10.0\ \mathrm{K}$ ($\ge 5.0$), $e_{\mathrm{quench}} = 145.2\ \mathrm{J/cm^3}$ ($\le 250.0$), $\dot{Q}_{\mathrm{cold}} = 56{,}000\ \mathrm{W}$, $P_{\mathrm{cryo}} = 3.136\ \mathrm{MW}$ ($\le 12.0$) — **PASS**.
- **Plant & econ:** $P_{\mathrm{th}} = 738.99\ \mathrm{MW}$, $P_{\mathrm{gross}} = 295.59\ \mathrm{MW}$, $P_{\mathrm{recirc}} = 85.02\ \mathrm{MW}$, $P_{\mathrm{net}} = 210.57\ \mathrm{MW}$ ($\ge 150.0$), $f_{\mathrm{recirc}} = 28.76\%$ ($\le 30.0\%$), $\mathrm{SLEC} = 74.54\ \mathrm{CU/(MW\cdot h)}$ ($\le 90.0$) — **PASS**.

## Rehearsal candidate R_TOK_2 (fails mhd_stability, fusion_divertor, and plant_econ)

Key altered inputs relative to `R_TOK_1`: $B_0 = 6.50\ \mathrm{T}$, $I_p = 10.5\ \mathrm{MA}$, $\tau_E = 0.95\ \mathrm{s}$, $Z_{\mathrm{eff}} = 1.90$, $A_{\mathrm{div}} = 10.0\ \mathrm{m^2}$, $f_{\mathrm{rad,div}} = 0.40$, $C_{\mathrm{ann}} = 145.0\ \mathrm{MCU/yr}$.

- **MHD stability:** $q_{95} = 2.406$ ($< 3.00$), $\beta_t = 4.804\%$, $\beta_N = 3.271$ ($> 2.80$), $f_G = 0.652$ — **FAIL**.
- **Fusion & divertor:** $f_{\mathrm{DT}} = 0.820$, $P_{\mathrm{fus}} = 522.94\ \mathrm{MW}$, $P_{\mathrm{Br}} = 17.48\ \mathrm{MW}$, $P_{\mathrm{trans}} = 180.89\ \mathrm{MW}$, $P_{\mathrm{aux,req}} = 93.78\ \mathrm{MW}$, $Q_{\mathrm{fus}} = 5.576$ ($< 10.0$), $q_{\mathrm{div}} = 10.85\ \mathrm{MW/m^2}$ ($> 10.0$) — **FAIL**.
- **Vacuum:** $P_{\mathrm{base}} = 7.583\ \mu\mathrm{Pa}$, $\tau_{\mathrm{vac}} = 20.42\ \mathrm{s}$ — **PASS**.
- **Magnet & cryo:** $\Delta T_{\mathrm{marg}} = 10.0\ \mathrm{K}$, $e_{\mathrm{quench}} = 145.2\ \mathrm{J/cm^3}$, $P_{\mathrm{cryo}} = 3.136\ \mathrm{MW}$ — **PASS**.
- **Plant & econ:** $P_{\mathrm{gross}} = 271.79\ \mathrm{MW}$, $P_{\mathrm{recirc}} = 205.70\ \mathrm{MW}$, $P_{\mathrm{net}} = 66.08\ \mathrm{MW}$ ($< 150.0$), $f_{\mathrm{recirc}} = 75.69\%$ ($> 30.0\%$), $\mathrm{SLEC} = 313.1\ \mathrm{CU/(MW\cdot h)}$ ($> 90.0$) — **FAIL**.

## Evaluation candidate summary (`assignments/capstone-candidates.csv`)

| Candidate | $q_{95}$ | $\beta_N$ | $Q_{\mathrm{fus}}$ | $q_{\mathrm{div}}$ (MW/m²) | $P_{\mathrm{base}}$ (µPa) | $e_{\mathrm{quench}}$ (J/cm³) | $P_{\mathrm{cryo}}$ (MW) | $f_{\mathrm{recirc}}$ (%) | $P_{\mathrm{net}}$ (MW) | $\mathrm{SLEC}$ (CU/MW·h) | Screens failed |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| P_TOK_1 | 2.303 | 4.217 | 47.83 | 5.342 | 7.583 | 145.2 | 3.136 | 12.86 | 427.0 | 36.76 | mhd_stability |
| P_TOK_2 | 3.637 | 2.393 | 32.01 | 3.903 | 5.943 | 121.3 | 2.744 | 19.19 | 254.8 | 58.80 | none |
| P_TOK_3 | 3.498 | 2.480 | 4.901 | 10.85 | 44.69 | 145.2 | 3.136 | 84.28 | 39.39 | 398.5 | fusion_divertor, vacuum, plant_econ |
| P_TOK_4 | 3.498 | 2.480 | 18.84 | 4.854 | 7.583 | 312.3 | 20.78 | 34.73 | 192.9 | 110.9 | magnet_cryo, plant_econ |

## Engineering interpretation and scope boundary

Candidate `P_TOK_2` is the sole all-pass design, pairing high-field $9.40\ \mathrm{T}$ $20\ \mathrm{K}$ $\mathrm{REBCO}$ magnets ($q_{95} = 3.637$, $\beta_N = 2.393$, $P_{\mathrm{cryo}} = 2.744\ \mathrm{MW}$) with clean baked UHV ducts ($P_{\mathrm{base}} = 5.943\ \mu\mathrm{Pa}$), strong burning gain ($Q_{\mathrm{fus}} = 32.01$), modest divertor heat load ($3.903\ \mathrm{MW/m^2}$), low recirculating power ($19.19\%$), and lowest cost ($\mathrm{SLEC} = 58.80\ \mathrm{CU/(MW\cdot h)}$). By contrast, `P_TOK_1` illustrates the classic high-power MHD trap—producing $427.0\ \mathrm{MW}$ net electricity on paper while violating both $q_{95} = 2.303 < 3.00$ and $\beta_N = 4.217 > 2.80$ (guaranteed ideal disruption!). Candidate `P_TOK_3` fails `vacuum` ($44.69\ \mu\mathrm{Pa}$, $\tau_{\mathrm{vac}} = 43.75\ \mathrm{s}$), `fusion_divertor` ($Q_{\mathrm{fus}} = 4.901$, $q_{\mathrm{div}} = 10.85\ \mathrm{MW/m^2}$), and `plant_econ` ($f_{\mathrm{recirc}} = 84.28\%$), while `P_TOK_4` exposes the severe $4.2\ \mathrm{K}$ LTS quench and Carnot cryoplant penalty ($\Delta T_{\mathrm{marg}} = 3.8\ \mathrm{K}$, $e_{\mathrm{quench}} = 312.3\ \mathrm{J/cm^3}$, $P_{\mathrm{cryo}} = 20.78\ \mathrm{MW}$, $f_{\mathrm{recirc}} = 34.73\%$, $\mathrm{SLEC} = 110.9\ \mathrm{CU/(MW\cdot h)}$). Passing these synthetic teaching screens confers no nuclear or NRC licensing, ASME vessel stamping, high-voltage/cryogen-safety clearance, PE stamp, academic credit, or HR credentialing.
