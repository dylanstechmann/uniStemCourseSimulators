# Nonlinear radius, invariant sets and a limit cycle

Linearization is a local tool. The existing toggle-switch lesson classifies isolated equilibria using Jacobian eigenvalues; it neither derives a closed periodic orbit nor resolves a nonhyperbolic equilibrium with purely imaginary eigenvalues. An exactly reducible planar nonlinear system provides the next analytical step. It lets us prove which amplitudes grow or decay, distinguish an attracting limit cycle from an attracting equilibrium, resolve a zero-real-part boundary explicitly, and verify numerical phase portraits against exact closed-form radii. The system below is invented and dimensionless, not a calibrated biological oscillator.

## Separate amplitude from rotation

Consider the smooth planar autonomous system with real bifurcation parameter $\mu$ and constant rotation frequency $\omega > 0$:

$$
x' = (\mu - r^2)x - \omega y,
\qquad
y' = \omega x + (\mu - r^2)y,
\qquad
r^2 = x^2 + y^2.
$$

Differentiating $r^2 = x^2 + y^2$ cancels the skew-symmetric rotation terms cleanly, while forming $x y' - y x'$ cancels the radial terms:

$$
\begin{aligned}
\frac{d(r^2)}{dt} &= 2(x x' + y y') = 2(\mu - r^2)(x^2 + y^2) = 2\mu r^2 - 2r^4, \\
r^2 \theta' &= x y' - y x' = \omega(x^2 + y^2) = \omega r^2.
\end{aligned}
$$

Whenever $r > 0$, dividing by $2r$ and $r^2$ respectively decouples the dynamics completely into polar coordinates:

$$
r' = \mu r - r^3 = r(\mu - r^2),
\qquad
\theta' = \omega.
$$

At the origin $(0, 0)$ the polar angle $\theta$ is undefined, even though the Cartesian vector field remains infinitely differentiable everywhere; numerical code should therefore integrate in Cartesian coordinates or guard against division by $r = 0$.

Introducing the squared radius $w = r^2$ produces a scalar logistic differential equation:

$$
w' = 2w(\mu - w), \qquad w(0) = w_0 = r_0^2 \ge 0.
$$

Because $w = 0$ and $w = \mu$ are exact constant solutions of this smooth scalar ODE, uniqueness prevents any trajectory with $w_0 > 0$ from ever crossing $w = 0$ (or crossing $w = \mu$) in finite time: the nonnegative half-line $w \ge 0$ is positively invariant for the continuous ODE. By contrast, an excessively large forward-Euler step can still step across zero into $w < 0$, exposing a numerical stability failure rather than a flaw in the continuous dynamics.

## Positive parameter: an attracting periodic orbit

When $\mu > 0$, the radial equation $r' = r(\mu - r^2)$ has two nonnegative equilibria: the unstable origin $r = 0$ and the positive attracting radius $r_* = \sqrt{\mu}$. Because $r' > 0$ on $(0, r_*)$ and $r' < 0$ on $(r_*, \infty)$, every trajectory launched at any nonzero initial point approaches the invariant circle $r = r_*$, traversing it at constant angular speed $\theta' = \omega$ with exact period

$$
r_* = \sqrt{\mu}, \qquad T = \frac{2\pi}{\omega}.
$$

This invariant circle is an isolated periodic orbit—a **limit cycle**. Nearby trajectories converge to the circle *as a set* (orbital attraction), not necessarily to one specified moving point on it, because any initial angular offset $\Delta\theta_0$ is preserved forever under $\theta' = \omega$. Linearizing the radial equation around $r_* = \sqrt{\mu}$ gives the radial decay exponent, while the tangential phase direction remains neutral:

$$
\left.\frac{d}{dr}\bigl(\mu r - r^3\bigr)\right|_{r = r_*} = \mu - 3r_*^2 = \mu - 3\mu = -2\mu < 0.
$$

General planar nonlinear systems rarely decouple radially like this, making this model an ideal analytical benchmark.

Separating variables in $w' = 2w(\mu - w)$ via partial fractions $\frac{1}{w(\mu - w)} = \frac{1}{\mu}\left(\frac{1}{w} + \frac{1}{\mu - w}\right)$ yields the exact positive-radius solution for all $w_0 > 0$:

$$
\begin{aligned}
\ln\!\left|\frac{w}{\mu - w}\right| - \ln\!\left|\frac{w_0}{\mu - w_0}\right| &= 2\mu t, \\
w(t) = \frac{\mu}{1 + \left(\dfrac{\mu}{w_0} - 1\right)e^{-2\mu t}}, &\qquad r(t) = \sqrt{w(t)}.
\end{aligned}
$$

Keep the positive square root for radius $r(t)$. The full Cartesian trajectory is $\bigl(x(t), y(t)\bigr) = r(t)\bigl(\cos(\theta_0 + \omega t),\, \sin(\theta_0 + \omega t)\bigr)$. When the initial state sits exactly at the origin ($w_0 = 0$), use the separate constant equilibrium solution $(0, 0)$ rather than substituting $w_0 = 0$ into a formula containing $\mu/w_0$.

## Worked orbit and a distinct rehearsal

**Worked case ($\mu = 1$, $\omega = 3$, $(x_0, y_0) = (1/2, 0)$).** Here $w_0 = 1/4$, the attracting radius is $r_* = 1$, the period is $T = \frac{2\pi}{3} \approx 2.09440$, and the radial linearization exponent is $-2\mu = -2$. Substituting into the exact squared-radius formula gives

$$
w(t) = \frac{1}{1 + 3e^{-2t}},
\qquad
\text{at } t = \frac{\ln 3}{2}:\quad w = \frac{1}{1 + 3(1/3)} = \frac{1}{2},
\qquad
r = \frac{1}{\sqrt{2}} \approx 0.707107.
$$

At $t = (\ln 3)/2$, the trajectory has reached radius $1/\sqrt{2}$ (still approaching the limit cycle asymptotically, not yet on $r = 1$), while its angular coordinate has advanced to $\theta(t) = 3t$.

**Distinct rehearsal ($\mu = 4$, $\omega = 2$, $r_0 = 1$).** Here $w_0 = 1$, giving $r_* = \sqrt{4} = 2$, period $T = \frac{2\pi}{2} = \pi$, and radial decay exponent $-2\mu = -8$:

$$
w(t) = \frac{4}{1 + 3e^{-8t}},
\qquad
\text{at } t = \frac{\ln 3}{8}:\quad w = \frac{4}{1 + 3(1/3)} = 2,
\qquad
r = \sqrt{2}.
$$

Do not copy the worked case's radius, period, or radial time constant after changing parameters.

## The nonhyperbolic boundary

At $\mu = 0$, the Jacobian at the origin is $J(0, 0) = \begin{bmatrix}0 & -\omega \\ \omega & 0\end{bmatrix}$, whose purely imaginary eigenvalues $\lambda = \pm i\omega$ make the origin **nonhyperbolic**. Linearization predicts closed circles around a center and therefore cannot distinguish stability, instability, or neutral orbits. Retaining the cubic nonlinearity $r' = -r^3$ resolves the question exactly by separation of variables:

$$
\begin{aligned}
\int_{r_0}^{r} \frac{du}{u^3} &= -\int_0^t ds \implies -\frac{1}{2r^2} + \frac{1}{2r_0^2} = -t, \\
r(t) &= \frac{r_0}{\sqrt{1 + 2r_0^2 t}} \qquad (r_0 > 0,\ t \ge 0).
\end{aligned}
$$

As $t \to \infty$, $r(t) \sim (2t)^{-1/2} \to 0$ algebraically—much more slowly than any exponential—proving that the origin is asymptotically stable despite its linear center. For $r_0 = 1$, $r(1) = \frac{1}{\sqrt{3}}$. This provides a sharp example of why zero-real-part linearizations must be marked inconclusive until nonlinear terms are analyzed.

A **Lyapunov function** confirms the same conclusion globally without integrating the equation explicitly. Define the radially unbounded positive-definite scalar function $V(x, y) = \frac{1}{2}(x^2 + y^2) = \frac{1}{2}r^2$; its orbital derivative along trajectories is

$$
\dot{V} = x x' + y y' = \mu r^2 - r^4 = r^2(\mu - r^2).
$$

For $\mu = 0$, $\dot{V} = -r^4 < 0$ at every nonzero point, proving global asymptotic stability of the origin for this smooth system. For $\mu < 0$, $\dot{V} = \mu r^2 - r^4 < 0$ everywhere away from $(0, 0)$ as well. For $\mu > 0$, however, $\dot{V}$ is positive inside $0 < r < \sqrt{\mu}$ and changes sign across the limit cycle $r = \sqrt{\mu}$, so $V$ cannot establish global attraction to the origin.

## Verification study

Implement the Cartesian system and the scalar squared-radius equation independently. Compare their radii $r(t) = \sqrt{x(t)^2 + y(t)^2}$ at common timestamps against the exact closed-form solution, and verify convergence under step halving. Test initial conditions both inside ($0 < r_0 < r_*$) and outside ($r_0 > r_*$) the attracting circle, as well as the exact origin $(0, 0)$. At $\mu = 0$, check numerical trajectories against the algebraic law $r_0/\sqrt{1 + 2r_0^2 t}$ rather than fitting an exponential tail. To measure the period numerically, detect directed Poincaré-section crossings (such as $y = 0$ with $y' > 0$) and interpolate the crossing time; simply counting grid samples near an axis can miss or double-count crossings.

Always report radial error separately from angular phase error: a phase-plane plot that looks visually circular can conceal steadily drifting phase error. Clearly distinguish claims about a single trajectory, an invariant set, local linearization, and global Lyapunov attraction. The [MIT OCW 18.03SC Fall 2011 Unit IV limit-cycle session](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/unit-iv-first-order-systems/limitations-of-the-linear-limit-cycles-and-chaos/) is a link-only scope comparator; no source problem or instructional asset is copied. This original AI-assisted treatment does not develop chaos, general bifurcation theory or a general limit-cycle existence theorem. It remains partial and unreviewed.
