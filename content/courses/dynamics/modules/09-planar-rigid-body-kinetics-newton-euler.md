# Planar Rigid-Body Kinetics: Newton–Euler Equations for Translation, Fixed-Axis, and General Plane Motion

**Course:** Engineering Dynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Planar Newton–Euler Equations of Motion

For a rigid body symmetric about the $x$-$y$ plane of motion (so products of inertia $I_{xz} = I_{yz} = 0$), summing translational forces across all mass elements and taking moments about the center of mass $G$ decouples linear translation of $G$ from rotation about $G$:

$$\sum F_x = m\,a_{G,x}, \qquad \sum F_y = m\,a_{G,y}, \qquad \sum M_G = I_G\,\alpha.$$

When taking moments about an arbitrary reference point $P$ rather than $G$, the kinetic diagram's translational vector $m\mathbf{a}_G$ carries an extra moment arm $\mathbf{r}_{G/P}$, yielding the general planar moment balance:

$$\sum M_P = I_G\,\alpha + \left(\mathbf{r}_{G/P} \times m\mathbf{a}_G\right)\cdot\hat{k}.$$

Notice when $\sum M_P = I_P\alpha$ holds **strictly**: only when $P = G$, when $P$ is a **fixed pivot** ($\mathbf{a}_P = \mathbf{0}$), or when $\mathbf{a}_P$ is directed exactly along the line joining $P$ to $G$. In particular, the instantaneous center of zero velocity $I$ generally has nonzero acceleration $\mathbf{a}_I \neq \mathbf{0}$ directed toward $G$, though for a circular wheel rolling without slipping on a flat track $\mathbf{a}_C$ points toward $G$ so $\mathbf{r}_{G/C}\times m\mathbf{a}_C = \mathbf{0}$ and $\sum M_C = I_C\alpha$ happens to hold at that instant.

## 2. Rolling Without Slipping vs. Slipping Transition

When a round body (mass $m$, radius $R$, centroidal inertia $I_G$) moves under applied forces or on an incline of angle $\theta$, the rolling-without-slipping kinematic constraint $a_G = \alpha R$ is **not** an automatic law of nature—it is a hypothesis enforced only if required static friction $f_{\text{req}}$ satisfies $|f_{\text{req}}| \le \mu_s N$.

Solving under the no-slip assumption yields $a_G$, $\alpha$, and $f_{\text{req}}$ first:
- On an incline of angle $\theta$ without applied torque, $mg\sin\theta - f = m a_G$ and $f R = I_G(a_G/R)$ give:
  $$a_G = \frac{g\sin\theta}{1 + I_G / (m R^2)}, \qquad f_{\text{req}} = \frac{I_G}{R^2}\,a_G.$$
- If $|f_{\text{req}}| > \mu_s N$, the wheel slips: discard $a_G = \alpha R$, set $|f| = \mu_k N$ opposing relative slip velocity at contact, and solve for $a_G$ and $\alpha$ independently.

## 3. Tipping vs. Sliding Limits and Fixed-Pin Release Reactions

For a translating rigid block pushed horizontally at height $h$ above a rough floor ($\mu_s$), sliding begins when $P > \mu_s m g$, whereas tipping about the leading edge ($b/2$ from $G$) begins when $P h > m g (b/2)$. Whichever threshold force is smaller governs the initial failure mode.

For a uniform bar pinned at $O$ and released from rest at angle $\theta$, taking moments about fixed pin $O$ ($\sum M_O = I_O\alpha$) immediately gives $\alpha$ without involving unknown pin forces; substituting $\mathbf{a}_G = \boldsymbol{\alpha}\times\mathbf{r}_{G/O} - \omega^2\mathbf{r}_{G/O}$ into $\sum\mathbf{F} = m\mathbf{a}_G$ then solves the pin reactions $(O_x, O_y)$.

## 4. Worked Example: Rolling Cylinder and Released Pin Reaction

First, a solid cylinder ($I_G = \frac{1}{2}mR^2$, $m = 4.00\text{ kg}$, $R = 0.25\text{ m}$) rolls without slipping down a $\theta = 20.0^\circ$ ramp ($g = 9.81\text{ m/s}^2$, $\mu_s = 0.30$):
$$a_G = \frac{9.81\sin 20.0^\circ}{1 + 0.50} = \frac{3.3552}{1.50} = 2.237\text{ m/s}^2, \qquad f_{\text{req}} = 0.50(4.00)(2.237) = 4.474\text{ N}.$$
Since $f_{\max} = \mu_s mg\cos 20^\circ = 0.30(39.24)(0.9397) = 11.06\text{ N} \ge 4.474\text{ N}$, pure rolling holds.

Second, a uniform rod ($m = 5.00\text{ kg}$, $L = 1.00\text{ m}$) pinned at $O$ is released from rest horizontally ($\omega = 0$). From $\sum M_O = mg(L/2) = (\frac{1}{3}mL^2)\alpha$, $\alpha = \frac{3g}{2L} = 14.715\text{ rad/s}^2$, so $a_{G,y} = \frac{L}{2}\alpha = \frac{3}{4}g$ downward and the upward vertical pin reaction is $O_y = mg - m(\frac{3}{4}g) = \frac{1}{4}mg = 12.26\text{ N}$.

## 5. Model Assumptions and Scope Boundaries

Planar kinetics equations assume rigid bodies symmetric about the motion plane, point-contact Coulomb friction, and frictionless hinge pins. Multi-body differential-algebraic constraint solvers and impact-induced Painlevé friction reversals lie beyond this course.
