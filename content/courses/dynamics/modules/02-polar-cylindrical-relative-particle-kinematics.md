# Polar ($r$-$\theta$), Cylindrical Coordinates, and Relative Constrained Particle Motion

**Course:** Engineering Dynamics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Rotating Polar and Cylindrical Coordinate Systems

When a particle is tracked by radial range $r(t)$ and azimuth angle $\theta(t)$ from a fixed origin $O$—or slides along a rotating slotted guide arm—fixed Cartesian coordinates obscure the radial and circumferential geometry of motion. Define a right-handed orthonormal cylindrical basis $(\hat{\mathbf{e}}_r, \hat{\mathbf{e}}_\theta, \hat{\mathbf{e}}_z)$ attached to the particle's instantaneous polar ray:
- $\hat{\mathbf{e}}_r$ points radially outward in the direction of increasing $r$.
- $\hat{\mathbf{e}}_\theta$ points transversely in the direction of increasing $\theta$, rotated $90^\circ$ counterclockwise from $\hat{\mathbf{e}}_r$ in the horizontal plane.
- $\hat{\mathbf{e}}_z = \hat{\mathbf{k}}$ points vertically along the fixed axial axis, perpendicular to the $r$-$\theta$ plane.

Because $\hat{\mathbf{e}}_r(\theta)$ and $\hat{\mathbf{e}}_\theta(\theta)$ rotate as $\theta(t)$ changes in time, differentiating position and velocity vectors requires differentiating both scalar coordinates *and* the moving unit vectors. Neglecting basis-vector rotation discards both centripetal acceleration and Coriolis coupling.

## 2. First-Principles Derivation: Rotating Polar Basis, Centripetal & Coriolis Terms, and Pulley-Cable Constraints

### 2.1 Differentiating Rotating Polar and Cylindrical Basis Vectors

Express the moving polar unit vectors in terms of the fixed inertial Cartesian unit vectors $(\hat{\mathbf{i}}, \hat{\mathbf{j}}, \hat{\mathbf{k}})$ as explicit functions of azimuth angle $\theta(t)$:

$$\hat{\mathbf{e}}_r(\theta) = \cos\theta\,\hat{\mathbf{i}} + \sin\theta\,\hat{\mathbf{j}}, \qquad \hat{\mathbf{e}}_\theta(\theta) = -\sin\theta\,\hat{\mathbf{i}} + \cos\theta\,\hat{\mathbf{j}}, \qquad \hat{\mathbf{e}}_z = \hat{\mathbf{k}}.$$

Differentiating each expression with respect to time $t$ via the chain rule (noting $\dot{\hat{\mathbf{i}}} = \dot{\hat{\mathbf{j}}} = \dot{\hat{\mathbf{k}}} = \mathbf{0}$) yields the fundamental polar basis rate identities:

$$\dot{\hat{\mathbf{e}}}_r = \left(-\sin\theta\,\hat{\mathbf{i}} + \cos\theta\,\hat{\mathbf{j}}\right)\dot{\theta} = \dot{\theta}\,\hat{\mathbf{e}}_\theta,$$

$$\dot{\hat{\mathbf{e}}}_\theta = \left(-\cos\theta\,\hat{\mathbf{i}} - \sin\theta\,\hat{\mathbf{j}}\right)\dot{\theta} = -\dot{\theta}\,\hat{\mathbf{e}}_r, \qquad \dot{\hat{\mathbf{e}}}_z = \mathbf{0}.$$

Notice the vector-product interpretation: defining the polar ray angular velocity vector $\boldsymbol{\omega} = \dot{\theta}\,\hat{\mathbf{e}}_z$, these identities compactly read $\dot{\hat{\mathbf{e}}}_r = \boldsymbol{\omega}\times\hat{\mathbf{e}}_r$ and $\dot{\hat{\mathbf{e}}}_\theta = \boldsymbol{\omega}\times\hat{\mathbf{e}}_\theta$.

Now differentiate the cylindrical position vector $\mathbf{r}(t) = r(t)\,\hat{\mathbf{e}}_r + z(t)\,\hat{\mathbf{e}}_z$ once using the product rule:

$$\mathbf{v} = \frac{d\mathbf{r}}{dt} = \dot{r}\,\hat{\mathbf{e}}_r + r\,\dot{\hat{\mathbf{e}}}_r + \dot{z}\,\hat{\mathbf{e}}_z = \dot{r}\,\hat{\mathbf{e}}_r + r\dot{\theta}\,\hat{\mathbf{e}}_\theta + \dot{z}\,\hat{\mathbf{e}}_z.$$

Because the three basis vectors remain mutually orthogonal at every instant, speed satisfies $|\mathbf{v}| = \sqrt{\dot{r}^2 + (r\dot{\theta})^2 + \dot{z}^2}$. Differentiating $\mathbf{v}$ a second time by applying the product rule to every scalar and rotating unit vector generates five terms before grouping:

$$\mathbf{a} = \frac{d\mathbf{v}}{dt} = \ddot{r}\,\hat{\mathbf{e}}_r + \dot{r}\,\dot{\hat{\mathbf{e}}}_r + \dot{r}\dot{\theta}\,\hat{\mathbf{e}}_\theta + r\ddot{\theta}\,\hat{\mathbf{e}}_\theta + r\dot{\theta}\,\dot{\hat{\mathbf{e}}}_\theta + \ddot{z}\,\hat{\mathbf{e}}_z.$$

Substituting $\dot{\hat{\mathbf{e}}}_r = \dot{\theta}\,\hat{\mathbf{e}}_\theta$ and $\dot{\hat{\mathbf{e}}}_\theta = -\dot{\theta}\,\hat{\mathbf{e}}_r$ and collecting radial, transverse, and axial components produces the complete cylindrical acceleration equation:

$$\mathbf{a} = \left(\ddot{r} - r\dot{\theta}^2\right)\hat{\mathbf{e}}_r + \left(r\ddot{\theta} + 2\dot{r}\dot{\theta}\right)\hat{\mathbf{e}}_\theta + \ddot{z}\,\hat{\mathbf{e}}_z.$$

Inspecting the ungrouped expansion reveals the exact physical origin of every acceleration term:
- $\ddot{r}$ is radial acceleration relative to the rotating ray.
- $-r\dot{\theta}^2$ is the strictly inward **centripetal acceleration**, generated solely by the turning of the transverse velocity vector $r\dot{\theta}\,\hat{\mathbf{e}}_\theta$ at angular rate $\dot{\theta}$.
- $r\ddot{\theta}$ is the **Euler angular-speedup acceleration** from nonuniform rotation rate $\ddot{\theta}$.
- $2\dot{r}\dot{\theta}$ is the **Coriolis acceleration**, carrying its exact factor of $2$ because *two physically distinct rates add constructively*: one $\dot{r}\dot{\theta}\,\hat{\mathbf{e}}_\theta$ arises because the radial velocity vector $\dot{r}\hat{\mathbf{e}}_r$ rotates at rate $\dot{\theta}$, and an equal second $\dot{r}\dot{\theta}\,\hat{\mathbf{e}}_\theta$ arises because expanding radial distance $r$ at rate $\dot{r}$ sweeps the particle into a faster circumferential speed $r\dot{\theta}$.

Consequently, even when angular speed is strictly constant ($\ddot{\theta} = 0$) and radial extension is steady ($\ddot{r} = 0$), transverse acceleration $a_\theta = 2\dot{r}\dot{\theta}$ stays nonzero whenever $\dot{r}\dot{\theta} \neq 0$. Note also the relation between polar slope angle $\psi$ (angle from the outward radial ray $\hat{\mathbf{e}}_r$ to the curve tangent $\hat{\mathbf{e}}_t$) and a prescribed polar path $r(\theta)$: since $d\mathbf{r} = dr\,\hat{\mathbf{e}}_r + r\,d\theta\,\hat{\mathbf{e}}_\theta$, $\tan\psi = r / (dr/d\theta)$, which is essential when projecting normal guide forces in Week 3.

### 2.2 Dependent Pulley–Cable Kinematic Constraints and Virtual-Work Duality

When multiple particles or blocks are connected by inextensible, taut cables wrapping around sheaves of fixed radii $R_j$, the geometry of each continuous cable $c$ enforces a holonomic length constraint. Establish a fixed inertial datum (such as an immovable ceiling or wall) and measure signed position coordinates $s_i(t)$ of every moving block or movable pulley parallel to the cable runs. Expressing the total length $L_c$ of cable $c$ as the sum of straight variable spans plus constant wrap arcs ($\pi R_j$) and fixed anchor offsets gives:

$$\sum_{i} n_{c,i}\,s_i(t) + L_{c,\text{const}} = L_c = \text{const},$$

where signed integer $n_{c,i}$ counts the net number of cable segments whose length increases with $+s_i$. Differentiating once and twice with respect to time eliminates all constant pulley radii and fixed span lengths cleanly:

$$\sum_{i} n_{c,i}\,v_i = 0, \qquad \sum_{i} n_{c,i}\,a_i = 0.$$

In **compound multi-cable hoists**—where cable 1 links a movable intermediate pulley $P$ to a counterweight $B$ and cable 2 links load $A$ to pulley $P$—each independent cable contributes one scalar constraint equation, reducing system degrees of freedom by one per taut cable. For example, if cable 1 anchors to pulley $P$, loops over fixed ceiling sheaves to produce $3$ vertical segments supporting $P$ plus $1$ segment down to $B$ ($3 s_P + s_B = L_1$), while cable 2 anchors to the ceiling, passes under load $A$, and attaches to the bottom of pulley $P$ (requiring $s_A > s_P$, so segments have lengths $s_A$ and $s_A - s_P$, giving $2 s_A - s_P = L_2$), differentiating twice yields:

$$3 a_P + a_B = 0 \implies a_P = -\frac{a_B}{3}, \qquad 2 a_A - a_P = 0 \implies a_A = \frac{a_P}{2} = -\frac{a_B}{6}.$$

Eliminating intermediate coordinate $s_P$ multiplies the individual velocity ratios ($3 \times 2 = 6$), demonstrating how nested pulleys produce geometric mechanical advantage. Moreover, for ideal massless, frictionless pulleys, zero net internal cable power ($\sum_i F_{i,\text{cable}}\,v_i = 0$) enforces **kinematic–static duality**: reducing load speed by a factor of $6$ multiplies quasi-static cable lifting force on load $A$ by exactly $6$.

For two translating particles $A$ and $B$ observed from a non-rotating translating reference frame attached to $A$, vector position addition $\mathbf{r}_B = \mathbf{r}_A + \mathbf{r}_{B/A}$ differentiates component-wise into $\mathbf{v}_B = \mathbf{v}_A + \mathbf{v}_{B/A}$ and $\mathbf{a}_B = \mathbf{a}_A + \mathbf{a}_{B/A}$ without Coriolis cross-terms (rotating reference frames are derived in Module 7).

## 3. Quantitative Scaling and Regime Comparison

| Motion Regime | Kinematic Parameters | Radial & Transverse Components | Dominant Physical Signature | Kinematic Constraint / Failure Mode |
| --- | --- | --- | --- | --- |
| Pure circular orbit | $\dot{r} = \ddot{r} = 0$, $\dot{\theta} = \omega_0$ | $a_r = -r\omega_0^2$, $a_\theta = 0$ | Pure inward centripetal acceleration | Radial tether or guide must supply $m r\omega_0^2$ |
| Constant-spin radial slide | $\ddot{r} = \ddot{\theta} = 0$, $\dot{r}\dot{\theta} \neq 0$ | $a_r = -r\dot{\theta}^2$, $a_\theta = 2\dot{r}\dot{\theta}$ | Nonzero Coriolis $a_\theta$ despite $\ddot{\theta} = 0$ | Guide slot must push laterally with $2m\dot{r}\dot{\theta}$ |
| Helical cylindrical spiral | $r = R_0$, $\dot{\theta} = \omega_0$, $\dot{z} = v_z$ | $a_r = -R_0\omega_0^2$, $a_\theta = 0$, $a_z = 0$ | Constant pitch angle $\tan\gamma = v_z/(R_0\omega_0)$ | Screw thread / chute geometry fixes $z(\theta)$ |
| Simple single-cable hoist | $n_A s_A + n_B s_B = L$ | $v_A/v_B = -n_B/n_A$ | 1 DOF; linear speed reduction $n_A : n_B$ | Cable slack ($T = 0$) breaks constraint inequality |
| Compound $k$-cable hoist | $k$ coupled length invariants | Ratios multiply across stages ($\prod n_j$) | Geometric reduction ($2^k$ or $n_1 n_2$) | Sheave friction compounds exponentially across stages |

## 4. Worked Example: Spiral Cam Path and Multi-Segment Hoist

Consider a pin guided along a spiral cam groove $r(\theta) = 0.20 + 0.080\,\theta\text{ m}$ at $\theta = 2.50\text{ rad}$ while the cam arm turns at constant $\dot{\theta} = 3.00\text{ rad/s}$ ($\ddot{\theta} = 0$):
1. **Radius and derivatives:** $r = 0.20 + 0.080(2.50) = 0.400\text{ m}$, $\dot{r} = 0.080\,\dot{\theta} = 0.240\text{ m/s}$, and $\ddot{r} = 0.080\,\ddot{\theta} = 0$.
2. **Velocity magnitude:** $v_r = 0.240\text{ m/s}$ and $v_\theta = 0.400(3.00) = 1.200\text{ m/s}$, giving $v = \sqrt{0.240^2 + 1.200^2} = 1.224\text{ m/s}$.
3. **Acceleration components:**
   $$a_r = 0 - 0.400(3.00)^2 = -3.600\text{ m/s}^2, \qquad a_\theta = 0 + 2(0.240)(3.00) = +1.440\text{ m/s}^2,$$
   yielding total acceleration magnitude $|\mathbf{a}| = \sqrt{(-3.600)^2 + 1.440^2} = 3.877\text{ m/s}^2$.

In a companion synthetic pulley hoist where load $A$ hangs from three vertical cable segments ($3 s_A$) and counterweight $B$ hangs from one segment ($s_B$) measured downward from a fixed ceiling, $3 s_A + s_B = L$ enforces $v_B = -3 v_A$: lifting $A$ upward at $0.40\text{ m/s}$ ($v_A = -0.40\text{ m/s}$) lowers $B$ at $v_B = +1.20\text{ m/s}$.

## 5. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 5.1 Model Breakdown and Experimental Confounders

1. **Coordinate singularity at $r \to 0$:** Polar azimuth $\theta$ becomes undefined when a particle crosses the origin $r = 0$, causing $\dot{\theta}$ to jump discontinuously by $\pi$ and producing artificial numerical spikes in $\ddot{r}$ and $r\dot{\theta}^2$ in radar or rotary-encoder trackers; Cartesian coordinates remain nonsingular through the origin.
2. **Finite-angle non-parallel cable spans:** The linear relation $\sum n_i s_i = L$ holds strictly only when cable segments stay parallel to the coordinate axes. If a pulley is mounted with horizontal offset $b$, segment length becomes $\sqrt{b^2 + s^2}$, making the velocity ratio $s/\sqrt{b^2 + s^2}$ nonlinear and position-dependent.
3. **Cable elasticity, slackness, and pulley inertia:** Real wire ropes stretch by $\Delta L = T L / (E A)$, introducing longitudinal spring oscillations that decouple instantaneous block accelerations during sudden starts. Furthermore, ropes sustain only tension ($T \ge 0$): if a descending counterweight accelerates faster than free fall, the cable goes slack and the equality constraint breaks into an inequality ($\sum n_i s_i \le L$).
4. **Angle-unit and sign-convention errors:** Substituting degrees instead of radians into $r\dot{\theta}$ or $2\dot{r}\dot{\theta}$ introduces a factor of $180/\pi \approx 57.3$ error; measuring $\theta$ clockwise reverses the right-handed sign of $\hat{\mathbf{e}}_\theta$.

### 5.2 Scope Boundaries

Polar and cylindrical expressions assume a strictly inertial origin and angle $\theta$ measured in radians from a fixed reference ray. Cable constraints neglect rope elasticity, pulley rotational inertia, and sheave slip. All figures and parameters are original synthetic kinematic models with no industrial crane, hoist, or robotics certification implied.
