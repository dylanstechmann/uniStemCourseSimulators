# Cumulative Quantitative Synthesis: End-to-End Signal Chain Limits in a Synthetic Analog Front End

**Course:** Analog Electronics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading; end-to-end chain checks verify algebraic conservation and asymptotic scaling across synthetic analog stages.

## 1. End-to-End Analog Chain Consistency

Analyzing an integrated analog sensor front end requires chaining DC bias, small-signal transconductance, differential/active-load amplification, high-frequency OCTC pole estimation, closed-loop feedback desensitization, and integrated thermal noise within one consistent physical budget:

1. **DC Bias $\to$ Small-Signal Parameters:** Setting overdrive $V_{ov}$ or collector current $I_C$ immediately fixes $g_m$, $r_o$ (or $r_\pi$), and static headroom margins before clipping.
2. **Gain $\to$ Miller Bandwidth:** Increasing stage gain $|A_v| = g_m R_L'$ linearly amplifies the effective Miller input capacitance $C_{gd}(1 + |A_v|)$, pulling $f_{-3\text{dB}}$ downward unless a cascode or feedback loop redistributes the pole.
3. **Feedback $\to$ Closed-Loop Gain, Bandwidth, and Noise:** Closing a loop with factor $\beta = 1 / G_{CL}$ trades excess open-loop gain $a_0$ for closed-loop gain precision, stretches bandwidth from $f_{p1}$ to $\beta\,\text{GBW}$, and fixes the equivalent noise bandwidth $\Delta f_n = \frac{\pi}{2} f_{CL}$.

## 2. Asymptotic Limiting Checks for Equation Verification

Before trusting any multi-stage algebraic calculation, check four physical asymptotes:
- **Zero feedback ($\beta \to 0$):** Loop transmission $T \to 0$, closed-loop gain reverts to $a_0$, and impedance scaling factor $(1 + T) \to 1$.
- **Infinite open-loop gain ($a_0 \to \infty$):** Closed-loop gain converges strictly to $1/\beta$, independent of transistor $g_m$ or $r_o$.
- **Zero Miller capacitance ($C_{gd} \to 0$):** Input and output poles decouple cleanly to $1/(2\pi R_{\text{sig}} C_{gs})$ and $1/(2\pi R_D C_L)$, and the RHP zero $\omega_z = g_m/C_{gd} \to \infty$.
- **Zero temperature ($T \to 0\text{ K}$):** Thermal voltage $V_T \to 0$ and Johnson–Nyquist resistor thermal PSD $4k_B T R \to 0$.

## 3. Worked Example: Unified Signal-Chain Audit

Consider a synthetic signal chain where a matched NMOS differential stage ($I_{SS} = 1.00\text{ mA}$, $k_n = 5.00\text{ mA/V}^2$, $\lambda_n = \lambda_p = 0.050\text{ V}^{-1}$ active load) feeds a Miller-compensated gain stage ($g_{m2} = 2.50\text{ mS}$, $C_c = 25.0\text{ pF}$, $C_L = 50.0\text{ pF}$) configured in feedback gain $G_{CL} = 5.00$ ($\beta = 0.200$), with input white noise density $e_{n,\text{in}} = 10.0\text{ nV}/\sqrt{\text{Hz}}$:

1. **Input stage $g_{m1}$ and open-loop differential gain:** Each input FET carries $I_D = 0.500\text{ mA}$, giving $V_{ov} = \sqrt{2(0.500)/5.00} = 0.4472\text{ V}$, $g_{m1} = 2.2361\text{ mS}$, and $r_{on} = r_{op} = \frac{1}{0.050(0.500\text{ mA})} = 40.0\text{ k}\Omega$, so first-stage gain is $|A_{v1}| = 2.2361\text{ mS} \times (40.0 \parallel 40.0)\text{ k}\Omega = 44.72$.
2. **Closed-loop bandwidth and phase margin:** $\text{GBW} = \frac{2.2361\text{ mS}}{2\pi(25.0\text{ pF})} = 14.235\text{ MHz}$, giving $f_{CL} = 0.200(14.235) = 2.847\text{ MHz}$. With $f_{p2} = \frac{2.50\text{ mS}}{2\pi(50.0\text{ pF})} = 7.958\text{ MHz}$, $\text{PM} = 90^\circ - \arctan(2.847 / 7.958) = 70.32^\circ$.
3. **Output RMS noise:** $v_{n,\text{out,rms}} = 5.00 \times 10.0\times 10^{-9}\sqrt{\frac{\pi}{2}(2.847\times 10^6)} = 105.7\text{ }\mu\text{V}_{\text{rms}}$.

## 4. Model Assumptions and Scope Boundaries

Chaining linearized small-signal blocks assumes every transistor stays saturated across the entire output swing, negligible common-mode slew coupling, and single-pole dominance up to $f_{CL}$. Full nonlinear harmonic-balance distortion (THD/IIP3) and foundry corner Monte Carlo runs lie beyond this analytical synthesis.
