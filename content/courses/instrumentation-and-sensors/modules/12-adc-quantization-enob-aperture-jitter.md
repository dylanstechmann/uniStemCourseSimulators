# Analog-to-Digital Conversion: Quantization, ENOB, Aperture Jitter, and Settling

**Course:** Instrumentation and Sensors (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory clearance, or commercial claims.

## 1. Uniform Quantization, Ratiometric Tracking, and Converter Nonlinearities

An $N$-bit uniform Analog-to-Digital Converter (ADC) partitions an analog full-scale voltage range $V_{\text{FSR}} = V_{\text{ref}+} - V_{\text{ref}-}$ into $2^N$ discrete digital codes separated by one least significant bit (quantum step) $q \equiv \text{LSB} = V_{\text{FSR}} / 2^N$. Real converters depart from ideal uniform staircases through **differential nonlinearity (DNL)**—step-width errors relative to $1\text{ LSB}$, where $|\text{DNL}| < 1\text{ LSB}$ guarantees no missing codes—and **integral nonlinearity (INL)**, the cumulative deviation of code transitions from an ideal straight line that generates harmonic distortion spurs.

For resistive transducers (Wheatstone bridges, potentiometers, RTD dividers), exciting the bridge and the ADC reference from the **exact same** $V_{\text{ref}}$ creates a **ratiometric architecture**: because both $V_{\text{bridge}} \propto V_{\text{ref}}$ and $\text{LSB} \propto V_{\text{ref}}$, slow reference-voltage temperature drift cancels identically in the digital output code $\text{Code} \propto V_{\text{bridge}} / V_{\text{ref}}$.

## First-Principles Derivation

### Quantization Noise Variance $q^2 / 12$ and Ideal SQNR $= 6.02 N + 1.76\text{ dB}$

Consider an ideal mid-tread uniform quantizer rounding any continuous input $v$ inside its range to the nearest code level $k q$. The instantaneous quantization error $e_q = v_{\text{quant}} - v$ lies strictly inside $[-q/2, +q/2]$. When the input waveform spans many LSBs rapidly and incommensurately with the sampling clock $f_s$ (Bennett's high-resolution white-noise approximation), $e_q$ behaves as a zero-mean random variable uniformly distributed over $[-q/2, +q/2]$ with constant PDF $p(e) = 1 / q$. Integrating the second moment derives the exact **quantization noise variance**:

$$\sigma_q^2 = E[e_q^2] = \int_{-q/2}^{+q/2} e^2\,\frac{1}{q}\,de = \frac{1}{q}\left[\frac{e^3}{3}\right]_{-q/2}^{+q/2} = \frac{1}{q}\left(\frac{q^3}{24} + \frac{q^3}{24}\right) = \frac{q^2}{12}, \qquad e_{q,\text{rms}} = \frac{q}{\sqrt{12}} = \frac{\text{LSB}}{\sqrt{12}}.$$

Now apply a full-scale sinusoidal input $v(t) = A\sin(2\pi f_{\text{in}} t)$ whose peak-to-peak excursion spans the full ADC range ($2 A = V_{\text{FSR}} = 2^N q$), giving RMS signal voltage $v_{s,\text{rms}} = A / \sqrt{2} = \frac{2^N q}{2\sqrt{2}}$. Taking the ratio of signal power to quantization noise power yields the **ideal Signal-to-Quantization-Noise Ratio (SQNR)**:

$$\text{SQNR}_{\text{lin}} = \frac{v_{s,\text{rms}}^2}{\sigma_q^2} = \frac{(2^N q)^2 / 8}{q^2 / 12} = \frac{3}{2}\,2^{2N}.$$

Converting to decibels ($10\log_{10}$) proves the canonical ADC resolution equation:

$$\text{SQNR}_{\text{ideal}} = 10\log_{10}\!\left(\frac{3}{2}\right) + 20 N \log_{10}(2) = 1.7609 + 6.0206\,N \approx 6.02\,N + 1.76\text{ dB}.$$

Every additional bit of resolution doubles the code count and raises ideal dynamic range by $+6.02\text{ dB}$. Furthermore, sampling at an **oversampling ratio** $\text{OSR} = f_s / (2 B)$ spreads white quantization noise power $\sigma_q^2$ uniformly across $[0, f_s / 2]$; applying a sharp digital decimation filter of bandwidth $B$ rejects out-of-band quantization noise, raising effective SNR by $+10\log_{10}(\text{OSR})\text{ dB}$ ($+3.01\text{ dB}$, or $+0.5$ effective bits per $2\times$ increase in $\text{OSR}$, requiring $4\times$ oversampling per extra effective bit without noise shaping).

### SINAD-to-ENOB Conversion

Real ADCs add internal thermal noise, clock jitter noise, and nonlinear harmonic distortion (THD) on top of ideal quantization error. Defining **Signal-to-Noise-and-Distortion (SINAD)** as the ratio of full-scale fundamental RMS signal power to the sum of all other noise and harmonic distortion powers below $f_s / 2$, equating measured $\text{SINAD}$ to the ideal $\text{SQNR}$ formula defines the **Effective Number of Bits (ENOB)**:

$$\text{SINAD} = 6.02\,\text{ENOB} + 1.76\text{ dB} \implies \text{ENOB} = \frac{\text{SINAD} - 1.76}{6.02}.$$

When independent noise mechanisms (ideal quantization $\text{SQNR}$, aperture jitter $\text{SNR}_j$, and analog front-end thermal noise $\text{SNR}_{\text{th}}$) act simultaneously, their inverse linear SNR powers add directly:

$$\text{SINAD}_{\text{tot}} = -10\log_{10}\!\left(10^{-\text{SQNR}/10} + 10^{-\text{SNR}_j / 10} + 10^{-\text{SNR}_{\text{th}}/10}\right).$$

### Aperture-Jitter SNR Ceiling

Sampling instants fluctuate randomly around ideal clock edges by RMS **aperture jitter** $t_j = t_{j,\text{rms}}$ (combining external clock phase jitter and internal sample-and-hold switch jitter). For a sinusoid $v(t) = A\sin(2\pi f_{\text{in}} t)$ with instantaneous slew rate $\frac{dv}{dt} = 2\pi f_{\text{in}} A\cos(2\pi f_{\text{in}} t)$, a small timing error $\Delta t$ induces voltage error $\Delta v \approx \frac{dv}{dt}\,\Delta t$. Taking the mean-square expectation over independent timing jitter ($E[\Delta t^2] = t_j^2$) and uniformly distributed signal phase ($E[\cos^2(2\pi f_{\text{in}} t)] = 1/2$) gives:

$$\sigma_{v,\text{jitter}}^2 = (2\pi f_{\text{in}} A)^2 \left(\frac{1}{2}\right) t_j^2 = \left(\frac{A}{\sqrt{2}}\right)^2 (2\pi f_{\text{in}} t_j)^2 = v_{s,\text{rms}}^2\,(2\pi f_{\text{in}} t_j)^2.$$

Notice that signal amplitude $A$ cancels completely in the SNR ratio! Dividing $v_{s,\text{rms}}^2$ by $\sigma_{v,\text{jitter}}^2$ and converting to decibels derives the fundamental **aperture-jitter SNR ceiling**:

$$\text{SNR}_j = 10\log_{10}\!\left(\frac{1}{(2\pi f_{\text{in}} t_j)^2}\right) = -20\log_{10}\!\left(2\pi f_{\text{in}} t_j\right).$$

Remarkably, $\text{SNR}_j$ is **completely independent of bit count $N$**: even an ideal 24-bit ADC digitizing a $100\text{ kHz}$ full-scale tone with $t_j = 200\text{ ps}$ cannot exceed $\text{SNR}_j = 78.0\text{ dB}$ ($\text{ENOB} \le 12.7\text{ bits}$)!

### Multiplexed Acquisition Settling Time

When an analog multiplexer switches between channels with a full-scale step $V_{\text{FSR}}$ into a switched-capacitor SAR ADC sampling capacitor $C_{\text{sh}}$ through total switch-plus-driver resistance $R_{\text{mux}}$ ($\tau_{\text{mux}} = R_{\text{mux}} C_{\text{sh}}$), the residual RC voltage error $V_{\text{FSR}} e^{-t_{\text{acq}} / \tau_{\text{mux}}}$ must fall below $\frac{1}{2}\text{ LSB} = V_{\text{FSR}} / 2^{N+1}$ during the acquisition window $t_{\text{acq}}$:

$$e^{-t_{\text{acq}} / \tau_{\text{mux}}} \le \frac{1}{2^{N+1}} \implies t_{\text{acq}} \ge (N + 1)\ln(2)\,\tau_{\text{mux}}.$$

Incomplete settling leaves residual charge from channel $k$ inside $C_{\text{sh}}$ when converting channel $k + 1$, manifesting as severe inter-channel crosstalk.

## Quantitative Scaling & Regime Comparison

| ADC Performance Limit | Governing Equation | Key Scaling Variable | Representative Benchmark | Hardware Engineering Lever |
| --- | --- | --- | --- | --- |
| Ideal quantization | $\text{SQNR} = 6.02 N + 1.76\text{ dB}$ | Bit resolution $N$ | $16\text{-bit} \to 98.1\text{ dB}$ ($e_q = \text{LSB}/\sqrt{12}$) | Choose $N$ with $1\text{–}2$ bits headroom above analog noise |
| Oversampling decimation | $\Delta\text{SNR} = +10\log_{10}(\text{OSR})$ | $\text{OSR} = f_s / (2B)$ | $\text{OSR} = 64 \to +18.1\text{ dB}$ ($+3$ bits) | Sample faster & digitally decimate (requires white noise) |
| Aperture-jitter ceiling | $\text{SNR}_j = -20\log_{10}(2\pi f_{\text{in}} t_j)$ | Product $f_{\text{in}} t_j$ | $100\text{ kHz}, 100\text{ ps} \to 84.0\text{ dB}$ | Low-phase-noise crystal clock; avoid noisy MCU PLLs |
| Multiplexed settling | $t_{\text{acq}} \ge (N + 1)\ln(2)\,\tau_{\text{mux}}$ | $(N + 1)\,R_{\text{mux}} C_{\text{sh}}$ | $16\text{-bit} \to 11.78\,\tau_{\text{mux}}$ | Dedicated fast buffer op-amp + low-$R_{\text{on}}$ mux |
| Ratiometric bridge ADC | $\text{Code} \propto V_{\text{bridge}} / V_{\text{ref}}$ | Shared $V_{\text{ex}} = V_{\text{ref}}$ | Zero first-order $V_{\text{ref}}$ drift | Wire bridge supply directly to ADC reference pins |

## 3. Worked Example: Synthetic 14-Bit SAR ADC Audit

Suppose a 14-bit SAR ADC runs at $V_{\text{FSR}} = 4.096\text{ V}$, measured $\text{SINAD} = 77.0\text{ dB}$ at $f_{\text{in}} = 50.0\text{ kHz}$, clock jitter $t_j = 200\text{ ps} = 2.00 \times 10^{-10}\text{ s}$, and mux RC time constant $\tau_{\text{mux}} = 50.0\text{ ns}$:

1. **LSB and quantization RMS noise:** $\text{LSB} = 4.096 / 2^{14} = 250.0\ \mu\text{V}$, and $e_{q,\text{rms}} = 250.0 / \sqrt{12} = 72.17\ \mu\text{V}$ (ideal $\text{SQNR} = 6.02(14) + 1.76 = 86.04\text{ dB}$).
2. **ENOB and aperture-jitter limit:** $\text{ENOB} = (77.0 - 1.76) / 6.02 = 12.50\text{ bits}$. Aperture jitter alone imposes $\text{SNR}_j = -20\log_{10}(2\pi \times 5.00 \times 10^4 \times 2.00 \times 10^{-10}) = 84.04\text{ dB}$, confirming that internal ADC thermal noise and distortion—not jitter alone—dominate the $77.0\text{ dB}$ SINAD.
3. **Multiplexed acquisition time:** Reaching $0.5\text{ LSB}$ at 14 bits requires $t_{\text{acq}} \ge (14 + 1)\ln(2)(50.0\text{ ns}) = 519.9\text{ ns}$.

## Model Breakdown & Hardware Confounders

Idealized quantization and ENOB expressions break down in practical mixed-signal systems:

- **Deterministic quantization distortion on quiescent DC signals:** Bennett's white-noise model ($q^2/12$) fails when input amplitude spans less than $\sim 1\text{ LSB}$ or is harmonically locked to $f_s$; quantization error becomes coherent harmonic distortion and oversampling fails to average it away unless intentional **dither** ($\sim 0.5\text{–}1\text{ LSB}$ broadband noise) is present.
- **SAR kickback charge injection:** When a SAR ADC closes its internal sampling switch, residual charge on $C_{\text{sh}}$ kicks a sharp current transient back into the analog source; an under-damped op-amp driver rings across $t_{\text{acq}}$, introducing nonlinear gain and distortion.
- **Reference-pin transient droop:** Successive-approximation bit trials draw narrow current pulses from $V_{\text{ref}}$; without low-ESR decoupling capacitance right at the pin, $V_{\text{ref}}$ sags mid-conversion, creating severe DNL and missing codes.
- **Mixed-signal ground bounce:** Sharing high-current digital SPI/clock return paths with the analog reference ground injects tens of millivolts of digital switching noise directly into the converter front end.

All ADC specifications above are synthetic instructional models; commercial silicon qualification and clinical monitor certification lie outside course scope.
