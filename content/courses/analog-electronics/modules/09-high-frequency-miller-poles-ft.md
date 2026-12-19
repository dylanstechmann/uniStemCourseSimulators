# High-Frequency Transistor Models, $f_T$, Miller Effect, and Open-Circuit Time Constants

**Course:** Analog Electronics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading; lumped parasitic capacitances represent idealized high-frequency device models without layout parasitic extraction.

## 1. High-Frequency Device Capacitances and Transition Frequency $f_T$

Beyond the midband plateau, internal junction and gate-oxide capacitances shunt AC signal currents to ground and create capacitive feedthrough between input and output ports. In a forward-active BJT, base–emitter capacitance $C_\pi = C_{je} + \tau_F g_m$ combines depletion and forward minority-carrier diffusion charge, while $C_\mu = C_{jc}$ bridges the reverse-biased base–collector junction. In a saturated long-channel MOSFET, gate–source capacitance is $C_{gs} \approx \frac{2}{3} W L C_{ox} + C_{\text{ov}}$ and gate–drain overlap capacitance is $C_{gd} = C_{\text{ov}}$.

Shorting the output port to AC ground and driving the input port with AC current $i_{\text{in}}$ yields the unity-current-gain transition frequency $f_T$, where short-circuit current gain falls to unity ($|i_o / i_{\text{in}}| = 1$):

$$f_T = \frac{g_m}{2\pi\left(C_\pi + C_\mu\right)} \quad (\text{BJT}), \qquad f_T = \frac{g_m}{2\pi\left(C_{gs} + C_{gd}\right)} \quad (\text{MOSFET}).$$

Transition frequency $f_T$ sets the intrinsic speed ceiling of a transistor; real voltage-amplifying stages roll off well below $f_T$ because external source/load resistances and Miller capacitance multiplication dominate circuit time constants.

## 2. Open-Circuit Time Constant (OCTC) Bandwidth Estimation

In a multi-capacitor linear amplifier with transfer denominator $D(s) = 1 + b_1 s + b_2 s^2 + \dots + b_n s^n$, the linear coefficient $b_1$ equals the exact sum of reciprocals of all natural pole frequencies and also equals the exact sum of **open-circuit time constants**:

$$b_1 = \sum_{k=1}^{n} \frac{1}{\omega_{pk}} = \sum_{i=1}^{m} R_{i0} C_i \equiv \tau_{\text{OCTC}},$$

where $R_{i0}$ is the driving-point resistance seen across capacitor $C_i$ with every other capacitor open-circuited and independent input sources zeroed. Whenever one pole is dominant ($\omega_{p1} \ll \omega_{p2}, \dots$), the upper $-3\text{ dB}$ corner is closely bounded from below by:

$$f_{-3\text{dB}} \approx \frac{1}{2\pi \tau_{\text{OCTC}}}.$$

## First-Principles Derivation

### A. Exact Two-Port Miller Theorem and Bridging-Capacitance Split

Consider any linear two-port network with nodes $1$ (voltage $v_1$) and $2$ (voltage $v_2 = K v_1$, where $K$ is the voltage ratio between nodes $2$ and $1$) bridged by admittance $Y_f = s C_f$ (representing $C_\mu$ or $C_{gd}$). The current flowing from node $1$ into $Y_f$ is:

$$i_1 = Y_f\left(v_1 - v_2\right) = Y_f\left(1 - K\right) v_1 \implies Y_{\text{in,M}} = Y_f\left(1 - K\right).$$

Similarly, the current entering $Y_f$ from node $2$ is $i_2 = Y_f(v_2 - v_1) = Y_f(1 - 1/K) v_2$, defining $Y_{\text{out,M}} = Y_f(1 - 1/K)$. Replacing $K$ with the midband inverting gain $A_v = -g_m R_L'$ ($R_L' = R_D \parallel r_o \parallel R_L$) splits $C_f$ into an input shunt capacitance magnified by $(1 - A_v)$:

$$C_{\text{in,M}} = C_f\left(1 - A_v\right) = C_f\left(1 + g_m R_L'\right), \qquad C_{\text{out,M}} = C_f\left(1 - \frac{1}{A_v}\right) \approx C_f.$$

Although $C_{\text{in,M}}$ accurately predicts the dominant input pole whenever the output node stays faster than the input node, replacing $K(s)$ by constant midband $A_v$ discards the direct feedthrough path from $v_1$ to $v_2$ and misplaces the second pole!

### B. Exact Two-Node KCL Transfer Function, RHP Zero $\omega_z$, and OCTC Proof

Retain the physical bridging capacitor $C_f$ in a single-stage common-source or common-emitter amplifier driven by voltage source $V_{\text{sig}}$ through effective input resistance $R_{\text{sig}}'$ (where $R_{\text{sig}}' = R_{\text{sig}}$ for MOS, or $R_{\text{sig}} \parallel R_B \parallel r_\pi$ for BJT with scaled source $V_{\text{th}}$), input shunt capacitance $C_1$ ($C_{gs}$ or $C_\pi$), transconductance $g_m$, and output load $R_L' \parallel C_2$. Writing exact KCL at input node $V_1$ and output node $V_o$ gives:

$$\text{Node } V_1:\quad \frac{V_1 - V_{\text{sig}}}{R_{\text{sig}}'} + s C_1 V_1 + s C_f\left(V_1 - V_o\right) = 0,$$

$$\text{Node } V_o:\quad \frac{V_o}{R_L'} + s C_2 V_o + g_m V_1 + s C_f\left(V_o - V_1\right) = 0.$$

Solving the second equation for $V_1$ directly exposes the feedthrough numerator:

$$V_1 = -\frac{1/R_L' + s\left(C_2 + C_f\right)}{g_m - s C_f}\,V_o.$$

Substituting $V_1$ into the first KCL equation and multiplying through by $R_{\text{sig}}' R_L'$ yields the exact second-order transfer function without approximation:

$$H(s) = \frac{V_o(s)}{V_{\text{sig}}(s)} = \frac{-g_m R_L'\left(1 - \dfrac{s C_f}{g_m}\right)}{1 + b_1 s + b_2 s^2},$$

with exact coefficients:

$$b_1 = R_{\text{sig}}'\left(C_1 + C_f\right) + R_L'\left(C_2 + C_f\right) + g_m R_{\text{sig}}' R_L' C_f,$$

$$b_2 = R_{\text{sig}}' R_L'\left(C_1 C_2 + C_1 C_f + C_2 C_f\right).$$

Three critical physical results follow immediately:
1. **Right-half-plane (RHP) feedthrough zero:** Setting the numerator to zero yields $\omega_z = +g_m / C_f$. Above $\omega_z$, forward capacitive feedthrough overwhelms the inverting transconductance current, adding $+20\text{ dB/dec}$ magnitude lift alongside $-90^\circ$ **non-minimum-phase lag** that erodes feedback stability.
2. **Exact identity with OCTC:** Inspecting the three capacitor resistances with all other capacitors open-circuited yields $R_{10} = R_{\text{sig}}'$, $R_{20} = R_L'$, and (applying test current $i_x$ across $C_f$) $R_{f0} = R_{\text{sig}}' + R_L' + g_m R_{\text{sig}}' R_L'$. Summing $R_{10} C_1 + R_{f0} C_f + R_{20} C_2$ reproduces $b_1$ identically!
3. **Dominant and non-dominant pole separation:** Factoring $1 + b_1 s + b_2 s^2 = (1 + s/\omega_{p1})(1 + s/\omega_{p2})$ gives $\omega_{p1}^{-1} + \omega_{p2}^{-1} = b_1$ and $(\omega_{p1}\omega_{p2})^{-1} = b_2$. When poles are widely split ($\omega_{p2} \gg \omega_{p1}$):
   $$\omega_{p1} \approx \frac{1}{b_1}, \qquad \omega_{p2} \approx \frac{b_1}{b_2} \approx \frac{g_m C_f}{C_1 C_2 + C_1 C_f + C_2 C_f}\quad\left(\text{when Miller term dominates }b_1\right).$$
   Notice that increasing $C_f$ simultaneously drives $\omega_{p1}$ *downward* and $\omega_{p2}$ *upward* (pole splitting), an effect the naive Miller approximation misses completely!

### C. Unity-Gain Transition Frequency $f_T$ Proof

Shorting the output ($v_o = 0$) leaves $C_\pi$ and $C_\mu$ directly in parallel across the input ($v_1 = v_\pi$). The input current is $i_{\text{in}} = [1/r_\pi + j\omega(C_\pi + C_\mu)] v_\pi$, while the short-circuit collector current is $i_o = (g_m - j\omega C_\mu) v_\pi$. For frequencies well above $f_\beta = 1/[2\pi r_\pi(C_\pi + C_\mu)]$ yet well below $g_m / (2\pi C_\mu)$:

$$\left|\frac{i_o(j\omega)}{i_{\text{in}}(j\omega)}\right| \approx \frac{g_m}{\omega\left(C_\pi + C_\mu\right)} = 1 \implies f_T = \frac{\omega_T}{2\pi} = \frac{g_m}{2\pi\left(C_\pi + C_\mu\right)}.$$

Notice also that $f_T = \beta_0 f_\beta$, showing $f_T$ is the current-gain–bandwidth product of the transistor.

## Quantitative Scaling & Regime Comparison

| Amplifier Stage | Miller Multiplier on $C_f$ | Dominant Bandwidth Limit | RHP Zero Present? | Gain–Bandwidth Trade-Off |
| --- | --- | --- | --- | --- |
| Bypassed CE / CS | Full: $1 + g_m R_L'$ | Input node $\tau_{gd} \approx g_m R_{\text{sig}}' R_L' C_f$ | Yes: $\omega_z = +g_m / C_f$ | High gain severely compresses bandwidth |
| Degenerated CE / CS | Reduced: $1 + \frac{g_m R_L'}{1 + g_m R_E}$ | Shared input and output nodes | Yes (higher relative impact) | Trades midband gain directly for wider bandwidth |
| Telescopic cascode | Near minimal: $1 + g_{m1}/g_{m2} \approx 2$ | Output node $R_L'(C_{gd2} + C_L)$ | Suppressed at input stage | Preserves high gain while eliminating Miller bottleneck |
| Common-Base / CG | None ($C_{gd}$ grounded at gate) | Output node $R_L' C_{\text{out}}$; fast input $1/g_m$ | No bridging $C_{gd}$ path | Wideband current buffer; low $R_{\text{in}}$ |
| Emitter / Source follower | Reduced: $1 - A_v \ll 1$ | High-speed buffer; inductive $Z_{\text{out}}$ risk | LHP zero at $g_m / C_{gs}$ | Near-unity gain; sensitive to capacitive load ringing |

## 3. Worked Example: Common-Source OCTC and Exact Second Pole

Consider a synthetic NMOS common-source stage with $g_m = 4.00\text{ mS}$, $C_{gs} = 3.00\text{ pF}$, $C_{gd} = 0.60\text{ pF}$, $C_L = 4.00\text{ pF}$, source resistance $R_{\text{sig}} = 2.00\text{ k}\Omega$, and drain load $R_D = 5.00\text{ k}\Omega$ ($r_o \to \infty$):

1. **Transition frequency:** $f_T = \frac{4.00\text{ mS}}{2\pi(3.00 + 0.60)\text{ pF}} = \frac{4.00 \times 10^{-3}}{2\pi \times 3.60 \times 10^{-12}} = 176.8\text{ MHz}$.
2. **Open-circuit time constants:**
   - $R_{gs0} = R_{\text{sig}} = 2.00\text{ k}\Omega \implies \tau_{gs} = 2.00\text{ k}\Omega \times 3.00\text{ pF} = 6.00\text{ ns}$.
   - $R_{gd0} = R_{\text{sig}} + R_D + g_m R_{\text{sig}} R_D = 2.00 + 5.00 + 4.00(2.00)(5.00) = 47.00\text{ k}\Omega \implies \tau_{gd} = 47.00 \times 0.60 = 28.20\text{ ns}$.
   - $R_{L0} = R_D = 5.00\text{ k}\Omega \implies \tau_L = 5.00 \times 4.00 = 20.00\text{ ns}$.
3. **OCTC bandwidth and exact second pole:** $b_1 = \tau_{\text{OCTC}} = 6.00 + 28.20 + 20.00 = 54.20\text{ ns} \implies f_{-3\text{dB}} \approx \frac{1}{2\pi(54.20 \times 10^{-9})} = 2.936\text{ MHz}$. Checking $b_2 = (2.00)(5.00)[(3.00)(4.00) + (3.00)(0.60) + (4.00)(0.60)] = 162.0\text{ ns}^2$ locates the non-dominant pole near $f_{p2} \approx b_1 / (2\pi b_2) = 53.25\text{ MHz}$ and the RHP zero at $f_z = \frac{4.00\text{ mS}}{2\pi(0.60\text{ pF})} = 1.061\text{ GHz}$.

## Model Breakdown & Hardware Confounders

- **Naive Miller output-pole error:** Applying Miller's theorem blindly places $C_{\text{out,M}} \approx C_f$ at the drain, predicting an output pole $1/[2\pi R_D(C_L + C_f)] = 6.92\text{ MHz}$ in the worked example above—wrong by nearly $8\times$ compared to the true non-dominant pole ($53.3\text{ MHz}$) because $K(s)$ itself rolls off at high frequency!
- **Closely spaced or complex poles:** OCTC is exact for $b_1$ but turns conservative when two real poles sit close together (for two equal poles $\omega_0$, OCTC predicts $0.50\,\omega_0$ whereas true $-3\text{ dB}$ is $0.644\,\omega_0$) and cannot detect complex-conjugate peaking in inductively loaded or follower stages.
- **High-current $f_T$ roll-off (Kirk effect) and base resistance $r_x$:** At high BJT collector current, base push-out increases transit time $\tau_F$, pulling $f_T$ down sharply; meanwhile base resistance $r_x$ limits maximum oscillation frequency $f_{\max} = \sqrt{f_T / (8\pi r_x C_\mu)}$.
- **Package and trace parasitics:** Above hundreds of megahertz, bond-wire inductance ($1\text{–}3\text{ nH}$) and distributed transmission-line effects invalidate lumped-element nodal models.

All capacitance and frequency values above are synthetic lumped teaching parameters; distributed RF transmission-line matching and physical IC layout extraction remain outside this module.
