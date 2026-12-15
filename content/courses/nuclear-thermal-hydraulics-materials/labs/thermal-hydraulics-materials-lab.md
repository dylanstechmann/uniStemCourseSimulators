# Virtual Lab: Synthetic Two-Phase Loop, DNBR, and Fuel-Cladding Trace Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Nuclear Thermal-Hydraulics, Shielding & Fuel Materials (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every channel mass flux, slip ratio, heat flux, swelling fraction, and cladding oxide reading in [th-materials-traces.csv](/api/v1/courses/nuclear-thermal-hydraulics-materials/resources/labs/th-materials-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents an experimental loop measurement, operational reactor authorization, or regulatory qualification record.

## 1. Investigation Question and Learning Objectives

Coupled thermal-hydraulic and materials diagnostics track two-phase void fraction ($\alpha$), local boiling-crisis margin ($\text{DNBR}$), structural void swelling ($\Delta V/V_0$), and parabolic cladding oxidation ($\delta_{\text{ox}}$). When synthetic records `THM01` through `THM06` are logged across two correlated parameter sweeps (`coolant-sweep` and `flux-materials-sweep`), how do we audit model consistency while preserving unrecorded channels and sweep provenance?

By completing this virtual lab, you will:
1. Recompute two-phase slip void fraction $\alpha$ and boiling-crisis margin $\text{DNBR}$ across synthetic channel records `THM01`–`THM06`, flagging dynamic or correlation mismatches.
2. Recompute cumulative fast-neutron dose (dpa), steady-state void swelling $\Delta V/V_0$, and parabolic cladding oxide thickness $\delta_{\text{ox}}$.
3. Preserve blank unrecorded cells (`THM05` oxide thickness) as missing evidence rather than zero, and distinguish correlated sweeps from independent random replicates.

## 2. Dataset and Data Dictionary

Download [th-materials-traces.csv](/api/v1/courses/nuclear-thermal-hydraulics-materials/resources/labs/th-materials-traces.csv) and work on a preserved copy. Confirm **6** rows (`THM01`–`THM06`) and **23** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_channel` | string | Synthetic channel IDs (`Synthetic-Loop-A1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `coolant-sweep` (`THM01..THM03`) and `flux-materials-sweep` (`THM04..THM06`) are correlated parametric sweeps |
| `mass_flux_kg_m2_s`, `quality_x`, `rho_f_kg_m3`, `rho_g_kg_m3`, `slip_ratio` | $\text{kg/(m}^2\cdot\text{s)}$, –, $\text{kg/m}^3$, $\text{kg/m}^3$, – | Channel mass flux $G$, flow quality $x$, phase densities, and slip ratio $S$ |
| `q_flux_mw_m2`, `q_chf_mw_m2`, `recorded_alpha`, `recorded_dnbr` | $\text{MW/m}^2$, $\text{MW/m}^2$, –, – | Local heat flux $q''$, predicted CHF $q''_{\text{CHF}}$, recorded $\alpha$, and recorded $\text{DNBR}$ |
| `fast_flux_cm2_s`, `sigma_d_cm2`, `exposure_years`, `dpa_0`, `swelling_slope_pct_per_dpa` | $\text{cm}^{-2}\cdot\text{s}^{-1}$, $\text{cm}^2$, yr, dpa, %/dpa | Fast flux $\phi_{\text{fast}}$, damage cross section $\bar{\sigma}_D$, duration, incubation $\text{dpa}_0$, and slope $S_0$ |
| `t_clad_k`, `ox_rate_um2_h`, `duration_h` | K, $\mu\text{m}^2/\text{h}$, h | Cladding temperature, parabolic rate $k_p$, and exposure hours |
| `recorded_swelling_pct`, `recorded_ox_um`, `evidence_status` | %, $\mu\text{m}$, string | Recorded swelling, oxide thickness (blank in `THM05`), and audit status |

## 3. Governing Equations

1. **Separated-flow slip void fraction:**
   $$\alpha_{\text{pred}} = \frac{1}{1 + \left(\frac{1 - x}{x}\right)\left(\frac{\rho_g}{\rho_f}\right) S}.$$
2. **Local DNBR ratio:**
   $$\text{DNBR}_{\text{pred}} = \frac{q''_{\text{CHF}}}{q''}.$$
3. **Cumulative dpa and void swelling ($1\text{ yr} = 3.1536 \times 10^7\text{ s}$):**
   $$D_{\text{dpa}} = \bar{\sigma}_D\,\phi_{\text{fast}}\,t_{\text{yr}}\,(3.1536 \times 10^7), \qquad \left(\frac{\Delta V}{V_0}\right)_{\text{pred}} = \max\!\left[0,\; S_0\,(D_{\text{dpa}} - \text{dpa}_0)\right].$$
4. **Parabolic cladding oxide thickness:**
   $$\delta_{\text{ox,pred}} = \sqrt{k_p\,t_{\text{h}}}.$$

## 4. Worked Reconciliation of Record `THM01`

For `THM01` (`Synthetic-Loop-A1`, part of `coolant-sweep`):
- **Void fraction:** $\alpha_{\text{pred}} = \frac{1}{1 + (9.00)(36.0/740.0)(1.60)} = \frac{1}{1 + 0.70054} = 0.58805$, matching `0.58805`.
- **DNBR:** $\text{DNBR}_{\text{pred}} = 2.40 / 1.20 = 2.0000$, matching `2.0000`.
- **Void swelling:** $D_{\text{dpa}} = 8.50 \times 10^{-22} \times 2.40 \times 10^{14} \times 3.00 \times 3.1536 \times 10^7 = 19.300\text{ dpa}$, giving $0.250(19.300 - 10.0) = 2.3250\%$, matching `2.3250`.
- **Parabolic oxide:** $\delta_{\text{ox,pred}} = \sqrt{0.400 \times 4000.0} = \sqrt{1600} = 40.000\,\mu\text{m}$, matching `40.000`.

## 5. Analysis Sequence and Self-Check

1. Recompute $\alpha_{\text{pred}}$ and $\text{DNBR}_{\text{pred}}$ across `THM01`–`THM06`. Notice that in `THM04`, $q''_{\text{CHF}}/q'' = 2.10/1.50 = 1.4000$, whereas the logged channel reads `2.240` (`dnbr-channel-mismatch`), indicating a $1.60\times$ discrepancy from an unmodeled axial peaking or correlation shift.
2. Recompute $\delta_{\text{ox,pred}}$ where recorded (`THM01`–`THM04`, `THM06`), and preserve `THM05`'s blank `recorded_ox_um` cell (`oxide-channel-unrecorded`) without imputing zero oxide thickness.
3. Recognize that `THM01`–`THM03` vary quality $x$ and slip $S$ at fixed flux and dpa (`coolant-sweep`), so their identical `2.3250%` swelling values are repeated deterministic outputs of one irradiation condition rather than three independent materials trials.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic two-phase loop, DNBR, and materials trace reconciliation`).

## 6. Limits and Provenance

All traces are synthetic mathematical records without experimental noise, instrumentation calibration, or regulatory safety standing. Original lab guide and CSV: CC BY 4.0, AI-assisted authoring.
