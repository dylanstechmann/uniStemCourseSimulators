# Multistage Coupling, Class A/B/AB Output Stages, and Thermal Dissipation Limits

**Course:** Analog Electronics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading; thermal dissipation models use steady-state scalar $\theta_{JA}$ approximations and exclude commercial safety-agency certification.

## 1. Multistage Interstage Loading and Gain Partitioning

Practical analog amplifiers cascade specialized blocks—a differential input stage for common-mode rejection and low offset, a high-gain intermediate stage (cascode or active-loaded CE/CS), and a low-impedance unity-gain output buffer—so each stage optimizes one constraint without compromising the others. When stage $k$ has unloaded gain $A_{vk0}$ and output resistance $R_{ok}$ driving stage $k+1$ of input resistance $R_{i,k+1}$, voltage division across every interface yields the total midband gain:

$$A_{v,\text{tot}} = A_{v10}\left(\frac{R_{i2}}{R_{o1} + R_{i2}}\right) A_{v20}\left(\frac{R_{i3}}{R_{o2} + R_{i3}}\right)\cdots A_{vn0}\left(\frac{R_L}{R_{on} + R_L}\right).$$

To deliver high power into a low load resistance $R_L$ (such as $8\text{–}100\text{ }\Omega$) without collapsing upstream gain or burning excessive DC power, the final output stage must provide near-zero output impedance and high power conversion efficiency $\eta = P_{L,\text{avg}} / P_{S,\text{avg}}$.

## 2. Thermal Resistance and Steady-State Junction Temperature

Every watt of supply power not delivered to the load converts into heat inside the output transistors ($P_{D,\text{tot}} = P_S - P_L$). Under steady-state conduction, junction temperature $T_J$ rises above ambient $T_A$ across the series thermal path from silicon die to case, case to heatsink, and heatsink to ambient ($\theta_{JA} = \theta_{JC} + \theta_{CS} + \theta_{SA}$):

$$T_J = T_A + P_D\,\theta_{JA} \le T_{J,\max}.$$

Sizing output devices therefore requires evaluating worst-case power dissipation $P_{D,\max}$ over *all* possible signal amplitudes $V_p \in [0, V_{CC}]$, not merely at maximum output swing!

## First-Principles Derivation

### A. Class-A vs. Class-B Push–Pull Efficiency Integrals

Consider a sinusoidal load waveform $v_o(t) = V_p \sin(\omega t)$ driving a purely resistive load $R_L$ from symmetric rails $\pm V_{CC}$ ($0 \le V_p \le V_{CC}$, neglecting saturation drop $V_{CE,\text{sat}}$). Time-averaged load power over one cycle $T = 2\pi/\omega$ is independent of amplifier class:

$$P_L = \frac{1}{T}\int_0^T \frac{V_p^2 \sin^2(\omega t)}{R_L}\,dt = \frac{V_p^2}{2 R_L}.$$

**1. Class-A emitter/source follower with constant current-source bias $I_Q$:** Because the active device conducts over the entire $360^\circ$ cycle and the sink current $I_Q$ limits negative output swing, avoiding negative-peak clipping mandates $I_Q \ge V_p / R_L$. The average current drawn from $+V_{CC}$ is $I_Q$ (since the sinusoidal load current averages to zero), and the current sinking to $-V_{CC}$ is constant $I_Q$, so total DC supply power stays fixed at $P_{S,A} = 2 V_{CC} I_Q$:

$$\eta_A = \frac{P_L}{P_{S,A}} = \frac{V_p^2 / (2 R_L)}{2 V_{CC} I_Q} \le \frac{V_p^2}{4 V_{CC} V_p} = \frac{1}{4}\frac{V_p}{V_{CC}} \implies \eta_{\max,A} = \frac{1}{4} = 25\% \quad\left(\text{at }V_p = V_{CC},\; I_Q = \frac{V_{CC}}{R_L}\right).$$

Even worse, at zero input signal ($V_p = 0$), Class A dissipates its *maximum* power $P_{D,A}(0) = 2 V_{CC} I_Q$ continuously as heat.

**2. Complementary Class-B push–pull stage ($I_Q = 0$):** Pair an NPN emitter follower $Q_N$ (connected to $+V_{CC}$) with a PNP emitter follower $Q_P$ (connected to $-V_{CC}$). Each transistor conducts for exactly half a cycle ($180^\circ$): $i_N(\theta) = \frac{V_p}{R_L}\sin\theta$ on $[0, \pi]$ and $0$ on $[\pi, 2\pi]$, while $i_P(\theta)$ conducts identically on $[\pi, 2\pi]$. Integrating supply current drawn from $+V_{CC}$ over a full cycle gives:

$$I_{S+,\text{avg}} = \frac{1}{2\pi}\int_0^\pi \frac{V_p}{R_L}\sin\theta\,d\theta = \frac{V_p}{2\pi R_L}\left[-\cos\theta\right]_0^\pi = \frac{V_p}{\pi R_L}.$$

By symmetry, $-V_{CC}$ supplies identical average current $I_{S-,\text{avg}} = V_p / (\pi R_L)$, yielding total supply power and exact Class-B conversion efficiency:

$$P_{S,B} = V_{CC} I_{S+,\text{avg}} + V_{CC} I_{S-,\text{avg}} = \frac{2 V_{CC} V_p}{\pi R_L}, \qquad \eta_B = \frac{P_L}{P_{S,B}} = \frac{V_p^2 / (2 R_L)}{2 V_{CC} V_p / (\pi R_L)} = \frac{\pi}{4}\,\frac{V_p}{V_{CC}}.$$

At full rail-to-rail swing ($V_p = V_{CC}$), ideal Class-B efficiency reaches $\eta_{\max,B} = \frac{\pi}{4} \approx 78.54\%$—more than triple Class A—and quiescent dissipation falls to zero when $V_p = 0$.

### B. Worst-Case Class-B Peak Transistor Dissipation $P_{D,\max} = V_{CC}^2 / (\pi^2 R_L)$

Subtracting load power from Class-B supply power yields total power dissipated across both output transistors as a quadratic function of peak amplitude $V_p$:

$$P_{D,\text{tot}}(V_p) = P_{S,B} - P_L = \frac{2 V_{CC} V_p}{\pi R_L} - \frac{V_p^2}{2 R_L}.$$

Differentiating with respect to $V_p$ locates the stationary extremum:

$$\frac{dP_{D,\text{tot}}}{dV_p} = \frac{2 V_{CC}}{\pi R_L} - \frac{V_p}{R_L} = 0 \implies V_p^* = \frac{2 V_{CC}}{\pi} \approx 0.6366\,V_{CC}.$$

Because $\frac{d^2 P_{D,\text{tot}}}{dV_p^2} = -\frac{1}{R_L} < 0$, $V_p^*$ is a strict global maximum! Substituting $V_p^* = 2 V_{CC}/\pi$ back into $P_{D,\text{tot}}$ gives maximum total dissipation $\frac{2 V_{CC}^2}{\pi^2 R_L}$ and worst-case **per-transistor** dissipation (split equally between $Q_N$ and $Q_P$):

$$P_{D,\max\text{ (per device)}} = \frac{1}{2}\left[\frac{2 V_{CC}}{\pi R_L}\left(\frac{2 V_{CC}}{\pi}\right) - \frac{1}{2 R_L}\left(\frac{2 V_{CC}}{\pi}\right)^2\right] = \frac{V_{CC}^2}{\pi^2 R_L} \approx 0.1013\,\frac{V_{CC}^2}{R_L}.$$

At this thermal worst case ($V_p = 0.637\,V_{CC}$), efficiency is exactly $50\%$ ($P_L = P_{D,\text{tot}}$), whereas at full swing ($V_p = V_{CC}$), per-device dissipation actually drops to $0.0683\,V_{CC}^2/R_L$—proving why testing thermal margin only at maximum output amplitude understates true silicon heating by $48\%$!

### C. Class-AB Crossover Distortion Mitigation and Quiescent Efficiency

Pure Class B suffers severe crossover distortion because neither $Q_N$ nor $Q_P$ conducts inside the dead-zone $|v_{\text{in}}| < V_{BE(\text{on})} \approx 0.65\text{ V}$, clamping the output near zero around every zero crossing. Class-AB biasing separates the two bases by a floating DC bias voltage $V_{BB} = V_{BE,N} + V_{BE,P}$ (built with two matched forward-biased diodes or a resistor-programmable $V_{BE}$-multiplier) so a small quiescent trickle current $I_Q \ll V_{CC}/R_L$ flows at $v_{\text{in}} = 0$.

Enforcing the translinear KVL loop $V_{BE,N} + V_{BE,P} = V_{BB} = 2 V_T \ln(I_Q / I_S)$ yields the product invariant $I_N I_P = I_Q^2$. Together with load KCL $i_L = I_N - I_P$, both devices remain active across zero crossings with smooth small-signal output resistance $R_{\text{out,AB}}(0) = r_{e,N} \parallel r_{e,P} = \frac{V_T}{2 I_Q}$, eliminating dead-zone distortion. Adding quiescent rail current $I_Q$ modifies supply power and conversion efficiency smoothly to:

$$P_{S,AB} \approx 2 V_{CC}\left(\frac{V_p}{\pi R_L} + I_Q\right), \qquad \eta_{AB} \approx \frac{V_p^2 / (2 R_L)}{2 V_{CC}\left(V_p / (\pi R_L) + I_Q\right)},$$

which converges rapidly toward Class B ($\pi V_p / (4 V_{CC})$) whenever $I_Q \ll V_p / (\pi R_L)$.

## Quantitative Scaling & Regime Comparison

| Output Stage Class | Conduction Angle | Max. Ideal Efficiency $\eta_{\max}$ | Quiescent Power ($V_p = 0$) | Peak Per-Device Dissipation $P_{D,\max}$ | Linearity / Thermal Trade-Off |
| --- | --- | --- | --- | --- | --- |
| Class A (current-source bias) | $360^\circ$ | $25.0\%$ ($V_p = V_{CC}$) | $2 V_{CC} I_Q$ (worst case) | $V_{CC}^2 / R_L$ at $V_p = 0$ | Highest intrinsic linearity; severe idle heating |
| Class A (ideal transformer) | $360^\circ$ | $50.0\%$ | $V_{CC} I_Q$ | $V_{CC}^2 / (2 R_L)$ at $V_p = 0$ | Bulky magnetic coupling; still poor idle power |
| Class B (complementary) | $180^\circ$ each | $\frac{\pi}{4} = 78.54\%$ | $0\text{ W}$ | $\frac{V_{CC}^2}{\pi^2 R_L}$ at $V_p = \frac{2 V_{CC}}{\pi}$ | High efficiency; severe $\pm 0.65\text{ V}$ crossover dead-zone |
| Class AB (diode / $V_{BE}$-mult.) | $> 180^\circ$ (overlap) | $\lesssim 78.5\%$ ($I_Q \ll V_p/(\pi R_L)$) | $2 V_{CC} I_Q$ (small trickle) | $\approx \frac{V_{CC}^2}{\pi^2 R_L} + V_{CC} I_Q$ | Eliminates crossover distortion; requires thermal tracking |

## 3. Worked Example: Class B Efficiency, Peak Dissipation, and Thermal Margin

Consider a complementary Class B stage powered by $\pm V_{CC} = \pm 12.0\text{ V}$ driving an $R_L = 8.00\text{ }\Omega$ synthetic resistive load with sinusoidal peak $V_p = 9.00\text{ V}$ (neglecting $V_{CE,\text{sat}}$) and per-transistor junction-to-ambient thermal resistance $\theta_{JA} = 18.0\text{ K/W}$ at $T_A = 30.0^\circ\text{C}$:

1. **Load and supply power:** $P_L = \frac{9.00^2}{2(8.00)} = 5.0625\text{ W}$, $P_S = \frac{2(12.0)(9.00)}{\pi(8.00)} = 8.5944\text{ W}$, so $\eta = \frac{5.0625}{8.5944} = 58.90\%$.
2. **Worst-case per-transistor dissipation (over all $V_p \in [0, V_{CC}]$):** Peaks at $V_p^* = \frac{2(12.0)}{\pi} = 7.639\text{ V}$, giving $P_{D,\max} = \frac{12.0^2}{\pi^2(8.00)} = 1.8238\text{ W}$ per transistor (total across both devices is $3.648\text{ W}$, versus $3.532\text{ W}$ at $V_p = 9.00\text{ V}$).
3. **Worst-case junction temperature:** $T_J = 30.0 + 1.8238(18.0) = 62.83^\circ\text{C}$.

## Model Breakdown & Hardware Confounders

- **Class-AB thermal runaway:** If output transistors $Q_N, Q_P$ heat up faster than the biasing diodes ($V_{BE}$ falls by $-2.0\text{ mV/K}$), quiescent current $I_Q$ climbs exponentially, accelerating die heating until destruction. Hardware stages thermally bond the $V_{BE}$-multiplier transistor onto the output heatsink and insert small emitter-ballast resistors ($R_E \sim 0.1\text{–}0.5\text{ }\Omega$) for local negative thermal feedback.
- **Saturation and driver headroom loss:** Real complementary outputs clip near $V_{CC} - V_{CE,\text{sat}} - V_{BE}$ (or Darlington $2 V_{BE}$), capping achievable $V_p / V_{CC}$ and lowering practical Class-AB efficiency to $\sim 55\text{–}68\%$.
- **Reactive (inductive/capacitive) load phase shifts:** Driving a loudspeaker or motor coil with phase angle $\phi$ allows high load current while $v_o$ is small (high $V_{CE}$ across the conducting device), boosting worst-case dissipation well above $V_{CC}^2 / (\pi^2 R_L)$ and risking secondary breakdown outside the transistor safe operating area (SOA).
- **Short-circuit current limiting and Class-D alternatives:** Linear output stages require foldback current limiters against shorted loads; high-power applications above tens of watts increasingly replace linear Class AB with switched-mode Class-D PWM modulation.

All output-stage parameters above are synthetic linear teaching values; transient thermal-impedance curves, Class-D switching modulation, and commercial safety-agency certifications lie outside this module.
