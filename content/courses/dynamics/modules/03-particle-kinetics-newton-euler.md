# Newton–Euler Particle Kinetics in Inertial, Path ($n$-$t$), and Polar ($r$-$\theta$) Frames

**Course:** Engineering Dynamics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Free-Body Diagrams, Kinetic Diagrams, and Equations of Motion

Newton's second law for a particle of constant mass $m$ observed from an inertial reference frame states that the vector sum of all real physical forces equals the mass–acceleration product:

$$\sum \mathbf{F} = m\,\mathbf{a}.$$

Separating the **free-body diagram (FBD)**—which isolates the particle and depicts exclusively physical contact, gravitational, spring, and fluid drag forces—from the **kinetic diagram (KD)**—which depicts the resultant inertial vector $m\mathbf{a}$—eliminates the persistent conceptual error of double-counting centripetal acceleration $m v^2/\rho$ as an extra outward "centrifugal force" inside an inertial frame.

## 2. First-Principles Derivation: Projected Kinetics, Banked-Curve Envelope, and Keplerian Angular Momentum

### 2.1 Projecting Newton's Second Law into $n$-$t$ and $r$-$\theta$ Frames

Because $\sum \mathbf{F} = m\mathbf{a}$ is a coordinate-free vector identity in an inertial frame, projecting both sides onto any orthonormal basis at the instant of interest produces exact scalar equations of motion.

1. **Intrinsic path ($n$-$t$-$b$) frame:** Substituting $\mathbf{a} = \dot{v}\hat{\mathbf{e}}_t + (v^2/\rho)\hat{\mathbf{e}}_n + 0\,\hat{\mathbf{e}}_b$ from Module 1 yields:
   $$\sum F_t = m\dot{v}, \qquad \sum F_n = m\frac{v^2}{\rho}, \qquad \sum F_b = 0.$$
   Here $\hat{\mathbf{e}}_b = \hat{\mathbf{e}}_t \times \hat{\mathbf{e}}_n$ is normal to the osculating plane. Because the particle never accelerates out of its local osculating plane, forces along $\hat{\mathbf{e}}_b$ always sum to zero. For vertical circular motion of radius $R$, the inward normal points upward at the bottom ($N_{\text{bot}} - mg = mv_{\text{bot}}^2/R$) and downward at the top ($N_{\text{top}} + mg = mv_{\text{top}}^2/R$), so maintaining unilateral track contact ($N_{\text{top}} \ge 0$) demands $v_{\text{top}} \ge \sqrt{gR}$.
2. **Polar ($r$-$\theta$-$z$) frame:** Substituting $\mathbf{a} = (\ddot{r} - r\dot{\theta}^2)\hat{\mathbf{e}}_r + (r\ddot{\theta} + 2\dot{r}\dot{\theta})\hat{\mathbf{e}}_\theta + \ddot{z}\hat{\mathbf{e}}_z$ from Module 2 yields:
   $$\sum F_r = m\left(\ddot{r} - r\dot{\theta}^2\right), \qquad \sum F_\theta = m\left(r\ddot{\theta} + 2\dot{r}\dot{\theta}\right), \qquad \sum F_z = m\ddot{z}.$$
   In a horizontal rotating slotted arm ($\ddot{\theta} = 0$, $\dot{r} \neq 0$), the smooth slot wall must supply a real physical normal force $N_\theta = 2m\dot{r}\dot{\theta}$ to produce the Coriolis acceleration. Along a smooth curved slot $r = f(\theta)$ inclined at polar angle $\psi$ where $\tan\psi = r/(dr/d\theta)$, the wall reaction $N$ acts perpendicular to the curve tangent, coupling both axes via $\pm N\sin\psi$ and $\pm N\cos\psi$.

### 2.2 Banked-Curve Slip-Speed Envelope ($v_{\min} \le v \le v_{\max}$)

Consider a point-mass test sled of mass $m$ traversing a horizontal circular turn of radius $\rho$ on a track banked inward at angle $\theta \in (0, \pi/2)$ with static lateral friction coefficient $\mu_s$. Select horizontal inward normal axis $\hat{\mathbf{e}}_n$ (where $a_n = v^2/\rho$) and vertical upward binormal axis $\hat{\mathbf{e}}_b$ (where $a_b = 0$). Resolving normal contact force $N$ and static friction $f$ along $(\hat{\mathbf{e}}_n, \hat{\mathbf{e}}_b)$:

- **Upper slip boundary ($v = v_{\max}$, impending outward skid):** Friction acts *down the bank* at its Coulomb limit $f = \mu_s N$ to assist inward turning:
  $$\sum F_n = N\sin\theta + \mu_s N\cos\theta = m\frac{v_{\max}^2}{\rho}, \qquad \sum F_b = N\cos\theta - \mu_s N\sin\theta - mg = 0.$$
  Solving the vertical equation gives $N = mg / (\cos\theta - \mu_s\sin\theta)$, which remains physically positive only when $\cos\theta - \mu_s\sin\theta > 0 \iff \mu_s\tan\theta < 1$. Substituting $N$ into the normal equation cancels mass $m$ identically:
  $$v_{\max} = \sqrt{\rho g\,\frac{\sin\theta + \mu_s\cos\theta}{\cos\theta - \mu_s\sin\theta}} = \sqrt{\rho g\,\frac{\tan\theta + \mu_s}{1 - \mu_s\tan\theta}} \qquad (\mu_s\tan\theta < 1).$$
  When $\mu_s\tan\theta \ge 1$, increasing speed increases normal force $N$ faster than the outward centrifugal demand, so Coulomb point-mass sliding cannot occur at any finite speed (real bodies instead roll over or suffer structural tire failure).
- **Lower slip boundary ($v = v_{\min}$, impending inward slide):** Friction reverses to act *up the bank* at $f = \mu_s N$, simply flipping the sign of $\mu_s$:
  $$v_{\min} = \sqrt{\rho g\,\frac{\sin\theta - \mu_s\cos\theta}{\cos\theta + \mu_s\sin\theta}} = \sqrt{\rho g\,\frac{\tan\theta - \mu_s}{1 + \mu_s\tan\theta}} \qquad (\tan\theta > \mu_s).$$
  If $\tan\theta \le \mu_s$, static friction alone holds the sled stationary on the slope, so $v_{\min} = 0$. Setting $\mu_s = 0$ collapses both bounds onto the frictionless ideal design speed $v_{\text{ideal}} = \sqrt{\rho g \tan\theta}$.

### 2.3 Keplerian Central-Force Angular-Momentum Conservation

Suppose a particle moves solely under a **central force** $\mathbf{F} = F_r(r)\,\hat{\mathbf{e}}_r$ always directed toward or away from a fixed center $O$ (such as Newtonian gravity $F_r = -G M m / r^2$ or a central linear spring $F_r = -k r$). Because the transverse force vanishes identically ($\sum F_\theta = 0$), the polar transverse equation of motion reduces to:

$$m\left(r\ddot{\theta} + 2\dot{r}\dot{\theta}\right) = 0.$$

Multiply through by $r/m$ and recognize the left-hand side as an exact time derivative via the product rule:

$$r^2\ddot{\theta} + 2r\dot{r}\dot{\theta} = \frac{d}{dt}\left(r^2\dot{\theta}\right) = 0 \implies r^2\dot{\theta} = h = \text{const}.$$

Here $h = |\mathbf{r} \times \mathbf{v}| = r v_\theta = |\mathbf{H}_O|/m$ is the constant **specific angular momentum** about $O$. Notice two profound geometric and dynamical consequences:
1. **Kepler's Second Law (Equal Areas in Equal Times):** The infinitesimal triangular area swept by the position vector $\mathbf{r}$ in time $dt$ is $dA = \frac{1}{2} r\,(r\,d\theta)$, so the areal velocity is strictly invariant for *any* central force law $F_r(r)$, not merely inverse-square gravity:
   $$\frac{dA}{dt} = \frac{1}{2}r^2\dot{\theta} = \frac{h}{2} = \text{const}.$$
2. **Radial Effective-Potential Reduction:** Eliminating $\dot{\theta} = h/r^2$ from the radial equation $m(\ddot{r} - r\dot{\theta}^2) = F_r(r)$ yields a closed one-dimensional radial equation with a repulsive centrifugal barrier $+m h^2 / r^3$:
   $$m\ddot{r} = F_r(r) + \frac{m h^2}{r^3} = -\frac{d}{dr}\left[V(r) + \frac{m h^2}{2 r^2}\right].$$
   For inverse-square attraction $F_r = -\mu m / r^2$, introducing the reciprocal variable $u(\theta) = 1/r$ transforms this via Binet's identity $\ddot{r} = -h^2 u^2 (d^2 u/d\theta^2)$ into the linear harmonic ODE $d^2 u/d\theta^2 + u = \mu/h^2$, whose conic-section solutions $r(\theta) = \frac{h^2/\mu}{1 + e\cos(\theta - \theta_0)}$ recover Kepler's elliptical, parabolic, and hyperbolic orbits directly from Newton's laws.

## 3. Velocity-Dependent Drag and Terminal Speed

For vertical fall under constant gravity $mg$ and linear viscous drag $F_d = c v$ ($c > 0$), $m\,dv/dt = mg - c v$. Setting $dv/dt = 0$ defines terminal velocity $v_T = mg/c$, and integrating from rest gives $v(t) = v_T(1 - e^{-(c/m)t})$. Under quadratic aerodynamic drag $F_d = \frac{1}{2}\rho_{\text{air}} C_D A v^2$, $v_T = \sqrt{2mg / (\rho_{\text{air}} C_D A)}$, so $v_T \propto \sqrt{m}$ rather than linear in $m$.

## 4. Quantitative Scaling and Regime Comparison

| Kinetic Regime | Controlling Equation | Characteristic Speed / Force Scaling | Governing Parameter | Primary Limit / Instability |
| --- | --- | --- | --- | --- |
| Frictionless banked turn | $N\sin\theta = mv^2/\rho$, $N\cos\theta = mg$ | $v_{\text{ideal}} = \sqrt{\rho g\tan\theta}$ | Bank angle $\theta$, radius $\rho$ | Independent of $m$; any speed offset requires friction |
| Frictional banked envelope | $v_{\max,\min} = \sqrt{\rho g\frac{\tan\theta \pm \mu_s}{1 \mp \mu_s\tan\theta}}$ | Envelope widens with $\mu_s$; locks at $\mu_s\tan\theta = 1$ | $\mu_s$, $\theta$, $\rho$ | Overturning (tipping) preempts skidding for tall CG |
| Rotating slotted guide | $N_\theta = m(r\ddot{\theta} + 2\dot{r}\dot{\theta})$ | $N_\theta \propto m\dot{r}\dot{\theta}$ at constant spin | Spin $\dot{\theta}$, radial speed $\dot{r}$ | Slot friction $\mu_k |N_\theta|$ couples back into $\ddot{r}$ |
| Central-force orbit | $r^2\dot{\theta} = h$, $m\ddot{r} = F_r + mh^2/r^3$ | $v_\theta = h/r \propto r^{-1}$, $dA/dt = h/2$ | Specific angular momentum $h$ | Non-central drag/thrust breaks $h = \text{const}$ |
| Terminal viscous vs. quad drag | $mg = c v_T$ vs. $mg = \frac{1}{2}\rho_{\text{air}} C_D A v_T^2$ | $v_T \propto m$ (linear) vs. $v_T \propto \sqrt{m}$ (quad) | Reynolds number $\text{Re}$ | Wake turbulence shifts $C_D$ abruptly at drag crisis |

## 5. Worked Example: Slotted Arm Contact Force, Banked Envelope, and Loop Margin

A synthetic collar of mass $m = 1.20\text{ kg}$ moves outward along a horizontal smooth slotted bar turning at constant $\dot{\theta} = 5.00\text{ rad/s}$ ($\ddot{\theta} = 0$). At $r = 0.50\text{ m}$, $\dot{r} = 1.80\text{ m/s}$, and a radial spring pulls inward with $F_{\text{sp}} = 24.0\text{ N}$:
1. **Radial acceleration:** From $\sum F_r = -F_{\text{sp}} = m(\ddot{r} - r\dot{\theta}^2)$,
   $$\ddot{r} = r\dot{\theta}^2 - \frac{F_{\text{sp}}}{m} = 0.50(5.00)^2 - \frac{24.0}{1.20} = 12.50 - 20.00 = -7.50\text{ m/s}^2.$$
2. **Transverse slot contact force:**
   $$N_\theta = m(r\ddot{\theta} + 2\dot{r}\dot{\theta}) = 1.20\left[0 + 2(1.80)(5.00)\right] = 21.60\text{ N}.$$

In a separate vertical loop check of radius $R = 3.00\text{ m}$ ($g = 9.81\text{ m/s}^2$), minimum top speed to avoid separation is $v_{\min} = \sqrt{9.81 \times 3.00} = 5.425\text{ m/s}$. And on a synthetic track of radius $\rho = 100\text{ m}$ banked at $\theta = 20.0^\circ$ with $\mu_s = 0.250$, frictionless $v_{\text{ideal}} = \sqrt{100(9.81)\tan 20^\circ} = 18.90\text{ m/s}$, while the frictional envelope expands to $v_{\min} = 10.12\text{ m/s}$ and $v_{\max} = 25.74\text{ m/s}$.

## 6. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Experimental Confounders

1. **Rollover preempting lateral skidding:** The point-mass banked-curve envelope ignores finite track width $b$ and center-of-mass height $h_{\text{CG}}$. A tall sled rolls over whenever lateral demand exceeds the geometric ratio $b / (2 h_{\text{CG}})$ even if $\mu_s$ has not been reached.
2. **Coupled slot-wall friction feedback:** In a real slotted guide with kinetic friction $\mu_k > 0$, the Coriolis normal reaction $N_\theta = 2m\dot{r}\dot{\theta}$ creates a radial friction drag $-\mu_k |N_\theta|\,\operatorname{sgn}(\dot{r})$, turning the radial ODE into a nonlinear velocity-coupled system that can self-lock when $\mu_k$ is large.
3. **Aerodynamic downforce and tire load sensitivity:** High-speed vehicles experience downforce $F_{\text{down}} \propto v^2$ (increasing available $N$ quadratically with speed), while real elastomeric tires exhibit decreasing effective $\mu_s$ at high vertical load—both distorting the simple mass-independent $v_{\max}$ formula.
4. **Non-central orbital perturbations:** Atmospheric drag, oblate planetary gravity ($J_2$ zonal harmonics), and third-body tides introduce small transverse or out-of-plane forces that cause $h$ and orbital plane orientation to drift slowly over many revolutions.

### 6.2 Scope Boundaries

Equations above assume constant mass (deferring variable-mass propulsion to Module 5), point-mass dynamics without rigid-body wheel inertia, and strictly inertial reference frames. All figures and parameters are original synthetic teaching models providing zero automotive crashworthiness, vehicle homologation, or regulatory safety certification.
