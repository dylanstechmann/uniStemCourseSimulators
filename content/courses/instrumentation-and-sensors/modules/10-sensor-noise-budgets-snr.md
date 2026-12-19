# Sensor Noise Budgets: Thermal, Shot, 1/f Flicker, and SNR Floors

**Course:** Instrumentation and Sensors (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory clearance, or commercial claims.

## 1. Fundamental Electronic Noise Sources and Quadrature Addition

Every physical transducer and amplifier operates above an irreducible floor of stochastic voltage and current fluctuations. Predicting the minimum detectable measurand requires tracking three statistically independent noise mechanisms in power spectral density (PSD) units [$\text{V}^2/\text{Hz}$ or $\text{A}^2/\text{Hz}$] before integrating across filter bandwidth:

1. **Johnson–Nyquist thermal noise:** Equilibrium thermal agitation of charge carriers in any resistive element $R$ at absolute temperature $T$ produces white one-sided voltage PSD $S_{v,R}(f) = 4 k_B T R$ (RMS density $e_{n,R} = \sqrt{4 k_B T R}$, or Norton current density $i_{n,R} = \sqrt{4 k_B T / R}$). At $T = 300\text{ K}$, $4 k_B T = 1.6568 \times 10^{-20}\text{ J}$, so a $10\text{ k}\Omega$ resistor contributes $12.87\text{ nV}/\sqrt{\text{Hz}}$. Purely reactive lossless capacitors and inductors generate zero thermal noise of their own, though they shape the bandwidth over which resistive noise is integrated.
2. **Quantum shot noise:** Discrete charge $q$ crossing a potential barrier (photodiode junction, bipolar base current, vacuum tube) produces white current PSD $S_{i,\text{shot}} = 2 q I_{\text{dc}}$, independent of temperature.
3. **$1/f$ (flicker) noise:** Carrier trapping and release at semiconductor oxide defects and resistive contact boundaries generates pink noise whose power density scales inversely with frequency below the **flicker corner frequency** $f_{\text{corner}}$: $S_v(f) = e_{n,w}^2\,(1 + f_{\text{corner}} / f)$.

When a source resistance $R_s$ feeds an amplifier characterized by uncorrelated input voltage noise $e_{n,\text{amp}}$ and input current noise $i_{n,\text{amp}}$, total input-referred white noise density sums in quadrature:

$$e_{n,\text{tot}} = \sqrt{e_{n,\text{amp}}^2 + (i_{n,\text{amp}} R_s)^2 + 4 k_B T R_s}.$$

Minimizing the **Noise Factor** $F = e_{n,\text{tot}}^2 / (4 k_B T R_s)$ with respect to $R_s$ yields $\frac{dF}{dR_s} = \frac{1}{4 k_B T}\!\left(-\frac{e_{n,\text{amp}}^2}{R_s^2} + i_{n,\text{amp}}^2\right) = 0$, pinpointing the optimum noise-matching source resistance $R_{\text{opt}} = e_{n,\text{amp}} / i_{n,\text{amp}}$. Expressing $F$ in decibels gives the **Noise Figure** $\text{NF} = 10\log_{10}(F)$: an ideal noiseless amplifier has $F = 1$ ($\text{NF} = 0\text{ dB}$), while an amplifier whose noise power equals the source's thermal noise has $F = 2$ ($\text{NF} = 3.01\text{ dB}$).

## First-Principles Derivation

### Friis Cascaded Noise-Factor Formula

Real measurement chains cascade multiple stages—a low-noise preamplifier (available power gain $G_1$, noise factor $F_1$), followed by a programmable-gain stage ($G_2, F_2$), anti-aliasing filter ($G_3, F_3$), and ADC driver. To derive the composite noise factor $F_{\text{tot}}$ of a two-stage cascade fed by source thermal noise power $N_s = k_B T_0 B$ (at standard reference temperature $T_0 = 290\text{–}300\text{ K}$), note that by definition of single-stage noise factor $F_i = \frac{\text{SNR}_{\text{in},i}}{\text{SNR}_{\text{out},i}} = \frac{G_i N_s + N_{\text{add},i}}{G_i N_s}$, the internal noise power added by stage $i$ referred to its own output is:

$$N_{\text{add},i} = (F_i - 1)\,G_i N_s.$$

Tracing total output noise power through Stage 1 into Stage 2:
- Stage 1 delivers output noise power $N_{o1} = G_1 N_s + N_{\text{add},1} = F_1 G_1 N_s$.
- Stage 2 amplifies $N_{o1}$ by its gain $G_2$ and adds its own internal output noise $N_{\text{add},2} = (F_2 - 1)\,G_2 N_s$, yielding total output noise power:
  $$N_{o,\text{tot}} = G_2(F_1 G_1 N_s) + (F_2 - 1)\,G_2 N_s = G_1 G_2 N_s\!\left(F_1 + \frac{F_2 - 1}{G_1}\right).$$

Dividing by the amplified source noise $G_1 G_2 N_s$ and extending inductively to $m$ stages produces the **Friis cascaded noise-factor formula**:

$$F_{\text{tot}} = F_1 + \frac{F_2 - 1}{G_1} + \frac{F_3 - 1}{G_1 G_2} + \dots + \frac{F_m - 1}{G_1 G_2 \cdots G_{m-1}}, \qquad \text{NF}_{\text{tot}} = 10\log_{10}(F_{\text{tot}}).$$

Two vital instrumentation rules follow immediately: (1) **first-stage gain $G_1$ suppresses every downstream noise contribution** by $1/G_1$, so low-noise design concentrates both lowest $F_1$ and high gain $G_1$ right at the sensor interface; (2) inserting a **passive lossy attenuator or long resistive cable** ($G_1 = 1/L < 1$, $F_1 = L$) *before* the preamplifier multiplies downstream noise by $L$, permanently degrading $\text{NF}_{\text{tot}}$ by $+10\log_{10}(L)\text{ dB}$!

### Equivalent Noise Bandwidth (ENBW) for a First-Order RC Filter

Real filters roll off smoothly rather than truncating like brick walls, allowing out-of-band noise tails to pass through. The **Equivalent Noise Bandwidth** $\Delta f_{\text{ENBW}}$ is the bandwidth of an ideal brick-wall filter of peak passband gain $H_0$ that transmits the exact same total white noise variance:

$$\Delta f_{\text{ENBW}} \equiv \frac{1}{|H_0|^2}\int_0^\infty |H(f)|^2\,df.$$

For a first-order RC low-pass filter with $-3\text{ dB}$ corner $f_{-3\text{dB}} = f_c = 1 / (2\pi R C)$, the squared transfer magnitude is $|H(f)|^2 / |H_0|^2 = \frac{1}{1 + (f / f_c)^2}$. Substituting dimensionless variable $u = f / f_c$ ($df = f_c\,du$) evaluates the integral in closed form:

$$\Delta f_{\text{ENBW}} = f_c \int_0^\infty \frac{du}{1 + u^2} = f_c\,\Big[\arctan(u)\Big]_0^\infty = f_c\!\left(\frac{\pi}{2} - 0\right) = \frac{\pi}{2}\,f_{-3\text{dB}} \approx 1.5708\,f_{-3\text{dB}}.$$

Thus a single-pole RC filter passes $57.1\%$ more white noise power ($25.3\%$ higher RMS noise voltage) than its nominal $-3\text{ dB}$ bandwidth suggests! For an $N$-th order Butterworth filter, $\Delta f_{\text{ENBW}} = \frac{\pi / (2N)}{\sin(\pi / (2N))}\,f_c$, tightening rapidly toward brick-wall unity: $1.1107\,f_c$ ($N = 2$), $1.0472\,f_c$ ($N = 3$), and $1.0262\,f_c$ ($N = 4$).

### Total RMS Noise Integration Across Johnson, Shot, and $1/f$ Flicker Spectra

Combining white thermal/shot/amplifier density $S_{v,\text{white}} = 4 k_B T R_s + e_{n,\text{amp}}^2 + (i_{n,\text{amp}} R_s)^2 + (2 q I_{\text{dc}}) R_s^2$ with a $1/f$ flicker component parameterized by corner frequency $f_{\text{corner}}$ yields total PSD $S_v(f) = S_{v,\text{white}}\,(1 + f_{\text{corner}} / f)$. Integrating over a passband $[f_L, f_H]$ (where $f_L \approx 1 / (2 T_{\text{obs}})$ is set by observation window $T_{\text{obs}}$ and $f_H = \Delta f_{\text{ENBW}}$):

$$V_{n,\text{rms}}^2 = \int_{f_L}^{f_H} S_{v,\text{white}}\!\left(1 + \frac{f_{\text{corner}}}{f}\right) df = S_{v,\text{white}}\!\left[(f_H - f_L) + f_{\text{corner}}\,\ln\!\left(\frac{f_H}{f_L}\right)\right].$$

Taking the square root gives $V_{n,\text{rms}} = e_{n,w}\sqrt{(f_H - f_L) + f_{\text{corner}}\ln(f_H / f_L)}$. Notice the deep **logarithmic flicker trap**: every decade down in $f_L$ contributes identical $1/f$ noise variance $e_{n,w}^2 f_{\text{corner}} \ln(10)$, so extending DC averaging time $T_{\text{obs}}$ shrinks white noise as $T_{\text{obs}}^{-1/2}$ yet slowly *increases* integrated $1/f$ baseline wander—motivating chopper stabilization and AC lock-in modulation.

## Quantitative Scaling & Regime Comparison

| Noise Regime / Filter Stage | Governing Expression | Spectral Shape | Bandwidth / Gain Scaling | Primary Low-Noise Design Rule |
| --- | --- | --- | --- | --- |
| Johnson–Nyquist thermal | $S_v = 4 k_B T R$ | White (flat) | $V_{\text{rms}} \propto \sqrt{R T B}$ | Keep source & feedback $R$ no larger than needed |
| Quantum shot noise | $S_i = 2 q I_{\text{dc}}$ | White (flat) | $I_{\text{rms}} \propto \sqrt{I_{\text{dc}} B}$ | Suppress dark/leakage current; narrow $B$ |
| $1/f$ flicker noise | $S_v = e_{n,w}^2 (f_{\text{corner}} / f)$ | Pink ($-10\text{ dB/dec}$) | $\propto \sqrt{\ln(f_H / f_L)}$ | Modulate signal above $f_{\text{corner}}$ or use zero-drift amp |
| 1-pole vs. 2-pole Butterworth | $\text{ENBW} = 1.571\,f_c$ vs. $1.111\,f_c$ | $-20$ vs. $-40\text{ dB/dec}$ | $1.57\times$ vs. $1.11\times$ noise power | Higher filter order trims out-of-band noise tail |
| Optimum impedance match | $R_{\text{opt}} = e_{n,\text{amp}} / i_{n,\text{amp}}$ | Minimum NF point | BJT low $R_{\text{opt}}$; CMOS/JFET high $R_{\text{opt}}$ | Choose BJT for $<1\text{ k}\Omega$, JFET/CMOS for $>50\text{ k}\Omega$ |
| Friis cascade ($G_1 \gg 1$) | $F_{\text{tot}} = F_1 + (F_2 - 1)/G_1$ | Stage-1 dominated | Downstream noise reduced by $G_1$ | Place lowest-NF, high-gain LNA right at transducer |

## 3. Worked Example: Synthetic Front-End Noise Budget and Friis Cascade

Suppose an $R_s = 20.0\text{ k}\Omega$ sensor at $T = 300\text{ K}$ feeds an amplifier with $e_{n,\text{amp}} = 10.0\text{ nV}/\sqrt{\text{Hz}}$ and $i_{n,\text{amp}} = 0.50\text{ pA}/\sqrt{\text{Hz}}$ followed by a 1-pole low-pass filter at $f_c = 1.00\text{ kHz}$:

1. **Optimum impedance match:** $R_{\text{opt}} = (10.0 \times 10^{-9}) / (0.50 \times 10^{-12}) = 20.0\text{ k}\Omega$ (exact match to $R_s$!).
2. **Noise density and Noise Figure:** $4 k_B T R_s = 3.314 \times 10^{-16}\text{ V}^2/\text{Hz}$, $e_{n,\text{amp}}^2 = 1.00 \times 10^{-16}$, and $(i_{n,\text{amp}} R_s)^2 = 1.00 \times 10^{-16}$, yielding $e_{n,\text{tot}} = \sqrt{5.314 \times 10^{-16}} = 23.05\text{ nV}/\sqrt{\text{Hz}}$, noise factor $F_1 = 5.314 / 3.314 = 1.603$, and $\text{NF}_1 = 10\log_{10}(1.603) = 2.05\text{ dB}$.
3. **1-pole RMS noise:** $\Delta f_{\text{ENBW}} = \frac{\pi}{2}(1000) = 1570.8\text{ Hz}$, giving $V_{n,\text{rms}} = 23.05 \times 10^{-9}\sqrt{1570.8} = 0.9136\ \mu\text{V}$.
4. **Friis cascade check:** If this LNA provides power gain $G_1 = 20.0$ ($13.0\text{ dB}$) into a second stage with $\text{NF}_2 = 10.0\text{ dB}$ ($F_2 = 10.0$), overall noise factor is $F_{\text{tot}} = 1.603 + (10.0 - 1)/20.0 = 2.053$ ($\text{NF}_{\text{tot}} = 3.12\text{ dB}$)—just $+1.07\text{ dB}$ above Stage 1 despite the noisy second stage.

## Model Breakdown & Hardware Confounders

Real front-end noise floors frequently exceed white-plus-$1/f$ predictions due to hardware mechanisms absent from textbook formulas:

- **Excess resistor current noise (thick-film carbon/ceramic):** Carrying DC bias current through thick-film resistors generates current-dependent $1/f$ excess noise ($0.5\text{–}5\ \mu\text{V/V}$ per decade) far above Johnson noise; metal-foil or thin-film resistors are required in precision bridge arms.
- **Popcorn (random telegraph) noise and switching spurs:** Individual lattice traps in miniature CMOS transistors cause abrupt discrete step jumps in input offset, while DC–DC switching regulators inject narrowband harmonic tones that violate smooth PSD integrals.
- **Correlated amplifier voltage and current noise:** At high frequencies where input transistor capacitance couples channel thermal noise back to the gate, $e_{n,\text{amp}}$ and $i_{n,\text{amp}}$ become partially correlated, adding a cross-term $2\rho_n e_n i_n R_s$.
- **Out-of-band noise aliasing:** Broadband front-end noise above $f_s / 2$ that is not attenuated prior to an ADC folds directly into the digital baseband, inflating measured noise well above the nominal passband calculation.

All noise parameters above are synthetic instructional models; clinical EEG/MEG instrumentation specifications and commercial EMI compliance certifications lie outside course scope.
