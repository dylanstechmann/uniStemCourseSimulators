# Op-Amp Nonidealities: Finite GBW, Slew Rate, Offset/Bias Currents, and Electronic Noise

**Course:** Analog Electronics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading; noise and offset calculations model stationary Gaussian sources in linear analog front ends and exclude medical diagnostic limits.

## 1. Finite Gain–Bandwidth, Slew Rate, and DC Error Budgets

Real internally compensated operational amplifiers deviate from ideal infinite-gain blocks along three coupled axes: finite small-signal gain–bandwidth product ($\text{GBW}$), finite large-signal slew rate ($\text{SR}$), and nonzero DC input offset voltage ($V_{OS}$) plus input bias currents ($I_{B+}, I_{B-}$).

For DC accuracy, bias currents flowing through source and feedback resistances generate output offset even when $V_{OS} = 0$. In an inverting or non-inverting topology whose inverting input sees parallel resistance $R_p = R_1 \parallel R_f$, placing a matching compensation resistor $R_c = R_p$ in series with the non-inverting input cancels the common-mode bias current $I_B = (I_{B+} + I_{B-})/2$, leaving only the much smaller difference current $I_{OS} = |I_{B+} - I_{B-}|$:

$$\left|V_{O,\text{err,max}}\right| = \left(1 + \frac{R_f}{R_1}\right)\left(\left|V_{OS}\right| + I_{OS} R_p\right) \qquad (\text{with } R_c = R_1 \parallel R_f).$$

Notice that the prefactor multiplying both $V_{OS}$ and $I_{OS} R_p$ is the **noise gain** $\text{NG} = 1 + R_f / R_1$, regardless of whether the input signal enters the inverting or non-inverting terminal.

## 2. Electronic Noise Mechanisms in Linear Front Ends

Random thermal agitation of charge carriers in any resistor $R$ at absolute temperature $T$ produces white Johnson–Nyquist voltage noise with one-sided power spectral density $S_v(f) = 4 k_B T R\text{ [V}^2/\text{Hz]}$ ($k_B = 1.380649 \times 10^{-23}\text{ J/K}$; at $300\text{ K}$, $4 k_B T = 1.6568 \times 10^{-20}\text{ J}$, giving $4.07\text{ nV}/\sqrt{\text{Hz}}$ for a $1.00\text{ k}\Omega$ resistor). Active op-amps contribute two equivalent input-referred sources: a voltage noise density $e_n(f)$ combining a flat white floor $e_{nw}$ with low-frequency flicker ($1/f$) noise characterized by corner frequency $f_{ce}$, and a current noise density $i_n(f)$ that converts into voltage noise $i_n R_s$ across source resistance $R_s$.

## First-Principles Derivation

### A. Gain–Bandwidth Product Trade-Off ($f_{-3\text{dB}} = \text{GBW} / \text{NG}$)

Model an internally Miller-compensated op-amp by its dominant single-pole open-loop transfer function $a(s) = \frac{a_0}{1 + s/\omega_a}$, whose unity-gain frequency (gain–bandwidth product) is $\omega_t = 2\pi\,\text{GBW} = a_0 \omega_a$ (for $a_0 \gg 1$). For an arbitrary resistive feedback stage with feedback fraction $\beta = \frac{R_1}{R_1 + R_f}$—defining **noise gain** $\text{NG} \equiv 1/\beta = 1 + R_f / R_1$—the closed-loop non-inverting transfer function is:

$$A_{\text{noninv}}(s) = \frac{a(s)}{1 + \beta a(s)} = \frac{\dfrac{a_0}{1 + s/\omega_a}}{1 + \dfrac{\beta a_0}{1 + s/\omega_a}} = \frac{a_0}{1 + \beta a_0 + s/\omega_a} = \frac{\dfrac{a_0}{1 + \beta a_0}}{1 + \dfrac{s}{\omega_a(1 + \beta a_0)}}.$$

For $\beta a_0 \gg 1$, the DC closed-loop gain converges to $1/\beta = \text{NG}$, and the closed-loop $-3\text{ dB}$ corner frequency equals:

$$f_{-3\text{dB}} = f_a\left(1 + \beta a_0\right) \approx \beta \left(a_0 f_a\right) = \frac{\text{GBW}}{\text{NG}} = \frac{\text{GBW}}{1 + R_f / R_1}.$$

Crucially, solving the inverting amplifier ($v_o / v_{\text{in}} = -\frac{R_f}{R_1}\cdot\frac{\beta a(s)}{1 + \beta a(s)}$) produces the **exact same denominator** $1 + \beta a(s)$! Consequently, an inverting gain of $-1$ ($R_f = R_1$, $\text{NG} = 2$) has *half* the closed-loop bandwidth of a unity-gain non-inverting buffer ($\text{NG} = 1$) built with the exact same op-amp.

### B. Full-Power Bandwidth from Slew-Rate Limit ($f_{\text{FPBW}} = \text{SR} / (2\pi V_p)$)

During large, rapid input steps, the input differential pair completely steers its entire tail current $I_{\text{tail}}$ into compensation capacitor $C_c$, bounding the maximum output voltage rate of change to the **slew rate**:

$$\text{SR} \equiv \max\left|\frac{dv_o}{dt}\right| = \frac{I_{\text{tail}}}{C_c}.$$

Now require the output to reproduce a distortion-free sinusoid $v_o(t) = V_p \sin(2\pi f t)$ of peak amplitude $V_p$. Differentiating with respect to time shows that maximum slope occurs at every zero crossing:

$$\max_t\left|\frac{dv_o}{dt}\right| = \max_t\left|2\pi f V_p \cos(2\pi f t)\right| = 2\pi f V_p.$$

Enforcing $2\pi f V_p \le \text{SR}$ proves the **full-power bandwidth** ceiling:

$$f_{\text{FPBW}} = \frac{\text{SR}}{2\pi V_p}.$$

Comparing $\text{GBW} = \frac{g_{m1}}{2\pi C_c}$ with $\text{SR} = \frac{I_{\text{tail}}}{C_c}$ (where each input transistor carries $I_D = I_{\text{tail}}/2$) links small-signal and large-signal speed directly:

$$\text{SR} = 2\pi\,\text{GBW}\,\frac{I_{\text{tail}}}{g_{m1}} = \begin{cases} 4\pi\,\text{GBW}\,V_T & (\text{BJT input pair}), \\[4pt] 2\pi\,\text{GBW}\,V_{ov1} & (\text{square-law MOSFET input pair}). \end{cases}$$

Because $V_{ov1} \gg 2 V_T$, MOSFET input stages naturally achieve higher slew rate per megahertz of GBW than un-degenerated BJT input pairs.

### C. Input-Referred Thermal, Current, and Flicker ($1/f$) Noise Integration

Model an amplifier coupled to equivalent source resistance $R_s$ (which includes $R_1 \parallel R_f$ plus any physical sensor resistance) with three statistically independent input-referred noise PSDs: amplifier voltage noise $e_n^2(f) = e_{nw}^2\left(1 + f_{ce}/f\right)$, current noise converted across $R_s$ as $i_n^2(f) R_s^2$ (neglecting current $1/f$ corner for clarity, so $i_n \approx i_{nw}$), and resistor Johnson–Nyquist noise $4 k_B T R_s$. Because uncorrelated random processes add in power (variance), the total one-sided input-referred noise PSD is:

$$S_{v,\text{in}}(f) = e_{nw}^2\left(1 + \frac{f_{ce}}{f}\right) + i_{nw}^2 R_s^2 + 4 k_B T R_s.$$

Passing this spectrum through a dominant single-pole closed-loop filter of normalized power transfer $|H(f)/A_0|^2 = \frac{1}{1 + (f/f_c)^2}$ (where $f_c = f_{-3\text{dB}}$) yields the total integrated input-referred mean-square noise voltage:

$$\overline{v_{n,\text{in}}^2} = \int_{f_L}^{\infty} \frac{e_{nw}^2 + i_{nw}^2 R_s^2 + 4 k_B T R_s}{1 + (f/f_c)^2}\,df + \int_{f_L}^{\infty} \frac{e_{nw}^2 f_{ce}}{f\left[1 + (f/f_c)^2\right]}\,df.$$

Evaluate both definite integrals in closed form (taking $f_L \ll f_c$):
1. **White-noise brickwall integral:** Substituting $u = f / f_c$ gives the universal first-order **equivalent noise bandwidth** $\Delta f_n$:
   $$\Delta f_n = \int_0^\infty \frac{df}{1 + (f/f_c)^2} = f_c \left[\arctan\!\left(\frac{f}{f_c}\right)\right]_0^\infty = \frac{\pi}{2} f_c \approx 1.5708\,f_c.$$
2. **Flicker ($1/f$) integral:** Using partial fractions $\frac{1}{f[1 + (f/f_c)^2]} = \frac{1}{f} - \frac{f}{f^2 + f_c^2}$ yields the exact antiderivative $\ln\!\left(\frac{f}{\sqrt{f^2 + f_c^2}}\right)$:
   $$\int_{f_L}^{\infty} \frac{df}{f\left[1 + (f/f_c)^2\right]} = \left[\ln\!\left(\frac{f}{\sqrt{f^2 + f_c^2}}\right)\right]_{f_L}^{\infty} = \ln\!\left(\frac{\sqrt{f_c^2 + f_L^2}}{f_L}\right) \approx \ln\!\left(\frac{f_c}{f_L}\right).$$

Combining both integrals yields the complete input-referred RMS noise voltage and total output noise:

$$\overline{v_{n,\text{in}}^2} = \left(e_{nw}^2 + i_{nw}^2 R_s^2 + 4 k_B T R_s\right)\frac{\pi}{2} f_c + e_{nw}^2 f_{ce}\ln\!\left(\frac{f_c}{f_L}\right), \qquad v_{n,\text{out,rms}} = \text{NG}\,\sqrt{\overline{v_{n,\text{in}}^2}}.$$

Finally, minimizing the white-noise figure $F(R_s) = 1 + \frac{e_{nw}^2 + i_{nw}^2 R_s^2}{4 k_B T R_s}$ with respect to $R_s$ ($\frac{dF}{dR_s} = 0$) identifies the **optimal noise-matching source resistance** $R_{s,\text{opt}} = e_{nw} / i_{nw}$ where amplifier voltage noise and current noise contribute equally!

## Quantitative Scaling & Regime Comparison

| Limiting Regime | Governing Metric / Condition | Dominant Output Behavior | Primary Design Lever |
| --- | --- | --- | --- |
| Small-signal GBW limit | $f > \text{GBW}/\text{NG}$, $2\pi f V_p < \text{SR}$ | Linear $-20\text{ dB/dec}$ amplitude roll-off | Lower $\text{NG}$ or choose higher-GBW op-amp |
| Large-signal slew limit | $f > f_{\text{FPBW}} = \text{SR}/(2\pi V_p)$ | Triangular distortion & harmonic clipping | Raise $I_{\text{tail}}/C_c$ or reduce swing $V_p$ |
| DC offset / bias error | $\text{NG}(|V_{OS}| + I_{OS} R_p)$ | Static output shift independent of frequency | Add $R_c = R_1 \parallel R_f$; lower $R_1, R_f$ |
| Low-$R_s$ voltage-noise limit | $R_s \ll e_{nw}^2/(4 k_B T)$ and $R_s \ll R_{s,\text{opt}}$ | Flat floor set by $e_{nw}$ (BJT inputs excel) | Pick low-$e_{nw}$ amplifier; limit $f_c$ |
| Mid-$R_s$ thermal limit | $e_{nw}^2/(4 k_B T) \ll R_s \ll 4 k_B T / i_{nw}^2$ | Source resistor $4 k_B T R_s$ dominates SNR | Minimize feedback $R_1 \parallel R_f$ and bandwidth |
| High-$R_s$ current-noise limit | $R_s \gg R_{s,\text{opt}} = e_{nw}/i_{nw}$ | Current noise $i_{nw} R_s$ dominates ($R_s$ linear) | Switch to CMOS/JFET input (fA/$\sqrt{\text{Hz}}$ $i_n$) |
| Low-frequency $1/f$ limit | $f_L \ll f_{ce}$ with narrow $f_c$ | Logarithmic drift $\propto e_{nw}\sqrt{f_{ce}\ln(f_c/f_L)}$ | Larger gate area $W L$ or auto-zero/chopper |

## 3. Worked Example: Synthetic Op-Amp Front-End Bandwidth, Slew, and Noise

Consider a synthetic non-inverting amplifier ($R_1 = 2.00\text{ k}\Omega$, $R_f = 18.0\text{ k}\Omega$, $T = 300\text{ K}$, $4 k_B T = 1.6568 \times 10^{-20}\text{ J}$) using an op-amp with $\text{GBW} = 10.0\text{ MHz}$, $\text{SR} = 6.00\text{ V}/\mu\text{s}$, and input-referred white voltage noise $e_{nw} = 8.00\text{ nV}/\sqrt{\text{Hz}}$ (neglecting $i_n$ and $1/f$ noise):

1. **Closed-loop bandwidth:** Noise gain $\text{NG} = 1 + 18.0/2.00 = 10.0$, giving $f_{-3\text{dB}} = \frac{10.0\text{ MHz}}{10.0} = 1.000\text{ MHz}$ and $\Delta f_n = \frac{\pi}{2}(1.000\text{ MHz}) = 1.5708\text{ MHz}$.
2. **Full-power bandwidth for $V_p = 2.50\text{ V}$:** $f_{\text{FPBW}} = \frac{6.00 \times 10^6\text{ V/s}}{2\pi(2.50\text{ V})} = 382.0\text{ kHz} < f_{-3\text{dB}}$ (slew-limited above $382\text{ kHz}$).
3. **Input-referred noise density:** $R_p = 2.00 \parallel 18.0 = 1.800\text{ k}\Omega$ adds $4 k_B T R_p = 2.982 \times 10^{-17}\text{ V}^2/\text{Hz}$ ($5.461\text{ nV}/\sqrt{\text{Hz}}$), yielding total input PSD $64.0 + 29.82 = 93.82 \times 10^{-18}\text{ V}^2/\text{Hz}$ ($9.686\text{ nV}/\sqrt{\text{Hz}}$).
4. **Output RMS noise:** $v_{n,\text{out,rms}} = 10.0 \times 9.686 \times 10^{-9}\sqrt{1.5708 \times 10^6} = 121.4\text{ }\mu\text{V}_{\text{rms}}$.

## Model Breakdown & Hardware Confounders

- **Second-order peaking inflates $\Delta f_n$:** When closed-loop phase margin drops below $60^\circ$, underdamped frequency peaking near $f_{-3\text{dB}}$ pushes the true equivalent noise bandwidth substantially above $\frac{\pi}{2} f_{-3\text{dB}}$ (reaching $> 2 f_{-3\text{dB}}$ near $\text{PM} = 35^\circ$).
- **Bias-cancellation resistor noise penalty:** Adding $R_c = R_1 \parallel R_f$ at the non-inverting input halves DC bias-current error yet adds an *extra* uncorrelated thermal noise term $4 k_B T R_c$ (doubling resistor noise variance) unless bypassed to ground by a shunt capacitor!
- **Popcorn (burst) noise and $1/f$ observation window:** Discrete traps near the semiconductor surface generate random-telegraph step jumps that violate Gaussian stationary assumptions, while lowering $f_L$ (longer DC integration time) causes $1/f$ variance to grow logarithmically without converging to a finite DC limit.
- **Asymmetric slewing and PSRR/EMI feedthrough:** Internal stage-2 current limits often produce unequal positive and negative slew rates, and unshielded supply ripple or radio-frequency rectification on real circuit boards injects deterministic spurs outside stationary thermal-noise budgets.

All op-amp specifications above are synthetic teaching parameters; switched-capacitor $kT/C$ sampling noise, electromagnetic compatibility layout design, and clinical medical-device noise limits remain outside this module.
