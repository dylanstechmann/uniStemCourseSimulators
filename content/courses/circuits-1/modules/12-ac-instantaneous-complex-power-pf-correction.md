# AC Instantaneous Power, Complex Power, Power Factor Correction, and Maximum AC Transfer

**Course:** Electrical Circuits I (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, certification, or safety-authorization claims.

## 1. Instantaneous Power, RMS Phasors, and Complex Power

In sinusoidal steady state, power does not remain constant as in DC circuits: energy flows continuously into resistors while oscillating back and forth between the source and electric/magnetic storage fields twice every AC cycle. Under the passive sign convention, let terminal voltage and current be $v(t) = V_m \cos(\omega t + \theta_v)$ and $i(t) = I_m \cos(\omega t + \theta_i)$, with impedance phase angle $\theta \equiv \theta_v - \theta_i$. Defining **root-mean-square (RMS)** phasors $\mathbf{V}_{\text{rms}} = \frac{V_m}{\sqrt{2}}\angle \theta_v$ and $\mathbf{I}_{\text{rms}} = \frac{I_m}{\sqrt{2}}\angle \theta_i$ (so that $V_{\text{rms}} = |\mathbf{V}_{\text{rms}}|$ and $I_{\text{rms}} = |\mathbf{I}_{\text{rms}}|$), **complex power** $\mathbf{S}$ (in volt-amperes, $\text{VA}$) packages all steady-state AC power metrics into one complex phasor product:

$$\mathbf{S} = \mathbf{V}_{\text{rms}}\,\mathbf{I}_{\text{rms}}^* = \frac{1}{2}\,\mathbf{V}_m\,\mathbf{I}_m^* = P + jQ = S\angle\theta,$$

where:
- **Average (real) power:** $P = \operatorname{Re}\{\mathbf{S}\} = V_{\text{rms}} I_{\text{rms}} \cos\theta = I_{\text{rms}}^2 R$ (in $\text{W}$), measuring irreversible net work or heat per cycle.
- **Reactive power:** $Q = \operatorname{Im}\{\mathbf{S}\} = V_{\text{rms}} I_{\text{rms}} \sin\theta = I_{\text{rms}}^2 X$ (in $\text{var}$), measuring zero-average oscillating energy exchange ($Q > 0$ for inductive/lagging loads; $Q < 0$ for capacitive/leading loads).
- **Apparent power:** $S = |\mathbf{S}| = V_{\text{rms}} I_{\text{rms}} = \sqrt{P^2 + Q^2}$ (in $\text{VA}$), setting the voltage-current capacity required from sources and feeders.
- **Power factor:** $\text{pf} \equiv P / S = \cos\theta \in [0, 1]$, always qualified as **lagging** when current lags voltage ($\theta > 0, Q > 0$) or **leading** when current leads voltage ($\theta < 0, Q < 0$).

## 2. Power Factor Correction and AC Maximum Power Transfer

Low power factor forces a feeder line to carry excess reactive current that performs zero net work while increasing ohmic $I_{\text{rms}}^2 R_{\text{line}}$ losses. Connecting an ideal shunt capacitor $C$ in parallel across an inductive load $(P, Q_{\text{old}} = P\tan\theta_{\text{old}})$ at regulated voltage $V_{\text{rms}}$ injects purely negative reactive power $Q_C = -\omega C V_{\text{rms}}^2$ without altering load voltage or real power $P$. Setting $Q_{\text{old}} + Q_C = Q_{\text{new}} = P\tan\theta_{\text{new}}$ yields the required shunt capacitance:

$$C = \frac{P\left(\tan\theta_{\text{old}} - \tan\theta_{\text{new}}\right)}{\omega\,V_{\text{rms}}^2}.$$

Separately, when an AC Thévenin source $(\mathbf{V}_{\text{th,rms}}, Z_{\text{th}} = R_{\text{th}} + jX_{\text{th}})$ with $R_{\text{th}} > 0$ drives a freely adjustable complex load $Z_L = R_L + jX_L$, average load power is maximized by **conjugate matching** ($Z_L = Z_{\text{th}}^*$, i.e., $X_L = -X_{\text{th}}$ and $R_L = R_{\text{th}}$), delivering $P_{\max} = |\mathbf{V}_{\text{th,rms}}|^2 / (4 R_{\text{th}}) = V_{m,\text{th}}^2 / (8 R_{\text{th}})$.

## 3. First-Principles Derivation: Double-Frequency $p(t)$, RMS Orthogonality, Conjugate Matching, and Feeder $I^2 R$ Loss Scaling

### 3.1 Instantaneous AC Power Double-Frequency Expansion

Shift the time origin temporarily by defining $\phi(t) \equiv \omega t + \theta_v$, so $v(t) = V_m \cos\phi$ and $i(t) = I_m \cos(\phi - \theta)$ with $\theta = \theta_v - \theta_i$. Applying the product-to-sum identity $\cos A \cos B = \frac{1}{2}[\cos(A - B) + \cos(A + B)]$ directly to $p(t) = v(t) i(t)$ gives:

$$p(t) = V_m I_m \cos\phi \cos(\phi - \theta) = \frac{V_m I_m}{2}\left[\cos\theta + \cos(2\phi - \theta)\right].$$

Now expand $\cos(2\phi - \theta) = \cos(2\phi)\cos\theta + \sin(2\phi)\sin\theta$ and collect the $\cos\theta$ and $\sin\theta$ factors:

$$p(t) = \underbrace{\frac{V_m I_m}{2}\cos\theta}_{P}\,\left[1 + \cos(2\phi)\right] + \underbrace{\frac{V_m I_m}{2}\sin\theta}_{Q}\,\sin(2\phi).$$

Restoring $\phi = \omega t + \theta_v$ reveals three profound physical facts:
1. Instantaneous AC power pulsates strictly at **twice** the electrical frequency ($2\omega$), because both positive and negative half-cycles of $v$ and $i$ multiply to positive power on a resistive load.
2. The first term $P[1 + \cos(2\omega t + 2\theta_v)] \ge 0$ is everywhere nonnegative and averages over one period $T = 2\pi/\omega$ to exactly $P$.
3. The second term $Q\sin(2\omega t + 2\theta_v)$ averages identically to zero over every cycle, yet whenever $Q \neq 0$ it pulls $p(t)$ negative during two sub-intervals per cycle as stored $L/C$ field energy returns to the source!

### 3.2 Effective (RMS) Value and Orthogonal Multi-Harmonic Proof

Define the **root-mean-square** value $V_{\text{rms}}$ of any $T$-periodic waveform $v(t)$ as the equivalent constant DC voltage that dissipates the exact same cycle-averaged power in a linear resistor $R$:

$$\frac{V_{\text{rms}}^2}{R} \equiv \frac{1}{T}\int_{0}^{T} \frac{v^2(t)}{R}\,dt \implies V_{\text{rms}} = \sqrt{\frac{1}{T}\int_{0}^{T} v^2(t)\,dt}.$$

For a pure sinusoid $v(t) = V_m \cos(\omega t + \theta_v)$, applying the half-angle identity $\cos^2 u = \frac{1}{2}(1 + \cos 2u)$ yields:

$$V_{\text{rms}}^2 = \frac{V_m^2}{T}\int_{0}^{T} \frac{1 + \cos(2\omega t + 2\theta_v)}{2}\,dt = \frac{V_m^2}{2} \implies V_{\text{rms}} = \frac{V_m}{\sqrt{2}}.$$

Now generalize to any periodic signal expanded as a DC term plus distinct harmonics, $v(t) = V_0 + \sum_{k=1}^{\infty} V_{m,k}\cos(k\omega t + \phi_k)$. Squaring $v(t)$ produces diagonal terms plus cross-terms $\cos(m\omega t + \phi_m)\cos(n\omega t + \phi_n)$ ($m \neq n$). Because distinct Fourier harmonics are strictly **orthogonal** over period $T$ ($\frac{1}{T}\int_0^T \cos(m\omega t + \phi_m)\cos(n\omega t + \phi_n)\,dt = 0$ for all $m \neq n$), every cross-term integrates identically to zero, proving the Parseval RMS superposition law:

$$V_{\text{rms}} = \sqrt{V_0^2 + \sum_{k=1}^{\infty} \left(\frac{V_{m,k}}{\sqrt{2}}\right)^2} = \sqrt{V_0^2 + \sum_{k=1}^{\infty} V_{k,\text{rms}}^2}.$$

Furthermore, applying Tellegen's generalized theorem (Module 1) to the complex phasor voltage vector $\mathbf{V}_{\text{rms}}$ and complex-conjugated current vector $\mathbf{I}_{\text{rms}}^*$ ($\mathbf{A}\mathbf{I}_{\text{rms}} = \mathbf{0} \implies \mathbf{A}\mathbf{I}_{\text{rms}}^* = \mathbf{0}$) proves **conservation of complex power** across any single-frequency lumped AC network:

$$\sum_{b=1}^{B} \mathbf{S}_b = \mathbf{V}_{\text{rms}}^T \mathbf{I}_{\text{rms}}^* = \mathbf{E}_{\text{rms}}^T \mathbf{A}\mathbf{I}_{\text{rms}}^* = 0 \implies \sum_{b=1}^{B} P_b = 0 \quad \text{and} \quad \sum_{b=1}^{B} Q_b = 0.$$

Both real power $P$ and reactive power $Q$ are separately conserved across every AC network (whereas apparent power $S = \sqrt{P^2 + Q^2}$ is *not* algebraically conserved because of the triangle inequality!).

### 3.3 Proof of AC Conjugate-Match Maximum Power Transfer ($Z_L = Z_{\text{th}}^*$)

Let an AC Thévenin source $(\mathbf{V}_{\text{th,rms}}, Z_{\text{th}} = R_{\text{th}} + jX_{\text{th}})$ with $R_{\text{th}} > 0$ drive load $Z_L = R_L + jX_L$ ($R_L \ge 0$, $X_L \in \mathbb{R}$). The RMS current magnitude is $|\mathbf{I}_{\text{rms}}| = |\mathbf{V}_{\text{th,rms}}| / \sqrt{(R_{\text{th}} + R_L)^2 + (X_{\text{th}} + X_L)^2}$, so real power absorbed by the load is a two-variable function:

$$P_L(R_L, X_L) = |\mathbf{I}_{\text{rms}}|^2 R_L = \frac{|\mathbf{V}_{\text{th,rms}}|^2 R_L}{(R_{\text{th}} + R_L)^2 + (X_{\text{th}} + X_L)^2}.$$

Maximize $P_L$ sequentially over the two independent variables $(X_L, R_L)$:
1. **Optimize $X_L$ for any fixed $R_L > 0$:** Because $(X_{\text{th}} + X_L)^2 \ge 0$ sits strictly in the denominator, $P_L$ is uniquely maximized when this term vanishes identically:
   $$X_L = -X_{\text{th}}.$$
   Physically, load reactance resonates away source reactance so the loop becomes purely resistive!
2. **Optimize $R_L$ with $X_L = -X_{\text{th}}$:** The objective collapses to the exact DC function $P_L(R_L, -X_{\text{th}}) = |\mathbf{V}_{\text{th,rms}}|^2 \frac{R_L}{(R_{\text{th}} + R_L)^2}$, which by Module 6 is uniquely maximized at $R_L = R_{\text{th}}$!

Combining both conditions proves **conjugate matching**:

$$Z_L = R_{\text{th}} - jX_{\text{th}} = Z_{\text{th}}^*, \qquad P_{L,\max} = \frac{|\mathbf{V}_{\text{th,rms}}|^2}{4 R_{\text{th}}} = \frac{V_{m,\text{th}}^2}{8 R_{\text{th}}}.$$

(If load reactance is constrained to $X_L = 0$—a purely resistive adjustable load—setting $\partial P_L / \partial R_L = 0$ with $X_L = 0$ instead gives the magnitude match $R_L = \sqrt{R_{\text{th}}^2 + X_{\text{th}}^2} = |Z_{\text{th}}|$, yielding strictly less power than full conjugate match whenever $X_{\text{th}} \neq 0$.)

### 3.4 Shunt Capacitor PF Correction and Quadratic Feeder $I^2 R$ Loss Minimization

Suppose a feeder cable of total series resistance $R_{\text{line}}$ delivers fixed real power $P$ to a load whose terminal voltage is regulated at $V_{\text{rms}}$ and whose power factor is $\text{pf} = \cos\theta$. From $P = V_{\text{rms}} I_{\text{rms}}\,\text{pf}$, the feeder current magnitude scales inversely with power factor:

$$I_{\text{rms}} = \frac{P}{V_{\text{rms}}\,\text{pf}}.$$

Consequently, the wasted ohmic Joule power dissipated in the feeder resistance scales as the **inverse square** of power factor:

$$P_{\text{line}} = I_{\text{rms}}^2 R_{\text{line}} = \frac{P^2 R_{\text{line}}}{V_{\text{rms}}^2\,\text{pf}^2}.$$

Raising power factor from $\text{pf}_1$ to $\text{pf}_2 > \text{pf}_1$ via a local shunt capacitor $C = \frac{P(\tan\theta_1 - \tan\theta_2)}{\omega V_{\text{rms}}^2}$ leaves $P$ unchanged while reducing feeder loss by the exact ratio and absolute savings:

$$\frac{P_{\text{line},2}}{P_{\text{line},1}} = \left(\frac{\text{pf}_1}{\text{pf}_2}\right)^2, \qquad \Delta P_{\text{line}} = P_{\text{line},1} - P_{\text{line},2} = \frac{P^2 R_{\text{line}}}{V_{\text{rms}}^2}\left(\frac{1}{\text{pf}_1^2} - \frac{1}{\text{pf}_2^2}\right).$$

Raising $\text{pf}$ from $0.600$ to $0.960$ cuts feeder current by $37.5\%$—and slashes feeder $I^2 R$ waste heat by $1 - (0.600/0.960)^2 = 60.94\%$!

## 4. Quantitative Scaling and Regime Comparison

| AC Load / Port Regime | Power Factor $\text{pf} = \cos\theta$ | Reactive Ratio $Q / P = \tan\theta$ | Relative Line Current ($1/\text{pf}$) | Relative Feeder Loss ($1/\text{pf}^2$) | Physical Signature |
| --- | --- | --- | --- | --- | --- |
| Purely resistive (unity PF) | $1.000$ | $0.000$ | $1.00\times$ (minimum) | $1.00\times$ (minimum) | $p(t) \ge 0$ everywhere; zero reactive sloshing |
| Well-corrected inductive | $0.960$ lagging | $+0.292$ | $1.04\times$ | $1.09\times$ | Near-optimal line utilization; safe margin below resonance |
| Moderate inductive load | $0.850$ lagging | $+0.620$ | $1.18\times$ | $1.38\times$ | Typical commercial target threshold |
| Poor inductive load | $0.600$ lagging | $+1.333$ | $1.67\times$ | $2.78\times$ | Heavy reactive current; $2.78\times$ feeder heat penalty |
| Purely reactive ($L$ or $C$) | $0.000$ | $\pm\infty$ | Nonzero $I_{\text{rms}}$ at $P = 0$ | Pure line loss; $0\text{ W}$ work | $p(t) = Q\sin(2\phi)$ purely bidirectional |
| Conjugate-matched AC port | Loop $\text{pf} = 1$ ($X_L = -X_{\text{th}}$) | Net loop $Q = 0$ | $V_{\text{th,rms}} / (2 R_{\text{th}})$ | $50\%$ Thévenin efficiency | Maximizes signal power; unsuitable for utility feeders |

## 5. Worked Example: Parallel Shunt Power-Factor Correction

An inductive AC load draws $P = 4800\text{ W}$ at $V_{\text{rms}} = 240\text{ V}$, $\omega = 400\text{ rad/s}$, and lagging $\text{pf}_1 = 0.600$ ($\theta_1 = \arccos(0.600) = 0.9273\text{ rad}$, $\tan\theta_1 = 4/3$).

1. **Initial reactive power, apparent power, and line current:**
   $$Q_1 = 4800 \times \frac{4}{3} = 6400\text{ var}, \qquad S_1 = \frac{4800}{0.600} = 8000\text{ VA}, \qquad I_{\text{rms},1} = \frac{8000}{240} = 33.33\text{ A}.$$
2. **Target power factor $\text{pf}_2 = 0.960$ lagging ($\sin\theta_2 = \sqrt{1 - 0.960^2} = 0.280$, $\tan\theta_2 = 0.280 / 0.960 = 0.29167$):**
   $$Q_2 = 4800 \times 0.29167 = 1400\text{ var}, \qquad \Delta Q_C = Q_2 - Q_1 = 1400 - 6400 = -5000\text{ var}.$$
3. **Required parallel shunt capacitance and line-current reduction:**
   $$C = \frac{|\Delta Q_C|}{\omega\,V_{\text{rms}}^2} = \frac{5000}{400 \times 240^2} = \frac{5000}{2.304 \times 10^7} = 2.170 \times 10^{-4}\text{ F} = 217.0\ \mu\text{F}.$$
   Line current drops from $33.33\text{ A}$ to $I_{\text{rms},2} = (4800 / 0.960) / 240 = 20.83\text{ A}$ (a $37.5\%$ current drop and a $60.9\%$ reduction in upstream feeder $I^2 R$ loss), while load real power $P = 4800\text{ W}$ remains completely unchanged.

## 6. Model Breakdown, Bench Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Bench Confounders

1. **Non-sinusoidal harmonic distortion (true vs. displacement PF):** Rectifiers and switched-mode power supplies draw pulsatile harmonic currents. Even when fundamental current is in phase with voltage ($\text{pf}_{\text{disp}} = \cos\theta_1 = 1$), harmonic currents add RMS magnitude $I_{\text{rms}} = I_{1,\text{rms}}\sqrt{1 + \text{THD}_I^2}$ without delivering average power against a pure sinusoidal voltage, depressing true power factor to $\text{pf}_{\text{true}} = \text{pf}_{\text{disp}} / \sqrt{1 + \text{THD}_I^2}$—which a passive shunt capacitor *cannot* fix!
2. **Shunt-capacitor / feeder-inductance parallel resonance:** Adding a large shunt capacitor bank $C$ across an inductive feeder $L_{\text{feeder}}$ creates a parallel resonant frequency $f_{\text{res}} = 1 / (2\pi\sqrt{L_{\text{feeder}} C})$ that can inadvertently amplify 5th or 7th harmonic currents and trigger overvoltage stress if uncorrected.
3. **Peak-vs-RMS factor-of-2 confusion:** Substituting peak voltage $V_m$ into $V_{\text{rms}}^2 / (4 R_{\text{th}})$ overestimates AC maximum power transfer by exactly $2\times$, while substituting peak voltage into $C = P(\tan\theta_1 - \tan\theta_2)/(\omega V_{\text{rms}}^2)$ underestimates required PF-correction capacitance by $2\times$.
4. **Capacitor ESR and switching inrush:** Real PF-correction capacitors exhibit finite ESR (generating steady $I_C^2 R_{\text{ESR}}$ heating) and draw large transient inrush currents if switched onto an energized AC bus away from a voltage zero-crossing.

### 6.2 Scope Boundaries

Complex-power conservation ($\sum \mathbf{S}_b = 0$) and shunt PF sizing above apply strictly to synthetic single-frequency linear sinusoidal models. Three-phase utility distribution, harmonic active-PFC converter design, live AC mains capacitor-bank installation, UL/IEC safety certifications, and electrical code compliance are explicitly excluded.
