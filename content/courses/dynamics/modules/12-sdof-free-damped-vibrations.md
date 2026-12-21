# SDOF Undamped and Viscously Damped Free Mechanical Vibrations

**Course:** Engineering Dynamics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Lumped SDOF Oscillators and Static Equilibrium Cancellation

A single-degree-of-freedom (SDOF) mechanical oscillator models an effective lumped inertia ($m$ in translation, or pivot inertia $I_O$ in torsion) coupled to a linear elastic restoring stiffness ($k$ or torsional $k_\theta$) and a dissipative mechanism—canonically a linear viscous dashpot ($c$ or $c_\theta$) or dry sliding Coulomb friction. Measuring vertical displacement $x(t)$ directly from the **static equilibrium position** cancels constant gravity $mg$ identically against static spring preload $k\delta_{\text{st}}$ ($mg - k(\delta_{\text{st}} + x) = -k x$), yielding a purely homogeneous linear second-order ODE for free vibration and revealing the static-sag frequency shortcut $\omega_n = \sqrt{k/m} = \sqrt{g/\delta_{\text{st}}}$.

## 2. First-Principles Derivation: Free Damped SDOF Oscillator, Logarithmic Decrement, and Coulomb Linear-Envelope Decay

### 2.1 Governing ODE, Energy Dissipation, and Characteristic-Root Regimes

Summing restoring force $-kx$ and viscous damping force $-c\dot{x}$ on the free-body diagram of mass $m$ yields the canonical SDOF free-vibration ODE:

$$m\ddot{x} + c\dot{x} + k x = 0 \iff \ddot{x} + 2\zeta\omega_n\dot{x} + \omega_n^2 x = 0,$$

where the **undamped circular natural frequency** $\omega_n$, cyclic natural frequency $f_n$, **critical damping coefficient** $c_c$, and dimensionless **damping ratio** $\zeta$ are defined by:

$$\omega_n = \sqrt{\frac{k}{m}} \quad [\text{rad/s}], \qquad f_n = \frac{\omega_n}{2\pi} \quad [\text{Hz}], \qquad c_c = 2\sqrt{m k} = 2 m\omega_n, \qquad \zeta = \frac{c}{c_c} = \frac{c}{2\sqrt{m k}}.$$

For a torsional oscillator with $I_O\ddot{\theta} + c_\theta\dot{\theta} + k_\theta\theta = 0$, the exact same normalized form holds with $\omega_n = \sqrt{k_\theta / I_O}$ and $\zeta = c_\theta / (2\sqrt{I_O k_\theta})$. Multiplying the ODE by $\dot{x}$ confirms monotonic dissipation of total mechanical energy $E = \frac{1}{2}m\dot{x}^2 + \frac{1}{2}kx^2$:

$$\frac{dE}{dt} = \dot{x}\left(m\ddot{x} + kx\right) = -c\dot{x}^2 \le 0.$$

Substituting the exponential trial solution $x(t) = C e^{st}$ produces the characteristic quadratic $s^2 + 2\zeta\omega_n s + \omega_n^2 = 0$ with roots $s_{1,2} = -\zeta\omega_n \pm \omega_n\sqrt{\zeta^2 - 1}$, partitioning free response into three exact regimes:

1. **Underdamped ($0 \le \zeta < 1$):** Complex conjugate roots $s_{1,2} = -\zeta\omega_n \pm i\omega_d$ define the **damped natural frequency** $\omega_d$ and damped period $T_d$:
   $$\omega_d = \omega_n\sqrt{1 - \zeta^2}, \qquad T_d = \frac{2\pi}{\omega_d} = \frac{T_n}{\sqrt{1 - \zeta^2}} > T_n.$$
   Applying initial conditions $x(0) = x_0$ and $\dot{x}(0) = \dot{x}_0$ gives the closed-form decaying sinusoid:
   $$x(t) = e^{-\zeta\omega_n t}\left\{x_0\cos(\omega_d t) + \frac{\dot{x}_0 + \zeta\omega_n x_0}{\omega_d}\sin(\omega_d t)\right\} = X\,e^{-\zeta\omega_n t}\cos(\omega_d t - \phi).$$
2. **Critically damped ($\zeta = 1$):** Repeated real root $s = -\omega_n$ yields $x(t) = \left\{x_0 + (\dot{x}_0 + \omega_n x_0)t\right\}e^{-\omega_n t}$, returning a mass released from rest to equilibrium in the fastest possible non-oscillatory settling time without overshoot.
3. **Overdamped ($\zeta > 1$):** Two distinct negative real roots $s_{1,2} = -\left(\zeta \mp \sqrt{\zeta^2 - 1}\right)\omega_n$ give $x(t) = C_1 e^{s_1 t} + C_2 e^{s_2 t}$. As $\zeta$ grows large, the slower root $s_1 \approx -\omega_n / (2\zeta)$ approaches zero, making heavily overdamped systems sluggish.

### 2.2 Exact Proof of Peak Spacing and Logarithmic Decrement $\delta$

Because the envelope $e^{-\zeta\omega_n t}$ decays continuously, local extrema of $x(t) = X e^{-\zeta\omega_n t}\cos(\omega_d t - \phi)$ do *not* coincide exactly with $\cos(\omega_d t - \phi) = 1$. Differentiating $x(t)$ and setting $\dot{x}(t) = 0$ gives:

$$\dot{x}(t) = -X e^{-\zeta\omega_n t}\left\{\zeta\omega_n\cos(\omega_d t - \phi) + \omega_d\sin(\omega_d t - \phi)\right\} = 0 \implies \tan(\omega_d t_k - \phi) = -\frac{\zeta}{\sqrt{1 - \zeta^2}}.$$

Crucially, because the right-hand side is a constant independent of $k$, consecutive positive peaks $t_0, t_1, \dots, t_n$ satisfy $\omega_d(t_{k+1} - t_k) = 2\pi$, proving rigorously that **adjacent positive peaks remain separated by exactly one damped period $T_d = 2\pi/\omega_d$** and share identical cosine phase factor $\cos(\omega_d t_k - \phi) = \sqrt{1 - \zeta^2}$! Taking the ratio of peak $x_0 = x(t_0)$ to peak $x_n = x(t_0 + n T_d)$ cancels both $X$ and $\cos(\omega_d t_k - \phi)$ identically:

$$\frac{x_0}{x_n} = \frac{e^{-\zeta\omega_n t_0}}{e^{-\zeta\omega_n(t_0 + n T_d)}} = e^{n\zeta\omega_n T_d}.$$

Taking the natural logarithm and dividing by $n$ defines the **logarithmic decrement** $\delta$:

$$\delta \equiv \frac{1}{n}\ln\left(\frac{x_0}{x_n}\right) = \zeta\omega_n T_d = \frac{2\pi\zeta}{\sqrt{1 - \zeta^2}}.$$

Squaring both sides gives $\delta^2(1 - \zeta^2) = 4\pi^2\zeta^2$, which inverts **exactly** for damping ratio $\zeta$ without small-angle approximations:

$$\zeta = \frac{\delta}{\sqrt{4\pi^2 + \delta^2}}.$$

Notice the quantitative hallmark of pure **linear viscous damping**: successive peak ratios $x_k / x_{k+1} = e^{\delta}$ are constant, so plotting $\ln(x_k)$ against cycle number $k$ yields a straight line of slope $-\delta$, and theoretically motion decays asymptotically without ever arresting in finite time.

### 2.3 Coulomb Dry-Friction Linear-Envelope Decay and Deadband Arrest

Now replace the viscous dashpot with constant dry sliding **Coulomb friction** of magnitude $F_f = \mu_k N$ ($F_f = \mu_k m g$ on a horizontal track) opposing the instantaneous velocity direction. The nonlinear piecewise-linear equation of motion is:

$$m\ddot{x} + k x = -F_f\,\operatorname{sgn}(\dot{x}),$$

which splits into two exact shifted harmonic oscillators depending on the sign of velocity $\dot{x}$:
- **Leftward half-cycle ($\dot{x} < 0$, friction rightward $+F_f$):** $m\ddot{x} + k(x - x_d) = 0$, where $x_d \equiv F_f / k = \mu_k N / k$ is the static-friction shift offset. Starting from rest at positive peak $x_0 > x_d$, the mass oscillates harmonically at the *unchanged* undamped natural frequency $\omega_n = \sqrt{k/m}$ around equilibrium center $+x_d$:
  $$x(t) = (x_0 - x_d)\cos(\omega_n t) + x_d \qquad \left(0 \le t \le \frac{\pi}{\omega_n}\right).$$
  At half-period $t = \pi/\omega_n$ ($\dot{x} = 0$), the negative turning point lands at $x_{1/2} = -(x_0 - 2 x_d)$, reducing amplitude by exactly $\Delta x_{1/2} = 2 x_d = 2\mu_k N / k$.
- **Rightward half-cycle ($\dot{x} > 0$, friction leftward $-F_f$):** Provided $|x_{1/2}| > x_d$, the mass reverses and oscillates around $-x_d$ for another half-period $\pi/\omega_n$, arriving at positive peak $x_1 = x_0 - 4 x_d$.

Three dramatic physical signatures distinguish **Coulomb dry-friction damping** from **viscous damping**:
1. **Linear (not exponential) envelope decay:** Every full oscillation cycle reduces peak amplitude by an identical constant arithmetic step:
   $$\Delta x_{\text{cycle}} = x_k - x_{k+1} = \frac{4 F_f}{k} = \frac{4\mu_k N}{k}, \qquad x_n = x_0 - n\,\frac{4\mu_k N}{k}.$$
2. **Zero frequency shift:** The oscillation period stays strictly fixed at the undamped period $T_n = 2\pi/\omega_n$ regardless of friction magnitude, unlike viscous damping where $T_d = T_n/\sqrt{1 - \zeta^2}$ lengthens.
3. **Finite-time deadband arrest:** Whenever a turning point falls inside the static **deadband** $|x_k| \le \mu_s N / k$, the spring restoring force $k|x_k|$ cannot overcome static breakaway friction $\mu_s N$, so the oscillator stops permanently at a nonzero residual offset!

## 3. Quantitative Scaling and Regime Comparison

| Free-Decay Regime | Envelope Decay Law | Oscillation Period | Settling / Arrest Time | Experimental Diagnostic Signature |
| --- | --- | --- | --- | --- |
| Undamped ($\zeta = 0$) | Constant amplitude $x_k = x_0$ | $T_n = 2\pi\sqrt{m/k}$ | Never decays | Constant peak height; $E = \text{const}$ |
| Lightly underdamped ($0 < \zeta \le 0.1$) | Exponential $x_n = x_0 e^{-n\delta}$ | $T_d \approx T_n(1 + \frac{1}{2}\zeta^2)$ | $t_{2\%} \approx 4 / (\zeta\omega_n)$ | Straight line on $\ln(x_k)$ vs. $k$; $\delta \approx 2\pi\zeta$ |
| Moderately damped ($0.1 < \zeta < 1$) | Exponential with exact $\delta = \frac{2\pi\zeta}{\sqrt{1-\zeta^2}}$ | $T_d = T_n/\sqrt{1-\zeta^2}$ lengthens | Fast oscillatory decay | Exact $\zeta = \delta/\sqrt{4\pi^2 + \delta^2}$ mandatory |
| Critical / overdamped ($\zeta \ge 1$) | Non-oscillatory exponential | No oscillation | Fastest at $\zeta = 1$; slower for $\zeta > 1$ | Zero zero-crossings from rest release |
| Coulomb dry friction ($\mu_k N$) | Linear $x_n = x_0 - n(4\mu_k N/k)$ | Strictly $T_n = 2\pi/\omega_n$ | Finite half-cycles into deadband | Straight line on linear $x_k$ vs. $k$; nonzero rest offset |

## 4. Worked Example: Viscous Log-Decrement Extraction and Coulomb Arrest Check

First, suppose an SDOF instrument table ($m = 6.00\text{ kg}$, $k = 2400\text{ N/m}$) undergoes a viscous free-decay test with initial peak $x_0 = 16.0\text{ mm}$ and 5th-cycle peak $x_5 = 2.00\text{ mm}$:
1. **Natural frequency:** $\omega_n = \sqrt{2400 / 6.00} = 20.00\text{ rad/s}$.
2. **Logarithmic decrement and damping ratio:**
   $$\delta = \frac{1}{5}\ln\left(\frac{16.0}{2.00}\right) = \frac{\ln 8}{5} = 0.41589, \qquad \zeta = \frac{0.41589}{\sqrt{4\pi^2 + 0.41589^2}} = 0.06605.$$
3. **Damped frequency and viscous coefficient:** $\omega_d = 20.00\sqrt{1 - 0.06605^2} = 19.956\text{ rad/s}$, and $c = 2\zeta\sqrt{mk} = 2(0.06605)(120.0) = 15.85\text{ N}\cdot\text{s/m}$.

Second, compare a horizontal slider ($m = 5.00\text{ kg}$, $k = 1000\text{ N/m}$, $g = 9.81\text{ m/s}^2$) damped purely by dry friction $\mu_k = \mu_s = 0.0500$ released from rest at $x_0 = 40.0\text{ mm}$. Here $x_d = \mu_k mg / k = 0.0500(5.00)(9.81)/1000 = 2.4525\text{ mm}$, so each full cycle removes $\Delta x_{\text{cycle}} = 4 x_d = 9.810\text{ mm}$: peak 1 lands at $30.19\text{ mm}$, peak 2 at $20.38\text{ mm}$, peak 3 at $10.57\text{ mm}$, and peak 4 at $0.760\text{ mm} \le 2.4525\text{ mm}$—arresting cleanly at $+0.760\text{ mm}$ after exactly 4 cycles!

## 5. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 5.1 Model Breakdown and Experimental Confounders

1. **Amplitude-dependent log decrement from mixed viscous + Coulomb damping:** If an experimental rail has *both* viscous damping and bearing dry friction, the apparent logarithmic decrement $\delta_{\text{app}} = \ln(x_k/x_{k+1})$ is NOT constant—it rises steadily as amplitude shrinks because the constant Coulomb loss $4\mu_k N/k$ consumes a growing fraction of remaining energy! Plotting both $x_k$ vs. $k$ and $\ln(x_k)$ vs. $k$ cleanly separates viscous from Coulomb contributions.
2. **Hysteretic (structural) damping in elastomers and metals:** Solid structural materials often dissipate energy per cycle proportional to $x^2$ *independently of frequency* rather than proportional to $\omega x^2$, yielding an equivalent loss factor $\eta_s \approx 2\zeta$ that drifts if extrapolated across wide stiffness sweeps.
3. **Nonlinear spring stiffening and large pendulum angles:** Large deflections introduce cubic Duffing restoring forces ($k x + \gamma x^3$) or $\sin\theta$ softening, making oscillation period amplitude-dependent and warping peak-ratio fits.
4. **Finite spring mass and non-rigid foundations:** A coil spring of mass $m_s$ adds effective mass $m_s / 3$ to $m$ (via Rayleigh's energy method), lowering true $\omega_n$ below $\sqrt{k/m}$, while compliant bench mounts introduce a coupled second DOF.

### 5.2 Scope Boundaries

Linear SDOF viscous and piecewise-linear Coulomb models above assume rigid foundations, constant spring stiffness $k$, and single-axis translation or rotation. Multi-DOF coupled modal analysis, seismic structural qualification, and machinery vibration certification are explicitly excluded.
