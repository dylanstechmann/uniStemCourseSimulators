# Virtual Lab: Synthetic Air-Displacement Compressibility, Gravimetric Calibration & Schedule Makespan Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Autonomous Laboratories, Liquid Handling & Closed-Loop Experimentation (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every run record, fluid property, gravimetric reading, optical absorbance, and cycle time in [liquid-handling-traces.csv](/api/v1/courses/autonomous-labs-automation/resources/labs/liquid-handling-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here is a physical laboratory measurement or proprietary liquid-class recipe.

## 1. Experimental Question and Learning Objectives

Automated liquid-handling workcells combine compressible air-displacement mechanics, viscous Poiseuille suction, analytical load-cell buoyancy metrology, optical Beer-Lambert checks, and Little's Law pipeline scheduling. Given six synthetic workcell trace records `LH01` through `LH06` in [liquid-handling-traces.csv](/api/v1/courses/autonomous-labs-automation/resources/labs/liquid-handling-traces.csv), how do we reconcile theoretical aspirated volumes against buoyancy-corrected gravimetric mass, flag partial-clog mismatches, invert optical absorbances while preserving missing channels, and verify incubator occupancy?

By completing this virtual lab, you will:
1. Recompute air-displacement Boyle dead-volume deficits $\Delta V_{\text{boyle}}$ and Hagen-Poiseuille aspiration pressure drops $\Delta P_{\text{HP}}$ from fluid and tip geometry parameters.
2. Convert apparent gravimetric mass readings $m_{\text{app}}$ into buoyancy-corrected true volumes $V_{\text{grav}}$, flagging calibration mismatches (`LH04`) while preserving missing channels (`LH05`) without zero imputation.
3. Calculate Beer-Lambert solute concentrations $c_{\text{opt}}$ and Little's Law residence times $W_{\text{res}}$ across correlated multi-channel synthetic traces.

## 2. Dataset and Data Dictionary

Download [liquid-handling-traces.csv](/api/v1/courses/autonomous-labs-automation/resources/labs/liquid-handling-traces.csv) and work on a preserved copy. Confirm there are **6** unique rows (`LH01` through `LH06`) and **18** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `synthetic_run` | string | Synthetic record and run identifiers (`SynthRun-A1..F6`) |
| `data_status` | string | Must remain `synthetic-original` |
| `target_vol_ul`, `dead_vol_ul` | $\mu\text{L}$ | Commanded piston stroke $V_t$ and air-cushion dead volume $V_d$ |
| `fluid_density_kg_m3`, `head_height_mm` | $\text{kg/m}^3$, $\text{mm}$ | Fluid density $\rho$ and aspirated liquid column height $h$ |
| `viscosity_mpa_s`, `tip_length_mm`, `tip_radius_mm`, `flow_rate_ul_s` | $\text{mPa}\cdot\text{s}$, $\text{mm}$, $\text{mm}$, $\mu\text{L/s}$ | Fluid viscosity $\mu$, tip orifice length $L_{\text{tip}}$, inner radius $r_{\text{tip}}$, and flow rate $Q$ |
| `gravimetric_delta_mg` | $\text{mg}$ | Apparent load-cell mass reading $m_{\text{app}}$; blank in `LH05` means unrecorded |
| `absorbance_au`, `molar_absorptivity_m_cm`, `pathlength_cm` | AU, $\text{M}^{-1}\text{cm}^{-1}$, $\text{cm}$ | Optical absorbance $A$ (blank in `LH05`), $\varepsilon$, and vertical pathlength $\ell$ |
| `cycle_time_s`, `incubator_wip_plates` | $\text{s}$, plates | Steady pipeline cycle time $T_{\text{cycle}}$ and incubator WIP count $L_{\text{wip}}$ |
| `evidence_status` | string | `complete`, `boyle-gravimetric-mismatch`, or `gravimetric-optical-unrecorded` |

Note that rows `LH01`–`LH06` represent correlated synthetic protocol scenarios rather than independent random samples from one distribution.

## 3. Governing Equations and Constants

Use sea-level ambient pressure $P_0 = 101325\text{ Pa}$, gravitational acceleration $g = 9.80665\text{ m/s}^2$, air density $\rho_{\text{air}} = 1.20\text{ kg/m}^3$, and calibration-weight density $\rho_{\text{cal}} = 8000\text{ kg/m}^3$:

1. **Boyle air-cushion deficit and predicted aspirated volume:**
   $$\Delta P_h = \rho g h \quad [\text{Pa}], \qquad \Delta V_{\text{boyle}} = V_d \frac{\Delta P_h}{P_0 - \Delta P_h} \quad [\mu\text{L}], \qquad V_{\text{asp}} = V_t - \Delta V_{\text{boyle}}$$
2. **Viscous Hagen-Poiseuille aspiration pressure drop:**
   Convert $\mu$ to $\text{Pa}\cdot\text{s}$ ($1\text{ mPa}\cdot\text{s} = 10^{-3}\text{ Pa}\cdot\text{s}$), $L_{\text{tip}}$ and $r_{\text{tip}}$ to meters, and $Q$ to $\text{m}^3/\text{s}$ ($1\ \mu\text{L/s} = 10^{-9}\text{ m}^3/\text{s}$):
   $$\Delta P_{\text{HP}} = \frac{8 \mu L_{\text{tip}} Q}{\pi r_{\text{tip}}^4} \quad [\text{Pa}]$$
3. **Buoyancy-corrected gravimetric volume** (with $\rho_{\text{g/mL}} = \rho / 1000$):
   $$V_{\text{grav}} = \frac{m_{\text{app}}}{\rho_{\text{g/mL}}} \cdot \frac{1 - \rho_{\text{air}} / \rho_{\text{cal}}}{1 - \rho_{\text{air}} / \rho}$$
4. **Beer-Lambert concentration and Little's Law incubator residence time:**
   $$c_{\text{opt}} = \frac{A}{\varepsilon \ell} \quad [\text{M}], \qquad W_{\text{res}} = L_{\text{wip}} \cdot T_{\text{cycle}} \quad [\text{s}]$$

## 4. Worked Reconciliation of Record `LH01`

For `LH01` (`SynthRun-A1`):
- **Boyle deficit:** $\Delta P_h = 998.0 \times 9.80665 \times 0.0420 = 411.06\text{ Pa}$. Then $\Delta V_{\text{boyle}} = 220.0 \times \frac{411.06}{101325 - 411.06} = 0.8961\ \mu\text{L}$, predicting $V_{\text{asp}} = 100.0 - 0.8961 = 99.1039\ \mu\text{L}$.
- **Hagen-Poiseuille pressure drop:** $\Delta P_{\text{HP}} = \frac{8(0.0010)(0.0120)(4.50 \times 10^{-8})}{\pi(3.50 \times 10^{-4})^4} = 91.64\text{ Pa}$.
- **Gravimetric volume:** With $m_{\text{app}} = 98.8016\text{ mg}$ and buoyancy factor $(1 - 1.20/8000)/(1 - 1.20/998) = 1.001054$, $V_{\text{grav}} = (98.8016 / 0.998) \times 1.001054 = 99.1039\ \mu\text{L}$, matching $V_{\text{asp}}$ exactly.
- **Optical & Little's Law:** $c_{\text{opt}} = 0.640 / (16000 \times 0.50) = 8.00 \times 10^{-5}\text{ M}$ ($80.0\ \mu\text{M}$), and $W_{\text{res}} = 4 \times 180.0 = 720.0\text{ s}$.

## 5. Analysis Sequence and Self-Check

1. Recompute $\Delta V_{\text{boyle}}$, $V_{\text{asp}}$, and $V_{\text{grav}}$ across all recorded rows (`LH01`–`LH04`, `LH06`). Verify why `LH04` (`boyle-gravimetric-mismatch`) exhibits a large negative residual ($V_{\text{grav}} = 88.77\ \mu\text{L}$ vs. predicted $V_{\text{asp}} = 98.84\ \mu\text{L}$, indicating a $10.06\ \mu\text{L}$ under-delivery from partial tip clog or air bubble).
2. Leave `LH05` (`gravimetric-optical-unrecorded`) explicitly blank/unrecorded for gravimetric and optical metrics rather than imputing zeros.
3. Recompute $\Delta P_{\text{HP}}$ across `LH01`–`LH06` (identifying `LH02` as the highest viscous load at $1980.6\text{ Pa}$) and complete the public formative checks in **Practice gradebook**.

## 6. Limits and Provenance

All traces are synthetic mathematical outputs without experimental noise, dynamic tip wetting films, or hardware validation. Original text and dataset: CC BY 4.0, AI-assisted synthetic authoring.
