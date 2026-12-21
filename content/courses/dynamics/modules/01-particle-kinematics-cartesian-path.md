# Rectilinear and Curvilinear Particle Kinematics in Cartesian and Path ($n$-$t$) Coordinates

**Course:** Engineering Dynamics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Rectilinear Motion and Differential Kinematic Relations

Kinematics describes the geometry of motion—position, velocity, and acceleration—without reference to the forces that generate it. For a particle moving along a single straight coordinate axis $s(t)$ measured from a fixed inertial origin, instantaneous velocity $v$ and acceleration $a$ are defined by time derivatives:

$$v = \frac{ds}{dt}, \qquad a = \frac{dv}{dt} = \frac{d^2 s}{dt^2}.$$

When acceleration is prescribed as a function of position $a(s)$ or velocity $a(v)$ rather than explicit time $t$, eliminating the time differential $dt = ds/v = dv/a$ yields the fundamental chain identity:

$$a\,ds = v\,dv.$$

Integrating $a(s)\,ds = v\,dv$ from initial state $(s_0, v_0)$ to $(s, v)$ gives $\frac{1}{2}(v^2 - v_0^2) = \int_{s_0}^s a(\sigma)\,d\sigma$. Similarly, when resistive drag produces $a(v) = -k v$ or $a(v) = -c v^2$, separating variables in $dv/a(v) = dt$ or $v\,dv/a(v) = ds$ yields closed-form velocity-time and velocity-position trajectories. A positive velocity does not imply positive acceleration: whenever $v$ and $a$ carry opposite algebraic signs, the speed $|v|$ decreases even while position $s$ continues advancing.

## 2. Cartesian Curvilinear Motion and Parametric Trajectories

In a fixed inertial Cartesian frame $(\hat{\mathbf{i}}, \hat{\mathbf{j}}, \hat{\mathbf{k}})$, the basis unit vectors remain constant in both magnitude and direction ($\dot{\hat{\mathbf{i}}} = \dot{\hat{\mathbf{j}}} = \dot{\hat{\mathbf{k}}} = \mathbf{0}$), so time differentiation acts component-wise on the position vector $\mathbf{r}(t) = x(t)\hat{\mathbf{i}} + y(t)\hat{\mathbf{j}} + z(t)\hat{\mathbf{k}}$:

$$\mathbf{v}(t) = \dot{x}\hat{\mathbf{i}} + \dot{y}\hat{\mathbf{j}} + \dot{z}\hat{\mathbf{k}}, \qquad \mathbf{a}(t) = \ddot{x}\hat{\mathbf{i}} + \ddot{y}\hat{\mathbf{j}} + \ddot{z}\hat{\mathbf{k}}.$$

When a planar curve $y = f(x)$ is traversed with prescribed horizontal kinematics $(\dot{x}, \ddot{x})$, repeated application of the chain and product rules yields $\dot{y} = f'(x)\dot{x}$ and $\ddot{y} = f''(x)\dot{x}^2 + f'(x)\ddot{x}$. Notice that even when horizontal acceleration vanishes ($\ddot{x} = 0$), curved paths with $f''(x) \neq 0$ require nonzero vertical acceleration $\ddot{y} = f''(x)\dot{x}^2$ solely to redirect the velocity vector continuously along the local tangent.

## 3. First-Principles Derivation: Frenet–Serret Path Coordinates, Curvature, and Drag Integration

### 3.1 Frenet–Serret Intrinsic Normal–Tangential Coordinates

Attach an orthonormal moving basis directly to a particle traversing a smooth space curve parameterized by arc length $s(t)$. Because the displacement increment $d\mathbf{r}$ lies along the path with magnitude $ds = |d\mathbf{r}|$, the **unit tangent vector** is defined as

$$\hat{\mathbf{e}}_t = \frac{d\mathbf{r}}{ds}, \qquad \mathbf{v} = \frac{d\mathbf{r}}{dt} = \frac{d\mathbf{r}}{ds}\frac{ds}{dt} = v\,\hat{\mathbf{e}}_t,$$

where $v = \dot{s} \ge 0$ is the instantaneous speed along the forward sense of $\hat{\mathbf{e}}_t$. To differentiate $\mathbf{v}$, we need the rate of change of the rotating unit vector $\hat{\mathbf{e}}_t$. Differentiate the unit-length identity $\hat{\mathbf{e}}_t \cdot \hat{\mathbf{e}}_t = 1$ with respect to arc length $s$:

$$\frac{d}{ds}\left(\hat{\mathbf{e}}_t \cdot \hat{\mathbf{e}}_t\right) = 2\,\hat{\mathbf{e}}_t \cdot \frac{d\hat{\mathbf{e}}_t}{ds} = 0 \implies \frac{d\hat{\mathbf{e}}_t}{ds} \perp \hat{\mathbf{e}}_t.$$

Thus $d\hat{\mathbf{e}}_t / ds$ is strictly orthogonal to $\hat{\mathbf{e}}_t$ and points toward the concave side of the curve. Its magnitude defines the local **curvature** $\kappa(s) = |d\hat{\mathbf{e}}_t/ds| \ge 0$, whose reciprocal is the **radius of curvature** $\rho(s) = 1/\kappa(s)$. Defining the **principal unit normal** $\hat{\mathbf{e}}_n$ along $d\hat{\mathbf{e}}_t/ds$ gives the first planar Frenet–Serret relation:

$$\frac{d\hat{\mathbf{e}}_t}{ds} = \kappa\,\hat{\mathbf{e}}_n = \frac{1}{\rho}\,\hat{\mathbf{e}}_n.$$

Geometrically, over an infinitesimal arc $ds$, the tangent rotates by angle $d\theta = ds/\rho$ toward the center of curvature $C$ of the osculating circle, producing $|d\hat{\mathbf{e}}_t| = 1\cdot d\theta = ds/\rho$. Applying the chain rule converts the spatial derivative into a time derivative:

$$\dot{\hat{\mathbf{e}}}_t = \frac{d\hat{\mathbf{e}}_t}{ds}\frac{ds}{dt} = \frac{v}{\rho}\,\hat{\mathbf{e}}_n.$$

Completing the right-handed triad with the **binormal unit vector** $\hat{\mathbf{e}}_b = \hat{\mathbf{e}}_t \times \hat{\mathbf{e}}_n$ (which remains fixed for a planar curve, so torsion $\tau = 0$), differentiating $\mathbf{v} = v\,\hat{\mathbf{e}}_t$ by the product rule splits the total acceleration vector cleanly into tangential and normal components:

$$\mathbf{a} = \frac{d}{dt}\left(v\,\hat{\mathbf{e}}_t\right) = \dot{v}\,\hat{\mathbf{e}}_t + v\,\dot{\hat{\mathbf{e}}}_t = \dot{v}\,\hat{\mathbf{e}}_t + \frac{v^2}{\rho}\,\hat{\mathbf{e}}_n.$$

Here $a_t = \dot{v} = dv/dt$ governs exclusively the rate of change of speed (tangential to the curve), while $a_n = v^2/\rho \ge 0$ governs exclusively the turning rate of velocity toward the concave center of curvature and has zero binormal component ($\mathbf{a}\cdot\hat{\mathbf{e}}_b = 0$). Because $\hat{\mathbf{e}}_t \perp \hat{\mathbf{e}}_n$, the total acceleration magnitude satisfies $|\mathbf{a}| = \sqrt{a_t^2 + a_n^2}$. Notice that differentiating $\hat{\mathbf{e}}_n \cdot \hat{\mathbf{e}}_t = 0$ for a planar curve also yields the second planar Frenet–Serret identity $\dot{\hat{\mathbf{e}}}_n = -(v/\rho)\,\hat{\mathbf{e}}_t$, which is needed whenever third-order jerk $\dot{\mathbf{a}}$ is evaluated for cam or ride-smoothness kinematics.

### 3.2 Derivation of Planar Graph Curvature $\rho(x)$

For a twice-differentiable planar trajectory expressed explicitly as $y = y(x)$, the local tangent slope angle $\theta(x)$ measured from the $+x$-axis satisfies $\tan\theta = y'(x) = dy/dx$. Differentiating both sides with respect to $x$ yields:

$$\sec^2\theta\,\frac{d\theta}{dx} = y''(x) \implies \frac{d\theta}{dx} = \frac{y''(x)}{1 + \tan^2\theta} = \frac{y''(x)}{1 + (y')^2}.$$

Meanwhile, the Euclidean arc-length differential along $y(x)$ satisfies $ds = \sqrt{dx^2 + dy^2} = \sqrt{1 + (y')^2}\,dx$ for $dx > 0$. Combining these two differentials yields the curvature $\kappa = |d\theta/ds|$ and radius of curvature $\rho = 1/\kappa$:

$$\kappa = \left|\frac{d\theta}{ds}\right| = \left|\frac{d\theta/dx}{ds/dx}\right| = \frac{\left|y''\right|}{\left\{1 + (y')^2\right\}^{3/2}}, \qquad \rho = \frac{\left\{1 + (y')^2\right\}^{3/2}}{\left|y''\right|}.$$

Equivalently, for an arbitrary parametric curve $\mathbf{r}(t) = x(t)\hat{\mathbf{i}} + y(t)\hat{\mathbf{j}}$, taking the cross product $\mathbf{v} \times \mathbf{a} = (v\hat{\mathbf{e}}_t) \times (\dot{v}\hat{\mathbf{e}}_t + \frac{v^2}{\rho}\hat{\mathbf{e}}_n) = \frac{v^3}{\rho}\hat{\mathbf{e}}_b$ gives the coordinate-free formula:

$$\rho = \frac{|\mathbf{v}|^3}{|\mathbf{v} \times \mathbf{a}|} = \frac{\left(\dot{x}^2 + \dot{y}^2\right)^{3/2}}{\left|\dot{x}\ddot{y} - \dot{y}\ddot{x}\right|}.$$

At any inflection point where $y'' = 0$ (or $\dot{x}\ddot{y} = \dot{y}\ddot{x}$), curvature vanishes ($\kappa = 0$, $\rho \to \infty$) and the normal acceleration $a_n = v^2/\rho$ drops instantaneously to zero as $\hat{\mathbf{e}}_n$ flips across the curve to the opposite concave side.

### 3.3 Velocity-Dependent Drag Integration via $v\,dv/ds = a(v)$

When resistive deceleration depends purely on speed, writing $a = v\,dv/ds$ separates velocity and distance directly without first solving for time $t$. Consider two canonical drag laws starting from $s = 0$ with initial speed $v_0 > 0$:

1. **Linear viscous drag ($a(v) = -k\,v$, $k > 0$ in $\text{s}^{-1}$):** Substituting into $v\,dv/ds = -k v$ and canceling $v > 0$ yields $dv/ds = -k$, which integrates immediately to a strictly linear velocity–distance profile and a finite stopping distance $s_{\max}$:
   $$v(s) = v_0 - k s, \qquad s_{\max} = \frac{v_0}{k}.$$
   Separating $dv/dt = -k v$ yields exponential time decay $v(t) = v_0 e^{-kt}$ and $s(t) = (v_0/k)(1 - e^{-kt})$, confirming that the particle approaches $s_{\max}$ asymptotically as $t \to \infty$ while traveling only a finite distance.
2. **Quadratic aerodynamic drag ($a(v) = -c\,v^2$, $c > 0$ in $\text{m}^{-1}$):** Substituting into $v\,dv/ds = -c v^2$ separates as $dv/v = -c\,ds$. Integrating from $(0, v_0)$ to $(s, v)$ gives exponential decay in distance and a logarithmic distance requirement to reach any target speed $v \in (0, v_0)$:
   $$\int_{v_0}^v \frac{du}{u} = -c \int_0^s d\sigma \implies \ln\left(\frac{v}{v_0}\right) = -c s \implies s(v) = \frac{1}{c}\ln\left(\frac{v_0}{v}\right), \quad v(s) = v_0 e^{-c s}.$$
   Separating $dv/dt = -c v^2$ yields algebraic time decay $v(t) = v_0 / (1 + c v_0 t)$ and unbounded distance $s(t) = \frac{1}{c}\ln(1 + c v_0 t)$ as $t \to \infty$—pure quadratic drag never stops a particle in finite distance unless linear viscous or dry-friction cutoff acts at low speed.

## 4. Quantitative Scaling and Regime Comparison

| Kinematic Regime | Governing Relation | Speed & Distance Scaling | Characteristic Acceleration Behavior | Practical Domain & Transition Threshold |
| --- | --- | --- | --- | --- |
| Uniform acceleration ($a = a_0$) | $v^2 = v_0^2 + 2a_0\Delta s$ | $s \propto t^2$, $v \propto t$ | Constant $a_t = a_0$, $a_n = 0$ | Short free-fall or constant-thrust actuator strokes |
| Position-varying $a(s)$ | $\frac{1}{2}(v^2 - v_0^2) = \int a(s)\,ds$ | Reversal where $\int a\,ds = -\frac{1}{2}v_0^2$ | Non-uniform $a_t(s)$ along guide | Cam-follower ramps, spring-loaded shuttles |
| Linear viscous drag ($a = -kv$) | $v(s) = v_0 - ks$, $v(t) = v_0 e^{-kt}$ | Finite $s_{\max} = v_0/k$, $t \to \infty$ | $|a| \propto v$, vanishes linearly at stop | Low-Reynolds-number fluid dashpots ($\text{Re} \ll 1$) |
| Quadratic drag ($a = -cv^2$) | $v(s) = v_0 e^{-cs}$, $v(t) = \frac{v_0}{1 + cv_0 t}$ | Unbounded $s \propto \ln(v_0/v)$ | $|a| \propto v^2$, harsh initial deceleration | High-Reynolds-number bluff bodies ($\text{Re} \gtrsim 10^3$) |
| Curvilinear $n$-$t$ path | $\mathbf{a} = \dot{v}\hat{\mathbf{e}}_t + (v^2/\rho)\hat{\mathbf{e}}_n$ | $a_n \propto v^2/\rho$ at fixed curvature | $a_n = 0$ at inflections ($y'' = 0$) | High-speed curved tracks, rail/road transitions |

## 5. Worked Example: Variable Rectilinear Acceleration and Parabolic $n$-$t$ Decomposition

First, consider a synthetic linear actuator shuttle starting at $s = 0$ with $v_0 = 3.00\text{ m/s}$ under position-dependent acceleration $a(s) = 4.00 - 0.50\,s\text{ m/s}^2$. Applying $v\,dv = a\,ds$ up to $s = 6.00\text{ m}$ gives:

$$\frac{1}{2}\left(v^2 - 3.00^2\right) = \int_0^{6.00} (4.00 - 0.50\,s)\,ds = 4.00(6.00) - 0.25(6.00)^2 = 15.0\text{ m}^2/\text{s}^2,$$

so $v = \sqrt{9.00 + 30.0} = \sqrt{39.0} = 6.245\text{ m/s}$.

Second, suppose a guide pin follows $y(x) = 0.040\,x^2$ (in meters) at $x = 5.00\text{ m}$ with constant $\dot{x} = 3.00\text{ m/s}$ ($\ddot{x} = 0$). Then $y'(5) = 0.080(5.00) = 0.400$ and $y'' = 0.080\text{ m}^{-1}$, so:
1. **Radius of curvature:** $\rho = \frac{(1 + 0.400^2)^{3/2}}{0.080} = \frac{1.16^{1.5}}{0.080} = 15.617\text{ m}$.
2. **Speed and normal acceleration:** $v = \dot{x}\sqrt{1 + (y')^2} = 3.00\sqrt{1.16} = 3.231\text{ m/s}$, giving $a_n = \frac{v^2}{\rho} = \frac{10.440}{15.617} = 0.6685\text{ m/s}^2$.
3. **Tangential acceleration:** Since $\ddot{y} = y''\dot{x}^2 = 0.080(9.00) = 0.720\text{ m/s}^2$ purely upward, $a_t = \mathbf{a}\cdot\hat{\mathbf{e}}_t = \frac{\ddot{y}\,y'}{\sqrt{1+(y')^2}} = 0.2674\text{ m/s}^2$, verifying $\sqrt{a_t^2 + a_n^2} = 0.720\text{ m/s}^2$.

Third, if a synthetic braking shuttle slows from $v_0 = 10.0\text{ m/s}$ to $v = 2.50\text{ m/s}$ under pure quadratic drag $a(v) = -0.0400\,v^2$, the derived logarithmic distance law predicts $s = \frac{1}{0.0400}\ln(10.0 / 2.50) = 25.0\ln(4) = 34.66\text{ m}$.

## 6. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Experimental Confounders

1. **Curvature discontinuities ($C^1$ corners and clothoid absence):** Joining a straight tangent directly to a circular arc of constant radius $\rho_0$ leaves position and slope continuous ($C^1$) but creates a step jump in second derivative $y''$ and hence a step jump in normal acceleration $\Delta a_n = v^2/\rho_0$ (infinite jerk $\dot{\mathbf{a}}$). Real high-speed rails and cams insert Euler spiral (clothoid) transition curves whose curvature ramps linearly with arc length ($\kappa(s) \propto s$).
2. **Numerical differentiation noise amplification:** Extracting $\mathbf{v} = \dot{\mathbf{r}}$ and $\mathbf{a} = \ddot{\mathbf{r}}$ from discrete optical-encoder or camera position samples amplifies high-frequency measurement noise by $\omega$ and $\omega^2$ respectively; raw finite differences over noisy $y(x)$ points can flip the sign of $y''$ and corrupt inferred $\rho$ unless zero-phase low-pass filtering or spline regularization is applied.
3. **Mixed Reynolds-number drag transitions:** Pure $a = -c v^2$ breaks down as speed falls and Reynolds number drops into the intermediate or Stokes regime where linear viscous drag ($-kv$) and static bearing friction dominate—explaining why real vehicles halt in finite distance despite the unbounded quadratic-drag integral.
4. **Finite-body extent and non-inertial frames:** Treating a physical vehicle or mechanism link as a point mass fails whenever rotational pitch/yaw kinematics or Earth-rotation frame effects become comparable to $a_n$.

### 6.2 Scope Boundaries

All path formulas assume twice-differentiable trajectories ($C^2$) in a strictly inertial frame and model moving objects as point masses without rotational orientation. Three-dimensional Frenet–Serret torsion, stiff-ODE solvers, actuator hardware qualification, and vehicle crashworthiness or safety certification are explicitly excluded from this synthetic instructional unit.
