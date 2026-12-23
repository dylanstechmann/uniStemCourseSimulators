# Jacobians, singularities and force mapping

**Status:** original formative instruction with substantial AI assistance. Arms, speeds, forces and damping values are synthetic. This lesson distinguishes three calculations that are often conflated: forward velocity, inverse velocity and the torque associated with a stated endpoint force. Prerequisites are planar kinematics and labeled frames.

## Learning objectives

1. Calculate planar endpoint velocity and check the Jacobian against position differences.
2. Diagnose lost instantaneous motion directions and constrained inverse-velocity demands.
3. Relate endpoint force to joint torque through power without inferring a hardware stall from geometry alone.

## Differentiate the position model

For a planar two-link arm with link lengths $L_1, L_2$, shoulder angle $q_1$, and relative elbow angle $q_2$, differentiating the forward position $\mathbf{p}(\mathbf{q}) = (x, y)^\top$ with respect to time gives the differential kinematics $\mathbf{v} = J(\mathbf{q})\dot{\mathbf{q}}$:

$$
\begin{aligned}
x &= L_1\cos q_1 + L_2\cos(q_1 + q_2), \qquad
y = L_1\sin q_1 + L_2\sin(q_1 + q_2), \\
\begin{bmatrix} \dot{x} \\ \dot{y} \end{bmatrix}
&=
\underbrace{
\begin{bmatrix}
-L_1\sin q_1 - L_2\sin(q_1 + q_2) & -L_2\sin(q_1 + q_2) \\
L_1\cos q_1 + L_2\cos(q_1 + q_2) & L_2\cos(q_1 + q_2)
\end{bmatrix}
}_{J(\mathbf{q})}
\begin{bmatrix} \dot{q}_1 \\ \dot{q}_2 \end{bmatrix}.
\end{aligned}
$$

Joint rates $\dot{q}_1, \dot{q}_2$ are expressed in $\mathrm{rad/s}$; entries of this position Jacobian $J(\mathbf{q})$ carry units of $\mathrm{m/rad}$. Each column $\mathbf{j}_k(\mathbf{q}) = \partial\mathbf{p}/\partial q_k$ represents the endpoint velocity induced by a unit angular rate at joint $k$ while the other joint is locked. The columns superpose linearly at the current pose, so $J(\mathbf{q})$ is a local instantaneous map: holding one frozen Jacobian over a large motion ignores how its columns rotate and scale as $\mathbf{q}$ changes.

A central finite-difference check independently verifies each analytic Jacobian column:

$$
\mathbf{j}_k(\mathbf{q}) \approx \frac{\mathbf{p}(\mathbf{q} + h\mathbf{e}_k) - \mathbf{p}(\mathbf{q} - h\mathbf{e}_k)}{2h} + \mathcal{O}(h^2),
$$

with angular step $h$ in radians. Testing several values of $h$ separates $\mathcal{O}(h^2)$ truncation error from floating-point cancellation error; supplying $h$ in degrees without converting to radians scales the derivative erroneously by $\pi/180$.

## Rank determines the available directions

Evaluating the determinant of $J(\mathbf{q})$ using the angle-difference identity $\sin(q_1 + q_2)\cos q_1 - \cos(q_1 + q_2)\sin q_1 = \sin q_2$ gives

$$
\begin{aligned}
\det J(\mathbf{q})
&= \bigl(-L_1\sin q_1 - L_2\sin(q_1 + q_2)\bigr)\bigl(L_2\cos(q_1 + q_2)\bigr) \\
&\quad - \bigl(-L_2\sin(q_1 + q_2)\bigr)\bigl(L_1\cos q_1 + L_2\cos(q_1 + q_2)\bigr) \\
&= L_1 L_2\bigl(\sin(q_1 + q_2)\cos q_1 - \cos(q_1 + q_2)\sin q_1\bigr) = L_1 L_2 \sin q_2.
\end{aligned}
$$

The determinant vanishes if and only if $q_2 = 0$ (fully extended) or $q_2 = \pm\pi$ (fully folded). At the straight horizontal pose $q_1 = q_2 = 0$, the Jacobian and its right nullspace are

$$
J(0, 0) =
\begin{bmatrix}
0 & 0 \\
L_1 + L_2 & L_2
\end{bmatrix}, \qquad
J(0, 0)\begin{bmatrix} L_2 \\ -(L_1 + L_2) \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}.
$$

Both columns point strictly along $+y$: no finite instantaneous joint rate produces a nonzero $x$-velocity at first order, even though a finite bending motion pulls the tip inward along $-x$ at second order ($\Delta x \approx -\tfrac{1}{2}L_2 (\Delta q_2)^2$). For $L_1 = 0.30\,\mathrm{m}$ and $L_2 = 0.20\,\mathrm{m}$, $J(0, 0) = \begin{bmatrix} 0 & 0 \\ 0.5 & 0.2 \end{bmatrix}$ and the internal joint motion $\dot{\mathbf{q}} \propto (1, -2.5)^\top$ produces zero instantaneous endpoint velocity.

Position reachability and instantaneous velocity conditioning are distinct checks. Near a singularity, a desired velocity along the weak singular direction demands very large joint rates while tangential motion remains well-conditioned. The singular value decomposition (SVD) $J = U\Sigma V^\top$ with singular values $\sigma_{\max} \ge \sigma_{\min} \ge 0$ quantifies directional gain and condition number $\kappa(J) = \sigma_{\max}/\sigma_{\min}$ directly once coordinate units are declared.

## Damping trades motion error for smaller commands

Away from rank loss, the exact inverse $\dot{\mathbf{q}} = J^{-1}\mathbf{v}$ enforces $J\dot{\mathbf{q}} = \mathbf{v}$ regardless of joint-rate limits. Damped least squares (DLS) replaces exact inversion with the regularized quadratic objective

$$
\begin{aligned}
\min_{\dot{\mathbf{q}}} &\;\; \left(\|J\dot{\mathbf{q}} - \mathbf{v}\|_2^2 + \lambda^2 \|\dot{\mathbf{q}}\|_2^2\right) \\
\implies &\;\; (J^\top J + \lambda^2 I)\,\dot{\mathbf{q}}_{\mathrm{DLS}} = J^\top \mathbf{v}, \\
\dot{\mathbf{q}}_{\mathrm{DLS}} &= (J^\top J + \lambda^2 I)^{-1} J^\top \mathbf{v} = J^\top (J J^\top + \lambda^2 I)^{-1}\mathbf{v}.
\end{aligned}
$$

In singular-value coordinates ($J = \sum_i \sigma_i \mathbf{u}_i \mathbf{v}_i^\top$), damping replaces the singular inverse gain $1/\sigma_i$ by a bounded filter factor:

$$
\dot{\mathbf{q}}_{\mathrm{DLS}} = \sum_i \frac{\sigma_i}{\sigma_i^2 + \lambda^2}\,(\mathbf{u}_i^\top \mathbf{v})\,\mathbf{v}_i, \qquad
\text{achieved component} = \frac{\sigma_i^2}{\sigma_i^2 + \lambda^2}\,(\mathbf{u}_i^\top \mathbf{v}).
$$

As $\sigma_i \to 0$, the joint rate stays bounded instead of diverging, at the cost of a nonzero task-velocity residual $\mathbf{v} - J\dot{\mathbf{q}}_{\mathrm{DLS}}$. Damping never invents a missing motion direction. Alternatively, a uniform speed scaler $\dot{\mathbf{q}}_{\mathrm{cmd}} = \alpha\,\dot{\mathbf{q}}$ with $\alpha = \min\!\left(1,\, \dot{q}_{\max}/\max_k |\dot{q}_k|\right)$ preserves the requested Cartesian direction under the frozen linear map while reducing speed, whereas clipping individual joints independently rotates the endpoint velocity away from the desired direction.

## Force mapping follows virtual power

For an endpoint force $\mathbf{F}$ expressed in the same base coordinates as $\mathbf{v}$, equating virtual work $\delta W = \boldsymbol{\tau}^\top \delta\mathbf{q} = \mathbf{F}^\top \delta\mathbf{p} = \mathbf{F}^\top J(\mathbf{q})\,\delta\mathbf{q}$ for every admissible virtual displacement $\delta\mathbf{q}$ yields the static force–torque mapping and power identity:

$$
\boldsymbol{\tau} = J(\mathbf{q})^\top \mathbf{F}, \qquad
P = \boldsymbol{\tau}^\top \dot{\mathbf{q}} = (J^\top \mathbf{F})^\top \dot{\mathbf{q}} = \mathbf{F}^\top (J\dot{\mathbf{q}}) = \mathbf{F}^\top \mathbf{v}.
$$

If $\mathbf{F}$ is the force applied *by the robot* on the environment, then $\boldsymbol{\tau} = J^\top \mathbf{F}$ is the corresponding actuator torque contribution; if $\mathbf{F}_{\mathrm{ext}}$ is an external force acting *on the robot*, the static balancing actuator torque carries the opposite sign ($\boldsymbol{\tau}_{\mathrm{act}} = -J^\top \mathbf{F}_{\mathrm{ext}}$). Always declare the sign convention before interpreting a motor command.

Crucially, $\boldsymbol{\tau} = J^\top \mathbf{F}$ does **not** automatically diverge at a kinematic singularity. For the straight horizontal arm at $q_1 = q_2 = 0$, a purely radial force $\mathbf{F} = (5, 0)^\top\,\mathrm{N}$ has zero moment arm about both ideal joints:

$$
J(0, 0)^\top \begin{bmatrix} 5 \\ 0 \end{bmatrix}
=
\begin{bmatrix} 0 & 0.5 \\ 0 & 0.2 \end{bmatrix}
\begin{bmatrix} 5 \\ 0 \end{bmatrix}
=
\begin{bmatrix} 0 \\ 0 \end{bmatrix}\,\mathrm{N\cdot m}.
$$

The rigid structure bears the axial load internally without demanding infinite static torque. Large inverse-velocity demands near singularity and dynamic acceleration torques along a trajectory are separate physical questions requiring velocity-limit and dynamic-model checks.

## Worked example

Take $L_1 = 0.30\,\mathrm{m}$, $L_2 = 0.20\,\mathrm{m}$ at $q_1 = 0^\circ$, $q_2 = 90^\circ$. Evaluating the Jacobian, determinant, inverse velocity for $\mathbf{v}_d = (-0.01, 0)^\top\,\mathrm{m/s}$, and static force map for $\mathbf{F} = (5, 0)^\top\,\mathrm{N}$:

$$
\begin{aligned}
J(0, 90^\circ) &=
\begin{bmatrix}
-0.2 & -0.2 \\
0.3 & 0
\end{bmatrix}\,\mathrm{m/rad}, \qquad
\det J = (0.30)(0.20)\sin 90^\circ = 0.06\,\mathrm{m^2}, \\
\dot{\mathbf{q}} &= J^{-1}\begin{bmatrix} -0.01 \\ 0 \end{bmatrix}
= \frac{1}{0.06}\begin{bmatrix} 0 & 0.2 \\ -0.3 & -0.2 \end{bmatrix}\begin{bmatrix} -0.01 \\ 0 \end{bmatrix}
= \begin{bmatrix} 0 \\ 0.05 \end{bmatrix}\,\mathrm{rad/s}, \\
\boldsymbol{\tau} &= J^\top \begin{bmatrix} 5 \\ 0 \end{bmatrix}
= \begin{bmatrix} -0.2 & 0.3 \\ -0.2 & 0 \end{bmatrix}\begin{bmatrix} 5 \\ 0 \end{bmatrix}
= \begin{bmatrix} -1.0 \\ -1.0 \end{bmatrix}\,\mathrm{N\cdot m}.
\end{aligned}
$$

Those signed torques represent $J^\top \mathbf{F}$ only, not a complete actuator command including gravity, inertia, or friction.

Now verify virtual power at the same pose with $\dot{\mathbf{q}} = (0.1, 0.2)^\top\,\mathrm{rad/s}$ and $\mathbf{F} = (5, 2)^\top\,\mathrm{N}$:

$$
\begin{aligned}
\mathbf{v} &= J\dot{\mathbf{q}} = \begin{bmatrix} -0.2 & -0.2 \\ 0.3 & 0 \end{bmatrix}\begin{bmatrix} 0.1 \\ 0.2 \end{bmatrix} = \begin{bmatrix} -0.06 \\ 0.03 \end{bmatrix}\,\mathrm{m/s}, \\
\boldsymbol{\tau} &= J^\top\mathbf{F} = \begin{bmatrix} -0.2 & 0.3 \\ -0.2 & 0 \end{bmatrix}\begin{bmatrix} 5 \\ 2 \end{bmatrix} = \begin{bmatrix} -0.4 \\ -1.0 \end{bmatrix}\,\mathrm{N\cdot m}, \\
P_{\mathrm{task}} &= \mathbf{F}^\top\mathbf{v} = (5)(-0.06) + (2)(0.03) = -0.24\,\mathrm{W}, \\
P_{\mathrm{joint}} &= \boldsymbol{\tau}^\top\dot{\mathbf{q}} = (-0.4)(0.1) + (-1.0)(0.2) = -0.24\,\mathrm{W}.
\end{aligned}
$$

Separately, consider a synthetic diagonal Jacobian with weak singular gain $\sigma = 0.01$, requested weak-axis velocity $v = 0.1$, and damping factor $\lambda = 0.05$:

$$
\begin{aligned}
\dot{q}_{\mathrm{exact}} &= \frac{v}{\sigma} = \frac{0.1}{0.01} = 10, \\
\dot{q}_{\mathrm{DLS}} &= \frac{\sigma\,v}{\sigma^2 + \lambda^2} = \frac{(0.01)(0.1)}{0.01^2 + 0.05^2} = \frac{0.001}{0.0026} \approx 0.384615, \\
v_{\mathrm{achieved}} &= \sigma\,\dot{q}_{\mathrm{DLS}} = (0.01)(0.384615) \approx 0.00384615 \ll 0.1.
\end{aligned}
$$

The lower command prevents velocity blow-up by explicitly sacrificing tracking fidelity along the weak direction.

## Common mistakes

Inverting $J$ at rank loss, assuming all task directions degrade equally near a singularity, treating damped least squares as exact velocity tracking, and claiming every singularity requires infinite static joint torque all mislead. Comparing a force expressed in one frame with a velocity expressed in another also breaks consistency. Checking power equality $\boldsymbol{\tau}^\top \dot{\mathbf{q}} = \mathbf{F}^\top \mathbf{v}$ quickly catches frame, transpose, and sign errors.

## Limits of this lesson

The analysis is local, planar, and rigid. It omits actuator dynamics, compliance, collisions, and time-varying constraints. The preserved stall-case checklist broadly mentions amplified velocity/torque demands; this lesson limits that wording to inverse-velocity demands and separately modeled dynamics, not universal divergence of $J^\top \mathbf{F}$. The [Modern Robotics singularity supplement](https://modernrobotics.northwestern.edu/nu-gm-book-resource/5-3-singularities/) is link-only. Original calculations are CC BY 4.0, with no imported assets or qualified review.
