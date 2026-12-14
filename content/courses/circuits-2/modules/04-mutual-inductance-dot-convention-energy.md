# Magnetically Coupled Circuits, Mutual Inductance, Dot Convention, and Stored Energy

**Course:** Electrical Circuits II (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational utility-grid, clinical-device, or licensing claims.

## 1. Mutual Inductance, Dot Convention, and Coupling Coefficient $k$

When time-varying magnetic flux $\Phi_{21}(t)$ produced by current $i_1(t)$ in coil 1 links coil 2, Faraday's law induces a mutual electromotive force in coil 2 proportional to $di_1/dt$. For linear, stationary magnetic media, reciprocity guarantees a single symmetric **mutual inductance** $M = M_{12} = M_{21} \ge 0$ (in henries, $\text{H}$). The terminal voltage-current relations for two coupled coils with self-inductances $L_1, L_2$ are:

$$v_1 = L_1\frac{di_1}{dt} \pm M\frac{di_2}{dt}, \qquad v_2 = \pm M\frac{di_1}{dt} + L_2\frac{di_2}{dt}.$$

The **dot convention** encodes physical winding polarity unambiguously: *if a current enters (or leaves) the dotted terminal of one coil, its mutually induced open-circuit voltage in the second coil is positive at the dotted terminal of the second coil.* Consequently, when both currents $i_1$ and $i_2$ enter their respective dotted terminals (or both leave them), the mutual sign is $+M$; when one enters a dotted terminal and the other leaves a dotted terminal, the mutual sign is $-M$.

For two coils connected in series, the combined inductance is $L_{\text{eq}} = L_1 + L_2 + 2M$ in **series aiding** and $L_{\text{eq}} = L_1 + L_2 - 2M$ in **series opposing**. In parallel aiding or opposing without external coupling, inverting the $2\times 2$ inductance matrix yields $L_{\text{eq}} = \frac{L_1 L_2 - M^2}{L_1 + L_2 \mp 2M}$.

## 2. Magnetic Energy Bounds, T-Equivalent Circuit, and Linear Transformers

Total instantaneous magnetic energy stored in a linear coupled pair is

$$W(t) = \frac{1}{2}L_1 i_1^2 + \frac{1}{2}L_2 i_2^2 \pm M i_1 i_2.$$

Because passive magnetic coils cannot deliver net energy from rest ($W \ge 0$ for all real $i_1, i_2$), the quadratic form must remain positive semidefinite, imposing the fundamental **coupling coefficient** bound:

$$k = \frac{M}{\sqrt{L_1 L_2}}, \qquad 0 \le k \le 1.$$

For two coils sharing a common reference node (e.g., grounded bottom terminals), we can eliminate magnetic coupling analytically using an uncoupled three-inductor **T-equivalent** (or $\Pi$-equivalent) network:
- **Dots at matching ends:** $L_a = L_1 - M$, $L_b = L_2 - M$, and shunt stem $L_c = +M$.
- **Dots at opposite ends:** $L_a = L_1 + M$, $L_b = L_2 + M$, and shunt stem $L_c = -M$ (a mathematical circuit element that may take negative value when $M > L_1$ or $M > L_2$ while keeping the overall 2-port passive).

In sinusoidal steady state at frequency $\omega$, a **linear (air-core) transformer** with primary loop impedance $\mathbf{Z}_1$, secondary self-impedance $\mathbf{Z}_2$, mutual impedance $j\omega M$, and load $\mathbf{Z}_L$ satisfies $\mathbf{V}_1 = \mathbf{Z}_1\mathbf{I}_1 - j\omega M \mathbf{I}_2$ and $0 = -j\omega M \mathbf{I}_1 + (\mathbf{Z}_2 + \mathbf{Z}_L)\mathbf{I}_2$ (secondary loop current leaving the dot). Eliminating $\mathbf{I}_2$ gives the **reflected impedance** and total input impedance seen by the source:

$$\mathbf{Z}_{\text{in}} = \mathbf{Z}_1 + \mathbf{Z}_{\text{ref}}, \qquad \mathbf{Z}_{\text{ref}} = \frac{(\omega M)^2}{\mathbf{Z}_2 + \mathbf{Z}_L}.$$

Notice that $\mathbf{Z}_{\text{ref}}$ depends on $M^2$, so reversing the dot polarity flips the phase of $\mathbf{I}_2$ by $180^\circ$ without changing $\mathbf{Z}_{\text{in}}$! Furthermore, because $(\omega M)^2 / (R + jX)$ inverts the sign of the secondary reactance, an inductive secondary loop reflects a *capacitive* reactance into the primary.

## 3. Worked Example: Linear Transformer Input Impedance

Consider a synthetic linear transformer with $L_1 = 20.0\text{ mH}$, $L_2 = 45.0\text{ mH}$, coupling $k = 0.600$, primary winding resistance $R_1 = 4.00\ \Omega$, secondary winding resistance $R_2 = 6.00\ \Omega$, operating at $\omega = 500\text{ rad/s}$ with a purely resistive load $R_L = 10.0\ \Omega$.

1. **Mutual inductance:** $M = k\sqrt{L_1 L_2} = 0.600\sqrt{0.020 \times 0.045} = 0.600 \times 0.030 = 18.0\text{ mH}$, so $\omega M = 500 \times 0.018 = 9.00\ \Omega$.
2. **Primary and secondary self-impedances:** $\mathbf{Z}_1 = 4.00 + j(500 \times 0.020) = 4.00 + j10.0\ \Omega$, and $\mathbf{Z}_2 + R_L = (6.00 + 10.0) + j(500 \times 0.045) = 16.0 + j22.5\ \Omega$.
3. **Reflected and total input impedance:**
   $$\mathbf{Z}_{\text{ref}} = \frac{9.00^2}{16.0 + j22.5} = \frac{81.0(16.0 - j22.5)}{16.0^2 + 22.5^2} = \frac{81.0(16.0 - j22.5)}{762.25} = 1.700 - j2.391\ \Omega.$$
   Adding $\mathbf{Z}_1$ gives $\mathbf{Z}_{\text{in}} = (4.00 + 1.700) + j(10.0 - 2.391) = 5.700 + j7.609\ \Omega$, with $|\mathbf{Z}_{\text{in}}| = 9.507\ \Omega$.

## 4. Model Assumptions and Scope Boundaries

Linear coupled-inductor models assume constant permeabilities (no magnetic core hysteresis, saturation, or eddy-current core losses) and negligible inter-winding parasitic capacitance. Practical transformer core-loss modeling and high-voltage isolation ratings lie outside this linear circuit package.
