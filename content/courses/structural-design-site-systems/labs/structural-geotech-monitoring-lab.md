# Virtual Lab: Structural-Geotechnical Monitoring and Drainage Trace Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Structural Design & Site Civil Systems (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every footing geometry, clay consolidation parameter, pore-pressure dissipation ratio, retaining wall thrust, and storm intensity in [structural-geotech-traces.csv](/api/v1/courses/structural-design-site-systems/resources/labs/structural-geotech-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents a real site boring, field instrumentation log, or municipal permit submittal.

## 1. Investigation Question and Learning Objectives

Integrated civil site monitoring combines shallow-foundation bearing checks ($FS_b$), 1D primary consolidation settlements ($\Delta H$), vibrating-wire piezometer dissipation ratios ($U_z$), cantilever retaining-wall stability ($P_a, FS_{SL}$), inclinometer wall profiles, and storm-drainage peak runoff ($Q_p$). When synthetic monitoring records `SG01` through `SG06` are collected across two correlated site-campaign series (`north-wing` and `south-wing`), how do we audit physical consistency across channels while flagging lagging pore-pressure dissipation and preserving unrecorded instrumentation channels?

By completing this virtual lab, you will:
1. Recompute Terzaghi square-footing bearing safety factors $FS_b$ and 1D normally consolidated settlements $\Delta H$ across monitoring stations `SG01`–`SG06`.
2. Reconcile Rankine active wall thrusts $P_a$, Rational peak stormwater discharges $Q_p$, and Terzaghi pore-pressure dissipation ratios $U_z$, isolating `SG04`'s pore-pressure lag mismatch.
3. Preserve blank unrecorded inclinometer channels (`SG05`) without zero imputation and distinguish correlated campaign sweeps (`north-wing`, `south-wing`) from independent statistical samples.

## 2. Dataset and Data Dictionary

Download [structural-geotech-traces.csv](/api/v1/courses/structural-design-site-systems/resources/labs/structural-geotech-traces.csv) and work on a preserved copy. Confirm **6** rows (`SG01` through `SG06`) and **29** columns:

| Column Group | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `site_station`, `data_status`, `campaign_series` | string | Synthetic station IDs (`Station-NW-1..3`, `Station-SW-1..3`), `synthetic-original`, correlated `north-wing` (`SG01..SG03`) and `south-wing` (`SG04..SG06`) sweeps |
| `footing_width_m`, `embedment_df_m`, `soil_cohesion_kpa`, `nc_factor`, `nq_factor`, `ngamma_factor`, `soil_unit_weight_kn_m3`, `applied_stress_kpa` | $\text{m}$, $\text{kPa}$, $\text{kN/m}^3$ | Square footing width $B$, depth $D_f$, cohesion $c'$, bearing factors $(N_c, N_q, N_\gamma)$, unit weight $\gamma$, and contact stress $q_{\text{app}}$ |
| `clay_thickness_m`, `e0`, `cc`, `sigma_v0_kpa`, `delta_sigma_kpa`, `time_factor_tv`, `measured_pore_dissipation_ratio` | $\text{m}$, —, $\text{kPa}$, — | Compressible clay thickness $H_0$, $e_0$, $C_c$, $\sigma'_0$, $\Delta\sigma'$, Terzaghi time factor $T_v$, and recorded piezometer dissipation $U_z$ |
| `wall_height_m`, `backfill_gamma_kn_m3`, `ka_coeff`, `wall_weight_kn_m`, `base_tan_delta` | $\text{m}$, $\text{kN/m}^3$, —, $\text{kN/m}$ | Retaining wall height $H_w$, backfill $\gamma_b$, Rankine $K_a$, wall weight $W$, and base friction $\tan\delta_b$ |
| `drainage_area_ha`, `runoff_coeff`, `rain_intensity_mm_h`, `measured_inclinometer_mm`, `evidence_status` | $\text{ha}$, —, $\text{mm/h}$, $\text{mm}$, string | Rational catchment $A, C, i$; inclinometer top deflection (blank in `SG05`, never zero!); status flag (`complete`, `pore-pressure-lag-mismatch`, `inclinometer-channel-unrecorded`) |

## 3. Governing Equations

1. **Square-footing Terzaghi bearing capacity and safety factor:**
   $$q_u = 1.3\,c'\,N_c + (\gamma D_f)\,N_q + 0.4\,\gamma\,B\,N_\gamma\quad [\text{kPa}], \qquad FS_b = \frac{q_u}{q_{\text{app}}}.$$
2. **1D normally consolidated settlement and early-time dissipation ($T_v \le 0.28$):**
   $$\Delta H = \frac{H_0 \times 1000}{1 + e_0}\,C_c\,\log_{10}\left(\frac{\sigma'_0 + \Delta\sigma'}{\sigma'_0}\right)\quad [\text{mm}], \qquad U_{z,\text{pred}} = \sqrt{\frac{4\,T_v}{\pi}}.$$
3. **Rankine active wall thrust, sliding safety, and Rational runoff:**
   $$P_a = \frac{1}{2} K_a\,\gamma_b\,H_w^2\quad [\text{kN/m}], \qquad FS_{SL} = \frac{W\tan\delta_b}{P_a}, \qquad Q_p = \frac{C\,i\,A}{360}\quad [\text{m}^3/\text{s}].$$

## 4. Worked Reconciliation of Record `SG01`

For `SG01` (`Station-NW-1`, `north-wing`):
- **Bearing capacity:** $q_u = 1.3(18.0)(25.13) + (18.5)(1.20)(12.72) + 0.4(18.5)(2.40)(9.70) = 588.04 + 282.38 + 172.27 = 1042.70\text{ kPa}$, giving $FS_b = 1042.70 / 260.0 = 4.010$.
- **Consolidation and piezometer check:** $\Delta H = \frac{3000}{1.85}(0.24)\log_{10}(145/100) = 62.94\text{ mm}$, and $U_{z,\text{pred}} = \sqrt{4(0.120)/\pi} = 0.3909$, matching `measured_pore_dissipation_ratio = 0.391`.
- **Retaining wall and runoff:** $P_a = 0.5(0.333)(19.0)(4.20)^2 = 55.80\text{ kN/m}$ with $FS_{SL} = 185.0(0.520)/55.80 = 1.724$, and $Q_p = 0.65(72.0)(1.80)/360 = 0.2340\text{ m}^3/\text{s}$.

## 5. Analysis Sequence and Self-Check

1. Recompute $FS_b$, $\Delta H$, $U_{z,\text{pred}}$, $P_a$, and $Q_p$ across all six stations `SG01`–`SG06`. Verify why `SG04` triggers `pore-pressure-lag-mismatch`: for $T_v = 0.180$, $U_{z,\text{pred}} = 0.4787$, whereas the piezometer reports only $0.240$, signaling partial drain clogging or lower true $c_v$ leaving substantial future consolidation unresolved.
2. Keep `SG05`'s blank `measured_inclinometer_mm` explicitly unrecorded (`inclinometer-channel-unrecorded`)—never substitute `0.0 mm`, while still retaining its valid bearing, piezometer, and runoff entries.
3. Recognize that `SG01`–`SG03` share identical `north-wing` baseline soil/wall properties and `SG04`–`SG06` share identical `south-wing` soil/wall properties; neither group represents independent site replicates.
4. Complete the formative check in **Practice gradebook** (`Virtual lab: structural-geotechnical monitoring and drainage trace reconciliation`).

## 6. Limits and Provenance

All station traces are synthetic mathematical outputs free of field calibration uncertainty or construction tolerances. This virtual lab provides no PE structural stamp, municipal building-permit sign-off, OSHA excavation safety authorization, or field geotechnical clearance. Original reading and CSV: CC BY 4.0, AI-assisted synthetic authoring.
