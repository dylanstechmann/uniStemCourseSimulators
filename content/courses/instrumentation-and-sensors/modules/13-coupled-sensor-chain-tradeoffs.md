# Coupled Transducer-to-ADC Chain Trade-Offs

**Course:** Instrumentation and Sensors (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory clearance, or commercial claims.

## 1. Coupled Five-Constraint Sensor Chain Equations

Engineering a complete measurement channel—from physical bridge transducer through instrumentation amplifier, low-pass anti-aliasing filter, and uniform ADC—exposes tight parameter couplings where improving one metric degrades another. Consider a full-bridge strain transducer ($R_b$, $G_F$, thermal conductance $G_{\text{th}}$) excited by $V_{\text{ex}}$, amplified by $G_{\text{INA}}$ (input noise $e_{n,\text{amp}}$, rejection $\text{CMRR}_{\text{dB}}$), filtered by a 2nd-order Butterworth filter ($f_c$), and digitized at rate $f_s$ by an $N$-bit ADC ($V_{\text{FSR}}$):

1. **Amplified full-scale signal:** $V_{\text{out,fs}} = V_{\text{ex}}\,G_F\,(\varepsilon_{\text{fs}} \times 10^{-6})\,G_{\text{INA}}$ must fit inside linear rail headroom.
2. **Output-referred common-mode error:** $V_{\text{cm,err}} = G_{\text{INA}} V_{\text{cm}} / 10^{\text{CMRR}_{\text{dB}}/20}$.
3. **Total output-referred RMS noise:** Combines amplified analog noise with ADC quantization noise in quadrature:
   $$V_{n,\text{tot}} = \sqrt{G_{\text{INA}}^2\left(4 k_B T R_b + e_{n,\text{amp}}^2\right)\left(\frac{\pi}{2} f_c\right) + \frac{(V_{\text{FSR}}/2^N)^2}{12}}.$$
4. **Alias stopband attenuation:** $A_{\text{alias}} = \left[1 + \left(\frac{f_s - f_{\text{sig}}}{f_c}\right)^4\right]^{-1/2}$ at the first fold-back edge $f_s - f_{\text{sig}}$.
5. **Bridge self-heating:** $\Delta T_{\text{sh}} = (V_{\text{ex}}/2)^2 / (R_b G_{\text{th}})$.

## 2. Coupled vs. Decoupled Sensitivity Levers

Understanding which design knobs are **coupled** versus **decoupled** prevents futile tuning loops:
- **Raising $G_{\text{INA}}$:** Improves immunity against ADC quantization noise $e_q$ (raising quantization-limited SNR), yet leaves the *input-referred* signal-to-thermal-noise ratio unchanged while pushing $V_{\text{out,fs}}$ and $V_{\text{cm,err}}$ upward toward rail clipping.
- **Raising $V_{\text{ex}}$:** Genuinely raises transducer SNR relative to fixed amplifier thermal noise ($V_{\text{out,fs}} \propto V_{\text{ex}}$), but simultaneously raises self-heating quadratically ($\Delta T_{\text{sh}} \propto V_{\text{ex}}^2$) and increases common-mode bias $V_{\text{cm}} = V_{\text{ex}}/2$.
- **Raising $f_s$ (oversampling) or lowering $f_c$:** Directly tightens alias rejection $A_{\text{alias}}$ without touching headroom $V_{\text{out,fs}}$, common-mode error $V_{\text{cm,err}}$, or bridge self-heating $\Delta T_{\text{sh}}$—providing a cleanly decoupled lever for fixing an isolated anti-aliasing failure!

## 3. Worked Example: Synthetic Sensor-Chain Sensitivity Audit

Evaluate a synthetic channel with $V_{\text{ex}} = 5.00\text{ V}$, $G_F = 2.00$, $\varepsilon_{\text{fs}} = 1200\ \mu\varepsilon$, $G_{\text{INA}} = 300$, $V_{\text{cm}} = 2.50\text{ V}$, $\text{CMRR}_{\text{dB}} = 106\text{ dB}$, $R_b = 350\ \Omega$, $e_{n,\text{amp}} = 10.0\text{ nV}/\sqrt{\text{Hz}}$, $f_c = 800\text{ Hz}$, $f_s = 12{,}000\text{ Hz}$, $f_{\text{sig}} = 400\text{ Hz}$, $V_{\text{FSR}} = 5.00\text{ V}$, and $N = 14$ at $T = 300\text{ K}$:
1. **Headroom and CM error:** $V_{\text{out,fs}} = 5.00 \times 2.00 \times 0.00120 \times 300 = 3.600\text{ V}$, and $V_{\text{cm,err}} = \frac{300 \times 2.50}{10^{5.3}} = 3.759\text{ mV}$.
2. **Quadrature noise and SNR:** Input noise density is $\sqrt{4 k_B(300)(350) + (10^{-8})^2} = 10.29\text{ nV}/\sqrt{\text{Hz}}$. Over $\text{ENBW} = \frac{\pi}{2}(800) = 1256.6\text{ Hz}$, amplified analog RMS noise is $300 \times 10.29\times 10^{-9}\sqrt{1256.6} = 109.4\ \mu\text{V}$, combined with $e_q = 305.2/\sqrt{12} = 88.09\ \mu\text{V}$ to give $V_{n,\text{tot}} = 140.5\ \mu\text{V}$. For a full-scale sine ($V_{\text{sig,rms}} = 3.600 / (2\sqrt{2}) = 1.273\text{ V}$), dynamic SNR reaches $20\log_{10}(1.273 / 1.405\times 10^{-4}) = 79.14\text{ dB}$.
3. **Alias rejection:** $A_{\text{alias}} = \left[1 + (11{,}600 / 800)^4\right]^{-1/2} = 4.756 \times 10^{-3}$ ($-46.45\text{ dB}$).

## 4. Model Assumptions and Scope Boundaries

This algebraic budget omits $1/f$ flicker noise, ADC integral nonlinearity, and high-frequency CMRR roll-off above the INA internal dominant pole. All component specifications are synthetic pedagogical values with no medical-device regulatory claim or clinical safety certification.
