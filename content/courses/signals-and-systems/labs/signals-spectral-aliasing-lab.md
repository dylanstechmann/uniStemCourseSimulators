# Virtual Lab: Synthetic Impulse-Response, Spectral Windowing, and Aliasing Trace Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Signals and Systems (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every channel name, tone frequency, sample rate, attenuation, and normalized energy value in [spectral-aliasing-traces.csv](/api/v1/courses/signals-and-systems/resources/labs/spectral-aliasing-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents physical oscilloscope capture, RF spectrum-compliance testing, or clinical physiological monitoring.

## 1. Investigation Question and Learning Objectives

Multi-channel signal-acquisition logs combine anti-aliasing analog Butterworth front-ends ($N, f_c$), uniform sampling clocks ($f_s$), finite-$N_{\text{FFT}}$ windowed DFT spectra ($\Delta f$), and downstream discrete pole stability checks ($r_{\max}$). When synthetic traces `SS01` through `SS06` are generated across two correlated parameter sweeps (`alpha-sweep` and `beta-sweep`), how do we reconcile predicted folding frequencies, bin spacings, and filter attenuations against logged channels while preserving unrecorded entries and non-independent sweep structure?

By completing this virtual lab, you will:
1. Recompute folded alias frequencies $f_{\text{alias}} \in [0, f_s/2]$ from input tone frequency $f_0$ and sample rate $f_s$, flagging dynamic aliasing inconsistencies.
2. Verify $N$-th order Butterworth attenuation $A_{\text{dB}}$ and DFT bin spacing $\Delta f = f_s / N_{\text{FFT}}$ across all six records.
3. Preserve blank unrecorded energy channels (`SS05`) without false zero substitution and recognize correlated sweep dependencies (`alpha-sweep` vs. `beta-sweep`).

## 2. Dataset and Data Dictionary

Download [spectral-aliasing-traces.csv](/api/v1/courses/signals-and-systems/resources/labs/spectral-aliasing-traces.csv) and work on a preserved copy. Confirm **6** rows (`SS01` through `SS06`) and **16** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_channel` | string | Synthetic trace and channel identifiers (`Synth-Sig-A1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `alpha-sweep` (`SS01..SS03`) and `beta-sweep` (`SS04..SS06`) are correlated sweeps, not independent samples |
| `tone_freq_hz`, `sample_rate_hz`, `fft_size` | $\text{Hz}$, $\text{Hz}$, integer | Input tone $f_0$, sampling clock $f_s$, and FFT length $N_{\text{FFT}}$ |
| `window_type`, `butterworth_order`, `cutoff_hz` | string, integer, $\text{Hz}$ | Window (`hann` or `rectangular`), analog Butterworth order $N$, and $-3\text{ dB}$ cutoff $f_c$ |
| `measured_alias_freq_hz`, `measured_bin_spacing_hz` | $\text{Hz}$, $\text{Hz}$ | Recorded apparent baseband tone $f_{\text{alias}}$ and bin resolution $\Delta f$ |
| `measured_attenuation_db`, `measured_pole_radius` | $\text{dB}$, dimensionless | Recorded Butterworth attenuation $A_{\text{dB}}$ at $f_0$ and IIR pole radius |
| `channel_energy_norm` | dimensionless | Normalized channel energy; blank in `SS05` means unrecorded (never zero!) |
| `evidence_status` | string | `complete`, `aliasing-frequency-mismatch`, or `energy-channel-unrecorded` |

## 3. Governing Equations

1. **Baseband alias frequency ($0 \le f_{\text{alias}} \le f_s/2$):**
   $$f_{\text{alias,pred}} = |f_0 - k f_s|, \qquad k = \text{round}(f_0 / f_s).$$
2. **DFT bin spacing:**
   $$\Delta f_{\text{pred}} = \frac{f_s}{N_{\text{FFT}}} \quad [\text{Hz}].$$
3. **Butterworth magnitude attenuation at $f_0$:**
   $$A_{\text{dB,pred}} = 10\log_{10}\!\left(1 + \left(\frac{f_0}{f_c}\right)^{2N}\right) \quad [\text{dB}].$$

## 4. Worked Reconciliation of Record `SS01`

For `SS01` (`Synth-Sig-A1`, part of `alpha-sweep` with $f_0 = 600.0\text{ Hz}$, $f_s = 1600.0\text{ Hz}$, $N_{\text{FFT}} = 512$, $N = 4$, $f_c = 400.0\text{ Hz}$):
- **Alias Frequency:** Since $f_0 = 600.0\text{ Hz} < f_s/2 = 800.0\text{ Hz}$ ($k = 0$), $f_{\text{alias,pred}} = 600.0\text{ Hz}$, matching `measured_alias_freq_hz`.
- **Bin Spacing:** $\Delta f_{\text{pred}} = 1600.0 / 512 = 3.125\text{ Hz}$, matching `measured_bin_spacing_hz`.
- **Butterworth Attenuation:** With $f_0 / f_c = 600 / 400 = 1.5$:
  $$A_{\text{dB,pred}} = 10\log_{10}(1 + 1.5^8) = 10\log_{10}(1 + 25.6289) = 14.2535\text{ dB},$$
  matching `measured_attenuation_db = 14.2535` to four decimal places.

## 5. Analysis Sequence and Self-Check

1. Recompute $f_{\text{alias,pred}}$, $\Delta f_{\text{pred}}$, and $A_{\text{dB,pred}}$ across `SS01`–`SS06`. Explain why `SS04` fails aliasing reconciliation: for $f_0 = 1450.0\text{ Hz}$ and $f_s = 2000.0\text{ Hz}$, folding predicts $f_{\text{alias,pred}} = |1450 - 2000| = 550.0\text{ Hz}$, yet the log records $850.0\text{ Hz}$ (`evidence_status = aliasing-frequency-mismatch`), pointing to a clock-rate drift or unmodeled harmonic spur.
2. Inspect `SS05`: its `channel_energy_norm` cell is blank (`energy-channel-unrecorded`). Never replace blank entries with $0.0$, which would falsely imply an identically zero signal.
3. Observe that `SS01`–`SS03` (`alpha-sweep`) share identical $(f_s, N_{\text{FFT}}, N, f_c, r_{\text{pole}})$ and therefore cannot be pooled as six independent hardware observations.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic impulse-response, spectral windowing, and aliasing reconciliation`).

## 6. Limits and Provenance

All traces are deterministic synthetic outputs with zero ADC quantization or thermal noise. This lab provides no hardware calibration protocol, FCC compliance procedure, or biomedical diagnostic standard. Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
