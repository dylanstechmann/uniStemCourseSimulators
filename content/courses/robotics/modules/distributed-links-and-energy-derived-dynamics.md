# Distributed links and energy-derived dynamics

The earlier dynamics reading uses massless links with point masses at the elbow and tool. That model is inspectable and useful, but a rigid rod's center-of-mass translation and body rotation contribute distinct inertia terms. This original foundation derives a separate distributed-link model directly from kinetic and potential energy. It does not silently replace the earlier point-mass parameters or claim either construction describes a physical robot.

## Define the bodies and coordinates

Consider a vertical-plane two-link arm with generalized coordinates $\mathbf{q} = (q_1, q_2)^\top$, generalized velocities $\mathbf{v} = \dot{\mathbf{q}} = (v_1, v_2)^\top$, and generalized accelerations $\mathbf{a} = \ddot{\mathbf{q}} = (a_1, a_2)^\top$. Shoulder angle $q_1$ is measured counterclockwise from horizontal, and elbow angle $q_2$ is measured relative to link $1$. Body $1$ has length $L_1$, mass $m_1$, center-of-mass distance $r_1$ from the shoulder, and center-of-mass rotational inertia $I_1$; body $2$ has $L_2, m_2, r_2, I_2$. Body $1$ rotates at absolute angular rate $\omega_1 = v_1$, while body $2$ rotates at $\omega_2 = v_1 + v_2$.

Define the unit radial and tangent vectors $\mathbf{e}(\theta) = (\cos\theta, \sin\theta)^\top$ and $\mathbf{e}^\perp(\theta) = (-\sin\theta, \cos\theta)^\top$. The center-of-mass positions and velocities are

$$
\begin{aligned}
\mathbf{p}_{c1} &= r_1 \mathbf{e}(q_1), &
\dot{\mathbf{p}}_{c1} &= r_1 v_1\,\mathbf{e}^\perp(q_1), \\
\mathbf{p}_{c2} &= L_1 \mathbf{e}(q_1) + r_2 \mathbf{e}(q_1 + q_2), &
\dot{\mathbf{p}}_{c2} &= L_1 v_1\,\mathbf{e}^\perp(q_1) + r_2(v_1 + v_2)\,\mathbf{e}^\perp(q_1 + q_2).
\end{aligned}
$$

By König's kinetic-energy decomposition, total kinetic energy sums center-of-mass translation and rotation about each body's own center of mass:

$$
K(\mathbf{q}, \mathbf{v}) = \frac{1}{2}m_1\|\dot{\mathbf{p}}_{c1}\|_2^2 + \frac{1}{2}I_1 v_1^2 + \frac{1}{2}m_2\|\dot{\mathbf{p}}_{c2}\|_2^2 + \frac{1}{2}I_2(v_1 + v_2)^2 = \frac{1}{2}\mathbf{v}^\top M(\mathbf{q})\,\mathbf{v}.
$$

Do not add a full pivot inertia ($I_1 + m_1 r_1^2$) on top of the center-of-mass translation term $\tfrac{1}{2}m_1 r_1^2 v_1^2$; that would double-count the parallel-axis contribution. Expanding $\|\dot{\mathbf{p}}_{c2}\|_2^2$ via $\mathbf{e}^\perp(q_1)\cdot\mathbf{e}^\perp(q_1 + q_2) = \cos q_2$ yields the symmetric mass matrix entries:

$$
\begin{aligned}
M_{11}(q_2) &= m_1 r_1^2 + I_1 + m_2\bigl(L_1^2 + r_2^2 + 2L_1 r_2 \cos q_2\bigr) + I_2, \\
M_{12}(q_2) &= M_{21}(q_2) = m_2\bigl(r_2^2 + L_1 r_2 \cos q_2\bigr) + I_2, \\
M_{22} &= m_2 r_2^2 + I_2.
\end{aligned}
$$

With downward gravity of magnitude $g$, the gravitational potential energy $U(\mathbf{q})$ and static compensation-torque gradient $\mathbf{G}(\mathbf{q}) = \nabla_{\mathbf{q}} U$ (opposite the generalized gravitational force $-\mathbf{G}$) are

$$
\begin{aligned}
U(\mathbf{q}) &= (m_1 r_1 + m_2 L_1)\,g\sin q_1 + m_2 r_2 g\sin(q_1 + q_2), \\
\mathbf{G}(\mathbf{q}) &=
\begin{bmatrix}
(m_1 r_1 + m_2 L_1)\,g\cos q_1 + m_2 r_2 g\cos(q_1 + q_2) \\
m_2 r_2 g\cos(q_1 + q_2)
\end{bmatrix}.
\end{aligned}
$$

## A normalized physical-unit example

Stipulate two uniform slender rods, each with $L_1 = L_2 = 1\,\mathrm{m}$, $m_1 = m_2 = 1\,\mathrm{kg}$, $r_1 = r_2 = \tfrac{1}{2}\,\mathrm{m}$, and center-of-mass rotational inertia $I_1 = I_2 = \tfrac{1}{12}m L^2 = \tfrac{1}{12}\,\mathrm{kg\cdot m^2}$. Stipulate an invented normalized teaching gravity $g = 1\,\mathrm{m/s^2}$ rather than Earth's gravity. Substituting into $M(\mathbf{q})$ and $U(\mathbf{q})$ yields

$$
\begin{aligned}
M(\mathbf{q}) &=
\begin{bmatrix}
\dfrac{5}{3} + \cos q_2 & \dfrac{1}{3} + \dfrac{1}{2}\cos q_2 \\[8pt]
\dfrac{1}{3} + \dfrac{1}{2}\cos q_2 & \dfrac{1}{3}
\end{bmatrix}\,\mathrm{kg\cdot m^2}, \\
U(\mathbf{q}) &= \frac{3}{2}\sin q_1 + \frac{1}{2}\sin(q_1 + q_2)\,\mathrm{J}, \qquad
\mathbf{G}(\mathbf{q}) =
\begin{bmatrix}
\dfrac{3}{2}\cos q_1 + \dfrac{1}{2}\cos(q_1 + q_2) \\[8pt]
\dfrac{1}{2}\cos(q_1 + q_2)
\end{bmatrix}\,\mathrm{N\cdot m}.
\end{aligned}
$$

Applying the Euler–Lagrange equations to $\mathcal{L} = K - U$ derives the coupled equations of motion $M(\mathbf{q})\mathbf{a} + \mathbf{h}(\mathbf{q}, \mathbf{v}) + \mathbf{G}(\mathbf{q}) = \boldsymbol{\tau}$:

$$
\begin{aligned}
\frac{d}{dt}\!\left(\frac{\partial K}{\partial v_i}\right) - \frac{\partial K}{\partial q_i} + \frac{\partial U}{\partial q_i} &= \tau_i, \\
h_1(\mathbf{q}, \mathbf{v}) &= -\frac{1}{2}\sin q_2\,\bigl(2v_1 v_2 + v_2^2\bigr), \qquad
h_2(\mathbf{q}, \mathbf{v}) = +\frac{1}{2}\sin q_2\,v_1^2.
\end{aligned}
$$

Derive these terms directly from the energy derivatives. They differ from a point-mass model even when link lengths and total masses match, and at nonzero velocities $\mathbf{h}$ can dominate even when joint acceleration $\mathbf{a}$ is small.

## Worked nonzero-rate torque

Evaluate the uniform-rod model at $\mathbf{q} = (0, \pi/2)$, $\mathbf{v} = (1, 2)^\top\,\mathrm{rad/s}$, and requested acceleration $\mathbf{a} = (1, 0)^\top\,\mathrm{rad/s^2}$ (where $\cos(\pi/2) = 0$ and $\sin(\pi/2) = 1$):

$$
\begin{aligned}
M\!\left(0, \frac{\pi}{2}\right) &= \begin{bmatrix} 5/3 & 1/3 \\ 1/3 & 1/3 \end{bmatrix}\,\mathrm{kg\cdot m^2}, \qquad
M\mathbf{a} = \begin{bmatrix} 5/3 \\ 1/3 \end{bmatrix}\,\mathrm{N\cdot m}, \\
\mathbf{h} &= \begin{bmatrix} -\tfrac{1}{2}(4 + 4) \\ +\tfrac{1}{2}(1) \end{bmatrix} = \begin{bmatrix} -4 \\ 1/2 \end{bmatrix}\,\mathrm{N\cdot m}, \qquad
\mathbf{G} = \begin{bmatrix} 3/2 \\ 0 \end{bmatrix}\,\mathrm{N\cdot m}, \\
\boldsymbol{\tau} &= M\mathbf{a} + \mathbf{h} + \mathbf{G}
= \begin{bmatrix} 5/3 - 4 + 3/2 \\ 1/3 + 1/2 + 0 \end{bmatrix}
= \begin{bmatrix} -5/6 \\ +5/6 \end{bmatrix}\,\mathrm{N\cdot m}.
\end{aligned}
$$

The negative shoulder torque ($-\tfrac{5}{6}\,\mathrm{N\cdot m}$) is fully consistent with the supplied moving state because the large negative Coriolis/centrifugal term ($-4\,\mathrm{N\cdot m}$) outweighs the positive inertial and gravity contributions; replacing signed components with positive magnitudes would solve a completely different problem. At this instant, the mechanical energy is

$$
\begin{aligned}
K &= \frac{1}{2}\begin{bmatrix} 1 & 2 \end{bmatrix}
\begin{bmatrix} 5/3 & 1/3 \\ 1/3 & 1/3 \end{bmatrix}
\begin{bmatrix} 1 \\ 2 \end{bmatrix}
= \frac{1}{2}\!\left(\frac{5}{3} + \frac{4}{3} + \frac{4}{3}\right) = \frac{13}{6}\,\mathrm{J}, \\
U &= \frac{3}{2}\sin 0 + \frac{1}{2}\sin\frac{\pi}{2} = \frac{1}{2}\,\mathrm{J}, \qquad
E = K + U = \frac{13}{6} + \frac{1}{2} = \frac{8}{3}\,\mathrm{J}.
\end{aligned}
$$

A static holding calculation would omit both inertial coupling and velocity-product torque.

## Distinct rehearsal and a singular endpoint map

Evaluate the uniform rods at the straight vertical posture $\mathbf{q} = (\pi/2, 0)$ with $\mathbf{v} = (1, -1)^\top\,\mathrm{rad/s}$:

$$
\begin{aligned}
M\!\left(\frac{\pi}{2}, 0\right) &= \begin{bmatrix} 8/3 & 5/6 \\ 5/6 & 1/3 \end{bmatrix}\,\mathrm{kg\cdot m^2}, \qquad
\det M\!\left(\frac{\pi}{2}, 0\right) = \frac{8}{9} - \frac{25}{36} = \frac{7}{36}\,\mathrm{kg^2\cdot m^4}, \\
K &= \frac{1}{2}\!\left(\frac{8}{3}(1)^2 + 2\left(\frac{5}{6}\right)(1)(-1) + \frac{1}{3}(-1)^2\right) = \frac{1}{2}\!\left(\frac{8 - 5 + 1}{3}\right) = \frac{2}{3}\,\mathrm{J}, \\
U &= \frac{3}{2}\sin\frac{\pi}{2} + \frac{1}{2}\sin\frac{\pi}{2} = 2\,\mathrm{J}.
\end{aligned}
$$

Although the endpoint position Jacobian is singular at $q_2 = 0$, the distributed-body mass matrix remains strictly positive definite: endpoint rank and joint kinetic energy are distinct linear maps.

For a separate rehearsal state at $\mathbf{q} = (0, \pi/2)$, $\mathbf{v} = (1, -1)^\top\,\mathrm{rad/s}$, and $\mathbf{a} = (0, 2)^\top\,\mathrm{rad/s^2}$:

$$
\begin{aligned}
M\mathbf{a} &= \begin{bmatrix} 5/3 & 1/3 \\ 1/3 & 1/3 \end{bmatrix}\begin{bmatrix} 0 \\ 2 \end{bmatrix} = \begin{bmatrix} 2/3 \\ 2/3 \end{bmatrix}\,\mathrm{N\cdot m}, \qquad
\mathbf{h} = \begin{bmatrix} -\tfrac{1}{2}(-2 + 1) \\ +\tfrac{1}{2}(1) \end{bmatrix} = \begin{bmatrix} 1/2 \\ 1/2 \end{bmatrix}\,\mathrm{N\cdot m}, \\
\boldsymbol{\tau} &= M\mathbf{a} + \mathbf{h} + \mathbf{G}
= \begin{bmatrix} 2/3 + 1/2 + 3/2 \\ 2/3 + 1/2 + 0 \end{bmatrix}
= \begin{bmatrix} 8/3 \\ 7/6 \end{bmatrix}\,\mathrm{N\cdot m}.
\end{aligned}
$$

Keep each rehearsal state distinct; carrying $M$ or $\mathbf{G}$ from another posture changes the answer.

Expanding $\det M(q_2)$ symbolically establishes global positive definiteness across every posture of the uniform-rod model:

$$
\begin{aligned}
M_{11}(q_2) &= \frac{5}{3} + \cos q_2 \ge \frac{5}{3} - 1 = \frac{2}{3} > 0, \\
\det M(q_2) &= \left(\frac{5}{3} + \cos q_2\right)\!\left(\frac{1}{3}\right) - \left(\frac{1}{3} + \frac{1}{2}\cos q_2\right)^2
= \frac{4}{9} - \frac{1}{4}\cos^2 q_2 \ge \frac{4}{9} - \frac{1}{4} = \frac{7}{36} > 0.
\end{aligned}
$$

These global inequalities provide a clean runtime sanity check along long numerical trajectories: a negative determinant under these parameters immediately exposes a formula, unit, or numerical bug. Mathematical positivity of an ideal model does not, however, identify a physical robot's true inertia.

## Close an energy ledger

Differentiating $K = \tfrac{1}{2}\mathbf{v}^\top M(\mathbf{q})\mathbf{v}$ and $U(\mathbf{q})$ along any smooth trajectory gives the exact work–energy power balance:

$$
\begin{aligned}
\frac{dK}{dt} &= \mathbf{v}^\top M\mathbf{a} + \frac{1}{2}\mathbf{v}^\top \dot{M}\mathbf{v}, \qquad
\mathbf{v}^\top \mathbf{h} = \frac{1}{2}\mathbf{v}^\top \dot{M}\mathbf{v}, \\
\boldsymbol{\tau}^\top \mathbf{v} &= \mathbf{v}^\top(M\mathbf{a} + \mathbf{h} + \mathbf{G}) = \frac{d}{dt}(K + U), \\
\int_{t_0}^{t_1} \boldsymbol{\tau}(t)^\top \mathbf{v}(t)\,dt &= \bigl(K(t_1) + U(t_1)\bigr) - \bigl(K(t_0) + U(t_0)\bigr).
\end{aligned}
$$

Verify this identity both symbolically and by numerical quadrature refinement along a periodic trajectory (where net work over one full period closes to zero). Instantaneous power $\boldsymbol{\tau}^\top \mathbf{v}$ can be positive or negative; signed net mechanical work differs fundamentally from an integral of absolute torque magnitudes.

[MIT OCW 2.12 Fall 2005 syllabus/calendar](https://ocw.mit.edu/courses/2-12-introduction-to-robotics-fall-2005/pages/syllabus/) lectures 17–19 and the [Modern Robotics mass-matrix supplement](https://modernrobotics.northwestern.edu/nu-gm-book-resource/8-1-3-understanding-the-mass-matrix/) are link-only scope/concept references. All derivations and values are original and AI-assisted; no source example or diagram is imported. Friction, rotor/drivetrain coupling, flexible bodies, and real identification remain omitted. The package stays partial and unreviewed.
