# AC Instantaneous, Average, Reactive, and Complex Power and Power-Factor Correction

**Course:** Electrical Circuits II (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational utility-grid, clinical-device, or licensing claims.

## 1. Instantaneous Power, RMS Magnitudes, and Complex Power $\mathbf{S} = P + jQ$

Let a passive two-terminal port carry sinusoidal steady-state terminal voltage $v(t) = V_m \cos(\omega t + \theta_v)$ and passive-sign-convention current $i(t) = I_m \cos(\omega t + \theta_i)$. Using the cosine product identity, instantaneous power $p(t) = v(t)\,i(t)$ splits into a constant average component plus a double-frequency oscillatory power flow:

$$p(t) = \frac{V_m I_m}{2}\cos(\theta_v - \theta_i)\,\bigl[1 + \cos(2\omega t + 2\theta_v)\bigr] + \frac{V_m I_m}{2}\sin(\theta_v - \theta_i)\sin(2\omega t + 2\theta_v).$$

Integrating over one period $T = 2\pi/\omega$ eliminates the $2\omega$ terms, yielding **real (average) power** $P$ (in watts, $\text{W}$) and **reactive power** $Q$ (in volt-amperes reactive, $\text{var}$):

$$P = V_{\mathrm{rms}} I_{\mathrm{rms}} \cos\theta, \qquad Q = V_{\mathrm{rms}} I_{\mathrm{rms}} \sin\theta, \qquad \theta = \theta_v - \theta_i,$$

where root-mean-square amplitudes satisfy $V_{\mathrm{rms}} = V_m / \sqrt{2}$ and $I_{\mathrm{rms}} = I_m / \sqrt{2}$ for pure sinusoids. Defining RMS phasors $\mathbf{V}_{\mathrm{rms}} = V_{\mathrm{rms}}\angle\theta_v$ and $\mathbf{I}_{\mathrm{rms}} = I_{\mathrm{rms}}\angle\theta_i$, **complex power** $\mathbf{S}$ (whose magnitude $|\mathbf{S}| = V_{\mathrm{rms}} I_{\mathrm{rms}}$ is apparent power in $\text{VA}$) is defined with the **complex conjugate** of current:

$$\mathbf{S} = \mathbf{V}_{\mathrm{rms}}\mathbf{I}_{\mathrm{rms}}^* = \frac{1}{2}\mathbf{V}_m\mathbf{I}_m^* = P + jQ = |\mathbf{S}|\angle\theta = |\mathbf{I}_{\mathrm{rms}}|^2 \mathbf{Z} = \frac{|\mathbf{V}_{\mathrm{rms}}|^2}{\mathbf{Z}^*}.$$

The **power factor** is $\mathrm{pf} = P/|\mathbf{S}| = \cos\theta \in [0, 1]$, labeled **lagging** when current lags voltage ($\theta > 0$, inductive load, $Q > 0$) and **leading** when current leads voltage ($\theta < 0$, capacitive load, $Q < 0$). Notice why conjugation of $\mathbf{I}_{\mathrm{rms}}$ is mandatory: $\angle(\mathbf{V}_{\mathrm{rms}}\mathbf{I}_{\mathrm{rms}}^*) = \theta_v - \theta_i = \angle \mathbf{Z}$, ensuring positive reactive power $Q > 0$ for inductive elements ($\mathbf{Z} = j\omega L$) and negative $Q < 0$ for capacitive elements ($\mathbf{Z} = -j/(\omega C)$).

## 2. First-Principles Derivation: Boucherot's Theorem, Constrained Maximum Power Transfer, and Loss-Reduction Scaling

### 2.1 Complex Power Conservation (Boucherot's Theorem) from Tellegen's Theorem

Consider any lumped linear AC network of $b$ branches (including independent sources, dependent sources, and passive impedances) operating at a single angular frequency $\omega$, described by reduced node-incidence matrix $\mathbf{A}$ with passive sign convention on every branch. By KCL and KVL in the RMS phasor domain, $\mathbf{A}\,\mathbf{I}_b = \mathbf{0}$ (every branch including sources is inside $\mathbf{I}_b$) and $\mathbf{V}_b = \mathbf{A}^T \mathbf{V}_n$. Taking the complex conjugate of KCL preserves the zero vector because $\mathbf{A}$ is real: $\mathbf{A}\,\mathbf{I}_b^* = \mathbf{0}$. Now evaluate the inner sum of branch complex powers across all $b$ branches:

$$\sum_{k=1}^{b} \mathbf{S}_k = \mathbf{V}_b^T \mathbf{I}_b^* = \bigl(\mathbf{A}^T \mathbf{V}_n\bigr)^T \mathbf{I}_b^* = \mathbf{V}_n^T \bigl(\mathbf{A}\,\mathbf{I}_b^*\bigr) = \mathbf{V}_n^T \mathbf{0} = 0.$$

Separating real and imaginary parts yields **Boucherot's Theorem** of exact complex power conservation:

$$\sum_{k=1}^{b} \mathbf{S}_k = 0 \iff \sum_{k=1}^{b} P_k = 0 \quad \text{and} \quad \sum_{k=1}^{b} Q_k = 0.$$

Because Tellegen's proof uses *only* topology (KCL and KVL) and never invokes branch constitutive laws, complex power conservation holds identically for linear networks containing ideal transformers, mutual inductance, and dependent sources! By contrast, apparent powers $|\mathbf{S}_k|$ satisfy only the triangle inequality $|\sum_k \mathbf{S}_k| \le \sum_k |\mathbf{S}_k|$: connecting an inductive load ($+Q$) and a capacitive load ($-Q$) in parallel cancels reactive power while *reducing* total apparent power below the arithmetic sum $|\mathbf{S}_1| + |\mathbf{S}_2|$.

### 2.2 Unconstrained Conjugate Matching vs. Constrained Real-Load Maximum Power Transfer

Let an AC Thévenin source $(\mathbf{V}_{\mathrm{Th,rms}}, \mathbf{Z}_{\mathrm{Th}} = R_{\mathrm{Th}} + jX_{\mathrm{Th}})$ with $R_{\mathrm{Th}} > 0$ drive an adjustable load $\mathbf{Z}_L = R_L + jX_L$ ($R_L \ge 0$). The RMS loop current magnitude is $|\mathbf{I}_{\mathrm{rms}}| = V_{\mathrm{Th,rms}}/\sqrt{(R_{\mathrm{Th}} + R_L)^2 + (X_{\mathrm{Th}} + X_L)^2}$, so the average power absorbed by the load is

$$P_L(R_L, X_L) = |\mathbf{I}_{\mathrm{rms}}|^2 R_L = \frac{V_{\mathrm{Th,rms}}^2 R_L}{(R_{\mathrm{Th}} + R_L)^2 + (X_{\mathrm{Th}} + X_L)^2}.$$

**Case A — Unconstrained complex load ($R_L, X_L$ independently adjustable):** Differentiating with respect to $X_L$ first gives

$$\frac{\partial P_L}{\partial X_L} = -\frac{2 V_{\mathrm{Th,rms}}^2 R_L (X_{\mathrm{Th}} + X_L)}{\bigl[(R_{\mathrm{Th}} + R_L)^2 + (X_{\mathrm{Th}} + X_L)^2\bigr]^2} = 0 \implies X_L^* = -X_{\mathrm{Th}},$$

which tunes out total loop reactance identically ($X_{\mathrm{tot}} = 0$). Holding $X_L$ fixed at any value and differentiating with respect to $R_L$ yields

$$\frac{\partial P_L}{\partial R_L} = V_{\mathrm{Th,rms}}^2 \frac{(R_{\mathrm{Th}} + R_L)^2 + (X_{\mathrm{Th}} + X_L)^2 - 2 R_L (R_{\mathrm{Th}} + R_L)}{\bigl[(R_{\mathrm{Th}} + R_L)^2 + (X_{\mathrm{Th}} + X_L)^2\bigr]^2} = 0 \implies R_L^2 = R_{\mathrm{Th}}^2 + (X_{\mathrm{Th}} + X_L)^2.$$

Substituting $X_L^* = -X_{\mathrm{Th}}$ yields the **complex conjugate match** $\mathbf{Z}_L^* = R_{\mathrm{Th}} - jX_{\mathrm{Th}} = \mathbf{Z}_{\mathrm{Th}}^*$, delivering the global ceiling

$$P_{L,\max,\mathrm{conj}} = \frac{V_{\mathrm{Th,rms}}^2}{4 R_{\mathrm{Th}}}, \qquad \eta_{\mathrm{conj}} = \frac{R_L}{R_{\mathrm{Th}} + R_L} = \frac{1}{2} = 50\%.$$

**Case B — Constrained purely resistive load ($X_L = 0$, only $R_L$ adjustable):** Setting $X_L = 0$ directly in the stationarity condition $R_L^2 = R_{\mathrm{Th}}^2 + (X_{\mathrm{Th}} + X_L)^2$ proves the **magnitude match**:

$$R_L^* = \sqrt{R_{\mathrm{Th}}^2 + X_{\mathrm{Th}}^2} = |\mathbf{Z}_{\mathrm{Th}}|.$$

Substituting $R_L^* = |\mathbf{Z}_{\mathrm{Th}}|$ into $P_L$ and noting $(R_{\mathrm{Th}} + |\mathbf{Z}_{\mathrm{Th}}|)^2 + X_{\mathrm{Th}}^2 = 2|\mathbf{Z}_{\mathrm{Th}}|\,(R_{\mathrm{Th}} + |\mathbf{Z}_{\mathrm{Th}}|)$ collapses the denominator cleanly:

$$P_{L,\max,\mathrm{real}} = \frac{V_{\mathrm{Th,rms}}^2}{2\bigl(R_{\mathrm{Th}} + |\mathbf{Z}_{\mathrm{Th}}|\bigr)} \le P_{L,\max,\mathrm{conj}}, \qquad \eta_{\mathrm{real}} = \frac{|\mathbf{Z}_{\mathrm{Th}}|}{R_{\mathrm{Th}} + |\mathbf{Z}_{\mathrm{Th}}|} > 50\% \quad (X_{\mathrm{Th}} \neq 0).$$

Comparing the two cases exposes a classic engineering insight: because $R_L^* = |\mathbf{Z}_{\mathrm{Th}}| > R_{\mathrm{Th}}$ whenever $X_{\mathrm{Th}} \neq 0$, the constrained resistive match delivers strictly *less* peak power than conjugate matching (by the ratio $\frac{2 R_{\mathrm{Th}}}{R_{\mathrm{Th}} + |\mathbf{Z}_{\mathrm{Th}}|}$), yet operates at strictly *higher* source transfer efficiency $\eta > 50\%$! Note that in bulk electric power delivery, engineers intentionally operate far from maximum power transfer ($R_L \gg R_{\mathrm{Th}}$) so that $\eta \to 95\%\text{–}99\%$ rather than wasting half the power inside the generator impedance.

### 2.3 Shunt Power-Factor Correction and Feeder Loss-Reduction Ratio

Suppose an inductive load absorbs constant real power $P > 0$ at fixed terminal voltage $V_{\mathrm{rms}}$ and initial lagging power factor $\mathrm{pf}_1 = \cos\theta_1$, drawing line current $I_1 = \frac{P}{V_{\mathrm{rms}}\,\mathrm{pf}_1}$ through a feeder with series resistance $R_{\mathrm{line}}$. Connecting a lossless shunt capacitor $C$ directly across the load terminals leaves the load voltage $V_{\mathrm{rms}}$ and load real power $P$ invariant while injecting reactive power $-Q_C = -\omega C V_{\mathrm{rms}}^2$ to reduce net reactive power from $Q_1 = P\tan\theta_1$ to $Q_2 = P\tan\theta_2$:

$$Q_C = Q_1 - Q_2 = P\,(\tan\theta_1 - \tan\theta_2), \qquad C = \frac{Q_C}{\omega V_{\mathrm{rms}}^2}.$$

Because the feeder upstream of the capacitor now carries reduced current $I_2 = \frac{P}{V_{\mathrm{rms}}\,\mathrm{pf}_2}$, the ratio of post-correction to pre-correction feeder ohmic loss $P_{\mathrm{line}} = I_{\mathrm{rms}}^2 R_{\mathrm{line}}$ scales **quadratically** with the power-factor ratio:

$$\frac{I_2}{I_1} = \frac{\mathrm{pf}_1}{\mathrm{pf}_2}, \qquad \frac{P_{\mathrm{line},2}}{P_{\mathrm{line},1}} = \left(\frac{\mathrm{pf}_1}{\mathrm{pf}_2}\right)^2, \qquad \text{Fractional loss reduction} = 1 - \left(\frac{\mathrm{pf}_1}{\mathrm{pf}_2}\right)^2.$$

For example, raising a lagging load from $\mathrm{pf}_1 = 0.70$ to $\mathrm{pf}_2 = 0.95$ shrinks line current by $26.3\%$ and cuts upstream feeder $I^2 R$ dissipation by $1 - (0.70/0.95)^2 = 45.7\%$ without reducing mechanical or thermal power delivered to the load. Notice also the diminishing-returns singularity near unity: correcting from $0.95$ to $1.00$ requires $\Delta(\tan\theta) = 0.329$, nearly half as much capacitance as correcting from $0.80$ to $0.95$ ($\Delta(\tan\theta) = 0.421$), for only an additional $9.75\%$ loss reduction—and risks driving the bus into a leading overvoltage condition if the load disconnects while the capacitor bank stays energized.

## 3. Quantitative Scaling & Regime Comparison Table

| Operating / Matching Regime | Load Condition | Power Delivered $P_L$ | Efficiency $\eta = P_L / P_{\mathrm{src}}$ | Feeder Loss Ratio vs. Unity PF ($\mathrm{pf}^{-2}$) |
| --- | --- | --- | --- | --- |
| Conjugate match (RF / signal ports) | $\mathbf{Z}_L = R_{\mathrm{Th}} - jX_{\mathrm{Th}}$ | $V_{\mathrm{Th,rms}}^2 / (4 R_{\mathrm{Th}})$ (global max) | Exactly $50.0\%$ | Unity ($Q_{\mathrm{tot}} = 0$) |
| Constrained real-load match ($X_L = 0$) | $R_L = |\mathbf{Z}_{\mathrm{Th}}|$ | $V_{\mathrm{Th,rms}}^2 / \bigl[2(R_{\mathrm{Th}} + |\mathbf{Z}_{\mathrm{Th}}|)\bigr]$ | $|\mathbf{Z}_{\mathrm{Th}}| / (R_{\mathrm{Th}} + |\mathbf{Z}_{\mathrm{Th}}|) > 50\%$ | $1 + \bigl(X_{\mathrm{Th}} / (R_{\mathrm{Th}} + |\mathbf{Z}_{\mathrm{Th}}|)\bigr)^2$ |
| Poorly corrected inductive bus ($\mathrm{pf} = 0.60$) | $Q = 1.333\,P$ lagging | Constant load $P$ | High only if $R_{\mathrm{line}} \ll R_L$ | $2.78\times$ unity-PF feeder loss |
| Moderately corrected bus ($\mathrm{pf} = 0.85$) | $Q = 0.620\,P$ lagging | Constant load $P$ | Improved feeder thermal margin | $1.38\times$ unity-PF feeder loss |
| Target corrected bus ($\mathrm{pf} = 0.95$) | $Q = 0.329\,P$ lagging | Constant load $P$ | Near-minimal feeder $I^2 R$ loss | $1.11\times$ unity-PF feeder loss |

## 4. Worked Example: Composite Load, Shunt PFC, and Loss-Reduction Audit

A synthetic $240\text{ V}_{\mathrm{rms}}$, $60.0\text{ Hz}$ ($\omega = 376.99\text{ rad/s}$) bus feeds two parallel loads: Load 1 absorbs $4.80\text{ kW}$ at $\mathrm{pf}_1 = 0.80$ lagging, and Load 2 is a purely resistive heater absorbing $1.20\text{ kW}$ at unity power factor.

1. **Composite complex power via Boucherot's theorem:** Load 1 has $\theta_1 = \arccos(0.80) = 36.87^\circ$, so $Q_1 = 4800\tan(36.87^\circ) = 3600\text{ var}$. Summing branch complex powers gives $P_{\mathrm{tot}} = 6000\text{ W}$, $Q_{\mathrm{tot}} = 3600\text{ var}$, and $|\mathbf{S}_{\mathrm{tot}}| = \sqrt{6000^2 + 3600^2} = 6997\text{ VA}$, yielding composite $\mathrm{pf}_{\mathrm{old}} = 6000/6997 = 0.8575$ lagging (note $|\mathbf{S}_1| + |\mathbf{S}_2| = 6000 + 1200 = 7200\text{ VA} > 6997\text{ VA}$).
2. **Shunt capacitor for $\mathrm{pf}_{\mathrm{new}} = 0.950$ lagging:** With $\theta_{\mathrm{new}} = \arccos(0.950) = 18.195^\circ$, the target reactive power is $Q_{\mathrm{new}} = 6000\tan(18.195^\circ) = 1972.1\text{ var}$. The shunt capacitor must compensate $Q_C = 3600 - 1972.1 = 1627.9\text{ var}$, requiring
   $$C = \frac{1627.9}{376.99 \times 240^2} = 7.497 \times 10^{-5}\text{ F} = 74.97\ \mu\text{F}.$$
3. **Feeder loss reduction:** Upstream RMS current falls from $I_1 = 6997/240 = 29.15\text{ A}$ to $I_2 = 6000/(240 \times 0.950) = 26.32\text{ A}$, cutting feeder copper loss by $1 - (0.8575/0.950)^2 = 18.5\%$.

## 5. Model Breakdown & Bench Confounders

1. **Nonsinusoidal Harmonic Distortion Power:** The triangle $|\mathbf{S}|^2 = P^2 + Q^2$ and $C = Q_C/(\omega V_{\mathrm{rms}}^2)$ hold strictly for pure single-frequency sinusoids. Diode rectifiers and variable-frequency drives draw rich harmonic currents that create **distortion power** $D$; a shunt capacitor cannot cancel harmonic current and can actually excite a damaging parallel resonance with feeder inductance at the 5th or 7th harmonic.
2. **Finite Feeder Impedance Voltage Rise (Ferranti-Like Effect):** Real lines possess nonzero $\mathbf{Z}_{\mathrm{line}} = R_{\mathrm{line}} + jX_{\mathrm{line}}$; switching in an oversized shunt capacitor shifts bus voltage $V_{\mathrm{rms}}$ upward when inductive load drops, invalidating the constant-$V_{\mathrm{rms}}$ assumption in $C = Q_C/(\omega V_{\mathrm{rms}}^2)$.
3. **Capacitor Equivalent Series Resistance (ESR) and Dielectric Loss:** Physical film and electrolytic capacitors carry nonzero dissipation factor $\tan\delta = \omega C R_{\mathrm{ESR}}$, contributing real heating $P_{\mathrm{cap}} = Q_C \tan\delta$ that slightly alters $P_{\mathrm{tot}}$ and stresses ripple-current ratings.
4. **Inrush Current Transients:** Closing a switch onto an uncharged shunt capacitor at a voltage peak produces a damped high-frequency current spike limited only by line inductance and resistance—invisible in steady-state phasor power equations.

All buses, loads, and capacitor values in this module are synthetic pedagogical teaching models and provide no utility-grid interconnection approval, NEC/IEEE safety compliance, or high-voltage switching instructions.
