# 2D Rigid-Body Equilibrium, Ideal Support Reactions, and Static Determinacy

**Course:** Engineering Statics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE structural certification, building-code compliance, or construction-approval claims.

## 1. Planar Support Idealizations and Equilibrium Equations

Unlike particles, finite rigid bodies can rotate about any axis in addition to translating. In two dimensions ($xy$-plane), a free rigid body possesses three kinematic degrees of freedom—two translations $(u_x, u_y)$ and one in-plane rotation $\theta_z$—and is governed by three independent scalar equilibrium equations:

$$\sum F_x = 0, \qquad \sum F_y = 0, \qquad \sum M_P = 0,$$

where moment center $P$ is typically placed at a pin support to eliminate two unknown reaction components simultaneously. Idealized 2D mechanical supports restrict specific kinematic degrees of freedom and generate corresponding scalar reaction unknowns:
- **Roller, rocker, or smooth contacting surface:** Prevents translation normal to the supporting surface while permitting sliding and rotation, supplying **1** unknown normal reaction $N$ of known line of action.
- **Short link or cable:** Acts as an axial two-force connector along the straight line joining its end pins, supplying **1** unknown axial force ($T \ge 0$ for flexible cables).
- **Frictionless pin or hinge:** Prevents both $x$ and $y$ translation while permitting free rotation, supplying **2** orthogonal force unknowns $(A_x, A_y)$.
- **Fixed wall or cantilever clamp:** Prevents all three planar motions, supplying **3** unknowns $(A_x, A_y, M_A)$.

## 2. Two-Force and Three-Force Member Theorems

Any rigid member pinned at only two endpoints $A$ and $B$ with zero intermediate external forces or couples is a **two-force member**. Summing moments about pin $A$ requires the line of action of the force at $B$ to pass directly through $A$, regardless of whether the physical member is straight, curved, or L-shaped. By $\sum \mathbf{F} = \mathbf{0}$, the two pin forces must be equal in magnitude, opposite in sense, and collinear along straight segment $\overline{AB}$.

Extending this proof to a **three-force member**—a planar rigid body in equilibrium under exactly three non-zero forces $\mathbf{F}_1, \mathbf{F}_2, \mathbf{F}_3$—shows that if two lines of action intersect at point $Q$, summing moments about $Q$ forces the third line of action to pass through $Q$ as well (or else all three lines must be strictly parallel). Thus every equilibrium three-force system is either **concurrent** or **parallel**.

## 3. First-Principles Derivation: 3-DOF Constraint Jacobian, Improper Constraint Singularity, and Reaction Uniqueness

### 3.1 Equivalence of Alternative Planar Equilibrium Formulations

From the principle of virtual work for an arbitrary rigid-body infinitesimal planar displacement $(\delta u_x, \delta u_y, \delta\theta)$ about origin $O$, $\delta W = \delta u_x \sum F_x + \delta u_y \sum F_y + \delta\theta \sum M_O = 0$ holds for every virtual motion if and only if $\sum F_x = 0$, $\sum F_y = 0$, and $\sum M_O = 0$.

Two alternative non-standard sets of three equations are equally valid provided geometric non-degeneracy holds:
1. **Two moment sums and one force sum** ($\sum M_A = 0, \sum M_B = 0, \sum F_x = 0$): using the moment transfer law $\mathbf{M}_B = \mathbf{M}_A + \mathbf{r}_{BA} \times \mathbf{R}$, vanishing $\sum M_A$ and $\sum M_B$ implies $(x_A - x_B)R_y - (y_A - y_B)R_x = 0$. Adding $R_x = 0$ forces $R_y = 0$ if and only if $x_A \neq x_B$, i.e., line $AB$ is **not perpendicular** to the $x$-axis.
2. **Three moment sums** ($\sum M_A = 0, \sum M_B = 0, \sum M_C = 0$): enforcing $\mathbf{r}_{BA}\times\mathbf{R} = \mathbf{0}$ and $\mathbf{r}_{CA}\times\mathbf{R} = \mathbf{0}$ simultaneously forces $\mathbf{R} = \mathbf{0}$ if and only if points $A, B, C$ are **not collinear** (triangle area $\frac{1}{2}|\mathbf{r}_{BA}\times\mathbf{r}_{CA}| > 0$).

### 3.2 Constraint Jacobian Matrix and Proof of Parallel/Concurrent Singularities

Consider a planar rigid body constrained by three single-component line reactions $r_1, r_2, r_3$ acting along unit vectors $\hat{\mathbf{u}}_k = (\cos\alpha_k, \sin\alpha_k)$ through support points $(x_k, y_k)$ for $k = 1, 2, 3$ (a frictionless pin at $(x_A, y_A)$ simply contributes two orthogonal lines $\alpha_1 = 0^\circ$ and $\alpha_2 = 90^\circ$ through $(x_A, y_A)$). Writing $\sum F_x = 0$, $\sum F_y = 0$, and $\sum M_O = 0$ against external load wrench $\mathbf{w}_{\text{ext}} = (F_{\text{ext},x}, F_{\text{ext},y}, M_{\text{ext},O})^T$ generates the linear system

$$A\,\mathbf{r} = -\mathbf{w}_{\text{ext}}, \qquad A = \begin{bmatrix} \cos\alpha_1 & \cos\alpha_2 & \cos\alpha_3 \\ \sin\alpha_1 & \sin\alpha_2 & \sin\alpha_3 \\ m_1 & m_2 & m_3 \end{bmatrix}, \qquad m_k = x_k \sin\alpha_k - y_k \cos\alpha_k.$$

The $3 \times 3$ matrix $A$ is the **static equilibrium constraint Jacobian** (transpose of the kinematic constraint velocity matrix). A unique, finite vector of support reactions $\mathbf{r} = -A^{-1}\mathbf{w}_{\text{ext}}$ exists for *every* possible external load if and only if $\det(A) \neq 0$. Two classical geometric degeneracies make $\det(A) = 0$ identically even though the unknown count equals three:
1. **Parallel reaction lines ($\alpha_1 = \alpha_2 = \alpha_3 = \alpha$):** Row $1$ equals $\cos\alpha\,(1, 1, 1)$ and row $2$ equals $\sin\alpha\,(1, 1, 1)$, so rows $1$ and $2$ are linearly dependent ($\operatorname{rank}(A) \le 2$, $\det(A) = 0$). Physically, the body slides freely perpendicular to $\alpha$ (e.g., three vertical rollers cannot resist any horizontal force $F_{\text{ext},x} \neq 0$).
2. **Concurrent reaction lines meeting at a common point $(x_0, y_0)$:** Every line $k$ passing through $(x_0, y_0)$ satisfies $(x_k - x_0)\sin\alpha_k - (y_k - y_0)\cos\alpha_k = 0$, which rearranges to

$$m_k = x_0 \sin\alpha_k - y_0 \cos\alpha_k \qquad (k = 1, 2, 3).$$

Thus row $3$ of $A$ is an exact linear combination of rows $1$ and $2$: $\text{row}_3 = x_0\,\text{row}_2 - y_0\,\text{row}_1$, forcing $\det(A) = 0$ identically! Physically, the body possesses zero rotational constraint against an external moment about concurrency point $(x_0, y_0)$.

### 3.3 Reaction Uniqueness and Sensitivity for Pin-Roller and Fixed Supports

Evaluate $\det(A)$ explicitly for two canonical statically determinate 2D support arrangements:
- **Fixed cantilever wall at $(0, 0)$:** Unknowns $(A_x, A_y, M_A)$ produce the identity constraint matrix $A = I_3$, so $\det(A) = 1 \neq 0$; reactions are unconditionally unique and insensitive to geometry orientation.
- **Pin at $A(0, 0)$ plus inclined roller at $B(L, 0)$:** The pin supplies $\hat{\mathbf{u}}_1 = (1, 0)$ and $\hat{\mathbf{u}}_2 = (0, 1)$ through $(0, 0)$, while the roller at $(L, 0)$ supplies $\hat{\mathbf{u}}_3 = (-\cos\alpha, \sin\alpha)$ tilted at angle $\alpha$ above the negative $x$-axis toward $A$. Assembling $A$ gives

$$A = \begin{bmatrix} 1 & 0 & -\cos\alpha \\ 0 & 1 & \sin\alpha \\ 0 & 0 & L\sin\alpha \end{bmatrix} \implies \det(A) = L\sin\alpha.$$

For a vertical downward load $P$ at station $x_P$, inverting $A$ gives unique reactions $N_B = \frac{P x_P}{L\sin\alpha}$, $A_x = N_B\cos\alpha = \frac{P x_P}{L}\cot\alpha$, and $A_y = P\left(1 - \frac{x_P}{L}\right)$. As the roller tilt $\alpha \to 0^\circ$, the roller reaction line aims directly into pin $A$ (approaching concurrency), $\det(A) \to 0$, and both $N_B$ and $A_x$ diverge as $1/\sin\alpha$! Meanwhile, adding a fourth support reaction (e.g., fixed wall plus roller, $r = 4 > 3$) makes $A$ a $3 \times 4$ matrix with a one-dimensional null space ($\dim\ker A = 1$), rendering the system **statically indeterminate** (degree $r - 3 = 1$): rigid-body statics admits infinitely many reaction pairs unless supplemented by elastic deformation compatibility in `mechanics-of-materials`.

## 4. Quantitative Scaling and Regime Comparison

| 2D Support Configuration | Reactions $r$ | Rank of $A$ | $\det(A)$ (for $r = 3$) | Classification | Physical Behavior & Sensitivity |
| --- | ---: | ---: | --- | --- | --- |
| Fixed cantilever clamp | $3$ | $3$ | $1$ | Determinate & stable | Unconditionally unique $(A_x, A_y, M_A)$ |
| Pin at $A(0,0)$ + vertical roller at $B(L,0)$ ($\alpha = 90^\circ$) | $3$ | $3$ | $L$ | Determinate & optimal | Well-conditioned; $B_y = P x_P / L$, $A_x = 0$ |
| Pin + shallow roller ($\alpha = 15^\circ$) | $3$ | $3$ | $0.259\,L$ | Determinate, ill-conditioned | Roller & horizontal pin thrust amplified $3.86\times$ |
| Pin + roller aimed at pin ($\alpha = 0^\circ$) | $3$ | $2$ | $0$ | Improperly constrained | Concurrent singularity; unbounded rotation about $A$ |
| Three parallel vertical rollers | $3$ | $2$ | $0$ | Improperly constrained | Parallel singularity; free horizontal drift |
| Fixed wall + right-end roller | $4$ | $3$ | N/A ($3\times 4$) | Indeterminate (degree $1$) | Requires elastic beam compatibility ($EI v'''' = w$) |

## 5. Worked Example: Synthetic Overhang Beam Reaction Analysis

Consider a horizontal $5.00\text{ m}$ overhang beam resting on a frictionless pin at $A(x = 0)$ and a vertical roller at $B(x = 4.00\text{ m})$, with a $1.00\text{ m}$ right overhang to tip $C(x = 5.00\text{ m})$. A uniform downward distributed load $w = 4.00\text{ kN/m}$ acts over segment $AB$ ($0$ to $4.00\text{ m}$) and a downward point load $P = 12.0\text{ kN}$ acts at $C$:

1. **Constraint check and external load equivalence:** Pin $A$ plus vertical roller $B$ ($\alpha = 90^\circ$) yield $\det(A) = 4.00\text{ m} \neq 0$, confirming static determinacy. Replace the uniform load on $AB$ by $R_{AB} = 4.00 \times 4.00 = 16.0\text{ kN}$ at $x = 2.00\text{ m}$.
2. **Moment balance about pin $A$ ($\sum M_A = 0$, CCW positive):**
   $$B_y(4.00) - 16.0(2.00) - 12.0(5.00) = 0 \implies 4.00\,B_y = 32.0 + 60.0 = 92.0 \implies B_y = +23.0\text{ kN}\ (\text{upward}).$$
3. **Force balance and independent closure check:** $\sum F_x = A_x = 0$, and $\sum F_y = A_y + 23.0 - 16.0 - 12.0 = 0 \implies A_y = +5.00\text{ kN}$ (upward). Independently checking moments about $B$: $-5.00(4.00) + 16.0(2.00) - 12.0(1.00) = -20.0 + 32.0 - 12.0 = 0$, verifying global closure.

## 6. Model Breakdown, Physical Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Physical Confounders

- **Support compliance and differential settlement:** Rigid-body statics predicts zero reaction shift from vertical settlement on determinate pin-roller spans, whereas in statically indeterminate spans ($r > 3$) millimeter foundation settlements induce massive locked-in bending moments.
- **Parasitic pin and roller friction:** Corroded rocker bearings or seized pins develop unintended horizontal thrust and rotational friction couples, converting an idealized pin-roller beam into a partially fixed indeterminate structure.
- **Thermal expansion locking:** Replacing a roller with a second fixed pin ($r = 4$) blocks axial thermal expansion $\Delta L = \alpha_T L \Delta T$, generating severe compressive axial forces invisible to rigid-body statics alone.
- **Unilateral roller lift-off:** Standard rollers resting on a ledge cannot pull downward ($B_y \ge 0$); if an overhang load exceeds $R_{AB}/2$, the back support $A$ requires a hold-down anchor pin rather than a gravity roller.

### 6.2 Scope Boundaries

All support reaction calculations, Jacobian checks, and overhang beams above are synthetic rigid-body educational models. Statically indeterminate compatibility, elastic deflection, and foundation bearing design belong to `mechanics-of-materials`; nothing here constitutes PE structural stamping, building-code compliance, or construction approval.
