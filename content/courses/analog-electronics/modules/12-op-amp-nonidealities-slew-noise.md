# Op-Amp Nonidealities: Finite GBW, Slew Rate, Offset/Bias Currents, and Electronic Noise

**Course:** Analog Electronics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading; noise and offset calculations model stationary Gaussian sources in linear analog front ends and exclude medical diagnostic limits.

## 1. Gain-Bandwidth Trade-Off and Slew-Rate Distortion

A single-pole internally compensated operational amplifier exhibits open-loop gain $a(s) = \frac{a_0}{1 + s/\omega_a} \approx \frac{\omega_t}{s}$ for $\omega \gg \omega_a$, where $f_t = \text{GBW} = a_0 f_a$. Configured in non-inverting or inverting feedback with noise gain $G_n = 1 + R_f / R_1 = 1/\beta$, closed-loop gain remains flat up to the $-3\text{ dB}$ corner:

$$f_{-3\text{dB}} = \beta\,\text{GBW} = \frac{\text{GBW}}{1 + R_f / R_1}.$$

For large rapid output swings, differential-pair tail current $I_{\text{tail}}$ saturates when charging internal compensation capacitor $C_c$, capping the output slope at the **slew rate** $\text{SR} = I_{\text{tail}} / C_c$. A sinusoid $v_o(t) = V_p \sin(2\pi f t)$ has maximum slope $2\pi f V_p$, so distortion-free full-power bandwidth is limited to:

$$f_{\text{FP}} = \frac{\text{SR}}{2\pi V_p}.$$

## 2. DC Input Offset, Input Bias Currents, and Cancellation

Finite input bias currents $I_{B+}, I_{B-}$ flowing through source and feedback resistances generate an output DC error even when $V_{OS} = 0$. In an inverting or non-inverting stage with parallel resistance $R_p = R_1 \parallel R_f$ at the inverting node, placing a matching resistance $R_c = R_p$ in series with the non-inverting input cancels the common-mode bias current $I_B = (I_{B+}+I_{B-})/2$, leaving only the much smaller input offset current $I_{OS} = |I_{B+} - I_{B-}|$:

$$|V_{O,\text{err,max}}| = \left(1 + \frac{R_f}{R_1}\right)\left(|V_{OS}| + I_{OS} R_p\right) \quad (\text{compensated}).$$

## 3. Thermal Noise, Flicker ($1/f$) Noise, and Equivalent Noise Bandwidth

Every resistor $R$ at absolute temperature $T$ generates white Johnson–Nyquist thermal voltage noise with one-sided power spectral density $S_v(f) = 4 k_B T R\text{ [V}^2/\text{Hz]}$ ($k_B = 1.380649 \times 10^{-23}\text{ J/K}$). Amplifiers add input-referred voltage noise $e_n$ (white floor $e_{nw}$ plus $1/f$ corner $f_{ce}$: $e_n^2(f) = e_{nw}^2(1 + f_{ce}/f)$) and input-referred current noise $i_n$. Integrating white noise through a first-order low-pass magnitude $|H(f)|^2 = \frac{A_0^2}{1 + (f/f_c)^2}$ gives the brickwall **equivalent noise bandwidth**:

$$\Delta f_n = \int_0^\infty \frac{df}{1 + (f/f_c)^2} = \frac{\pi}{2} f_c \approx 1.5708\,f_c, \qquad v_{n,\text{out,rms}} = A_0 \sqrt{\left(e_{nw}^2 + 4 k_B T R_{\text{eq}}\right)\frac{\pi}{2}f_c + e_{nw}^2 f_{ce} \ln\!\left(\frac{f_c}{f_L}\right)},$$

where $f_L$ is the lower observation cutoff when $1/f$ noise is included.

## 4. Worked Example: Synthetic Op-Amp Front-End Bandwidth, Slew, and Thermal Noise

Consider a synthetic non-inverting amplifier ($R_1 = 2.00\text{ k}\Omega$, $R_f = 18.0\text{ k}\Omega$, $T = 300\text{ K}$, $4k_B T = 1.6568 \times 10^{-20}\text{ J}$) using an op-amp with $\text{GBW} = 10.0\text{ MHz}$, $\text{SR} = 6.00\text{ V}/\mu\text{s}$, and input-referred white voltage noise $e_{nw} = 8.00\text{ nV}/\sqrt{\text{Hz}}$ (neglecting $i_n$ and $1/f$ noise):

1. **Closed-loop bandwidth:** Noise gain $G_n = 1 + 18.0/2.00 = 10.0$, so $f_{-3\text{dB}} = \frac{10.0\text{ MHz}}{10.0} = 1.000\text{ MHz}$ and $\Delta f_n = \frac{\pi}{2}(1.000\text{ MHz}) = 1.5708\text{ MHz}$.
2. **Full-power bandwidth for $V_p = 2.50\text{ V}$:** $f_{\text{FP}} = \frac{6.00 \times 10^6\text{ V/s}}{2\pi(2.50\text{ V})} = 382.0\text{ kHz} < f_{-3\text{dB}}$ (slew-limited above $382\text{ kHz}$).
3. **Input-referred noise density:** $R_p = 2.00 \parallel 18.0 = 1.800\text{ k}\Omega$ adds $4k_B T R_p = 2.982 \times 10^{-17}\text{ V}^2/\text{Hz}$ ($5.461\text{ nV}/\sqrt{\text{Hz}}$), yielding total input PSD $64.0 + 29.82 = 93.82 \times 10^{-18}\text{ V}^2/\text{Hz}$ ($9.686\text{ nV}/\sqrt{\text{Hz}}$).
4. **Output RMS noise:** $v_{n,\text{out,rms}} = 10.0 \times 9.686 \times 10^{-9} \sqrt{1.5708 \times 10^6} = 121.4\text{ }\mu\text{V}_{\text{rms}}$.

## 5. Model Assumptions and Scope Boundaries

The output noise integral assumes a dominant single-pole roll-off; second-order peaking near crossover raises $\Delta f_n$ above $\frac{\pi}{2} f_{-3\text{dB}}$. Flicker $1/f$ noise, popcorn burst noise, and electromagnetic interference pickup on real PCB traces require separate spectral budgets outside this stationary thermal-noise model.
