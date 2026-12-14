# Planar Rigid-Body Work–Energy, Rolling Resistance, and Eccentric Impact

**Course:** Engineering Dynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Kinetic Energy and Work of Couples in Rigid Bodies

In general plane motion, a rigid body's total kinetic energy separates cleanly into translation of its center of mass $G$ plus rotation about $G$:

$$T = \frac{1}{2}m v_G^2 + \frac{1}{2}I_G\omega^2.$$

If the body rotates instantaneously about its fixed pivot $O$ or its instantaneous center of zero velocity $I$, then $v_G = \omega r_{G/I}$ and the parallel-axis theorem simplifies kinetic energy to a single rotational term: $T = \frac{1}{2}I_I \omega^2$.

In addition to forces doing work $\int \mathbf{F}\cdot d\mathbf{r}$, a pure couple moment $M$ acting through angular displacement $d\theta$ performs work:

$$U_{M,1\to 2} = \int_{\theta_1}^{\theta_2} M\,d\theta.$$

Crucially, during **rolling without slipping** on a stationary surface, the contact point $C$ has zero instantaneous velocity ($\mathbf{v}_C = \mathbf{0}$), so static friction $\mathbf{f}_s$ acts through zero instantaneous displacement and performs **zero net work** ($U_f = 0$). Mechanical energy $T + V$ is therefore conserved during pure rolling under conservative gravity and springs.

## 2. Planar Angular Impulse–Momentum and Eccentric Impact

The angular momentum of a rigid body in plane motion about its center of mass is $\mathbf{H}_G = I_G\boldsymbol{\omega}$, and about an arbitrary point $P$ is:

$$\mathbf{H}_P = I_G\boldsymbol{\omega} + \mathbf{r}_{G/P} \times m\mathbf{v}_G.$$

Integrating the moment balance over $[t_1, t_2]$ yields the angular impulse–momentum equation about a fixed point $O$ (or about $G$):

$$(\mathbf{H}_O)_1 + \sum \int_{t_1}^{t_2} \mathbf{M}_O\,dt = (\mathbf{H}_O)_2, \qquad \mathbf{H}_O = I_O\boldsymbol{\omega}.$$

Consider an **eccentric impact** where a small projectile of mass $m_c$ and speed $v_c$ strikes and embeds into (or rebounds from) a stationary pivoted bar at distance $d$ from fixed frictionless hinge $O$. Because the hinge reaction impulse $\int \mathbf{O}\,dt$ passes directly through $O$, linear momentum is **not** conserved in general—the pin supplies a horizontal impulse—yet **angular momentum about hinge $O$ is conserved** because the pin impulse produces zero moment about $O$.

Moreover, striking a pivoted bar of mass $m_r$, centroidal inertia $I_G$, and pivot-to-CM distance $\bar{r}$ at the **center of percussion** $d_{\text{perc}} = \frac{I_O}{m_r \bar{r}} = \frac{k_O^2}{\bar{r}}$ produces zero horizontal reaction impulse at hinge $O$ ($d_{\text{perc}} = \frac{2}{3}L$ for a uniform rod pinned at one end).

## 3. Worked Example: Rolling Race and Eccentric Bar Impact

First, compare a solid disk ($I_G = \frac{1}{2}mR^2$) and a solid sphere ($I_G = \frac{2}{5}mR^2$) rolling without slipping from rest down vertical drop $h = 2.40\text{ m}$ ($g = 9.81\text{ m/s}^2$). From $mgh = \frac{1}{2}m v_G^2 (1 + I_G/(mR^2))$:
- **Disk:** $v_{\text{disk}} = \sqrt{\frac{4}{3}gh} = \sqrt{\frac{4}{3}(9.81)(2.40)} = 5.603\text{ m/s}$.
- **Sphere:** $v_{\text{sphere}} = \sqrt{\frac{10}{7}gh} = \sqrt{\frac{10}{7}(9.81)(2.40)} = 5.799\text{ m/s}$, faster because a smaller share of potential energy enters rotation.

Second, a uniform slender rod ($m_r = 3.00\text{ kg}$, $L = 1.20\text{ m}$) hangs vertically at rest from pin $O$ when a clay lump ($m_c = 0.50\text{ kg}$, $v_c = 6.00\text{ m/s}$) strikes horizontally at the bottom end ($d = L$) and sticks. Conserving angular momentum about $O$:

$$m_c v_c L = \left(\frac{1}{3}m_r L^2 + m_c L^2\right)\omega \implies \omega = \frac{0.50(6.00)(1.20)}{1.440 + 0.720} = \frac{3.60}{2.160} = 1.667\text{ rad/s}.$$

## 4. Model Assumptions and Scope Boundaries

Energy and eccentric-impact formulations neglect rolling-resistance hysteresis deformation, bearing viscous losses, and finite-duration structural vibration of the impacted bar. Plastic hinge collapse and structural crash testing remain outside this package.
