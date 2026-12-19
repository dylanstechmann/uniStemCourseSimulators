# Feedback Topologies, Blackman Impedance Formula, and Phase Margin Compensation

**Course:** Analog Electronics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading; loop-transmission stability criteria apply strictly to linearized LTI small-signal models.

## 1. Negative-Feedback Topologies and Ideal Closed-Loop Scaling

Negative feedback samples an output variable (voltage in shunt, current in series) and feeds back a proportional fraction $f$ to subtract from the input signal (voltage in series, current in shunt). Given open-loop forward gain $a(s)$, feedback factor $f(s)$, and loop transmission (return ratio) $T(s) = a(s) f(s)$, closed-loop transfer gain approaches the precision inverse of the passive feedback network whenever $|T(s)| \gg 1$:

$$A_f(s) = \frac{a(s)}{1 + a(s) f(s)} = \frac{a(s)}{1 + T(s)} \approx \frac{1}{f(s)}.$$

At each port, ideal unilateral feedback alters driving-point impedance by factor $(1 + T(0))$: **series** connections (input voltage mixing or output current sampling) *multiply* impedance by $(1 + T(0))$, whereas **shunt** connections (input current mixing or output voltage sampling) *divide* impedance by $(1 + T(0))$. When feedback networks load the forward amplifier bilaterally, **Blackman's impedance theorem** replaces those idealized heuristics with an exact circuit identity.

## 2. Bode Stability and Dominant-Pole Miller Compensation

By the Nyquist criterion for minimum-phase open-loop amplifiers, a negative-feedback loop remains closed-loop stable provided $|T(j\omega)| < 1$ at the phase-crossover frequency where $\angle T(j\omega) = -180^\circ$. Defining the unity-gain crossover frequency $\omega_u$ where $|T(j\omega_u)| = 1$, **phase margin** (PM) quantifies damping reserve against ringing and oscillation:

$$\text{PM} = 180^\circ + \angle T(j\omega_u).$$

In a two-stage operational amplifier, Miller compensation bridges capacitor $C_c$ across the high-gain second stage (transconductance $g_{m2}$, load capacitance $C_L$) to push the dominant pole downward while driving the non-dominant output pole outward (pole splitting), establishing $\text{PM} \ge 60^\circ$ across all target closed-loop gains.

## First-Principles Derivation

### A. Closed-Loop Gain Desensitivity Proof

Differentiating the closed-loop gain $A_f = \frac{a}{1 + a f}$ with respect to open-loop forward gain $a$ (holding passive feedback factor $f$ fixed) gives:

$$\frac{dA_f}{da} = \frac{(1 + a f) - a f}{(1 + a f)^2} = \frac{1}{(1 + a f)^2}.$$

Dividing both sides by $A_f / a = \frac{1}{1 + a f}$ yields the exact **gain desensitivity identity**:

$$\frac{dA_f}{A_f} = \frac{1}{1 + a f}\,\frac{da}{a} = \frac{1}{1 + T}\,\frac{da}{a}.$$

Thus a loop gain $T = 99$ compresses a $\pm 20\%$ process or temperature drift in transistor gain $a$ down to a $\pm 0.20\%$ closed-loop error! Simultaneously, for a single-pole amplifier $a(s) = \frac{a_0}{1 + s/\omega_{p1}}$, substituting into $A_f(s)$ shows exact gain–bandwidth exchange:

$$A_f(s) = \frac{a_0 / (1 + T_0)}{1 + \dfrac{s}{\omega_{p1}(1 + T_0)}}, \qquad T_0 = a_0 f,$$

reducing DC gain by $(1 + T_0)$ while extending $-3\text{ dB}$ bandwidth by the exact same factor $(1 + T_0)$.

### B. Exact Derivation of Blackman's Impedance Theorem

Consider any linear time-invariant circuit containing a single dependent source $y = k x$ (such as an op-amp gain block or transistor $g_m$) and an arbitrary external port whose closed-loop impedance $Z_{\text{cl}} = V_p / I_p$ is sought. By linear superposition of port test current $I_p$ and controlled source output $y$:

$$V_p = Z_{\text{ol}} I_p + A_{vy}\,y, \qquad x = B_{xi} I_p + C_{xy}\,y,$$

where $Z_{\text{ol}} = \left.(V_p / I_p)\right|_{k = 0}$ is the open-loop port impedance when the controlled source is killed ($y = 0$). Now evaluate two return ratios:
1. **Open-circuit port return ratio $T_{\text{oc}}$:** Open-circuit the port ($I_p = 0$), break the controlled source loop, inject test output $y_{\text{test}}$, and measure returned variable $y_{\text{ret}} = k x = k C_{xy} y_{\text{test}}$. By definition of negative-feedback return ratio $T = -y_{\text{ret}} / y_{\text{test}}$:
   $$T_{\text{oc}} = -k C_{xy}.$$
2. **Short-circuit port return ratio $T_{\text{sc}}$:** Short-circuit the port ($V_p = 0$), forcing $I_p = -(A_{vy} / Z_{\text{ol}}) y$. Substituting into $x$ gives $x = \left(C_{xy} - \frac{A_{vy} B_{xi}}{Z_{\text{ol}}}\right) y$, hence:
   $$T_{\text{sc}} = -k\left(C_{xy} - \frac{A_{vy} B_{xi}}{Z_{\text{ol}}}\right) = T_{\text{oc}} + k\,\frac{A_{vy} B_{xi}}{Z_{\text{ol}}}.$$

Finally, restore $y = k x$ in the live closed-loop circuit: $x = B_{xi} I_p + k C_{xy} x = \frac{B_{xi}}{1 + T_{\text{oc}}} I_p$. Substituting $y = \frac{k B_{xi}}{1 + T_{\text{oc}}} I_p$ into $V_p = Z_{\text{ol}} I_p + A_{vy} y$ proves **Blackman's impedance theorem**:

$$Z_{\text{cl}} = \frac{V_p}{I_p} = Z_{\text{ol}} + \frac{k A_{vy} B_{xi}}{1 + T_{\text{oc}}} = Z_{\text{ol}}\left(\frac{1 + T_{\text{oc}} + k A_{vy} B_{xi}/Z_{\text{ol}}}{1 + T_{\text{oc}}}\right) = Z_{\text{ol}}\,\frac{1 + T_{\text{sc}}}{1 + T_{\text{oc}}}.$$

Check the port rules immediately: at a shunt-voltage-sampled output port, shorting the output kills feedback ($T_{\text{sc}} = 0$) while opening it leaves $T_{\text{oc}} = T$, giving $Z_{\text{cl}} = Z_{\text{ol}} / (1 + T)$; at a series-current-sampled output port, opening the port kills feedback ($T_{\text{oc}} = 0$) while shorting it leaves $T_{\text{sc}} = T$, giving $Z_{\text{cl}} = Z_{\text{ol}}(1 + T)$!

### C. Dominant-Pole Miller Compensation, Nulling Zero, and Phase Margin

Model a two-stage amplifier with stage-1 Norton output $(g_{m1} v_{\text{in}}, R_1, C_1)$ driving inverting stage 2 $(g_{m2}, R_2, C_2 = C_L)$, bridged by Miller capacitor $C_c$ in series with optional nulling resistor $R_z$. Applying nodal KCL (directly extending Week 9's two-node analysis with impedance $Z_c = R_z + 1/(s C_c)$) yields the open-loop transfer function:

$$a(s) = \frac{a_0\left[1 + s C_c\left(R_z - \dfrac{1}{g_{m2}}\right)\right]}{\left(1 + s/\omega_{p1}\right)\left(1 + s/\omega_{p2}\right)}, \qquad a_0 = g_{m1} R_1 \cdot g_{m2} R_2,$$

where pole splitting ($g_{m2} R_2 \gg 1$, $C_c \gg C_1$) separates the two poles cleanly:

$$\omega_{p1} \approx \frac{1}{g_{m2} R_1 R_2 C_c}, \qquad \omega_{p2} \approx \frac{g_{m2} C_c}{C_1 C_2 + C_c\left(C_1 + C_2\right)} \approx \frac{g_{m2}}{C_L}, \qquad \omega_z = \frac{1}{C_c\left(1/g_{m2} - R_z\right)}.$$

Notice three critical consequences:
1. **Unity-gain crossover $\omega_u$:** Because $T(s) = f a(s)$ rolls off at $-20\text{ dB/dec}$ between $\omega_{p1}$ and $\omega_{p2}$, $|T(j\omega)| \approx \frac{f a_0 \omega_{p1}}{\omega} = \frac{f g_{m1}}{\omega C_c}$, fixing $\omega_u \approx \frac{f g_{m1}}{C_c}$.
2. **Exact phase margin with pole and zero:** Evaluating $\text{PM} = 180^\circ + \angle T(j\omega_u)$ when $\omega_u \gg \omega_{p1}$ (so $-\arctan(\omega_u/\omega_{p1}) \approx -90^\circ$) and including an uncanceled RHP zero ($R_z = 0$, $\omega_z = +g_{m2}/C_c$ contributing additional **lag** $-\arctan(\omega_u/\omega_z)$) gives:
   $$\text{PM} = 90^\circ - \arctan\!\left(\frac{\omega_u}{\omega_{p2}}\right) - \arctan\!\left(\frac{\omega_u}{\omega_z}\right).$$
3. **Nulling resistor $R_z$:** Setting $R_z = 1/g_{m2}$ pushes $\omega_z \to \infty$ (canceling the RHP zero completely so $\text{PM} = 90^\circ - \arctan(\omega_u/\omega_{p2})$). Requiring $\text{PM} \ge 60^\circ$ then demands $\omega_{p2} \ge \sqrt{3}\,\omega_u \approx 1.732\,\omega_u$, yielding closed-loop damping ratio $\zeta \approx \text{PM}/100^\circ \approx 0.60$ and step overshoot under $9\%$.

## Quantitative Scaling & Regime Comparison

| Topology / Stability Metric | Sensing & Mixing | $R_{\text{in,cl}}$ Scaling | $R_{\text{out,cl}}$ Scaling | Phase-Margin Regime / Behavior |
| --- | --- | --- | --- | --- |
| Series–Shunt (Voltage amp) | Voltage out, voltage in | $R_{\text{in,ol}}(1 + T)$ (high) | $R_{\text{out,ol}} / (1 + T)$ (low) | Standard op-amp non-inverting / buffer |
| Shunt–Shunt (Transimpedance) | Voltage out, current in | $R_{\text{in,ol}} / (1 + T)$ (low) | $R_{\text{out,ol}} / (1 + T)$ (low) | Photodiode TIA; input $C_d$ adds feedback pole |
| Series–Series (Transconductance) | Current out, voltage in | $R_{\text{in,ol}}(1 + T)$ (high) | $R_{\text{out,ol}}(1 + T)$ (high) | Emitter/source degeneration current driver |
| Shunt–Series (Current amp) | Current out, current in | $R_{\text{in,ol}} / (1 + T)$ (low) | $R_{\text{out,ol}}(1 + T)$ (high) | Wideband current feedback / Wilson mirror |
| $\text{PM} = 45^\circ$ ($\omega_{p2} = \omega_u$) | Underdamped two-pole | $\zeta \approx 0.42$ | $+2.5\text{ dB}$ closed-loop peaking | Marginally damped; $\sim 23\%$ step overshoot |
| $\text{PM} = 60^\circ$ ($\omega_{p2} = \sqrt{3}\,\omega_u$) | Well-damped target | $\zeta \approx 0.60$ | Minimal peaking ($\lesssim 0.4\text{ dB}$) | Industry baseline; $\sim 9\%$ step overshoot |
| $\text{PM} \ge 76^\circ$ ($\omega_{p2} \ge 4\omega_u$) | Overdamped / flat | $\zeta \ge 0.80$ | Zero peaking (monotone Bode) | Conservative stability; slower settling bandwidth |

## 3. Worked Example: Two-Pole Loop Phase Margin and Miller Compensation

Consider a synthetic two-pole feedback amplifier with DC loop gain $T_0 = 1000$ ($60.0\text{ dB}$), non-dominant pole $f_{p2} = 1.20\text{ MHz}$, RHP zero canceled via $R_z = 1/g_{m2}$, and feedback factor $f = 0.250$ ($A_{CL,0} \approx 4.00$):

1. **Required crossover for $\text{PM} = 60.0^\circ$:** Setting $90^\circ - \arctan(f_u / f_{p2}) = 60.0^\circ$ yields $f_u = f_{p2}\tan(30^\circ) = \frac{1.20\text{ MHz}}{\sqrt{3}} = 692.8\text{ kHz}$.
2. **Exact dominant-pole placement:** At $f_u = 692.8\text{ kHz}$, $|1 + j(f_u/f_{p2})| = \frac{2}{\sqrt{3}} = 1.1547$. Setting $|T(jf_u)| = \frac{1000}{\sqrt{1 + (f_u/f_{p1})^2}\cdot 1.1547} = 1$ gives $f_{p1} = \frac{692.8\text{ kHz}}{\sqrt{(1000/1.1547)^2 - 1}} = 800.0\text{ Hz}$.
3. **Miller capacitance sizing:** With $g_{m1} = 1.60\text{ mS}$ and $f = 0.250$, $C_c = \frac{f g_{m1}}{2\pi f_u} = \frac{0.250 \times 1.60\text{ mS}}{2\pi(692.8\text{ kHz})} = 91.9\text{ pF}$.

## Model Breakdown & Hardware Confounders

- **Capacitive load destabilization:** Adding external load capacitance $C_L$ directly lowers $f_{p2} = g_{m2}/(2\pi C_L)$ (and interacts with closed-loop $R_{\text{out,ol}}$); unity-gain buffers ($f = 1$, largest $f_u$) suffer the lowest phase margin and often oscillate into coaxial cables unless isolated by a small series resistor ($10\text{–}50\text{ }\Omega$).
- **Uncanceled RHP zero and PVT tracking of $R_z$:** If $R_z = 0$, the RHP zero at $f_z = g_{m2}/(2\pi C_c)$ steals $-\arctan(f_u/f_z)$ of phase margin; implementing $R_z$ with a fixed passive resistor fails to track $1/g_{m2}$ across temperature unless synthesized with a triode MOSFET biased from the same current mirror.
- **Bilateral feedback loading and third poles:** Practical resistive feedback loads both input and output ports, requiring Rosenstark/Middlebrook voltage-and-current injection to extract exact return ratio $T(s)$; high-frequency cascode or mirror doublets add extra lag beyond two-pole predictions.
- **Large-signal slewing instability:** Linear phase margin guarantees only small-signal stability; sudden large-signal steps that saturate the input pair can trigger nonlinear limit cycles.

All loop parameters above are synthetic LTI teaching models; root-locus synthesis, nested Miller multi-stage compensation, and conditional Nyquist loops remain outside this module.
