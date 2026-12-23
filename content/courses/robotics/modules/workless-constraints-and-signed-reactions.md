# Workless constraints and signed reactions

A position or force target does not replace the equations of constrained motion. An ideal stationary constraint redirects acceleration through a reaction force that does zero instantaneous work at every compatible velocity. A unilateral wall additionally imposes a nonadhesive sign condition on that reaction. This original foundation develops both principles with small prescribed mass matrices and a separate curved-constraint example. These are mathematical constructions, not measured contact conditions or a hardware-control procedure.

## Differentiate the actual constraint

For a smooth holonomic equality constraint $\mathbf{b}(\mathbf{q}) = \mathbf{0}$ with Jacobian $A(\mathbf{q}) = \partial \mathbf{b}/\partial \mathbf{q}$, differentiating once and twice in time gives the velocity and acceleration compatibility equations:

$$
\begin{aligned}
\mathbf{b}(\mathbf{q}) &= \mathbf{0}, \\
\dot{\mathbf{b}} &= A(\mathbf{q})\,\mathbf{v} = \mathbf{0}, \\
\ddot{\mathbf{b}} &= A(\mathbf{q})\,\mathbf{a} + \dot{A}(\mathbf{q}, \mathbf{v})\,\mathbf{v} = \mathbf{0}.
\end{aligned}
$$

Even when velocity $\mathbf{v}$ is instantaneously tangent to the constraint ($A\mathbf{v} = \mathbf{0}$), the curvature acceleration term $\dot{A}\mathbf{v}$ need not vanish on a curved surface. Compatible initial position and velocity ($\mathbf{b}(\mathbf{q}_0) = \mathbf{0}$, $A(\mathbf{q}_0)\mathbf{v}_0 = \mathbf{0}$) are required; enforcing the acceleration equation alone cannot close an initial gap or resolve an impact.

Coupling constrained dynamics $M\mathbf{a} = \boldsymbol{\tau} + A^\top \boldsymbol{\lambda}$ (where $\boldsymbol{\tau}$ collects all other declared generalized inputs) with $A\mathbf{a} = -\dot{A}\mathbf{v}$ forms the saddle-point block system:

$$
\begin{pmatrix} M & -A^\top \\ A & \mathbf{0} \end{pmatrix}
\begin{pmatrix} \mathbf{a} \\ \boldsymbol{\lambda} \end{pmatrix}
=
\begin{pmatrix} \boldsymbol{\tau} \\ -\dot{A}\mathbf{v} \end{pmatrix}.
$$

When $M$ is symmetric positive definite and $A$ has full row rank, substituting $\mathbf{a} = M^{-1}(\boldsymbol{\tau} + A^\top \boldsymbol{\lambda})$ into $A\mathbf{a} = -\dot{A}\mathbf{v}$ yields the Schur-complement equation for the Lagrange multipliers $\boldsymbol{\lambda}$:

$$
\begin{aligned}
\bigl(A M^{-1} A^\top\bigr)\,\boldsymbol{\lambda} &= -\dot{A}\mathbf{v} - A M^{-1}\boldsymbol{\tau}, \\
\boldsymbol{\lambda} &= -\bigl(A M^{-1} A^\top\bigr)^{-1}\!\left(\dot{A}\mathbf{v} + A M^{-1}\boldsymbol{\tau}\right).
\end{aligned}
$$

Under full row rank of $A$, the Delassus compliance matrix $W = A M^{-1} A^\top$ is symmetric positive definite and invertible. Redundant constraint rows (for example, duplicating $\begin{pmatrix} 1 & 0 \end{pmatrix}$ twice) make $W$ singular ($\det W = 0$); neither blind matrix inversion nor higher floating-point precision restores missing rank.

## Workless does not mean dynamically irrelevant

For every compatible velocity ($A\mathbf{v} = \mathbf{0}$), the instantaneous mechanical power delivered by the ideal constraint reaction $\mathbf{f}_{\mathrm{react}} = A^\top \boldsymbol{\lambda}$ vanishes identically:

$$
P_{\mathrm{react}} = (A^\top \boldsymbol{\lambda})^\top \mathbf{v} = \boldsymbol{\lambda}^\top (A\mathbf{v}) = 0.
$$

Zero power never implies zero dynamical effect: the reaction redirects acceleration along the constraint tangent while forbidding normal penetration, without storing or dissipating energy in this ideal model. Friction, moving walls, contact compliance, and impact impulses require separate constitutive laws.

For a single unit-normal constraint at rest, the scalar normal mobility $w_n$ and local effective normal mass $m_{\mathrm{eff}}$ are reciprocals:

$$
w_n = A M^{-1} A^\top > 0, \qquad m_{\mathrm{eff}} = \frac{1}{w_n} = \bigl(A M^{-1} A^\top\bigr)^{-1}.
$$

Both depend on $M$, the constraint direction, and coordinate scaling: rescaling $A \mapsto \alpha A$ multiplies $w_n$ by $\alpha^2$ and divides $\lambda$ by $\alpha$, so declare normal normalization explicitly before attaching physical force or mass units.

## A flat-wall worked example

Stipulate $M = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ in generalized mass units with a unilateral flat wall $q_1 \ge 0$. At the compatible boundary $q_1 = v_1 = 0$, take inward-allowed normal $A = \begin{pmatrix} 1 & 0 \end{pmatrix}$ ($\dot{A} = \mathbf{0}$), so $\lambda \ge 0$ pushes into the permitted region $q_1 \ge 0$. For input $\boldsymbol{\tau} = (-3, 1)^\top$, compare the constrained block solution against the unconstrained free acceleration $\mathbf{a}_{\mathrm{free}} = M^{-1}\boldsymbol{\tau}$:

$$
\begin{aligned}
\text{Active constraint } (a_1 = 0): &\quad
\begin{cases}
2(0) + 1(a_2) = -3 + \lambda, \\
1(0) + 2(a_2) = 1
\end{cases}
\implies a_2 = 0.5, \quad \lambda = 3.5 > 0, \\
\text{Free acceleration:} &\quad
\mathbf{a}_{\mathrm{free}} = M^{-1}\boldsymbol{\tau}
= \frac{1}{3}\begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}\begin{pmatrix} -3 \\ 1 \end{pmatrix}
= \begin{pmatrix} -7/3 \\ 5/3 \end{pmatrix}.
\end{aligned}
$$

Without the wall, $a_{1,\mathrm{free}} = -\tfrac{7}{3} < 0$ would penetrate $q_1 < 0$. The positive compressive reaction $\lambda = 3.5$ blocks penetration while simultaneously reducing the coupled tangential acceleration from $\tfrac{5}{3}$ to $0.5$, even though its instantaneous power $\lambda v_1 = 0$ vanishes.

## Distinct rehearsal and release

For the rehearsal, take $M = \begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix}$ ($\det M = 5$), the same flat wall $A = \begin{pmatrix} 1 & 0 \end{pmatrix}$, and input $\boldsymbol{\tau} = (-4, 2)^\top$:

$$
\begin{aligned}
M^{-1} &= \frac{1}{5}\begin{pmatrix} 2 & -1 \\ -1 & 3 \end{pmatrix}, \qquad
w_n = A M^{-1} A^\top = \frac{2}{5}, \qquad
m_{\mathrm{eff}} = \frac{1}{w_n} = \frac{5}{2}, \\
\mathbf{a}_{\mathrm{free}} &= M^{-1}\begin{pmatrix} -4 \\ 2 \end{pmatrix} = \begin{pmatrix} -2 \\ 2 \end{pmatrix}, \qquad
\lambda = -m_{\mathrm{eff}}\,a_{1,\mathrm{free}} = -\frac{5}{2}(-2) = 5 > 0, \\
\mathbf{a}_{\mathrm{active}} &= \begin{pmatrix} 0 \\ 1 \end{pmatrix} \qquad \bigl(M\mathbf{a}_{\mathrm{active}} = (1, 2)^\top = (-4, 2)^\top + (5, 0)^\top\bigr).
\end{aligned}
$$

Now change the input on the same matrix to $\boldsymbol{\tau} = (4, 2)^\top$. Testing the equality multiplier against the unilateral complementarity conditions ($a_1 \ge 0$, $\lambda \ge 0$, $a_1 \lambda = 0$) rules out sticking contact and selects release:

$$
\begin{aligned}
\text{Trial equality:} &\quad 2a_2 = 2 \implies a_2 = 1, \quad \lambda = a_2 - 4 = -3 < 0 \quad (\text{inadmissible tension}), \\
\text{Release } (\lambda = 0): &\quad \mathbf{a}_{\mathrm{rel}} = M^{-1}\begin{pmatrix} 4 \\ 2 \end{pmatrix}
= \frac{1}{5}\begin{pmatrix} 8 - 2 \\ -4 + 6 \end{pmatrix}
= \begin{pmatrix} 6/5 \\ 2/5 \end{pmatrix} = \begin{pmatrix} 1.2 \\ 0.4 \end{pmatrix}.
\end{aligned}
$$

A nonadhesive unilateral wall cannot pull the body back with $\lambda = -3$; releasing contact yields $a_1 = 1.2 > 0$ moving cleanly into the permitted half-space $q_1 > 0$. By contrast, a bilateral guide rail could sustain $\lambda = -3$; the unilateral wall assumption creates the sign restriction. This branch logic applies strictly at an instant with $q_1 = v_1 = 0$ and does not replace a full complementarity time-stepper or impact law.

## Curvature supplies an acceleration term

Consider a separate unit-mass Cartesian particle ($M = I_2$, $\boldsymbol{\tau} = \mathbf{0}$) moving along the inside of a unit circle $b(\mathbf{q}) = \tfrac{1}{2}(1 - \mathbf{q}^\top \mathbf{q}) = 0$ with inward normal $A(\mathbf{q}) = \nabla b = -\mathbf{q}^\top$ and $\dot{A} = -\mathbf{v}^\top$. At $\mathbf{q} = (1, 0)^\top$ and tangent velocity $\mathbf{v} = (0, 2)^\top$:

$$
\begin{aligned}
A\mathbf{v} &= -\mathbf{q}^\top \mathbf{v} = 0, \qquad
\dot{A}\mathbf{v} = -\mathbf{v}^\top \mathbf{v} = -\|\mathbf{v}\|_2^2 = -4, \\
A\mathbf{a} &= -\dot{A}\mathbf{v} = +4 \implies -\begin{pmatrix} 1 & 0 \end{pmatrix}\begin{pmatrix} a_x \\ a_y \end{pmatrix} = 4 \implies a_x = -4, \\
\lambda &= -\bigl(A I_2 A^\top\bigr)^{-1}(\dot{A}\mathbf{v}) = +4, \qquad
\mathbf{f}_{\mathrm{react}} = A^\top \lambda = \begin{pmatrix} -4 \\ 0 \end{pmatrix}, \qquad
P_{\mathrm{react}} = \mathbf{f}_{\mathrm{react}}^\top \mathbf{v} = 0.
\end{aligned}
$$

Dropping $\dot{A}\mathbf{v}$ would erroneously predict $a_x = 0$ and launch the particle off the circle. The inward centripetal reaction ($\lambda = 4$) remains orthogonal to $\mathbf{v}$ and does zero work: curvature acceleration is a geometric necessity, not energy dissipation. This point-particle construction is separate from the frozen-matrix wall and does not claim an entire manipulator behaves as a unit mass.

## Verify and bound the conclusion

Retain the original equations of motion, normal orientation, constraint row rank, initial compatibility, multiplier sign, and active-versus-released branch checks. Along an integrated trajectory, monitor constraint drift $\|\mathbf{b}(\mathbf{q}(t))\|$, energy balance, and time-step refinement separately: projecting position back onto the surface at each step alters the numerical integrator and does not by itself validate the differential equations.

[Modern Robotics 8.7 Constrained Dynamics](https://modernrobotics.northwestern.edu/nu-gm-book-resource/8-7-constrained-dynamics/) and [MIT OCW 2.12 Fall 2005 syllabus/calendar](https://ocw.mit.edu/courses/2-12-introduction-to-robotics-fall-2005/pages/syllabus/) provide link-only constrained/hybrid-control scope. All examples are original and AI-assisted; no source circuit, mechanism diagram, exercise, or data is imported. General contact/friction/impact solvers and physical validation remain outside this selected treatment. The course stays partial and unreviewed.
