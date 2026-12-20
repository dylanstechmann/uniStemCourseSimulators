# Sinusoidal Steady State, Phasors, Complex Impedance, and AC Network Analysis

**Course:** Electrical Circuits I (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, certification, or safety-authorization claims.

## 1. Phasor Transform and Frequency-Domain Mapping

When an asymptotically stable linear time-invariant (LTI) circuit (all natural modes having $\operatorname{Re}(s_k) < 0$) is driven exclusively by sinusoidal sources sharing a single fixed angular frequency $\omega = 2\pi f$, all transient natural responses eventually decay to zero and every node voltage and branch current settles into a pure sinusoidal steady state at the *exact same* angular frequency $\omega$, differing only in amplitude and phase:

$$x(t) = X_m \cos(\omega t + \phi) = \operatorname{Re}\left\{\mathbf{X}\,e^{j\omega t}\right\}, \qquad \mathbf{X} \equiv X_m e^{j\phi} = X_m \angle \phi.$$

The complex constant $\mathbf{X}$ (encoding peak amplitude $X_m = |\mathbf{X}|$ and phase angle $\phi = \arg(\mathbf{X})$ relative to a cosine reference; or RMS amplitude $X_{\text{rms}} = X_m / \sqrt{2}$ when explicitly flagged) is the **phasor** of $x(t)$. Replacing time-domain differentiation and integration by algebraic multiplication and division by $j\omega$ collapses coupled integro-differential circuit equations into linear complex algebra.

## 2. Complex Impedance $Z(j\omega)$ and Admittance $Y(j\omega)$

Defining branch **impedance** $Z(j\omega) \equiv \mathbf{V} / \mathbf{I} = R(\omega) + jX(\omega)$ (in $\Omega$, with real resistance $R$ and imaginary reactance $X$) and **admittance** $Y(j\omega) \equiv 1 / Z(j\omega) = G(\omega) + jB(\omega)$ (in $\text{S}$, with conductance $G$ and susceptance $B$):

- **Resistor:** $Z_R = R$, $Y_R = 1/R$ (zero phase shift; $\mathbf{V}$ and $\mathbf{I}$ strictly in phase).
- **Inductor:** $Z_L = j\omega L = \omega L \angle +90^\circ$, $Y_L = \frac{1}{j\omega L} = -\frac{j}{\omega L}$ (inductive reactance $X_L = +\omega L > 0$; voltage leads current by $90^\circ$).
- **Capacitor:** $Z_C = \frac{1}{j\omega C} = -\frac{j}{\omega C} = \frac{1}{\omega C}\angle -90^\circ$, $Y_C = j\omega C$ (capacitive reactance $X_C = -\frac{1}{\omega C} < 0$; current leads voltage by $90^\circ$).

Note a crucial warning when converting between impedance and admittance: for a general series branch $Z = R + jX$, $G = \operatorname{Re}\{1/Z\} = \frac{R}{R^2 + X^2} \neq 1/R$ and $B = \operatorname{Im}\{1/Z\} = \frac{-X}{R^2 + X^2} \neq -1/X$ whenever both $R \neq 0$ and $X \neq 0$!

## 3. First-Principles Derivation: Euler-Exponential Phasor Transform, Complex Impedance, Phasor KCL/KVL, and Resonant $Q_0$ Peaking

### 3.1 Euler-Exponential Lifting and Algebraic Collapse of LTI ODEs

Start with Euler's identity $e^{j\theta} = \cos\theta + j\sin\theta$, which writes any real cosine waveform as $x(t) = X_m \cos(\omega t + \phi) = \operatorname{Re}\{\tilde{x}(t)\}$, where $\tilde{x}(t) \equiv \mathbf{X}\,e^{j\omega t}$ is the complex exponential excitation. Consider any real-coefficient linear differential operator acting on the circuit:

$$\mathcal{D}\left[\,x(t)\,\right] \equiv \sum_{k=0}^{n} a_k\,\frac{d^k x}{dt^k} = \sum_{m=0}^{p} b_m\,\frac{d^m u}{dt^m}, \qquad a_k, b_m \in \mathbb{R}.$$

Because real coefficients and time derivatives commute identically with taking the real part ($\frac{d}{dt}\operatorname{Re}\{\tilde{x}\} = \operatorname{Re}\{\frac{d\tilde{x}}{dt}\}$), if $\tilde{x}(t) = \mathbf{X}\,e^{j\omega t}$ satisfies the complex-lifted equation $\mathcal{D}[\,\tilde{x}\,] = \mathcal{N}[\,\tilde{u}\,]$ driven by $\tilde{u}(t) = \mathbf{U}\,e^{j\omega t}$, then its real part $x(t) = \operatorname{Re}\{\mathbf{X}\,e^{j\omega t}\}$ automatically satisfies the original real physical ODE!

Now apply $\frac{d}{dt}$ to $\tilde{x}(t) = \mathbf{X}\,e^{j\omega t}$:

$$\frac{d}{dt}\left(\mathbf{X}\,e^{j\omega t}\right) = j\omega\,\mathbf{X}\,e^{j\omega t}, \qquad \int \mathbf{X}\,e^{j\omega t}\,dt = \frac{1}{j\omega}\,\mathbf{X}\,e^{j\omega t}.$$

Substituting $\tilde{v}(t) = \mathbf{V} e^{j\omega t}$ and $\tilde{i}(t) = \mathbf{I} e^{j\omega t}$ into the differential constitutive laws of $R, L, C$ and canceling the strictly nonzero factor $e^{j\omega t}$ from both sides proves exact algebraic complex impedance:

- Resistor: $\mathbf{V} e^{j\omega t} = R\,\mathbf{I} e^{j\omega t} \implies Z_R = \mathbf{V} / \mathbf{I} = R$.
- Inductor: $\mathbf{V} e^{j\omega t} = L\,\frac{d}{dt}(\mathbf{I} e^{j\omega t}) = j\omega L\,\mathbf{I} e^{j\omega t} \implies Z_L(j\omega) = j\omega L$.
- Capacitor: $\mathbf{I} e^{j\omega t} = C\,\frac{d}{dt}(\mathbf{V} e^{j\omega t}) = j\omega C\,\mathbf{V} e^{j\omega t} \implies Z_C(j\omega) = \frac{1}{j\omega C} = -\frac{j}{\omega C}$.

### 3.2 Proof of Phasor KCL/KVL and Exact Port Equivalence

At any node $k$, time-domain KCL states $\sum_b i_b(t) = \operatorname{Re}\left\{\left(\sum_b \mathbf{I}_b\right)e^{j\omega t}\right\} = 0$ for *all* $t \in \mathbb{R}$. Writing $\sum_b \mathbf{I}_b = A + jB$, the real part equals $A\cos(\omega t) - B\sin(\omega t) = 0$ identically for all $t$. Evaluating at $\omega t = 0$ forces $A = 0$, and evaluating at $\omega t = \pi/2$ forces $B = 0$, proving **phasor KCL** ($\sum_b \mathbf{I}_b = 0$) and by identical logic **phasor KVL** ($\sum_b \mathbf{V}_b = 0$)!

Because phasor KCL, phasor KVL, and Ohm's law $\mathbf{V} = Z(j\omega)\mathbf{I}$ have the exact algebraic structure of DC circuits over the field $\mathbb{C}$ instead of $\mathbb{R}$, every linear theorem derived in Modules 2–7—series/parallel impedance combinations, voltage/current dividers, $\Delta$–Y transforms, nodal analysis ($\mathbf{Y}(j\omega)\mathbf{E} = \mathbf{I}_s$), planar mesh analysis ($\mathbf{Z}(j\omega)\mathbf{I}_m = \mathbf{V}_s$), superposition (at identical $\omega$), AC Thévenin/Norton equivalents ($\mathbf{V}_{\text{th}}, Z_{\text{th}}(j\omega)$), and ideal/finite-gain op-amp transfer functions—transfers verbatim into the phasor domain. **Critical multi-frequency exception:** if two sources oscillate at distinct frequencies $\omega_1 \neq \omega_2$, the factors $e^{j\omega_1 t}$ and $e^{j\omega_2 t}$ do *not* cancel together; you must solve each frequency in its own phasor domain and sum the resulting waveforms strictly in the time domain: $x(t) = \operatorname{Re}\{\mathbf{X}_1 e^{j\omega_1 t}\} + \operatorname{Re}\{\mathbf{X}_2 e^{j\omega_2 t}\}$.

### 3.3 Series $RLC$ Amplitude, Phase Lag, and Resonant Quality-Factor Peaking

Drive a series $RLC$ loop ($R > 0, L > 0, C > 0$) with $v_s(t) = V_m \cos(\omega t)$ ($\mathbf{V}_s = V_m \angle 0^\circ$). Series impedance sums directly to:

$$Z(j\omega) = R + j\left(\omega L - \frac{1}{\omega C}\right) = |Z(\omega)|\,e^{j\theta(\omega)},$$

where impedance magnitude and phase angle are

$$|Z(\omega)| = \sqrt{R^2 + \left(\omega L - \frac{1}{\omega C}\right)^2}, \qquad \theta(\omega) = \arctan\!\left(\frac{\omega L - 1/(\omega C)}{R}\right) \in \left(-\frac{\pi}{2}, +\frac{\pi}{2}\right).$$

Dividing $\mathbf{V}_s$ by $Z(j\omega)$ gives steady-state current phasor $\mathbf{I} = \frac{V_m}{|Z(\omega)|}\angle -\theta(\omega)$ and time-domain current

$$i(t) = \frac{V_m}{\sqrt{R^2 + \left(\omega L - \frac{1}{\omega C}\right)^2}}\,\cos\!\left(\omega t - \theta(\omega)\right).$$

Notice how phase lag $\theta(\omega)$ smoothly sweeps from $-90^\circ$ (capacitive lead as $\omega \to 0$) through $0^\circ$ at exact **series resonance** $\omega_0 = 1/\sqrt{LC}$ (where $\omega_0 L = 1/(\omega_0 C)$, net reactance $X(\omega_0) = 0$, and $|Z(\omega_0)| = R$ reaches its strict minimum) to $+90^\circ$ (inductive lag as $\omega \to \infty$). At resonance $\omega = \omega_0$, current peaks at $I_m(\omega_0) = V_m / R$, and the reactive element voltages cancel each other identically ($\mathbf{V}_L + \mathbf{V}_C = 0$) while each individually achieves a peak magnitude magnified by the dimensionless **quality factor** $Q_0$:

$$|\mathbf{V}_L(\omega_0)| = |\mathbf{V}_C(\omega_0)| = I_m(\omega_0)\,\omega_0 L = \frac{V_m}{R}\,\omega_0 L = Q_0\,V_m, \qquad Q_0 \equiv \frac{\omega_0 L}{R} = \frac{1}{\omega_0 R C} = \frac{1}{R}\sqrt{\frac{L}{C}} = \frac{1}{2\zeta_{\text{ser}}}.$$

Thus a high-$Q_0$ resonant series loop ($Q_0 \gg 1$) can safely—or unexpectedly!—generate steady-state capacitor and inductor voltages many times larger than the applied source amplitude $V_m$!

## 4. Quantitative Scaling and Regime Comparison

| Frequency / Circuit Regime | Condition on $\omega$ | Net Reactance $X(\omega)$ | Impedance Phase $\theta$ | Steady-State Physical Behavior |
| --- | --- | --- | --- | --- |
| DC limit | $\omega \to 0$ | $X_C \to -\infty$, $X_L \to 0$ | $\theta \to -90^\circ$ (if series $C$) | $C$ open-circuits, $L$ short-circuits; pure DC model |
| Sub-resonant capacitive | $0 < \omega < \omega_0$ | $X(\omega) < 0$ ($|X_C| > X_L$) | $-90^\circ < \theta < 0^\circ$ | Current leads source voltage; capacitive dominance |
| Exact series resonance | $\omega = \omega_0 = 1/\sqrt{LC}$ | $X(\omega_0) = 0$ | $\theta = 0^\circ$ | $|Z| = R$ minimum; $|\mathbf{V}_C| = |\mathbf{V}_L| = Q_0 V_m$ |
| Super-resonant inductive | $\omega > \omega_0$ | $X(\omega) > 0$ ($X_L > |X_C|$) | $0^\circ < \theta < +90^\circ$ | Current lags source voltage; inductive dominance |
| High-frequency limit | $\omega \to \infty$ | $X_L \to +\infty$, $X_C \to 0$ | $\theta \to +90^\circ$ (if series $L$) | $L$ blocks current, $C$ acts as AC short |
| Multi-frequency excitation | $\omega_1 \neq \omega_2$ | Distinct $Z(j\omega_1) \neq Z(j\omega_2)$ | Cannot add phasors in $\mathbb{C}$ | Solve each $\omega_k$ separately; superpose in time $t$ |

## 5. Worked Example: AC Nodal / Complex Divider Phasor Analysis

A sinusoidal voltage source $v_s(t) = 20.0\cos(1000 t)\text{ V}$ (peak phasor $\mathbf{V}_s = 20.0\angle 0^\circ\text{ V}$, $\omega = 1000\text{ rad/s}$) drives node $A$ through resistor $R_1 = 30.0\ \Omega$. Between node $A$ and ground sit two parallel branches: an inductor $L = 40.0\text{ mH}$ ($Z_L = j(1000)(0.0400) = j40.0\ \Omega$) and a resistor $R_2 = 40.0\ \Omega$ in series with a capacitor $C = 25.0\ \mu\text{F}$ ($Z_C = -j / (1000 \times 25.0 \times 10^{-6}) = -j40.0\ \Omega$).

1. **Compute parallel load admittance $Y_p$ at node $A$:**
   $$Y_L = \frac{1}{j40.0} = -j0.0250\text{ S}, \qquad Y_{RC} = \frac{1}{40.0 - j40.0} = \frac{40.0 + j40.0}{40.0^2 + 40.0^2} = 0.0125 + j0.0125\text{ S}.$$
   Summing parallel admittances gives $Y_p = Y_L + Y_{RC} = 0.0125 - j0.0125\text{ S}$, and inverting recovers parallel impedance:
   $$Z_p = \frac{1}{0.0125(1 - j)} = \frac{1 + j}{0.0125(2)} = 40.0 + j40.0\ \Omega.$$
2. **Solve node voltage phasor $\mathbf{V}_A$ via complex voltage division:**
   $$Z_{\text{tot}} = R_1 + Z_p = 30.0 + (40.0 + j40.0) = 70.0 + j40.0\ \Omega,$$
   $$\mathbf{V}_A = 20.0\,\frac{40.0 + j40.0}{70.0 + j40.0} = 20.0\,\frac{56.5685\angle 45.00^\circ}{80.6226\angle 29.745^\circ} = 14.033\angle 15.255^\circ\text{ V}.$$
3. **Transform back to the steady-state time domain:**
   $$v_A(t) = \operatorname{Re}\left\{14.033\,e^{j(1000 t + 0.2663\text{ rad})}\right\} = 14.03\cos(1000 t + 0.2663\text{ rad})\text{ V}.$$
   Notice how node $A$ *leads* the input source by $+15.26^\circ$ because $Z_p$ has a larger inductive phase angle ($45^\circ$) than $Z_{\text{tot}}$ ($29.75^\circ$).

## 6. Model Breakdown, Bench Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Bench Confounders

1. **Unextinguished turn-on transients:** Phasor analysis captures *only* the forced steady-state particular solution. In high-$Q_0$ resonant circuits, the startup transient decays as $e^{-\alpha t} = e^{-\omega_0 t / (2 Q_0)}$, requiring roughly $Q_0$ full AC cycles before oscilloscope captures converge to true phasor steady state.
2. **Cosine-vs-sine and peak-vs-RMS sign traps:** Mixing $\sin(\omega t) = \cos(\omega t - 90^\circ)$ with cosine phasors without shifting by $-90^\circ$, or mixing peak phasors and RMS phasors inside one circuit, silently corrupts phase angles by $90^\circ$ or powers by a factor of $2$.
3. **Nonlinear harmonic generation:** If an AC circuit contains diodes, saturating cores, or clipping amplifiers, a single-frequency sinusoid spawns harmonics ($2\omega, 3\omega, \dots$) that single-frequency phasor algebra cannot represent without Fourier harmonic balance.
4. **High-$Q_0$ component voltage stress and self-resonance:** At series resonance with $Q_0 = 10$, a modest $12\text{ V}$ generator develops $120\text{ V}$ across $C$ and $L$, which can exceed physical component voltage ratings or trigger parasitic inter-winding capacitance above $f_{\text{SRF}}$.

### 6.2 Scope Boundaries

Phasor impedance methods above assume strictly linear, time-invariant, stable lumped circuits in single-frequency sinusoidal steady state. Bode plot filter synthesis, Laplace transfer functions, RF Smith-chart impedance matching, UL/IEC dielectric withstand ratings, and mains power systems are out of scope.
