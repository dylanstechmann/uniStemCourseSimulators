# Sensor Noise Budgets: Thermal, Shot, 1/f Flicker, and SNR Floors

**Course:** Instrumentation and Sensors (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory clearance, or commercial claims.

## 1. Johnson–Nyquist Thermal Noise, Equivalent Noise Bandwidth, and Noise Matching

Random thermal agitation of charge carriers in any dissipative resistance $R$ at absolute temperature $T$ produces white Johnson–Nyquist noise with flat one-sided voltage power spectral density $S_v(f) = 4 k_B T R$ [$\text{V}^2/\text{Hz}$], or RMS spectral density $e_{n,R} = \sqrt{4 k_B T R}$ [$\text{V}/\sqrt{\text{Hz}}$] (and dual Norton current noise $i_{n,R} = \sqrt{4 k_B T / R}$). At $T = 300\text{ K}$, $4 k_B T \approx 1.6568 \times 10^{-20}\text{ J}$, so a $10\text{ k}\Omega$ resistor exhibits $12.87\text{ nV}/\sqrt{\text{Hz}}$.

Because practical low-pass anti-aliasing filters roll off gradually rather than as ideal brick walls, integrating white noise through a filter of DC gain $H_0$ and transfer function $H(f)$ defines its **Equivalent Noise Bandwidth (ENBW)**:

$$\Delta f_{\text{ENBW}} = \frac{1}{|H_0|^2}\int_0^\infty |H(f)|^2\,df.$$

For a single-pole RC low-pass filter with $-3\text{ dB}$ corner $f_c$, $\Delta f_{\text{ENBW}} = \frac{\pi}{2} f_c \approx 1.5708\,f_c$; for a 2-pole Butterworth filter, $\Delta f_{\text{ENBW}} \approx 1.1107\,f_c$.

When a source resistance $R_s$ feeds an amplifier with uncorrelated input voltage noise $e_{n,\text{amp}}$ and input current noise $i_{n,\text{amp}}$, total input-referred white noise density adds in quadrature:

$$e_{n,\text{tot}} = \sqrt{e_{n,\text{amp}}^2 + \left(i_{n,\text{amp}} R_s\right)^2 + 4 k_B T R_s}.$$

Minimizing the **Noise Figure** $\text{NF} = 10\log_{10}\!\left(e_{n,\text{tot}}^2 / (4 k_B T R_s)\right)$ with respect to $R_s$ reveals the amplifier's optimum noise-matching source resistance $R_{\text{opt}} = e_{n,\text{amp}} / i_{n,\text{amp}}$. When amplifier noise equals resistor thermal noise ($e_{n,\text{amp}}^2 + (i_{n,\text{amp}}R_s)^2 = 4 k_B T R_s$), $\text{NF} = 10\log_{10}(2) = 3.01\text{ dB}$.

## 2. 1/f Flicker Noise Integration and Bandwidth Traps

At low frequencies, semiconductor surface traps and contact defects generate $1/f$ flicker noise whose power density rises inversely with frequency below the corner frequency $f_c$: $S_v(f) = e_{n,w}^2\,(1 + f_c / f)$. Integrating over a measurement passband $[f_L, f_H]$ yields:

$$V_{n,\text{rms}} = e_{n,w}\sqrt{\int_{f_L}^{f_H}\left(1 + \frac{f_c}{f}\right)df} = e_{n,w}\sqrt{(f_H - f_L) + f_c\,\ln\!\left(\frac{f_H}{f_L}\right)}.$$

Crucially, extending DC observation time $T_{\text{obs}} \approx 1/(2 f_L)$ shrinks $f_L$ while keeping $f_c \ln(f_H/f_L)$ growing logarithmically—so simple time-averaging fails to eliminate $1/f$ baseline drift, motivating AC modulation and lock-in detection.

## 3. Worked Example: Synthetic Front-End Noise Budget

Suppose a $R_s = 20.0\text{ k}\Omega$ sensor at $T = 300\text{ K}$ feeds an amplifier with $e_{n,\text{amp}} = 10.0\text{ nV}/\sqrt{\text{Hz}}$ and $i_{n,\text{amp}} = 0.50\text{ pA}/\sqrt{\text{Hz}}$ followed by a 1-pole low-pass filter at $f_c = 1.00\text{ kHz}$:
1. **Optimum source impedance:** $R_{\text{opt}} = \frac{10.0 \times 10^{-9}}{0.50 \times 10^{-12}} = 20.0\text{ k}\Omega$ (exact noise match!).
2. **Noise spectral contributions:** $4 k_B T R_s = 3.314 \times 10^{-16}\text{ V}^2/\text{Hz}$, $e_{n,\text{amp}}^2 = 1.00 \times 10^{-16}$, and $(i_{n,\text{amp}} R_s)^2 = (10.0\text{ nV}/\sqrt{\text{Hz}})^2 = 1.00 \times 10^{-16}$, giving $e_{n,\text{tot}} = \sqrt{5.314 \times 10^{-16}} = 23.05\text{ nV}/\sqrt{\text{Hz}}$ and $\text{NF} = 10\log_{10}(5.314/3.314) = 2.05\text{ dB}$.
3. **1-pole RMS noise:** $\Delta f_{\text{ENBW}} = \frac{\pi}{2}(1000) = 1570.8\text{ Hz}$, so $V_{n,\text{rms}} = 23.05 \times 10^{-9}\sqrt{1570.8} = 0.9136\ \mu\text{V}$.

## 4. Model Assumptions and Scope Boundaries

Noise addition assumes statistically independent noise generators, stationary thermal equilibrium at $T$, and white-plus-$1/f$ spectral behavior without narrowband switching spurs. Clinical EEG/MEG instrumentation sensitivity claims and commercial EMI compliance certifications are excluded.
