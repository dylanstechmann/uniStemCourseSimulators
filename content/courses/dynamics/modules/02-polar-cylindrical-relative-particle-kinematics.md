# Polar ($r$-$\theta$), Cylindrical Coordinates, and Relative Constrained Particle Motion

**Course:** Engineering Dynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Rotating Polar Unit Vectors and Kinematic Derivatives

When a particle is tracked by a radar range $r(t)$ and azimuth angle $\theta(t)$ (or slides along a rotating slotted arm), Cartesian coordinates are inconvenient because the guide axis turns with time. Define orthonormal polar basis vectors $\hat{u}_r$ (pointing radially outward along increasing $r$) and $\hat{u}_\theta$ (pointing transversely in the direction of increasing $\theta$, $90^\circ$ counterclockwise from $\hat{u}_r$).

Unlike fixed Cartesian unit vectors, $\hat{u}_r(\theta)$ and $\hat{u}_\theta(\theta)$ rotate as $\theta(t)$ varies. Differentiating $\hat{u}_r = \cos\theta\,\hat{i} + \sin\theta\,\hat{j}$ and $\hat{u}_\theta = -\sin\theta\,\hat{i} + \cos\theta\,\hat{j}$ with respect to time gives the fundamental basis rate identities:

$$\dot{\hat{u}}_r = \dot{\theta}\,\hat{u}_\theta, \qquad \dot{\hat{u}}_\theta = -\dot{\theta}\,\hat{u}_r.$$

Differentiating the position vector $\mathbf{r} = r\hat{u}_r$ once produces the polar velocity vector:

$$\mathbf{v} = \dot{r}\hat{u}_r + r\dot{\theta}\hat{u}_\theta, \qquad |\mathbf{v}| = \sqrt{\dot{r}^2 + (r\dot{\theta})^2}.$$

Differentiating $\mathbf{v}$ a second time and collecting $\hat{u}_r$ and $\hat{u}_\theta$ terms gives the polar acceleration components:

$$\mathbf{a} = \left(\ddot{r} - r\dot{\theta}^2\right)\hat{u}_r + \left(r\ddot{\theta} + 2\dot{r}\dot{\theta}\right)\hat{u}_\theta.$$

In cylindrical coordinates $(r, \theta, z)$, adding the fixed axial basis $\hat{u}_z = \hat{k}$ appends $\dot{z}\hat{u}_z$ to $\mathbf{v}$ and $\ddot{z}\hat{u}_z$ to $\mathbf{a}$ without altering the radial or transverse terms.

## 2. Physical Meaning of Centripetal and Coriolis Terms

Each polar acceleration term carries a distinct kinematic origin:
- $\ddot{r}$ is radial acceleration relative to the rotating line.
- $-r\dot{\theta}^2$ is the inward centripetal acceleration caused by rotation of the transverse velocity vector $r\dot{\theta}\hat{u}_\theta$.
- $r\ddot{\theta}$ is the Euler tangential acceleration from angular speedup $\ddot{\theta}$.
- $2\dot{r}\dot{\theta}$ is the Coriolis acceleration: one factor $\dot{r}\dot{\theta}$ arises because the radial speed $\dot{r}\hat{u}_r$ turns at rate $\dot{\theta}$, and a second equal factor arises because the radial distance $r$ grows at rate $\dot{r}$, enlarging the circumferential speed $r\dot{\theta}$.

Consequently, even when $\ddot{\theta} = 0$ (constant angular velocity) and $\ddot{r} = 0$ (constant radial speed), the transverse acceleration $a_\theta = 2\dot{r}\dot{\theta}$ remains nonzero whenever both $\dot{r}$ and $\dot{\theta}$ are nonzero.

## 3. Dependent Pulley-Cable Constraints and Relative Translation

When particles are linked by inextensible, taut cables wrapping over pulleys of fixed radius, the total cable length $L$ remains constant:

$$\sum_i n_i s_i + L_{\text{const}} = L \implies \sum_i n_i v_i = 0, \qquad \sum_i n_i a_i = 0,$$

where $s_i$ measures coordinate distance from a fixed datum and $n_i$ counts parallel cable segments attached to moving block $i$. For two translating particles $A$ and $B$ observed from a non-rotating frame, relative velocity and acceleration obey simple vector addition: $\mathbf{v}_B = \mathbf{v}_A + \mathbf{v}_{B/A}$ and $\mathbf{a}_B = \mathbf{a}_A + \mathbf{a}_{B/A}$.

## 4. Worked Example: Spiral Cam Path and Multi-Segment Hoist

Consider a pin guided along a spiral cam groove $r(\theta) = 0.20 + 0.080\,\theta\text{ m}$ at $\theta = 2.50\text{ rad}$ while the cam arm turns at constant $\dot{\theta} = 3.00\text{ rad/s}$ ($\ddot{\theta} = 0$):
1. **Radius and derivatives:** $r = 0.20 + 0.080(2.50) = 0.400\text{ m}$, $\dot{r} = 0.080\dot{\theta} = 0.240\text{ m/s}$, and $\ddot{r} = 0.080\ddot{\theta} = 0$.
2. **Velocity magnitude:** $v_r = 0.240\text{ m/s}$, $v_\theta = 0.400(3.00) = 1.200\text{ m/s}$, giving $v = \sqrt{0.240^2 + 1.200^2} = 1.224\text{ m/s}$.
3. **Acceleration components:**
   $$a_r = 0 - 0.400(3.00)^2 = -3.600\text{ m/s}^2, \qquad a_\theta = 0 + 2(0.240)(3.00) = +1.440\text{ m/s}^2,$$
   yielding total acceleration magnitude $|\mathbf{a}| = \sqrt{(-3.600)^2 + 1.440^2} = 3.877\text{ m/s}^2$.

In a companion synthetic pulley hoist where load $A$ hangs from three vertical cable segments ($3 s_A$) and counterweight $B$ hangs from one segment ($s_B$) measured downward from a fixed ceiling, $3 s_A + s_B = L$ enforces $v_B = -3 v_A$: lifting $A$ upward at $0.40\text{ m/s}$ ($v_A = -0.40\text{ m/s}$) lowers $B$ at $v_B = +1.20\text{ m/s}$.

## 5. Model Assumptions and Scope Boundaries

Polar and cylindrical expressions assume an inertial origin and angle $\theta$ measured in radians from a fixed reference ray. Cable constraints neglect rope elasticity, pulley rotational inertia, and slip. All numbers above are synthetic kinematic models with no industrial crane or robotics certification implied.
