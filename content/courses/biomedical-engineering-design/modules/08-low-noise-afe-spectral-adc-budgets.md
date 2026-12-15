# Low-Noise Analog Front-Ends, Noise Spectral Integration, and ADC Quantization Budgets

**Course:** Biomedical Engineering Design (partial version 0.1.0; unreviewed and formative-only). **Status:** original quantitative design instruction; excludes clinical trials, regulatory submissions, and human dosing.

## 1. Input-Referred Front-End Noise Spectral Density

Weak physiological or optical transducer signals (microvolts to millivolts) require low-noise analog front-ends (AFEs) whose input-referred noise floor stays well below target signal amplitude. Across a flat passband, three uncorrelated white-noise mechanisms add in power (mean-square): amplifier input voltage noise density $e_n$ ($\text{V}/\sqrt{\text{Hz}}$), Johnson-Nyquist thermal noise from source resistance $R_s$ ($4 k_B T R_s$), and amplifier input current noise $i_n R_s$:

$$S_v = e_n^2 + 4\,k_B\,T\,R_s + (i_n\,R_s)^2 \quad [\text{V}^2/\text{Hz}].$$

When bandwidth is limited by a first-order low-pass filter with $-3\text{ dB}$ corner $f_{-3\text{dB}}$, integrating $|H(f)|^2 = 1 / (1 + (f/f_{-3\text{dB}})^2)$ from $0$ to $\infty$ defines the equivalent brick-wall noise bandwidth $B_n = \frac{\pi}{2} f_{-3\text{dB}}$. Total white input-referred RMS noise becomes:

$$v_{n,\text{rms}} = \sqrt{S_v\,B_n} = \sqrt{\left[e_n^2 + 4\,k_B\,T\,R_s + (i_n\,R_s)^2\right]\left(\frac{\pi}{2}f_{-3\text{dB}}\right)}.$$

At very low frequencies below the $1/f$ corner $f_c$, flicker noise contributes an additional logarithmic variance term $e_{1/f}^2 f_c \ln(f_H / f_L)$, which instrumentation designers mitigate using chopper stabilization or AC excitation.

## 2. ADC Quantization Noise, SNR, and ENOB

After amplification by gain $G$, an $N$-bit analog-to-digital converter (ADC) spanning full-scale voltage $V_{\text{FS}}$ resolves a minimum step (1 LSB) referred to the AFE input of:

$$\Delta_{\text{in}} = \frac{V_{\text{FS}}}{G\,2^N}, \qquad \sigma_{q,\text{in}} = \frac{\Delta_{\text{in}}}{\sqrt{12}}.$$

Well-balanced instrumentation keeps $\sigma_{q,\text{in}} \ll v_{n,\text{rms}}$ so quantization does not dominate the noise floor. From measured signal-to-noise-and-distortion ratio $\text{SINAD}_{\text{dB}}$ (in dB), the ADC's effective number of bits is:

$$\text{ENOB} = \frac{\text{SINAD}_{\text{dB}} - 1.76}{6.02}.$$

## 3. Anti-Aliasing Margin Before Sampling

Any out-of-band noise or interference above the Nyquist frequency $f_s / 2$ folds back into $[0, f_s/2]$ upon sampling. An $n$-pole Butterworth anti-aliasing filter with corner $f_{-3\text{dB}}$ provides approximately $20 n \log_{10}((f_s - f_{\text{sig}})/f_{-3\text{dB}})\text{ dB}$ of attenuation at the first alias frequency $f_s - f_{\text{sig}}$.

## 4. Worked Example: Bioinstrumentation AFE and ADC Noise Budget

Consider an AFE with $e_n = 12.0\text{ nV}/\sqrt{\text{Hz}}$, $i_n = 0.20\text{ pA}/\sqrt{\text{Hz}}$, $R_s = 25.0\text{ k}\Omega$ at $T = 300\text{ K}$ ($k_B = 1.380649 \times 10^{-23}\text{ J/K}$), first-order cutoff $f_{-3\text{dB}} = 200\text{ Hz}$, gain $G = 500$, and a 16-bit ADC with $V_{\text{FS}} = 5.00\text{ V}$:

1. **White noise PSD terms:**
   $$e_n^2 = 1.440 \times 10^{-16}, \quad 4 k_B T R_s = 4.142 \times 10^{-16}, \quad (i_n R_s)^2 = (5.0 \times 10^{-9})^2 = 0.250 \times 10^{-16}\text{ V}^2/\text{Hz}.$$
   Summing gives $S_v = 5.832 \times 10^{-16}\text{ V}^2/\text{Hz}$ ($24.15\text{ nV}/\sqrt{\text{Hz}}$).
2. **Input-referred RMS noise:** With $B_n = \frac{\pi}{2}(200) = 314.16\text{ Hz}$:
   $$v_{n,\text{rms}} = \sqrt{5.832 \times 10^{-16} \times 314.16} = 0.4280\ \mu\text{V}_{\text{rms}}.$$
3. **Input-referred ADC quantization noise:** $\Delta_{\text{in}} = \frac{5.00}{500 \times 65536} = 0.1526\ \mu\text{V}$, so $\sigma_{q,\text{in}} = 0.04405\ \mu\text{V}_{\text{rms}} \ll v_{n,\text{rms}}$.

## 5. Model Assumptions and Scope Boundaries

The $B_n = (\pi/2) f_{-3\text{dB}}$ integral applies specifically to single-pole roll-off; higher-order filters approach $B_n \to f_{-3\text{dB}}$ as order $n \to \infty$. Flicker noise and ADC differential nonlinearity are neglected unless explicitly added. All budgets here model synthetic benchtop electronics.
