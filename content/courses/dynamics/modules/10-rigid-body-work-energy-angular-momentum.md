# Planar Rigid-Body Work–Energy, Rolling Resistance, and Eccentric Impact

**Course:** Engineering Dynamics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Scalar Energy and Angular Impulse Methods for Rigid Bodies

Just as work–energy and impulse–momentum bypass time integration for particles, their rigid-body extensions eliminate unknown constraint reactions (such as frictionless hinge pins and pure-rolling static friction) when solving planar mechanisms across finite displacements or brief eccentric collisions. Because a rigid body stores kinetic energy in both center-of-mass translation and spin—and transfers angular momentum via both moments of linear momentum and centroidal spin—keeping the decomposition around center of mass $G$ exact prevents double-counting errors.

## 2. First-Principles Derivation: König's Kinetic Energy Theorem, Eccentric Impact Conservation, and Rolling-Race Scaling

### 2.1 Derivation of König's Kinetic Energy Decomposition Theorem

Consider a planar rigid body of total mass $m$ moving with center-of-mass velocity $\mathbf{v}_G$ and angular velocity $\boldsymbol{\omega} = \omega\hat{\mathbf{k}}$. Every mass element $dm_i$ at body-fixed offset $\boldsymbol{\rho}_i = \mathbf{r}_i - \mathbf{r}_G$ has velocity $\mathbf{v}_i = \mathbf{v}_G + \boldsymbol{\omega}\times\boldsymbol{\rho}_i$. Integrating kinetic energy across the entire body yields:

$$T = \frac{1}{2}\int_m \mathbf{v}_i \cdot \mathbf{v}_i\,dm_i = \frac{1}{2}\int_m \left(\mathbf{v}_G + \boldsymbol{\omega}\times\boldsymbol{\rho}_i\right)\cdot\left(\mathbf{v}_G + \boldsymbol{\omega}\times\boldsymbol{\rho}_i\right) dm_i.$$

Expand the dot product into three separate integrals:

$$T = \frac{1}{2}v_G^2 \int_m dm_i + \mathbf{v}_G \cdot \left(\boldsymbol{\omega} \times \int_m \boldsymbol{\rho}_i\,dm_i\right) + \frac{1}{2}\int_m |\boldsymbol{\omega}\times\boldsymbol{\rho}_i|^2\,dm_i.$$

Because $\boldsymbol{\rho}_i$ is measured from the center of mass $G$, the first mass moment vanishes identically ($\int_m \boldsymbol{\rho}_i\,dm_i = \mathbf{0}$), eliminating the cross-term completely! For planar motion ($\boldsymbol{\omega} \perp \boldsymbol{\rho}_i$), $|\boldsymbol{\omega}\times\boldsymbol{\rho}_i|^2 = \omega^2 \rho_i^2$, so $\int_m \rho_i^2\,dm_i = I_G$. This establishes **König's theorem** for planar rigid-body kinetic energy:

$$T = \frac{1}{2}m\,v_G^2 + \frac{1}{2}I_G\,\omega^2.$$

If the body rotates about a fixed pivot $O$ or its instantaneous center of zero velocity $I$, then $v_G = |\omega|\,r_{G/I}$, and Steiner's parallel-axis theorem ($I_I = I_G + m r_{G/I}^2$) collapses $T$ into a single equivalent rotational term:

$$T = \frac{1}{2}\left(I_G + m r_{G/I}^2\right)\omega^2 = \frac{1}{2}I_I\,\omega^2.$$

What about mechanical work? Integrating $\mathbf{F}_i\cdot d\mathbf{r}_i$ across all rigid elements shows that internal action–reaction forces do **zero net work** (since distance between every pair of material points stays fixed). External forces perform work $U_F = \int \mathbf{F}\cdot d\mathbf{r}$, while an external pure couple moment $M$ performs work $U_M = \int_{\theta_1}^{\theta_2} M\,d\theta$. Crucially, during **rolling without slipping** on a stationary surface, the contact point $C$ has zero instantaneous velocity ($\mathbf{v}_C = \mathbf{0}$), so static friction's power $\mathbf{f}_s\cdot\mathbf{v}_C = 0$ vanishes identically at every instant—confirming $U_f = 0$ and exact conservation of $T + V$ under gravity and springs.

### 2.2 Conservation of Angular Momentum in Eccentric Rigid-Body Impact

By the same expansion $\mathbf{r}_i = \mathbf{r}_P + \mathbf{r}_{G/P} + \boldsymbol{\rho}_i$, the angular momentum of a planar rigid body about an arbitrary point $P$ splits into centroidal spin plus the moment of linear momentum:

$$\mathbf{H}_P = I_G\,\boldsymbol{\omega} + \mathbf{r}_{G/P} \times m\mathbf{v}_G.$$

About a fixed hinge $O$ ($\mathbf{v}_G = \boldsymbol{\omega}\times\mathbf{r}_{G/O}$), Steiner's theorem simplifies this directly to $\mathbf{H}_O = I_O\,\boldsymbol{\omega}$. Integrating $\sum\mathbf{M}_O = d\mathbf{H}_O/dt$ across a brief impact interval $[t_1, t_2]$ gives the planar **angular impulse–momentum principle**:

$$(\mathbf{H}_O)_1 + \sum \int_{t_1}^{t_2} \mathbf{M}_O^{\text{ext}}\,dt = (\mathbf{H}_O)_2.$$

Consider an **eccentric impact** where a small projectile of mass $m_c$ moving horizontally at $v_c$ strikes a stationary pivoted rigid bar (mass $m_r$, pivot inertia $I_O$, center of mass at $\bar{r}$ below fixed frictionless hinge $O$) at distance $d$ from $O$. During the brief collision ($\Delta t \to 0$):
1. **Linear momentum is NOT conserved** in general because the rigid hinge exerts an unknown horizontal reaction impulse $J_{O,x} = \int O_x\,dt$ (unless the impact lands precisely at the center of percussion $d_{\text{perc}} = I_O/(m_r \bar{r})$ derived in Module 9).
2. **Angular momentum about fixed hinge $O$ IS strictly conserved** for the combined \{projectile + bar\} system because the impulsive hinge reaction passes directly through $O$ (zero lever arm) and finite gravity contributes negligible impulse $mg\,\Delta t \to 0$:
   $$m_c v_c d = m_c v'_c d + I_O\,\omega'.$$
3. **Restitution at the impact point $C$:** If the projectile rebounds with coefficient of restitution $e \in [0, 1]$, Newton's restitution law relates the *local normal velocities of the contacting material points* ($v_{C,\text{bar}} = 0$ before impact, $v'_{C,\text{bar}} = d\,\omega'$ after impact):
   $$e = \frac{d\,\omega' - v'_c}{v_c - 0} \implies v'_c = d\,\omega' - e\,v_c.$$
   Substituting $v'_c$ into angular momentum conservation solves both $\omega'$ and $v'_c$ in closed form:
   $$\omega' = \frac{(1 + e)\,m_c v_c d}{I_O + m_c d^2}.$$
   In the perfectly plastic sticking limit ($e = 0$), $\omega' = m_c v_c d / (I_O + m_c d^2)$, and the kinetic energy lost to plastic deformation is:
   $$\Delta T_{\text{loss}} = \frac{1}{2}m_c v_c^2 - \frac{1}{2}\left(I_O + m_c d^2\right)(\omega')^2 = \frac{1}{2}m_c v_c^2\left(\frac{I_O}{I_O + m_c d^2}\right).$$
   Notice that $\Delta T_{\text{loss}} > 0$ even when $d = d_{\text{perc}}$ (zero hinge impulse): conserving $H_O$ never implies conserving kinetic energy across an inelastic ($e < 1$) impact!

### 2.3 Rolling-Race Acceleration and Speed Scaling ($a = \frac{g\sin\theta}{1 + k_G^2/R^2}$)

Consider any axisymmetric rigid body of mass $m$, outer radius $R$, and centroidal radius of gyration $k_G$ ($\beta = k_G^2 / R^2 = I_G / (m R^2)$) rolling without slipping from rest down a ramp of inclination $\theta$ and vertical drop $h = s\sin\theta$. Because static friction does zero work, substituting the no-slip constraint $\omega = v_G / R$ into König's kinetic energy gives:

$$T = \frac{1}{2}m v_G^2 + \frac{1}{2}\left(m k_G^2\right)\left(\frac{v_G}{R}\right)^2 = \frac{1}{2}m v_G^2\left(1 + \frac{k_G^2}{R^2}\right) = m g h.$$

Solving for translational speed $v_G$ and differentiating $v_G^2 = \frac{2 g s \sin\theta}{1 + k_G^2/R^2}$ via $2 v_G\,dv_G/ds = 2 a_G$ reproduces the exact rolling-race scaling laws:

$$v_G = \sqrt{\frac{2 g h}{1 + k_G^2 / R^2}}, \qquad a_G = \frac{g\sin\theta}{1 + k_G^2 / R^2}, \qquad \frac{T_{\text{rot}}}{T_{\text{trans}}} = \frac{k_G^2}{R^2} = \beta.$$

Observe the remarkable **geometric universality**: both mass $m$ and outer radius $R$ cancel out completely! Any solid uniform sphere—whether a tiny steel bearing or a massive bowling ball—beats every solid cylinder ($\beta = 1/2$) and every hollow hoop ($\beta = 1$) down the same ramp, because the dimensionless partition $T_{\text{rot}}/T_{\text{trans}} = k_G^2/R^2$ dictates what fraction of gravitational potential energy $mgh$ gets diverted into spin instead of forward translation.

## 3. Quantitative Scaling and Regime Comparison

| Rolling / Impact System | Energy Partition $T_{\text{rot}} / T_{\text{trans}}$ | Exit Speed $v_G / \sqrt{2gh}$ | Acceleration $a_G / (g\sin\theta)$ | Conservation / Loss Rule |
| --- | --- | --- | --- | --- |
| Frictionless sliding particle | $0$ | $1.000$ | $1.000$ | $100\%$ of $mgh$ enters translation |
| Solid sphere ($\beta = 2/5$) | $0.400$ ($28.6\%$ of $T$) | $\sqrt{5/7} = 0.8452$ | $5/7 = 0.7143$ | $T + V$ conserved; zero static-friction work |
| Solid disk / cylinder ($\beta = 1/2$) | $0.500$ ($33.3\%$ of $T$) | $\sqrt{2/3} = 0.8165$ | $2/3 = 0.6667$ | $T + V$ conserved if $\mu_s \ge \frac{1}{3}\tan\theta$ |
| Thin hollow hoop ($\beta = 1$) | $1.000$ ($50.0\%$ of $T$) | $\sqrt{1/2} = 0.7071$ | $1/2 = 0.5000$ | Half of $mgh$ stored in spin; slowest roller |
| Plastic eccentric bar strike ($e = 0$) | Depends on $I_O / (m_c d^2)$ | $\omega' = \frac{m_c v_c d}{I_O + m_c d^2}$ | Impulsive ($\Delta t \to 0$) | $H_O$ conserved; $\frac{\Delta T}{T_1} = \frac{I_O}{I_O + m_c d^2}$ lost |

## 4. Worked Example: Rolling Race and Eccentric Bar Impact Energy Loss

First, compare a solid disk ($k_G^2/R^2 = 1/2$) and a solid sphere ($k_G^2/R^2 = 2/5$) rolling without slipping from rest down vertical drop $h = 2.40\text{ m}$ ($g = 9.81\text{ m/s}^2$):
- **Solid disk:** $v_{\text{disk}} = \sqrt{\frac{4}{3}gh} = \sqrt{\frac{4}{3}(9.81)(2.40)} = 5.603\text{ m/s}$ ($33.3\%$ of kinetic energy is rotational).
- **Solid sphere:** $v_{\text{sphere}} = \sqrt{\frac{10}{7}gh} = \sqrt{\frac{10}{7}(9.81)(2.40)} = 5.800\text{ m/s}$ ($28.6\%$ rotational, arriving $3.5\%$ faster independent of mass or radius).

Second, a uniform slender rod ($m_r = 3.00\text{ kg}$, $L = 1.20\text{ m}$, $I_O = \frac{1}{3}m_r L^2 = 1.440\text{ kg}\cdot\text{m}^2$) hangs vertically at rest from pin $O$ when a clay lump ($m_c = 0.50\text{ kg}$, $v_c = 6.00\text{ m/s}$) strikes horizontally at the bottom end ($d = L = 1.20\text{ m}$) and sticks ($e = 0$). Conserving angular momentum about $O$:

$$m_c v_c L = \left(I_O + m_c L^2\right)\omega' \implies \omega' = \frac{0.50(6.00)(1.20)}{1.440 + 0.720} = \frac{3.60}{2.160} = 1.667\text{ rad/s}.$$

Initial kinetic energy is $T_1 = \frac{1}{2}(0.50)(6.00)^2 = 9.00\text{ J}$, while post-impact kinetic energy is $T_2 = \frac{1}{2}(2.160)(1.667)^2 = 3.00\text{ J}$, confirming that exactly $\Delta T_{\text{loss}} = 6.00\text{ J}$ ($66.7\% = I_O/(I_O + m_c L^2)$) is dissipated during impact.

## 5. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 5.1 Model Breakdown and Experimental Confounders

1. **Rolling-vs.-slipping kinetic-energy confounding:** If an experimental roller exits a drop slower than $\sqrt{2gh/(1 + \beta)}$, speed $v_G$ alone cannot distinguish a higher internal inertia $\beta$ (such as a thick-walled shell) from partial kinetic-friction slip ($U_f < 0$) or rolling-resistance hysteresis—requiring simultaneous tachometer measurement of $\omega$ to test $v_G = \omega R$ and compare $\frac{1}{2}m v_G^2 + \frac{1}{2}I_G\omega^2$ against $mgh$.
2. **Flexural wave excitation in impacted rods:** Real slender rods hit by rigid strikers bend elastically into flexural vibration modes, absorbing extra kinetic energy beyond the rigid-body restitution prediction and transiently ringing the hinge pin even at $d = \frac{2}{3}L$.
3. **Bearing viscous drag and rolling hysteresis:** Real pivot pins exert dry/viscous torque $M_b$ that bleeds mechanical energy continuously during post-impact swing, reducing peak rise angle $\theta_{\max}$ below the lossless work–energy estimate.
4. **Misapplying mechanical energy across an impact:** Equating $T_1$ of a striking clay mass directly to final gravitational potential $m g \Delta h$ of a ballistic pendulum skips the dissipative collision step and overestimates peak swing height by factors of $2\times$ to $10\times$.

### 5.2 Scope Boundaries

Work–energy and eccentric-impact formulations above assume rigid planar bodies, instantaneous collisions, and ideal frictionless hinges. Plastic-hinge structural collapse, crashworthiness homologation, and finite-element impact wave propagation remain outside this synthetic teaching package.
