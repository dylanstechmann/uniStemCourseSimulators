# Balanced Three-Phase Y- and Delta-Connected Systems and Three-Phase Power

**Course:** Electrical Circuits II (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational utility-grid, clinical-device, or licensing claims.

## 1. Phase Sequence, Y–$\Delta$ Topologies, and Three-Phase Quantities

A balanced three-phase source comprises three equal-magnitude sinusoidal voltages separated symmetrically by $120^\circ$. Defining the complex rotation operator $a \triangleq e^{j120^\circ} = -\frac{1}{2} + j\frac{\sqrt{3}}{2}$ (which satisfies $a^3 = 1$ and $1 + a + a^2 = 0$), the **positive ($abc$) sequence** takes phase $a$ as reference:

$$\mathbf{V}_{an} = V_\phi\angle 0^\circ, \qquad \mathbf{V}_{bn} = a^2\mathbf{V}_{an} = V_\phi\angle -120^\circ, \qquad \mathbf{V}_{cn} = a\mathbf{V}_{an} = V_\phi\angle +120^\circ,$$

whereas the **negative ($acb$) sequence** swaps phases $b$ and $c$ ($\mathbf{V}_{bn} = V_\phi\angle +120^\circ$, $\mathbf{V}_{cn} = V_\phi\angle -120^\circ$). Sources and loads each appear in either **wye (Y)** configuration (three legs meeting at a neutral node $n$ or $N$) or **delta ($\Delta$)** configuration (three legs joined end-to-end in a closed triangle without a neutral), producing four classical balanced interconnects: Y–Y, Y–$\Delta$, $\Delta$–Y, and $\Delta$–$\Delta$. Because the phasor sum of any balanced triad vanishes identically ($\mathbf{V}_{an} + \mathbf{V}_{bn} + \mathbf{V}_{cn} = V_\phi(1 + a^2 + a) = 0$), a closed $\Delta$ source produces zero circulating steady-state current around its own loop under balanced excitation.

## 2. First-Principles Derivation: Line-to-Phase Phasors, Per-Phase Reduction, Constant Power, and Two-Wattmeter Proofs

### 2.1 Exact $\sqrt{3}\angle \pm 30^\circ$ Line-to-Phase Phasor Proof and Balanced Per-Phase Reduction

Apply KVL around the $a$–$b$–$n$ loop of a balanced positive-sequence ($abc$) Y-connected source:

$$\mathbf{V}_{ab} = \mathbf{V}_{an} - \mathbf{V}_{bn} = V_\phi\bigl(1 - e^{-j120^\circ}\bigr) = V_\phi\!\left[1 - \left(-\frac{1}{2} - j\frac{\sqrt{3}}{2}\right)\right] = V_\phi\!\left(\frac{3}{2} + j\frac{\sqrt{3}}{2}\right) = \sqrt{3}\,V_\phi\,e^{+j30^\circ}.$$

By cyclic symmetry, $\mathbf{V}_{bc} = \sqrt{3}\,V_\phi\angle -90^\circ$ and $\mathbf{V}_{ca} = \sqrt{3}\,V_\phi\angle +150^\circ$. Thus, in an $abc$ Y-source, line-to-line voltages are $\sqrt{3}$ times larger than phase voltages and **lead** their corresponding phase voltages by $30^\circ$ (in the $acb$ sequence, the factor becomes $1 - e^{+j120^\circ} = \sqrt{3}\,e^{-j30^\circ}$, so line voltages *lag* by $30^\circ$).

Dually, apply KCL at terminal $a$ of a balanced $abc$ $\Delta$-connected load whose leg currents satisfy $\mathbf{I}_{ca} = a\mathbf{I}_{ab} = \mathbf{I}_{ab}e^{+j120^\circ}$:

$$\mathbf{I}_a = \mathbf{I}_{ab} - \mathbf{I}_{ca} = \mathbf{I}_{ab}\bigl(1 - e^{+j120^\circ}\bigr) = \mathbf{I}_{ab}\!\left(\frac{3}{2} - j\frac{\sqrt{3}}{2}\right) = \sqrt{3}\,\mathbf{I}_{ab}\,e^{-j30^\circ}.$$

Line currents entering a balanced $abc$ $\Delta$ load are $\sqrt{3}$ times larger than phase leg currents and **lag** their corresponding leg currents by $30^\circ$.

Now prove the **$\Delta$-to-Y equivalence** $\mathbf{Z}_Y = \mathbf{Z}_\Delta / 3$ directly from terminal port currents. For a balanced $\Delta$ load with leg impedance $\mathbf{Z}_\Delta$, $\mathbf{I}_{ab} = \mathbf{V}_{ab}/\mathbf{Z}_\Delta$, so substituting both $\sqrt{3}\angle \pm 30^\circ$ proofs gives

$$\mathbf{I}_a = \sqrt{3}\,e^{-j30^\circ}\frac{\mathbf{V}_{ab}}{\mathbf{Z}_\Delta} = \sqrt{3}\,e^{-j30^\circ}\frac{\sqrt{3}\,e^{+j30^\circ}\mathbf{V}_{an}}{\mathbf{Z}_\Delta} = \frac{3\mathbf{V}_{an}}{\mathbf{Z}_\Delta} = \frac{\mathbf{V}_{an}}{\mathbf{Z}_\Delta / 3}.$$

Notice the exact cancellation of $e^{-j30^\circ} e^{+j30^\circ} = 1$ and $\sqrt{3}\cdot\sqrt{3} = 3$! Comparing with a balanced Y–Y network (line impedance $\mathbf{Z}_{\mathrm{line}}$, load impedance $\mathbf{Z}_Y$, neutral return impedance $\mathbf{Z}_n$), write nodal KCL at load neutral $N$ with source neutral $n$ as reference:

$$\mathbf{V}_{Nn}\!\left(\frac{3}{\mathbf{Z}_{\mathrm{line}} + \mathbf{Z}_Y} + \frac{1}{\mathbf{Z}_n}\right) = \frac{\mathbf{V}_{an} + \mathbf{V}_{bn} + \mathbf{V}_{cn}}{\mathbf{Z}_{\mathrm{line}} + \mathbf{Z}_Y} = 0 \implies \mathbf{V}_{Nn} = 0, \qquad \mathbf{I}_n = \frac{\mathbf{V}_{Nn}}{\mathbf{Z}_n} = 0.$$

Because $\mathbf{V}_{Nn} = 0$ identically regardless of whether a neutral conductor exists ($\mathbf{Z}_n = 0$ or $\mathbf{Z}_n = \infty$), any balanced Y–Y, Y–$\Delta$, $\Delta$–Y, or $\Delta$–$\Delta$ circuit collapses into a **single-phase equivalent circuit**:

$$\mathbf{I}_a = \frac{\mathbf{V}_{an}}{\mathbf{Z}_{\mathrm{line}} + \mathbf{Z}_Y}, \qquad \mathbf{I}_b = \mathbf{I}_a\angle -120^\circ, \qquad \mathbf{I}_c = \mathbf{I}_a\angle +120^\circ.$$

### 2.2 Proof of Ripple-Free Constant Instantaneous Three-Phase Power

Let a balanced three-phase load carry phase voltages $v_k(t) = \sqrt{2}\,V_\phi \cos(\omega t - 2\pi k/3)$ and phase currents $i_k(t) = \sqrt{2}\,I_\phi \cos(\omega t - 2\pi k/3 - \theta)$ for $k \in \{0, 1, 2\}$. Summing instantaneous power across all three phases via $2\cos\alpha\cos\beta = \cos(\alpha - \beta) + \cos(\alpha + \beta)$ gives

$$p_{3\phi}(t) = \sum_{k=0}^{2} v_k(t)\,i_k(t) = 3 V_\phi I_\phi \cos\theta + V_\phi I_\phi \sum_{k=0}^{2} \cos\!\left(2\omega t - \theta - \frac{4\pi k}{3}\right).$$

Because the three double-frequency angles $\{0, -240^\circ, -480^\circ\} \equiv \{0^\circ, +120^\circ, -120^\circ\}$ form a balanced unit triad, $\sum_{k=0}^2 \cos(2\omega t - \theta - 4\pi k/3) = \operatorname{Re}\!\left\{e^{j(2\omega t - \theta)}(1 + a + a^2)\right\} = 0$ identically for all $t$! Therefore, total instantaneous three-phase power is **strictly constant in time**—eliminating the $2\omega$ torque pulsation inherent to single-phase AC machines:

$$p_{3\phi}(t) \equiv P_{3\phi} = 3 V_\phi I_\phi \cos\theta = \sqrt{3}\,V_L I_L \cos\theta, \qquad Q_{3\phi} = \sqrt{3}\,V_L I_L \sin\theta, \qquad |\mathbf{S}_{3\phi}| = \sqrt{3}\,V_L I_L.$$

### 2.3 Blondel's Theorem and Two-Wattmeter Total and Reactive Power Proof

In **any** three-wire three-phase load (balanced or unbalanced, linear or nonlinear), KCL with no fourth neutral return enforces $i_a(t) + i_b(t) + i_c(t) = 0 \implies i_c(t) = -i_a(t) - i_b(t)$. Substituting into total instantaneous power relative to an arbitrary reference potential $v_0$ gives

$$p_{3\phi}(t) = v_{a0}i_a + v_{b0}i_b + v_{c0}(-i_a - i_b) = (v_{a0} - v_{c0})i_a + (v_{b0} - v_{c0})i_b = v_{ac}(t)\,i_a(t) + v_{bc}(t)\,i_b(t).$$

Taking the time average proves **Blondel's Theorem** for $N = 3$ wires: exactly $N - 1 = 2$ wattmeters—$W_1$ with current coil in line $a$ and potential across $a$–$c$, and $W_2$ with current coil in line $b$ and potential across $b$–$c$ (using line $c$ as common potential reference)—measure exact total active power $P_{3\phi} = W_1 + W_2$ even under arbitrary imbalance!

Now restrict to a **balanced $abc$-sequence load** with impedance phase angle $\theta = \angle\mathbf{Z}_Y$ (taking $\mathbf{V}_{an} = V_\phi\angle 0^\circ$, $\mathbf{I}_a = I_L\angle -\theta$, $\mathbf{I}_b = I_L\angle(-120^\circ - \theta)$). From §2.1, the two potential-coil line voltages are $\mathbf{V}_{ac} = -\mathbf{V}_{ca} = V_L\angle -30^\circ$ and $\mathbf{V}_{bc} = V_L\angle -90^\circ$. Evaluating the real part of $\mathbf{V}\mathbf{I}^*$ for each wattmeter yields:

$$W_1 = \operatorname{Re}\!\left\{\mathbf{V}_{ac}\mathbf{I}_a^*\right\} = V_L I_L \cos\!\bigl(-30^\circ - (-\theta)\bigr) = V_L I_L \cos(\theta - 30^\circ),$$

$$W_2 = \operatorname{Re}\!\left\{\mathbf{V}_{bc}\mathbf{I}_b^*\right\} = V_L I_L \cos\!\bigl(-90^\circ - (-120^\circ - \theta)\bigr) = V_L I_L \cos(\theta + 30^\circ).$$

Expanding $\cos(\theta \mp 30^\circ) = \frac{\sqrt{3}}{2}\cos\theta \pm \frac{1}{2}\sin\theta$ and forming the sum and difference proves both exact power reconstructions simultaneously:

$$W_1 + W_2 = \sqrt{3}\,V_L I_L \cos\theta = P_{3\phi}, \qquad \sqrt{3}\,(W_1 - W_2) = \sqrt{3}\,V_L I_L \sin\theta = Q_{3\phi},$$

$$\tan\theta = \frac{Q_{3\phi}}{P_{3\phi}} = \frac{\sqrt{3}\,(W_1 - W_2)}{W_1 + W_2}, \qquad \mathrm{pf} = \cos\theta = \frac{W_1 + W_2}{\sqrt{(W_1 + W_2)^2 + 3(W_1 - W_2)^2}}.$$

Inspecting $W_2 = V_L I_L \cos(\theta + 30^\circ)$ reveals four landmark regimes: $W_1 = W_2$ at unity power factor ($\theta = 0^\circ$), $W_2 > 0$ for $\theta \in (0^\circ, 60^\circ)$, $W_2 = 0$ at exact $\theta = 60^\circ$ ($\mathrm{pf} = 0.500$ lagging), and **$W_2 < 0$** whenever $\theta > 60^\circ$ ($\mathrm{pf} < 0.500$ lagging)! In a negative-$W_2$ measurement, subtracting a negative number increases $W_1 - W_2 = W_1 + |W_2|$, reflecting large inductive reactive power.

## 3. Quantitative Scaling & Regime Comparison Table

| Three-Phase Regime / Load Angle | Line vs. Phase Ratio ($abc$) | Wattmeter Ratio $W_2 / W_1$ | Total Active Power $P_{3\phi}$ | Total Reactive Power $Q_{3\phi}$ |
| --- | --- | --- | --- | --- |
| Balanced Y load, unity PF ($\theta = 0^\circ$) | $V_L = \sqrt{3}\,V_\phi$, $I_L = I_\phi$ | $+1.000$ ($W_1 = W_2$) | $\sqrt{3}\,V_L I_L = 2 W_1$ | $0\text{ var}$ |
| Balanced $\Delta$ load, $\theta = 30^\circ$ lagging ($\mathrm{pf} = 0.866$) | $V_L = V_\phi$, $I_L = \sqrt{3}\,I_\phi$ | $+0.500$ ($W_1 = 2 W_2$) | $1.500\,V_L I_L$ | $0.866\,V_L I_L$ |
| Balanced load, $\theta = 60^\circ$ lagging ($\mathrm{pf} = 0.500$) | $\mathbf{Z}_Y = \mathbf{Z}_\Delta / 3$ | $0.000$ ($W_2 = 0$) | $0.866\,V_L I_L = W_1$ | $1.500\,V_L I_L = \sqrt{3}\,W_1$ |
| Deeply lagging load ($\theta = 75^\circ$, $\mathrm{pf} = 0.259$) | $\mathbf{I}_a$ lags $\mathbf{V}_{an}$ by $75^\circ$ | $-0.366$ ($W_2 < 0$!) | $W_1 - |W_2|$ | $\sqrt{3}\,(W_1 + |W_2|)$ |
| Balanced pure inductor ($\theta = +90^\circ$) | Purely imaginary $\mathbf{Z}_Y$ | $-1.000$ ($W_2 = -W_1$) | $0\text{ W}$ | $\sqrt{3}\,V_L I_L = 2\sqrt{3}\,W_1$ |

## 4. Worked Example: Balanced Y Source Feeding a $\Delta$ Load

A synthetic balanced $480\text{ V}_{\mathrm{rms}}$ (line-to-line), $abc$-sequence Y source feeds a balanced $\Delta$ load whose three legs each have impedance $\mathbf{Z}_\Delta = 36.0 + j27.0\ \Omega$ over lossless lines.

1. **Equivalent Y impedance and line current:** Converting $\Delta \to \text{Y}$ gives $\mathbf{Z}_Y = \mathbf{Z}_\Delta/3 = 12.0 + j9.0\ \Omega = 15.0\angle 36.87^\circ\ \Omega$. With phase voltage $V_\phi = 480/\sqrt{3} = 277.13\text{ V}_{\mathrm{rms}}$, the line and $\Delta$-leg current magnitudes are
   $$I_L = \frac{277.13}{15.0} = 18.48\text{ A}_{\mathrm{rms}}, \qquad I_{\phi,\Delta} = \frac{I_L}{\sqrt{3}} = 10.67\text{ A}_{\mathrm{rms}}.$$
2. **Three-phase active, reactive, and two-wattmeter readings:** With $\cos\theta = 12/15 = 0.800$ and $\sin\theta = 9/15 = 0.600$,
   $$P_{3\phi} = \sqrt{3}\,(480)(18.475)(0.800) = 12{,}288\text{ W}, \qquad Q_{3\phi} = \sqrt{3}\,(480)(18.475)(0.600) = 9216\text{ var}.$$
   Checking via per-phase Y power: $3 \times (18.4752)^2 \times 12.0 = 12{,}288\text{ W}$. Two wattmeters referenced to line $c$ read $W_1 = (480)(18.4752)\cos(6.87^\circ) = 8804.3\text{ W}$ and $W_2 = (480)(18.4752)\cos(66.87^\circ) = 3483.7\text{ W}$, verifying $W_1 + W_2 = 12{,}288\text{ W}$ and $\sqrt{3}\,(W_1 - W_2) = 9216\text{ var}$ exactly.

## 5. Model Breakdown & Bench Confounders

1. **Unbalanced Loads and Neutral-Point Shift:** If one phase impedance drifts from the other two ($\mathbf{Z}_a \neq \mathbf{Z}_b$), $\mathbf{V}_{Nn} \neq 0$ in an ungrounded Y load, distorting phase voltages unevenly across legs and invalidating single-line per-phase reduction and $Q_{3\phi} = \sqrt{3}(W_1 - W_2)$ (though $P_{3\phi} = W_1 + W_2$ still holds in any 3-wire system!).
2. **Four-Wire Systems with Neutral Current:** When an unbalanced or nonlinear four-wire Y load carries nonzero neutral current $i_n = -(i_a + i_b + i_c) \neq 0$, Blondel's theorem requires $N - 1 = 3$ wattmeters; two wattmeters miss the zero-sequence power component entirely.
3. **Triplen (3rd, 9th, 15th) Harmonics in Balanced Nonlinear Loads:** Because $3 \times 120^\circ = 360^\circ$, third-harmonic currents in all three phases are *in phase* (zero sequence) rather than $120^\circ$ apart; they sum constructively to $3 I_3$ inside a Y neutral conductor or circulate continuously inside a closed $\Delta$ winding even under perfectly symmetric loads.
4. **Reversed Phase Sequence ($acb$ vs. $abc$):** Swapping any two supply lines flips the sign of $\pm 30^\circ$ in $W_1$ and $W_2$, inverting the sign of $\sqrt{3}(W_1 - W_2)$ and reversing the rotation direction of three-phase induction motors.

All three-phase buses and load ratings in this module are synthetic pedagogical teaching models and carry no utility substation design, relay protection, NEC/IEEE installation, or electrical safety certification claims.
