# Single-Phase and Balanced Three-Phase AC Power

**Course:** Electrical Power, Microgrids & Facility Energy Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no licensing, utility interconnection, or energized switching claims.

## 1. Instantaneous, Active, Reactive, and Complex Power

In sinusoidal steady state at angular frequency $\omega = 2\pi f$, let a single-phase branch carry terminal RMS voltage $V$ and RMS current $I$ lagging by phase angle $\theta = \theta_v - \theta_i$:

$$v(t) = \sqrt{2}\, V \cos(\omega t), \qquad i(t) = \sqrt{2}\, I \cos(\omega t - \theta).$$

Multiplying $v(t)$ and $i(t)$ and applying the trigonometric product-to-sum identity separates instantaneous power $p(t)$ into two physically distinct terms:

$$p(t) = V I \cos\theta\,\left[1 + \cos(2\omega t)\right] + V I \sin\theta\,\sin(2\omega t) = P\left[1 + \cos(2\omega t)\right] + Q\sin(2\omega t).$$

The time-average real (active) power $P = VI\cos\theta$ (in watts, $\text{W}$) represents net irreversible energy transfer per cycle—mechanical shaft work, resistive heating, or electrochemical charging. The amplitude $Q = VI\sin\theta$ (in volt-amperes reactive, $\text{var}$) represents zero-average oscillatory energy sloshing between source and magnetic or electric storage elements at frequency $2\omega$. Packaging both into complex power $S$ preserves magnitude and phase:

$$S = \tilde{V}\tilde{I}^* = P + jQ, \qquad |S| = VI = \sqrt{P^2 + Q^2} \quad [\text{VA}].$$

By passive sign convention, an inductive load absorbs positive reactive power ($Q > 0$, lagging current, $\theta > 0$), whereas a capacitive bank supplies reactive power (equivalently absorbing $Q < 0$, leading current, $\theta < 0$). The displacement power factor is $\text{pf} = P / |S| = \cos\theta$. Because conductor ohmic heating scales with $I^2 R = (P^2 + Q^2)R / V^2$, transmitting reactive power raises feeder current and copper losses without delivering net energy.

## 2. First-Principles Derivation

### 2.1 Balanced Three-Phase Instantaneous Power Cancellation

To prove why balanced three-phase distribution eliminates single-phase $2\omega$ power pulsation, write a positive-sequence ($abc$) balanced wye source driving three identical phase impedances $Z_\phi = |Z_\phi|\angle\theta$:

$$v_a(t) = \sqrt{2}\,V_\phi \cos(\omega t), \qquad v_b(t) = \sqrt{2}\,V_\phi \cos(\omega t - 120^\circ), \qquad v_c(t) = \sqrt{2}\,V_\phi \cos(\omega t - 240^\circ),$$

$$i_a(t) = \sqrt{2}\,I_\phi \cos(\omega t - \theta), \qquad i_b(t) = \sqrt{2}\,I_\phi \cos(\omega t - \theta - 120^\circ), \qquad i_c(t) = \sqrt{2}\,I_\phi \cos(\omega t - \theta - 240^\circ).$$

Using $2\cos\alpha\cos\beta = \cos(\alpha - \beta) + \cos(\alpha + \beta)$ on each phase $k \in \{0, 1, 2\}$ (with shift $\phi_k = 120^\circ k$) yields:

$$p_k(t) = v_k(t) i_k(t) = V_\phi I_\phi \cos\theta + V_\phi I_\phi \cos(2\omega t - \theta - 240^\circ k).$$

Summing across all three phases isolates the constant average power from the double-frequency sum:

$$p_{3\phi}(t) = \sum_{k=0}^{2} p_k(t) = 3 V_\phi I_\phi \cos\theta + V_\phi I_\phi \operatorname{Re}\!\left\{e^{j(2\omega t - \theta)}\left(1 + e^{-j240^\circ} + e^{-j480^\circ}\right)\right\}.$$

Because $e^{-j480^\circ} = e^{-j120^\circ}$ and $e^{-j240^\circ} = e^{+j120^\circ}$, the geometric sum inside parentheses evaluates identically to zero:

$$1 + e^{+j120^\circ} + e^{-j120^\circ} = 1 + 2\cos(120^\circ) = 1 + 2\left(-\frac{1}{2}\right) = 0.$$

Therefore, every $2\omega$ oscillatory component cancels identically at every instant $t$:

$$p_{3\phi}(t) = 3 V_\phi I_\phi \cos\theta = P_{3\phi} = \text{const}.$$

Physically, whenever one phase crosses zero power, the other two phases supply compensating instantaneous power, yielding smooth shaft torque in balanced three-phase synchronous and induction machines without requiring large mechanical flywheels or DC-link storage.

### 2.2 Line-to-Line Phasor Geometry and $\Delta$–Y Impedance Equivalence

In a positive-sequence wye system with line-to-neutral phasors $\tilde{V}_{an} = V_\phi\angle 0^\circ$ and $\tilde{V}_{bn} = V_\phi\angle -120^\circ$, KVL gives the line-to-line phasor:

$$\tilde{V}_{ab} = \tilde{V}_{an} - \tilde{V}_{bn} = V_\phi\left(1 - e^{-j120^\circ}\right) = V_\phi\left(1 + \frac{1}{2} + j\frac{\sqrt{3}}{2}\right) = \sqrt{3}\,V_\phi e^{j30^\circ}.$$

Thus $V_{\text{LL}} = \sqrt{3}\,V_\phi$ and line-to-line voltages lead line-to-neutral voltages by $30^\circ$, while $I_L = I_\phi$. In a balanced delta load, each phase impedance $Z_\Delta$ connects directly across line-to-line voltage ($V_\phi = V_{\text{LL}}$), and KCL at node $a$ gives $\tilde{I}_a = \tilde{I}_{ab} - \tilde{I}_{ca} = I_\phi(1 - e^{j120^\circ}) = \sqrt{3}\,I_\phi e^{-j30^\circ}$, so $I_L = \sqrt{3}\,I_\phi$ and line current lags delta phase current by $30^\circ$.

To prove the balanced $\Delta$–Y impedance equivalence from terminal invariance, open terminal $c$ and compute the driving-point impedance $Z_{ab}$ seen between terminals $a$ and $b$:

- In the wye network, current enters $a$ through $Z_Y$ and exits $b$ through $Z_Y$ in series, so $Z_{ab,Y} = 2 Z_Y$.
- In the delta network, branch $Z_\Delta$ directly across $a\text{–}b$ sits in parallel with the two remaining branches $(Z_\Delta + Z_\Delta) = 2 Z_\Delta$ in series via open terminal $c$, giving:

$$Z_{ab,\Delta} = Z_\Delta \parallel 2 Z_\Delta = \frac{Z_\Delta \cdot 2 Z_\Delta}{Z_\Delta + 2 Z_\Delta} = \frac{2}{3} Z_\Delta.$$

Equating $Z_{ab,Y} = Z_{ab,\Delta}$ proves $2 Z_Y = \frac{2}{3} Z_\Delta$, or:

$$Z_Y = \frac{Z_\Delta}{3}, \qquad Z_\Delta = 3 Z_Y.$$

Checking total three-phase complex power confirms complete external equivalence:

$$S_{3\phi,\Delta} = 3 \frac{V_{\text{LL}}^2}{Z_\Delta^*} = 3 \frac{(\sqrt{3}\,V_\phi)^2}{(3 Z_Y)^*} = 3 \frac{V_\phi^2}{Z_Y^*} = \frac{V_{\text{LL}}^2}{Z_Y^*} = S_{3\phi,Y}.$$

Consequently, both configurations obey the universal balanced three-phase complex power law:

$$S_{3\phi} = P_{3\phi} + j Q_{3\phi} = \sqrt{3}\,V_{\text{LL}} I_L (\cos\theta + j\sin\theta), \qquad |S_{3\phi}| = \sqrt{3}\,V_{\text{LL}} I_L.$$

### 2.3 Variational Proof of Shunt Reactive Loss Minimization and Capacitance Sizing

Consider a balanced three-phase load drawing fixed active power $P$ and lagging reactive power $Q_L = P\tan\theta_1$ at regulated bus voltage $V_{\text{LL}}$ through an upstream three-phase feeder of per-phase resistance $R_{\text{line}}$. Connecting an idealized lossless shunt capacitor bank supplying leading reactive power $Q_C \ge 0$ leaves $P$ unchanged and reduces net upstream reactive flow to $Q_{\text{net}} = Q_L - Q_C$. Because $|S_{\text{up}}|^2 = P^2 + (Q_L - Q_C)^2 = 3 V_{\text{LL}}^2 I_L^2$, total three-phase feeder ohmic loss is:

$$P_{\text{loss}}(Q_C) = 3 I_L^2 R_{\text{line}} = \frac{P^2 + (Q_L - Q_C)^2}{V_{\text{LL}}^2} R_{\text{line}}.$$

Differentiating with respect to $Q_C$ at constant $P$ and $V_{\text{LL}}$ establishes the unique loss-minimizing compensation point:

$$\frac{dP_{\text{loss}}}{dQ_C} = -\frac{2(Q_L - Q_C)}{V_{\text{LL}}^2} R_{\text{line}} = 0 \implies Q_C^* = Q_L, \qquad \frac{d^2 P_{\text{loss}}}{dQ_C^2} = \frac{2 R_{\text{line}}}{V_{\text{LL}}^2} > 0.$$

Positive second derivative proves a strict global minimum at unity power factor ($Q_{\text{net}} = 0$, $\text{pf} = 1$). Over-compensating beyond $Q_C > Q_L$ drives leading reactive current back up the feeder and increases $I^2 R$ losses symmetrically. For partial compensation from initial $\text{pf}_1 = \cos\theta_1$ to target lagging $\text{pf}_2 = \cos\theta_2$:

$$Q_C = Q_1 - Q_2 = P(\tan\theta_1 - \tan\theta_2), \qquad \frac{I_{L,2}}{I_{L,1}} = \frac{\text{pf}_1}{\text{pf}_2}, \qquad \frac{P_{\text{loss},2}}{P_{\text{loss},1}} = \left(\frac{\text{pf}_1}{\text{pf}_2}\right)^2.$$

Finally, to translate target bank rating $Q_C$ into per-phase capacitance at angular frequency $\omega = 2\pi f$:
- For a **wye-connected** capacitor bank, each capacitor sustains $V_\phi = V_{\text{LL}}/\sqrt{3}$, so $Q_C = 3 \omega C_Y V_\phi^2 = \omega C_Y V_{\text{LL}}^2$, giving $C_Y = \frac{Q_C}{\omega V_{\text{LL}}^2}$.
- For a **delta-connected** capacitor bank, each capacitor sustains full line-to-line voltage $V_{\text{LL}}$, so $Q_C = 3 \omega C_\Delta V_{\text{LL}}^2$, giving:

$$C_\Delta = \frac{Q_C}{3 \omega V_{\text{LL}}^2} = \frac{C_Y}{3}.$$

A delta bank requires one-third the per-phase capacitance of an equivalent wye bank for the same $Q_C$, though each dielectric element must withstand $\sqrt{3}\times$ higher RMS voltage.

## 3. Quantitative Scaling & Regime Comparison

| Operating Regime | Phase Angle $\theta$ & $\text{pf}$ | Reactive Flow $Q$ | Line Current Scaling $I_L / I_{L,\text{unity}}$ | Ohmic Loss Multiplier $(1/\text{pf})^2$ | Dominant Engineering Implication |
| --- | --- | --- | --- | --- | --- |
| Pure resistive / unity PF | $\theta = 0^\circ$, $\text{pf} = 1.00$ | $Q = 0$ | $1.000$ | $1.000$ | Minimum $I^2 R$ loss for fixed $P$ and $V_{\text{LL}}$ |
| Well-compensated lagging | $\theta = 18.2^\circ$, $\text{pf} = 0.95$ | $Q = +0.329\,P$ | $1.053$ | $1.108$ | Practical target balancing bank size vs. diminishing returns |
| Moderate motor load | $\theta = 36.9^\circ$, $\text{pf} = 0.80$ | $Q = +0.750\,P$ | $1.250$ | $1.563$ | $56\%$ extra feeder copper loss; strong shunt var payback |
| Heavily lagging induction | $\theta = 45.6^\circ$, $\text{pf} = 0.70$ | $Q = +1.020\,P$ | $1.429$ | $2.041$ | More than double $I^2 R$ loss; significant inductive voltage sag |
| Over-compensated leading | $\theta = -25.8^\circ$, $\text{pf} = 0.90$ | $Q = -0.484\,P$ | $1.111$ | $1.235$ | Raises feeder current again; risks light-load voltage rise |
| Unbalanced / distorted load | Multi-harmonic spectrum | Non-sinusoidal $D$ | Exceeds $P / (\sqrt{3}\,V_{\text{LL}}\cos\theta_1)$ | Elevated + neutral heating | $2\omega$ pulsation returns; linear shunt vars cannot cancel harmonics |

## 4. Worked Example: Three-Phase Compensation on `SynthBus-1`

Consider synthetic industrial feeder `SynthBus-1` operating at balanced $V_{\text{LL}} = 480.0\text{ V}$, $60.0\text{ Hz}$ ($\omega = 376.99\text{ rad/s}$), supplying a balanced load of $P = 180.0\text{ kW}$ at lagging $\text{pf}_1 = 0.720$.

1. **Initial apparent power and line current:** $|S_1| = 180.0 / 0.720 = 250.0\text{ kVA}$, giving $I_{L,1} = 250{,}000 / (\sqrt{3} \times 480.0) = 300.70\text{ A}$ and $Q_1 = 180.0 \tan(\arccos 0.720) = 180.0 \times 0.9639 = 173.50\text{ kvar}$.
2. **Shunt compensation to $\text{pf}_2 = 0.960$ lagging:** Target reactive demand is $Q_2 = 180.0 \tan(\arccos 0.960) = 180.0 \times 0.2917 = 52.50\text{ kvar}$, so required capacitor rating is $Q_C = 173.50 - 52.50 = 121.00\text{ kvar}$.
3. **Reduced line current and loss ratio:** New apparent power is $|S_2| = 180.0 / 0.960 = 187.50\text{ kVA}$, lowering line current to $I_{L,2} = 225.53\text{ A}$ (a $25.0\%$ current reduction) and cutting upstream feeder $I^2 R$ loss to $(0.720/0.960)^2 = 0.5625$ ($56.25\%$) of its uncompensated value.
4. **Per-phase capacitance comparison:** Implementing $Q_C = 121.00\text{ kvar}$ in wye requires $C_Y = 121{,}000 / (376.99 \times 480.0^2) = 1393\ \mu\text{F}$ per phase, whereas a delta bank requires one-third as much capacitance per leg: $C_\Delta = C_Y / 3 = 464.4\ \mu\text{F}$.

## 5. Model Breakdown & Engineering Confounders

- **Harmonic current distortion and parallel $LC$ resonance:** Under nonlinear six-pulse rectifiers or variable-frequency drives, harmonic currents inflate $I_{\text{rms}}$ without transferring fundamental active power, depressing true power factor below $\cos\theta_1$. Worse, connecting undamped shunt capacitors can form a parallel resonance with upstream transformer inductance near the 5th or 7th harmonic, amplifying harmonic currents instead of reducing them.
- **Phase unbalance and $2\omega$ ripple resurgence:** Single-phase loads unevenly distributed across phases $a, b, c$ break the $1 + e^{j120^\circ} + e^{-j120^\circ} = 0$ cancellation, reintroducing double-frequency torque ripple and non-zero neutral current $I_N = \tilde{I}_a + \tilde{I}_b + \tilde{I}_c$.
- **Voltage-dependent reactive output:** Because $Q_C = \omega C_Y V_{\text{LL}}^2$, a $10\%$ bus voltage sag reduces shunt capacitor var support by $19\%$, precisely when reactive voltage support is most needed; conversely, leaving fixed banks connected during light load drives leading power factor and steady overvoltage.
- **Non-zero capacitor switching transients and dielectric loss:** Energizing uncharged banks excites high-frequency inrush currents governed by $\sqrt{L_{\text{src}}/C}$, while real polypropylene dielectrics exhibit small dissipation factors ($\tan\delta \sim 0.0002\text{–}0.001$).

All bus values here are synthetic teaching inputs; this reading provides no electrical licensing qualification, NEC/IEEE compliance claim, utility interconnection advice, or energized switching procedure.
