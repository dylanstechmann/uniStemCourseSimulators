# Mass matrix, gravity and energy ledgers

**Status:** original formative instruction with substantial AI assistance. Point masses, links and torques are synthetic. This lesson adds a small dynamic model to the geometric arm, so a feasible position is no longer confused with a feasible acceleration. It is not a hardware sizing specification.

## Learning objectives

1. Calculate kinetic energy and acceleration torque from a symmetric mass matrix.
2. Separate gravity, velocity-product and endpoint-force terms with explicit sign conventions.
3. Check a dynamic model through energy and distinguish joint inertia from singular task-space inertia.

## Declare a deliberately simple mechanical model

Consider a two-link arm moving in a vertical plane with shoulder angle $q_1$ measured counterclockwise from horizontal and elbow angle $q_2$ relative to link $1$. Massless rigid links have lengths $L_1 = 0.30\,\mathrm{m}$ and $L_2 = 0.20\,\mathrm{m}$. Point mass $m_1 = 1\,\mathrm{kg}$ sits at the elbow and $m_2 = 0.5\,\mathrm{kg}$ sits at the endpoint. Rotor inertia, friction, and distributed link inertia are omitted here, and gravity acts downward ($-y$) with $g = 9.81\,\mathrm{m/s^2}$.

The elbow velocity has squared speed $\|\mathbf{v}_1\|_2^2 = L_1^2 \dot{q}_1^2$, and the endpoint velocity $\mathbf{v}_2 = J(\mathbf{q})\dot{\mathbf{q}}$ has squared speed

$$
\begin{aligned}
\|\mathbf{v}_2\|_2^2
&= \bigl(-L_1\sin q_1\,\dot{q}_1 - L_2\sin(q_1 + q_2)\,(\dot{q}_1 + \dot{q}_2)\bigr)^2
 + \bigl(L_1\cos q_1\,\dot{q}_1 + L_2\cos(q_1 + q_2)\,(\dot{q}_1 + \dot{q}_2)\bigr)^2 \\
&= L_1^2\dot{q}_1^2 + L_2^2(\dot{q}_1 + \dot{q}_2)^2 + 2L_1L_2\cos q_2\,\dot{q}_1(\dot{q}_1 + \dot{q}_2).
\end{aligned}
$$

Collecting total kinetic energy $K = \tfrac{1}{2}m_1\|\mathbf{v}_1\|_2^2 + \tfrac{1}{2}m_2\|\mathbf{v}_2\|_2^2 = \tfrac{1}{2}\dot{\mathbf{q}}^\top M(\mathbf{q})\dot{\mathbf{q}}$ yields the symmetric joint-space mass matrix directly:

$$
\begin{aligned}
M(\mathbf{q}) &=
\begin{bmatrix}
M_{11}(q_2) & M_{12}(q_2) \\
M_{12}(q_2) & M_{22}
\end{bmatrix}, \\
M_{11}(q_2) &= m_1 L_1^2 + m_2\!\left(L_1^2 + L_2^2 + 2L_1L_2\cos q_2\right), \\
M_{12}(q_2) &= M_{21}(q_2) = m_2\!\left(L_2^2 + L_1L_2\cos q_2\right), \\
M_{22} &= m_2 L_2^2.
\end{aligned}
$$

The off-diagonal terms $M_{12} = M_{21}$ couple the joints: accelerating one joint induces inertial reaction torque at the other. Dropping off-diagonal entries requires explicit justification rather than silent convenience.

## Positive energy is a useful model check

Because $M(\mathbf{q})$ defines the quadratic kinetic energy $K = \tfrac{1}{2}\dot{\mathbf{q}}^\top M(\mathbf{q})\dot{\mathbf{q}}$, it is symmetric ($M^\top = M$). For positive masses and lengths, direct expansion gives

$$
\begin{aligned}
M_{11}(q_2) &= m_1 L_1^2 + m_2\!\left(L_1^2 + L_2^2 + 2L_1L_2\cos q_2\right) \ge m_1 L_1^2 + m_2(L_1 - L_2)^2 > 0, \\
\det M(\mathbf{q}) &= M_{11}M_{22} - M_{12}^2 = m_1 m_2 L_1^2 L_2^2 + m_2^2 L_1^2 L_2^2 \sin^2 q_2 > 0.
\end{aligned}
$$

By Sylvester's criterion, $M(\mathbf{q})$ is strictly positive definite at every posture. Evaluating our synthetic parameters at the bent pose $q_2 = 90^\circ$ and the kinematically singular straight pose $q_2 = 0^\circ$ gives:

$$
\begin{aligned}
M(90^\circ) &= \begin{bmatrix} 0.155 & 0.020 \\ 0.020 & 0.020 \end{bmatrix}\,\mathrm{kg\cdot m^2}, \qquad
\det M(90^\circ) = (0.155)(0.020) - (0.020)^2 = 0.0027\,\mathrm{kg^2\cdot m^4}, \\
M(0^\circ) &= \begin{bmatrix} 0.215 & 0.050 \\ 0.050 & 0.020 \end{bmatrix}\,\mathrm{kg\cdot m^2}, \qquad
\det M(0^\circ) = (0.215)(0.020) - (0.050)^2 = 0.0018\,\mathrm{kg^2\cdot m^4}.
\end{aligned}
$$

At $q_2 = 0^\circ$, the endpoint Jacobian $J$ loses rank ($\det J = 0$), yet $M(0^\circ)$ remains strictly positive definite because the elbow mass $m_1$ moves independently of the endpoint degeneracy and guarantees $K > 0$ for every $\dot{\mathbf{q}} \neq \mathbf{0}$. A kinematic singularity does not imply a singular joint-space mass matrix.

## Gravity follows the potential-energy gradient

Setting zero potential energy at horizontal links ($y_1 = y_2 = 0$), the gravitational potential energy $U(\mathbf{q}) = m_1 g y_1 + m_2 g y_2$ and its gradient $\mathbf{G}(\mathbf{q}) = \nabla_{\mathbf{q}} U$ are

$$
\begin{aligned}
U(\mathbf{q}) &= (m_1 + m_2)g L_1 \sin q_1 + m_2 g L_2 \sin(q_1 + q_2), \\
G_1(\mathbf{q}) &= \frac{\partial U}{\partial q_1} = (m_1 + m_2)g L_1 \cos q_1 + m_2 g L_2 \cos(q_1 + q_2), \\
G_2(\mathbf{q}) &= \frac{\partial U}{\partial q_2} = m_2 g L_2 \cos(q_1 + q_2).
\end{aligned}
$$

Here $\mathbf{G}(\mathbf{q})$ is the actuator compensation torque required to hold static equilibrium against gravity; the generalized gravitational force itself is $-\mathbf{G}(\mathbf{q})$.

Applying the Euler–Lagrange equations to the Lagrangian $\mathcal{L}(\mathbf{q}, \dot{\mathbf{q}}) = K(\mathbf{q}, \dot{\mathbf{q}}) - U(\mathbf{q})$ yields the manipulator equation of motion:

$$
\begin{aligned}
\frac{d}{dt}\!\left(\frac{\partial \mathcal{L}}{\partial \dot{q}_i}\right) - \frac{\partial \mathcal{L}}{\partial q_i} &= \tau_i + \bigl(J^\top \mathbf{F}_{\mathrm{external}}\bigr)_i, \\
M(\mathbf{q})\ddot{\mathbf{q}} + \mathbf{h}(\mathbf{q}, \dot{\mathbf{q}}) + \mathbf{G}(\mathbf{q}) &= \boldsymbol{\tau} + J(\mathbf{q})^\top \mathbf{F}_{\mathrm{external}},
\end{aligned}
$$

where $\boldsymbol{\tau}$ is the generalized actuator torque, $\mathbf{F}_{\mathrm{external}}$ is an external force acting on the endpoint, and the Coriolis/centrifugal velocity-product vector $\mathbf{h}(\mathbf{q}, \dot{\mathbf{q}})$ is

$$
\begin{aligned}
h_1(\mathbf{q}, \dot{\mathbf{q}}) &= -m_2 L_1 L_2 \sin q_2\,\bigl(2\dot{q}_1\dot{q}_2 + \dot{q}_2^2\bigr), \\
h_2(\mathbf{q}, \dot{\mathbf{q}}) &= +m_2 L_1 L_2 \sin q_2\,\dot{q}_1^2.
\end{aligned}
$$

Notice that $\mathbf{h}$ vanishes at rest ($\dot{\mathbf{q}} = \mathbf{0}$) and at straight/folded poses ($\sin q_2 = 0$), but is generally nonzero during motion. Because signed inertial, velocity-product, and gravity terms can either reinforce or oppose one another, a dynamic simulation must combine their exact signed equations rather than summing scalar magnitudes indiscriminately.

## Energy exposes missing dynamics

With zero friction and $\mathbf{F}_{\mathrm{external}} = \mathbf{0}$, differentiating total mechanical energy $E = K + U$ along any trajectory uses the passivity identity $\dot{\mathbf{q}}^\top \mathbf{h} = \tfrac{1}{2}\dot{\mathbf{q}}^\top \dot{M}\dot{\mathbf{q}}$:

$$
\begin{aligned}
\frac{d}{dt}(K + U)
&= \dot{\mathbf{q}}^\top M\ddot{\mathbf{q}} + \frac{1}{2}\dot{\mathbf{q}}^\top \dot{M}\dot{\mathbf{q}} + \dot{\mathbf{q}}^\top \mathbf{G} \\
&= \dot{\mathbf{q}}^\top \bigl(M\ddot{\mathbf{q}} + \mathbf{h} + \mathbf{G}\bigr) = \boldsymbol{\tau}^\top \dot{\mathbf{q}}.
\end{aligned}
$$

Checking $\frac{d}{dt}(K + U) = \boldsymbol{\tau}^\top \dot{\mathbf{q}}$ across multiple postures and nonzero velocities immediately exposes sign errors in $\mathbf{G}$ or missing velocity-product terms in $\mathbf{h}$.

When $J(\mathbf{q})$ is square and invertible, reflecting kinetic energy $K = \tfrac{1}{2}\mathbf{v}^\top \Lambda(\mathbf{q})\mathbf{v}$ into task space defines the operational-space apparent inertia

$$
\Lambda(\mathbf{q}) = J(\mathbf{q})^{-\top} M(\mathbf{q}) J(\mathbf{q})^{-1}.
$$

Near a kinematic singularity, $\Lambda(\mathbf{q})$ grows large along the weak motion direction because accelerating the tip along that direction requires amplified joint accelerations, and $\Lambda(\mathbf{q})$ is undefined at exact rank loss. That behavior is completely distinct from the static force map $J^\top \mathbf{F}$, which stays finite for finite $J$ and $\mathbf{F}$.

## Worked example

At $q_1 = 0^\circ$, $q_2 = 90^\circ$ and rest ($\dot{\mathbf{q}} = \mathbf{0}$), evaluate gravity compensation and the actuator torque required for $\ddot{\mathbf{q}} = (1, 0)^\top\,\mathrm{rad/s^2}$:

$$
\begin{aligned}
\mathbf{G}(0, 90^\circ) &= \begin{bmatrix} (1.0 + 0.5)(9.81)(0.30)\cos 0^\circ + (0.5)(9.81)(0.20)\cos 90^\circ \\ (0.5)(9.81)(0.20)\cos 90^\circ \end{bmatrix}
= \begin{bmatrix} 4.4145 \\ 0 \end{bmatrix}\,\mathrm{N\cdot m}, \\
M(90^\circ)\ddot{\mathbf{q}} &= \begin{bmatrix} 0.155 & 0.020 \\ 0.020 & 0.020 \end{bmatrix}\begin{bmatrix} 1 \\ 0 \end{bmatrix}
= \begin{bmatrix} 0.155 \\ 0.020 \end{bmatrix}\,\mathrm{N\cdot m}, \\
\boldsymbol{\tau} &= M\ddot{\mathbf{q}} + \mathbf{G} = \begin{bmatrix} 4.5695 \\ 0.020 \end{bmatrix}\,\mathrm{N\cdot m}.
\end{aligned}
$$

Even though the elbow does not accelerate ($\ddot{q}_2 = 0$) and has zero gravity load ($G_2 = 0$), the inertial coupling $M_{21}\ddot{q}_1 = 0.020\,\mathrm{N\cdot m}$ requires nonzero elbow torque.

At the same posture with nonzero rates $\dot{\mathbf{q}} = (1, 2)^\top\,\mathrm{rad/s}$, compute kinetic energy $K$; separately, compute the potential-energy increase when raising only link $2$ from $q_2 = 0^\circ$ to $q_2 = 90^\circ$ at $q_1 = 0^\circ$:

$$
\begin{aligned}
K &= \frac{1}{2}\dot{\mathbf{q}}^\top M\dot{\mathbf{q}}
   = \frac{1}{2}\left(M_{11}\dot{q}_1^2 + 2M_{12}\dot{q}_1\dot{q}_2 + M_{22}\dot{q}_2^2\right) \\
  &= \frac{1}{2}\bigl(0.155(1)^2 + 2(0.020)(1)(2) + 0.020(2)^2\bigr)
   = \frac{1}{2}(0.155 + 0.080 + 0.080) = 0.1575\,\mathrm{J}, \\
\Delta U &= U(0, 90^\circ) - U(0, 0^\circ) = m_2 g L_2(\sin 90^\circ - \sin 0^\circ) = (0.5)(9.81)(0.20) = 0.981\,\mathrm{J}.
\end{aligned}
$$

Notice that the cross term $M_{12}\dot{q}_1\dot{q}_2$ enters twice inside the symmetric quadratic form. In an ideal quasistatic lift, net actuator work against gravity equals $\Delta U = 0.981\,\mathrm{J}$, although peak torque and peak power still depend on path and timing.

## Common mistakes

Using endpoint mass alone for the entire arm, omitting off-diagonal mass coupling or the factor of $2$ on $M_{12}\dot{q}_1\dot{q}_2$, confusing compensation torque $+\mathbf{G}$ with gravity force $-\mathbf{G}$, and mistaking a kinematic singularity for zero joint inertia all produce erroneous dynamics. A static torque margin does not establish dynamic tracking. Checking units and the energy-power ledger catches errors that an endpoint trajectory plot alone cannot reveal.

## Limits of this lesson

The point-mass model omits distributed link inertia, gearing, thermal behavior, friction, compliance, and contact. Formative questions assess selected energy and torque calculations, not an implementation or actual machine model. The [Modern Robotics mass-matrix supplement](https://modernrobotics.northwestern.edu/nu-gm-book-resource/8-1-3-understanding-the-mass-matrix/) is link-only. Original equations are derived for the stated synthetic construction; no source example, dataset, or figure is imported. Instruction remains CC BY 4.0 and unreviewed.
