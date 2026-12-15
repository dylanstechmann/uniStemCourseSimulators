# Analog-to-Digital Conversion: Quantization, ENOB, Aperture Jitter, and Settling

**Course:** Instrumentation and Sensors (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory clearance, or commercial claims.

## 1. Uniform Quantization, ENOB, and Oversampling Gain

An $N$-bit uniform Analog-to-Digital Converter (ADC) maps a full-scale input voltage span $V_{\text{FSR}} = V_{\text{ref}+} - V_{\text{ref}-}$ onto $2^N$ discrete codes separated by one least significant bit $\text{LSB} = V_{\text{FSR}} / 2^N$. Modeling ideal rounding error as uniformly distributed over $[-\text{LSB}/2, +\text{LSB}/2]$ gives RMS quantization noise $e_q = \text{LSB} / \sqrt{12}$. For a full-scale sinusoidal input of peak amplitude $V_{\text{FSR}}/2$ (RMS $V_{\text{FSR}} / (2\sqrt{2})$), the ideal signal-to-quantization-noise ratio is:

$$\text{SNR}_{\text{ideal}} = 20\log_{10}\!\left(\frac{V_{\text{FSR}}/(2\sqrt{2})}{V_{\text{FSR}}/(2^N\sqrt{12})}\right) = 6.02\,N + 1.76\text{ dB}.$$

Real converters suffer harmonic distortion, thermal front-end noise, and differential/integral nonlinearity ($\text{DNL}, \text{INL}$; $|\text{DNL}| < 1\text{ LSB}$ guarantees no missing codes). Combining all noise and distortion into $\text{SINAD}$ defines the **Effective Number of Bits (ENOB)**:

$$\text{ENOB} = \frac{\text{SINAD} - 1.76}{6.02}.$$

Sampling at an oversampling ratio $\text{OSR} = f_s / (2 B)$ above twice the signal bandwidth $B$ spreads white quantization noise across $[0, f_s/2]$; digital decimation filtering to $B$ adds $+10\log_{10}(\text{OSR})\text{ dB}$ ($+3.01\text{ dB}$ or $+0.5\text{ effective bit}$ per doubling of $\text{OSR}$). Meanwhile, exciting a bridge and ADC reference from the **same** $V_{\text{ref}}$ creates a ratiometric loop in which slow reference drift cancels out identically.

## 2. Aperture Jitter Ceilings and Multiplexed Acquisition Settling

Clock edge uncertainty $t_{j,\text{rms}}$ causes sampling-time voltage error proportional to signal slew rate. For a full-scale sine wave at frequency $f_{\text{in}}$, aperture jitter caps achievable SNR regardless of bit resolution:

$$\text{SNR}_{\text{jitter}} = -20\log_{10}\!\left(2\pi\,f_{\text{in}}\,t_{j,\text{rms}}\right).$$

When a multiplexer switches between channels with a full-scale step before a Switched-Capacitor SAR ADC ($C_{\text{sh}}$ driven through switch-plus-source resistance $R_{\text{mux}}$), the internal sampling capacitor must settle within $0.5\text{ LSB}$ during acquisition time $t_{\text{acq}}$ to avoid inter-channel crosstalk memory:

$$e^{-t_{\text{acq}} / \tau_{\text{mux}}} \le \frac{1}{2^{N+1}} \implies t_{\text{acq}} \ge (N + 1)\ln(2)\,\tau_{\text{mux}}, \qquad \tau_{\text{mux}} = R_{\text{mux}} C_{\text{sh}}.$$

## 3. Worked Example: Synthetic 14-Bit SAR ADC Audit

Suppose a 14-bit ADC operates with $V_{\text{FSR}} = 4.096\text{ V}$, $\text{SINAD} = 77.0\text{ dB}$ at $f_{\text{in}} = 50.0\text{ kHz}$, clock jitter $t_{j,\text{rms}} = 200\text{ ps} = 2.00 \times 10^{-10}\text{ s}$, and multiplexer time constant $\tau_{\text{mux}} = 50.0\text{ ns}$:
1. **Quantization step and RMS noise:** $\text{LSB} = 4.096 / 2^{14} = 250.0\ \mu\text{V}$, and $e_q = 250.0 / \sqrt{12} = 72.17\ \mu\text{V}$.
2. **ENOB and jitter ceiling:** $\text{ENOB} = (77.0 - 1.76)/6.02 = 12.50\text{ bits}$, while aperture jitter alone limits SNR to $-20\log_{10}(2\pi \times 5.00\times 10^4 \times 2.00\times 10^{-10}) = 84.04\text{ dB}$.
3. **Multiplexed settling time:** Reaching $0.5\text{ LSB}$ at 14 bits requires $t_{\text{acq}} \ge (14 + 1)\ln(2)(50.0\text{ ns}) = 519.9\text{ ns}$.

## 4. Model Assumptions and Scope Boundaries

Quantization noise whiteness requires signal activity spanning several LSBs at frequencies incommensurate with $f_s$; near-DC quiescent signals exhibit deterministic quantization steps unless dithered. All converter parameters are synthetic teaching specs with no commercial silicon qualification or clinical monitor certification.
