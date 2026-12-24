# Capstone Project Guide: Synthetic Facility Microgrid Energy-Storage Integration Audit

## Project purpose and scope

This optional, ungraded capstone project integrates the electrochemical thermodynamics, polarization kinetics, round-trip efficiency decomposition, parabolic SEI capacity fade, Bernardi ohmic-plus-entropic thermal generation, off-grid autonomy sizing, uncertainty propagation, and diagnostic identifiability concepts of this course into one end-to-end systems audit. You will evaluate synthetic stationary energy-storage candidates sized for a fictional off-grid research facility requiring two days of electrical autonomy ($E_{\mathrm{day}} = 120.0\ \mathrm{kW\cdot h/day}$, $N_{\mathrm{aut}} = 2.0\ \mathrm{days}$, $E_{\mathrm{req}} = 240.0\ \mathrm{kW\cdot h}$), peak AC demand $P_{\mathrm{peak}} = 40.0\ \mathrm{kW}$, DC rack bus $V_{\mathrm{bus}} = 400.0\ \mathrm{V}$, and ambient temperature $T_{\mathrm{amb}} = 298.15\ \mathrm{K}$.

Every storage bank, parameter set, and threshold in this capstone is strictly `synthetic-original` and educational only. Passing these five algebraic teaching screens does **not** authorize UL 9540, UL 9540A, UL 1973, or UN 38.3 certification, NFPA 855 fire-safety compliance, battery-pack qualification, hazardous-electrolyte handling, or IEEE 1547 utility grid-interconnection deployment. Your deliverable is a reproducible five-link screening table and a structured analytical memo documenting per-link pass/fail flags, uncertainty and sensitivity margins, and explicit model boundaries.

## Dataset map and synthetic provenance

Two synthetic-original CSV tables in `assignments/` support the capstone:

- `assignments/capstone-rehearsal.csv` supplies two rehearsal banks (`R_ESS_1` and `R_ESS_2`) so you can verify every equation and unit conversion against the separate worked example in `assignments/capstone-worked-example.md`.
- `assignments/capstone-candidates.csv` supplies four evaluation candidates (`P_ESS_1` through `P_ESS_4`) designed to exhibit distinct coupled engineering trade-offs across LFP, NMC, and VRFB-like parameter sets.

Both tables share twenty-one columns: `candidate_id`, `data_status`, `E_nameplate_kWh`, `DoD_max`, `eta_inv`, `SOH_EOL`, `V_bus_V`, `R_pack_ohm`, `C_max_per_h`, `eta_coul`, `V_dis_avg_V`, `V_chg_avg_V`, `dEdT_pack_V_per_K`, `G_th_W_per_K`, `k_cyc_pct_sqrtN`, `N_life_cycles`, `capex_CU`, `E_day_kWh`, `N_aut_days`, `P_peak_kW`, and `notes`. Every row is explicitly tagged `synthetic-original`.

## Derivation: the five coupled storage screening equations

Compute every physical link directly from raw CSV inputs without collapsing distinct failure modes into a single weighted score:

### 1. End-of-life autonomy energy margin ($\Psi_E$)

Applying depth-of-discharge, inverter discharge efficiency, and end-of-life state-of-health derating to nameplate energy gives usable AC autonomy energy $E_{\mathrm{usable}}$ and dimensionless margin $\Psi_E$:

$$
E_{\mathrm{usable}} = E_{\mathrm{nameplate}} \, \mathrm{DoD}_{\max} \, \eta_{\mathrm{inv}} \, \mathrm{SOH}_{\mathrm{EOL}}, \qquad \Psi_E = \frac{E_{\mathrm{usable}}}{E_{\mathrm{day}} \, N_{\mathrm{aut}}}.
$$

*Synthetic teaching screen:* $\Psi_E \ge 1.00$ (facility survives the full two-day zero-generation outage at end of life).

### 2. Peak-power C-rate and ohmic DC bus voltage sag ($C_{\mathrm{peak}},\; \delta V_{\mathrm{sag}}$)

Meeting AC peak power $P_{\mathrm{peak}}$ ($\mathrm{kW}$) through an inverter of efficiency $\eta_{\mathrm{inv}}$ draws DC bus power $P_{\mathrm{DC}} = P_{\mathrm{peak}} / \eta_{\mathrm{inv}}$ and peak pack DC current $I_{\mathrm{peak}}$ (in $\mathrm{A}$), driving both the effective pack C-rate (in $\mathrm{h}^{-1}$) and fractional ohmic voltage sag across total pack resistance $R_{\mathrm{pack}}$:

$$
I_{\mathrm{peak}} = \frac{1000 \, P_{\mathrm{peak}}}{\eta_{\mathrm{inv}} \, V_{\mathrm{bus}}}, \qquad C_{\mathrm{peak}} = \frac{P_{\mathrm{peak}}}{\eta_{\mathrm{inv}} \, E_{\mathrm{nameplate}}}, \qquad \delta V_{\mathrm{sag}} = 100 \times \frac{I_{\mathrm{peak}} \, R_{\mathrm{pack}}}{V_{\mathrm{bus}}}.
$$

*Synthetic teaching screen:* $C_{\mathrm{peak}} \le C_{\max}$ **and** $\delta V_{\mathrm{sag}} \le 8.0\%$ (keeping DC bus voltage comfortably above inverter undervoltage trip limits).

### 3. AC-to-AC round-trip energy efficiency ($\eta_{\mathrm{RT,AC}}$)

Over a full charge–discharge cycle starting and ending at the AC facility bus, electrical energy traverses the inverter twice ($\eta_{\mathrm{inv}}^2$) in addition to cell Coulombic ($\eta_C$) and voltaic ($\bar{V}_d / \bar{V}_c$) efficiency:

$$
\eta_{\mathrm{RT,AC}} = 100 \times \eta_C \left(\frac{\bar{V}_d}{\bar{V}_c}\right) \eta_{\mathrm{inv}}^2.
$$

*Synthetic teaching screen:* $\eta_{\mathrm{RT,AC}} \ge 70.0\%$ (limiting daily solar recharge losses to under $30\%$).

### 4. Peak steady-state Bernardi thermal rise ($\Delta T_{\mathrm{ss}}$)

Under continuous peak discharge current $I_{\mathrm{peak}}$ at ambient $T_{\mathrm{amb}} = 298.15\ \mathrm{K}$, irreversible Joule heating plus reversible pack entropic heating ($S_{\mathrm{pack}} = \partial E_{\mathrm{pack}} / \partial T$ in $\mathrm{V/K}$, where negative $S_{\mathrm{pack}}$ adds exothermic heat on discharge) balances convective rejection through total rack thermal conductance $G_{\mathrm{th}}$ ($\mathrm{W/K}$):

$$
\dot{Q}_{\mathrm{peak}} = I_{\mathrm{peak}}^2 R_{\mathrm{pack}} - I_{\mathrm{peak}} T_{\mathrm{amb}} \left(\frac{\partial E_{\mathrm{pack}}}{\partial T}\right), \qquad \Delta T_{\mathrm{ss}} = \frac{\dot{Q}_{\mathrm{peak}}}{G_{\mathrm{th}}}.
$$

*Synthetic teaching screen:* $\Delta T_{\mathrm{ss}} \le 15.0\ \mathrm{K}$ (bounding continuous steady-state pack rise below $313.15\ \mathrm{K}$ to restrain Arrhenius SEI acceleration).

### 5. End-of-life parabolic retention and synthetic LCOS ($\mathrm{SOH}_{\mathrm{pred}},\; \mathrm{LCOS}$)

Evaluating parabolic cycle fade over $N_{\mathrm{life}}$ equivalent full cycles gives predicted final SOH, lifetime average retention $\overline{\mathrm{SOH}} = (1 + \mathrm{SOH}_{\mathrm{pred}}/100)/2$, cumulative delivered AC energy $E_{\mathrm{life}}$, and capital-only synthetic LCOS (in unitless $\mathrm{CU/(kW\cdot h)}$):

$$
\mathrm{SOH}_{\mathrm{pred}} = 100 - k_{\mathrm{cyc}}\sqrt{N_{\mathrm{life}}}, \qquad E_{\mathrm{life}} = N_{\mathrm{life}} \, E_{\mathrm{nameplate}} \, \mathrm{DoD}_{\max} \, \eta_{\mathrm{inv}} \, \overline{\mathrm{SOH}}, \qquad \mathrm{LCOS} = \frac{C_{\mathrm{capex}}}{E_{\mathrm{life}}}.
$$

*Synthetic teaching screen:* $\mathrm{SOH}_{\mathrm{pred}} \ge 80.0\%$ **and** $\mathrm{LCOS} \le 0.350\ \mathrm{CU/(kW\cdot h)}$. Notice that a candidate can fail Link 5 either by excessive degradation (low SOH) or by prohibitive capital cost per delivered kilowatt-hour (high LCOS)!

## Fully worked example

Verify your pipeline end to end on rehearsal candidate `R_ESS_1` from `assignments/capstone-rehearsal.csv` ($E_{\mathrm{nameplate}} = 400.0\ \mathrm{kW\cdot h}$, $\mathrm{DoD}_{\max} = 0.85$, $\eta_{\mathrm{inv}} = 0.94$, $\mathrm{SOH}_{\mathrm{EOL}} = 0.80$, $V_{\mathrm{bus}} = 400.0\ \mathrm{V}$, $R_{\mathrm{pack}} = 0.120\ \Omega$, $C_{\max} = 0.50\ \mathrm{h}^{-1}$, $\eta_C = 0.995$, $\bar{V}_d = 3.22\ \mathrm{V}$, $\bar{V}_c = 3.38\ \mathrm{V}$, $\partial E_{\mathrm{pack}}/\partial T = -0.020\ \mathrm{V/K}$, $G_{\mathrm{th}} = 220.0\ \mathrm{W/K}$, $k_{\mathrm{cyc}} = 0.25\ \%/\sqrt{\mathrm{cycle}}$, $N_{\mathrm{life}} = 3600$, $C_{\mathrm{capex}} = 220{,}000\ \mathrm{CU}$):

1. **Autonomy margin:** $E_{\mathrm{usable}} = 400.0(0.85)(0.94)(0.80) = 255.68\ \mathrm{kW\cdot h}$, giving $\Psi_E = 255.68 / 240.0 = 1.0653$ (**pass**, $\ge 1.00$).
2. **Peak C-rate and voltage sag:** $I_{\mathrm{peak}} = 40{,}000 / (0.94 \times 400.0) = 106.383\ \mathrm{A}$, $C_{\mathrm{peak}} = 40.0 / (0.94 \times 400.0) = 0.1064\ \mathrm{h}^{-1}$ ($\le 0.50$), and $\delta V_{\mathrm{sag}} = 100(106.383 \times 0.120)/400.0 = 3.19\%$ (**pass**, $\le 8.0\%$).
3. **Round-trip AC efficiency:** $\eta_{\mathrm{RT,AC}} = 100(0.995)(3.22 / 3.38)(0.94)^2 = 83.76\%$ (**pass**, $\ge 70.0\%$).
4. **Peak steady-state thermal rise:** $\dot{Q}_{\mathrm{peak}} = (106.383)^2(0.120) - (106.383)(298.15)(-0.020) = 1358.08 + 634.36 = 1992.44\ \mathrm{W}$, yielding $\Delta T_{\mathrm{ss}} = 1992.44 / 220.0 = 9.06\ \mathrm{K}$ (**pass**, $\le 15.0\ \mathrm{K}$).
5. **Lifecycle SOH and synthetic LCOS:** $\mathrm{SOH}_{\mathrm{pred}} = 100 - 0.25(60) = 85.00\%$ ($\ge 80.0\%$), $\overline{\mathrm{SOH}} = 0.9250$, $E_{\mathrm{life}} = 3600(400.0)(0.85)(0.94)(0.9250) = 1{,}064{,}333\ \mathrm{kW\cdot h}$, and $\mathrm{LCOS} = 220{,}000 / 1{,}064{,}333 = 0.2067\ \mathrm{CU/(kW\cdot h)}$ (**pass**, $\le 0.350$).

Contrast this with rehearsal candidate `R_ESS_2`, which passes autonomy ($\Psi_E = 1.0472$) and thermal rise ($\Delta T_{\mathrm{ss}} = 12.52\ \mathrm{K}$ thanks to a high $350\ \mathrm{W/K}$ cooling conductance) yet fails voltage sag ($8.52\% > 8.0\%$), AC round-trip efficiency ($63.87\% < 70.0\%$), SOH ($76.00\% < 80.0\%$), and LCOS ($0.3617 > 0.350$).

## Self-assessment milestones (Case Studio M1–M5) and verification protocol

Complete the five self-assessment milestones in `rubrics/case-studio.json`:
- **M1 (Pipeline implementation):** Code all five equations with explicit unit conversions and synthetic provenance labels.
- **M2 (Rehearsal reconciliation):** Reproduce `R_ESS_1` and `R_ESS_2` against `assignments/capstone-worked-example.md` and report every per-link flag separately.
- **M3 (Candidate evaluation & uncertainty):** Screen `P_ESS_1` through `P_ESS_4`, verify that `P_ESS_2` is the unique all-pass candidate, and propagate $\pm 2\%$ current, $\pm 5\%$ resistance, and $\pm 6\%$ conductance uncertainties into $\Delta T_{\mathrm{ss}}$.
- **M4 (Sensitivity & identifiability audit):** Perturb $R_{\mathrm{pack}}$ ($+50\%$ aging), ambient temperature, and $\eta_{\mathrm{inv}}$ to locate screen-flip boundaries, and explain why a single DC voltage-drop test cannot separate $R_s$ from nonlinear Butler-Volmer kinetics.
- **M5 (Non-operational limitations memo):** State at least two model idealizations (lumped isothermal pack, uniform series cells, constant resistance across SOC, or no cold-charging plating knee), propose a concrete analytical check for each, and explicitly disclaim UL 9540/UL 9540A/UL 1973 certification, NFPA 855 fire-safety clearance, battery-pack qualification, and IEEE 1547 grid-interconnection authorization.

Before finalizing your memo, double-check four common arithmetic traps: (1) convert $P_{\mathrm{peak}}$ from $\mathrm{kW}$ to $\mathrm{W}$ before dividing by $\eta_{\mathrm{inv}} V_{\mathrm{bus}}$ to obtain $I_{\mathrm{peak}}$ in amperes; (2) square $\eta_{\mathrm{inv}}$ in AC-to-AC round-trip efficiency because power crosses the inverter on both charge and discharge; (3) preserve the minus sign in $-I_{\mathrm{peak}} T_{\mathrm{amb}} (\partial E_{\mathrm{pack}}/\partial T)$ so negative $\partial E_{\mathrm{pack}}/\partial T$ correctly *adds* exothermic heat during discharge; and (4) distinguish `P_ESS_3` (which fails Link 5 on high LCOS despite $91.0\%$ SOH) from `P_ESS_4` (which fails Link 5 on low $74.8\%$ SOH despite acceptable LCOS).

## Out of scope

Never represent any passing synthetic candidate as certified for building installation, fire-propagation containment, hazardous-material transport, or utility interconnection. The capstone's sole educational aim is disciplined multi-physics screening, transparent uncertainty bookkeeping, and honest reporting of model limits.
