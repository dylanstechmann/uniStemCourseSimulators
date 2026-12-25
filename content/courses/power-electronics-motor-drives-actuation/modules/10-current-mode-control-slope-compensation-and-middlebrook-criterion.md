# Current-Mode Control, Subharmonic Oscillation Slope Compensation & Input-Filter Middlebrook Impedance Criterion

## Learning aims

Voltage-mode control (Lesson 9) forces a single outer feedback loop to wrestle simultaneously with an underdamped $-180^\circ$ LC double pole, slow input-line feed-forward disturbance rejection, and zero inherent protection against inductor core saturation during an output short circuit. **Peak Current-Mode Control (CMC)** revolutionized commercial switched-mode power supplies by inserting a fast inner current loop: a clock turns the power switch ON at the start of every period $T_s$, and a fast comparator turns the switch OFF the instant sensed inductor current $i_L(t)$ hits the control threshold $i_c(t)$ commanded by the outer voltage error amplifier.

Wrapping that inner current loop around the inductor turns it into a voltage-controlled current source, collapsing the buck LC double pole into a simple single-pole output-capacitor plant (easily stabilized by a Type-II compensator!) while providing instantaneous pulse-by-pulse overcurrent protection. Yet peak CMC introduces two famous instability mechanisms that catch every uninitiated engineer off guard: **subharmonic period-doubling oscillation** at $f_{\mathrm{sw}} / 2$ whenever steady-state duty ratio exceeds $D > 0.5$ without artificial **slope compensation**, and **input-filter negative-resistance oscillation** whenever a poorly damped front-end EMI LC filter violates **Middlebrook's impedance criterion** $|Z_o(j\omega)| \ll |Z_{\mathrm{in}}(j\omega)|$. This module derives both stability criteria rigorously from discrete-time perturbation geometry and small-signal input impedance.

## Peak current-mode geometry and the $D > 0.5$ subharmonic instability

Picture the triangular inductor current waveform $i_L(t)$ inside a peak CMC converter operating at fixed switching period $T_s$ with constant control reference $i_c$. During switch ON-time, $i_L$ ramps upward with positive slope $S_n = (V_{\mathrm{in}} - V_{\mathrm{out}}) / L$ (for a buck; $V_{\mathrm{in}} / L$ for a boost). The instant $i_L$ hits $i_c$, the switch turns OFF and $i_L$ ramps downward with magnitude slope $S_f = V_{\mathrm{out}} / L$ (for a buck; $(V_{\mathrm{out}} - V_{\mathrm{in}}) / L$ for a boost). By steady-state volt-second balance, the slope ratio equals the duty-ratio odds:

$$
S_n\,D T_s = S_f\,(1 - D) T_s \implies \frac{S_f}{S_n} = \frac{D}{1 - D}.
$$

Now inject a small initial current perturbation $\Delta i[0]$ at the start of cycle $k = 0$ while holding $i_c$ fixed! Because the ramp starts higher by $\Delta i[0]$, it strikes the flat threshold $i_c$ *earlier* by $\Delta t = \Delta i[0] / S_n$. Turning OFF earlier extends the down-slope interval by the same $\Delta t$, driving the valley at the end of cycle $k = 0$ *lower* by $\Delta i[1] = -S_f \Delta t$:

$$
\Delta i[k + 1] = -\frac{S_f}{S_n}\,\Delta i[k] = -\frac{D}{1 - D}\,\Delta i[k].
$$

Stare at the discrete-time eigenvalue $\alpha = -D / (1 - D)$! Whenever $D < 0.5$, $|\alpha| < 1$ and perturbations decay cleanly to zero. The instant **$D > 0.5$**, $|\alpha| = D / (1 - D) > 1$! Every tiny perturbation reverses sign and *grows* cycle after cycle until the converter locks into alternating wide-and-narrow pulses—a loud, high-ripple **subharmonic oscillation at $f_{\mathrm{sw}} / 2$**!

## Derivation: artificial slope compensation, negative input impedance, and Middlebrook's criterion

### 1. Artificial ramp slope compensation $S_e$

To stabilize peak CMC for $D > 0.5$, subtract a synchronized periodic sawtooth ramp of slope $S_e > 0$ from the control threshold $i_c(t) = I_c - S_e t$ (equivalently, add $S_e t$ to the sensed inductor current!). Re-tracing the identical geometric triangle with perturbation $\Delta i[k]$ now gives intersection shift $\Delta t = \Delta i[k] / (S_n + S_e)$, changing the end-of-cycle perturbation by $\Delta i[k + 1] = -(S_f - S_e) \Delta t$:

$$
\alpha \equiv \frac{\Delta i[k + 1]}{\Delta i[k]} = -\frac{S_f - S_e}{S_n + S_e}, \qquad |\alpha| = \left|\frac{S_f - S_e}{S_n + S_e}\right|.
$$

Check the two celebrated design benchmarks directly from that exact eigenvalue:
- **Unconditional stability across ALL $D \in (0, 1)$ ($|\alpha| < 1$ for every $S_n > 0$):** Requiring $S_f - S_e < S_n + S_e$ even in the extreme limit $D \to 1$ ($S_n \to 0$) mandates:
  $$
  S_{e,\min} = \frac{1}{2}\,S_f.
  $$
  For a buck converter, $S_f = V_{\mathrm{out}} / L$ is constant (independent of $V_{\mathrm{in}}$!), giving the crisp universal rule $S_{e,\min} = V_{\mathrm{out}} / (2 L)$.
- **Deadbeat rejection ($\alpha = 0$ in a single cycle):** Choosing **$S_e = S_f$** makes $\Delta i[k + 1] = 0$ identically after one period!

Beware of over-compensating! If you crank artificial ramp slope far above $S_f$ ($S_e \gg S_f$), the artificial sawtooth swamps the sensed inductor-current slope, destroying the current-source approximation and reverting the outer voltage loop right back to a voltage-mode LC double pole! (Also note that peak CMC does **not** remove the RHP zero from CCM boost or flyback stages; energy still reaches the output solely during $(1 - D) T_s$!)

### 2. Negative incremental input resistance of a regulated DC–DC converter

Now examine the input terminals of ANY tightly regulated high-efficiency DC–DC converter delivering constant load power $P_{\mathrm{out}}$ at efficiency $\eta$ ($P_{\mathrm{in}} = P_{\mathrm{out}} / \eta$). Below the voltage-loop crossover frequency $f_c$, feedback holds output voltage—and therefore $P_{\mathrm{in}}$—constant even when input bus voltage $V_{\mathrm{in}}$ fluctuates! Writing average input current $I_{\mathrm{in}} = P_{\mathrm{in}} / V_{\mathrm{in}}$ and differentiating with respect to $V_{\mathrm{in}}$ reveals a startling sign reversal:

$$
I_{\mathrm{in}}(V_{\mathrm{in}}) = \frac{P_{\mathrm{in}}}{V_{\mathrm{in}}} \implies \frac{dI_{\mathrm{in}}}{dV_{\mathrm{in}}} = -\frac{P_{\mathrm{in}}}{V_{\mathrm{in}}^2} \implies R_{\mathrm{in}} \equiv \frac{dV_{\mathrm{in}}}{dI_{\mathrm{in}}} = -\frac{V_{\mathrm{in}}^2}{P_{\mathrm{in}}} = -\frac{\eta V_{\mathrm{in}}^2}{P_{\mathrm{out}}}.
$$

Because input current *decreases* when input voltage *rises*, a regulated switched-mode converter behaves dynamically as a **negative incremental input resistance** $-|R_{\mathrm{in}}|$ at low frequencies! Notice that $|R_{\mathrm{in}}|$ reaches its dangerous **minimum** (strongest negative conductance) at **lowest input voltage $V_{\mathrm{in},\min}$ and maximum load power $P_{\mathrm{out},\max}$**!

### 3. Input-filter interaction and Middlebrook's stability criterion

Every real converter sits downstream of an input EMI LC filter ($L_f, C_f$) or long battery harness inductance. When an undamped LC filter with high resonant output impedance $|Z_{o,\mathrm{pk}}| = Q_f \sqrt{L_f / C_f}$ feeds a negative incremental resistance $-|R_{\mathrm{in}}|$, the combined loop gain $T_m(s) = Z_o(s) / Z_{\mathrm{in}}(s)$ can encircle $-1$ on the Nyquist plane and erupt into sustained bus oscillation even though the standalone converter had $60^\circ$ phase margin!

R. D. Middlebrook proved via Extra Element Theorem analysis that adding an input filter leaves the converter's loop gain and stability essentially undisturbed provided the filter's output impedance stays strictly well below the converter's input impedance magnitude across all frequencies:

$$
\left|Z_o(j\omega)\right| \ll \left|Z_{\mathrm{in}}(j\omega)\right| \qquad \forall \omega, \qquad |Z_{o,\mathrm{pk}}| = Q_f\sqrt{\frac{L_f}{C_f}} \ll |R_{\mathrm{in}}| = \frac{V_{\mathrm{in}}^2}{P_{\mathrm{in}}}.
$$

Practical designs target at least $3\times\text{–}5\times$ ($10\text{–}14\ \mathrm{dB}$) separation between $|Z_{o,\mathrm{pk}}|$ and $|R_{\mathrm{in}}|$ at worst-case low line and full load. To avoid burning DC power in a series resistor, engineers damp the input LC resonance with a **parallel $R_d$–$C_d$ blocking branch** across $C_f$ (choosing blocking capacitor $C_d \approx 4 C_f$ and damping resistor $R_d \approx \sqrt{L_f / C_f}$ so $Q_f$ drops near $1$ with zero DC dissipation!).

## Fully worked example

Verify slope compensation and Middlebrook input-filter stability margins across five quantitative calculations:

1. **Unconditional CMC slope compensation ($V_{\mathrm{out}} = 24.0\ \mathrm{V}$, $L = 30.0\ \mu\mathrm{H}$):**
   Inductor down-slope is $S_f = 24.0 / 30.0 = 0.800\ \mathrm{A/\mu s}$, requiring minimum artificial ramp:
   $$
   S_{e,\min} = \frac{S_f}{2} = \frac{0.800}{2} = 0.400\ \mathrm{A/\mu s}.
   $$
   (For $V_{\mathrm{out}} = 15.0\ \mathrm{V}$ and $L = 25.0\ \mu\mathrm{H}$, $S_f = 0.600\ \mathrm{A/\mu s}$ and $S_{e,\min} = 0.300\ \mathrm{A/\mu s}$.)

2. **Cycle-to-cycle perturbation damping at $D = 0.750$ ($S_n = 0.400\ \mathrm{A/\mu s}$, $S_f = 1.200\ \mathrm{A/\mu s}$, $S_e = 0.600\ \mathrm{A/\mu s}$):**
   Without slope compensation ($S_e = 0$), $|\alpha| = 1.200 / 0.400 = 3.00 > 1$ (violently unstable!). With $S_e = S_f / 2 = 0.600\ \mathrm{A/\mu s}$:
   $$
   |\alpha| = \left|\frac{1.200 - 0.600}{0.400 + 0.600}\right| = \frac{0.600}{1.000} = 0.600 < 1,
   $$
   damping perturbations cleanly to $13\%$ within four cycles!

3. **Converter negative incremental input resistance ($V_{\mathrm{in}} = 48.0\ \mathrm{V}$, $P_{\mathrm{out}} = 240.0\ \mathrm{W}$, $\eta = 96.0\%$):**
   Input power is $P_{\mathrm{in}} = 240.0 / 0.960 = 250.0\ \mathrm{W}$, giving:
   $$
   |R_{\mathrm{in}}| = \frac{48.0^2}{250.0} = \frac{2304}{250.0} = 9.216\ \Omega.
   $$

4. **Damped input LC filter peak output impedance ($L_f = 20.0\ \mu\mathrm{H}$, $C_f = 50.0\ \mu\mathrm{F}$, $Q_f = 5.00$):**
   $$
   Z_0 = \sqrt{\frac{20.0 \times 10^{-6}}{50.0 \times 10^{-6}}} = 0.6325\ \Omega \implies |Z_{o,\mathrm{pk}}| = (5.00)(0.6325) = 3.162\ \Omega,
   $$
   holding a $9.216 / 3.162 = 2.91\times$ ($9.3\ \mathrm{dB}$) Middlebrook separation against the $48\ \mathrm{V}$ converter.

5. **Middlebrook separation ratio audit ($V_{\mathrm{in}} = 24.0\ \mathrm{V}$, $P_{\mathrm{in}} = 144.0\ \mathrm{W}$, $|Z_{o,\mathrm{pk}}| = 0.800\ \Omega$):**
   $$
   |R_{\mathrm{in}}| = \frac{24.0^2}{144.0} = 4.00\ \Omega \implies \frac{|R_{\mathrm{in}}|}{|Z_{o,\mathrm{pk}}|} = \frac{4.00}{0.800} = 5.00\ (14.0\ \mathrm{dB\ margin}).
   $$

## Regimes and model breakdown

Three practical nuances refine textbook CMC and Middlebrook analysis:
- **High-frequency Ridley double pole at $f_{\mathrm{sw}} / 2$:** Discrete current sampling inside peak CMC actually introduces a pair of complex high-frequency poles right at half the switching frequency $f_{\mathrm{sw}} / 2$ whose damping $Q_p = 1 / (\pi (m_c D' - 0.5))$ (with $m_c = 1 + S_e / S_n$) peaks sharply if $S_e$ sits barely above $S_f / 2$, producing extra phase lag near $f_{\mathrm{sw}} / 5$.
- **Leading-edge blanking (LEB) against $C_{\mathrm{oss}}$ turn-on spikes:** When the MOSFET snaps ON, charging switch-node capacitance injects a brief $50\text{–}150\ \mathrm{ns}$ current spike into the sense shunt that would falsely trip the peak CMC comparator unless suppressed by an internal RC filter or leading-edge blanking window.
- **High-frequency input impedance transition:** Above the converter's voltage-loop crossover frequency $f_c$, feedback can no longer hold $P_{\mathrm{in}}$ constant, so $Z_{\mathrm{in}}(j\omega)$ transitions smoothly from negative resistance $-|R_{\mathrm{in}}|$ back to positive open-loop inductive impedance—meaning Middlebrook overlap is most dangerous when the input LC resonance falls *below* $f_c$.

All current-mode control and Middlebrook impedance models here are `synthetic-original` teaching constructions from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, and strictly non-operational, conferring NO UL/IEC safety certification, NO grid-tie or utility interconnection sign-off, NO high-voltage bench authorization, and no academic credit.
