# Work, energy, and power

## Learning objectives

By the end of this reading, you should be able to:

1. Calculate translational kinetic energy and relate net work to its change.
2. Compare gravitational potential energy with final kinetic energy and interpret the difference within a stated model.
3. Calculate power as a rate of energy transfer and check its units.

## Work measures energy transfer by a force

A force does work when its point of application moves. For a constant force $\vec{F}$ acting over a straight displacement $\Delta\vec{r}$ making angle $\phi$ with $\vec{F}$, and more generally for a position-dependent force $\vec{F}(\vec{r})$ along an oriented curve $\mathcal{C}$ from $\vec{r}_i$ to $\vec{r}_f$,

$$
\begin{aligned}
W_{\mathrm{const}} &= \vec{F}\cdot\Delta\vec{r} = F\,\Delta r\cos\phi, \\
W &= \int_{\mathcal{C}} \vec{F}(\vec{r})\cdot d\vec{r} = \int_{t_i}^{t_f} \vec{F}\!\left(\vec{r}(t)\right)\cdot \vec{v}(t)\,dt.
\end{aligned}
$$

Work is positive when the force component points along the displacement ($\cos\phi > 0$), negative when it points against it ($\cos\phi < 0$), and zero when the force is perpendicular to the displacement ($\phi = 90^\circ$). Work is measured in joules: $1\,\mathrm{J} = 1\,\mathrm{N\cdot m} = 1\,\mathrm{kg\cdot m^2/s^2}$. Later lessons use the line integral $W = \int_{\mathcal{C}} \vec{F}\cdot d\vec{r}$ with more involved system boundaries and variable force histories.

The dot product matters. A $10\,\mathrm{N}$ force directed along a $2\,\mathrm{m}$ displacement ($\phi = 0^\circ$) does $W = (10\,\mathrm{N})(2\,\mathrm{m})\cos 0^\circ = 20\,\mathrm{J}$ of work. If that force is perpendicular to the displacement ($\phi = 90^\circ$), it does zero work over that interval even though the force is nonzero. A force can also do negative work: kinetic friction acting opposite a sliding object's motion ($\phi = 180^\circ$) removes mechanical energy from that object's translational motion.

## Kinetic energy and the work–energy theorem

For a point mass $m$ moving at speed $v = \|\vec{v}\|$ in a declared inertial reference frame, translational kinetic energy is

$$
K = \frac{1}{2} m v^2 = \frac{1}{2} m\,(\vec{v}\cdot\vec{v}).
$$

Kinetic energy is a scalar and is nonnegative in this model. It depends on speed, not the direction of travel, and on the chosen reference frame. Doubling speed multiplies $K$ by four; doubling mass at fixed speed doubles $K$. The SI unit is a joule because $\mathrm{kg\cdot m^2/s^2} = \mathrm{N\cdot m} = \mathrm{J}$.

Substituting Newton's second law $\vec{F}_{\mathrm{net}} = m\,d\vec{v}/dt$ into the line integral of net force derives the **work–energy theorem** directly:

$$
\begin{aligned}
W_{\mathrm{net}} &= \int_{\vec{r}_i}^{\vec{r}_f} \vec{F}_{\mathrm{net}}\cdot d\vec{r} = \int_{t_i}^{t_f} m\frac{d\vec{v}}{dt}\cdot\vec{v}\,dt \\
&= \int_{t_i}^{t_f} \frac{d}{dt}\!\left(\frac{1}{2} m\,\vec{v}\cdot\vec{v}\right) dt = \frac{1}{2} m v_f^2 - \frac{1}{2} m v_i^2 = K_f - K_i = \Delta K.
\end{aligned}
$$

If the net work is positive ($W_{\mathrm{net}} > 0$), the final kinetic energy is larger; if it is negative ($W_{\mathrm{net}} < 0$), the final kinetic energy is smaller. A work calculation and a force-balance calculation describe the same dynamical change from different angles. The work method is especially convenient when initial and final states are known and the intermediate timing is not, though it does not by itself reveal how speed changed at every instant.

For the preserved check, a $m = 2\,\mathrm{kg}$ object moves at $v = 3\,\mathrm{m/s}$. Its translational kinetic energy is

$$
K = \frac{1}{2}(2\,\mathrm{kg})(3\,\mathrm{m/s})^2 = 9\,\mathrm{J}.
$$

The direction of motion does not change this value, although the reference frame used to specify the $3\,\mathrm{m/s}$ speed must be understood. This calculation gives energy associated with translation only. A rotating or vibrating body can also carry other forms of kinetic energy that are outside this one-particle calculation.

## Conservative forces and potential energy

Some forces allow energy to be stored reversibly in an interaction. A force $\vec{F}_c(\vec{r})$ is **conservative** when its work between two endpoints $\vec{r}_i$ and $\vec{r}_f$ depends only on those endpoints and not on the path between them, or equivalently when its work around every closed loop vanishes ($\oint \vec{F}_c\cdot d\vec{r} = 0$). Such a force admits a potential-energy function $U(\vec{r})$ satisfying

$$
\Delta U = U(\vec{r}_f) - U(\vec{r}_i) = -W_c = -\int_{\vec{r}_i}^{\vec{r}_f} \vec{F}_c\cdot d\vec{r}, \qquad \vec{F}_c = -\nabla U.
$$

In one dimension, $F_c(x) = -dU/dx$. Near Earth's surface with upward $y$ positive ($F_g = -mg$), and for an ideal linear Hookean spring displaced by $x$ from its relaxed length ($F_s = -kx$), integrating $-F_c$ gives

$$
\begin{aligned}
\Delta U_g &= -\int_{y_i}^{y_f} (-mg)\,dy = mg(y_f - y_i) = mg\,\Delta y, \\
U_s(x) &= -\int_{0}^{x} (-k\xi)\,d\xi = \frac{1}{2} k x^2.
\end{aligned}
$$

The chosen zero level for potential energy is an arbitrary reference constant; measurable energy differences $\Delta U$ and forces $-\nabla U$ do not depend on adding the same constant to every value. Splitting net work into conservative and non-conservative contributions, $W_{\mathrm{net}} = W_c + W_{\mathrm{nc}} = -\Delta U + W_{\mathrm{nc}} = \Delta K$, yields the general mechanical-energy balance:

$$
\Delta E_{\mathrm{mech}} = \Delta(K + U) = W_{\mathrm{nc}}.
$$

When only conservative forces exchange energy within an isolated mechanical system ($W_{\mathrm{nc}} = 0$), kinetic and potential energy trade while $E_{\mathrm{mech}} = K + U$ stays constant. This is not the only way energy can be transferred, and the system boundary must be stated before deciding which forces or energy stores are internal.

Compressing a synthetic linear spring of stiffness $k = 200\,\mathrm{N/m}$ by $x = 0.05\,\mathrm{m}$ stores

$$
U_s(0.05\,\mathrm{m}) = \frac{1}{2}(200\,\mathrm{N/m})(0.05\,\mathrm{m})^2 = 0.25\,\mathrm{J}.
$$

Because $U_s \propto x^2$, doubling the compression to $x = 0.10\,\mathrm{m}$ stores $U_s(0.10\,\mathrm{m}) = \frac{1}{2}(200\,\mathrm{N/m})(0.10\,\mathrm{m})^2 = 1.0\,\mathrm{J}$, four times as much, in this ideal linear-spring model. The spring's restoring force does negative work ($W_s = -0.25\,\mathrm{J}$) while it is being compressed by an external hand; the spring potential energy increases by $+0.25\,\mathrm{J}$ if losses are neglected.

## Interpreting mechanical energy that is not retained

The second preserved item describes a $m = 2.0\,\mathrm{kg}$ object dropped from rest ($v_i = 0$) at height $h = 5.0\,\mathrm{m}$, hitting the floor at $v_f = 8.0\,\mathrm{m/s}$. Taking the floor ($y = 0$) as the zero of gravitational potential energy with $g = 9.81\,\mathrm{m/s^2}$,

$$
\begin{aligned}
U_{g,i} &= m g h = (2.0\,\mathrm{kg})(9.81\,\mathrm{m/s^2})(5.0\,\mathrm{m}) = 98.1\,\mathrm{J}, \\
K_f &= \frac{1}{2} m v_f^2 = \frac{1}{2}(2.0\,\mathrm{kg})(8.0\,\mathrm{m/s})^2 = 64.0\,\mathrm{J}, \\
E_{\mathrm{dissipated}} &= -W_{\mathrm{nc}} = U_{g,i} - K_f = 98.1\,\mathrm{J} - 64.0\,\mathrm{J} = 34.1\,\mathrm{J}.
\end{aligned}
$$

That $34.1\,\mathrm{J}$ value is the keyed mechanical-energy difference for the stated numbers. In a simple drop model with no uncounted energy stores, it is interpreted as mechanical energy dissipated through effects such as air drag, sound, or deformation. The calculation does not identify which pathway accounts for the difference. If rotation, internal deformation, residual motion, or another store matters, it must be added to the system model before labeling the entire difference "dissipated." Total energy is not destroyed; the calculation tracks only the listed mechanical stores.

This distinction also explains why conservation of mechanical energy is conditional. If only gravity acts on a point mass between release and impact ($W_{\mathrm{nc}} = 0$), then $mgh = \frac{1}{2} m v_{\mathrm{ideal}}^2$, predicting an ideal frictionless impact speed of

$$
v_{\mathrm{ideal}} = \sqrt{2gh} = \sqrt{2(9.81\,\mathrm{m/s^2})(5.0\,\mathrm{m})} = \sqrt{98.1}\,\mathrm{m/s} \approx 9.90\,\mathrm{m/s}.
$$

The stated $8.0\,\mathrm{m/s}$ is lower, so the listed translational mechanical energy does not close by itself. Subtracting final kinetic energy from initial gravitational potential energy quantifies the gap; it does not prove the object experienced a specific force or reveal its material response.

## Power is the rate of transfer

Power describes how quickly work is done or energy is transferred. Dividing the infinitesimal work $dW = \vec{F}\cdot d\vec{r}$ by $dt$ gives instantaneous power, and integrating over a finite interval $\Delta t = t_f - t_i$ defines average power:

$$
\begin{aligned}
P(t) &= \frac{dW}{dt} = \vec{F}\cdot\frac{d\vec{r}}{dt} = \vec{F}\cdot\vec{v} = F v \cos\phi, \\
\bar{P} &= \frac{1}{\Delta t} \int_{t_i}^{t_f} P(t)\,dt = \frac{\Delta E}{\Delta t}.
\end{aligned}
$$

For a force aligned with velocity ($\phi = 0^\circ$), $F = 10\,\mathrm{N}$ acting on an object moving at $v = 2\,\mathrm{m/s}$ gives $P = (10\,\mathrm{N})(2\,\mathrm{m/s}) = 20\,\mathrm{W}$. A perpendicular force ($\vec{F}\cdot\vec{v} = 0$) has zero instantaneous power in the point-mass model, though it can change the direction of motion. Power has units joules per second, or watts ($1\,\mathrm{W} = 1\,\mathrm{J/s} = 1\,\mathrm{N\cdot m/s}$). A motor, muscle, or device can transfer the same amount of energy over different durations and therefore operate at different average powers.

Do not confuse power with energy: joules describe an amount, while watts describe a rate. Nor does mechanical power alone determine biological efficiency; that comparison needs a defined input, output, and system boundary.

## Common checks and limits

- Square speed, not velocity components with inconsistent frames, when using $K = \frac{1}{2} m v^2$.
- Use the force component along displacement for work ($F\cos\phi$); retain the sign.
- Compare changes in potential energy ($\Delta U$), not absolute values with an unstated zero.
- Use $W_{\mathrm{net}} = \Delta K$, then separately decide whether mechanical energy was stored, transferred, or dissipated.
- Keep joules ($\mathrm{J}$) and watts ($\mathrm{W}$) distinct, and include the time interval $\Delta t$ for average power $\bar{P} = \Delta E / \Delta t$.
- A difference between two mechanical-energy values does not identify a unique dissipative mechanism or injury risk.

These examples use constant mass, classical speeds, declared reference frames, and simplified translational or ideal-spring models. They do not estimate injury risk, tissue damage, device performance, or the efficiency of a real biological system. The next energy-focused units develop system boundaries and impact-time/distance calculations in more detail.

## Further study

These link-only OpenStax University Physics Volume 1 sections provide more detail on [kinetic energy](https://openstax.org/books/university-physics-volume-1/pages/7-2-kinetic-energy), the [work–energy theorem](https://openstax.org/books/university-physics-volume-1/pages/7-3-work-energy-theorem), [power](https://openstax.org/books/university-physics-volume-1/pages/7-4-power), and [conservative and non-conservative forces](https://openstax.org/books/university-physics-volume-1/pages/8-2-conservative-and-non-conservative-forces). This lesson uses original wording and calculations; no source prose, examples, problems, figures, or datasets are reproduced.
