# Virtual Lab: Synthetic Three-Phase Power, Series Resonance, and Bode Trace Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Electrical Circuits II (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every line voltage, impedance, series $RLC$ tank parameter, and Bode gain entry in [circuits-2-bench-traces.csv](/api/v1/courses/circuits-2/resources/labs/circuits-2-bench-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents a physical laboratory instrument calibration, utility meter record, or regulatory compliance test.

## 1. Investigation Question and Learning Objectives

Multi-channel AC network benches combine balanced three-phase active power measurements ($P_{3\phi}$), series $RLC$ resonance quality-factor diagnostics ($Q$), and first-order low-pass Bode attenuation sweeps ($G_{\text{dB}}$). When synthetic records `CK01` through `CK06` are grouped across two correlated parameter sweeps (`y-delta-sweep` and `resonance-bode-sweep`), how do we audit theoretical predictions against recorded channels while preserving missing measurements and avoiding false statistical independence?

By completing this virtual lab, you will:
1. Recompute balanced Y-connected three-phase active power from line voltage $V_L$ and per-phase impedance $R_\phi + jX_\phi$.
2. Reconcile series $RLC$ quality factor $Q_{\text{pred}} = \frac{1}{R_s}\sqrt{L_s/C_s}$ against recorded tank $Q$, isolating parasitic-resistance mismatches.
3. Reconcile first-order Bode attenuation $G_{\text{dB,pred}} = -10\log_{10}(1 + (f/f_c)^2)$ while preserving blank unrecorded channels and correlated sweep provenance.

## 2. Dataset and Data Dictionary

Download [circuits-2-bench-traces.csv](/api/v1/courses/circuits-2/resources/labs/circuits-2-bench-traces.csv) and work on a preserved copy. Confirm **6** rows (`CK01` through `CK06`) and **16** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_bench` | string | Synthetic trace and bench identifiers (`Synthetic-Bench-A1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `y-delta-sweep` (`CK01..CK03`) and `resonance-bode-sweep` (`CK04..CK06`) are correlated sweeps, not independent replicates |
| `v_line_rms_v`, `z_phase_r_ohm`, `z_phase_x_ohm` | $\text{V}_{\text{rms}}$, $\Omega$, $\Omega$ | Balanced line-to-line RMS voltage $V_L$ and Y-load per-phase resistance $R_\phi$ and reactance $X_\phi$ |
| `measured_three_phase_p_w` | $\text{W}$ | Recorded balanced three-phase active power $P_{3\phi}$ |
| `series_r_ohm`, `series_l_mh`, `series_c_uf` | $\Omega$, $\text{mH}$, $\mu\text{F}$ | Series $RLC$ tank nominal parameters $R_s, L_s, C_s$ |
| `measured_q_factor` | dimensionless | Recorded resonance quality factor $Q$ |
| `cutoff_hz`, `probe_freq_hz` | $\text{Hz}$, $\text{Hz}$ | First-order low-pass corner frequency $f_c$ and probe frequency $f$ |
| `measured_bode_gain_db` | $\text{dB}$ | Recorded Bode magnitude; blank in `CK05` means unrecorded (never zero dB!) |
| `evidence_status` | string | `complete`, `q-factor-mismatch`, or `bode-channel-unrecorded` |

## 3. Governing Equations

1. **Balanced three-phase Y-load active power:**
   $$P_{3\phi,\text{pred}} = 3 \left(\frac{V_L / \sqrt{3}}{\sqrt{R_\phi^2 + X_\phi^2}}\right)^2 R_\phi = \frac{V_L^2 R_\phi}{R_\phi^2 + X_\phi^2} \quad [\text{W}].$$
2. **Series $RLC$ quality factor:**
   $$Q_{\text{pred}} = \frac{1}{R_s}\sqrt{\frac{L_s}{C_s}}.$$
3. **First-order low-pass Bode magnitude:**
   $$G_{\text{dB,pred}} = -10\log_{10}\!\left(1 + \left(\frac{f}{f_c}\right)^2\right) \quad [\text{dB}].$$

## 4. Worked Reconciliation of Record `CK01`

For `CK01` (`Synthetic-Bench-A1`, part of `y-delta-sweep`):
- **Three-phase power:** $P_{3\phi,\text{pred}} = \frac{208.0^2 \times 12.0}{12.0^2 + 9.0^2} = \frac{519{,}168}{225.0} = 2307.41\text{ W}$, matching `2307.41` identically.
- **Series $RLC$ quality factor:** With $L_s = 10.0\text{ mH} = 0.010\text{ H}$ and $C_s = 10.0\ \mu\text{F} = 1.00 \times 10^{-5}\text{ F}$:
  $$Q_{\text{pred}} = \frac{1}{5.00}\sqrt{\frac{0.010}{1.00 \times 10^{-5}}} = \frac{31.6228}{5.00} = 6.3246,$$
  matching `6.3246`.
- **First-order Bode gain:** At $f = f_c = 1000.0\text{ Hz}$:
  $$G_{\text{dB,pred}} = -10\log_{10}(1 + 1.00^2) = -10\log_{10}(2) = -3.0103\text{ dB}.$$

## 5. Analysis Sequence and Self-Check

1. Recompute $P_{3\phi,\text{pred}}$, $Q_{\text{pred}}$, and $G_{\text{dB,pred}}$ for all six records (`CK01`–`CK06`). Explain why `CK04` fails tank reconciliation: its nominal $R_s = 4.00\ \Omega$, $L_s = 16.0\text{ mH}$, $C_s = 10.0\ \mu\text{F}$ predict $Q_{\text{pred}} = 10.00$, yet `measured_q_factor` is only $4.000$ ($2.5\times$ lower), indicating $6.00\ \Omega$ of unmodeled parasitic coil ESR or source output resistance.
2. Recompute $G_{\text{dB,pred}}$ for `CK05` ($-6.9897\text{ dB}$ at $f = 2 f_c$), while explicitly preserving the blank `measured_bode_gain_db` cell as **unrecorded** rather than imputing $0\text{ dB}$ (which would falsely imply unity passband transmission!).
3. Recognize that `CK01`–`CK03` share identical tank and corner parameters, and `CK04`–`CK06` share identical three-phase loads, so rows within a sweep are not independent statistical replicates.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic three-phase, resonance, and Bode reconciliation`).

## 6. Limits and Provenance

All bench traces are synthetic algebraic outputs with zero measurement noise, thermal drift, or physical instrumentation coupling. This lab provides no oscilloscope probe calibration procedure, utility power-quality audit, or clinical device verification. Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
