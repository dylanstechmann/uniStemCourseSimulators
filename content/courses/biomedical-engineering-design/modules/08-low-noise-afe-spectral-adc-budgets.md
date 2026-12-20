# Low-Noise Analog Front-Ends, Noise Spectral Integration, and ADC Quantization Budgets

**Course:** Biomedical Engineering Design (partial version 0.2.0; unreviewed and formative-only). **Status:** original quantitative design instruction; excludes clinical trials, regulatory submissions, and human dosing.

## 1. Input-Referred Noise Sources in Biomedical Analog Front-Ends

Low-level physiological and optical transducer outputs (ranging from sub-microvolt evoked potentials to millivolt photoplethysmograph signals) must be amplified and digitized without drowning in electronic or quantization noise. Referring every downstream noise source back to the sensor input terminals enables direct apples-to-apples comparison against the minimum target signal amplitude $v_{\text{sig,min}}$.

Across the flat thermal passband, three statistically uncorrelated noise mechanisms add in mean-square power spectral density $S_v(f)$ ($\text{V}^2/\text{Hz}$): Johnson–Nyquist thermal agitation in the equivalent source resistance $R_s$ ($4 k_B T R_s$), the amplifier's intrinsic input voltage noise density $e_n$ ($\text{V}/\sqrt{\text{Hz}}$), and the amplifier's input current noise $i_n$ ($\text{A}/\sqrt{\text{Hz}}$) converted to voltage across $R_s$:

$$S_{v,\text{white}} = 4\,k_B\,T\,R_s + e_n^2 + (i_n\,R_s)^2, \qquad v_{n,\text{spot}} = \sqrt{4\,k_B\,T\,R_s + e_n^2 + (i_n\,R_s)^2},$$

where $k_B = 1.380649 \times 10^{-23}\text{ J/K}$ and $T$ is absolute temperature in Kelvin. Notice the optimal source-impedance matching insight: when $R_s$ is very small, $e_n$ dominates (favoring bipolar BJT front-ends); when $R_s$ exceeds the crossover $e_n / i_n$ (e.g., high-impedance dry electrodes or photodiodes), $(i_n R_s)^2$ dominates, forcing CMOS or JFET input stages with femtoampere current noise.

## 2. First-Principles Derivation: Noise PSD Integration, Anti-Aliasing vs. Oversampling, and ADC ENOB

### 2.1 Equivalent Noise Bandwidth ($B_n$) and $1/f$ Flicker Corner Log Integration

By Parseval's theorem, passing a stationary noise voltage with one-sided input-referred power spectral density $S_v(f)$ through a linear analog filter of transfer magnitude $|H(f)|$ (normalized to passband gain $1$) produces total output mean-square noise variance:

$$v_{n,\text{rms}}^2 = \int_0^\infty S_v(f)\,|H(f)|^2\,df.$$

For a realistic instrumentation amplifier exhibiting both white floor $e_n$ and low-frequency $1/f$ (flicker) noise characterized by its **flicker corner frequency** $f_c$ (where $1/f$ PSD equals $e_n^2$), the total input-referred voltage noise PSD is $S_v(f) = S_{v,\text{white}} + e_n^2\frac{f_c}{f}$ (neglecting current flicker unless $R_s$ is very large). Separating white and $1/f$ integrals across a band-limited passband with lower high-pass cutoff $f_L$ and low-pass transfer $|H_{\text{LP}}(f)|^2$:

1. **White-noise equivalent brick-wall bandwidth $B_n$:** For a single-pole first-order low-pass filter with $-3\text{ dB}$ corner $f_{-3\text{dB}}$, $|H_{\text{LP}}(f)|^2 = \frac{1}{1 + (f / f_{-3\text{dB}})^2}$. Substituting $u = f / f_{-3\text{dB}}$ evaluates the exact improper integral:
   $$B_n = \int_0^\infty \frac{df}{1 + (f / f_{-3\text{dB}})^2} = f_{-3\text{dB}}\int_0^\infty \frac{du}{1 + u^2} = f_{-3\text{dB}}\left[\arctan u\right]_0^\infty = \frac{\pi}{2}\,f_{-3\text{dB}} \approx 1.5708\,f_{-3\text{dB}}.$$
   Extending the contour integral to an $n$-pole maximally flat **Butterworth** filter ($|H_n(f)|^2 = [1 + (f/f_{-3\text{dB}})^{2n}]^{-1}$) yields the exact general noise-bandwidth factor:
   $$B_{n,\text{Butt}} = f_{-3\text{dB}}\,\frac{\pi / (2n)}{\sin\!\left(\pi / (2n)\right)},$$
   which tightens rapidly from $1.571\,f_{-3\text{dB}}$ ($n=1$) to $1.111\,f_{-3\text{dB}}$ ($n=2$), $1.047\,f_{-3\text{dB}}$ ($n=3$), and $1.026\,f_{-3\text{dB}}$ ($n=4$), approaching an ideal brick wall ($1.000$) as $n \to \infty$.
2. **Logarithmic $1/f$ flicker integral:** Integrating the $1/f$ term from lower observation cutoff $f_L$ (set by a DC-blocking high-pass filter or finite measurement window $f_L \approx 1/T_{\text{obs}}$) up to upper noise cutoff $f_H \approx B_n$ gives:
   $$v_{n,1/f}^2 = \int_{f_L}^{f_H} e_n^2\,\frac{f_c}{f}\,df = e_n^2\,f_c\,\ln\!\left(\frac{f_H}{f_L}\right).$$
   Combining both variances yields the complete **input-referred RMS noise budget**:
   $$v_{n,\text{tot}} = \sqrt{\left[4\,k_B\,T\,R_s + e_n^2 + (i_n\,R_s)^2\right] B_n + e_n^2\,f_c\,\ln\!\left(\frac{f_H}{f_L}\right)}.$$
   Because $\ln(f_H / f_L)$ adds equal variance per frequency *decade*, extending $f_L$ from $1\text{ Hz}$ down to $0.01\text{ Hz}$ doubles the flicker variance; low-frequency DC–$10\text{ Hz}$ bio-amplifiers therefore use chopper stabilization or auto-zeroing to modulate $1/f$ noise out of the baseband.

### 2.2 Anti-Aliasing Filter Order vs. Oversampling SNR Processing Gain

Sampling an analog signal at rate $f_s$ folds any spectral energy at frequency $f_{\text{alias}} = k f_s \pm f_{\text{sig}}$ back into the baseband $[0, f_s/2]$. Placing an $n$-pole Butterworth anti-aliasing filter with cutoff $f_{-3\text{dB}} \ge f_{\text{sig}}$ ahead of the ADC attenuates the nearest alias band ($f_s - f_{\text{sig}}$) by:

$$A_{\text{AA}}(\text{dB}) = 10\log_{10}\!\left[1 + \left(\frac{f_s - f_{\text{sig}}}{f_{-3\text{dB}}}\right)^{2n}\right] \approx 20\,n\,\log_{10}\!\left(\frac{f_s - f_{\text{sig}}}{f_{-3\text{dB}}}\right).$$

To suppress alias foldback by $60\text{ dB}$ using a gentle $n = 2$ analog filter ($40\text{ dB/decade}$) requires $(f_s - f_{\text{sig}})/f_{-3\text{dB}} \ge 10^{60/40} = 31.6$, pushing $f_s$ far above the bare Nyquist rate $2 f_{\text{sig}}$—yet oversampling delivers a powerful *second* advantage in digital quantization noise!

An ideal $N$-bit ADC with full-scale span $V_{\text{FS}}$ and step size $\Delta = V_{\text{FS}} / 2^N$ incurs quantization error $e_q$ approximately uniform on $[-\Delta/2, +\Delta/2]$, giving total quantization variance:

$$\sigma_q^2 = \frac{1}{\Delta}\int_{-\Delta/2}^{+\Delta/2} e_q^2\,de_q = \frac{\Delta^2}{12} \implies \sigma_q = \frac{\Delta}{\sqrt{12}}.$$

When the input is busy or dithered, this variance spreads uniformly across the Nyquist band $[0, f_s/2]$ with white PSD $S_q(f) = \frac{\sigma_q^2}{f_s / 2} = \frac{\Delta^2}{6 f_s}$. Applying a sharp digital decimation filter of bandwidth $f_B < f_s / 2$ rejects out-of-band quantization noise, leaving in-band quantization power:

$$\sigma_{q,\text{in-band}}^2 = \int_0^{f_B} \frac{\Delta^2}{6 f_s}\,df = \frac{\Delta^2}{12}\cdot\frac{2 f_B}{f_s} = \frac{\sigma_q^2}{\text{OSR}}, \qquad \text{OSR} = \frac{f_s}{2 f_B}.$$

Converting this power reduction to decibels proves the **oversampling processing gain**:

$$\Delta\text{SNR}_{\text{OSR}} = 10\log_{10}(\text{OSR}) = 3.01\,\log_2(\text{OSR})\text{ dB},$$

contributing $+3.01\text{ dB}$ of SNR (equivalently $+0.5\text{ effective bits}$) for every octave doubling of sampling frequency $f_s$, while simultaneously relaxing analog anti-aliasing filter order $n$ and preserving linear phase in the passband.

### 2.3 Ideal ADC SNR, ENOB, SFDR, and Gain-Headroom Dynamic-Range Budgeting

For an ideal full-scale sine wave of peak amplitude $V_{\text{FS}}/2$ (RMS amplitude $V_{\text{FS}}/(2\sqrt{2})$), the theoretical quantization-limited signal-to-noise ratio is:

$$\text{SNR}_{\text{ideal}} = 20\log_{10}\!\left(\frac{V_{\text{FS}} / (2\sqrt{2})}{(V_{\text{FS}}/2^N)/\sqrt{12}}\right) = 20\log_{10}\!\left(2^N\sqrt{1.5}\right) = 6.0206\,N + 1.7609\text{ dB}.$$

Real converters add thermal noise, clock-jitter aperture noise, and harmonic distortion (measured jointly as $\text{SINAD}_{\text{dB}}$, alongside **Spurious-Free Dynamic Range** $\text{SFDR}_{\text{dB}}$ separating the fundamental tone from the largest harmonic spur). Inverting the ideal formula defines the converter's **Effective Number of Bits (ENOB)**:

$$\text{ENOB} = \frac{\text{SINAD}_{\text{dB}} - 1.76}{6.02}.$$

Finally, referring the ADC step back through AFE gain $G$ sets input-referred resolution $\Delta_{\text{in}} = \frac{V_{\text{FS}}}{G\,2^N}$ and quantization floor $\sigma_{q,\text{in}} = \frac{\Delta_{\text{in}}}{\sqrt{12}}$. Proper dynamic-range budgeting sandwiches gain $G$ between two hard bounds: $G$ must be high enough that $\sigma_{q,\text{in}} \ll v_{n,\text{tot}}$ (so the ADC contributes negligible noise), yet low enough that maximum DC electrode half-cell offset $V_{\text{DC,max}}$ plus peak signal $v_{\text{sig,max}}$ never saturates the ADC rails ($G\,(V_{\text{DC,max}} + v_{\text{sig,max}}) < V_{\text{FS}}/2$).

## 3. Quantitative Scaling & Regime Comparison Table

| AFE / ADC Design Regime | Key Parameter / Scaling Law | Governing Expression | Validity Criterion | Primary Engineering Failure Mode |
| --- | --- | --- | --- | --- |
| White thermal-limited AFE | $4 k_B T R_s \gg e_n^2 + (i_n R_s)^2$ | $v_{n,\text{rms}} \approx \sqrt{4 k_B T R_s B_n}$ | High $R_s$ with low-$i_n$ FET/CMOS op-amp | Further lowering op-amp $e_n$ yields negligible noise reduction |
| Flicker-dominated low-frequency | Corner ratio $f_c / f_L \gg 1$ | $v_{n,1/f} = e_n\sqrt{f_c \ln(f_H/f_L)}$ | Baseband signals below $10\text{ Hz}$ | Slow baseline wander swamps DC-coupled bio-signals |
| Filter order vs. noise bandwidth | Butterworth order $n$ | $B_n / f_{-3\text{dB}} = \frac{\pi/(2n)}{\sin(\pi/(2n))}$ | Maximally flat Butterworth poles | 1st-order $RC$ leaks $57\%$ extra noise bandwidth and poor alias rejection |
| Oversampled quantization | $\text{OSR} = f_s / (2 f_B)$ | $\Delta\text{SNR} = +3.01\text{ dB/octave}$ ($+0.5\text{ bit}$) | Dithered / white quantization error | Non-dithered quiet DC inputs produce correlated limit-cycle tones |
| AFE gain-headroom window | $\frac{V_{\text{FS}}/\sqrt{12}}{2^N v_{n,\text{tot}}} \ll G < \frac{V_{\text{FS}}/2}{V_{\text{DC,max}}}$ | $\sigma_{q,\text{in}} = \frac{V_{\text{FS}}}{G\,2^N\sqrt{12}}$ | Linear unsaturated analog stage | Large DC electrode polarization ($300\text{ mV}$) clips high-gain stages |

## 4. Worked Example: Bioinstrumentation AFE White/Flicker and ADC Quantization Budget

Evaluate a synthetic instrumentation AFE with $e_n = 12.0\text{ nV}/\sqrt{\text{Hz}}$, $1/f$ corner $f_c = 15.0\text{ Hz}$, $i_n = 0.20\text{ pA}/\sqrt{\text{Hz}}$, source resistance $R_s = 25.0\text{ k}\Omega$ at $T = 300\text{ K}$ ($k_B = 1.380649 \times 10^{-23}\text{ J/K}$), passband $[f_L = 0.10\text{ Hz},\,f_{-3\text{dB}} = 200\text{ Hz}]$ (first-order low-pass), gain $G = 500$, and a $16$-bit ADC with $V_{\text{FS}} = 5.00\text{ V}$:

1. **White noise PSD terms:**
   $$e_n^2 = 1.440 \times 10^{-16}, \quad 4 k_B T R_s = 4.142 \times 10^{-16}, \quad (i_n R_s)^2 = (5.0 \times 10^{-9})^2 = 0.250 \times 10^{-16}\text{ V}^2/\text{Hz}.$$
   Summing gives $S_{v,\text{white}} = 5.832 \times 10^{-16}\text{ V}^2/\text{Hz}$ ($24.15\text{ nV}/\sqrt{\text{Hz}}$), dominated $71.0\%$ by Johnson thermal noise of $R_s$.
2. **Integrated white vs. white-plus-flicker RMS noise:** With $B_n = \frac{\pi}{2}(200) = 314.16\text{ Hz}$:
   $$v_{n,\text{white}} = \sqrt{5.832 \times 10^{-16} \times 314.16} = 0.4280\ \mu\text{V}_{\text{rms}}.$$
   Including $1/f$ flicker variance $e_n^2 f_c \ln(314.16 / 0.10) = (1.440 \times 10^{-16})(15.0)(8.0525) = 1.739 \times 10^{-14}\text{ V}^2$ raises total noise modestly to $v_{n,\text{tot}} = \sqrt{1.832 \times 10^{-13} + 1.739 \times 10^{-14}} = 0.4479\ \mu\text{V}_{\text{rms}}$.
3. **Input-referred ADC quantization floor:**
   $$\Delta_{\text{in}} = \frac{5.00}{500 \times 65536} = 0.1526\ \mu\text{V}, \qquad \sigma_{q,\text{in}} = \frac{0.1526}{\sqrt{12}} = 0.04405\ \mu\text{V}_{\text{rms}},$$
   giving $\sigma_{q,\text{in}} / v_{n,\text{tot}} = 0.098 \ll 1$, so quantization adds less than $0.5\%$ to total RMS noise ($0.4501\ \mu\text{V}_{\text{rms}}$).

## 5. Model Breakdown & Engineering Confounders

1. **ADC aperture jitter at high slew rates:** Sampling-clock phase jitter $\sigma_t$ injects voltage noise $\sigma_{v,\text{jit}} = 2\pi f_{\text{in}} A_{\text{sig}} \sigma_t$, degrading ENOB sharply on high-frequency ultrasound or optical-carrier waveforms even when static DC linearity is pristine.
2. **Unfiltered aliasing of broadband AFE noise:** If an analog anti-aliasing filter sits *before* a noisy ADC driver or is omitted altogether, wideband white noise up to the op-amp unity-gain bandwidth folds directly into $[0, f_s/2]$, multiplying the apparent noise floor.
3. **Chopper-stabilized ripple spikes:** Chopper amplifiers suppress baseband $1/f$ noise down to DC, yet inject narrowband switching-ripple spurs at $f_{\text{chop}}$ and its harmonics that degrade SFDR unless notched or synchronously filtered before the ADC.
4. **ADC integral/differential nonlinearity (INL/DNL) and reference noise:** Voltage-reference drift and $1/f$ reference noise multiply directly by signal amplitude, lowering effective dynamic range on near-full-scale waveforms.

All front-end noise and converter budgets in this module represent original synthetic benchtop instrumentation models and provide no medical-device qualification or regulatory compliance claims.
