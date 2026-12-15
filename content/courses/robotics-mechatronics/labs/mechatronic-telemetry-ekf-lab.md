# Virtual Lab: Synthetic Actuator, Reflected-Inertia, and EKF Telemetry Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Robotics and Mechatronics (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every drive parameter, current reading, copper-loss record, and EKF covariance value in [mechatronic-telemetry-traces.csv](/api/v1/courses/robotics-mechatronics/resources/labs/mechatronic-telemetry-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents physical dynamometer testing, hardware qualification, or safety certification.

## 1. Investigation Question and Learning Objectives

Integrated mechatronic telemetry combines motor-shaft actuator dynamics (reflected inertia $J_{\text{eff}}$, steady motor current $I$, and Joule winding dissipation $I^2 R_a$) with mobile-robot state estimation (Kalman gain $K$ and posterior variance $P_{\text{post}}$). When synthetic traces `RM01` through `RM06` span two correlated parameter sweeps (`gear-sweep` and `ekf-sweep`), how do we reconcile physical predictions against logged telemetry while preserving missing channels and avoiding false statistical independence?

By completing this virtual lab, you will:
1. Recompute effective motor-shaft inertia $J_{\text{eff}} = J_m + J_L / N^2$ and steady motor current $I_{\text{pred}}$ from gear ratio, efficiency, viscous damping, and load torque.
2. Verify scalar EKF Kalman gain $K$ and posterior variance $P_{\text{post}}$, isolating unmodeled motor-current discrepancies without discarding unaffected EKF channels.
3. Preserve blank unrecorded thermal cells without zero imputation and recognize non-independent correlated sweep provenance.

## 2. Dataset and Data Dictionary

Download [mechatronic-telemetry-traces.csv](/api/v1/courses/robotics-mechatronics/resources/labs/mechatronic-telemetry-traces.csv) and work on a preserved copy. Confirm **6** rows (`RM01`–`RM06`) and **21** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_testbed` | string | Synthetic trace and testbed IDs (`Rig-Alpha-1..Rig-Beta-3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `gear-sweep` (`RM01..RM03`) and `ekf-sweep` (`RM04..RM06`) are correlated sweeps, not independent replicates |
| `gear_ratio`, `gear_efficiency` | dimensionless | Gearhead reduction $N$ and mechanical efficiency $\eta$ |
| `motor_inertia_kg_m2`, `load_inertia_kg_m2` | $\text{kg}\cdot\text{m}^2$ | Motor rotor inertia $J_m$ and load inertia $J_L$ |
| `kt_nm_per_a`, `winding_res_ohm`, `viscous_damping_nms_per_rad` | $\text{N}\cdot\text{m/A}$, $\Omega$, $\text{N}\cdot\text{m}\cdot\text{s/rad}$ | Torque constant $K_t$, winding resistance $R_a$, and motor viscous damping $b_m$ |
| `motor_omega_rad_s`, `load_torque_nm` | $\text{rad/s}$, $\text{N}\cdot\text{m}$ | Steady motor shaft speed $\omega_m$ and external load torque $\tau_L$ |
| `measured_current_a`, `measured_i2r_loss_w` | $\text{A}$, $\text{W}$ | Logged current $I_{\text{meas}}$ and copper loss $P_{\text{cu}}$; blank in `RM05` means unrecorded (never zero!) |
| `ekf_prior_var_m2`, `ekf_process_var_m2`, `ekf_meas_var_m2` | $\text{m}^2$ | Prior variance $p^-$, process noise $q$, and range sensor variance $r$ |
| `measured_ekf_gain`, `measured_post_var_m2` | dimensionless, $\text{m}^2$ | Logged Kalman gain $K$ and posterior variance $p^+$ |
| `evidence_status` | string | `complete`, `motor-current-mismatch`, or `thermal-channel-unrecorded` |

## 3. Governing Equations

1. **Reflected motor-shaft inertia:**
   $$J_{\text{eff}} = J_m + \frac{J_L}{N^2} \quad [\text{kg}\cdot\text{m}^2].$$
2. **Steady motor current and Joule copper loss:**
   $$I_{\text{pred}} = \frac{\tau_L / (N \eta) + b_m \omega_m}{K_t} \quad [\text{A}], \qquad P_{\text{cu,pred}} = I_{\text{pred}}^2 R_a \quad [\text{W}].$$
3. **Scalar EKF range update ($H = 1$):**
   $$p_{\text{pred}} = p^- + q, \qquad K_{\text{pred}} = \frac{p_{\text{pred}}}{p_{\text{pred}} + r}, \qquad p^+_{\text{pred}} = (1 - K_{\text{pred}})\,p_{\text{pred}} \quad [\text{m}^2].$$

## 4. Worked Reconciliation of Record `RM01`

For `RM01` (`Rig-Alpha-1`, part of `gear-sweep`):
- **Reflected inertia:** $J_{\text{eff}} = 1.20 \times 10^{-4} + \frac{0.0480}{20.0^2} = 1.20 \times 10^{-4} + 1.20 \times 10^{-4} = 2.40 \times 10^{-4}\text{ kg}\cdot\text{m}^2$.
- **Steady current and copper heating:**
  $$I_{\text{pred}} = \frac{2.20 / (20.0 \times 0.88) + (2.00 \times 10^{-4})(40.0)}{0.160} = \frac{0.1250 + 0.0080}{0.160} = 0.83125\text{ A},$$
  $$P_{\text{cu,pred}} = 0.83125^2 \times 0.80 = 0.55278\text{ W}.$$
- **Scalar EKF step:** $p_{\text{pred}} = 0.0400 + 0.0100 = 0.0500\text{ m}^2$, giving $K = \frac{0.0500}{0.0500 + 0.0500} = 0.5000$ and $p^+ = (1 - 0.5000)(0.0500) = 0.02500\text{ m}^2$. All logged channels match identically.

## 5. Analysis Sequence and Self-Check

1. Recompute $J_{\text{eff}}$, $I_{\text{pred}}$, $K_{\text{pred}}$, and $p^+_{\text{pred}}$ for all six traces (`RM01`–`RM06`). Explain why `RM04` carries `motor-current-mismatch`: its predicted baseline current is $0.78449\text{ A}$, whereas its logged current ($1.09829\text{ A}$) is $40\%$ higher, indicating unmodeled Coulomb stiction or a partial winding fault—yet its independent EKF channel matches $K = 0.5000$ and $p^+ = 0.03750\text{ m}^2$ exactly.
2. Confirm that `RM05` leaves `measured_i2r_loss_w` blank rather than imputing $0.0\text{ W}$ (which would fabricate lossless conduction).
3. Observe that `RM01`–`RM03` share fixed $(J_m, J_L, K_t, R_a, b_m, p^-, q)$ across a deterministic gear-ratio sweep, and `RM04`–`RM06` share fixed hardware and prior variance across a measurement-noise sweep; neither group constitutes independent hardware replicates.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic actuator, reflected inertia, and EKF telemetry reconciliation`).

## 6. Limits and Provenance

All traces are synthetic mathematical outputs with zero sensor noise or hardware dynamometer coupling. This virtual lab provides no physical robot safety certification, UL/CE compliance, or ISO/TS 15066 qualification. Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
