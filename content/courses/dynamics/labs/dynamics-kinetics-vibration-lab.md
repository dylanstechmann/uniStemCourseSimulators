# Virtual Lab: Synthetic Inertial, Impact, and Damped-Oscillation Trace Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Engineering Dynamics (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every rotating-arm coordinate, impact speed, restitution value, and free-decay amplitude in [dynamics-motion-traces.csv](/api/v1/courses/dynamics/resources/labs/dynamics-motion-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents physical laboratory instrumentation, crashworthiness certification, or machine qualification.

## 1. Investigation Question and Learning Objectives

Multi-channel mechanical diagnostics often log kinematic rotating-frame accelerometers, discrete impact rebound energetics, and free-decay vibration envelopes across parametric rig sweeps. When synthetic traces `DY01` through `DY06` are grouped into two correlated parameter sweeps (`mass-sweep` and `stiffness-sweep`), how do we reconcile first-principles predictions against recorded channels while preserving unrecorded blanks and avoiding false statistical independence?

By completing this virtual lab, you will:
1. Recompute rotating-frame Coriolis acceleration $a_{\text{Cor}} = 2\,\omega\,v_{\text{rel}}$ from angular rate and radial slider speed.
2. Verify direct rigid-wall impact kinetic energy dissipation $\Delta T_{\text{loss}} = \frac{1}{2}m v_{\text{in}}^2(1 - e^2)$, flagging unmodeled fixture dissipation anomalies.
3. Reconcile underdamped 3-cycle free-decay amplitude $x_3 = x_0 e^{-3\delta}$ while preserving blank unrecorded channels and correlated sweep provenance.

## 2. Dataset and Data Dictionary

Download [dynamics-motion-traces.csv](/api/v1/courses/dynamics/resources/labs/dynamics-motion-traces.csv) and work on a preserved copy. Confirm **6** rows (`DY01` through `DY06`) and **17** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_rig` | string | Synthetic trace and rig identifiers (`Synthetic-Rig-A1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `mass-sweep` (`DY01..DY03`) and `stiffness-sweep` (`DY04..DY06`) are correlated sweeps, not independent replicates |
| `mass_kg`, `stiffness_n_m`, `damping_n_s_m` | $\text{kg}$, $\text{N/m}$, $\text{N}\cdot\text{s/m}$ | SDOF oscillator mass $m$, spring stiffness $k$, and viscous damping $c$ |
| `radius_m`, `angular_vel_rad_s`, `radial_vel_m_s` | $\text{m}$, $\text{rad/s}$, $\text{m/s}$ | Rotating-arm collar position $r$, angular speed $\omega$, and outward radial velocity $v_{\text{rel}}$ |
| `impact_v_in_m_s`, `impact_e` | $\text{m/s}$, dimensionless | Pre-impact normal speed $v_{\text{in}}$ against rigid target and coefficient of restitution $e$ |
| `x0_mm`, `measured_x3_mm` | $\text{mm}$ | Initial release peak $x_0$ and 3rd-cycle peak $x_3$; blank in `DY05` means unrecorded (never zero!) |
| `measured_coriolis_accel_m_s2`, `measured_rebound_ke_loss_j` | $\text{m/s}^2$, $\text{J}$ | Recorded Coriolis acceleration and rebound kinetic energy loss |
| `evidence_status` | string | `complete`, `impact-loss-mismatch`, or `decay-channel-unrecorded` |

## 3. Governing Equations

1. **Rotating-frame Coriolis acceleration magnitude:**
   $$a_{\text{Cor}} = 2\,\omega\,v_{\text{rel}} \quad [\text{m/s}^2].$$
2. **Rigid-wall central impact kinetic energy loss:**
   $$\Delta T_{\text{loss,pred}} = \frac{1}{2}\,m\,v_{\text{in}}^2\left(1 - e^2\right) \quad [\text{J}].$$
3. **Underdamped 3-cycle free-decay peak amplitude ($\zeta < 1$):**
   $$\zeta = \frac{c}{2\sqrt{m k}}, \qquad \delta = \frac{2\pi\zeta}{\sqrt{1 - \zeta^2}}, \qquad x_{3,\text{pred}} = x_0\,e^{-3\delta} \quad [\text{mm}].$$

## 4. Worked Reconciliation of Record `DY01`

For `DY01` (`Synthetic-Rig-A1`, part of `mass-sweep`):
- **Coriolis acceleration:** $a_{\text{Cor}} = 2 \times 4.0 \times 1.50 = 12.000\text{ m/s}^2$, matching `measured_coriolis_accel_m_s2 = 12.000`.
- **Impact energy loss:** $\Delta T_{\text{loss,pred}} = 0.5 \times 2.0 \times 6.0^2 \times (1 - 0.80^2) = 36.0 \times 0.36 = 12.960\text{ J}$, matching `12.960`.
- **Free-decay 3rd peak:** With $m = 2.0\text{ kg}$, $k = 800.0\text{ N/m}$, and $c = 8.0\text{ N}\cdot\text{s/m}$,
  $$\zeta = \frac{8.0}{2\sqrt{2.0 \times 800.0}} = \frac{8.0}{80.0} = 0.10000, \qquad \delta = \frac{2\pi(0.10000)}{\sqrt{1 - 0.01}} = 0.63149,$$
  so $x_{3,\text{pred}} = 20.0\,e^{-3(0.63149)} = 3.008\text{ mm}$, matching `measured_x3_mm = 3.008`.

## 5. Analysis Sequence and Self-Check

1. Recompute $a_{\text{Cor}}$, $\Delta T_{\text{loss,pred}}$, and $x_{3,\text{pred}}$ for all six traces (`DY01`–`DY06`). Explain why `DY04` fails energy reconciliation: its ideal restitution loss is $\Delta T_{\text{loss,pred}} = 0.5(3.0)(8.0^2)(1 - 0.80^2) = 34.560\text{ J}$, whereas `measured_rebound_ke_loss_j = 52.800 J` is $18.24\text{ J}$ higher, pointing to unmodeled tangential friction or fixture support compliance.
2. Recompute $x_{3,\text{pred}}$ for `DY01`–`DY04` and `DY06`, while leaving `DY05` flagged as unrecorded rather than imputing zero amplitude (which would falsely imply critical or infinite damping).
3. Recognize that `DY01`–`DY03` (`mass-sweep`) share fixed $k = 800\text{ N/m}$ and `DY04`–`DY06` (`stiffness-sweep`) share fixed $m = 3.0\text{ kg}$, so rows within a sweep are not independent statistical replicates.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic inertial, impact, and damped-oscillation traces`).

## 6. Limits and Provenance

All traces are synthetic algebraic outputs with zero sensor noise or experimental calibration uncertainty. This virtual lab provides no machine-safety certification, structural testing qualification, or controller validation claim. Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
