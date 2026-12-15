# Virtual Lab: Synthetic Step-Transient, Frequency-Sweep, and Delay-Margin Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Feedback Control Systems (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every plant parameter, overshoot, settling time, ramp error, and phase margin in [loop-frequency-step-traces.csv](/api/v1/courses/feedback-control/resources/labs/loop-frequency-step-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents a physical motor testbench, hardware commissioning report, or clinical dosing controller.

## 1. Investigation Question and Learning Objectives

Closed-loop verification connects time-domain step performance (overshoot and 2% settling time), steady-state ramp tracking ($e_{ss} = 1/K_v$), and frequency-domain phase margin under pure transport delay ($\text{PM}_{\text{eff}} = \text{PM}_0 - \frac{180}{\pi}\omega_{gc}\tau_d$). When synthetic records `FC01` through `FC06` are collected across two correlated parameter sweeps (`lead-sweep` and `delay-sweep`), how do we reconcile analytic predictions against recorded channels while preserving blank unrecorded measurements and avoiding false statistical independence?

By completing this virtual lab, you will:
1. Recompute underdamped second-order percent overshoot, 2% settling time, and Type 1 ramp steady-state error across synthetic records `FC01`–`FC06`.
2. Verify frequency-domain delay-adjusted phase margins against recorded measurements, flagging `FC04` for a dynamic phase-margin mismatch.
3. Preserve missing channel semantics (`FC05` blank `measured_pm_deg`) and correlated sweep provenance without pooling dependent runs as independent samples.

## 2. Dataset and Data Dictionary

Download [loop-frequency-step-traces.csv](/api/v1/courses/feedback-control/resources/labs/loop-frequency-step-traces.csv) and work on a preserved copy. Confirm **6** rows (`FC01` through `FC06`) and **15** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_loop` | string | Synthetic trace and loop identifiers (`Synthetic-Servo-A1..A3`, `Synthetic-Thermal-B1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `lead-sweep` (`FC01..FC03`) and `delay-sweep` (`FC04..FC06`) are correlated sweeps, not independent replicates |
| `omega_n_rad_s`, `zeta`, `kv_per_s` | $\text{rad/s}$, dimensionless, $\text{s}^{-1}$ | Dominant natural frequency $\omega_n$, damping ratio $\zeta$, and velocity error constant $K_v$ |
| `measured_overshoot_pct`, `measured_settling_s`, `measured_ramp_ess` | %, $\text{s}$, $\text{s}$ | Recorded step percent overshoot, 2% settling time, and unit-ramp steady-state error |
| `omega_gc_rad_s`, `uncompensated_pm_deg`, `loop_delay_s` | $\text{rad/s}$, deg, $\text{s}$ | Gain crossover frequency $\omega_{gc}$, delay-free phase margin $\text{PM}_0$, and pure delay $\tau_d$ |
| `measured_pm_deg` | deg | Recorded phase margin; blank in `FC05` means unrecorded (never zero!) |
| `evidence_status` | string | `complete`, `phase-margin-mismatch`, or `pm-channel-unrecorded` |

## 3. Governing Equations

1. **Second-order step overshoot and 2% settling time ($0 < \zeta < 1$):**
   $$\%\text{OS}_{\text{pred}} = 100\,\exp\!\left(-\frac{\pi\,\zeta}{\sqrt{1 - \zeta^2}}\right), \qquad T_{s,\text{pred}} = \frac{4}{\zeta\,\omega_n} \quad [\text{s}].$$
2. **Type 1 unit-ramp steady-state tracking error:**
   $$e_{ss,\text{ramp}} = \frac{1}{K_v} \quad [\text{s}].$$
3. **Delay-adjusted phase margin:**
   $$\text{PM}_{\text{pred}} = \text{PM}_0 - \frac{180}{\pi}\,\omega_{gc}\,\tau_d \quad [\text{deg}].$$

## 4. Worked Reconciliation of Record `FC01`

For `FC01` (`Synthetic-Servo-A1`, part of `lead-sweep` with $\omega_n = 10.0\text{ rad/s}$, $\zeta = 0.45$, $K_v = 5.00\text{ s}^{-1}$, $\omega_{gc} = 8.00\text{ rad/s}$, $\text{PM}_0 = 62.0^\circ$, $\tau_d = 0.025\text{ s}$):
- **Time-domain metrics:** $\%\text{OS}_{\text{pred}} = 100\,\exp(-\pi \times 0.45 / \sqrt{1 - 0.45^2}) = 20.535\%$, $T_{s,\text{pred}} = \frac{4}{0.45 \times 10.0} = 0.8889\text{ s}$, and $e_{ss,\text{ramp}} = 1/5.00 = 0.20000\text{ s}$. All three match the recorded CSV fields.
- **Delay-adjusted phase margin:** $\frac{180}{\pi} \times 8.00 \times 0.025 = 11.459^\circ$, yielding $\text{PM}_{\text{pred}} = 62.0 - 11.459 = 50.54^\circ$, matching `measured_pm_deg = 50.54`.

## 5. Analysis Sequence and Self-Check

1. Recompute $\%\text{OS}_{\text{pred}}$, $T_{s,\text{pred}}$, $e_{ss,\text{ramp}}$, and $\text{PM}_{\text{pred}}$ for all six records (`FC01`–`FC06`). Explain why `FC04` fails phase-margin consistency: its time-domain metrics match $\omega_n = 6.0\text{ rad/s}$, $\zeta = 0.50$, yet its recorded phase margin ($35.50^\circ$) is $18.04^\circ$ lower than $\text{PM}_{\text{pred}} = 53.54^\circ$, indicating an unmodeled high-frequency filter pole or non-minimum-phase zero near crossover.
2. Recompute $\text{PM}_{\text{pred}} = 42.08^\circ$ for `FC05`, while keeping `measured_pm_deg` explicitly flagged as unrecorded rather than substituting $0^\circ$ (which would falsely signal zero stability margin).
3. Note that `FC04`–`FC06` (`delay-sweep`) share identical nominal plant/controller parameters $(\omega_n, \zeta, K_v, \omega_{gc}, \text{PM}_0)$ and vary only $\tau_d$; they are correlated parameter variations rather than independent physical units.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic step-transient, frequency-sweep, and delay-margin reconciliation`).

## 6. Limits and Provenance

All traces are synthetic mathematical outputs with zero sensor noise or nonlinear actuator backlash. This lab provides no hardware commissioning procedure, safety-interlock specification, or clinical dosing rule. Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
