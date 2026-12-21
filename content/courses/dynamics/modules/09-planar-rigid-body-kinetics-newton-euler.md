# Planar Rigid-Body Kinetics: Newton–Euler Equations for Translation, Fixed-Axis, and General Plane Motion

**Course:** Engineering Dynamics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Planar Rigid-Body Force and Moment Balances

A planar rigid body symmetric about the $x$-$y$ plane of motion (so out-of-plane products of inertia satisfy $I_{xz} = I_{yz} = 0$) obeys three independent scalar differential equations governing its three planar degrees of freedom $(x_G, y_G, \theta)$: two translational equations for the center of mass $G$ and one rotational equation governing angular acceleration $\alpha = \ddot{\theta}$. Drawing both a **free-body diagram (FBD)** showing all real external forces and couples and a **kinetic diagram (KD)** showing the inertial vector $m\mathbf{a}_G$ at $G$ and the inertial couple $I_G\alpha$ makes every moment-point identity visually transparent.

## 2. First-Principles Derivation: Planar Newton–Euler Equations, Center of Percussion, and Rolling–Slipping Threshold

### 2.1 Derivation of Planar Newton–Euler Equations About $G$ and Arbitrary Point $P$

Partition a rigid body into infinitesimal mass elements $dm_i$ at inertial positions $\mathbf{r}_i = \mathbf{r}_G + \boldsymbol{\rho}_i$, where $\boldsymbol{\rho}_i$ is measured from the center of mass $G$ (so $\int_m \boldsymbol{\rho}_i\,dm_i = \mathbf{0}$ and $\int_m \dot{\boldsymbol{\rho}}_i\,dm_i = \mathbf{0}$). Integrating Newton's second law across the entire body cancels all internal action–reaction forces pairwise:

$$\sum \mathbf{F}^{\text{ext}} = \int_m \ddot{\mathbf{r}}_i\,dm_i = \int_m (\mathbf{a}_G + \ddot{\boldsymbol{\rho}}_i)\,dm_i = m\,\mathbf{a}_G.$$

Next, take moments of every element's force equation about an **arbitrary moving or fixed reference point $P$** located at $\mathbf{r}_P$ ($\mathbf{r}_{i/P} = \mathbf{r}_{G/P} + \boldsymbol{\rho}_i$). Internal forces cancel pairwise by strong third-law collinearity, leaving:

$$\sum \mathbf{M}_P^{\text{ext}} = \int_m (\mathbf{r}_{G/P} + \boldsymbol{\rho}_i) \times (\mathbf{a}_G + \boldsymbol{\alpha}\times\boldsymbol{\rho}_i - \omega^2\boldsymbol{\rho}_i)\,dm_i.$$

Expand the cross product and eliminate every integral linear in $\boldsymbol{\rho}_i$ (which vanishes identically about $G$), along with $\boldsymbol{\rho}_i \times (-\omega^2\boldsymbol{\rho}_i) = \mathbf{0}$:

$$\sum \mathbf{M}_P^{\text{ext}} = \left(\mathbf{r}_{G/P} \times m\mathbf{a}_G\right) + \int_m \boldsymbol{\rho}_i \times (\boldsymbol{\alpha} \times \boldsymbol{\rho}_i)\,dm_i.$$

For planar motion ($\boldsymbol{\alpha} = \alpha\hat{\mathbf{k}}$ perpendicular to in-plane $\boldsymbol{\rho}_i$), $\boldsymbol{\rho}_i \times (\boldsymbol{\alpha}\times\boldsymbol{\rho}_i) = \rho_i^2\,\alpha\hat{\mathbf{k}}$, whose integral is precisely $I_G\alpha\hat{\mathbf{k}}$. Projecting onto $\hat{\mathbf{k}}$ yields the exact **general planar Newton–Euler moment equation**:

$$\sum \mathbf{F} = m\,\mathbf{a}_G, \qquad \sum M_P = I_G\,\alpha + \left(\mathbf{r}_{G/P} \times m\mathbf{a}_G\right)\cdot\hat{\mathbf{k}}.$$

When does this collapse cleanly to the shortcut $\sum M_P = I_P\,\alpha$? Substitute $\mathbf{a}_G = \mathbf{a}_P + \boldsymbol{\alpha}\times\mathbf{r}_{G/P} - \omega^2\mathbf{r}_{G/P}$ into the second term:

$$\left(\mathbf{r}_{G/P} \times m\mathbf{a}_G\right)\cdot\hat{\mathbf{k}} = \left(\mathbf{r}_{G/P}\times m\mathbf{a}_P\right)\cdot\hat{\mathbf{k}} + m\,r_{G/P}^2\,\alpha,$$

so by Steiner's parallel-axis theorem ($I_P = I_G + m r_{G/P}^2$):

$$\sum M_P = I_P\,\alpha + \left(\mathbf{r}_{G/P} \times m\mathbf{a}_P\right)\cdot\hat{\mathbf{k}}.$$

Therefore, $\sum M_P = I_P\,\alpha$ holds **strictly if and only if** the cross term $\mathbf{r}_{G/P}\times m\mathbf{a}_P$ vanishes, which occurs in exactly three cases:
1. $P = G$ ($\mathbf{r}_{G/P} = \mathbf{0}$),
2. $P$ is a fixed or unaccelerated point ($\mathbf{a}_P = \mathbf{0}$), or
3. $\mathbf{a}_P$ points directly along the line joining $P$ and $G$ (for example, the ground contact point $C$ of a wheel rolling without slipping on a flat track, where $\mathbf{a}_C = +\omega^2 R\,\hat{\mathbf{j}}$ points straight toward $G$!).

### 2.2 Derivation of the Center of Percussion

Consider a planar rigid body of mass $m$, centroidal radius of gyration $k_G$, and pivot-to-CM distance $r_G = |\mathbf{r}_{G/O}|$ hinged at a fixed frictionless pin $O$ and initially at rest ($\omega = 0$). Apply a sudden transverse force $F$ perpendicular to line $OG$ at distance $d$ from pin $O$. Let $O_\perp$ be the resulting transverse pin reaction at $O$ pointing in the same sense as $F$. Planar Newton–Euler equations yield:

$$F + O_\perp = m\,a_{G,\perp} = m\,r_G\,\alpha, \qquad F\,d = I_O\,\alpha = m\left(k_G^2 + r_G^2\right)\alpha.$$

Eliminate $\alpha = F d / I_O$ from the force equation to solve explicitly for the transverse pin reaction $O_\perp$:

$$O_\perp = F\left(\frac{m\,r_G\,d}{I_O} - 1\right).$$

Setting $O_\perp = 0$ identifies the unique strike distance $d_{\text{perc}}$, called the **center of percussion** (or "sweet spot"), at which a transverse load or impact transmits *zero* transverse reaction force or shock impulse into pivot bearing $O$:

$$d_{\text{perc}} = \frac{I_O}{m\,r_G} = \frac{k_O^2}{r_G} = r_G + \frac{k_G^2}{r_G}.$$

Because $k_G^2 / r_G > 0$, the center of percussion always lies strictly farther from pin $O$ than the center of mass $G$. For a uniform slender rod of length $L$ pinned at one end ($r_G = L/2$, $k_G^2 = L^2/12$), $d_{\text{perc}} = \frac{L}{2} + \frac{L^2/12}{L/2} = \frac{2}{3}L$.

### 2.3 Rolling-Versus-Slipping Threshold Inequality ($\mu_s$ Limit)

The kinematic no-slip condition $a_G = \alpha R$ is never automatic—it is a conditional hypothesis sustained only while required static friction satisfies $|f_{\text{req}}| \le \mu_s N$. Let $\beta = I_G / (m R^2) = k_G^2 / R^2$ denote the body's dimensionless shape factor.

1. **Unpowered incline of angle $\theta$:** Taking $+x$ down the ramp and $+y$ normal to the ramp, with static friction $f$ pointing up the ramp:
   $$mg\sin\theta - f = m a_G, \qquad N = mg\cos\theta, \qquad f R = I_G\alpha = \beta m R^2\left(\frac{a_G}{R}\right) \implies f = \beta m a_G.$$
   Substituting $f = \beta m a_G$ into the translational equation yields the exact no-slip acceleration and required friction:
   $$a_G = \frac{g\sin\theta}{1 + \beta}, \qquad f_{\text{req}} = \frac{\beta}{1 + \beta}\,mg\sin\theta.$$
   Enforcing $|f_{\text{req}}| \le \mu_s N = \mu_s mg\cos\theta$ yields the **exact pure-rolling threshold inequality**:
   $$\mu_s \ge \mu_{s,\min} = \frac{\beta}{1 + \beta}\tan\theta \iff \tan\theta \le \frac{1 + \beta}{\beta}\,\mu_s.$$
   Notice that a thin hoop ($\beta = 1$, $\mu_{s,\min} = \frac{1}{2}\tan\theta$) slips on a gentler slope than a solid disk ($\beta = \frac{1}{2}$, $\mu_{s,\min} = \frac{1}{3}\tan\theta$) or solid sphere ($\beta = \frac{2}{5}$, $\mu_{s,\min} = \frac{2}{7}\tan\theta$). Whenever $\mu_s < \mu_{s,\min}$, pure rolling fails: discard $a_G = \alpha R$, set $f = \mu_k mg\cos\theta$, and solve independently $a_G = g(\sin\theta - \mu_k\cos\theta)$ and $\alpha = \mu_k g\cos\theta / (\beta R)$.
2. **Horizontal pull $P$ applied at height $h$ above center $G$:** With $+x$ rightward and friction $f$ assumed leftward, $P - f = m a_G$ and $P h + f R = \beta m R^2 (a_G/R)$ yield:
   $$a_G = \frac{P(1 + h/R)}{m(1 + \beta)}, \qquad f_{\text{req}} = P\,\frac{\beta - h/R}{1 + \beta}.$$
   Remarkably, pulling at the **zero-friction sweet-spot height** $h^* = \beta R = k_G^2 / R$ above center $G$ makes $f_{\text{req}} = 0$ identically—the body rolls without slipping even on frictionless ice! (For a billiard ball, $\beta = 2/5$, giving $h^* = \frac{2}{5}R$ above the center, or $\frac{7}{5}R$ above the table.)

For a translating rigid block of base width $b$ pushed horizontally at height $h$ above a rough floor ($\mu_s$), sliding begins when $P > \mu_s mg$ whereas tipping about the leading edge begins when $P h > mg(b/2)$; whichever threshold is lower governs the first failure mode.

## 3. Quantitative Scaling and Regime Comparison

| Rolling / Planar Kinetic Geometry | Shape Factor $\beta = k_G^2/R^2$ | No-Slip Incline $a_G / (g\sin\theta)$ | Slip Threshold $\mu_{s,\min} / \tan\theta$ | Zero-Friction Pull Height $h^* / R$ |
| --- | --- | --- | --- | --- |
| Frictionless sliding block | $0$ (no spin) | $1.000$ | $0$ | — |
| Solid uniform sphere | $2/5 = 0.400$ | $5/7 = 0.7143$ | $2/7 = 0.2857$ | $0.400$ above center ($1.40\,R$ above floor) |
| Solid circular cylinder / disk | $1/2 = 0.500$ | $2/3 = 0.6667$ | $1/3 = 0.3333$ | $0.500$ above center ($1.50\,R$ above floor) |
| Thin spherical shell | $2/3 = 0.667$ | $3/5 = 0.6000$ | $2/5 = 0.4000$ | $0.667$ above center ($1.67\,R$ above floor) |
| Thin-walled circular hoop | $1.000$ | $1/2 = 0.5000$ | $1/2 = 0.5000$ | $1.000$ above center ($2.00\,R$ top rim) |

## 4. Worked Example: Rolling Cylinder, Pin Release Reaction, and Slip Limit

First, a solid cylinder ($\beta = 0.50$, $m = 4.00\text{ kg}$, $R = 0.25\text{ m}$) rolls without slipping down a $\theta = 20.0^\circ$ ramp ($g = 9.81\text{ m/s}^2$, $\mu_s = 0.30$):

$$a_G = \frac{9.81\sin 20.0^\circ}{1 + 0.50} = \frac{3.3552}{1.50} = 2.237\text{ m/s}^2, \qquad f_{\text{req}} = 0.50(4.00)(2.237) = 4.474\text{ N}.$$

Since $f_{\max} = \mu_s mg\cos 20^\circ = 0.30(39.24)(0.9397) = 11.06\text{ N} \ge 4.474\text{ N}$ (equivalently $\mu_{s,\min} = \frac{1}{3}\tan 20^\circ = 0.1213 \le 0.30$), pure rolling holds cleanly.

Second, a uniform rod ($m = 5.00\text{ kg}$, $L = 1.00\text{ m}$) pinned at $O$ is released from rest horizontally ($\omega = 0$). Taking moments about fixed pin $O$ gives $\sum M_O = mg(L/2) = (\frac{1}{3}mL^2)\alpha \implies \alpha = \frac{3g}{2L} = 14.715\text{ rad/s}^2$. Hence $a_{G,y} = \frac{L}{2}\alpha = \frac{3}{4}g$ downward, and vertical force balance yields upward pin reaction $O_y = mg - m(\frac{3}{4}g) = \frac{1}{4}mg = 12.26\text{ N}$. Note that the free tip accelerates downward at $L\alpha = 1.50\,g > g$!

## 5. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 5.1 Model Breakdown and Experimental Confounders

1. **Rolling resistance vs. Coulomb static friction:** Ideal rigid point contact produces zero rolling-resistance moment, whereas real deformable wheels flatten at the contact patch so the resultant normal force $N$ shifts forward by rolling-resistance lever arm $a_r$, generating retarding torque $N a_r$ even during pure rolling without macro-slip.
2. **Simultaneous roll-and-slip transients:** A wheel launched with mismatched $(v_0, \omega_0)$ (such as a bowling ball or aircraft tire at touchdown) initially slides under kinetic friction $\mu_k N$ until $v_G(t)$ and $\omega(t) R$ converge, after which friction abruptly drops to the lower static requirement $f_{\text{req}}$.
3. **Painlevé friction-jamming paradoxes:** In certain high-friction slender rods sliding against a rigid floor ($\mu_k$ exceeding a critical geometric bound), rigid-body Coulomb equations can become inconsistent or non-unique because finite contact compliance controls impulsive lift-off and wedging.
4. **Out-of-plane dynamic imbalance:** Planar $\sum M_G = I_G\alpha$ assumes $I_{xz} = I_{yz} = 0$; an asymmetric linkage whose mass sits off the hinge midplane generates twisting bearing couples that require 3D Euler kinetics (Module 11).

### 5.2 Scope Boundaries

Planar kinetics equations above assume symmetric rigid bodies, point-contact Coulomb friction, and ideal frictionless hinges. Multi-body differential-algebraic constraint solvers, tire-road vehicle homologation, and machinery safety certification are explicitly excluded.
