# Virtual Lab: Synthetic Amplifier Bias, Miller Bandwidth, and Output Noise Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Analog Electronics (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every stage geometry, overdrive bias, capacitance value, bandwidth reading, and RMS noise measurement in [amplifier-trace-sweep.csv](/api/v1/courses/analog-electronics/resources/labs/amplifier-trace-sweep.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents foundry silicon characterization, clinical instrumentation validation, or hardware safety certification.

## 1. Investigation Question and Learning Objectives

Analog common-source amplifier diagnostics link DC bias ($g_m = k' V_{ov}$), midband voltage gain ($|A_v| = g_m R_D$), Miller-multiplied open-circuit time constants ($f_{-3\text{dB}}$), and integrated white output noise ($v_{n,\text{out,rms}}$). When synthetic traces `AE01` through `AE06` are logged across two correlated parameter sweeps (`bias-sweep` and `cap-sweep`), how do we reconcile analytic predictions against recorded channels while preserving missing measurements and avoiding false statistical independence?

By completing this virtual lab, you will:
1. Recompute small-signal transconductance $g_m$, midband gain $|A_v|$, and OCTC bandwidth $f_{-3\text{dB}}$ across synthetic trace records `AE01`–`AE06`.
2. Verify dynamic consistency between predicted Miller OCTC corner frequency and recorded $f_{-3\text{dB}}$, flagging the `AE04` bandwidth mismatch.
3. Reconcile integrated output RMS noise $v_{n,\text{out,rms}}$ while preserving blank unrecorded channels (`AE05`) and correlated sweep provenance.

## 2. Dataset and Data Dictionary

Download [amplifier-trace-sweep.csv](/api/v1/courses/analog-electronics/resources/labs/amplifier-trace-sweep.csv) and work on a preserved copy. Confirm **6** rows (`AE01` through `AE06`) and **16** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_stage` | string | Synthetic trace and stage identifiers (`Synthetic-CS-A1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `bias-sweep` (`AE01..AE03`) and `cap-sweep` (`AE04..AE06`) are correlated parameter sweeps, not independent replicates |
| `k_prime_ua_v2`, `v_ov_v`, `r_d_kohm`, `r_sig_kohm` | $\mu\text{A/V}^2$, $\text{V}$, $\text{k}\Omega$, $\text{k}\Omega$ | Transconductance parameter $k'$, overdrive $V_{ov}$, drain load $R_D$, and source resistance $R_{\text{sig}}$ |
| `c_gs_pf`, `c_gd_pf`, `c_load_pf` | $\text{pF}$ | Gate–source $C_{gs}$, Miller gate–drain $C_{gd}$, and output load $C_L$ |
| `measured_gm_ms`, `measured_f3db_khz` | $\text{mS}$, $\text{kHz}$ | Recorded transconductance $g_m$ and $-3\text{ dB}$ corner frequency $f_{-3\text{dB}}$ |
| `v_n_in_nv_rt_hz`, `measured_vn_out_rms_mv` | $\text{nV}/\sqrt{\text{Hz}}$, $\text{mV}$ | Input white noise density $e_{n,\text{in}}$ and output RMS noise; blank in `AE05` means unrecorded (never zero!) |
| `evidence_status` | string | `complete`, `miller-bandwidth-mismatch`, or `noise-channel-unrecorded` |

## 3. Governing Equations

1. **Square-law transconductance and midband gain ($r_o \gg R_D$ limit):**
   $$g_m = k' V_{ov}, \qquad |A_v| = g_m R_D.$$
2. **Open-circuit time constant and $-3\text{ dB}$ bandwidth:**
   $$\tau_{\text{OCTC}} = R_{\text{sig}}\left[C_{gs} + C_{gd}\left(1 + |A_v|\right)\right] + R_D\left(C_{gd} + C_L\right), \qquad f_{-3\text{dB,pred}} = \frac{1}{2\pi \tau_{\text{OCTC}}}.$$
3. **Output RMS white noise over brickwall noise bandwidth $\Delta f_n = \frac{\pi}{2} f_{-3\text{dB,pred}}$:**
   $$v_{n,\text{out,rms,pred}} = |A_v|\,e_{n,\text{in}}\,\sqrt{\frac{\pi}{2}\,f_{-3\text{dB,pred}}}.$$

## 4. Worked Reconciliation of Record `AE01`

For `AE01` (`Synthetic-CS-A1`, part of `bias-sweep`):
- **Transconductance and gain:** $g_m = (2000\text{ }\mu\text{A/V}^2)(0.25\text{ V}) = 0.5000\text{ mS}$, giving $|A_v| = (0.5000\text{ mS})(10.0\text{ k}\Omega) = 5.000$.
- **Miller OCTC bandwidth:** $\tau_{\text{OCTC}} = 2.0\text{ k}\Omega \times [4.0 + 0.80(1 + 5.000)]\text{ pF} + 10.0\text{ k}\Omega \times (0.80 + 5.0)\text{ pF} = 17.60 + 58.00 = 75.60\text{ ns}$, so $f_{-3\text{dB,pred}} = \frac{1}{2\pi(75.60\times 10^{-9})} = 2105.224\text{ kHz}$, matching the CSV exactly.
- **Output RMS noise:** $v_{n,\text{out,rms,pred}} = 5.000 \times (30.0\times 10^{-9}\text{ V}/\sqrt{\text{Hz}}) \times \sqrt{\frac{\pi}{2}(2.105224\times 10^6\text{ Hz})} = 0.2728\text{ mV}$.

## 5. Analysis Sequence and Self-Check

1. Recompute $g_m$, $|A_v|$, and $f_{-3\text{dB,pred}}$ for all six records (`AE01`–`AE06`). Explain why `AE04` fails dynamic reconciliation: its predicted OCTC corner is $1829.367\text{ kHz}$, yet its recorded bandwidth ($823.215\text{ kHz}$) is only $0.45\times$ the single-pole OCTC value, indicating an unmodeled parasitic pole or source-resistance error while its noise reading still reflects the nominal OCTC energy.
2. Recompute $v_{n,\text{out,rms,pred}}$ for records with recorded noise (`AE01`–`AE04`, `AE06`), and leave `AE05` explicitly flagged as unrecorded rather than substituting zero noise (which would falsely imply noiseless amplification).
3. Note that `AE01`–`AE03` (`bias-sweep`) share identical $(k', R_D, R_{\text{sig}}, C_{gs}, C_{gd}, C_L)$ and cannot be treated as independent statistical samples of circuit behavior.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic amplifier bias, Miller bandwidth, and noise reconciliation`).

## 6. Limits and Provenance

All traces are synthetic mathematical outputs with zero measurement uncertainty, layout parasitics, or flicker-noise corners. This lab provides no oscilloscope probe calibration procedure, silicon qualification, or clinical device testing protocol. Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
