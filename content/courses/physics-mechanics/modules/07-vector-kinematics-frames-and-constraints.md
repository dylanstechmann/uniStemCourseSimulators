# Vector kinematics, frames and constraints

## Learning objectives

1. Differentiate a stated position vector and distinguish speed from velocity.
2. Calculate a constrained projectile event using a consistent reference frame.
3. Check domains, units and the information available from sampled position data.

## A position needs a reference

Position is a vector $\vec{r}(t)$ measured relative to a specified origin $O$ and orthogonal axes $(\hat{\imath}, \hat{\jmath})$. A coordinate without that reference cannot describe a displacement between two objects. Fix an inertial frame for the following teaching examples, with $x$ horizontal and $y$ upward, time $t$ in seconds ($\mathrm{s}$), and coordinates in metres ($\mathrm{m}$). Consider the synthetic planar trajectory

$$
\vec{r}(t) = x(t)\,\hat{\imath} + y(t)\,\hat{\jmath} = \bigl(1 + 2t + t^2\bigr)\,\hat{\imath} + \left(3 - t + \frac{1}{2} t^2\right)\hat{\jmath}\;\mathrm{m},
$$

which specifies both coordinates as explicit functions of time rather than merely the geometric curve in the $xy$-plane.

Velocity $\vec{v}(t) = d\vec{r}/dt$ and acceleration $\vec{a}(t) = d\vec{v}/dt$ follow by differentiating each Cartesian component with respect to $t$:

$$
\begin{aligned}
\vec{v}(t) &= \frac{dx}{dt}\,\hat{\imath} + \frac{dy}{dt}\,\hat{\jmath} = (2 + 2t)\,\hat{\imath} + (-1 + t)\,\hat{\jmath}\;\mathrm{m/s}, \\
\vec{a}(t) &= \frac{dv_x}{dt}\,\hat{\imath} + \frac{dv_y}{dt}\,\hat{\jmath} = 2\,\hat{\imath} + 1\,\hat{\jmath}\;\mathrm{m/s^2}.
\end{aligned}
$$

Evaluating at $t = 2\,\mathrm{s}$ gives $\vec{r}(2) = (9, 3)\,\mathrm{m}$ and $\vec{v}(2) = (6, 1)\,\mathrm{m/s}$. **Speed** is the Euclidean norm of the velocity vector,

$$
v(2) = \|\vec{v}(2)\| = \sqrt{v_x(2)^2 + v_y(2)^2} = \sqrt{6^2 + 1^2}\,\mathrm{m/s} = \sqrt{37}\,\mathrm{m/s} \approx 6.082763\,\mathrm{m/s},
$$

which is neither the $x$-component ($6\,\mathrm{m/s}$) nor the sum of component values ($7\,\mathrm{m/s}$).

Over the interval $[0, 2\,\mathrm{s}]$, the initial position is $\vec{r}(0) = (1, 3)\,\mathrm{m}$, so the displacement and average velocity vector are

$$
\begin{aligned}
\Delta\vec{r} &= \vec{r}(2) - \vec{r}(0) = (9 - 1,\; 3 - 3)\,\mathrm{m} = (8, 0)\,\mathrm{m}, \\
\vec{v}_{\mathrm{avg}} &= \frac{\Delta\vec{r}}{\Delta t} = \frac{(8, 0)\,\mathrm{m}}{2\,\mathrm{s}} = (4, 0)\,\mathrm{m/s},
\end{aligned}
$$

distinct from the instantaneous velocity $(6, 1)\,\mathrm{m/s}$ at the endpoint. The path distance traveled is the arc-length integral $s = \int_{t_1}^{t_2} \|\vec{v}(t)\|\,dt \ge \|\Delta\vec{r}\|$, which requires integrating speed rather than taking a coordinate difference. Dividing an endpoint coordinate $\vec{r}(2) = (9, 3)\,\mathrm{m}$ by $\Delta t = 2\,\mathrm{s}$ confuses position with displacement whenever $\vec{r}(0) \neq \vec{0}$.

## Acceleration is a vector change

Because speed satisfies $v^2 = \vec{v}\cdot\vec{v}$, differentiating with respect to time decomposes how acceleration changes speed versus direction:

$$
\frac{d}{dt}\!\left(v^2\right) = 2v\frac{dv}{dt} = 2\vec{v}\cdot\vec{a} \implies \frac{dv}{dt} = \frac{\vec{v}\cdot\vec{a}}{v} = a_\parallel, \qquad \vec{a} = a_\parallel\,\hat{T} + a_\perp\,\hat{N},
$$

where $\hat{T} = \vec{v}/v$ is the unit tangent and $\hat{N}$ is the unit normal perpendicular to $\vec{v}$. A positive $a_x$ increases $v_x$ algebraically, but it does not automatically increase speed if $\vec{v}$ initially points differently ($\vec{v}\cdot\vec{a}$ may still be negative). The perpendicular component $a_\perp$ changes the direction of $\vec{v}$ without changing speed $v$; uniform circular motion therefore requires nonzero acceleration ($a_\perp = v^2/r$) even while $dv/dt = 0$.

The synthetic polynomial trajectory $\vec{r}(t)$ is purely a kinematic specification. It does not identify a unique set of forces, particle mass, or physical mechanism producing it. Newton's second law $\sum \vec{F} = m\vec{a}$ connects acceleration to net force once the system boundary and mass are supplied. Inferring a particular contact force from acceleration alone requires more information than a trajectory contains.

## A projectile event rather than any time

For a separate point-particle model, stipulate launch height $y_0 = 1.0\,\mathrm{m}$, horizontal launch velocity $v_{x0} = 2.0\,\mathrm{m/s}$, and upward launch velocity $v_{y0} = 3.0\,\mathrm{m/s}$ under constant downward acceleration $g = 9.81\,\mathrm{m/s^2}$, with drag and all other forces neglected for $t \ge 0$. Placing the horizontal origin at launch ($x_0 = 0$), integrating $\vec{a} = -g\,\hat{\jmath}$ gives

$$
\begin{aligned}
x(t) &= v_{x0}\,t = 2.0\,t, \\
y(t) &= y_0 + v_{y0}\,t - \frac{1}{2} g t^2 = 1.0 + 3.0\,t - 4.905\,t^2.
\end{aligned}
$$

Landing on the horizontal plane $y = 0$ defines an **event equation** $y(t_{\mathrm{land}}) = 0$ on the post-launch domain $t > 0$. Applying the quadratic formula yields

$$
\begin{aligned}
t_{\mathrm{land}} &= \frac{v_{y0} + \sqrt{v_{y0}^2 + 2 g y_0}}{g} = \frac{3.0 + \sqrt{3.0^2 + 2(9.81)(1.0)}}{9.81}\,\mathrm{s} = \frac{3.0 + \sqrt{28.62}}{9.81}\,\mathrm{s} \approx 0.851148\,\mathrm{s}, \\
x(t_{\mathrm{land}}) &= v_{x0}\,t_{\mathrm{land}} = (2.0\,\mathrm{m/s})(0.851148\,\mathrm{s}) \approx 1.702297\,\mathrm{m}.
\end{aligned}
$$

The other algebraic root, $t_- = (3.0 - \sqrt{28.62})/9.81 \approx -0.239527\,\mathrm{s}$, is negative and lies outside the declared post-launch interval $t \ge 0$; reject it rather than averaging the two roots. At the apex, only the vertical velocity vanishes ($v_y(t_{\mathrm{top}}) = v_{y0} - g t_{\mathrm{top}} = 0$):

$$
t_{\mathrm{top}} = \frac{v_{y0}}{g} = \frac{3.0\,\mathrm{m/s}}{9.81\,\mathrm{m/s^2}} \approx 0.305810\,\mathrm{s}, \qquad \vec{v}(t_{\mathrm{top}}) = (2.0,\; 0)\,\mathrm{m/s}, \qquad \|\vec{v}(t_{\mathrm{top}})\| = 2.0\,\mathrm{m/s} > 0.
$$

Horizontal velocity remains $2.0\,\mathrm{m/s}$; the particle is not at rest merely because its vertical velocity vanishes.

The landing surface, reference frame, and force assumptions are integral parts of the model. A different final height $y_f \neq 0$ changes the event equation; drag, launch uncertainty, or a moving surface can alter the result. The example supplies no launch apparatus, projectile-use procedure, or actual trajectory measurement. Its point-particle equations define mathematical scope rather than operational advice.

## Relative motion needs frame discipline

Consider a second inertial frame $S'$ sharing parallel axes with $S$ and moving at constant velocity $\vec{V} = (1.0, 0)\,\mathrm{m/s}$ relative to $S$. Under this Galilean transformation, position, velocity, and acceleration transform as

$$
\begin{aligned}
\vec{r}'(t) &= \vec{r}(t) - \vec{V}\,t, \\
\vec{v}'(t) &= \vec{v}(t) - \vec{V}, \\
\vec{a}'(t) &= \frac{d\vec{v}'}{dt} = \vec{a}(t) - \underbrace{\frac{d\vec{V}}{dt}}_{=\,\vec{0}} = \vec{a}(t).
\end{aligned}
$$

During the projectile interval, the particle's horizontal velocity in $S'$ is $v_x' = 2.0 - 1.0 = 1.0\,\mathrm{m/s}$, while vertical velocity $v_y'(t) = v_y(t)$ and acceleration $\vec{a}' = -g\,\hat{\jmath}$ are unchanged. Positions and velocities depend on the inertial frame; acceleration is invariant under constant-velocity frame shifts.

An accelerating observer ($d\vec{V}/dt \neq \vec{0}$ or a rotating frame) requires additional non-inertial accounting before applying Newton's standard inertial-frame law. Tracking a curve inside a moving camera image does not establish that the image frame is inertial. A constant coordinate offset shifts $\vec{r}$ without changing $\vec{v}$ or $\vec{a}$, whereas time-dependent frame motion alters measured velocity and possibly acceleration. Calibration and frame motion are separate issues, revisited in the measurement lesson.

## Samples and derivatives

An exact position function $\vec{r}(t)$ can be differentiated analytically. Discrete sampled positions $(t_k, x_k)$ with uniform spacing $h = \Delta t$ instead require numerical finite-difference estimates such as the symmetric central difference:

$$
v_x(t_k) \approx \frac{x(t_k + h) - x(t_k - h)}{2h}, \qquad a_x(t_k) \approx \frac{x(t_k + h) - 2 x(t_k) + x(t_k - h)}{h^2}.
$$

Truncating Taylor expansions of $x(t_k \pm h)$ shows that truncation error scales as $O(h^2)$, while additive position noise $\delta x$ amplifies into velocity error of order $\delta x / h$ and acceleration error of order $\delta x / h^2$. More displayed decimal places do not establish more accurate timing or a valid physical model.

For the supplied quadratic $x(t) = 1 + 2t + t^2$, the third and higher derivatives vanish identically, so symmetric samples about $t_k$ give

$$
\frac{x(t_k + h) - x(t_k - h)}{2h} = \frac{\bigl[1 + 2(t_k+h) + (t_k+h)^2\bigr] - \bigl[1 + 2(t_k-h) + (t_k-h)^2\bigr]}{2h} = 2 + 2 t_k = v_x(t_k),
$$

exact in exact arithmetic. That exactness is specific to polynomial degree $\le 2$ and uniform symmetric spacing, not a universal guarantee. Irregular time spacing requires weighted finite-difference formulas rather than treating adjacent sample indices as equal time intervals. Always carry units through every finite difference.

## Worked example

**Problem.** Summarize the evaluations for (a) the synthetic polynomial path $\vec{r}(t) = (1 + 2t + t^2,\; 3 - t + \tfrac{1}{2}t^2)\,\mathrm{m}$ at $t = 2\,\mathrm{s}$ and on $[0, 2\,\mathrm{s}]$, and (b) the separate projectile launched from $y_0 = 1.0\,\mathrm{m}$ with $\vec{v}_0 = (2.0, 3.0)\,\mathrm{m/s}$, including its apex and its horizontal velocity seen by an observer moving at $\vec{V} = (1.0, 0)\,\mathrm{m/s}$.

**Step 1 (polynomial derivatives and norm).** Differentiating componentwise before substituting $t = 2\,\mathrm{s}$ gives $\vec{v}(2) = (6, 1)\,\mathrm{m/s}$ and $\vec{a}(2) = (2, 1)\,\mathrm{m/s^2}$. The speed is $\|\vec{v}(2)\| = \sqrt{6^2 + 1^2} = \sqrt{37} \approx 6.082763\,\mathrm{m/s}$, compared with the average velocity $\Delta\vec{r}/\Delta t = (8, 0)/2 = (4, 0)\,\mathrm{m/s}$ over $[0, 2\,\mathrm{s}]$.

**Step 2 (projectile landing event and apex).** Imposing $y(t) = 1.0 + 3.0t - 4.905t^2 = 0$ and retaining the positive root yields $t_{\mathrm{land}} \approx 0.851148\,\mathrm{s}$ and horizontal range $x(t_{\mathrm{land}}) = 2.0\,t_{\mathrm{land}} \approx 1.702297\,\mathrm{m}$. Setting $v_y = 0$ alone gives the apex time $t_{\mathrm{top}} = 3.0/9.81 \approx 0.305810\,\mathrm{s}$, where $\vec{v} = (2.0, 0)\,\mathrm{m/s}$ remains nonzero.

**Step 3 (frame shift).** Subtracting the constant observer velocity $\vec{V} = (1.0, 0)\,\mathrm{m/s}$ gives $v_x' = 2.0 - 1.0 = 1.0\,\mathrm{m/s}$, leaving $v_y'(t)$ and $\vec{a}' = (0, -9.81)\,\mathrm{m/s^2}$ invariant.

## Common mistakes

Do not confuse position $\vec{r}$, displacement $\Delta\vec{r}$, and traveled distance $\int \|\vec{v}\|\,dt$. Do not add velocity components to compute speed, or assume an apex ($v_y = 0$) means zero vector velocity. Reject algebraic event roots outside the declared domain ($t < 0$) and distinguish a constant coordinate offset from time-dependent frame motion.

## Limits of this lesson

All paths, initial conditions and observations are synthetic. Constant gravity, no drag and inertial axes are declared simplifications, not a validated model of a real device or organism. No experimental or apparatus procedure is supplied. Original instruction has substantial AI assistance. The package remains partial, unreviewed and formative-only.
