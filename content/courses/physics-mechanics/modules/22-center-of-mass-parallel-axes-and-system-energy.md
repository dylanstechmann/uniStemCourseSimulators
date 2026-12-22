# Center of mass, parallel axes and the energy of a system

The [momentum and collision lesson](03-momentum-collisions-and-impulse.md) and the [system-boundaries lesson](09-work-momentum-and-system-boundaries.md) treated a group of bodies through its total momentum, and the [rotation lesson](10-torque-angular-momentum-and-rolling.md) used moments of inertia for standard shapes. Two pieces were missing. One is the single point that represents a system's translation, the **center of mass**. The other is the rule for moving a moment of inertia to a different axis, the **parallel-axis theorem**. Together they split a body's kinetic energy into a part carried by the center of mass and a part due to spin, which is what rolling and swinging bodies use. All masses, lengths and speeds here are synthetic, and $g = 9.81\,\mathrm{m/s^2}$ is stipulated.

[MIT OCW 8.01SC Classical Mechanics (Fall 2016)](https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/week-5-momentum-and-impulse/) has a Week 5 lesson on the "Center of Mass and Motion of the Center of Mass", and its [Week 10 lesson on the moment of inertia](https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/week-10-rotational-motion/) includes a derivation of the parallel-axis theorem. [Open Yale Courses PHYS 200, Lecture 8](https://oyc.yale.edu/physics/phys-200/lecture-8) has a chapter on the center of mass, and [Lecture 10](https://oyc.yale.edu/physics/phys-200/lecture-10) is titled for the parallel-axis theorem. Both are link-only scope comparators; no text, figure or problem is reproduced.

## Learning objectives

By the end of this lesson, you should be able to:

1. Locate the center of mass of discrete and continuous one-dimensional systems, and use $M\vec{a}_{\mathrm{cm}} = \vec{F}_{\mathrm{ext}}$ and $\vec{P} = M\vec{v}_{\mathrm{cm}}$.
2. Separate a system's kinetic energy into a center-of-mass part and a relative part, and use the split to find the energy lost in a perfectly inelastic collision.
3. Compute the moments of inertia of rods and disks, derive and apply the parallel-axis theorem, and split a rolling or swinging body's energy into translation and spin.

## The center of mass

For a discrete system of $N$ particles with masses $m_i$ at positions $\vec{r}_i$, the **center of mass** is the mass-weighted average position:

$$
\vec{R}_{\mathrm{cm}} = \frac{1}{M}\sum_{i=1}^{N} m_i \vec{r}_i, \qquad M = \sum_{i=1}^{N} m_i.
$$

Consider a synthetic three-segment limb with masses $m_1 = 2.0\,\mathrm{kg}$, $m_2 = 1.2\,\mathrm{kg}$, and $m_3 = 0.4\,\mathrm{kg}$ located at $x_1 = 0.15\,\mathrm{m}$, $x_2 = 0.40\,\mathrm{m}$, and $x_3 = 0.60\,\mathrm{m}$ along its length ($M = 3.6\,\mathrm{kg}$):

$$
x_{\mathrm{cm}} = \frac{(2.0)(0.15) + (1.2)(0.40) + (0.4)(0.60)}{3.6}\,\mathrm{m} = \frac{0.30 + 0.48 + 0.24}{3.6}\,\mathrm{m} = \frac{1.02}{3.6}\,\mathrm{m} = 0.283\,\mathrm{m}.
$$

It lies strictly between the extreme positions and closer to the heavy proximal segment.

For a continuous one-dimensional body with linear mass density $\lambda(x) = dm/dx$, the sums become integrals, giving the weighted average defined in the [Calculus II averages lesson](../../calculus-2/modules/22-averages-weighted-averages-and-probability-densities.md):

$$
M = \int_{a}^{b} \lambda(x)\,dx, \qquad x_{\mathrm{cm}} = \frac{\int_{a}^{b} x\,\lambda(x)\,dx}{\int_{a}^{b} \lambda(x)\,dx}.
$$

A uniform rod on $[0, L]$ has $x_{\mathrm{cm}} = L/2$. For a nonuniform synthetic rod on $0 \le x \le 1.0\,\mathrm{m}$ with linear density $\lambda(x) = 1.5 + 2x\;\mathrm{kg/m}$,

$$
\begin{aligned}
M &= \int_{0}^{1.0} (1.5 + 2x)\,dx = \Bigl[1.5x + x^2\Bigr]_{0}^{1.0} = 1.5 + 1.0 = 2.5\,\mathrm{kg}, \\
\int_{0}^{1.0} x(1.5 + 2x)\,dx &= \left[\frac{3}{4} x^2 + \frac{2}{3} x^3\right]_{0}^{1.0} = 0.75 + 0.667 = 1.417\,\mathrm{kg\cdot m}, \\
x_{\mathrm{cm}} &= \frac{0.75 + 0.667}{2.5}\,\mathrm{m} = 0.567\,\mathrm{m},
\end{aligned}
$$

shifted beyond its geometric midpoint ($0.50\,\mathrm{m}$) toward the denser $x = 1.0\,\mathrm{m}$ end. The [multivariable lesson](../../calculus-3/modules/23-mass-average-value-and-moments-of-inertia.md) extends these integrals to plates and three-dimensional solids. Note that the center of mass need not lie inside the material of the body: a uniform ring's center of mass sits at its empty geometric center.

## Motion of the center of mass

Differentiating $M\vec{R}_{\mathrm{cm}} = \sum_i m_i \vec{r}_i$ once and twice with respect to time, and summing Newton's second law over all particles in the system, causes all internal third-law force pairs ($\vec{F}_{ij} + \vec{F}_{ji} = \vec{0}$) to cancel identically:

$$
\begin{aligned}
\vec{P} &= \sum_{i=1}^{N} m_i \vec{v}_i = M\,\vec{v}_{\mathrm{cm}}, \\
M\,\vec{a}_{\mathrm{cm}} &= \frac{d\vec{P}}{dt} = \sum_{i=1}^{N} \vec{F}_{i,\mathrm{ext}} + \underbrace{\sum_{i \neq j} \vec{F}_{ij}}_{=\,\vec{0}} = \vec{F}_{\mathrm{ext}}.
\end{aligned}
$$

A system's center of mass accelerates as if all mass $M$ were concentrated at $\vec{R}_{\mathrm{cm}}$ and acted upon solely by the net external force $\vec{F}_{\mathrm{ext}}$. Two synthetic blocks of masses $2.0\,\mathrm{kg}$ and $6.0\,\mathrm{kg}$ joined by an internal spring on a frictionless table, pulled by a $16\,\mathrm{N}$ external horizontal force on the heavier block, therefore accelerate at

$$
a_{\mathrm{cm}} = \frac{F_{\mathrm{ext}}}{M} = \frac{16\,\mathrm{N}}{2.0\,\mathrm{kg} + 6.0\,\mathrm{kg}} = \frac{16\,\mathrm{N}}{8.0\,\mathrm{kg}} = 2.0\,\mathrm{m/s^2},
$$

regardless of how the internal spring stretches and oscillates.

When $\vec{F}_{\mathrm{ext}} = \vec{0}$, $\vec{v}_{\mathrm{cm}}$ is constant; if the system starts at rest, $\vec{R}_{\mathrm{cm}}$ never moves. Two synthetic skaters of masses $60\,\mathrm{kg}$ and $40\,\mathrm{kg}$ stand at rest on frictionless ice at $x_1(0) = 0$ and $x_2(0) = 1.0\,\mathrm{m}$, giving initial center of mass $x_{\mathrm{cm}} = (40)(1.0)/100 = 0.40\,\mathrm{m}$. They push apart internally; conserving $P = 0$, if the $60\,\mathrm{kg}$ skater acquires $v_1 = -2.0\,\mathrm{m/s}$, the $40\,\mathrm{kg}$ skater acquires $v_2 = -(60/40)(-2.0) = +3.0\,\mathrm{m/s}$. After $t = 1.0\,\mathrm{s}$, their positions are $x_1 = -2.0\,\mathrm{m}$ and $x_2 = 1.0 + 3.0 = 4.0\,\mathrm{m}$, and

$$
x_{\mathrm{cm}}(1.0\,\mathrm{s}) = \frac{60\,(-2.0) + 40\,(4.0)}{100}\,\mathrm{m} = \frac{-120 + 160}{100}\,\mathrm{m} = 0.40\,\mathrm{m},
$$

unchanged. However strongly the skaters push, internal forces cannot shift the center of mass.

## The center-of-mass frame and collisions

Write each particle's velocity as $\vec{v}_i = \vec{v}_{\mathrm{cm}} + \vec{u}_i$, where $\vec{u}_i = \vec{v}_i - \vec{v}_{\mathrm{cm}}$ is its velocity in the **center-of-mass frame** (which satisfies $\sum_i m_i \vec{u}_i = \vec{0}$ by construction). Expanding the total kinetic energy proves **König's theorem**:

$$
\begin{aligned}
K &= \sum_{i=1}^{N} \frac{1}{2} m_i\,\|\vec{v}_{\mathrm{cm}} + \vec{u}_i\|^2 = \frac{1}{2}\!\left(\sum_{i=1}^{N} m_i\right) v_{\mathrm{cm}}^2 + \vec{v}_{\mathrm{cm}}\cdot\underbrace{\sum_{i=1}^{N} m_i \vec{u}_i}_{=\,\vec{0}} + \sum_{i=1}^{N} \frac{1}{2} m_i u_i^2 \\
  &= \frac{1}{2} M v_{\mathrm{cm}}^2 + K_{\mathrm{rel}}.
\end{aligned}
$$

For a two-body system ($m_1, m_2$) with relative velocity $\vec{v}_{\mathrm{rel}} = \vec{v}_1 - \vec{v}_2$, $\vec{u}_1 = \frac{m_2}{M}\vec{v}_{\mathrm{rel}}$ and $\vec{u}_2 = -\frac{m_1}{M}\vec{v}_{\mathrm{rel}}$, so $K_{\mathrm{rel}}$ simplifies via the **reduced mass** $\mu$:

$$
K_{\mathrm{rel}} = \frac{1}{2} \mu v_{\mathrm{rel}}^2, \qquad \mu = \frac{m_1 m_2}{m_1 + m_2}.
$$

Because internal forces cannot change $\vec{v}_{\mathrm{cm}}$, the center-of-mass kinetic energy $K_{\mathrm{cm}} = \frac{1}{2} M v_{\mathrm{cm}}^2$ is strictly protected during any isolated collision: only $K_{\mathrm{rel}}$ can be dissipated internally.

Consider a synthetic $m_1 = 2.0\,\mathrm{kg}$ body moving at $v_1 = 3.0\,\mathrm{m/s}$ striking a stationary $m_2 = 1.0\,\mathrm{kg}$ body ($v_2 = 0$), with $M = 3.0\,\mathrm{kg}$ and $\mu = (2.0)(1.0)/3.0 = \frac{2}{3}\,\mathrm{kg}$:

$$
\begin{aligned}
v_{\mathrm{cm}} &= \frac{(2.0)(3.0) + (1.0)(0)}{3.0}\,\mathrm{m/s} = \frac{6.0}{3.0}\,\mathrm{m/s} = 2.0\,\mathrm{m/s}, \\
K_i &= \frac{1}{2}(2.0)(3.0)^2 = 9.0\,\mathrm{J}, \\
K_{\mathrm{cm}} &= \frac{1}{2}(3.0)(2.0)^2 = 6.0\,\mathrm{J}, \qquad K_{\mathrm{rel}} = \frac{1}{2}\!\left(\frac{2}{3}\right)(3.0)^2 = 3.0\,\mathrm{J}.
\end{aligned}
$$

- **Perfectly inelastic collision:** both bodies lock together at $v_{\mathrm{cm}} = 2.0\,\mathrm{m/s}$, losing **all** of $K_{\mathrm{rel}} = 3.0\,\mathrm{J}$ and retaining $K_{\mathrm{cm}} = 6.0\,\mathrm{J}$.
- **Perfectly elastic one-dimensional collision:** each particle reverses its velocity in the center-of-mass frame ($u_i' = -u_i \implies v_i' = v_{\mathrm{cm}} - (v_i - v_{\mathrm{cm}}) = 2v_{\mathrm{cm}} - v_i$), giving

$$
\begin{aligned}
v_1' &= 2 v_{\mathrm{cm}} - v_1 = 2(2.0) - 3.0 = 1.0\,\mathrm{m/s}, \\
v_2' &= 2 v_{\mathrm{cm}} - 0 = 2(2.0) - 0 = 4.0\,\mathrm{m/s},
\end{aligned}
$$

which conserves both total momentum $(2.0)(1.0) + (1.0)(4.0) = 6.0\,\mathrm{kg\cdot m/s}$ and total kinetic energy $\frac{1}{2}(2.0)(1.0)^2 + \frac{1}{2}(1.0)(4.0)^2 = 1.0 + 8.0 = 9.0\,\mathrm{J}$.

## Moments of inertia and the parallel-axis theorem

About a stated axis, $I = \sum_i m_i r_{\perp,i}^2$ (or $\int r_\perp^2\,dm$), where $r_\perp$ is the perpendicular distance from each mass element to the axis. Direct integration yields two canonical center-of-mass moments of inertia:

$$
\begin{aligned}
\text{Uniform thin rod (length } L \text{, central perpendicular axis):} &\quad I_{\mathrm{cm}} = \int_{-L/2}^{L/2} x^2\,\frac{M}{L}\,dx = \frac{1}{12} M L^2, \\
\text{Uniform solid disk (radius } R \text{, central symmetry axis):} &\quad I_{\mathrm{cm}} = \int_{0}^{R} r^2\,\frac{M}{\pi R^2}(2\pi r\,dr) = \frac{1}{2} M R^2.
\end{aligned}
$$

Now shift the rotation axis parallel to itself by perpendicular displacement vector $\vec{d}$ (magnitude $d$) away from the parallel axis passing through the center of mass. Letting $\vec{r}_i'$ denote particle $i$'s perpendicular position vector in the rotation plane measured from the center-of-mass axis, its perpendicular position from the shifted axis is $\vec{r}_i' + \vec{d}$. Summing $m_i\|\vec{d} + \vec{r}_i'\|^2$ proves the **parallel-axis theorem**:

$$
\begin{aligned}
I &= \sum_{i=1}^{N} m_i\,\|\vec{d} + \vec{r}_i'\|^2 = \sum_{i=1}^{N} m_i\bigl(d^2 + 2\,\vec{d}\cdot\vec{r}_i' + \|\vec{r}_i'\|^2\bigr) \\
  &= M d^2 + 2\,\vec{d}\cdot\underbrace{\sum_{i=1}^{N} m_i \vec{r}_i'}_{=\,\vec{0}} + I_{\mathrm{cm}} = I_{\mathrm{cm}} + M d^2,
\end{aligned}
$$

because $\sum_i m_i \vec{r}_i' = \vec{0}$ by the definition of the center of mass. Since $M d^2 \ge 0$, the axis passing through the center of mass minimizes the moment of inertia among all parallel axes.

Applying the theorem to a uniform rod pivoted at one end ($d = L/2$) and a uniform solid disk pivoted about a point on its rim ($d = R$) gives

$$
\begin{aligned}
I_{\mathrm{end}} &= I_{\mathrm{cm}} + M\left(\frac{L}{2}\right)^2 = \frac{1}{12} M L^2 + \frac{1}{4} M L^2 = \frac{1}{3} M L^2 = 4\,I_{\mathrm{cm}}, \\
I_{\mathrm{rim}} &= \frac{1}{2} M R^2 + M R^2 = \frac{3}{2} M R^2.
\end{aligned}
$$

The end-pivoted rod inertia is four times the center value. For a synthetic uniform rod of mass $M = 0.80\,\mathrm{kg}$ and length $L = 0.50\,\mathrm{m}$,

$$
I_{\mathrm{cm}} = \frac{(0.80)(0.50)^2}{12} = 0.01667\,\mathrm{kg\cdot m^2}, \qquad I_{\mathrm{end}} = \frac{(0.80)(0.50)^2}{3} = 0.06667\,\mathrm{kg\cdot m^2},
$$

and summing 4000 thin slices numerically gives the same two values. Crucially, the theorem connects an arbitrary axis strictly to the **center-of-mass** axis: to move between two non-central parallel axes at distances $d_1$ and $d_2$ from the center of mass, step through $I_{\mathrm{cm}}$ ($I_2 = I_1 - M d_1^2 + M d_2^2$).

## The energy of a body: translation plus spin

Applying König's decomposition to a rigid body undergoing planar translation ($\vec{v}_{\mathrm{cm}}$) and rotation ($\omega$) about an axis perpendicular to the plane gives the rigid-body kinetic-energy split:

$$
K = K_{\mathrm{trans}} + K_{\mathrm{rot}} = \frac{1}{2} M v_{\mathrm{cm}}^2 + \frac{1}{2} I_{\mathrm{cm}}\,\omega^2.
$$

Take a synthetic uniform solid disk of mass $M = 2.0\,\mathrm{kg}$ and radius $R = 0.10\,\mathrm{m}$ ($I_{\mathrm{cm}} = \frac{1}{2} M R^2 = 0.0100\,\mathrm{kg\cdot m^2}$) rolling without slipping at $v_{\mathrm{cm}} = 1.5\,\mathrm{m/s}$, so $\omega = v_{\mathrm{cm}}/R = 15\,\mathrm{rad/s}$:

$$
\begin{aligned}
K_{\mathrm{trans}} &= \frac{1}{2}(2.0\,\mathrm{kg})(1.5\,\mathrm{m/s})^2 = 2.25\,\mathrm{J}, \\
K_{\mathrm{rot}} &= \frac{1}{2}\!\left(\frac{1}{2} M R^2\right)\omega^2 = \frac{1}{2}(0.0100\,\mathrm{kg\cdot m^2})(15\,\mathrm{rad/s})^2 = \frac{1}{2}(0.0100)(225) = 1.125\,\mathrm{J}, \\
K &= 2.25\,\mathrm{J} + 1.125\,\mathrm{J} = 3.375\,\mathrm{J} = \frac{3}{4} M v_{\mathrm{cm}}^2.
\end{aligned}
$$

One third of the energy is rotational ($1.125 / 3.375 = \frac{1}{3}$). As an independent verification, treat the instantaneous motion as pure rotation about the stationary bottom contact point ($d = R$) using the parallel-axis theorem:

$$
I_{\mathrm{contact}} = I_{\mathrm{cm}} + M R^2 = \frac{1}{2} M R^2 + M R^2 = \frac{3}{2} M R^2, \qquad K = \frac{1}{2} I_{\mathrm{contact}}\,\omega^2 = \frac{1}{2}\!\left(\frac{3}{2} M R^2\right)\!\left(\frac{v_{\mathrm{cm}}}{R}\right)^2 = \frac{3}{4} M v_{\mathrm{cm}}^2 = 3.375\,\mathrm{J}.
$$

The parallel-axis theorem and König's translation-plus-spin energy split agree identically.

## Common mistakes

- Using the geometric midpoint instead of the mass-weighted center of mass.
- Including internal forces in $M\vec{a}_{\mathrm{cm}} = \vec{F}_{\mathrm{ext}}$; internal pairs cancel by Newton's third law.
- Assuming the center of mass must lie inside the solid material of the object.
- Applying $I_2 = I_1 + M d^2$ directly between two axes when neither passes through the center of mass.
- Measuring $d$ from an arbitrary point instead of taking the perpendicular distance between the two parallel axes.
- Omitting $\frac{1}{2} M v_{\mathrm{cm}}^2$ for a rolling or end-pivoted swinging body when using $I_{\mathrm{cm}}$.
- Claiming that all initial kinetic energy disappears in a perfectly inelastic collision; $K_{\mathrm{cm}} = \frac{1}{2} M v_{\mathrm{cm}}^2$ always survives.

## Worked example

**Problem.** A synthetic uniform rod of mass $M = 0.80\,\mathrm{kg}$ and length $L = 0.50\,\mathrm{m}$ is pivoted freely at one end and released from rest in a horizontal position. Find its moment of inertia about the pivot, its angular speed when it first hangs vertically, and the linear speeds of its center of mass and free tip, then verify König's energy split.

**Step 1 (moment of inertia about the pivot).** With $d = L/2 = 0.25\,\mathrm{m}$,

$$
\begin{aligned}
I_{\mathrm{cm}} &= \frac{M L^2}{12} = \frac{(0.80)(0.50)^2}{12} = 0.01667\,\mathrm{kg\cdot m^2}, \\
I_{\mathrm{pivot}} &= I_{\mathrm{cm}} + M d^2 = 0.01667 + 0.80\,(0.25)^2 = 0.06667\,\mathrm{kg\cdot m^2}.
\end{aligned}
$$

**Step 2 (angular speed at the bottom of the swing).** The rod's center of mass descends by $h_{\mathrm{cm}} = L/2 = 0.25\,\mathrm{m}$, releasing gravitational potential energy into pure rotation about the fixed pivot:

$$
\begin{aligned}
\Delta U_{\mathrm{released}} &= M g \left(\frac{L}{2}\right) = (0.80\,\mathrm{kg})(9.81\,\mathrm{m/s^2})(0.25\,\mathrm{m}) = 1.962\,\mathrm{J}, \\
\frac{1}{2} I_{\mathrm{pivot}}\,\omega^2 &= 1.962\,\mathrm{J} \implies \omega = \sqrt{\frac{2\,(1.962\,\mathrm{J})}{0.06667\,\mathrm{kg\cdot m^2}}} = \sqrt{\frac{3g}{L}} = 7.672\,\mathrm{rad/s}.
\end{aligned}
$$

**Step 3 (center-of-mass and free-tip speeds).**

$$
v_{\mathrm{cm}} = \omega\left(\frac{L}{2}\right) = (7.672\,\mathrm{rad/s})(0.25\,\mathrm{m}) = 1.918\,\mathrm{m/s}, \qquad v_{\mathrm{tip}} = \omega L = (7.672\,\mathrm{rad/s})(0.50\,\mathrm{m}) = 3.836\,\mathrm{m/s}.
$$

**Step 4 (independent König energy split check).** Partitioning kinetic energy into center-of-mass translation plus spin about the center of mass:

$$
\begin{aligned}
K_{\mathrm{trans}} &= \frac{1}{2} M v_{\mathrm{cm}}^2 = \frac{1}{2}(0.80\,\mathrm{kg})(1.918\,\mathrm{m/s})^2 = 1.4715\,\mathrm{J}, \\
K_{\mathrm{rot}} &= \frac{1}{2} I_{\mathrm{cm}}\,\omega^2 = \frac{1}{2}(0.01667\,\mathrm{kg\cdot m^2})(7.672\,\mathrm{rad/s})^2 = 0.4905\,\mathrm{J}, \\
K_{\mathrm{trans}} + K_{\mathrm{rot}} &= 1.4715\,\mathrm{J} + 0.4905\,\mathrm{J} = 1.962\,\mathrm{J}.
\end{aligned}
$$

The sum reproduces the $1.962\,\mathrm{J}$ gravitational release exactly ($3/4$ translational and $1/4$ spin about the center of mass). A direct time-stepped numerical integration of the torque equation $\ddot{\theta} = (MgL/2)\cos\theta / I_{\mathrm{pivot}}$ from $\theta = 0$ to $\pi/2$ yields the exact same angular speed $\omega = 7.672\,\mathrm{rad/s}$ at the vertical.

## Limits of this lesson

All bodies are synthetic, rigid and treated as point-mass sums or one-dimensional integrals for rods; plates and solids are developed in the multivariable lesson. The lesson covers rotation about fixed or center-of-mass axes in a plane. The full inertia tensor, precession and gyroscopes are not developed, and the limb segments carry no anatomical measurements. Original instruction has substantial AI assistance, and the course stays partial, unreviewed and formative-only.
