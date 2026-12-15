# High-Frequency Transistor Models, $f_T$, Miller Effect, and Open-Circuit Time Constants

**Course:** Analog Electronics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading; lumped parasitic capacitances represent idealized high-frequency device models without layout parasitic extraction.

## 1. Hybrid-Pi / MOS High-Frequency Capacitances and Transition Frequency $f_T$

Beyond the midband plateau, internal junction and gate-oxide capacitances short signal paths to ground or bridge input and output terminals. In a forward-active BJT, base–emitter capacitance $C_\pi = C_{je} + \tau_F g_m$ combines depletion and diffusion charge, while $C_\mu = C_{jc}$ spans the reverse-biased base–collector junction. In a saturated MOSFET, gate–source capacitance is $C_{gs} \approx \frac{2}{3}W L C_{ox} + C_{\text{ov}}$ and gate–drain overlap capacitance is $C_{gd} = C_{\text{ov}}$.

Shorting the output AC terminal and driving the input with AC current $i_{\text{in}}$ yields short-circuit current gain $\beta(j\omega) \approx \frac{g_m}{1/r_\pi + j\omega(C_\pi + C_\mu)}$ (or $i_d / i_g = \frac{g_m}{j\omega(C_{gs} + C_{gd})}$ for a MOSFET). The unity-current-gain transition frequency $f_T$ where $|i_o / i_{\text{in}}| = 1$ is:

$$f_T = \frac{g_m}{2\pi\left(C_\pi + C_\mu\right)} \quad (\text{BJT}), \qquad f_T = \frac{g_m}{2\pi\left(C_{gs} + C_{gd}\right)} \quad (\text{MOSFET}).$$

## 2. Miller Multiplication, Right-Half-Plane Zero, and Exact Poles

When a feedback capacitance $C_f$ ($C_\mu$ or $C_{gd}$) bridges an inverting gain stage of midband gain $A_{v0} = -g_m R_L'$, the input terminal sees an amplified current $(1 - A_{v0}) j\omega C_f v_{\text{in}}$, creating the Miller input capacitance:

$$C_M = C_f\left(1 - A_{v0}\right) = C_f\left(1 + g_m R_L'\right).$$

While Miller decomposition neatly explains why high-gain common-emitter/common-source stages suffer severe input bandwidth compression, it drops the forward feedthrough path through $C_f$. Exact nodal analysis of the two-capacitor common-source/common-emitter stage yields a right-half-plane (RHP) zero at $\omega_z = +g_m / C_f$ and two real left-half-plane poles whose sum of reciprocals satisfies the exact first-order coefficient $b_1 = \tau_1 + \tau_2$:

$$b_1 = R_{\text{sig}}'\left(C_1 + C_f\right) + R_L'\left(C_2 + C_f\right) + g_m R_{\text{sig}}' R_L' C_f = \sum_{i} R_{i0} C_i,$$

where $C_1 = C_{gs}$ (or $C_\pi$), $C_2 = C_L$, $R_{\text{sig}}' = R_{\text{sig}} \parallel R_{\text{in}}$, and $R_{i0}$ is the resistance seen across capacitor $C_i$ with all other capacitors open-circuited!

## 3. Open-Circuit Time Constant (OCTC) Bandwidth Estimation

Because $\omega_{p1}^{-1} + \omega_{p2}^{-1} = \sum_i R_{i0} C_i$, whenever one pole is dominant ($\omega_{p1} \ll \omega_{p2}$), the $-3\text{ dB}$ upper cutoff frequency is tightly bounded from below by the open-circuit time-constant sum:

$$\tau_{\text{OCTC}} = \sum_{i} R_{i0} C_i, \qquad f_{-3\text{dB}} \approx \frac{1}{2\pi \tau_{\text{OCTC}}}.$$

Crucially, cascode stages eliminate the $g_m R_{\text{sig}}' R_L'$ Miller boost on $C_{gd1}$ because the cascode common-gate input impedance $1/g_{m2}$ limits stage-1 voltage gain to $\approx -g_{m1}/g_{m2} \approx -1$, restoring wide bandwidth.

## 4. Worked Example: Common-Source OCTC and Cascode Comparison

Consider a synthetic NMOS common-source stage with $g_m = 4.00\text{ mS}$, $C_{gs} = 3.00\text{ pF}$, $C_{gd} = 0.60\text{ pF}$, $C_L = 4.00\text{ pF}$, source resistance $R_{\text{sig}} = 2.00\text{ k}\Omega$, and drain load $R_D = 5.00\text{ k}\Omega$ ($r_o \to \infty$):

1. **Transition frequency:** $f_T = \frac{4.00\text{ mS}}{2\pi(3.00 + 0.60)\text{ pF}} = \frac{4.00\times 10^{-3}}{2\pi \times 3.60\times 10^{-12}} = 176.8\text{ MHz}$.
2. **Open-circuit time constants:**
   - $R_{gs0} = R_{\text{sig}} = 2.00\text{ k}\Omega \implies \tau_{gs} = 2.00\text{ k}\Omega \times 3.00\text{ pF} = 6.00\text{ ns}$.
   - $R_{gd0} = R_{\text{sig}} + R_D + g_m R_{\text{sig}} R_D = 2.00 + 5.00 + 4.00(2.00)(5.00) = 47.00\text{ k}\Omega \implies \tau_{gd} = 47.00 \times 0.60 = 28.20\text{ ns}$.
   - $R_{L0} = R_D = 5.00\text{ k}\Omega \implies \tau_L = 5.00 \times 4.00 = 20.00\text{ ns}$.
3. **Estimated bandwidth:** $\tau_{\text{OCTC}} = 6.00 + 28.20 + 20.00 = 54.20\text{ ns} \implies f_{-3\text{dB}} \approx \frac{1}{2\pi(54.20\times 10^{-9})} = 2.936\text{ MHz}$.

## 5. Model Assumptions and Scope Boundaries

The OCTC estimate is exact for the linear $s$-coefficient $b_1$ but becomes conservative when poles are closely spaced or complex conjugate, and it omits finite-zero interactions when $\omega_z$ approaches $\omega_{-3\text{dB}}$. Distributed transmission-line interconnect parasitics above hundreds of megahertz are outside this lumped-element scope.
