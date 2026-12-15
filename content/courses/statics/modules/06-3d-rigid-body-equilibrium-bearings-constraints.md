# 3D Rigid-Body Equilibrium, Bearing Reactions, and Proper Constraint Checks

**Course:** Engineering Statics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE structural certification, building-code compliance, or construction-approval claims.

## 1. Six Scalar Equations and 3D Support Models

A rigid body in three-dimensional space possesses six degrees of freedom (three translations and three rotations), governed by the vector equilibrium pair:

$$\sum \mathbf{F} = \mathbf{0}, \qquad \sum \mathbf{M}_O = \sum (\mathbf{r}_i \times \mathbf{F}_i) + \sum \mathbf{C}_j = \mathbf{0},$$

which expands into six independent scalar equations: $\sum F_x = 0, \sum F_y = 0, \sum F_z = 0$ and $\sum M_x = 0, \sum M_y = 0, \sum M_z = 0$. Standard 3D ideal support elements supply distinct reaction components:
- **Ball-and-socket joint:** Restrains all three translations while allowing free 3D rotation, contributing **3** force reactions $(R_x, R_y, R_z)$ and zero couples.
- **Single radial journal bearing:** Restrains radial motion perpendicular to the shaft axis; when properly aligned in pairs with zero bending bind, a single radial bearing supplies **2** radial force unknowns and zero axial thrust.
- **Single thrust bearing:** Adds axial restraint along the shaft, supplying **3** force unknowns $(R_x, R_y, R_z)$ if radial+axial, or 2 radial forces plus axial thrust.
- **Single hinge:** Unaligned single hinge can supply 3 forces and 2 bending couples (5 unknowns); however, when **two collinear hinges** share a common axis and carry no axial thrust along the axis, transverse force pairs at separation $d$ resist pitch and yaw moments directly, so bending couples are conventionally omitted to preserve static determinacy.
- **Fixed 3D wall support:** Supplies **6** unknowns (3 forces and 3 moment couples).

## 2. Strategic Axis Moment Balances

In 3D equilibrium, choosing a moment axis that intersects multiple unknown support lines eliminates those unknowns immediately. For a hinged plate supported along the $x$-axis and held by a cable, summing moments about the $x$-axis ($\sum M_x = 0$) solves the cable tension in one equation without needing the hinge reactions first.

## 3. Improper Constraints in Three Dimensions

Even when six unknown reactions are present, a 3D body is **improperly constrained** (partially unconstrained) if:
1. All reaction force lines are **parallel** to a single axis (e.g., four vertical cables supporting a plate cannot resist horizontal loads or torsion about the vertical axis).
2. All reaction lines **intersect a single common axis** (e.g., all supports meeting the $x$-axis leave the body free to spin about the $x$-axis).

## 4. Worked Example: Transverse Bearing Reactions on a Synthetic Shaft

Consider a rigid $3.00\text{ m}$ horizontal shaft lying along the $y$-axis, supported by ideal radial journal bearings at $A(0, 0, 0)$ and $B(0, 3.00, 0)\text{ m}$ (supplying $(A_x, A_z)$ and $(B_x, B_z)$). The shaft carries a vertical load $F_z = -900\text{ N}$ at $(0, 1.00, 0)\text{ m}$ and a lateral load $F_x = +600\text{ N}$ at $(0, 2.00, 0)\text{ m}$:

1. **Active equations:** Because all applied loads are strictly perpendicular to the $y$-axis and pass through the shaft centerline ($\sum F_y = 0$ and $\sum M_y = 0$ hold identically), four scalar equations determine all four bearing reactions.
2. **Vertical plane ($yz$) moments about $A$ ($\sum M_x = 0$):** $B_z(3.00) - 900(1.00) = 0 \implies B_z = +300\text{ N}$. Then $\sum F_z = A_z + 300 - 900 = 0 \implies A_z = +600\text{ N}$.
3. **Horizontal plane ($xy$) moments about $A$ ($\sum M_z = 0$):** $-B_x(3.00) - 600(2.00) = 0 \implies B_x = -400\text{ N}$. Then $\sum F_x = A_x - 400 + 600 = 0 \implies A_x = -200\text{ N}$.

## 5. Model Assumptions and Scope Boundaries

Idealized bearing models neglect radial clearance play, shaft elastic bending misalignment, and bearing friction torque. These exercises are educational rigid-body equilibrium models and provide no shaft fatigue rating, machinery qualification, or PE structural certification.
