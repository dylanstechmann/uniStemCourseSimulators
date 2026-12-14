# Homogeneous Transforms ($SE(3)$), Screw Twists, and Exponential Coordinates

**Course:** Robotics and Mechatronics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical robot safety certification or regulatory claims.

## 1. The Special Euclidean Group $SE(3)$

Representing complete rigid-body pose combines 3D orientation $R \in SO(3)$ with origin translation $p \in \mathbb{R}^3$ inside a single $4 \times 4$ homogeneous transformation matrix $T \in SE(3)$:

$$T_{ab} = \begin{bmatrix} R_{ab} & p_{ab} \\ 0_{1 \times 3} & 1 \end{bmatrix}, \qquad T_{ab}^{-1} = T_{ba} = \begin{bmatrix} R_{ab}^T & -R_{ab}^T p_{ab} \\ 0_{1 \times 3} & 1 \end{bmatrix}.$$

Keeping the bottom row fixed at $[0, 0, 0, 1]$ distinguishes points in $\mathbb{R}^3$ (augmented with $1$, written $\tilde{p}_b = [p_b^T, 1]^T$) from free direction or velocity vectors (augmented with $0$, written $\tilde{d}_b = [d_b^T, 0]^T$). Multiplying $T_{ab}\tilde{p}_b$ produces $R_{ab}p_b + p_{ab}$ while $T_{ab}\tilde{d}_b$ rotates $d_b$ without translating it. Notice that $T_{ab}^{-1}$ does not negate $p_{ab}$ directly; it rotates $-p_{ab}$ into frame $\{b\}$ via $-R_{ab}^T p_{ab}$. Like $SO(3)$, $SE(3)$ forms a non-abelian matrix Lie group because rotations and translations fail to commute.

## 2. Twists, Screw Axes, and Chasles' Theorem

Differentiating a smooth trajectory $T(t) \in SE(3)$ defines the instantaneous spatial velocity or twist $\mathcal{V} = (\omega, v) \in \mathbb{R}^6$, combining angular velocity $\omega \in \mathbb{R}^3$ and linear velocity $v \in \mathbb{R}^3$. Its $4 \times 4$ matrix representation in the Lie algebra $\mathfrak{se}(3)$ is:

$$[\mathcal{V}] = \begin{bmatrix} [\omega] & v \\ 0_{1 \times 3} & 0 \end{bmatrix}.$$

By Chasles' theorem, every finite rigid displacement in $SE(3)$ can be achieved by rotating around a fixed screw axis in space while translating along that exact same axis. When $\omega \neq 0$, the helical pitch $h$ (meters of axial translation per radian of rotation) is:

$$h = \frac{\omega \cdot v}{\|\omega\|_2^2}.$$

A pure revolute joint ($h = 0$) rotating about unit axis $\hat{\omega}$ through point $q \in \mathbb{R}^3$ has normalized screw axis $\mathcal{S} = (\hat{\omega}, -\hat{\omega} \times q)$, because the body point momentarily passing through the frame origin moves at $\hat{\omega} \times (0 - q) = -\hat{\omega} \times q$. Conversely, a pure prismatic joint ($\omega = 0$, $h \to \infty$) translates along unit direction $\hat{v}$ with normalized screw $\mathcal{S} = (0, \hat{v})$. Integrating a constant screw $\mathcal{S} = (\hat{\omega}, v)$ over angle/distance $\theta$ produces the $SE(3)$ exponential $\exp([\mathcal{S}]\theta)$:

$$\exp([\mathcal{S}]\theta) = \begin{bmatrix} e^{[\hat{\omega}]\theta} & G(\theta)v \\ 0_{1 \times 3} & 1 \end{bmatrix}, \qquad G(\theta) = I_3\theta + (1 - \cos\theta)[\hat{\omega}] + (\theta - \sin\theta)[\hat{\omega}]^2$$

for $\|\hat{\omega}\|_2 = 1$, and simply $\exp([\mathcal{S}]\theta) = \begin{bmatrix} I_3 & \hat{v}\theta \\ 0 & 1 \end{bmatrix}$ when $\omega = 0$.

## 3. Adjoint Maps and Twist-Wrench Power Duality

Transforming a 6D twist $\mathcal{V}_b$ from frame $\{b\}$ to frame $\{a\}$ given $T_{ab} = (R_{ab}, p_{ab})$ uses the $6 \times 6$ adjoint matrix $[\text{Ad}_{T_{ab}}]$:

$$[\text{Ad}_{T_{ab}}] = \begin{bmatrix} R_{ab} & 0_{3 \times 3} \\ [p_{ab}]R_{ab} & R_{ab} \end{bmatrix}, \qquad \mathcal{V}_a = [\text{Ad}_{T_{ab}}]\mathcal{V}_b.$$

Because instantaneous mechanical power $\mathcal{F}^T \mathcal{V} = m^T \omega + f^T v$ must be invariant to the choice of reference frame ($\mathcal{F}_a^T \mathcal{V}_a = \mathcal{F}_b^T \mathcal{V}_b$), a spatial wrench $\mathcal{F} = (m, f)$ transforms via the transpose inverse:

$$\mathcal{F}_b = [\text{Ad}_{T_{ab}}]^T \mathcal{F}_a, \qquad m_b = R_{ab}^T m_a + R_{ab}^T (f_a \times p_{ab}) \text{ (or } m_a = R_{ab}m_b + p_{ab} \times (R_{ab}f_b)\text{)}.$$

This adjoint duality underpins all Jacobian force-torque mappings in multi-link manipulators.

## 4. Worked Example: Point Mapping, Inverse Pose, and Screw Pitch

Let $T_{ab} \in SE(3)$ have rotation $R_z(\pi/2)$ and translation $p_{ab} = (0.40, -0.20, 0.15)^T\text{ m}$:

1. **Mapping point $p_b = (0.30, 0.10, 0)^T\text{ m}$ into $\{a\}$:** Since $R_z(\pi/2)$ maps $(x, y, z)^T \mapsto (-y, x, z)^T$,
   $$p_a = \begin{bmatrix} -0.10 \\ 0.30 \\ 0 \end{bmatrix} + \begin{bmatrix} 0.40 \\ -0.20 \\ 0.15 \end{bmatrix} = \begin{bmatrix} 0.30 \\ 0.10 \\ 0.15 \end{bmatrix}\text{ m}.$$
2. **Inverse transform translation:** $T_{ba}$ maps the origin of $\{a\}$ into $\{b\}$ at $-R_{ab}^T p_{ab}$:
   $$-R_z(-\pi/2)\begin{bmatrix} 0.40 \\ -0.20 \\ 0.15 \end{bmatrix} = -\begin{bmatrix} -0.20 \\ -0.40 \\ 0.15 \end{bmatrix} = \begin{bmatrix} 0.20 \\ 0.40 \\ -0.15 \end{bmatrix}\text{ m}.$$
3. **Helical pitch check:** For a twist $\mathcal{V}$ with $\omega = (0, 0, 2.00)^T\text{ rad/s}$ and $v = (0.40, -0.60, 0.30)^T\text{ m/s}$, $h = (2.00 \times 0.30)/2.00^2 = 0.150\text{ m/rad}$.

## 5. Model Boundaries

$SE(3)$ rigid transforms assume zero backlash, perfectly rigid links, and exact joint encoder alignment. Practical calibration residuals and physical robot safeguarding standards are outside the scope of idealized homogeneous matrix algebra.
