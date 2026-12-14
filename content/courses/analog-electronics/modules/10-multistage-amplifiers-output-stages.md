# Multistage Coupling, Class A/B/AB Output Stages, and Thermal Dissipation Limits

**Course:** Analog Electronics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading; thermal dissipation models use steady-state scalar $\theta_{JA}$ approximations and exclude commercial safety-agency certification.

## 1. Multistage Interstage Loading and Gain Partitioning

Practical analog amplifiers cascade specialized stages—a differential input stage for high CMRR, a high-gain second stage (cascode or active-loaded CE/CS), and a unity-gain low-impedance output buffer—to decouple input rejection, voltage gain, and load drive. When stage $k$ has open-circuit gain $A_{vk0}$ and output resistance $R_{ok}$, driving stage $k+1$ of input resistance $R_{i,k+1}$ yields overall loaded midband gain:

$$A_{v,\text{tot}} = A_{v10}\left(\frac{R_{i2}}{R_{o1} + R_{i2}}\right) A_{v20}\left(\frac{R_{i3}}{R_{o2} + R_{i3}}\right)\cdots A_{vn0}\left(\frac{R_L}{R_{on} + R_L}\right).$$

## 2. Class A, Class B, and Class AB Output Stage Efficiency and Distortion

An emitter-follower or source-follower Class A output stage biased with constant sink current $I_Q$ between rails $\pm V_{CC}$ must keep $I_Q \ge V_p / R_L$ to avoid negative-peak clipping across load $R_L$. Because quiescent power $2 V_{CC} I_Q$ burns continuously even at zero signal, maximum sinusoidal efficiency $\eta = P_{L,\text{avg}} / P_{S,\text{avg}}$ is severely bounded:

$$\eta_{\text{Class A, max}} = \frac{1}{4} = 25\% \quad (\text{ideal dual-rail resistor/current-source bias, } V_p = V_{CC}).$$

A complementary Class B push–pull stage (NPN pulling positive, PNP pulling negative) eliminates quiescent bias ($I_Q = 0$). For peak sinusoidal load voltage $V_p \le V_{CC}$, average load power is $P_L = \frac{V_p^2}{2R_L}$ and total supply power drawn from $\pm V_{CC}$ is $P_S = 2 V_{CC} \left(\frac{V_p}{\pi R_L}\right)$, giving efficiency and peak per-transistor dissipation:

$$\eta_{\text{Class B}} = \frac{\pi}{4}\,\frac{V_p}{V_{CC}} \le 78.54\%, \qquad P_{D,\text{max per device}} = \frac{V_{CC}^2}{\pi^2 R_L} \quad \text{at } V_p = \frac{2 V_{CC}}{\pi}.$$

However, pure Class B leaves a dead-zone of $\pm V_{BE(\text{on})} \approx \pm 0.65\text{ V}$ around zero crossings, producing severe crossover distortion. Class AB biasing inserts two forward-biased diodes or a $V_{BE}$-multiplier across the output bases to supply a small quiescent trickle current $I_Q \ll V_p / R_L$, eliminating crossover dead-zones while retaining Class B efficiency near full swing.

## 3. Thermal Resistance and Steady-State Junction Temperature

Dissipated silicon power $P_D = P_S - P_L$ elevates die junction temperature $T_J$ above ambient $T_A$ through series package thermal resistance $\theta_{JA} = \theta_{JC} + \theta_{CS} + \theta_{SA}$:

$$T_J = T_A + P_D\,\theta_{JA} \le T_{J,\max}.$$

## 4. Worked Example: Class B Efficiency, Peak Dissipation, and Thermal Margin

Consider a complementary Class B stage powered by $\pm V_{CC} = \pm 12.0\text{ V}$ driving an $R_L = 8.00\text{ }\Omega$ synthetic resistive load with sinusoidal peak $V_p = 9.00\text{ V}$ (neglecting $V_{CE,\text{sat}}$) and per-transistor junction-to-ambient thermal resistance $\theta_{JA} = 18.0\text{ K/W}$ at $T_A = 30.0^\circ\text{C}$:

1. **Load and supply power:** $P_L = \frac{9.00^2}{2(8.00)} = 5.0625\text{ W}$, $P_S = \frac{2(12.0)(9.00)}{\pi(8.00)} = 8.5944\text{ W}$, so $\eta = \frac{5.0625}{8.5944} = 58.90\%$.
2. **Worst-case per-transistor dissipation (over all $V_p \in [0, V_{CC}]$):** Occurs at $V_p = \frac{2(12.0)}{\pi} = 7.639\text{ V}$, giving $P_{D,\max} = \frac{12.0^2}{\pi^2(8.00)} = 1.8238\text{ W}$ per transistor (note total worst-case dissipation across both devices is $\frac{2 V_{CC}^2}{\pi^2 R_L} = 3.648\text{ W}$).
3. **Worst-case junction temperature:** $T_J = 30.0 + 1.8238(18.0) = 62.83^\circ\text{C}$.

## 5. Model Assumptions and Scope Boundaries

Ideal Class B formulas omit $V_{CE,\text{sat}}$ headroom loss, output emitter-ballast resistor drops, and inductive load phase shifts (which raise transistor dissipation when current lags voltage). Transient thermal impedance pulses and Class D switching audio stages are outside this analog linear-stage scope.
