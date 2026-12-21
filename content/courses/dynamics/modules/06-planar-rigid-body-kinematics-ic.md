# Planar Rigid-Body Kinematics: Translation, Fixed-Axis Rotation, and Instantaneous Centers

**Course:** Engineering Dynamics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Degrees of Freedom and Planar Motion Modes

Unlike a point mass, a rigid body preserves the Euclidean distance between every pair of material points ($|\mathbf{r}_{B/A}| = \text{const}$ for all $A, B$ in the body). A rigid lamina constrained to move parallel to the fixed $x$-$y$ plane therefore possesses exactly three degrees of freedom: two Cartesian coordinates $(x_A, y_A)$ of an arbitrary body-fixed reference point $A$ and one orientation angle $\theta(t)$ measured counterclockwise from the inertial $+x$-axis to a reference line scribed on the body.

General plane motion combines translation and rotation simultaneously, encompassing three foundational special cases:
- **Pure translation ($\omega = \dot{\theta} = 0$):** Every material point shares the exact same velocity vector ($\mathbf{v}_B = \mathbf{v}_A$) and traces congruent (either straight or curved) trajectories.
- **Fixed-axis rotation ($\mathbf{v}_O = \mathbf{0}$):** Every point moves in a circle about fixed pivot $O$ with tangential speed $v_B = \omega\,r_{B/O}$ perpendicular to $\mathbf{r}_{B/O}$.
- **Rolling without slipping:** A circular body in contact with a stationary track satisfies zero instantaneous slip at the contact point $C$ ($\mathbf{v}_C = \mathbf{0}$), coupling translation directly to rotation.

## 2. First-Principles Derivation: Rigid-Body Velocity Field, Instantaneous Center Proof, and Rolling Constraints

### 2.1 Derivation of the Planar Rigid-Body Velocity Field

Let $A$ and $B$ be two material points fixed to a planar rigid body. Attach a body-fixed orthonormal frame $(\hat{\mathbf{b}}_1, \hat{\mathbf{b}}_2)$ rotated by angle $\theta(t)$ counterclockwise relative to the inertial frame $(\hat{\mathbf{i}}, \hat{\mathbf{j}})$, so the relative position vector $\mathbf{r}_{B/A} = \mathbf{r}_B - \mathbf{r}_A$ has constant body components $(u, w)$:

$$\mathbf{r}_{B/A}(t) = u\,\hat{\mathbf{b}}_1(t) + w\,\hat{\mathbf{b}}_2(t) = \mathbf{R}(\theta)\begin{bmatrix} u \\ w \end{bmatrix}, \qquad \mathbf{R}(\theta) = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}.$$

Because the rigidity constraint $|\mathbf{r}_{B/A}|^2 = u^2 + w^2 = \text{const}$ implies $\mathbf{r}_{B/A}\cdot\dot{\mathbf{r}}_{B/A} = 0$, the relative velocity $\dot{\mathbf{r}}_{B/A}$ must be strictly orthogonal to $\mathbf{r}_{B/A}$. Differentiating $\mathbf{R}(\theta)$ explicitly using $\dot{\mathbf{R}}\mathbf{R}^T$ yields a skew-symmetric angular-velocity operator:

$$\dot{\mathbf{R}}(\theta)\mathbf{R}(\theta)^T = \dot{\theta}\begin{bmatrix} -\sin\theta & -\cos\theta \\ \cos\theta & -\sin\theta \end{bmatrix}\begin{bmatrix} \cos\theta & \sin\theta \\ -\sin\theta & \cos\theta \end{bmatrix} = \begin{bmatrix} 0 & -\omega \\ \omega & 0 \end{bmatrix},$$

where $\omega = \dot{\theta}$. Applying this operator to $\mathbf{r}_{B/A} = \Delta x\,\hat{\mathbf{i}} + \Delta y\,\hat{\mathbf{j}}$ produces $\dot{\mathbf{r}}_{B/A} = -\omega\Delta y\,\hat{\mathbf{i}} + \omega\Delta x\,\hat{\mathbf{j}} = \boldsymbol{\omega}\times\mathbf{r}_{B/A}$ with $\boldsymbol{\omega} = \omega\hat{\mathbf{k}}$. Differentiating $\mathbf{r}_B = \mathbf{r}_A + \mathbf{r}_{B/A}$ therefore establishes the exact **planar rigid-body velocity field**:

$$\mathbf{v}_B = \mathbf{v}_A + \boldsymbol{\omega} \times \mathbf{r}_{B/A}.$$

Notice a fundamental invariant: the angular velocity $\boldsymbol{\omega} = \omega\hat{\mathbf{k}}$ is an intrinsic property of the *entire rigid body*, completely independent of which reference point $A$ is chosen. Furthermore, projecting $\mathbf{v}_B - \mathbf{v}_A = \boldsymbol{\omega}\times\mathbf{r}_{B/A}$ onto the line $AB$ gives $(\mathbf{v}_B - \mathbf{v}_A)\cdot\mathbf{r}_{B/A} = 0$, proving that the velocity components of any two points *along the line connecting them* must always be equal—a rapid diagnostic check for planar linkage calculations.

### 2.2 Algebraic and Geometric Proof of the Instantaneous Center of Zero Velocity (IC)

Whenever a rigid lamina in planar motion has nonzero angular velocity ($\omega \neq 0$), we ask whether there exists a point $I$ (either physically inside the lamina or on its rigid geometric extension) whose instantaneous velocity vanishes ($\mathbf{v}_I = \mathbf{0}$). Substituting $B = I$ into the velocity field equation requires solving:

$$\mathbf{v}_I = \mathbf{v}_A + \boldsymbol{\omega} \times \mathbf{r}_{I/A} = \mathbf{0} \implies \boldsymbol{\omega} \times \mathbf{r}_{I/A} = -\mathbf{v}_A.$$

Take the vector cross product of both sides from the left with $\boldsymbol{\omega}$ and apply the BAC–CAB triple-product identity $\mathbf{a}\times(\mathbf{b}\times\mathbf{c}) = (\mathbf{a}\cdot\mathbf{c})\mathbf{b} - (\mathbf{a}\cdot\mathbf{b})\mathbf{c}$:

$$\boldsymbol{\omega} \times (\boldsymbol{\omega} \times \mathbf{r}_{I/A}) = (\boldsymbol{\omega}\cdot\mathbf{r}_{I/A})\boldsymbol{\omega} - (\boldsymbol{\omega}\cdot\boldsymbol{\omega})\mathbf{r}_{I/A} = -\boldsymbol{\omega} \times \mathbf{v}_A.$$

Because the motion is purely planar, $\boldsymbol{\omega} = \omega\hat{\mathbf{k}}$ is perpendicular to the in-plane displacement $\mathbf{r}_{I/A}$, so $\boldsymbol{\omega}\cdot\mathbf{r}_{I/A} = 0$. Solving explicitly for $\mathbf{r}_{I/A}$ yields a **unique closed-form position vector** for the Instantaneous Center whenever $\omega \neq 0$:

$$\mathbf{r}_{I/A} = \frac{\boldsymbol{\omega} \times \mathbf{v}_A}{\omega^2}.$$

Three geometric theorems follow directly from this exact proof:
1. **Perpendicularity & distance:** Since $\mathbf{r}_{I/A}$ is proportional to $\boldsymbol{\omega}\times\mathbf{v}_A$, the segment $AI$ is strictly perpendicular to $\mathbf{v}_A$, lies to the left of $\mathbf{v}_A$ when $\omega > 0$ (CCW) and to the right when $\omega < 0$ (CW), and has length $r_{I/A} = |\mathbf{v}_A| / |\omega|$.
2. **Intersection of velocity normals:** Because the identical construction holds for every other point $B$ ($\mathbf{r}_{I/B} \perp \mathbf{v}_B$), whenever $\mathbf{v}_A$ and $\mathbf{v}_B$ are non-parallel, the perpendiculars drawn at $A$ and $B$ intersect uniquely at $I$. When $\mathbf{v}_A \parallel \mathbf{v}_B$ and perpendicular to line $AB$ with $v_A \neq v_B$, similar triangles through the tips of $\mathbf{v}_A$ and $\mathbf{v}_B$ locate $I$ on line $AB$ via $v_A/r_{A/I} = v_B/r_{B/I} = \omega$.
3. **Instantaneous pure rotation:** Setting reference point $A = I$ ($\mathbf{v}_I = \mathbf{0}$) collapses the entire velocity field of the lamina at that instant to pure rotation about $I$:
   $$\mathbf{v}_P = \boldsymbol{\omega} \times \mathbf{r}_{P/I}, \qquad |\mathbf{v}_P| = |\omega|\,r_{P/I}.$$

In the limit $\omega \to 0$ (pure translation), $r_{I/A} = v_A / |\omega| \to \infty$ and the IC recedes to infinity along the normal to $\mathbf{v}_A$. Crucially, the IC condition $\mathbf{v}_I = \mathbf{0}$ holds **only for velocity at that single instant**: as the body moves, the geometric locus of ICs migrates along space and body centrodes, so the material point currently at $I$ generally has nonzero acceleration ($\mathbf{a}_I \neq \mathbf{0}$).

### 2.3 Rolling-Without-Slipping Kinematic Constraint (Flat and Curved Tracks)

Consider a circular wheel of radius $R$ rolling without slipping on a stationary flat track (horizontal $+x$ rightward, $+y$ upward). No slip enforces zero relative tangential velocity at the bottom contact point $C$: $\mathbf{v}_C = \mathbf{0}$, making $C$ the instantaneous center $I$. Writing $\mathbf{r}_{G/C} = R\,\hat{\mathbf{j}}$ and $\boldsymbol{\omega} = \omega\,\hat{\mathbf{k}}$ (CCW positive) gives:

$$\mathbf{v}_G = \mathbf{v}_C + \boldsymbol{\omega}\times\mathbf{r}_{G/C} = \mathbf{0} + (\omega\hat{\mathbf{k}})\times(R\hat{\mathbf{j}}) = -\omega R\,\hat{\mathbf{i}}.$$

Thus clockwise rotation ($\omega = -\Omega < 0$) corresponds to rightward center motion $v_G = +\Omega R$, and any point on the rim at distance $r_{P/C}$ from $C$ moves at speed $\Omega\,r_{P/C}$—in particular, the topmost point $T$ ($r_{T/C} = 2R$) moves horizontally at $v_T = 2 v_G$.

What if the wheel rolls without slipping inside or outside a stationary circular track of radius $R_0$? The center $G$ now traces a circular arc of radius $R_G = R_0 \pm R$ (plus for exterior track, minus for interior track). Zero velocity at contact point $C$ still enforces $v_G = |\omega| R$ instantaneously, so the center's angular travel rate $\dot{\phi} = v_G / R_G$ relates to wheel spin $\omega$ by $|\omega| = (R_G / R)|\dot{\phi}|$, while $G$'s normal acceleration acquires an extra path-curvature term $a_{G,n} = v_G^2 / R_G$.

## 3. Quantitative Scaling and Regime Comparison

| Planar Kinematic Mode | Angular Rate $\omega$ | IC Location $I$ | Velocity Distribution $\mathbf{v}_P$ | Acceleration Warning at IC |
| --- | --- | --- | --- | --- |
| Pure translation | $\omega = 0$ | At infinity ($\perp \mathbf{v}$) | Uniform $\mathbf{v}_P = \mathbf{v}_G$ | All points share $\mathbf{a}_P = \mathbf{a}_G$ |
| Fixed-axis rotation | $\omega \neq 0$ | Permanent fixed pivot $O$ | $v_P = |\omega| r_{P/O} \perp \mathbf{r}_{P/O}$ | $\mathbf{a}_O = \mathbf{0}$ permanently |
| Pure rolling on flat track | $\omega = -v_G/R$ | Contact point $C$ ($r_{G/C} = R$) | $v_C = 0$, $v_G = |\omega| R$, $v_T = 2 v_G$ | $\mathbf{a}_C = +\omega^2 R\,\hat{\mathbf{j}} \neq \mathbf{0}$ upward |
| Stepped spool / rack drive | $\omega = v_{\text{cable}}/(R \pm r)$ | Contact point $C$ (if rolling) | $v_G = \omega R$; cable speed depends on wrap side | Never set $\mathbf{a}_C = \mathbf{0}$ in kinetics |
| Articulated slider-crank | $\omega_{BC} = \omega_{BC}(\theta)$ | Intersection of crank line & slider normal | $v_P = |\omega_{BC}| r_{P/I}$ across rod $BC$ | IC migrates continuously; $\mathbf{a}_I \neq \mathbf{0}$ |

## 4. Worked Example: Sliding Bar IC and Algebraic IC Verification

A uniform bar $AB$ of length $L = 3.00\text{ m}$ has end $A$ moving downward along a vertical wall at $v_A = 2.40\text{ m/s}$ while end $B$ slides rightward along the horizontal floor when the bar makes angle $\theta = 36.87^\circ$ ($\cos\theta = 0.800$, $\sin\theta = 0.600$) with the floor:
1. **IC coordinates:** The perpendicular to vertical $\mathbf{v}_A$ is horizontal; the perpendicular to horizontal $\mathbf{v}_B$ is vertical. They intersect at $(x_B, y_A)$, giving $r_{A/I} = L\cos\theta = 2.40\text{ m}$ and $r_{B/I} = L\sin\theta = 1.80\text{ m}$.
2. **Angular velocity:** $\omega = \frac{v_A}{r_{A/I}} = \frac{2.40}{2.40} = 1.000\text{ rad/s}$ CCW ($\boldsymbol{\omega} = +1.000\hat{\mathbf{k}}\text{ rad/s}$).
3. **Algebraic IC cross-check:** Using $\mathbf{v}_A = -2.40\,\hat{\mathbf{j}}\text{ m/s}$, the closed-form formula gives $\mathbf{r}_{I/A} = (\boldsymbol{\omega}\times\mathbf{v}_A)/\omega^2 = (1.000\hat{\mathbf{k}}\times(-2.40\hat{\mathbf{j}}))/1.000^2 = +2.40\,\hat{\mathbf{i}}\text{ m}$, placing $I$ exactly $2.40\text{ m}$ directly to the right of $A$.
4. **Floor-end and midpoint speeds:** $v_B = \omega\,r_{B/I} = 1.000(1.80) = 1.800\text{ m/s}$, and the midpoint $G$ at distance $r_{G/I} = \sqrt{(1.20)^2 + (0.90)^2} = 1.50\text{ m}$ from $I$ moves at $v_G = 1.000(1.50) = 1.500\text{ m/s}$.

## 5. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 5.1 Model Breakdown and Experimental Confounders

1. **Micro-slip and tire creep in real rolling contacts:** Pneumatic tires and compliant rollers deform into a finite contact patch containing both stick and slip zones; longitudinal creep of $1\text{–}3\%$ makes $v_G \neq |\omega| R$ under braking or drive torque, shifting the true IC slightly above or below the geometric track surface.
2. **Ill-conditioned IC intersections near parallel velocities:** In a four-bar or slider-crank mechanism near toggle or parallel-crank configurations, velocity perpendiculars intersect at shallow angles, causing tiny angular measurement errors ($\pm 0.5^\circ$) in encoder readings to produce massive geometric errors in inferred $r_{P/I}$.
3. **Joint backlash and link elasticity:** Real pin clearances allow finite impact rattle when link velocities reverse, and high-speed slender connecting rods flex elastically, violating $|\mathbf{r}_{B/A}| = \text{const}$ and adding structural vibration velocity on top of rigid-body kinematics.
4. **Confusing zero velocity with zero acceleration:** Treating $\mathbf{a}_I = \mathbf{0}$ at the IC of a rolling wheel or linkage is the single most common kinematics error; acceleration analysis always requires the relative acceleration transport equations of Module 7.

### 5.2 Scope Boundaries

Planar rigid-body kinematics assumes zero elastic link deformation, ideal zero-clearance pins, and strictly 2D motion parallel to an inertial plane. Spatial 3D screw theory, compliant mechanism design, and machine-guarding or robotics safety certification are explicitly excluded.
