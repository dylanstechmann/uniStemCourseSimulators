# Planar Relative Acceleration, Rotating Frames, and Coriolis Acceleration

**Course:** Engineering Dynamics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Relative Acceleration Between Fixed Points on a Rigid Body

When two points $A$ and $B$ are permanently fixed on the same planar rigid body, differentiating the velocity transport equation $\mathbf{v}_B = \mathbf{v}_A + \boldsymbol{\omega}\times\mathbf{r}_{B/A}$ with respect to time yields the **planar rigid-body relative acceleration equation**:

$$\mathbf{a}_B = \mathbf{a}_A + \boldsymbol{\alpha}\times\mathbf{r}_{B/A} + \boldsymbol{\omega}\times\left(\boldsymbol{\omega}\times\mathbf{r}_{B/A}\right) = \mathbf{a}_A + \boldsymbol{\alpha}\times\mathbf{r}_{B/A} - \omega^2\mathbf{r}_{B/A},$$

where $\boldsymbol{\alpha} = \dot{\omega}\hat{\mathbf{k}}$ is the body's angular acceleration. The relative term separates into two orthogonal components: a **tangential** component $\boldsymbol{\alpha}\times\mathbf{r}_{B/A}$ perpendicular to $\mathbf{r}_{B/A}$ and a **normal (centripetal)** component $-\omega^2\mathbf{r}_{B/A}$ directed from $B$ toward $A$.

When a third body or collar slides along a slot or guide carried by a rotating frame, however, the relative position vector $\mathbf{r}_{P/O}$ changes in *both* magnitude and direction as viewed from the rotating body—requiring the general **Transport Theorem** and full five-term rotating-frame acceleration equation derived below.

## 2. First-Principles Derivation: The Transport Theorem and Five-Term Coriolis Acceleration

### 2.1 First-Principles Proof of the Transport Theorem

Let $\mathcal{I}$ be a fixed inertial reference frame and let $\mathcal{R}$ be a rotating reference frame whose orthonormal right-handed basis vectors $(\hat{\mathbf{e}}_1, \hat{\mathbf{e}}_2, \hat{\mathbf{e}}_3)$ rotate at instantaneous angular velocity $\boldsymbol{\omega}(t)$ relative to $\mathcal{I}$. First, establish the time derivative of each rotating basis vector $\hat{\mathbf{e}}_k$ ($k = 1, 2, 3$) as seen in $\mathcal{I}$. Because the basis remains orthonormal at every instant ($\hat{\mathbf{e}}_j \cdot \hat{\mathbf{e}}_k = \delta_{jk}$), differentiating gives:

$$\dot{\hat{\mathbf{e}}}_j \cdot \hat{\mathbf{e}}_k + \hat{\mathbf{e}}_j \cdot \dot{\hat{\mathbf{e}}}_k = 0 \implies \Omega_{kj} \equiv \dot{\hat{\mathbf{e}}}_j \cdot \hat{\mathbf{e}}_k = -\Omega_{jk}.$$

Thus the $3 \times 3$ matrix $\boldsymbol{\Omega}$ of basis-rate projections is strictly skew-symmetric ($\boldsymbol{\Omega}^T = -\boldsymbol{\Omega}$), with zero diagonal entries and three independent off-diagonal scalars $(\omega_1, \omega_2, \omega_3)$ that uniquely define the frame's angular velocity vector $\boldsymbol{\omega} = \omega_1\hat{\mathbf{e}}_1 + \omega_2\hat{\mathbf{e}}_2 + \omega_3\hat{\mathbf{e}}_3$ satisfying Poisson's kinematical equations:

$$\left.\frac{d\hat{\mathbf{e}}_k}{dt}\right|_I = \boldsymbol{\omega} \times \hat{\mathbf{e}}_k \qquad (k = 1, 2, 3).$$

Now consider *any* arbitrary time-dependent vector $\mathbf{A}(t)$ expressed in the rotating basis as $\mathbf{A}(t) = A_1(t)\hat{\mathbf{e}}_1(t) + A_2(t)\hat{\mathbf{e}}_2(t) + A_3(t)\hat{\mathbf{e}}_3(t)$. Differentiating $\mathbf{A}(t)$ in the inertial frame $\mathcal{I}$ by the product rule splits the derivative into scalar component rates plus basis-rotation rates:

$$\left.\frac{d\mathbf{A}}{dt}\right|_I = \sum_{k=1}^3 \dot{A}_k\,\hat{\mathbf{e}}_k + \sum_{k=1}^3 A_k\left.\frac{d\hat{\mathbf{e}}_k}{dt}\right|_I = \sum_{k=1}^3 \dot{A}_k\,\hat{\mathbf{e}}_k + \sum_{k=1}^3 A_k\left(\boldsymbol{\omega} \times \hat{\mathbf{e}}_k\right).$$

The first sum is precisely the time derivative observed by an observer fixed inside the rotating frame $\mathcal{R}$ (treating $\hat{\mathbf{e}}_k$ as fixed), written $\left.\frac{d\mathbf{A}}{dt}\right|_R$. Factoring $\boldsymbol{\omega}\times$ out of the second sum establishes the **Transport Theorem**:

$$\left.\frac{d\mathbf{A}}{dt}\right|_I = \left.\frac{d\mathbf{A}}{dt}\right|_R + \boldsymbol{\omega} \times \mathbf{A}.$$

Notice that applying the Transport Theorem to $\mathbf{A} = \boldsymbol{\omega}$ itself gives $\left.\frac{d\boldsymbol{\omega}}{dt}\right|_I = \left.\frac{d\boldsymbol{\omega}}{dt}\right|_R + \boldsymbol{\omega}\times\boldsymbol{\omega} = \left.\frac{d\boldsymbol{\omega}}{dt}\right|_R$, proving that the angular acceleration vector $\boldsymbol{\alpha} = \dot{\boldsymbol{\omega}}$ is identical whether differentiated in $\mathcal{I}$ or $\mathcal{R}$!

### 2.2 Derivation of the Full Five-Term Relative Acceleration Equation

Track a particle $P$ relative to the moving origin $O'$ of rotating frame $\mathcal{R}$ (which translates with $\mathbf{r}_{O'}(t)$, $\mathbf{v}_{O'}(t)$, $\mathbf{a}_{O'}(t)$ and rotates at $\boldsymbol{\omega}(t)$, $\boldsymbol{\alpha} = \dot{\boldsymbol{\omega}}$). Start from vector position addition $\mathbf{r}_P = \mathbf{r}_{O'} + \boldsymbol{\rho}$, where $\boldsymbol{\rho} \equiv \mathbf{r}_{P/O'}$.

**Step 1 — Inertial velocity:** Apply the Transport Theorem to $\boldsymbol{\rho}$:

$$\mathbf{v}_P = \left.\frac{d\mathbf{r}_P}{dt}\right|_I = \mathbf{v}_{O'} + \left.\frac{d\boldsymbol{\rho}}{dt}\right|_I = \mathbf{v}_{O'} + \mathbf{v}_{\text{rel}} + \boldsymbol{\omega} \times \boldsymbol{\rho},$$

where $\mathbf{v}_{\text{rel}} \equiv \left.\frac{d\boldsymbol{\rho}}{dt}\right|_R$ is the velocity of $P$ observed from the rotating frame $\mathcal{R}$.

**Step 2 — Inertial acceleration:** Differentiate $\mathbf{v}_P$ in $\mathcal{I}$, applying the Transport Theorem separately to $\mathbf{v}_{\text{rel}}$ and to $\boldsymbol{\rho}$ inside $\boldsymbol{\omega}\times\boldsymbol{\rho}$:

$$\mathbf{a}_P = \left.\frac{d\mathbf{v}_P}{dt}\right|_I = \mathbf{a}_{O'} + \left.\frac{d\mathbf{v}_{\text{rel}}}{dt}\right|_I + \dot{\boldsymbol{\omega}} \times \boldsymbol{\rho} + \boldsymbol{\omega} \times \left.\frac{d\boldsymbol{\rho}}{dt}\right|_I.$$

Expand the two inertial derivatives using $\left.\frac{d\mathbf{v}_{\text{rel}}}{dt}\right|_I = \mathbf{a}_{\text{rel}} + \boldsymbol{\omega}\times\mathbf{v}_{\text{rel}}$ (where $\mathbf{a}_{\text{rel}} \equiv \left.\frac{d\mathbf{v}_{\text{rel}}}{dt}\right|_R$) and $\left.\frac{d\boldsymbol{\rho}}{dt}\right|_I = \mathbf{v}_{\text{rel}} + \boldsymbol{\omega}\times\boldsymbol{\rho}$:

$$\mathbf{a}_P = \mathbf{a}_{O'} + \left(\mathbf{a}_{\text{rel}} + \boldsymbol{\omega}\times\mathbf{v}_{\text{rel}}\right) + \boldsymbol{\alpha}\times\boldsymbol{\rho} + \boldsymbol{\omega}\times\left(\mathbf{v}_{\text{rel}} + \boldsymbol{\omega}\times\boldsymbol{\rho}\right).$$

Combining the two identical $\boldsymbol{\omega}\times\mathbf{v}_{\text{rel}}$ cross terms yields the complete **five-term rotating-frame acceleration equation**:

$$\mathbf{a}_P = \underbrace{\mathbf{a}_{O'} + \boldsymbol{\alpha}\times\boldsymbol{\rho} + \boldsymbol{\omega}\times(\boldsymbol{\omega}\times\boldsymbol{\rho})}_{\mathbf{a}_{P'}\text{ (coincident frame point)}} + \underbrace{2\boldsymbol{\omega}\times\mathbf{v}_{\text{rel}}}_{\mathbf{a}_{\text{Cor}}\text{ (Coriolis)}} + \underbrace{\mathbf{a}_{\text{rel}}}_{\text{relative}}.$$

Observe the exact origin of the factor of $2$ in the **Coriolis acceleration** $\mathbf{a}_{\text{Cor}} = 2\boldsymbol{\omega}\times\mathbf{v}_{\text{rel}}$: one $\boldsymbol{\omega}\times\mathbf{v}_{\text{rel}}$ enters because the relative velocity vector $\mathbf{v}_{\text{rel}}$ is carried around by the rotating frame, and a second equal $\boldsymbol{\omega}\times\mathbf{v}_{\text{rel}}$ enters because motion at $\mathbf{v}_{\text{rel}}$ shifts the particle continuously to coincident frame points having different rotational transport velocities $\boldsymbol{\omega}\times\boldsymbol{\rho}$.

For planar motion ($\boldsymbol{\omega} = \Omega\hat{\mathbf{k}}$) with in-plane $\mathbf{v}_{\text{rel}}$, the Coriolis term has magnitude $2|\Omega|\,v_{\text{rel}}$ directed $90^\circ$ from $\mathbf{v}_{\text{rel}}$ in the rotational sense of $\boldsymbol{\omega}$. Crucially, if $P$ slides along a *curved* slot of local relative radius of curvature $\rho_{\text{rel}}$ machined into the rotating body, $\mathbf{a}_{\text{rel}}$ itself has both tangential and normal components inside $\mathcal{R}$:

$$\mathbf{a}_{\text{rel}} = \dot{v}_{\text{rel}}\,\hat{\mathbf{e}}_{t,\text{rel}} + \frac{v_{\text{rel}}^2}{\rho_{\text{rel}}}\,\hat{\mathbf{e}}_{n,\text{rel}}.$$

### 2.3 Exact Contact-Point Acceleration of a Rolling Wheel

Apply the fixed-body special case ($\mathbf{v}_{\text{rel}} = \mathbf{a}_{\text{rel}} = \mathbf{0}$) to a wheel of radius $R$ rolling without slipping to the right on a flat stationary floor with center acceleration $\mathbf{a}_G = a_G\hat{\mathbf{i}}$ and clockwise angular velocity $\boldsymbol{\omega} = -\omega\hat{\mathbf{k}}$ and angular acceleration $\boldsymbol{\alpha} = -(a_G/R)\hat{\mathbf{k}}$. For the bottom contact point $C$ ($\mathbf{r}_{C/G} = -R\hat{\mathbf{j}}$):

$$\mathbf{a}_C = a_G\hat{\mathbf{i}} + \left(-\frac{a_G}{R}\hat{\mathbf{k}}\right)\times(-R\hat{\mathbf{j}}) - \omega^2(-R\hat{\mathbf{j}}) = (a_G - a_G)\hat{\mathbf{i}} + \omega^2 R\,\hat{\mathbf{j}} = +\omega^2 R\,\hat{\mathbf{j}}.$$

Thus the horizontal slip acceleration vanishes ($a_{C,x} = 0$), while the vertical normal acceleration $a_{C,y} = +\omega^2 R > 0$ accelerates the material point upward off the track immediately after contact. At the topmost point $T$ ($\mathbf{r}_{T/G} = +R\hat{\mathbf{j}}$), the same equation gives $\mathbf{a}_T = 2 a_G\hat{\mathbf{i}} - \omega^2 R\hat{\mathbf{j}}$.

## 3. Quantitative Scaling and Regime Comparison

| Rotating-Frame Term | Mathematical Expression | Scaling Dependence | Direction Rule (Planar $\boldsymbol{\omega} = \Omega\hat{\mathbf{k}}$) | Dominant Engineering Context |
| --- | --- | --- | --- | --- |
| Origin acceleration | $\mathbf{a}_{O'}$ | Independent of $\rho, \Omega$ | Along moving origin acceleration | Translating vehicle chassis or robot base |
| Euler / tangential | $\boldsymbol{\alpha}\times\boldsymbol{\rho}$ | Linear in $\dot{\Omega}$ and $\rho$ | Perpendicular to $\boldsymbol{\rho}$ in sense of $\boldsymbol{\alpha}$ | Rapidly starting/braking flywheels & linkages |
| Centripetal | $\boldsymbol{\omega}\times(\boldsymbol{\omega}\times\boldsymbol{\rho}) = -\Omega^2\boldsymbol{\rho}$ | Quadratic in $\Omega$, linear in $\rho$ | Radially inward from $P$ toward $O'$ | High-RPM turbines, centrifuges, rolling rims |
| Coriolis | $2\boldsymbol{\omega}\times\mathbf{v}_{\text{rel}}$ | Bilinear in $\Omega$ and $v_{\text{rel}}$ | $90^\circ$ from $\mathbf{v}_{\text{rel}}$ in sense of $\boldsymbol{\omega}$ | Slotted cams, centrifugal impellers, Coriolis meters |
| Relative path normal | $(v_{\text{rel}}^2/\rho_{\text{rel}})\hat{\mathbf{e}}_{n,\text{rel}}$ | Quadratic in $v_{\text{rel}}$, inverse in $\rho_{\text{rel}}$ | Toward concave center of slot on $\mathcal{R}$ | Curved impeller vanes and cam slots |

## 4. Worked Example: Rotating Turntable Guide and Curved-Slot Acceleration

First, consider a turntable rotating counterclockwise at $\Omega = 4.00\text{ rad/s}$ and $\dot{\Omega} = 2.00\text{ rad/s}^2$ about fixed pivot $O$ ($\mathbf{a}_O = \mathbf{0}$). A slider moves radially outward along a straight groove at $r = 0.50\text{ m}$ with $v_{\text{rel}} = 1.50\text{ m/s}$ and $a_{\text{rel}} = 1.20\text{ m/s}^2$:
1. **Radial component:** $a_r = a_{\text{rel}} - \Omega^2 r = 1.20 - (4.00)^2(0.50) = 1.20 - 8.00 = -6.80\text{ m/s}^2$.
2. **Transverse component:** $a_\theta = r\dot{\Omega} + 2\Omega v_{\text{rel}} = 0.50(2.00) + 2(4.00)(1.50) = 1.00 + 12.00 = +13.00\text{ m/s}^2$.
3. **Total magnitude:** $|\mathbf{a}_P| = \sqrt{(-6.80)^2 + 13.00^2} = 14.67\text{ m/s}^2$, with Coriolis contributing $12.00\text{ m/s}^2$.

Second, suppose the groove instead curves counterclockwise at that instant with local relative radius of curvature $\rho_{\text{rel}} = 0.300\text{ m}$ while $\dot{v}_{\text{rel}} = 0$ and $\dot{\Omega} = 0$ (keeping $\Omega = 4.00\text{ rad/s}$, $r = 0.50\text{ m}$, $v_{\text{rel}} = 1.50\text{ m/s}$ radially outward). Now $\mathbf{a}_{\text{rel}} = +(1.50^2/0.300)\hat{\mathbf{e}}_\theta = +7.50\,\hat{\mathbf{e}}_\theta\text{ m/s}^2$ adds constructively to Coriolis $+12.00\,\hat{\mathbf{e}}_\theta\text{ m/s}^2$, producing $a_r = -8.00\text{ m/s}^2$, $a_\theta = +19.50\text{ m/s}^2$, and $|\mathbf{a}_P| = 21.08\text{ m/s}^2$.

## 5. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 5.1 Model Breakdown and Experimental Confounders

1. **Omitting relative curvature $v_{\text{rel}}^2/\rho_{\text{rel}}$ inside curved slots:** Analysts routinely treat $\mathbf{a}_{\text{rel}}$ as purely tangential ($\dot{v}_{\text{rel}}$) even when a slider traverses a curved guide; whenever $v_{\text{rel}} / \rho_{\text{rel}}$ is comparable to $2\Omega$, omitting relative normal acceleration creates $30\text{–}100\%$ errors in predicted contact forces.
2. **IMU accelerometer gravity and centripetal aliasing:** A MEMS accelerometer mounted at offset $\boldsymbol{\rho}$ on a rotating arm measures specific force $\mathbf{a}_P - \mathbf{g}$ rather than pure $\mathbf{a}_P$, superimposing $-\Omega^2\boldsymbol{\rho}$ and time-varying gravity projections onto the Coriolis channel unless dual-axis gyro compensation is applied.
3. **Slot clearance and contact-side reversal:** When $a_\theta$ crosses zero (e.g., $\dot{\Omega}$ opposing $2\Omega v_{\text{rel}}$), a real sliding pin jumps across radial guide clearance from one slot wall to the other, producing high-frequency impact spikes invisible to smooth kinematic equations.
4. **Non-inertial base motion:** Treating the laboratory frame as strictly inertial ignores Earth's rotation ($\Omega_\oplus \approx 7.292 \times 10^{-5}\text{ rad/s}$), which is negligible for benchtop mechanisms ($2\Omega_\oplus v \sim 10^{-4}\text{ m/s}^2$) but governs long-range ballistics and atmospheric dynamics.

### 5.2 Scope Boundaries

Rotating-frame formulas above assume an inertial base frame, rigid zero-backlash guides, and purely planar kinematics. Full 3D Euler gyroscopic kinetics appear in Module 11, while robotic manipulator Jacobians and control laws are deferred to `robotics-mechatronics` with no machinery certification claims.
