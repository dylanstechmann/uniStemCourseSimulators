# Coupled Sampling, Anti-Aliasing Attenuation, Group Delay, and Digital Filter Trade-Offs

**Course:** Signals and Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational hardware or medical-device claims.

## 1. Coupled Signal-Chain Architecture and Competing Physical Constraints

In a practical mixed-signal acquisition chain, an analog anti-aliasing Butterworth filter (order $N$, $-3\text{ dB}$ cutoff $f_c$) precedes a uniform sampler at rate $f_s$, which feeds a zero-order hold (ZOH) or discrete symmetric $M_{\text{tap}}$ FIR stage and an $N_{\text{FFT}}$-point spectral analyzer. Tuning any single parameter triggers immediate cross-domain penalties across five coupled algebraic relations:

1. **Passband Droop at Signal Edge $f_{\text{pb}}$:**
   $$D_{\text{pb}} = 10\log_{10}\!\left(1 + \left(\frac{f_{\text{pb}}}{f_c}\right)^{2N}\right) \quad [\text{dB}].$$
2. **First-Image Anti-Aliasing Attenuation at $f_{\text{img}} = f_s - f_{\text{pb}}$:**
   Any unattenuated energy above $f_s - f_{\text{pb}}$ folds directly back inside the desired passband $[0, f_{\text{pb}}]$:
   $$A_{\text{AA}} = 10\log_{10}\!\left(1 + \left(\frac{f_s - f_{\text{pb}}}{f_c}\right)^{2N}\right) \quad [\text{dB}].$$
3. **Combined Analog Filter + ZOH Low-Frequency Group Delay:**
   $$\tau_{\text{analog}} = \frac{1}{2\pi f_c \sin(\pi / (2N))} + \frac{1}{2 f_s} \quad [\text{s}].$$
4. **Total Chain Group Delay (Analog + ZOH + Symmetric $M_{\text{tap}}$ FIR):**
   $$\tau_{\text{tot}} = \tau_{\text{analog}} + \frac{M_{\text{tap}} - 1}{2 f_s} \quad [\text{s}].$$
5. **DFT Frequency Resolution:**
   $$\Delta f = \frac{f_s}{N_{\text{FFT}}} \quad [\text{Hz}].$$

## 2. Sensitivity Trade-Offs Across Coupled Levers

Inspecting the five equations reveals sharp architectural tensions:
- **Lowering $f_c$** strengthens image rejection $A_{\text{AA}}$, but simultaneously increases passband droop $D_{\text{pb}}$ at $f_{\text{pb}}$ and inflates analog group delay $\tau_{\text{analog}} \propto 1/f_c$.
- **Raising Butterworth order $N$** sharpens the transition slope between $f_{\text{pb}}$ and $f_s - f_{\text{pb}}$, yet increases phase dispersion and pushes low-frequency delay up via $1/\sin(\pi/(2N)) \approx 2N/\pi$.
- **Increasing sample rate $f_s$** widens the guard band $f_s - f_{\text{pb}}$, dramatically boosting $A_{\text{AA}}$ while shrinking ZOH and FIR latency $\propto 1/f_s$; however, holding bin resolution $\Delta f$ constant forces $N_{\text{FFT}}$ to scale proportionally with $f_s$, increasing buffer memory and FFT compute cost.

## 3. Worked Example: Evaluating a Coupled Five-Equation Signal Chain

Consider a synthetic telemetry chain with $f_c = 400.0\text{ Hz}$, $N = 4$, $f_{\text{pb}} = 260.0\text{ Hz}$, $f_s = 2000.0\text{ Hz}$, $M_{\text{tap}} = 9$ FIR taps, and $N_{\text{FFT}} = 256$:

1. **Passband Droop:** $f_{\text{pb}}/f_c = 0.65$, giving $D_{\text{pb}} = 10\log_{10}(1 + 0.65^8) = 0.1362\text{ dB}$.
2. **Image Attenuation:** $f_{\text{img}} = 2000 - 260 = 1740\text{ Hz}$, so $(1740 / 400)^8 = 4.35^8 = 127{,}547$ and $A_{\text{AA}} = 10\log_{10}(127{,}548) = 51.057\text{ dB}$.
3. **Analog + ZOH Delay:** $\tau_{\text{BW}}(0) = \frac{1}{2\pi(400)\sin(\pi/8)} = 1.0398\text{ ms}$, plus ZOH delay $0.5 / 2000 = 0.2500\text{ ms}$, yielding $\tau_{\text{analog}} = 1.2898\text{ ms}$.
4. **Total Chain Delay:** Adding FIR delay $(9 - 1)/(2 \times 2000) = 2.0000\text{ ms}$ gives $\tau_{\text{tot}} = 3.2898\text{ ms}$.
5. **DFT Resolution:** $\Delta f = 2000 / 256 = 7.8125\text{ Hz}$.

## 4. Model Assumptions and Scope Boundaries

Low-frequency Butterworth group delay $\tau_{\text{BW}}(0)$ underestimates peak delay near the corner frequency $f_c$, where high-order poles produce resonant delay peaking. All parameters are synthetic teaching budgets and make no hardware timing, regulatory RF emission, or clinical instrumentation claims.
