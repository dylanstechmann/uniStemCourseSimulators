# Single-Phase and Balanced Three-Phase AC Power

**Course:** Electrical Power, Microgrids & Facility Energy Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no licensing, utility interconnection, or energized switching claims.

## 1. Instantaneous, Active, Reactive, and Complex Power

In sinusoidal steady state at angular frequency $\omega = 2\pi f$, let a single-phase branch carry terminal RMS voltage $V$ and RMS current $I$ lagging by phase angle $\theta = \theta_v - \theta_i$:

$$v(t) = \sqrt{2} V \cos(\omega t), \qquad i(t) = \sqrt{2} I \cos(\omega t - \theta).$$

Multiplying $v(t)$ and $i(t)$ and applying the cosine product identity separates instantaneous power $p(t)$ into two physically distinct terms:

$$p(t) = V I \cos\theta\,[1 + \cos(2\omega t)] + V I \sin\theta\,\sin(2\omega t) = P[1 + \cos(2\omega t)] + Q\sin(2\omega t).$$

The time-average real (active) power $P = VI\cos\theta$ (in watts, $\text{W}$) represents net irreversible energy transfer per cycle—mechanical shaft work, resistive heating, or electrochemical charging. The amplitude $Q = VI\sin\theta$ (in volt-amperes reactive, $\text{var}$) represents zero-average oscillatory energy sloshing between source and magnetic or electric storage elements at frequency $2\omega$. Packaging both into complex power $S$ preserves magnitude and phase:

$$S = \tilde{V}\tilde{I}^* = P + jQ, \qquad |S| = VI = \sqrt{P^2 + Q^2} \quad [\text{VA}].$$

By passive sign convention, an inductive load absorbs positive reactive power ($Q > 0$, lagging current, $\theta > 0$), whereas a capacitive bank supplies reactive power (or absorbs $Q < 0$, leading current, $\theta < 0$). The displacement power factor is $\text{pf} = P / |S| = \cos\theta$. Because conductor ohmic heating scales with $I^2 R = (P^2 + Q^2)R / V^2$, transmitting reactive power raises feeder current and copper losses without delivering net energy.

## 2. Balanced Three-Phase Systems and Wye–Delta Conversions

Facility power distribution uses balanced three-phase networks with $120^\circ$ phase separation because total instantaneous three-phase power is constant ($p_{3\phi}(t) = 3 V_\phi I_\phi \cos\theta = P_{3\phi}$), eliminating the $2\omega$ torque pulsation inherent to single-phase loads.

For a balanced **wye (Y)** source or load with neutral reference, line-to-line voltage magnitude exceeds phase (line-to-neutral) voltage by $\sqrt{3}$ and leads by $30^\circ$ in positive sequence ($abc$), while line current equals phase current:

$$V_{\text{LL}} = \sqrt{3}\, V_\phi, \qquad I_L = I_\phi.$$

For a balanced **delta ($\Delta$)** load, each phase element sees full line-to-line voltage while line current splits across two adjacent delta branches:

$$V_\phi = V_{\text{LL}}, \qquad I_L = \sqrt{3}\, I_\phi, \qquad Z_Y = \frac{Z_\Delta}{3}.$$

Summing across three identical phases gives the universal balanced three-phase power identities valid for both Y and $\Delta$ connections:

$$P_{3\phi} = \sqrt{3}\, V_{\text{LL}} I_L \cos\theta, \qquad Q_{3\phi} = \sqrt{3}\, V_{\text{LL}} I_L \sin\theta, \qquad |S_{3\phi}| = \sqrt{3}\, V_{\text{LL}} I_L.$$

Notice the power equivalence check: converting a delta load $Z_\Delta$ to its wye equivalent $Z_Y = Z_\Delta / 3$ preserves total complex power because $S_{3\phi} = 3 V_{\text{LL}}^2 / Z_\Delta^* = 3 (V_{\text{LL}}/\sqrt{3})^2 / (Z_\Delta^*/3) = V_{\text{LL}}^2 / Z_Y^*$.

## 3. Shunt Capacitive Power-Factor Correction

When a facility serves a lagging inductive load drawing fixed active power $P$ at initial power factor $\text{pf}_1 = \cos\theta_1$, initial reactive demand is $Q_1 = P \tan\theta_1$. Connecting an idealized shunt capacitor bank in parallel holds terminal voltage constant and supplies leading reactive power $-Q_C$ without altering $P$. To raise the combined bus power factor to $\text{pf}_2 = \cos\theta_2$ (lagging), the net reactive demand becomes $Q_2 = P \tan\theta_2$, requiring capacitive compensation:

$$Q_C = Q_1 - Q_2 = P(\tan\theta_1 - \tan\theta_2).$$

In a three-phase bus at line-to-line RMS voltage $V_{\text{LL}}$ and frequency $\omega = 2\pi f$, the required per-phase equivalent wye capacitance is $C_Y = Q_C / (\omega V_{\text{LL}}^2)$, or equivalently $C_\Delta = C_Y / 3$ for a delta-connected bank. Reducing $|S|$ from $P/\text{pf}_1$ to $P/\text{pf}_2$ reduces upstream line current by the factor $\text{pf}_1 / \text{pf}_2$ and cuts upstream $I^2 R$ distribution losses by $(\text{pf}_1 / \text{pf}_2)^2$.

## 4. Worked Example: Three-Phase Compensation on `SynthBus-1`

Consider synthetic industrial feeder `SynthBus-1` operating at balanced $V_{\text{LL}} = 480.0\text{ V}$, $60.0\text{ Hz}$, supplying a balanced load of $P = 180.0\text{ kW}$ at lagging $\text{pf}_1 = 0.720$.

1. **Initial apparent power and line current:** $|S_1| = 180.0 / 0.720 = 250.0\text{ kVA}$, giving $I_{L,1} = 250{,}000 / (\sqrt{3} \times 480.0) = 300.70\text{ A}$ and $Q_1 = 180.0 \tan(\arccos 0.720) = 180.0 \times 0.9639 = 173.50\text{ kvar}$.
2. **Shunt compensation to $\text{pf}_2 = 0.960$ lagging:** Target reactive demand is $Q_2 = 180.0 \tan(\arccos 0.960) = 180.0 \times 0.2917 = 52.50\text{ kvar}$, so required capacitor rating is $Q_C = 173.50 - 52.50 = 121.00\text{ kvar}$.
3. **Reduced line current and loss ratio:** New apparent power is $|S_2| = 180.0 / 0.960 = 187.50\text{ kVA}$, lowering line current to $I_{L,2} = 225.53\text{ A}$ (a $25.0\%$ current reduction) and cutting upstream feeder $I^2 R$ loss to $(0.720/0.960)^2 = 0.5625$ ($56.25\%$) of its uncompensated value.

## 5. Modeling Assumptions and Non-Operational Boundaries

The identities above assume pure sinusoidal waveforms, strictly balanced three-phase impedances, constant terminal voltage, and zero series resonance between shunt capacitors and upstream source inductance. Under nonlinear rectifier loads, harmonic currents distort total RMS current so $\text{pf}_{\text{true}} < \cos\theta_1$, and shunt capacitors can excite harmonic parallel resonances. All bus values here are synthetic teaching inputs; this reading provides no electrical licensing qualification, NEC/IEEE compliance claim, utility interconnection advice, or energized switching procedure.
