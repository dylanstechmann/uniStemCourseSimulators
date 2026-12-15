# Transmission Lines and Distribution Feeder Models

**Course:** Electrical Power, Microgrids & Facility Energy Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no licensing, utility interconnection, or energized switching claims.

## 1. Distributed Parameters and the Nominal-$\Pi$ ABCD Matrix

Every overhead line or underground cable carries distributed series resistance $r'$, series inductance $L'$ (reactance $x' = \omega L'$), and shunt capacitance $C'$ (susceptance $b' = \omega C'$) per unit length. Let total series impedance over length $\ell$ be $Z = (r' + j x')\ell$ and total shunt admittance be $Y = (g' + j b')\ell$ (with shunt conductance $g' \approx 0$ in typical models).

For medium-length lines ($\sim 50\text{–}250\text{ km}$ at $50/60\text{ Hz}$), lumping half of total shunt admittance at each terminal yields the symmetric **nominal-$\Pi$** two-port network relating sending-end phasors $(V_S, I_S)$ to receiving-end phasors $(V_R, I_R)$:

$$\begin{bmatrix} V_S \\ I_S \end{bmatrix} = \begin{bmatrix} A & B \\ C & D \end{bmatrix} \begin{bmatrix} V_R \\ I_R \end{bmatrix}, \qquad A = D = 1 + \frac{ZY}{2}, \quad B = Z, \quad C = Y\left(1 + \frac{ZY}{4}\right).$$

Because the line is linear, passive, and bilateral, the determinant satisfies $AD - BC = (1 + ZY/2)^2 - ZY(1 + ZY/4) = 1$ identically—an immediate algebraic consistency check. For short distribution feeders ($\ell < 50\text{ km}$ at medium or low voltage), shunt charging current $Y V$ is negligible, reducing the model to $A = D = 1$, $B = Z$, $C = 0$.

## 2. Linearized Feeder Voltage Drop and Ohmic Losses

For a radial feeder with series impedance $Z = R + jX$ per phase delivering three-phase active power $P$ and reactive power $Q$ at receiving line-to-line voltage $V_{\text{LL}}$, the exact voltage phasor difference between sending and receiving ends is:

$$\Delta \tilde{V}_\phi = \tilde{I}_R (R + jX) = \left(\frac{P - jQ}{3 \tilde{V}_{R,\phi}^*}\right)(R + jX).$$

Choosing $\tilde{V}_{R,\phi}$ as phase reference ($0^\circ$) separates $\Delta \tilde{V}_\phi$ into an in-phase longitudinal component $\Delta V_{\parallel} = \frac{PR + QX}{3 V_{R,\phi}}$ and a quadrature component $\Delta V_{\perp} = \frac{PX - QR}{3 V_{R,\phi}}$. When angular separation across the feeder is small ($|\Delta V_\perp| \ll V_{R,\phi}$), the fractional magnitude voltage drop simplifies cleanly in three-phase quantities:

$$\frac{\Delta V}{V_{\text{LL}}} \approx \frac{P R + Q X}{V_{\text{LL}}^2}.$$

Wait—check the units carefully: if $P$ is in $\text{MW}$, $Q$ is in $\text{Mvar}$, $V_{\text{LL}}$ is in $\text{kV}$, and $R, X$ are in $\Omega$ per phase, then $\text{MW}\cdot\Omega / \text{kV}^2 = (10^6\text{ W})\cdot\Omega / (10^6\text{ V}^2) = \text{dimensionless}$! Multiplying by $100$ directly gives percent voltage drop. Notice that reactive load $Q$ multiplies line reactance $X$, which in overhead lines exceeds resistance ($X/R \approx 2\text{–}10$). Therefore, poor lagging power factor amplifies feeder voltage sag far more strongly than active power alone, while local reactive compensation ($Q \to 0$) immediately relieves sag.

Meanwhile, total three-phase $I^2 R$ feeder ohmic loss is:

$$P_{\text{loss}} = 3 |I_R|^2 R = \frac{P^2 + Q^2}{V_{\text{LL}}^2} R.$$

Doubling operating voltage $V_{\text{LL}}$ at fixed $(P, Q)$ and conductor resistance $R$ cuts both percent voltage drop and ohmic line losses by a factor of $4$.

## 3. Surge Impedance Loading, Ferranti Rise, and Shunt Compensation

For a lossless transmission line ($R = 0, G = 0$), the ratio of voltage wave to current wave is the real characteristic (surge) impedance:

$$Z_c = \sqrt{\frac{L'}{C'}} \quad [\Omega].$$

When a line is terminated in a purely resistive load equal to $Z_c$, its reactive magnetic absorption ($\omega L' I^2$) cancels its capacitive reactive generation ($\omega C' V^2$) everywhere along the span, giving flat voltage magnitude ($|V_S| = |V_R|$) and zero net reactive consumption. The active power delivered at nominal voltage under this matched condition is the **surge impedance loading (SIL)**:

$$\text{SIL} = \frac{V_{\text{LL}}^2}{Z_c}.$$

When loading falls well below $\text{SIL}$ (for example, an open-ended long line with $I_R = 0$), line charging current flowing through series inductance produces the **Ferranti effect**: $|V_R| = |V_S| / |A| \approx |V_S| / (1 - \omega^2 L' C' \ell^2 / 2) > |V_S|$, causing receiving-end overvoltage that requires shunt inductive reactors to absorb excess charging vars. Conversely, loading above $\text{SIL}$ makes the line a net reactive absorber, drooping voltage unless supported by shunt capacitors or synchronous condensers.

## 4. Worked Example: Feeder Drop and Loss on `SynthFeeder-3`

Consider a synthetic $12.47\text{ kV}$, $60\text{ Hz}$ three-phase distribution feeder `SynthFeeder-3` with $R = 1.40\ \Omega$ and $X = 2.80\ \Omega$ per phase serving $P = 3.50\text{ MW}$ and $Q = 1.60\text{ Mvar}$ at the receiving bus.

1. **Percent voltage drop:**
   $$\Delta V_{\text{pct}} \approx \frac{3.50 \times 1.40 + 1.60 \times 2.80}{12.47^2} \times 100\% = \frac{4.90 + 4.48}{155.50} \times 100\% = 6.032\%.$$
2. **Three-phase ohmic loss:**
   $$P_{\text{loss}} = \frac{3.50^2 + 1.60^2}{12.47^2} \times 1.40 = \frac{14.81}{155.50} \times 1.40 = 0.1333\text{ MW} = 133.3\text{ kW}.$$
3. **Effect of local capacitor bank supplying $Q_C = 1.60\text{ Mvar}$ ($Q \to 0$):** Voltage drop falls to $4.90/155.50 \times 100\% = 3.151\%$, and ohmic loss drops to $(3.50^2/155.50)\times 1.40 = 110.2\text{ kW}$.

## 5. Modeling Assumptions and Non-Operational Boundaries

The linearized $\Delta V$ expression drops the transverse voltage term $\Delta V_\perp$ and assumes receiving-end voltage stays close to nominal $V_{\text{LL}}$. Conductor temperature rise, skin effect, mutual coupling across unbalanced phases, and switching overvoltages are neglected. All feeder parameters are synthetic teaching data and provide no utility planning approval or field clearance guidance.
