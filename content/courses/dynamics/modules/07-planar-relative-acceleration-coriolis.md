# Planar Relative Acceleration, Rotating Frames, and Coriolis Acceleration

**Course:** Engineering Dynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Relative Acceleration Between Points on a Rigid Body

Differentiating the rigid-body velocity transport relation $\mathbf{v}_B = \mathbf{v}_A + \boldsymbol{\omega}\times\mathbf{r}_{B/A}$ with respect to time gives the **planar relative acceleration equation** for two points $A$ and $B$ fixed on the same rigid body:

$$\mathbf{a}_B = \mathbf{a}_A + \boldsymbol{\alpha}\times\mathbf{r}_{B/A} + \boldsymbol{\omega}\times(\boldsymbol{\omega}\times\mathbf{r}_{B/A}) = \mathbf{a}_A + \boldsymbol{\alpha}\times\mathbf{r}_{B/A} - \omega^2\mathbf{r}_{B/A},$$

where $\boldsymbol{\alpha} = \dot{\omega}\hat{k}$ is the body's angular acceleration. Notice that the relative term splits cleanly into a **tangential** component $\boldsymbol{\alpha}\times\mathbf{r}_{B/A}$ perpendicular to $\mathbf{r}_{B/A}$ and a **normal (centripetal)** component $-\omega^2\mathbf{r}_{B/A}$ directed from $B$ toward $A$.

For a wheel of radius $R$ rolling without slipping on a flat stationary track with center acceleration $\mathbf{a}_G = a_G\hat{i}$ and angular acceleration $\alpha = a_G/R$ clockwise, the ground contact point $C$ has zero tangential acceleration ($\mathbf{a}_{C,x} = a_G - \alpha R = 0$) but nonzero upward normal acceleration $\mathbf{a}_{C,y} = +\omega^2 R$! Meanwhile, the topmost point $T$ accelerates at $\mathbf{a}_T = 2 a_G\,\hat{i} - \omega^2 R\,\hat{j}$.

## 2. Motion Relative to a Rotating Reference Frame

When a pin or collar $P$ slides along a curved or straight guide on a body whose own frame $(x, y)$ rotates with angular velocity $\boldsymbol{\Omega} = \Omega\hat{k}$ and angular acceleration $\dot{\boldsymbol{\Omega}} = \dot{\Omega}\hat{k}$, the rotating frame's unit vectors $(\hat{i}', \hat{j}')$ satisfy the transport derivative identity for any vector $\mathbf{Q}$:

$$\left(\frac{d\mathbf{Q}}{dt}\right)_{\text{inertial}} = \left(\frac{d\mathbf{Q}}{dt}\right)_{\text{rel}} + \boldsymbol{\Omega} \times \mathbf{Q}.$$

Applying this operator twice to $\mathbf{r}_P = \mathbf{r}_O + \mathbf{r}_{P/O}$ yields the general five-term **rotating-frame acceleration equation**:

$$\mathbf{a}_P = \mathbf{a}_O + \dot{\boldsymbol{\Omega}}\times\mathbf{r}_{P/O} + \boldsymbol{\Omega}\times(\boldsymbol{\Omega}\times\mathbf{r}_{P/O}) + 2\boldsymbol{\Omega}\times(\mathbf{v}_{P/O})_{\text{rel}} + (\mathbf{a}_{P/O})_{\text{rel}}.$$

The first three terms give the absolute acceleration of the coincident point $P'$ attached rigidly to the rotating frame, $(\mathbf{a}_{P/O})_{\text{rel}}$ is the acceleration seen by an observer riding on the rotating frame, and $2\boldsymbol{\Omega}\times(\mathbf{v}_{P/O})_{\text{rel}}$ is the **Coriolis acceleration**.

## 3. Direction and Magnitude of the Coriolis Term

For planar motion ($\boldsymbol{\Omega} = \Omega\hat{k}$) with relative velocity $(\mathbf{v}_{P/O})_{\text{rel}}$ in the $x$-$y$ plane, the Coriolis acceleration has magnitude $2|\Omega|\,v_{\text{rel}}$ and points $90^\circ$ from $(\mathbf{v}_{P/O})_{\text{rel}}$ in the sense of rotation $\boldsymbol{\Omega}$ (via the right-hand rule $\hat{k}\times\mathbf{v}_{\text{rel}}$). If $P$ slides along a curved rotating track of local radius of curvature $\rho_{\text{rel}}$, remember to include the relative normal acceleration $v_{\text{rel}}^2 / \rho_{\text{rel}}$ inside $(\mathbf{a}_{P/O})_{\text{rel}}$.

## 4. Worked Example: Rotating Turntable Guide and Rolling-Disk Acceleration

Consider a turntable rotating counterclockwise at $\Omega = 4.00\text{ rad/s}$ and $\dot{\Omega} = 2.00\text{ rad/s}^2$ about fixed pivot $O$ ($\mathbf{a}_O = \mathbf{0}$). A slider moves radially outward along a straight groove at $r = 0.50\text{ m}$ with $v_{\text{rel}} = 1.50\text{ m/s}$ and $a_{\text{rel}} = 1.20\text{ m/s}^2$:
1. **Radial component:** $a_r = a_{\text{rel}} - \Omega^2 r = 1.20 - (4.00)^2(0.50) = 1.20 - 8.00 = -6.80\text{ m/s}^2$.
2. **Transverse component:** $a_\theta = r\dot{\Omega} + 2\Omega v_{\text{rel}} = 0.50(2.00) + 2(4.00)(1.50) = 1.00 + 12.00 = +13.00\text{ m/s}^2$.
3. **Total magnitude:** $|\mathbf{a}_P| = \sqrt{(-6.80)^2 + 13.00^2} = 14.67\text{ m/s}^2$, with Coriolis contributing $12.00\text{ m/s}^2$.

## 5. Model Assumptions and Scope Boundaries

All rotating-frame formulas treat the base coordinate system as strictly inertial and assume perfectly rigid guides with zero joint backlash. Three-dimensional rotating frames and multi-link manipulator Jacobians are treated in Week 11 and `robotics-mechatronics`.
