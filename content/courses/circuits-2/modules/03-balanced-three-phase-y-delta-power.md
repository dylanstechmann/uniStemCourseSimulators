# Balanced Three-Phase Y- and Delta-Connected Systems and Three-Phase Power

**Course:** Electrical Circuits II (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational utility-grid, clinical-device, or licensing claims.

## 1. Phase Sequence, Line-to-Line vs. Phase Quantities, and Y–$\Delta$ Equivalence

A balanced three-phase source comprises three equal-magnitude sinusoids separated by $120^\circ$. In the **positive ($abc$) sequence**, taking phase $a$ as reference gives $\mathbf{V}_{an} = V_\phi\angle 0^\circ$, $\mathbf{V}_{bn} = V_\phi\angle -120^\circ$, and $\mathbf{V}_{cn} = V_\phi\angle +120^\circ$ (whereas the negative $acb$ sequence swaps phases $b$ and $c$). Applying KVL around the $a$–$b$–$n$ loop of a Y-connected source yields the line-to-line voltage $\mathbf{V}_{ab} = \mathbf{V}_{an} - \mathbf{V}_{bn} = \sqrt{3}\,V_\phi\angle +30^\circ$: line voltages are $\sqrt{3}$ times phase voltages in magnitude and lead their respective phase voltages by $30^\circ$ in the $abc$ sequence.

By dual symmetry in a balanced $\Delta$-connected load (where line voltages sit directly across each leg impedance $\mathbf{Z}_\Delta$), the line current entering terminal $a$ satisfies $\mathbf{I}_a = \mathbf{I}_{ab} - \mathbf{I}_{ca} = \sqrt{3}\,I_\phi\angle -30^\circ$ relative to $\mathbf{I}_{ab}$ in the $abc$ sequence. A balanced $\Delta$-connected load of leg impedance $\mathbf{Z}_\Delta$ draws identical line currents and three-phase power as a balanced Y-connected load with per-phase impedance

$$\mathbf{Z}_Y = \frac{\mathbf{Z}_\Delta}{3}.$$

Converting every balanced $\Delta$ source or load to its equivalent Y form—and recognizing that in a balanced Y–Y system with balanced line impedances $\mathbf{Z}_{\text{line}}$, the neutral-to-neutral voltage $\mathbf{V}_{Nn}$ is identically zero—reduces the entire three-phase network to a **single-line per-phase equivalent circuit**:

$$\mathbf{I}_a = \frac{\mathbf{V}_{an}}{\mathbf{Z}_{\text{line}} + \mathbf{Z}_Y}, \qquad \mathbf{I}_b = \mathbf{I}_a\angle -120^\circ, \qquad \mathbf{I}_c = \mathbf{I}_a\angle +120^\circ.$$

## 2. Three-Phase Complex Power and the Two-Wattmeter Method

Because all three phases share identical voltage magnitude, current magnitude, and impedance phase angle $\theta = \theta_{V_\phi} - \theta_{I_\phi}$, total instantaneous power $p_{3\phi}(t) = p_a(t) + p_b(t) + p_c(t)$ is **strictly constant in time** (zero $2\omega$ pulsation!). In terms of RMS line voltage $V_L$ and RMS line current $I_L$:

$$P_{3\phi} = 3 V_\phi I_\phi \cos\theta = \sqrt{3}\,V_L I_L \cos\theta, \qquad Q_{3\phi} = \sqrt{3}\,V_L I_L \sin\theta, \qquad |\mathbf{S}_{3\phi}| = \sqrt{3}\,V_L I_L.$$

In any three-wire three-phase system (even unbalanced!), Blondel's theorem ensures total active power is measured by two wattmeters—for example, $W_1$ with current coil in line $a$ and potential across $a$–$c$, and $W_2$ with current coil in line $c$ and potential across $c$–$b$ (with $b$ as common potential reference). For a balanced $abc$ load with impedance angle $\theta$:

$$W_1 = V_L I_L \cos(\theta - 30^\circ), \qquad W_2 = V_L I_L \cos(\theta + 30^\circ),$$

yielding exact total active and reactive power from the sum and difference of the two readings:

$$P_{3\phi} = W_1 + W_2, \qquad Q_{3\phi} = \sqrt{3}\,(W_1 - W_2), \qquad \tan\theta = \frac{\sqrt{3}\,(W_1 - W_2)}{W_1 + W_2}.$$

Note that when $\theta > 60^\circ$ ($\text{pf} < 0.50$ lagging), $\cos(\theta + 30^\circ) < 0$ and $W_2$ reads negative!

## 3. Worked Example: Balanced Y Source Feeding a $\Delta$ Load

A synthetic balanced $480\text{ V}_{\text{rms}}$ (line-to-line), $abc$-sequence Y source feeds a balanced $\Delta$ load whose three legs each have impedance $\mathbf{Z}_\Delta = 36.0 + j27.0\ \Omega$ over lossless lines.

1. **Equivalent Y impedance and line current:** Converting $\Delta \to Y$ gives $\mathbf{Z}_Y = \mathbf{Z}_\Delta/3 = 12.0 + j9.0\ \Omega = 15.0\angle 36.87^\circ\ \Omega$. With phase voltage $V_\phi = 480/\sqrt{3} = 277.13\text{ V}_{\text{rms}}$, the line current magnitude is
   $$I_L = \frac{277.13}{15.0} = 18.48\text{ A}_{\text{rms}}, \qquad I_{\phi,\Delta} = \frac{I_L}{\sqrt{3}} = 10.67\text{ A}_{\text{rms}}.$$
2. **Three-phase active and reactive power:** With $\cos\theta = 12/15 = 0.80$ and $\sin\theta = 9/15 = 0.60$,
   $$P_{3\phi} = \sqrt{3}\,(480)(18.475)(0.80) = 12{,}288\text{ W}, \qquad Q_{3\phi} = \sqrt{3}\,(480)(18.475)(0.60) = 9216\text{ var}.$$
   Checking via per-phase Y power: $3 \times (18.4752)^2 \times 12.0 = 12{,}288\text{ W}$, confirming exact consistency.

## 4. Model Assumptions and Scope Boundaries

Per-phase reduction requires strict three-phase symmetry across source voltages, line impedances, and load legs; unbalanced faults, neutral-shift currents, and symmetrical components are excluded from this balanced steady-state module. All power numbers are pedagogical circuit calculations and carry no utility substation design, relay protection, or electrical safety certification claims.
