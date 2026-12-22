# Massive pulleys and coupled constraints

A massless rope can have equal tension along one freely suspended segment without having equal tension on opposite sides of a massive pulley. The pulley needs a net torque to accelerate, so its rotational equation matters alongside the translating masses. This reading develops the coupled equations, a no-slip kinematic constraint, and an independent energy check. Review [force/contact balances](08-free-body-diagrams-contact-and-friction.md) and [torque/rotation](10-torque-angular-momentum-and-rolling.md). Every mass, dimension and motion is stipulated; no equipment construction or operation is requested.

## Define the system before choosing equations

Two hanging point masses $m_1$ and $m_2$ are connected by a light inextensible rope passing over a fixed-axis pulley of radius $R$ and moment of inertia $I$ about its central axle. The rope remains taut ($T_1 > 0, T_2 > 0$) and does not slip relative to the pulley rim. The axle has zero dissipative bearing torque, and rope mass, air resistance, and rope stretch are neglected. Stipulate $m_2 > m_1$, and orient coordinates consistently along the expected sense of motion: positive linear displacement and acceleration $a$ **upward** for $m_1$, **downward** for $m_2$, and positive pulley angular acceleration $\alpha$ in the rotational sense corresponding to $m_2$ descending.

The accessible text free-body description of the three subsystems is:
- Mass $m_1$ experiences upward rope tension $T_1$ and downward weight $m_1 g$.
- Mass $m_2$ experiences upward rope tension $T_2$ and downward weight $m_2 g$.
- The pulley experiences downward tangential rim pulls $T_1$ (on side 1) and $T_2$ (on side 2), its own weight $m_p g$, and the upward axle support force $F_{\mathrm{axle}}$.

The axle support force and pulley weight act through the fixed central axis and therefore contribute zero torque about that axis. They still matter in a complete vertical force balance on the pulley itself ($F_{\mathrm{axle}} = T_1 + T_2 + m_p g$): zero axis torque never implies zero axle load.

Because the rope is inextensible ($y_1 + y_2 = \text{const}$ when both are measured downward, or $z_1 = s$, $z_2 = -s$ along their respective positive axes) and grips the rim without slip, the three coordinates obey the kinematic constraints

$$
a_1 = a_2 = a, \qquad \alpha = \frac{a}{R}.
$$

Neither relation is a force law; both encode geometry. A rope that stretches, slips, or goes slack violates these equations. State the coordinate signs before substituting a single shared $a$; otherwise two downward-positive coordinates can accidentally be assigned the same signed acceleration.

## Solve translation and rotation together

Writing Newton's second law for each hanging mass and fixed-axis rotational dynamics for the pulley gives a coupled $3 \times 3$ linear system in the unknowns $(a, T_1, T_2)$:

$$
\begin{aligned}
T_1 - m_1 g &= m_1 a, \\
m_2 g - T_2 &= m_2 a, \\
(T_2 - T_1) R &= I \alpha = I \frac{a}{R} \implies T_2 - T_1 = \frac{I}{R^2}\,a,
\end{aligned}
$$

or equivalently in matrix form:

$$
\begin{pmatrix} -m_1 & 1 & 0 \\ m_2 & 0 & 1 \\ -I/R^2 & -1 & 1 \end{pmatrix}
\begin{pmatrix} a \\ T_1 \\ T_2 \end{pmatrix}
=
\begin{pmatrix} m_1 g \\ m_2 g \\ 0 \end{pmatrix}.
$$

Summing the three scalar equations eliminates both internal rope tensions $T_1$ and $T_2$ directly, yielding the acceleration and then each tension separately:

$$
\begin{aligned}
a &= \frac{(m_2 - m_1)\,g}{m_1 + m_2 + I/R^2}, \\
T_1 &= m_1(g + a), \qquad T_2 = m_2(g - a), \\
T_2 - T_1 &= \frac{I}{R^2}\,a = \frac{I/R^2}{m_1 + m_2 + I/R^2}\,(m_2 - m_1)\,g.
\end{aligned}
$$

The term $I/R^2$ has SI units of mass ($\mathrm{kg\cdot m^2}/\mathrm{m^2} = \mathrm{kg}$) and represents the pulley's rotational inertia reflected into linear motion through the no-slip constraint $\alpha = a/R$; it is not an extra translating block. Whenever $I > 0$ and $a \neq 0$, $T_2 > T_1$ strictly. Assuming $T_1 = T_2$ at the outset would force $(T_2 - T_1)R = 0 \implies \alpha = 0$, contradicting $a \neq 0$.

Although the rope is massless, static friction between rope and pulley rim transmits tangential traction so that tension jumps from $T_1$ on one side to $T_2$ on the other; "ideal axle" means zero bearing friction torque, not zero rim traction. Adequate rim traction is stipulated here; if a capstan friction bound were supplied ($T_2/T_1 \le e^{\mu_s \pi}$), slipping would invalidate $\alpha = a/R$ and require a separate kinetic-slip model.

## Worked coupled solution

Take synthetic parameters $m_1 = 2\,\mathrm{kg}$, $m_2 = 4\,\mathrm{kg}$, $R = 0.20\,\mathrm{m}$, and $I = 0.040\,\mathrm{kg\cdot m^2}$, with $g = 9.81\,\mathrm{m/s^2}$. The reflected rotational mass is $I/R^2 = 0.040 / (0.20)^2 = 1.0\,\mathrm{kg}$, so the effective inertia is $m_1 + m_2 + I/R^2 = 7.0\,\mathrm{kg}$:

$$
\begin{aligned}
a &= \frac{(4 - 2)\,g}{2 + 4 + 1} = \frac{2}{7}\,g \approx 2.8028571\,\mathrm{m/s^2}, \\
T_1 &= m_1(g + a) = 2\left(\frac{9}{7}\,g\right) \approx 25.225714\,\mathrm{N}, \\
T_2 &= m_2(g - a) = 4\left(\frac{5}{7}\,g\right) \approx 28.028571\,\mathrm{N}, \\
\alpha &= \frac{a}{R} = \frac{2.8028571\,\mathrm{m/s^2}}{0.20\,\mathrm{m}} \approx 14.014286\,\mathrm{rad/s^2}.
\end{aligned}
$$

Checking the pulley torque balance independently confirms $(T_2 - T_1) R = (2.8028571\,\mathrm{N})(0.20\,\mathrm{m}) \approx 0.56057143\,\mathrm{N\cdot m} = (0.040\,\mathrm{kg\cdot m^2})(14.014286\,\mathrm{rad/s^2}) = I\alpha$. Retain full internal precision until rounding for final reporting.

Three algebraic limiting cases verify the formula's structure:

$$
\begin{aligned}
I \to 0: &\quad a \to \frac{m_2 - m_1}{m_1 + m_2}\,g, \qquad T_2 - T_1 \to 0 \quad (\text{massless Atwood limit}), \\
m_1 = m_2: &\quad a = 0, \qquad T_1 = T_2 = m_1 g \quad (\text{static balance for any } I), \\
I \to \infty: &\quad a \to 0, \qquad T_1 \to m_1 g, \qquad T_2 \to m_2 g \quad (\text{locked-pulley static weights}).
\end{aligned}
$$

These are mathematical consistency checks on the ideal model, not a claim that real hardware can attain arbitrarily large inertia without structural changes.

## Energy checks the same coupled model

Release the system from rest and let $m_2$ descend distance $s$ while $m_1$ rises the same distance $s$. The gravitational potential energy decreases by $(m_2 - m_1) g s$. At displacement $s$, both masses move at speed $v$ and the pulley rotates at $\omega = v/R$, so conserving total mechanical energy gives

$$
\begin{aligned}
(m_2 - m_1)\,g s &= \frac{1}{2}(m_1 + m_2)\,v^2 + \frac{1}{2} I \left(\frac{v}{R}\right)^2 = \frac{1}{2}\!\left(m_1 + m_2 + \frac{I}{R^2}\right) v^2, \\
v^2 &= 2\left[\frac{(m_2 - m_1)\,g}{m_1 + m_2 + I/R^2}\right] s = 2 a s,
\end{aligned}
$$

recovering the exact acceleration $a$ derived from the coupled force–torque system. This agreement serves as an independent balance check. Individually, $T_1$ does positive work $+T_1 s$ on $m_1$, $T_2$ does negative work $-T_2 s$ on $m_2$, and the net rope torque $(T_2 - T_1)R$ does positive work $(T_2 - T_1)R\,(s/R) = (T_2 - T_1)s$ on the pulley; summing across all three subsystems cancels all internal tension work identically ($T_1 s - T_2 s + (T_2 - T_1)s = 0$), while the stationary axle force does zero work.

For a distinct synthetic rehearsal, set $m_1 = 3\,\mathrm{kg}$, $m_2 = 5\,\mathrm{kg}$, $R = 0.10\,\mathrm{m}$, $I = 0.020\,\mathrm{kg\cdot m^2}$, and descent $s = 0.40\,\mathrm{m}$ from rest:

$$
\begin{aligned}
m_{\mathrm{eff}} &= m_1 + m_2 + \frac{I}{R^2} = 3 + 5 + \frac{0.020}{0.010} = 10\,\mathrm{kg}, \\
a &= \frac{(5 - 3)(9.81)}{10} = 1.962\,\mathrm{m/s^2}, \qquad T_1 = 3(9.81 + 1.962) = 35.316\,\mathrm{N}, \qquad T_2 = 5(9.81 - 1.962) = 39.24\,\mathrm{N}, \\
v^2 &= 2 a s = 2(1.962)(0.40) = 1.5696\,\mathrm{m^2/s^2}, \\
\Delta U_{\mathrm{released}} &= (5 - 3)(9.81)(0.40) = 7.848\,\mathrm{J} = \frac{1}{2}(10)(1.5696)\,\mathrm{J} = K_{\mathrm{trans}} + K_{\mathrm{rot}}.
\end{aligned}
$$

Omitting pulley rotation would assign all $7.848\,\mathrm{J}$ to only $8\,\mathrm{kg}$ of translating mass, overestimating $v^2$ and $v$.

## Constraint failure is a new problem

If the descending mass $m_2$ strikes a floor or mechanical stop, the subsequent phase may involve rope slack ($T_2 = 0$), impact impulse, or free upward coasting of $m_1$ under gravity alone. The constant-acceleration solution applies strictly before that boundary event. Cutting the rope breaks equal-acceleration coupling immediately, and a non-constant spool radius invalidates constant $R$. Every coupled-motion report must state the interval and contact/tension state over which its equations hold.

Use a separate free-body diagram for every subsystem, an explicit constraint ledger, and both an energy check and a limiting-case check before accepting any numerical answer. The [constrained-motion assignment](../assignments/coursework-02-constrained-motion.md) supplies new masses and asks for an independently solved linear system, energy accounting, and a boundary-state discussion.

MIT OCW [8.01SC Classical Mechanics Fall 2016 syllabus](https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/syllabus/) provides a link-only comparator for pulley constraints and rotational dynamics. This explanation, diagram description, derivation and all inputs are original, developed with substantial AI assistance; no source problem or figure was imported. Rigid, light-rope, no-slip and ideal-axis assumptions are stipulated. Support design, real traction, elastic ropes and apparatus validation remain outside the model. The course remains partial and unreviewed, with workload unmeasured.
