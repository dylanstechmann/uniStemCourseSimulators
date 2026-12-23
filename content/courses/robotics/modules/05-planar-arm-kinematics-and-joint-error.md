# Positioning a lab robot arm: forward and inverse kinematics of a planar two-link arm and the cost of joint error

Liquid-handling and imaging robots move a tool, such as a pipette tip, to precise positions above wells and dishes. Many arms are built from rotating joints, so the controller must convert between joint angles and tool position. Forward kinematics computes the position from the angles; inverse kinematics finds angles that reach a given position, and it can have two answers, one boundary answer, or none. This lesson works through both for a planar two-link arm and estimates how a small joint error turns into a positioning error at the tool.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the tool position of a planar two-link arm from its joint angles (forward kinematics).
2. Solve the inverse kinematics for a reachable target, identify the two solutions and test reachability.
3. Estimate tool position error from joint angle error and evaluate what limits positioning accuracy.

## Forward kinematics

Link $1$ of length $L_1$ rotates counterclockwise about the base by angle $\theta_1$ from the positive $x$-axis; link $2$ of length $L_2$ rotates by $\theta_2$ relative to link $1$, so its absolute angle is $\theta_1 + \theta_2$. Summing the two link vectors gives the tool position $\mathbf{p} = (x, y)^\top$:

$$
\begin{aligned}
x &= L_1\cos\theta_1 + L_2\cos(\theta_1 + \theta_2), \\
y &= L_1\sin\theta_1 + L_2\sin(\theta_1 + \theta_2).
\end{aligned}
$$

**Synthetic arm:** $L_1 = 0.30\,\mathrm{m}$ and $L_2 = 0.20\,\mathrm{m}$. At $\theta_1 = 30^\circ$ and $\theta_2 = 45^\circ$ (so $\theta_1 + \theta_2 = 75^\circ$),

$$
\begin{aligned}
x &= 0.30\cos 30^\circ + 0.20\cos 75^\circ = 0.2598 + 0.0518 = 0.3116\,\mathrm{m}, \\
y &= 0.30\sin 30^\circ + 0.20\sin 75^\circ = 0.1500 + 0.1932 = 0.3432\,\mathrm{m}, \\
r &= \sqrt{x^2 + y^2} = \sqrt{0.3116^2 + 0.3432^2} = 0.4635\,\mathrm{m}.
\end{aligned}
$$

The same result follows from multiplying the $3 \times 3$ homogeneous transforms for each joint; for two links in a plane, vector addition yields the coordinates directly.

## Inverse kinematics

Given a target $(x, y)$ at radial distance $r = \sqrt{x^2 + y^2}$ from the base, the law of cosines on the triangle with sides $L_1$, $L_2$, and $r$ yields the elbow angle $\theta_2$:

$$
\begin{aligned}
r^2 &= x^2 + y^2 = L_1^2 + L_2^2 + 2L_1L_2\cos\theta_2, \\
\cos\theta_2 &= \frac{x^2 + y^2 - L_1^2 - L_2^2}{2L_1L_2}.
\end{aligned}
$$

For a target at $(x, y) = (0.35, 0.15)\,\mathrm{m}$ on our synthetic arm ($L_1 = 0.30\,\mathrm{m}$, $L_2 = 0.20\,\mathrm{m}$):

$$
\begin{aligned}
\cos\theta_2 &= \frac{0.35^2 + 0.15^2 - 0.30^2 - 0.20^2}{2(0.30)(0.20)}
              = \frac{0.1225 + 0.0225 - 0.0900 - 0.0400}{0.1200}
              = \frac{0.0150}{0.1200} = 0.1250, \\
\theta_2 &= \pm\arccos(0.1250) \approx \pm 82.82^\circ.
\end{aligned}
$$

Once a sign for $\theta_2$ is chosen, subtracting the internal triangle angle from the target polar angle gives the shoulder angle:

$$
\theta_1 = \operatorname{atan2}(y, x) - \operatorname{atan2}\!\left(L_2\sin\theta_2,\, L_1 + L_2\cos\theta_2\right).
$$

Evaluating both branches explicitly for $(0.35, 0.15)\,\mathrm{m}$ (where $\operatorname{atan2}(0.15, 0.35) \approx 23.20^\circ$ and $\operatorname{atan2}(0.20\sin 82.82^\circ,\, 0.30 + 0.20(0.1250)) = \operatorname{atan2}(0.1984,\, 0.3250) \approx 31.41^\circ$):

$$
\begin{aligned}
\text{Branch } (+): &\quad \theta_2 = +82.82^\circ, \qquad \theta_1 = 23.20^\circ - 31.41^\circ = -8.21^\circ, \\
\text{Branch } (-): &\quad \theta_2 = -82.82^\circ, \qquad \theta_1 = 23.20^\circ - (-31.41^\circ) = +54.61^\circ.
\end{aligned}
$$

Both pairs reach the same target point $(0.35, 0.15)\,\mathrm{m}$ with the elbow on opposite sides of the line from base to target ("elbow down" and "elbow up"). A controller selects one branch by rule: to avoid an obstacle, stay within joint limits, or minimize motion from the current pose. Substituting either solution back into the forward kinematics verifies the algebra.

## Reachability

A real elbow angle exists if and only if $\cos\theta_2 \in [-1, 1]$, which is algebraically equivalent to the annulus inequality

$$
|L_1 - L_2| \le r \le L_1 + L_2 \quad \Longleftrightarrow \quad 0.10\,\mathrm{m} \le r \le 0.50\,\mathrm{m}.
$$

This arm reaches an annulus from $0.10\,\mathrm{m}$ to $0.50\,\mathrm{m}$ from the base. Differentiating $r^2 = L_1^2 + L_2^2 + 2L_1L_2\cos\theta_2$ with respect to $\theta_2$ gives the radial sensitivity

$$
\frac{dr}{d\theta_2} = -\frac{L_1 L_2 \sin\theta_2}{r}.
$$

A target at the outer edge ($r = L_1 + L_2$, $\theta_2 = 0$) or inner edge ($r = |L_1 - L_2|$, $\theta_2 = \pi$) has one solution with collinear links; there $\sin\theta_2 = 0$, so $dr/d\theta_2 = 0$. The arm is at a **singularity**: small changes in joint angles produce zero first-order radial motion, and the arm cannot extend further outward at all. Workcells are laid out so that frequently used positions sit well inside the reachable annulus.

## From joint error to tool error

For small joint angle perturbations $(\delta\theta_1, \delta\theta_2)$ expressed in radians, first-order linearization of the forward kinematics gives

$$
\begin{bmatrix} \delta x \\ \delta y \end{bmatrix}
\approx
J(\theta_1, \theta_2)
\begin{bmatrix} \delta\theta_1 \\ \delta\theta_2 \end{bmatrix}
=
\begin{bmatrix}
-L_1\sin\theta_1 - L_2\sin(\theta_1+\theta_2) & -L_2\sin(\theta_1+\theta_2) \\
L_1\cos\theta_1 + L_2\cos(\theta_1+\theta_2) & L_2\cos(\theta_1+\theta_2)
\end{bmatrix}
\begin{bmatrix} \delta\theta_1 \\ \delta\theta_2 \end{bmatrix}.
$$

Notice that the first column is $(-y, x)^\top$, which is perpendicular to the radius vector $(x, y)^\top$ and has magnitude $\sqrt{x^2 + y^2} = r$. Therefore, a pure base rotation error $\delta\theta_1$ (with $\delta\theta_2 = 0$) sweeps the tool along a circular arc of radius $r$ with displacement magnitude

$$
\|\delta\mathbf{p}\| \approx r\,|\delta\theta_1| \qquad (\delta\theta_1\ \text{in radians}).
$$

For the pose $(\theta_1, \theta_2) = (30^\circ, 45^\circ)$ where $r = 0.4635\,\mathrm{m}$, a $1^\circ$ base angle error produces:

$$
\begin{aligned}
\delta\theta_1 &= 1^\circ \times \frac{\pi\,\mathrm{rad}}{180^\circ} \approx 0.01745\,\mathrm{rad}, \\
\|\delta\mathbf{p}\| &\approx (0.4635\,\mathrm{m})(0.01745\,\mathrm{rad}) \approx 0.00809\,\mathrm{m} \approx 8.1\,\mathrm{mm}.
\end{aligned}
$$

A typical $96$-well plate has wells about $9\,\mathrm{mm}$ apart and around $6$–$7\,\mathrm{mm}$ across, so an $8.1\,\mathrm{mm}$ error could place a pipette tip on a well's edge or into an adjacent well. Errors from both joints, link-length tolerances, gear backlash, and structural deflection under load all combine, which is why lab robots calibrate positions against physical reference points (teaching points) rather than relying on nominal geometry alone.

## Common mistakes

- Mixing degrees and radians, especially in the arc-length formula $r\,\delta\theta_1$.
- Using $\theta_2$ as an absolute angle rather than relative to link $1$.
- Taking only one inverse solution and missing a collision-free alternative branch.
- Forgetting to check reachability ($|L_1 - L_2| \le r \le L_1 + L_2$) before solving.

## Worked example

**Problem.** Is the target $(0.55, 0.05)\,\mathrm{m}$ reachable by the synthetic arm ($L_1 = 0.30\,\mathrm{m}$, $L_2 = 0.20\,\mathrm{m}$), and what about $(0.05, 0.05)\,\mathrm{m}$?

**Step 1.** Compute the radial distance for $(0.55, 0.05)\,\mathrm{m}$ and compare with the outer reach $L_1 + L_2 = 0.50\,\mathrm{m}$:

$$
r_A = \sqrt{0.55^2 + 0.05^2} = \sqrt{0.3050} \approx 0.552\,\mathrm{m} > 0.50\,\mathrm{m}.
$$

This target is out of reach; substituting into the inverse formula gives $\cos\theta_2 = (0.3050 - 0.1300)/0.1200 \approx 1.458 > 1$, which has no real solution.

**Step 2.** Compute the radial distance for $(0.05, 0.05)\,\mathrm{m}$ and compare with the inner reach $|L_1 - L_2| = 0.10\,\mathrm{m}$:

$$
r_B = \sqrt{0.05^2 + 0.05^2} = \sqrt{0.0050} \approx 0.071\,\mathrm{m} < 0.10\,\mathrm{m}.
$$

This target is also unreachable, lying inside the central dead zone of the annulus where the arm cannot fold tightly enough ($\cos\theta_2 \approx -1.042 < -1$).

**Step 3.** Place the microplate within $0.10$–$0.50\,\mathrm{m}$ of the base, and preferably well away from both boundaries, where radial dexterity and positioning conditioning degrade.

## Limits of this lesson

Dimensions and angles are synthetic. Real arms have more joints, joint stops, dynamics, and compliance; this lesson covers planar geometry only.
