# AC Instantaneous Power, Complex Power, Power Factor Correction, and Maximum AC Transfer

**Course:** Electrical Circuits I (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, certification, or safety-authorization claims.

## 1. Instantaneous Power, RMS Values, and Complex Power

Let a sinusoidal port carry terminal voltage $v(t) = V_m \cos(\omega t + \theta_v)$ and current $i(t) = I_m \cos(\omega t + \theta_i)$ under PSC. Defining root-mean-square (RMS) phasors $\mathbf{V}_{\text{rms}} = \frac{V_m}{\sqrt{2}}\angle \theta_v$ and $\mathbf{I}_{\text{rms}} = \frac{I_m}{\sqrt{2}}\angle \theta_i$, the instantaneous power $p(t) = v(t)i(t)$ expands via trigonometric identities into

$$p(t) = P\left[1 + \cos(2\omega t + 2\theta_v)\right] + Q\sin(2\omega t + 2\theta_v) \quad \text{(shifted by } \theta_v \text{)},$$

more cleanly written via $\theta = \theta_v - \theta_i$ as $p(t) = V_{\text{rms}} I_{\text{rms}} \cos\theta [1 + \cos(2(\omega t + \theta_v))] + V_{\text{rms}} I_{\text{rms}} \sin\theta \sin(2(\omega t + \theta_v))$.

Complex power $\mathbf{S}$ (in volt-amperes, $\text{VA}$) unifies real and reactive power:

$$\mathbf{S} = \mathbf{V}_{\text{rms}}\,\mathbf{I}_{\text{rms}}^* = P + jQ = S\angle\theta,$$

where:
- **Average (real) power:** $P = \operatorname{Re}\{\mathbf{S}\} = V_{\text{rms}} I_{\text{rms}} \cos\theta$ (in $\text{W}$), representing net irreversible energy conversion per cycle.
- **Reactive power:** $Q = \operatorname{Im}\{\mathbf{S}\} = V_{\text{rms}} I_{\text{rms}} \sin\theta$ (in $\text{var}$), representing zero-average oscillating energy exchange between source and $L$/$C$ fields ($Q > 0$ inductive lagging, $Q < 0$ capacitive leading).
- **Apparent power:** $S = |\mathbf{S}| = V_{\text{rms}} I_{\text{rms}} = \sqrt{P^2 + Q^2}$ (in $\text{VA}$).
- **Power factor:** $\text{pf} = P / S = \cos\theta \in [0, 1]$ (qualified as *lagging* when current lags voltage, $\theta > 0$, and *leading* when current leads voltage, $\theta < 0$).

## 2. Power Factor Correction and AC Maximum Power Transfer

To raise a lagging inductive load $(P, Q_{\text{old}} = P\tan\theta_{\text{old}})$ at fixed RMS terminal voltage $V_{\text{rms}}$ to a target power factor $\cos\theta_{\text{new}}$ without changing $P$, a parallel capacitor supplies negative reactive power $Q_C = -\omega C V_{\text{rms}}^2 = Q_{\text{new}} - Q_{\text{old}}$, giving required capacitance:

$$C = \frac{P\left(\tan\theta_{\text{old}} - \tan\theta_{\text{new}}\right)}{\omega\,V_{\text{rms}}^2}.$$

Reducing $|Q|$ decreases line current $I_{\text{rms}} = S / V_{\text{rms}}$ and cuts $I_{\text{rms}}^2 R_{\text{line}}$ feeder losses.

Separately, when an AC Thévenin source $(\mathbf{V}_{\text{th,rms}}, Z_{\text{th}} = R_{\text{th}} + jX_{\text{th}})$ drives an adjustable complex load $Z_L = R_L + jX_L$, real load power is maximized by **conjugate matching** ($Z_L = Z_{\text{th}}^*$, so $X_L = -X_{\text{th}}$ and $R_L = R_{\text{th}}$), delivering $P_{\text{max}} = \frac{|\mathbf{V}_{\text{th,rms}}|^2}{8 R_{\text{th}}}$ (using RMS voltage, or $\frac{V_{m,\text{th}}^2}{8 R_{\text{th}}}$ with peak amplitude!). Wait—check that factor! If $V_{\text{rms}}$ is RMS, $|\mathbf{I}_{	ext{rms}}| = V_{	ext{th,rms}} / (2 R_{	ext{th}})$, so $P_{	ext{max}} = I_{	ext{rms}}^2 R_{	ext{th}} = \frac{V_{	ext{th,rms}}^2}{4 R_{\text{th}}}$, whereas using peak amplitude $V_m = \sqrt{2} V_{	ext{rms}}$ gives $\frac{V_m^2}{8 R_{\text{th}}}$! Always verify RMS vs. peak amplitude before applying the $1/4$ vs. $1/8$ prefactor.

## 3. Worked Example: Parallel Shunt Power-Factor Correction

An inductive AC load draws $P = 4800\text{ W}$ at $V_{\text{rms}} = 240\text{ V}$, $\omega = 400\text{ rad/s}$, and lagging $\text{pf}_1 = 0.600$ ($\theta_1 = \arccos(0.600) = 0.9273\text{ rad}$, $\tan\theta_1 = 4/3$).

1. **Initial reactive and apparent power:**
   $$Q_1 = 4800 \times \frac{4}{3} = 6400\text{ var}, \qquad S_1 = \frac{4800}{0.600} = 8000\text{ VA}, \qquad I_{\text{rms},1} = \frac{8000}{240} = 33.33\text{ A}.$$
2. **Correct power factor to $\text{pf}_2 = 0.960$ lagging ($\tan\theta_2 = \frac{\sqrt{1 - 0.96^2}}{0.96} = \frac{0.28}{0.96} = 0.29167$):**
   $$Q_2 = 4800 \times 0.29167 = 1400\text{ var}, \qquad \\Delta Q_C = Q_2 - Q_1 = 1400 - 6400 = -5000\text{ var}.$$
3. **Required shunt capacitance:**
   $$C = \frac{5000}{400 \times 240^2} = \frac{5000}{2.304\times 10^7} = 2.170 \times 10^{-4}\text{ F} = 217.0\ \\mu\text{F}.$$
   Line current drops from $33.33\text{ A}$ to $I_{\text{rms},2} = \frac{4800 / 0.960}{240} = 20.83\text{ A}$ ($37.5\%$ current reduction).

## 4. Model Assumptions and Scope Boundaries

Complex-power conservation ($\sum \mathbf{S}_k = 0$) holds strictly for single-frequency sinusoidal steady state with linear loads; harmonic-distorting rectifiers require Fourier power decomposition and are out of scope here, as are utility grid interconnection standards or electrical installation codes.
