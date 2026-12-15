# AC Instantaneous, Average, Reactive, and Complex Power and Power-Factor Correction

**Course:** Electrical Circuits II (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational utility-grid, clinical-device, or licensing claims.

## 1. Instantaneous Power, RMS Magnitudes, and Complex Power $S = P + jQ$

Let a passive two-terminal port carry sinusoidal steady-state terminal voltage $v(t) = V_m \cos(\omega t + \theta_v)$ and passive-sign-convention current $i(t) = I_m \cos(\omega t + \theta_i)$. Using the cosine product identity, instantaneous power $p(t) = v(t)i(t)$ splits into a constant average term plus a double-frequency oscillatory term:

$$p(t) = \frac{V_m I_m}{2}\cos(\theta_v - \theta_i)\left[1 + \cos(2\omega t + 2\theta_v)\right] + \frac{V_m I_m}{2}\sin(\theta_v - \theta_i)\sin(2\omega t + 2\theta_v).$$

Integrating over one period $T = 2\pi/\omega$ eliminates the $2\omega$ terms, yielding **real (average) power** $P$ (in watts, $\text{W}$) and **reactive power** $Q$ (in volt-amperes reactive, $\text{var}$):

$$P = V_{\text{rms}} I_{\text{rms}} \cos\theta, \qquad Q = V_{\text{rms}} I_{\text{rms}} \sin\theta, \qquad \theta = \theta_v - \theta_i,$$

where root-mean-square amplitudes satisfy $V_{\text{rms}} = V_m / \sqrt{2}$ and $I_{\text{rms}} = I_m / \sqrt{2}$ for pure sinusoids. Defining RMS phasors $\mathbf{V}_{\text{rms}} = V_{\text{rms}}\angle\theta_v$ and $\mathbf{I}_{\text{rms}} = I_{\text{rms}}\angle\theta_i$, **complex power** $\mathbf{S}$ (whose magnitude $|\mathbf{S}| = V_{\text{rms}} I_{\text{rms}}$ is apparent power in $\text{VA}$) is:

$$\mathbf{S} = \mathbf{V}_{\text{rms}}\mathbf{I}_{\text{rms}}^* = \frac{1}{2}\mathbf{V}_m\mathbf{I}_m^* = P + jQ = |\mathbf{S}|\angle\theta.$$

The **power factor** is $\text{pf} = P/|\mathbf{S}| = \cos\theta \in [0, 1]$, labeled **lagging** when current lags voltage ($\theta > 0$, inductive load, $Q > 0$) and **leading** when current leads voltage ($\theta < 0$, capacitive load, $Q < 0$). Complex power obeys exact conservation: the sum of $\mathbf{S}_k = P_k + jQ_k$ absorbed by all branches equals the total complex power delivered by sources—even though apparent powers $|\mathbf{S}_k|$ do **not** add algebraically unless branch angles match.

## 2. Maximum Average Power Transfer and Power-Factor Correction

When a source network represented by $(\mathbf{V}_{\text{Th}}, \mathbf{Z}_{\text{Th}} = R_{\text{Th}} + jX_{\text{Th}})$ with $R_{\text{Th}} > 0$ drives an arbitrary variable load $\mathbf{Z}_L = R_L + jX_L$, average load power is

$$P_L = \frac{1}{2}\frac{|\mathbf{V}_{\text{Th}}|^2 R_L}{(R_{\text{Th}} + R_L)^2 + (X_{\text{Th}} + X_L)^2}.$$

Maximizing over both $R_L$ and $X_L$ yields **conjugate matching** $\mathbf{Z}_L = \mathbf{Z}_{\text{Th}}^*$ ($X_L = -X_{\text{Th}}$ and $R_L = R_{\text{Th}}$), delivering $P_{L,\max} = \frac{|\mathbf{V}_{\text{Th,rms}}|^2}{4 R_{\text{Th}}}$ at $50\%$ source efficiency. If only the magnitude $|Z_L|$ can vary at fixed load angle $\theta_L$, maximum power occurs instead at $|Z_L| = |\mathbf{Z}_{\text{Th}}|$.

Industrial inductive loads draw lagging reactive power $Q_1 = P\tan\theta_1 > 0$, inflating line current $I_{\text{rms}} = \frac{P}{V_{\text{rms}}\text{pf}}$ and feeder $I^2 R_{\text{line}}$ loss without performing real work. Placing a lossless shunt capacitor bank in parallel across the load terminal at fixed $\mathbf{V}_{\text{rms}}$ leaves real power $P$ unchanged while supplying $-Q_C$ to reduce net reactive power from $Q_1$ to $Q_2 = P\tan\theta_2$:

$$Q_C = Q_1 - Q_2 = P(\tan\theta_1 - \tan\theta_2), \qquad C = \frac{Q_C}{\omega V_{\text{rms}}^2}.$$

## 3. Worked Example: Composite Load and Shunt Power-Factor Correction

A synthetic $240\text{ V}_{\text{rms}}$, $60.0\text{ Hz}$ ($\omega = 376.99\text{ rad/s}$) bus feeds two parallel loads: Load 1 absorbs $4.80\text{ kW}$ at $\text{pf}_1 = 0.80$ lagging, and Load 2 is a purely resistive heater absorbing $1.20\text{ kW}$ at unity power factor.

1. **Composite complex power:** Load 1 has $\theta_1 = \arccos(0.80) = 36.87^\circ$, so $Q_1 = 4800\tan(36.87^\circ) = 3600\text{ var}$. Summing both loads gives $P_{\text{tot}} = 6000\text{ W}$, $Q_{\text{tot}} = 3600\text{ var}$, and $|\mathbf{S}_{\text{tot}}| = \sqrt{6000^2 + 3600^2} = 6997\text{ VA}$, yielding composite $\text{pf}_{\text{old}} = 6000/6997 = 0.8575$ lagging.
2. **Shunt capacitor for $\text{pf}_{\text{new}} = 0.950$ lagging:** With $\theta_{\text{new}} = \arccos(0.950) = 18.195^\circ$, the target reactive power is $Q_{\text{new}} = 6000\tan(18.195^\circ) = 1972.1\text{ var}$. The capacitor must compensate $Q_C = 3600 - 1972.1 = 1627.9\text{ var}$, requiring
   $$C = \frac{1627.9}{376.99 \times 240^2} = 7.497 \times 10^{-5}\text{ F} = 74.97\ \mu\text{F}.$$

## 4. Model Assumptions and Scope Boundaries

Complex power conservation $\mathbf{S} = P + jQ$ and $C = Q_C / (\omega V_{\text{rms}}^2)$ strictly assume pure single-frequency sinusoidal waveforms; nonsinusoidal harmonic currents require distortion power correction covered in Week 13. All buses and loads are idealized pedagogical models and provide no utility-grid interconnection approval, NEC/IEEE safety compliance, or high-voltage switching instructions.
