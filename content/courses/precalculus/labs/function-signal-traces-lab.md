# Virtual Lab: Synthetic Function, Exponential, and Harmonic Signal Trace Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Precalculus and Quantitative Foundations (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every amplitude, decay rate, angular frequency, phase angle, and sampled signal value in [function-signal-traces.csv](/api/v1/courses/precalculus/resources/labs/function-signal-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents laboratory hardware calibration, experimental physics measurements, or physical sensor specifications.

## 1. Investigation Question and Learning Objectives

Multi-channel precalculus signal traces combine exponential decay envelopes $E(t) = y_0 e^{-kt}$ with phase-shifted harmonic oscillations $s(t) = y_0 e^{-kt}\cos(\omega t - \phi)$. When synthetic traces `PC01` through `PC06` are logged across two correlated parameter sweeps (`alpha-sweep` and `beta-sweep`), how do we reconcile predicted algebraic curves against recorded channels while preserving unrecorded blank fields and avoiding false statistical independence?

By completing this virtual lab, you will:
1. Recompute exponential decay half-lives $t_{1/2} = \frac{\ln 2}{k}$ and predicted envelope amplitudes $E_{\text{pred}}(t_s)$ across `PC01`–`PC06`.
2. Verify sinusoidal period-frequency consistency $T = \frac{2\pi}{\omega}$ and diagnose the `PC04` envelope-decay mismatch.
3. Reconcile instantaneous damped-harmonic signal channels $s_{\text{pred}}(t_s)$ while preserving the unrecorded `PC05` channel and correlated sweep provenance.

## 2. Dataset and Data Dictionary

Download [function-signal-traces.csv](/api/v1/courses/precalculus/resources/labs/function-signal-traces.csv) and work on a preserved copy. Confirm **6** rows (`PC01` through `PC06`) and **14** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_system` | string | Synthetic trace and oscillator labels (`Synthetic-Osc-A1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `alpha-sweep` (`PC01..PC03`) and `beta-sweep` (`PC04..PC06`) are correlated time-sweeps, not independent samples |
| `initial_amplitude_y0`, `decay_k_per_s` | dimensionless, $\text{s}^{-1}$ | Initial envelope $y_0$ and exponential decay rate $k$ |
| `omega_rad_s`, `phase_rad`, `t_sample_s` | $\text{rad/s}$, $\text{rad}$, $\text{s}$ | Angular frequency $\omega$, phase offset $\phi$, and sample instant $t_s$ |
| `measured_half_life_s`, `measured_period_s` | $\text{s}$, $\text{s}$ | Logged half-life $t_{1/2}$ and undamped period $T$ |
| `measured_envelope`, `measured_signal` | dimensionless | Logged envelope and instantaneous signal; blank in `PC05` means unrecorded (never zero!) |
| `evidence_status` | string | `complete`, `envelope-decay-mismatch`, or `signal-channel-unrecorded` |

## 3. Governing Equations

1. **Exponential half-life and envelope:**
   $$t_{1/2} = \frac{\ln 2}{k} \quad [\text{s}], \qquad E_{\text{pred}}(t_s) = y_0\,e^{-k t_s}.$$
2. **Sinusoidal period:**
   $$T = \frac{2\pi}{\omega} \quad [\text{s}].$$
3. **Damped harmonic signal (angles in radians):**
   $$s_{\text{pred}}(t_s) = E_{\text{pred}}(t_s)\,\cos(\omega t_s - \phi).$$

## 4. Worked Reconciliation of Record `PC01`

For `PC01` (`Synthetic-Osc-A1`, part of `alpha-sweep`):
- **Half-life and period:** $t_{1/2} = \frac{\ln 2}{0.080} = 8.66434\text{ s}$, and $T = \frac{2\pi}{2.000} = 3.14159\text{ s}$. Both match the logged table entries.
- **Exponential envelope at $t_s = 2.50\text{ s}$:** $E_{\text{pred}} = 12.0\,e^{-0.080 \times 2.50} = 12.0\,e^{-0.200} = 9.82477$, matching `measured_envelope`.
- **Damped signal at $t_s = 2.50\text{ s}$:** $\omega t_s - \phi = 2.000(2.50) - 0.400 = 4.600\text{ rad}$, giving $s_{\text{pred}} = 9.82477 \cos(4.600) = -1.10187$, matching `measured_signal`.

## 5. Analysis Sequence and Self-Check

1. Recompute $t_{1/2}$, $T$, $E_{\text{pred}}$, and $s_{\text{pred}}$ for all six rows (`PC01`–`PC06`). Identify why `PC04` fails envelope reconciliation: its predicted envelope is $18.0\,e^{-0.120 \times 4.00} = 11.13810$, whereas the logged value is $14.20000$ (discrepancy $3.06190$), even though its half-life ($5.77623\text{ s}$), period ($2.51327\text{ s}$), and signal ($-10.96841$) match the pure-model formulas.
2. Leave `PC05`'s blank `measured_signal` explicitly unrecorded rather than replacing it with `0` (which would falsely claim $\cos(\omega t_s - \phi) = 0$).
3. Recognize that `PC01`–`PC03` share identical $(y_0, k, \omega, \phi)$ along a single parameter trajectory and cannot be counted as three independent parameter calibrations.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic function, exponential, and harmonic signal trace reconciliation`).

## 6. Limits and Provenance

All traces are synthetic mathematical outputs with zero sensor noise or experimental laboratory claims. Original text and CSV: CC BY 4.0, AI-assisted authoring.
