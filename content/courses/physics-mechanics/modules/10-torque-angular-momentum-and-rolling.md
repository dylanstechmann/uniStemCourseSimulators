# Torque, angular momentum and rolling

## Learning objectives

1. Calculate a signed torque and fixed-axis response with the stated moment of inertia.
2. Relate rotational energy and angular momentum while distinguishing their conservation conditions.
3. Apply a rolling constraint and check when static friction can support it.

## The axis belongs in the question

Torque about a declared origin $O$ is the cross product $\vec{\tau} = \vec{r} \times \vec{F}$. In a right-handed planar coordinate system with $\vec{r} = (r_x, r_y, 0)$ and $\vec{F} = (F_x, F_y, 0)$, the out-of-plane $z$-component is $\tau_z = r_x F_y - r_y F_x$. For synthetic position $\vec{r} = (0.20,\; 0.10,\; 0)\,\mathrm{m}$ and force $\vec{F} = (10,\; 30,\; 0)\,\mathrm{N}$,

$$
\vec{\tau} = \vec{r} \times \vec{F} = \begin{vmatrix} \hat{\imath} & \hat{\jmath} & \hat{k} \\ 0.20 & 0.10 & 0 \\ 10 & 30 & 0 \end{vmatrix}\,\mathrm{N\cdot m} = \bigl[(0.20)(30) - (0.10)(10)\bigr]\,\hat{k}\;\mathrm{N\cdot m} = +5.0\,\hat{k}\;\mathrm{N\cdot m}.
$$

The positive sign follows the right-hand rule (counterclockwise viewed from $+\hat{k}$). Multiplying $\|\vec{r}\| = \sqrt{0.05}\,\mathrm{m}$ by $\|\vec{F}\| = \sqrt{1000}\,\mathrm{N}$ without $\sin\theta$ yields $\sqrt{50} \approx 7.07\,\mathrm{N\cdot m}$, which ignores the radial component of $\vec{F}$ that produces no rotation.

Moving the reference origin changes $\vec{r}$ and generally changes $\vec{\tau}$ because the lever arm changes. A force whose line of action passes through $O$ ($\vec{r} \parallel \vec{F}$) gives $\vec{\tau} = \vec{0}$ about $O$ regardless of force magnitude. Torque and work share the dimensional product $\mathrm{N\cdot m}$, but torque is a vector moment while work is scalar energy transferred through displacement; never substitute one for the other merely because their base units match.

## Inertia describes mass distribution

For a rigid body rotating about a fixed symmetry axis, the moment of inertia $I = \int r_\perp^2\,dm$ measures how mass is distributed radially from that axis. For a stipulated uniform solid disk of mass $m = 2.0\,\mathrm{kg}$ and radius $R = 0.10\,\mathrm{m}$ about its central symmetry axis (uniform areal density $\sigma = m/(\pi R^2)$),

$$
I = \int_{0}^{R} r^2\,(2\pi r\,\sigma\,dr) = \frac{1}{2} m R^2 = \frac{1}{2}(2.0\,\mathrm{kg})(0.10\,\mathrm{m})^2 = 0.0100\,\mathrm{kg\cdot m^2}.
$$

The same mass arranged as a thin hoop at radius $R$ has $I = mR^2 = 0.0200\,\mathrm{kg\cdot m^2}$ (twice as large); the point-mass formula $mR^2$ is not a universal disk formula. Under a net fixed-axis torque $\tau_z = +5.0\,\mathrm{N\cdot m}$ and constant $I$, Newton's second law for fixed-axis rotation gives

$$
\sum \tau_z = I \alpha_z \implies \alpha_z = \frac{\tau_z}{I} = \frac{5.0\,\mathrm{N\cdot m}}{0.0100\,\mathrm{kg\cdot m^2}} = 500\,\mathrm{rad/s^2}.
$$

This is an instantaneous synthetic calculation, not a device spin-up specification. Bearing friction, shaft flexibility, and angular-speed structural limits are omitted, and general three-dimensional or variable-inertia bodies require full tensor dynamics.

## Energy and angular momentum are different

At angular speed $\omega = 20\,\mathrm{rad/s}$ about its central symmetry axis, the same uniform solid disk ($I = 0.0100\,\mathrm{kg\cdot m^2}$) carries rotational kinetic energy $K_{\mathrm{rot}}$ and fixed-axis angular momentum $L_z$:

$$
\begin{aligned}
K_{\mathrm{rot}} &= \frac{1}{2} I \omega^2 = \frac{1}{2}(0.0100\,\mathrm{kg\cdot m^2})(20\,\mathrm{rad/s})^2 = 2.0\,\mathrm{J}, \\
L_z &= I \omega = (0.0100\,\mathrm{kg\cdot m^2})(20\,\mathrm{rad/s}) = 0.20\,\mathrm{kg\cdot m^2/s}, \\
K_{\mathrm{rot}} &= \frac{L_z^2}{2I}.
\end{aligned}
$$

Doubling $\omega$ doubles $L_z$ ($L_z \propto \omega$) but quadruples $K_{\mathrm{rot}}$ ($K_{\mathrm{rot}} \propto \omega^2$). Net external angular impulse changes angular momentum according to

$$
\Delta L_z = \int_{t_i}^{t_f} \tau_{\mathrm{ext},z}(t)\,dt, \qquad \frac{dL_z}{dt} = \tau_{\mathrm{ext},z}.
$$

When $\tau_{\mathrm{ext},z} = 0$, $L_z$ is conserved even if internal mass redistribution changes $I$ — and because $K_{\mathrm{rot}} = L_z^2 / (2I)$, decreasing $I$ at constant $L_z$ **increases** $K_{\mathrm{rot}}$ via internal mechanical work. Conversely, mechanical energy can be conserved while an external support torque changes $L_z$. The scalar relation $\vec{L} = I\vec{\omega}$ aligned with $\vec{\omega}$ applies strictly to rotation about a principal symmetry axis; general three-dimensional rigid-body rotation obeys $\vec{L} = \mathbf{I}\vec{\omega}$ with an inertia tensor $\mathbf{I}$, so $\vec{L}$ and $\vec{\omega}$ need not be parallel.

## Rolling adds a constraint

For a rigid circular body of radius $R$ rolling without slipping on a fixed stationary surface, the instantaneous contact point $C$ has zero velocity relative to the surface: $v_C = v_{\mathrm{cm}} - R\omega = 0$. Differentiating gives the paired no-slip kinematic constraints:

$$
v_{\mathrm{cm}} = R\omega, \qquad a_{\mathrm{cm}} = R\alpha.
$$

The [OpenStax rolling section](https://openstax.org/books/university-physics-volume-1/pages/11-1-rolling-motion) is a link-only conceptual reference; all numerical parameters below are synthetic teaching values.

Consider a uniform solid cylinder ($I_{\mathrm{cm}} = \frac{1}{2} m R^2$) released from rest to roll without slip down a fixed incline through vertical drop $h = 0.50\,\mathrm{m}$ ($g = 9.81\,\mathrm{m/s^2}$), with adequate static friction and zero rolling resistance. Total kinetic energy combines translation and center-of-mass rotation:

$$
\begin{aligned}
m g h &= \frac{1}{2} m v^2 + \frac{1}{2} I_{\mathrm{cm}}\,\omega^2 = \frac{1}{2} m v^2 + \frac{1}{2}\!\left(\frac{1}{2} m R^2\right)\!\left(\frac{v}{R}\right)^2 = \frac{3}{4} m v^2, \\
v &= \sqrt{\frac{4 g h}{3}} = \sqrt{\frac{4\,(9.81\,\mathrm{m/s^2})(0.50\,\mathrm{m})}{3}} = \sqrt{6.54}\,\mathrm{m/s} \approx 2.557342\,\mathrm{m/s}.
\end{aligned}
$$

Assigning all potential energy to translation alone would predict $\sqrt{2gh} \approx 3.132\,\mathrm{m/s}$, overstating the speed. Comparing the two energy fractions shows

$$
\frac{K_{\mathrm{trans}}}{K_{\mathrm{tot}}} = \frac{\tfrac{1}{2}mv^2}{\tfrac{3}{4}mv^2} = \frac{2}{3}, \qquad \frac{K_{\mathrm{rot}}}{K_{\mathrm{tot}}} = \frac{\tfrac{1}{4}mv^2}{\tfrac{3}{4}mv^2} = \frac{1}{3}.
$$

Both $m$ and $R$ cancel from $v = \sqrt{4gh/3}$ because $I_{\mathrm{cm}} = \beta m R^2$ with dimensionless shape factor $\beta = \frac{1}{2}$ for a solid cylinder (more generally, $v = \sqrt{2gh/(1+\beta)}$). A thin hoop ($\beta = 1$), a slipping cylinder, or a deforming contact yields a different speed.

## Static friction can provide torque

For the freely descending cylinder on a fixed plane inclined at angle $\theta$, static friction $f_s$ pointing up the slope supplies the clockwise torque that spins up the cylinder even though the instantaneous contact point is at rest (so the net instantaneous work done by static friction on the rigid body, $P_f = -f_s v_{\mathrm{cm}} + (f_s R)\omega = -f_s(v_{\mathrm{cm}} - R\omega) = 0$, vanishes!). Zero contact work does **not** mean $f_s = 0$: without static friction, the cylinder would slide without rotating.

Solving the coupled translational, rotational, and no-slip equations simultaneously determines both $a_{\mathrm{cm}}$ and the required static friction $f_s$:

$$
\begin{aligned}
\text{Translation along slope:} &\quad mg\sin\theta - f_s = m a_{\mathrm{cm}}, \\
\text{Rotation about cm:} &\quad f_s R = I_{\mathrm{cm}}\,\alpha = \left(\frac{1}{2} m R^2\right)\!\left(\frac{a_{\mathrm{cm}}}{R}\right) \implies f_s = \frac{1}{2} m a_{\mathrm{cm}}, \\
\text{Eliminating } f_s: &\quad a_{\mathrm{cm}} = \frac{2}{3} g\sin\theta, \qquad f_s = \frac{1}{3} mg\sin\theta.
\end{aligned}
$$

Comparing $f_s$ with the Coulomb static limit $\mu_s N = \mu_s mg\cos\theta$ yields the no-slip feasibility inequality for a solid cylinder:

$$
f_s \le \mu_s N \iff \frac{1}{3} mg\sin\theta \le \mu_s mg\cos\theta \iff \mu_s \ge \frac{1}{3}\tan\theta.
$$

For example, at $\theta = 30^\circ$, no-slip rolling requires $\mu_s \ge \frac{1}{3}\tan 30^\circ \approx 0.1925$. If $\mu_s < \frac{1}{3}\tan\theta$, static friction cannot sustain $a_{\mathrm{cm}} = R\alpha$, and the cylinder slides while spinning under kinetic friction instead. A moving conveyor belt or deformable soft-tissue contact alters the contact-point velocity and power analysis; ideal zero friction work belongs strictly to a rigid body rolling without slip on a fixed surface.

## Worked example

**Problem.** Evaluate (a) the planar torque for $\vec{r} = (0.20, 0.10, 0)\,\mathrm{m}$ and $\vec{F} = (10, 30, 0)\,\mathrm{N}$, (b) the central inertia $I$, angular acceleration $\alpha_z$ under $5.0\,\mathrm{N\cdot m}$, and $K_{\mathrm{rot}}, L_z$ at $\omega = 20\,\mathrm{rad/s}$ for a $2.0\,\mathrm{kg}$, $0.10\,\mathrm{m}$ solid disk, and (c) the rolling speed after $h = 0.50\,\mathrm{m}$ descent and no-slip static-friction bound for a solid cylinder.

**Step 1 (torque and disk dynamics).** Compute $\tau_z = (0.20)(30) - (0.10)(10) = +5.0\,\mathrm{N\cdot m}$ and $I = \frac{1}{2}(2.0)(0.10)^2 = 0.0100\,\mathrm{kg\cdot m^2}$. Divide for $\alpha_z = 5.0/0.0100 = 500\,\mathrm{rad/s^2}$. At $\omega = 20\,\mathrm{rad/s}$, $K_{\mathrm{rot}} = \frac{1}{2}(0.0100)(20)^2 = 2.0\,\mathrm{J}$ and $L_z = (0.0100)(20) = 0.20\,\mathrm{kg\cdot m^2/s}$.

**Step 2 (rolling energy and friction check).** Impose $v = R\omega$ in $mgh = \frac{1}{2}mv^2 + \frac{1}{2}I_{\mathrm{cm}}\omega^2 = \frac{3}{4}mv^2$ to obtain $v = \sqrt{4gh/3} \approx 2.557342\,\mathrm{m/s}$ ($2/3$ translational, $1/3$ rotational), and verify that the slope satisfies $\mu_s \ge \frac{1}{3}\tan\theta$ before accepting the no-slip solution.

## Common mistakes

Do not multiply $\|\vec{r}\|\|\vec{F}\|$ without $\sin\theta$, substitute $mR^2$ for every shape, or treat $\vec{L} = I\vec{\omega}$ as an unrestricted vector law off a principal axis. Do not omit rotational kinetic energy in rolling or confuse zero ideal static-friction work with zero static-friction force. Always verify the reference axis, support frame, and no-slip inequality.

## Limits of this lesson

All geometries, forces and speeds are synthetic. Rigid-body, fixed-axis, no-slip and lossless assumptions are restricted teaching models, not a validated rotor or device specification. No apparatus operation or biological recommendation is supplied. Original instruction has substantial AI assistance. The course remains partial, unreviewed and formative-only.
