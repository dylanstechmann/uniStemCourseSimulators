# Rectilinear and Curvilinear Particle Kinematics in Cartesian and Path ($n$-$t$) Coordinates

**Course:** Engineering Dynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Rectilinear Motion and Differential Kinematic Relations

Kinematics describes the geometry of motion—position, velocity, and acceleration—without reference to the forces that cause it. For a particle moving along a single straight coordinate axis $s(t)$, instantaneous velocity $v$ and acceleration $a$ are defined by time derivatives:

$$v = \frac{ds}{dt}, \qquad a = \frac{dv}{dt} = \frac{d^2 s}{dt^2}.$$

When acceleration is prescribed as a function of position $a(s)$ or velocity $a(v)$ rather than time $t$, eliminating $dt = ds/v = dv/a$ yields the differential chain identity:

$$a\,ds = v\,dv.$$

Integrating $a(s)\,ds = v\,dv$ from initial state $(s_0, v_0)$ to $(s, v)$ gives $\frac{1}{2}(v^2 - v_0^2) = \int_{s_0}^s a(\sigma)\,d\sigma$. Similarly, when drag produces $a(v) = -k v$ or $a(v) = -c v^2$, separating variables in $dv / a(v) = dt$ or $v\,dv / a(v) = ds$ recovers exact velocity-time or velocity-position trajectories. A positive speed does not imply positive acceleration: if $v$ and $a$ carry opposite signs, speed decreases even if position continues increasing.

## 2. Cartesian Curvilinear Motion and Parametric Trajectories

In a fixed Cartesian frame $(\hat{i}, \hat{j}, \hat{k})$, the unit vectors remain constant in both magnitude and direction, so time differentiation acts component-wise on $\mathbf{r}(t) = x(t)\hat{i} + y(t)\hat{j} + z(t)\hat{k}$:

$$\mathbf{v}(t) = \dot{x}\hat{i} + \dot{y}\hat{j} + \dot{z}\hat{k}, \qquad \mathbf{a}(t) = \ddot{x}\hat{i} + \ddot{y}\hat{j} + \ddot{z}\hat{k}.$$

When a planar curve $y = f(x)$ is traversed with known horizontal kinematics $(\dot{x}, \ddot{x})$, repeated application of the chain and product rules yields $\dot{y} = f'(x)\dot{x}$ and $\ddot{y} = f''(x)\dot{x}^2 + f'(x)\ddot{x}$. Notice that even when horizontal acceleration $\ddot{x} = 0$, curved paths with $f''(x) \neq 0$ generate non-zero vertical acceleration $\ddot{y}$ required to bend the velocity vector along the tangent.

## 3. Intrinsic Path ($n$-$t$) Coordinates and Radius of Curvature

For motion along a known smooth curve, intrinsic path coordinates attach an orthonormal moving basis directly to the particle: the unit tangent $\hat{e}_t$ points in the instantaneous direction of motion ($\mathbf{v} = v\hat{e}_t$ with speed $v \ge 0$), and the principal unit normal $\hat{e}_n$ points perpendicularly toward the local center of curvature (the concave side of the trajectory).

Because $\hat{e}_t$ rotates at rate $d\theta/dt = v/\rho$ where $\rho$ is the local radius of curvature, $\dot{\hat{e}}_t = (v/\rho)\hat{e}_n$. Differentiating $\mathbf{v} = v\hat{e}_t$ by the product rule splits acceleration into tangential and normal components:

$$\mathbf{a} = \dot{v}\hat{e}_t + \frac{v^2}{\rho}\hat{e}_n, \qquad a_t = \dot{v} = \frac{dv}{dt}, \qquad a_n = \frac{v^2}{\rho} \ge 0.$$

Tangential acceleration $a_t$ alters only the magnitude of velocity (speeding up or slowing down), whereas normal acceleration $a_n$ alters only the direction of velocity and always points toward the concave center of curvature. For a planar graph $y(x)$, the radius of curvature is:

$$\rho = \frac{\left[1 + (y')^2\right]^{3/2}}{\left|y''\right|}.$$

At an inflection point where $y'' = 0$, $\rho \to \infty$ and normal acceleration vanishes instantaneously ($a_n = 0$). Total acceleration magnitude satisfies $|\mathbf{a}| = \sqrt{a_t^2 + a_n^2}$.

## 4. Worked Example: Variable Rectilinear Acceleration and Parabolic $n$-$t$ Decomposition

First, consider a synthetic linear actuator shuttle starting at $s = 0$ with $v_0 = 3.00\text{ m/s}$ under position-dependent acceleration $a(s) = 4.00 - 0.50 s\text{ m/s}^2$. Applying $v\,dv = a\,ds$ up to $s = 6.00\text{ m}$ gives:

$$\frac{1}{2}(v^2 - 3.00^2) = \int_0^{6.00} (4.00 - 0.50 s)\,ds = 4.00(6.00) - 0.25(6.00)^2 = 15.0\text{ m}^2/\text{s}^2,$$

so $v = \sqrt{9.00 + 30.0} = \sqrt{39.0} = 6.245\text{ m/s}$.

Second, suppose a guide pin follows $y(x) = 0.040\,x^2$ (in meters) at $x = 5.00\text{ m}$ with constant $\dot{x} = 3.00\text{ m/s}$ ($\ddot{x} = 0$). Then $y'(5) = 0.080(5.00) = 0.400$ and $y'' = 0.080\text{ m}^{-1}$, so:
1. **Radius of curvature:** $\rho = \frac{(1 + 0.400^2)^{3/2}}{0.080} = \frac{1.16^{1.5}}{0.080} = 15.617\text{ m}$.
2. **Speed and normal acceleration:** $v = \dot{x}\sqrt{1 + (y')^2} = 3.00\sqrt{1.16} = 3.231\text{ m/s}$, giving $a_n = \frac{v^2}{\rho} = \frac{10.440}{15.617} = 0.6685\text{ m/s}^2$.
3. **Tangential acceleration:** Since $\ddot{y} = y''\dot{x}^2 = 0.080(9.00) = 0.720\text{ m/s}^2$ purely upward, $a_t = \mathbf{a}\cdot\hat{e}_t = \frac{\ddot{y}\,y'}{\sqrt{1+(y')^2}} = 0.2674\text{ m/s}^2$, verifying $\sqrt{a_t^2 + a_n^2} = 0.720\text{ m/s}^2$.

## 5. Model Assumptions and Scope Boundaries

All path formulas assume twice-differentiable trajectories ($C^2$) in an inertial frame and treat the moving object as a point mass without rotational orientation. Three-dimensional Frenet–Serret torsion and numerical stiff-ODE integration are deferred beyond this introductory kinematic unit. All scenarios are synthetic instructional models providing no actuator hardware validation or safety certification.
