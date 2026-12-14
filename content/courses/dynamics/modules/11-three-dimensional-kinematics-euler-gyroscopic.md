# Three-Dimensional Rigid-Body Kinematics, Inertia Tensor, Principal Axes, and Euler Gyroscopic Equations

**Course:** Engineering Dynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Three-Dimensional Angular Velocity, Inertia Tensor, and Angular Momentum

In three dimensions, finite rotations do **not** commute, yet instantaneous angular velocity vectors add linearly: $\boldsymbol{\omega} = \boldsymbol{\omega}_1 + \boldsymbol{\omega}_2$. If a body-fixed frame rotates at $\boldsymbol{\Omega}$, the absolute angular acceleration of the body is $\boldsymbol{\alpha} = \dot{\boldsymbol{\omega}}_{\text{rel}} + \boldsymbol{\Omega}\times\boldsymbol{\omega}$.

About center of mass $G$ (or fixed point $O$), the 3D mass distribution is described by the symmetric $3\times 3$ **inertia tensor** $\mathbf{I}$, containing diagonal moments $I_{xx} = \int (y^2 + z^2)\,dm$ (and cyclic $I_{yy}, I_{zz}$) and off-diagonal **products of inertia** $I_{xy} = \int x y\,dm$ (with $I_{xz}, I_{yz}$). In body coordinates, angular momentum is the matrix-vector product $\mathbf{H}_G = \mathbf{I}\boldsymbol{\omega}$ (using positive integral convention $H_x = I_{xx}\omega_x - I_{xy}\omega_y - I_{xz}\omega_z$, or equivalently signed tensor entries). Notice that whenever a body possesses a plane of mass symmetry (e.g., $x$-$y$ plane), products $I_{xz} = I_{yz} = 0$.

If an unbalanced rotor spins at rate $\omega$ about the $z$-axis with nonzero product of inertia $I_{xz} \neq 0$, its angular momentum vector $\mathbf{H}_G = -I_{xz}\omega\,\hat{i}' + I_{zz}\omega\,\hat{k}'$ is tilted away from the spin axis and precesses with the rotor, demanding a rotating **dynamic bearing couple** $\mathbf{M}_{\text{dyn}} = \boldsymbol{\omega}\times\mathbf{H}_G$ of magnitude $|I_{xz}|\omega^2$ even when static CG sits on the shaft axis!

## 2. Principal Axes, Euler's Equations, and Intermediate-Axis Stability

For every rigid body, there exists an orthogonal triad of **principal axes** $(1, 2, 3)$ in which all products of inertia vanish ($I_{12} = I_{23} = I_{31} = 0$) and $\mathbf{H}_G = (I_1\omega_1, I_2\omega_2, I_3\omega_3)$. Differentiating $\mathbf{H}_G$ in the rotating principal body frame ($\dot{\mathbf{H}}_G + \boldsymbol{\omega}\times\mathbf{H}_G = \sum\mathbf{M}_G$) yields **Euler's Equations of Motion**:

$$\sum M_1 = I_1\dot{\omega}_1 - (I_2 - I_3)\omega_2\omega_3,$$
$$\sum M_2 = I_2\dot{\omega}_2 - (I_3 - I_1)\omega_3\omega_1,$$
$$\sum M_3 = I_3\dot{\omega}_3 - (I_1 - I_2)\omega_1\omega_2.$$

In **torque-free motion** ($\sum\mathbf{M}_G = \mathbf{0}$), both rotational kinetic energy $T = \frac{1}{2}(I_1\omega_1^2 + I_2\omega_2^2 + I_3\omega_3^2)$ and angular momentum magnitude $|\mathbf{H}_G|$ remain conserved. Linearizing small perturbations about steady spin along principal axis $k$ demonstrates the **intermediate-axis (tennis-racket) theorem**: if $I_1 < I_2 < I_3$, spin about the minimum ($I_1$) and maximum ($I_3$) inertia axes is neutrally stable, whereas spin about the intermediate axis ($I_2$) is exponentially unstable.

## 3. Steady Gyroscopic Precession

Consider an axisymmetric top or flywheel ($I_1 = I_2 = I_t$, axial $I_3 = I_a$) spinning at $\omega_s$ about its symmetry axis inclined at fixed nutation angle $\theta$ from vertical while precessing steadily about the vertical axis at $\omega_p$. Resolving $\boldsymbol{\omega}$ and $\boldsymbol{\Omega}_{\text{frame}}$ in the precessing frame yields the exact **steady-precession moment** required perpendicular to the vertical–spin plane:

$$M = \left[I_a\omega_s + (I_a - I_t)\omega_p\cos\theta\right]\omega_p\sin\theta.$$

In the horizontal-spin limit ($\theta = 90^\circ$) or rapid-spin gyroscopic approximation ($\omega_s \gg \omega_p$), this reduces cleanly to $M = I_a \omega_s \omega_p \sin\theta$.

## 4. Worked Example: Steady Precession and Dynamic Bearing Reaction

First, an axisymmetric flywheel ($I_a = 0.0500\text{ kg}\cdot\text{m}^2$) spins horizontally ($\theta = 90^\circ$) at $\omega_s = 100\text{ rad/s}$ while precessing steadily at $\omega_p = 3.00\text{ rad/s}$. The required horizontal torque is $M = I_a\omega_s\omega_p = 0.0500(100)(3.00) = 15.0\text{ N}\cdot\text{m}$.

Second, suppose two point masses $m_p = 0.40\text{ kg}$ each sit at opposite ends of a massless crossbar ($r = 0.25\text{ m}$) tilted at $\alpha_0 = 30.0^\circ$ to a vertical shaft spanning bearings $L_b = 0.80\text{ m}$ apart at $\omega = 50.0\text{ rad/s}$. The product of inertia is $|I_{xz}| = 2 m_p r^2 \sin\alpha_0\cos\alpha_0 = 2(0.40)(0.0625)(0.500)(0.8660) = 0.02165\text{ kg}\cdot\text{m}^2$, generating dynamic bearing reactions:

$$R_{\text{dyn}} = \frac{|I_{xz}|\omega^2}{L_b} = \frac{0.02165(2500)}{0.80} = 67.66\text{ N}.$$

## 5. Model Assumptions and Scope Boundaries

Euler equations assume rigid rotors without shaft flexibility, bearing clearance, or internal fluid slosh, and neglect nutation-damping transients. Spacecraft attitude control laws and quaternion estimation are deferred to advanced controls and aerospace curricula.
