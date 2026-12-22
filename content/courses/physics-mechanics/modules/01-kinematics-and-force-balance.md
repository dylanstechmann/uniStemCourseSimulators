# Kinematics and force balance

## Learning objectives

By the end of this reading, you should be able to:

1. Apply Newton's second law to a defined system and calculate acceleration from its net force and mass.
2. Draw a force balance with stated axes and resolve gravity and support forces on a frictionless incline.

## Describe motion before explaining it

Kinematics describes how position changes with time without yet specifying what causes the motion. Choose a reference frame and a positive direction, then represent one-dimensional position by $x(t)$. Over an interval $[t_1, t_2]$ with $\Delta t = t_2 - t_1 > 0$, displacement, average velocity, instantaneous velocity, and instantaneous acceleration are defined by

$$
\begin{aligned}
\Delta x &= x(t_2) - x(t_1), \qquad \bar{v} = \frac{\Delta x}{\Delta t} = \frac{x(t_2) - x(t_1)}{t_2 - t_1}, \\
v(t) &= \lim_{\Delta t \to 0} \frac{x(t + \Delta t) - x(t)}{\Delta t} = \frac{dx}{dt}, \\
a(t) &= \lim_{\Delta t \to 0} \frac{v(t + \Delta t) - v(t)}{\Delta t} = \frac{dv}{dt} = \frac{d^2 x}{dt^2}.
\end{aligned}
$$

Their SI units are metres ($\mathrm{m}$), metres per second ($\mathrm{m/s}$), and metres per second squared ($\mathrm{m/s^2}$). When acceleration $a$ is constant over $[t_0, t]$ with $t_0 = 0$, integrating $dv/dt = a$ and $dx/dt = v(t)$ successively yields the constant-acceleration kinematic relations and the time-eliminated identity:

$$
\begin{aligned}
v(t) &= v_0 + a t, \\
x(t) &= x_0 + v_0 t + \frac{1}{2} a t^2, \\
v^2 &= v_0^2 + 2 a (x - x_0).
\end{aligned}
$$

Velocity carries a sign or direction; speed $|v|$ is its magnitude. A negative velocity means motion opposite the chosen positive direction, not a negative speed. Acceleration also has a direction: because

$$
\frac{d}{dt}\!\left(\frac{1}{2} v^2\right) = v \frac{dv}{dt} = v a,
$$

speed increases when $v$ and $a$ share the same sign ($v a > 0$) and decreases when they have opposite signs ($v a < 0$). An object can move in the positive direction while accelerating in the negative direction, in which case its speed is decreasing at that instant. The velocity of an object is not itself a force, and a force is not required to keep an object moving at constant velocity.

In an experiment, position measurements $(t_i, x_i)$ are finite and may be noisy. A finite difference estimates average velocity over an interval, and repeating the difference on velocity estimates acceleration:

$$
\bar{v}_{i,i+1} = \frac{x_{i+1} - x_i}{t_{i+1} - t_i}, \qquad \bar{a}_i \approx \frac{\bar{v}_{i,i+1} - \bar{v}_{i-1,i}}{\tfrac{1}{2}(t_{i+1} - t_{i-1})}.
$$

Smaller intervals do not automatically guarantee a better estimate when measurement noise $\delta x$ is present, because velocity noise scales as $\delta x / \Delta t$ and acceleration noise scales as $\delta x / (\Delta t)^2$. The later vector-kinematics lesson treats multiple coordinates and changing frames; here the goal is to keep the description of motion separate from the force model.

## Define the body and draw its forces

Newton's second law applies to a specified system. Start by naming the body whose motion you want to predict: a cart, a block, or an instrument package. Sketch only forces exerted **on** that body by other bodies or fields. Gravity acts downward near Earth's surface with weight $\vec{W} = m\vec{g}$ of magnitude $mg$. A surface in contact can exert a normal force $\vec{N}$ perpendicular to itself. A rope can exert tension $\vec{T}$ along its length. Friction or an applied force appears only when the stated physical contacts or interactions provide it.

Do not draw the net force as an additional arrow beside its component forces; the net force is their vector sum $\sum \vec{F}_{\mathrm{ext}}$. Do not place the equal-and-opposite partner force on the same free-body diagram. By Newton's third law, if body $A$ exerts force $\vec{F}_{B \leftarrow A}$ on body $B$, then body $B$ simultaneously exerts

$$
\vec{F}_{A \leftarrow B} = -\vec{F}_{B \leftarrow A}
$$

on body $A$. For example, the floor's normal force on a cart and the cart's normal force on the floor act on different bodies. They form a third-law pair, but only the first belongs on the cart's diagram.

Choose axes before writing equations. Positive directions are conventions, so state them and keep the signs consistent. On a horizontal track, horizontal and vertical axes may be simplest. On an incline, axes parallel and perpendicular to the surface usually make the contact constraint easier to express. A force arrow can then be resolved into components along those axes.

## Newton's second law is a vector balance

For a body of constant mass $m$ in an inertial reference frame,

$$
\sum \vec{F}_{\mathrm{external}} = m\vec{a} = m\frac{d^2\vec{r}}{dt^2}.
$$

Projecting onto orthogonal Cartesian unit vectors $(\hat{\imath}, \hat{\jmath}, \hat{k})$ yields independent scalar component equations:

$$
\sum F_x = m a_x, \qquad \sum F_y = m a_y, \qquad \sum F_z = m a_z.
$$

Every force component in a direction contributes to that direction's net force. A zero acceleration means the net force in that direction is zero; it does **not** mean that no forces act. A body at rest can have weight balanced by a support force, and a body moving at constant speed in a straight line can have the same balanced forces.

For the preserved cart question, the system has mass $m = 3\,\mathrm{kg}$ and net horizontal force $\sum F_x = 12\,\mathrm{N}$. Along the horizontal axis,

$$
\sum F_x = m a_x \implies 12\,\mathrm{N} = (3\,\mathrm{kg})\,a_x \implies a_x = \frac{12\,\mathrm{N}}{3\,\mathrm{kg}} = 4\,\mathrm{m/s^2}.
$$

The net force is the given sum of all horizontal external forces. The cart's current velocity is unnecessary for this calculation: the force determines its acceleration, not its velocity by itself. The units check because $1\,\mathrm{N} = 1\,\mathrm{kg\cdot m/s^2}$, so $\mathrm{N}/\mathrm{kg} = \mathrm{m/s^2}$.

## Work an incline with axes along the surface

Consider the preserved $m = 10\,\mathrm{kg}$ block sliding without friction down a $\theta = 30^\circ$ incline. Choose positive $\hat{x}$ down the plane and positive $\hat{y}$ perpendicular outward from the surface. Gravity $m\vec{g}$ points vertically downward, forming angle $\theta$ with the inward normal $-\hat{y}$, so resolving $\vec{W} = m\vec{g}$ into incline-aligned components gives

$$
\vec{W} = (mg\sin\theta)\,\hat{x} - (mg\cos\theta)\,\hat{y}, \qquad \vec{N} = N\,\hat{y}.
$$

No friction force belongs in this model because the prompt explicitly says the block slides without friction. In the perpendicular direction the block maintains contact with the rigid plane without accelerating away from or into it ($a_y = 0$), so Newton's second law in components reads

$$
\begin{aligned}
\sum F_y &= N - mg\cos\theta = m a_y = 0 \implies N = mg\cos\theta, \\
\sum F_x &= mg\sin\theta = m a_x \implies a_x = g\sin\theta.
\end{aligned}
$$

With $g = 9.81\,\mathrm{m/s^2}$ and $\theta = 30^\circ$,

$$
\begin{aligned}
a_x &= (9.81\,\mathrm{m/s^2})\sin 30^\circ = (9.81\,\mathrm{m/s^2})(0.5) = 4.905\,\mathrm{m/s^2}, \\
N &= (10\,\mathrm{kg})(9.81\,\mathrm{m/s^2})\cos 30^\circ \approx 84.96\,\mathrm{N}.
\end{aligned}
$$

The block's mass cancels from $a_x = g\sin\theta$ because both its gravitational weight component $mg\sin\theta$ and its inertial mass $m$ are proportional to $m$ in this ideal model. The normal force is $N \approx 84.96\,\mathrm{N}$, not the full weight $mg = 98.1\,\mathrm{N}$. The normal force is a contact force determined by the perpendicular equilibrium constraint, not a universal synonym for weight.

The acceleration result depends on the stated assumptions: a fixed straight plane, no friction, a constant gravitational field, and a block treated as a point mass for translation. Add friction, a rope, or rolling and the force balance changes. A surface that loses contact also cannot supply a negative normal force ($N \ge 0$ for unilateral contact); obtaining $N < 0$ is a sign that the assumed contact model must be reconsidered.

## A vertical force balance uses the same law

For a synthetic $m = 0.20\,\mathrm{kg}$ instrument package accelerating upward at $a_y = +2\,\mathrm{m/s^2}$, choose upward as the positive $y$ direction. Tension $\vec{T} = +T\,\hat{\jmath}$ points upward and weight $\vec{W} = -mg\,\hat{\jmath}$ points downward, giving

$$
\begin{aligned}
\sum F_y &= T - mg = m a_y, \\
T &= m(g + a_y) = (0.20\,\mathrm{kg})\bigl(9.81\,\mathrm{m/s^2} + 2\,\mathrm{m/s^2}\bigr) = 2.362\,\mathrm{N} \approx 2.36\,\mathrm{N}.
\end{aligned}
$$

Since the package accelerates upward ($a_y > 0$), tension must exceed its weight $mg = 1.962\,\mathrm{N}$ by the net force $m a_y = 0.40\,\mathrm{N}$. Limiting cases verify the sign structure:
- If $a_y = 0$ (rest or constant vertical velocity), $T = mg$.
- If $-g < a_y < 0$ (downward acceleration slower than free fall), $0 < T < mg$.
- If $a_y = -g$ (free fall), $T = 0$; a flexible rope cannot push ($T \ge 0$), so $a_y < -g$ requires another downward interaction.

These examples use the same procedure: define the body, state axes, list external forces, project onto each axis, and solve Newton's law. Kinematics supplies or describes acceleration; dynamics relates it to the net force. This separation helps catch errors such as using $F = ma$ with one force when several forces act or treating a constant velocity as proof that the body is force-free.

## Checks and boundaries

- Check that the system boundary identifies which body's forces belong in the balance.
- Resolve a weight vector into components; do not rotate gravity itself to align it with the incline.
- Check signs against the stated positive direction before interpreting a negative acceleration.
- Check units: force divided by mass has units $\mathrm{N}/\mathrm{kg} = \mathrm{m/s^2}$.
- In the frictionless-incline model, the horizontal limit $\theta \to 0$ gives $a_x = g\sin 0 = 0$ and $N = mg\cos 0 = mg$, while the vertical drop limit $\theta \to 90^\circ$ gives $a_x = g$ and $N = 0$.
- Distinguish the acceleration predicted by the model from measured motion; measurement noise and unmodeled forces can create differences.

This introduction does not cover full three-dimensional constraints, variable-mass systems, non-inertial frames, detailed friction laws, or tissue constitutive response. Later lessons develop vector kinematics and frames, contact and friction, and impact forces. An average force or a simple point-mass prediction alone does not establish a tissue injury threshold.

## Further study

These link-only OpenStax University Physics Volume 1 sections provide more detail on [average and instantaneous acceleration](https://openstax.org/books/university-physics-volume-1/pages/3-3-average-and-instantaneous-acceleration), [Newton's second law](https://openstax.org/books/university-physics-volume-1/pages/5-3-newtons-second-law), and [drawing free-body diagrams](https://openstax.org/books/university-physics-volume-1/pages/5-7-drawing-free-body-diagrams). This lesson uses original wording and calculations; no source prose, examples, problems, figures, or datasets are reproduced.
