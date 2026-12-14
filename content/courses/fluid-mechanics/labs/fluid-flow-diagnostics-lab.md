# Virtual Lab: Synthetic Pipe-Friction, Open-Channel Jump, and Normal-Shock Trace Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Fluid Mechanics (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every conduit, channel depth, Mach number, and total pressure value in [fluid-flow-traces.csv](/api/v1/courses/fluid-mechanics/resources/labs/fluid-flow-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents physical laboratory measurements, industrial piping inspection, or aerodynamic certification.

## 1. Investigation Question and Learning Objectives

Multi-regime fluid diagnostics combine viscous closed-conduit head loss ($h_L$), free-surface hydraulic-jump dissipation ($y_2, h_{\text{jump}}$), and supersonic Rankine–Hugoniot normal-shock recovery ($M_2, p_{02}$). When synthetic records `FM01` through `FM06` are logged across two correlated parameter sweeps (`pipe-loop` and `shock-channel`), how do we reconcile governing models against recorded channels while preserving unrecorded blank entries and avoiding false statistical independence?

By completing this virtual lab, you will:
1. Recompute Darcy–Weisbach plus minor-loss head loss $h_L$ and Belanger open-channel conjugate depth $y_2$ across synthetic traces `FM01`–`FM06`.
2. Verify Rankine–Hugoniot normal-shock downstream Mach $M_2$ and stagnation pressure $p_{02}$, flagging the `FM04` total-pressure anomaly.
3. Preserve blank unrecorded fields (`FM05`) and correlated parameter-sweep provenance without false independence claims.

## 2. Dataset and Data Dictionary

Download [fluid-flow-traces.csv](/api/v1/courses/fluid-mechanics/resources/labs/fluid-flow-traces.csv) and work on a preserved copy. Confirm **6** rows (`FM01`–`FM06`) and **21** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_rig` | string | Synthetic trace and rig identifiers (`Synthetic-Rig-A1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `pipe-loop` (`FM01..FM03`) and `shock-channel` (`FM04..FM06`) are correlated sweeps |
| `pipe_diameter_m`, `pipe_length_m`, `velocity_m_s`, `kinematic_visc_m2_s` | $\text{m}$, $\text{m}$, $\text{m/s}$, $\text{m}^2/\text{s}$ | Pipe diameter $D$, length $L$, speed $V$, kinematic viscosity $\nu$ |
| `darcy_f`, `minor_k_sum`, `measured_head_loss_m` | dimensionless, $\text{m}$ | Darcy friction factor $f$, minor loss sum $\sum K_L$, and head loss $h_L$ |
| `upstream_depth_m`, `upstream_velocity_m_s`, `measured_conjugate_depth_m` | $\text{m}$, $\text{m/s}$, $\text{m}$ | Jump upstream depth $y_1$, speed $V_1$, and conjugate depth $y_2$ |
| `measured_jump_loss_m` | $\text{m}$ | Jump dissipation $h_{\text{jump}}$; blank in `FM05` means unrecorded (never zero!) |
| `gamma_gas`, `upstream_mach`, `upstream_total_kpa` | dimensionless, $\text{kPa}$ | Ideal-gas $\gamma$, upstream Mach $M_1$, and total pressure $p_{01}$ |
| `measured_downstream_mach`, `measured_total_kpa`, `evidence_status` | dimensionless, $\text{kPa}$, string | Downstream $M_2$, $p_{02}$, and status (`complete`, `shock-total-pressure-mismatch`, `jump-channel-unrecorded`) |

## 3. Governing Equations

1. **Darcy–Weisbach + minor pipe head loss ($g = 9.81\text{ m/s}^2$):**
   $$h_L = \left(f\frac{L}{D} + \sum K_L\right)\frac{V^2}{2g}.$$
2. **Belanger conjugate depth and hydraulic-jump head loss ($Fr_1 = V_1 / \sqrt{g y_1}$):**
   $$y_2 = \frac{y_1}{2}\left(\sqrt{1 + 8 Fr_1^2} - 1\right), \qquad h_{\text{jump}} = \frac{(y_2 - y_1)^3}{4 y_1 y_2}.$$
3. **Rankine–Hugoniot normal shock ($\gamma = 1.40$):**
   $$M_2 = \sqrt{\frac{M_1^2 + \frac{2}{\gamma - 1}}{\frac{2\gamma}{\gamma - 1} M_1^2 - 1}}, \qquad \frac{p_{02}}{p_{01}} = \left[\frac{(\gamma + 1) M_1^2}{(\gamma - 1) M_1^2 + 2}\right]^{\frac{\gamma}{\gamma - 1}} \left[\frac{\gamma + 1}{2\gamma M_1^2 - (\gamma - 1)}\right]^{\frac{1}{\gamma - 1}}.$$

## 4. Worked Reconciliation of Record `FM01`

For `FM01` (`Synthetic-Rig-A1`, part of `pipe-loop`):
- **Pipe head loss:** $h_L = \left(0.0210 \times \frac{40.0}{0.080} + 2.40\right)\frac{2.20^2}{2 \times 9.81} = 12.90 \times 0.2467 = 3.1823\text{ m}$.
- **Open-channel hydraulic jump:** $Fr_1 = \frac{5.20}{\sqrt{9.81 \times 0.300}} = 3.031$, giving $y_2 = 1.1447\text{ m}$ and $h_{\text{jump}} = 0.4388\text{ m}$.
- **Normal shock:** At $M_1 = 1.80$ and $p_{01} = 450.0\text{ kPa}$, $M_2 = 0.6165$ and $p_{02} = 365.71\text{ kPa}$.

## 5. Analysis Sequence and Self-Check

1. Recompute $h_L$, $y_2$, $h_{\text{jump}}$, $M_2$, and $p_{02}$ for all six records. Isolate `FM04`'s anomaly: its downstream Mach $M_2 = 0.5956$ matches $M_1 = 1.90$, yet its recorded $p_{02} = 444.03\text{ kPa}$ exceeds the Rankine–Hugoniot stagnation recovery ($p_{02,\text{pred}} = 399.03\text{ kPa}$) by $45.0\text{ kPa}$ (`shock-total-pressure-mismatch`).
2. Leave `FM05`'s blank `measured_jump_loss_m` flagged as `jump-channel-unrecorded` rather than substituting zero (which would falsely imply zero turbulent energy dissipation at $Fr_1 > 1$).
3. Note that `FM01`–`FM03` (`pipe-loop`) share identical $(D, L, \nu, \sum K_L, \gamma)$ and cannot be treated as independent statistical replicates.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic pipe-friction, open-channel jump & normal-shock trace reconciliation`).

## 6. Limits and Provenance

All traces are deterministic synthetic outputs with zero sensor noise or facility coupling. This lab provides no experimental calibration procedure, pipeline inspection protocol, or aerodynamic test certification. Original text and CSV: CC BY 4.0, AI-assisted authoring.
