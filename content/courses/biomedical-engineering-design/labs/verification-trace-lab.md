# Virtual Lab: Synthetic Verification-Trace, Gage R&R, and Isolation-Thermal Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Biomedical Engineering Design (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every rig identifier, leakage current, CMRR measurement, Gage R&R metric, and thermal trace in [verification-trace-records.csv](/api/v1/courses/biomedical-engineering-design/resources/labs/verification-trace-records.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents real hardware testing, IEC certification, clinical trials, or regulatory validation.

## 1. Investigation Question and Learning Objectives

Multi-channel biomedical instrument bench verification records electrical isolation leakage ($I_{\text{leak}}$), effective common-mode rejection ($\text{CMRR}_{\text{eff}}$) under electrode impedance mismatch, metrology repeatability/reproducibility ($\%GRR$), and conceptual tissue-phantom steady-state heating ($\Delta T_{\text{ss}}$). When synthetic records `BM01` through `BM06` are logged across two correlated parameter sweeps (`bench-sweep-a` and `bench-sweep-b`), how do we reconcile measured telemetry against governing equations while flagging calculation mismatches and preserving unrecorded channels?

By completing this virtual lab, you will:
1. Recompute mains capacitive leakage, bridge-degraded effective CMRR, and ANOVA Gage R&R $\%GRR$ across synthetic records `BM01`–`BM06`.
2. Diagnose the `BM04` `cmrr-bridge-mismatch` discrepancy where reported CMRR ignored electrode-impedance divider attenuation.
3. Reconcile steady-state bioheat temperature rise while preserving blank unrecorded `BM05` fields and correlated sweep provenance.

## 2. Dataset and Data Dictionary

Download [verification-trace-records.csv](/api/v1/courses/biomedical-engineering-design/resources/labs/verification-trace-records.csv) and work on a preserved copy. Confirm **6** rows (`BM01` through `BM06`) and **20** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `synthetic_rig` | string | Synthetic verification trace and rig identifiers (`Synthetic-Rig-A1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `bench-sweep-a` (`BM01..BM03`) and `bench-sweep-b` (`BM04..BM06`) are correlated sweeps, not independent replicates |
| `mains_v_rms`, `mains_freq_hz`, `iso_cap_pf`, `measured_leak_ua` | $\text{V}$, $\text{Hz}$, $\text{pF}$, $\mu\text{A}$ | Mains voltage, frequency, barrier capacitance $C_{\text{iso}}$, and measured leakage $I_{\text{leak}}$ |
| `amp_cmrr_db`, `delta_ze_kohm`, `z_in_cm_mohm`, `reported_cmrr_eff_db` | $\text{dB}$, $\text{k}\Omega$, $\text{M}\Omega$, $\text{dB}$ | Amplifier CMRR, electrode mismatch $\Delta Z_e$, input impedance $Z_{\text{in,cm}}$, and reported $\text{CMRR}_{\text{eff}}$ |
| `sigma_part`, `sigma_grr`, `reported_pct_grr` | unitless, unitless, $\%$ | Part and Gage R&R standard deviations and reported $\%GRR$ |
| `sar_w_kg`, `tissue_rho_kg_m3`, `perfusion_eff_w_m3_k` | $\text{W/kg}$, $\text{kg/m}^3$, $\text{W}/(\text{m}^3\cdot\text{K})$ | Conceptual SAR, density $\rho$, and bioheat perfusion product $W_b$ |
| `measured_temp_rise_k` | $\text{K}$ | Recorded steady-state temperature rise; blank in `BM05` means unrecorded (never zero!) |
| `evidence_status` | string | `complete`, `cmrr-bridge-mismatch`, or `thermal-channel-unrecorded` |

## 3. Governing Equations

1. **Capacitive isolation leakage:**
   $$I_{\text{leak,pred}} = 2\pi\,f_{\text{mains}}\,V_{\text{mains}}\,\left(C_{\text{iso}}\times 10^{-12}\right) \times 10^6 \quad [\mu\text{A}].$$
2. **Bridge-degraded effective CMRR:**
   $$\frac{1}{\text{CMRR}_{\text{eff}}} = 10^{-\text{CMRR}_{\text{amp,dB}}/20} + \frac{\Delta Z_e \times 10^3}{Z_{\text{in,cm}} \times 10^6}, \qquad \text{CMRR}_{\text{eff,pred}} = -20\log_{10}\left(\frac{1}{\text{CMRR}_{\text{eff}}}\right) \quad [\text{dB}].$$
3. **Gage R&R percentage and steady-state bioheat rise:**
   $$\%GRR = 100 \cdot \frac{\sigma_{\text{GRR}}}{\sqrt{\sigma_{\text{part}}^2 + \sigma_{\text{GRR}}^2}}, \qquad \Delta T_{\text{ss,pred}} = \frac{\rho\,\text{SAR}}{W_b} \quad [\text{K}].$$

## 4. Worked Reconciliation of Record `BM01`

For `BM01` (`Synthetic-Rig-A1`, part of `bench-sweep-a`):
- **Isolation leakage:** $I_{\text{leak,pred}} = 2\pi(60.0)(120.0)(80.0\times 10^{-12})\times 10^6 = 3.6191\ \mu\text{A}$, matching `measured_leak_ua`.
- **Effective CMRR:** $1/\text{CMRR}_{\text{eff}} = 10^{-5} + 2000/(2.0\times 10^7) = 1.10\times 10^{-4}$, giving $\text{CMRR}_{\text{eff,pred}} = -20\log_{10}(1.10\times 10^{-4}) = 79.1721\text{ dB}$.
- **Gage R&R and thermal rise:** $\%GRR = 100(0.080)/\sqrt{1.40^2 + 0.080^2} = 5.7050\%$, and $\Delta T_{\text{ss,pred}} = 1050(2.50)/3500 = 0.7500\text{ K}$.

## 5. Analysis Sequence and Self-Check

1. Recompute $I_{\text{leak,pred}}$, $\text{CMRR}_{\text{eff,pred}}$, and $\%GRR$ across all six rows (`BM01`–`BM06`). Explain why `BM04` triggers `cmrr-bridge-mismatch`: it reports `100.0 dB` (the bare amplifier rating), overlooking the $10.0\text{ k}\Omega / 10.0\text{ M}\Omega$ input divider that pulls true $\text{CMRR}_{\text{eff}}$ down to $59.9136\text{ dB}$.
2. Recompute $\Delta T_{\text{ss,pred}}$ where recorded (`BM01`–`BM04`, `BM06`), and leave `BM05` explicitly flagged as unrecorded rather than imputing $0.0\text{ K}$ (which would falsely suggest infinite perfusion cooling).
3. Note that `BM01`–`BM03` share identical mains, op-amp, part-variance, and thermal properties (`bench-sweep-a`) and cannot be treated as six independent replicate instruments.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic verification-trace, Gage R&R, and isolation-thermal reconciliation`).

## 6. Limits and Provenance

All verification records are synthetic mathematical outputs with zero hardware measurement noise or clinical relevance. This lab provides no regulatory test protocol, FDA/EMA submission evidence, or clinical patient dosing guidance. Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
