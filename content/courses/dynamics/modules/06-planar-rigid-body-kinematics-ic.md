# Planar Rigid-Body Kinematics: Translation, Fixed-Axis Rotation, and Instantaneous Centers

**Course:** Engineering Dynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Degrees of Freedom and General Planar Velocity Transport

Unlike a particle, a rigid body maintains constant distance between every pair of material points ($|\mathbf{r}_{B/A}| = \text{const}$), so a rigid lamina moving in the $x$-$y$ plane possesses three degrees of freedom: two translations $(x_A, y_A)$ of a reference point $A$ and one orientation angle $\theta$. Differentiating $\mathbf{r}_B = \mathbf{r}_A + \mathbf{r}_{B/A}$ yields the fundamental **planar relative velocity equation**:

$$\mathbf{v}_B = \mathbf{v}_A + \boldsymbol{\omega} \times \mathbf{r}_{B/A},$$

where $\boldsymbol{\omega} = \omega\hat{k}$ is the body's unique instantaneous angular velocity vector (shared identically by every line scribed on the rigid body). In component form with $\mathbf{r}_{B/A} = \Delta x\,\hat{i} + \Delta y\,\hat{j}$, $\boldsymbol{\omega}\times\mathbf{r}_{B/A} = -\omega\Delta y\,\hat{i} + \omega\Delta x\,\hat{j}$.

Three pure motion modes follow directly:
- **Translation ($\boldsymbol{\omega} = \mathbf{0}$):** Every point has identical velocity $\mathbf{v}_B = \mathbf{v}_A$.
- **Fixed-axis rotation ($\mathbf{v}_O = \mathbf{0}$):** $v_B = \omega r_{B/O}$ perpendicular to $\mathbf{r}_{B/O}$.
- **Rolling without slipping on a stationary flat surface:** The contact point $C$ has zero instantaneous velocity ($\mathbf{v}_C = \mathbf{0}$), enforcing $v_G = \omega R$ for wheel center $G$ at radius $R$.

## 2. Instantaneous Center of Zero Velocity (IC)

For any planar rigid body in general plane motion with nonzero angular velocity ($\omega \neq 0$), there exists at each instant a unique point $I$ (on the body or on its rigid geometric extension) whose instantaneous velocity vanishes ($\mathbf{v}_I = \mathbf{0}$). Choosing $A = I$ reduces the relative velocity equation to pure instantaneous rotation about $I$:

$$\mathbf{v}_P = \boldsymbol{\omega} \times \mathbf{r}_{P/I}, \qquad v_P = \omega\,r_{P/I}.$$

The IC is located geometrically via three standard constructions:
1. **Two non-parallel velocities $\mathbf{v}_A$ and $\mathbf{v}_B$:** Draw perpendiculars to $\mathbf{v}_A$ at $A$ and to $\mathbf{v}_B$ at $B$; their intersection is $I$.
2. **Parallel unequal velocities perpendicular to line $AB$:** Construct the straight line joining the tips of the velocity vectors $\mathbf{v}_A$ and $\mathbf{v}_B$; its intersection with line $AB$ locates $I$ by similar triangles ($v_A / r_{A/I} = v_B / r_{B/I} = \omega$).
3. **Rolling without slipping:** The contact point $C$ is automatically the IC, so the topmost point $T$ ($2R$ from $C$) moves at $v_T = 2 v_G$.

Crucially, the IC has **zero instantaneous velocity** ($\mathbf{v}_I = \mathbf{0}$) **only at that instant**—its acceleration $\mathbf{a}_I$ is generally **not zero** (for a rolling wheel, $\mathbf{a}_C = \omega^2 R$ directed upward toward the center!). Never substitute $\mathbf{a}_I = \mathbf{0}$ into acceleration equations.

## 3. Slider-Crank and Linkage Velocity Analysis

In articulated mechanisms such as a crank–connecting-rod–slider assembly, the angular velocity $\omega_{AB}$ of input crank $AB$ determines pin velocity $\mathbf{v}_B = \boldsymbol{\omega}_{AB}\times\mathbf{r}_{B/A}$. Writing $\mathbf{v}_C = \mathbf{v}_B + \boldsymbol{\omega}_{BC}\times\mathbf{r}_{C/B}$ along the constrained slider axis (e.g., $v_{C,y} = 0$) produces two scalar equations for the unknown rod angular velocity $\omega_{BC}$ and slider speed $v_C$. Alternatively, intersecting the perpendicular to $\mathbf{v}_B$ (along crank line $AB$) with the perpendicular to $\mathbf{v}_C$ locates the IC of rod $BC$ immediately.

## 4. Worked Example: Sliding Bar IC and Stepped Spool Velocity

A uniform bar $AB$ of length $L = 3.00\text{ m}$ has end $A$ moving downward along a vertical wall at $v_A = 2.40\text{ m/s}$ while end $B$ slides rightward along the horizontal floor when the bar makes angle $\theta = 36.87^\circ$ ($\cos\theta = 0.800$, $\sin\theta = 0.600$) with the floor:
1. **IC coordinates:** Perpendicular to vertical $\mathbf{v}_A$ is horizontal; perpendicular to horizontal $\mathbf{v}_B$ is vertical. They intersect at $(x_B, y_A)$, so $r_{A/I} = L\cos\theta = 2.40\text{ m}$ and $r_{B/I} = L\sin\theta = 1.80\text{ m}$.
2. **Angular velocity:** $\omega = \frac{v_A}{r_{A/I}} = \frac{2.40}{2.40} = 1.000\text{ rad/s}$ CCW.
3. **Floor-end and center speeds:** $v_B = \omega\,r_{B/I} = 1.000(1.80) = 1.800\text{ m/s}$, and the midpoint $G$ at distance $L/2 = 1.50\text{ m}$ from $I$ moves at $v_G = 1.000(1.50) = 1.500\text{ m/s}$.

## 5. Model Assumptions and Scope Boundaries

Planar rigid-body kinematics assumes zero elastic link deformation, ideal pin clearances, and purely 2D motion parallel to a fixed reference plane. Multi-axis spatial screw displacements and flexible mechanism compliance are deferred to later units and advanced courses.
