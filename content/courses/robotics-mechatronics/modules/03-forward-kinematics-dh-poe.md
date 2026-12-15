# Serial Manipulator Forward Kinematics: Standard DH and Product of Exponentials

**Course:** Robotics and Mechatronics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical robot safety certification or regulatory claims.

## 1. Forward Kinematics Objective

Forward kinematics determines the end-effector pose $T_{0n}(q) \in SE(3)$ as an explicit deterministic function of the $n$ joint coordinates $q = (q_1, \dots, q_n)^T$ (angles $\theta_i$ for revolute joints and linear displacements $d_i$ for prismatic joints). Two complementary parameterizations dominate robotic modeling: the classical four-parameter Denavit–Hartenberg (DH) link-frame convention and the coordinate-free Product of Exponentials (PoE) screw formulation.

## 2. Standard Denavit–Hartenberg (DH) Convention

In the standard DH convention, frame $\{i\}$ is attached rigidly to link $i$ with $z_{i-1}$ aligned along joint $i$'s actuation axis and $x_i$ aligned along the common normal from $z_{i-1}$ to $z_i$. Four parameters then suffice to step from $\{i-1\}$ to $\{i\}$: joint angle $\theta_i$ about $z_{i-1}$, link offset $d_i$ along $z_{i-1}$, link length $a_i$ along $x_i$, and link twist $\alpha_i$ about $x_i$. Composing the four elementary transforms in strict order gives:

$$A_i(q_i) = \text{Rot}_z(\theta_i)\,\text{Trans}_z(d_i)\,\text{Trans}_x(a_i)\,\text{Rot}_x(\alpha_i) = \begin{bmatrix} c_{\theta_i} & -s_{\theta_i}c_{\alpha_i} & s_{\theta_i}s_{\alpha_i} & a_i c_{\theta_i} \\ s_{\theta_i} & c_{\theta_i}c_{\alpha_i} & -c_{\theta_i}s_{\alpha_i} & a_i s_{\theta_i} \\ 0 & s_{\alpha_i} & c_{\alpha_i} & d_i \\ 0 & 0 & 0 & 1 \end{bmatrix},$$

where $c_\phi = \cos\phi$ and $s_\phi = \sin\phi$. The base-to-end-effector pose is the ordered chain product $T_{0n}(q) = A_1(q_1) A_2(q_2) \cdots A_n(q_n)$. Although compact, standard DH embeds a subtle geometric fragility: when two consecutive joint axes are nearly parallel, the location of their common normal can jump discontinuously for tiny angular misalignments, complicating kinematic calibration.

## 3. Product of Exponentials (PoE) Screw Formulation

The PoE formulation avoids assigning intermediate link coordinate frames altogether. Instead, an inertial space frame $\{s\}$ and a tool/end-effector frame $\{b\}$ are fixed, the home pose $M = T_{sb}(0) \in SE(3)$ is recorded at $q = 0$, and each joint $i$ is described by its normalized screw axis $\mathcal{S}_i = (\omega_i, v_i)$ expressed in the fixed space frame at $q = 0$:

$$T_{sb}(q) = \exp([\mathcal{S}_1] q_1)\,\exp([\mathcal{S}_2] q_2)\cdots \exp([\mathcal{S}_n] q_n)\,M.$$

To see why each exponential sits to the left of $M$, recall that moving joint $n$ first acts directly on the home pose $M$ in space coordinates, after which joint $n-1$ rotates the entire distal chain about fixed space axis $\mathcal{S}_{n-1}$, and so on down to joint $1$. Alternatively, expressing screws $\mathcal{B}_i$ in the home end-effector frame $\{b\}$ reverses the matrix product to $T_{sb}(q) = M \exp([\mathcal{B}_1]q_1)\cdots \exp([\mathcal{B}_n]q_n)$. Because screw axes depend smoothly on axis direction and one point on each axis, PoE exhibits no common-normal jumps between nearly parallel axes.

## 4. Worked Example: Planar 2R Manipulator via DH and PoE

Consider a planar 2R manipulator in the $x$-$y$ plane with link lengths $L_1 = 0.60\text{ m}$ and $L_2 = 0.40\text{ m}$, evaluated at $q_1 = \pi/6\text{ rad}$ ($30^\circ$) and $q_2 = \pi/3\text{ rad}$ ($60^\circ$):

1. **Standard DH result:** With $a_1 = 0.60\text{ m}$, $a_2 = 0.40\text{ m}$, $d_i = 0$, $\alpha_i = 0$, multiplying $A_1(q_1) A_2(q_2)$ places the tip at:
   $$x = L_1\cos(q_1) + L_2\cos(q_1 + q_2) = 0.60\cos\frac{\pi}{6} + 0.40\cos\frac{\pi}{2} = 0.5196\text{ m},$$
   $$y = L_1\sin(q_1) + L_2\sin(q_1 + q_2) = 0.60\sin\frac{\pi}{6} + 0.40\sin\frac{\pi}{2} = 0.7000\text{ m}.$$
2. **Space-frame PoE verification:** At $q = 0$ (arm extended along $+x$), $M$ has translation $(L_1+L_2, 0, 0)^T = (1.00, 0, 0)^T\text{ m}$ and $R = I_3$. Joint 1 rotates about $+z$ through $(0,0,0)$ so $\mathcal{S}_1 = (0, 0, 1, 0, 0, 0)^T$. Joint 2 rotates about $+z$ through $(L_1, 0, 0)$ so $v_2 = -(0,0,1)^T \times (L_1, 0, 0)^T = (0, -L_1, 0)^T$, giving $\mathcal{S}_2 = (0, 0, 1, 0, -0.60, 0)^T$. Evaluating $\exp([\mathcal{S}_1]\pi/6)\exp([\mathcal{S}_2]\pi/3)M$ reproduces $(x, y) = (0.5196, 0.7000)\text{ m}$ with total orientation $q_1 + q_2 = \pi/2\text{ rad}$.

## 5. Model Boundaries

Idealized DH and PoE forward kinematics neglect link bending under gravity, joint-axis wobble, gearbox backlash, and thermal expansion. While link-offset errors can be identified via multi-pose calibration, forward kinematics provides no workspace collision verification or physical robot safety certification.
