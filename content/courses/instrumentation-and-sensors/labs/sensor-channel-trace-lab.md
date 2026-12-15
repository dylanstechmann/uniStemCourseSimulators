# Virtual Lab: Synthetic Multi-Channel Bridge, RTD, Noise, and ADC Trace Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Instrumentation and Sensors (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every bridge excitation, strain level, RTD parameter, noise figure, and ADC resolution entry in [sensor-channel-traces.csv](/api/v1/courses/instrumentation-and-sensors/resources/labs/sensor-channel-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents physical laboratory instrumentation measurements, clinical monitoring data, or medical-device regulatory testing.

## 1. Investigation Question and Learning Objectives

Multi-channel sensor acquisition rigs combine amplified Wheatstone strain bridges ($V_{\text{br}}$), 4-wire platinum RTD excitation readouts ($V_{\text{rtd}}$), analog low-pass noise floors ($V_{n,\text{out,rms}}$), and quantized ADC spans ($\text{LSB}$). When synthetic records `IS01` through `IS06` are logged across two correlated parameter sweeps (`bridge-gain-sweep` and `noise-bw-sweep`), how do we reconcile first-principles circuit predictions against logged channels while preserving unrecorded blank fields and avoiding false statistical independence?

By completing this virtual lab, you will:
1. Recompute amplified Wheatstone full-bridge output voltages and 4-wire RTD terminal voltages from physical transducer parameters across `IS01`–`IS06`.
2. Verify output-referred RMS thermal plus amplifier noise against one-pole equivalent noise bandwidth ($\text{ENBW} = \frac{\pi}{2} f_c$), diagnosing unmodeled excess-noise mismatches such as `IS04`.
3. Evaluate ADC quantization step sizes ($\text{LSB}$) relative to front-end noise floors while preserving blank unrecorded cells (`IS05`) and correlated parameter-sweep provenance.

## 2. Dataset and Data Dictionary

Download [sensor-channel-traces.csv](/api/v1/courses/instrumentation-and-sensors/resources/labs/sensor-channel-traces.csv) and work on a preserved copy. Confirm **6** rows (`IS01` through `IS06`) and **22** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_rig` | string | Synthetic rig and trace identifiers (`Rig-Alpha-1..Beta-3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `bridge-gain-sweep` (`IS01..IS03`) and `noise-bw-sweep` (`IS04..IS06`) are correlated sweeps, not independent replicates |
| `v_ex_v`, `gauge_factor`, `strain_micro`, `ina_gain` | $\text{V}$, dimensionless, $\mu\varepsilon$, $\text{V/V}$ | Bridge excitation $V_{\text{ex}}$, gauge factor $G_F$, strain $\varepsilon$ ($\times 10^{-6}$), and INA gain $G$ |
| `measured_bridge_out_v` | $\text{V}$ | Recorded amplified full-bridge differential output voltage |
| `rtd_r0_ohm`, `rtd_alpha_per_k`, `delta_t_k`, `rtd_i_ex_ma` | $\Omega$, $\text{K}^{-1}$, $\text{K}$, $\text{mA}$ | RTD ice-point resistance $R_0$, linear coefficient $\alpha$, temperature rise $\Delta T$, and Kelvin excitation current $I_{\text{ex}}$ |
| `measured_rtd_v` | $\text{V}$ | Recorded 4-wire RTD sense terminal voltage |
| `source_r_ohm`, `temp_k`, `amp_en_nv_rt_hz`, `lpf_fc_hz` | $\Omega$, $\text{K}$, $\text{nV}/\sqrt{\text{Hz}}$, $\text{Hz}$ | Equivalent source resistance $R_s$, temperature $T$, INA voltage noise density $e_{n,\text{amp}}$, and 1-pole LPF cutoff $f_c$ |
| `adc_fsr_v`, `adc_bits` | $\text{V}$, bits | ADC full-scale input span $V_{\text{FSR}}$ and bit resolution $N$ |
| `measured_total_noise_uv` | $\mu\text{V}$ | Output-referred RMS noise; blank in `IS05` means unrecorded (never zero!) |
| `evidence_status` | string | `complete`, `noise-floor-mismatch`, or `noise-channel-unrecorded` |

## 3. Governing Equations

1. **Amplified Wheatstone full-bridge output:**
   $$V_{\text{br,pred}} = V_{\text{ex}} \, G_F \, (\varepsilon_\mu \times 10^{-6}) \, G_{\text{INA}} \quad [\text{V}].$$
2. **Four-wire linear RTD terminal voltage ($I_{\text{ex}} = I_{\text{mA}} \times 10^{-3}\text{ A}$):**
   $$V_{\text{rtd,pred}} = I_{\text{ex}} \, R_0 \, (1 + \alpha \Delta T) \quad [\text{V}].$$
3. **Output-referred one-pole thermal + amplifier RMS noise ($k_B = 1.380649 \times 10^{-23}\text{ J/K}$):**
   $$V_{n,\text{pred}} = G_{\text{INA}} \sqrt{\left(4 k_B T R_s + e_{n,\text{amp}}^2\right) \left(\frac{\pi}{2} f_c\right)} \quad [\text{V}], \qquad \text{LSB} = \frac{V_{\text{FSR}}}{2^N} \quad [\text{V}].$$

## 4. Worked Reconciliation of Record `IS01`

For `IS01` (`Rig-Alpha-1`, part of `bridge-gain-sweep`):
- **Bridge output:** $V_{\text{br,pred}} = 5.00 \times 2.00 \times (800 \times 10^{-6}) \times 100.0 = 0.80000\text{ V}$, matching `measured_bridge_out_v = 0.80000 V`.
- **RTD voltage:** $V_{\text{rtd,pred}} = (1.00 \times 10^{-3}) \times 100.0 \times (1 + 0.00385 \times 50.0) = 0.1000 \times 1.1925 = 0.119250\text{ V}$.
- **Noise floor and ADC LSB:** With $4 k_B (300.0)(10000) = 1.65678 \times 10^{-16}\text{ V}^2/\text{Hz}$ and $e_{n,\text{amp}}^2 = (8.0 \times 10^{-9})^2 = 6.40 \times 10^{-17}\text{ V}^2/\text{Hz}$, the total input-referred density is $\sqrt{2.29678 \times 10^{-16}} = 15.155\text{ nV}/\sqrt{\text{Hz}}$. Over $\text{ENBW} = \frac{\pi}{2}(1000) = 1570.80\text{ Hz}$, $V_{n,\text{pred}} = 100.0 \times 15.155 \times 10^{-9} \times \sqrt{1570.80} = 60.065\ \mu\text{V}$, matching `60.065` $\mu\text{V}$ and remaining below the 16-bit ADC step $\text{LSB} = 5.00 / 2^{16} = 76.294\ \mu\text{V}$.

## 5. Analysis Sequence and Self-Check

1. Recompute $V_{\text{br,pred}}$, $V_{\text{rtd,pred}}$, $V_{n,\text{pred}}$, and $\text{LSB}$ for all six records (`IS01`–`IS06`). Explain why `IS04` fails white-noise reconciliation: its recorded `573.414 uV` exceeds the predicted `229.366 uV` by a factor of $2.50\times$, diagnosing unmodeled $1/f$ flicker noise, ground-loop pickup, or power-supply ripple.
2. Leave `IS05` explicitly flagged as unrecorded rather than substituting zero RMS noise (which would falsely imply noiseless acquisition).
3. Note that `IS01`–`IS03` (`bridge-gain-sweep`) share identical bridge geometry and source resistance, so they are correlated realizations rather than independent replicates.
4. Complete the public formative checks in **Practice gradebook** (`Virtual Lab: Synthetic Multi-Channel Bridge, RTD & ADC Trace Reconciliation`).

## 6. Limits and Provenance

All traces are synthetic mathematical outputs with zero hardware parasitics or clinical calibration links. This lab provides no clinical monitoring protocol, medical-device validation evidence, or regulatory compliance claim. Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
