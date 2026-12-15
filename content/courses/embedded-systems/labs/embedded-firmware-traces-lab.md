# Virtual Lab: Synthetic Firmware Timing, Bus Framing, and ADC Trace Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Embedded Systems (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every clock divider, latency measurement, I2C RC constant, and ADC jitter trace in [embedded-firmware-traces.csv](/api/v1/courses/embedded-systems/resources/labs/embedded-firmware-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents real silicon characterization, production firmware profiling, or safety certification.

## 1. Investigation Question and Learning Objectives

Embedded hardware-firmware verification brings together timer/PWM frequency generation ($f_{\text{pwm}}$), worst-case NVIC interrupt latency ($L_{\text{max}}$), I2C physical-layer RC rise time ($t_r$), and SAR ADC aperture jitter noise ($\text{SNR}_j$). Across six synthetic firmware traces `ES01` through `ES06` grouped into two correlated oscillator sweeps (`hse-crystal-sweep` and `rc-oscillator-sweep`), how do we audit analytical predictions against logged telemetry while preserving unrecorded blanks and correlated-sweep boundaries?

By completing this virtual lab, you will:
1. Recompute edge-aligned timer PWM frequencies from system clock, prescaler, and auto-reload counts.
2. Verify worst-case interrupt latency sums against recorded timing traces and isolate unmodeled interference anomalies.
3. Reconcile I2C Fast-Mode rise times and ADC aperture-jitter SNR ceilings while preserving blank unrecorded channels and non-independent sweep provenance.

## 2. Dataset and Data Dictionary

Download [embedded-firmware-traces.csv](/api/v1/courses/embedded-systems/resources/labs/embedded-firmware-traces.csv) and work on a preserved copy. Confirm **6** rows (`ES01` through `ES06`) and **20** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_node` | string | Synthetic trace and node identifiers (`Synthetic-Node-A1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `hse-crystal-sweep` (`ES01..ES03`) and `rc-oscillator-sweep` (`ES04..ES06`) are correlated sweeps, not independent samples |
| `f_clk_hz`, `prescaler`, `arr_counts`, `measured_pwm_freq_hz` | Hz, counts, counts, Hz | Timer input clock $f_{\text{clk}}$, effective divider $PSC+1$ (`prescaler`), period counts $ARR+1$ (`arr_counts`), and logged PWM frequency |
| `t_isr_stack_us`, `t_isr_exec_us`, `t_crit_max_us`, `measured_worst_latency_us` | $\mu\text{s}$ | Stacking time, ISR execution time, max critical-section mask, and logged worst-case latency |
| `i2c_rp_ohm`, `i2c_cbus_pf`, `measured_i2c_tr_us` | $\Omega$, $\text{pF}$, $\mu\text{s}$ | I2C pull-up $R_p$, total capacitance $C_{\text{bus}}$, and logged $0.3\,V_{DD}\text{–}0.7\,V_{DD}$ rise time |
| `adc_bits`, `f_in_hz`, `adc_aperture_jitter_s`, `measured_jitter_snr_db` | bits, Hz, s, dB | SAR bit width, tone frequency $f_{\text{in}}$, RMS aperture jitter $t_j$, and logged jitter SNR (blank in `ES05` means unrecorded, never zero!) |
| `evidence_status` | string | `complete`, `timing-budget-mismatch`, or `adc-channel-unrecorded` |

## 3. Governing Equations

1. **Edge-aligned PWM frequency** (with `prescaler` $= PSC+1$ and `arr_counts` $= ARR+1$):
   $$f_{\text{pwm,pred}} = \frac{f_{\text{clk}}}{\text{prescaler} \cdot \text{arr\_counts}} \quad [\text{Hz}].$$
2. **Additive worst-case interrupt latency** (single-level unnested model):
   $$L_{\text{pred}} = t_{\text{isr\_stack}} + t_{\text{isr\_exec}} + t_{\text{crit\_max}} \quad [\mu\text{s}].$$
3. **I2C open-drain rise time** ($0.3\,V_{DD} \to 0.7\,V_{DD}$):
   $$t_{r,\text{pred}} = 0.8473 \, R_p \, C_{\text{bus}} \quad [\mu\text{s}\text{ with }C_{\text{bus}}\text{ in }\mu\text{F}].$$
4. **SAR ADC aperture-jitter SNR ceiling:**
   $$\text{SNR}_{j,\text{pred}} = -20\log_{10}\!\left(2\pi\,f_{\text{in}}\,t_j\right) \quad [\text{dB}].$$

## 4. Worked Reconciliation of Record `ES01`

For `ES01` (`Synthetic-Node-A1`, part of `hse-crystal-sweep`):
- **PWM Frequency:** $f_{\text{pwm,pred}} = \frac{48{,}000{,}000}{48 \times 1000} = 1000.0\text{ Hz}$ (matches `1000.0`).
- **Interrupt Latency:** $L_{\text{pred}} = 1.20 + 4.50 + 8.00 = 13.70\text{ }\mu\text{s}$ (matches `13.70`).
- **I2C Rise Time:** $t_{r,\text{pred}} = 0.8473 \times 2200 \times (120\times 10^{-12}) \times 10^6 = 0.22369\text{ }\mu\text{s}$ (matches `0.22369`).
- **ADC Jitter SNR:** $2\pi(5000)(1.00\times 10^{-8}) = 3.14159\times 10^{-4}$, giving $\text{SNR}_{j,\text{pred}} = -20\log_{10}(3.14159\times 10^{-4}) = 70.057\text{ dB}$ (matches `70.057`).

## 5. Analysis Sequence and Self-Check

1. Recompute $f_{\text{pwm,pred}}$, $L_{\text{pred}}$, $t_{r,\text{pred}}$, and $\text{SNR}_{j,\text{pred}}$ across all six records (`ES01`–`ES06`). Explain why `ES04` fails timing-budget consistency: its additive model predicts $L_{\text{pred}} = 1.50 + 5.20 + 9.00 = 15.70\text{ }\mu\text{s}$, yet `measured_worst_latency_us` hits $24.40\text{ }\mu\text{s}$ ($+8.70\text{ }\mu\text{s}$ excess), pointing to an unmodeled higher-priority preemption burst or DMA SRAM bus stall.
2. Leave `ES05` explicitly flagged as `adc-channel-unrecorded` rather than substituting `0 dB` (which would falsely indicate catastrophic clock failure).
3. Note that `ES01`–`ES03` share identical `(f_clk_hz, t_isr_stack_us, t_isr_exec_us)` and cannot be treated as independent statistical samples.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic firmware timing, bus framing, and ADC trace reconciliation`).

## 6. Limits and Provenance

All traces are synthetic mathematical outputs without real silicon errata or EMC noise coupling. This lab provides no hardware qualification, medical instrumentation clearance, or functional-safety claim. Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
