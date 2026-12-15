# 2D Rigid-Body Equilibrium, Ideal Support Reactions, and Static Determinacy

**Course:** Engineering Statics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE structural certification, building-code compliance, or construction-approval claims.

## 1. Planar Support Idealizations and Equilibrium Equations

Unlike particles, finite rigid bodies can rotate about any axis as well as translate. In two dimensions ($xy$-plane), a rigid body has three degrees of freedom and is governed by three independent scalar equilibrium equations:

$$\sum F_x = 0, \qquad \sum F_y = 0, \qquad \sum M_P = 0,$$

where moment center $P$ can be chosen strategically at a pin support to eliminate two unknown reaction components at once. Idealized 2D supports map directly to unknown scalar reactions:
- **Roller, rocker, or smooth contacting surface:** Prevents translation perpendicular to the surface, supplying **1** unknown normal reaction $N$ of known line of action.
- **Short link or cable:** Acts as a two-force connector along its line of action, supplying **1** unknown axial force.
- **Frictionless pin or hinge:** Prevents both $x$ and $y$ translation while permitting free rotation, supplying **2** orthogonal unknowns ($A_x, A_y$).
- **Fixed wall or cantilever clamp:** Prevents translation and rotation, supplying **3** unknowns ($A_x, A_y, M_A$).

## 2. Two-Force Members and Multi-Force Bodies

Any structural link pinned at only two endpoints $A$ and $B$ with zero intermediate forces or couples is a **two-force member**. Moment equilibrium about pin $A$ requires the force at $B$ to pass directly through $A$, regardless of whether the member itself is straight, curved, or L-shaped. Thus its end forces are equal in magnitude, opposite in sense, and strictly collinear along the straight segment $\overline{AB}$.

## 3. Static Determinacy vs. Improper Constraint

With three planar equilibrium equations, a 2D rigid body with three independent reaction components is **statically determinate**. Adding extra supports (such as a fixed wall plus a right-end roller, giving 4 unknowns) creates a **statically indeterminate** system that cannot be solved without elastic deformation compatibility (`mechanics-of-materials`). Conversely, having three unknowns does not guarantee stability if constraints are geometrically degenerate:
- **Parallel reactions:** Three vertical rollers provide zero horizontal resistance against any $F_x \neq 0$.
- **Concurrent reactions:** Three links whose lines of action meet at a common point $Q$ supply zero restoring moment about $Q$.

## 4. Worked Example: Synthetic Overhang Beam Reaction Analysis

Consider a horizontal $5.00\text{ m}$ overhang beam resting on a frictionless pin at $A(x = 0)$ and a vertical roller at $B(x = 4.00\text{ m})$, with a $1.00\text{ m}$ right overhang to tip $C(x = 5.00\text{ m})$. A uniform downward distributed load $w = 4.00\text{ kN/m}$ acts over segment $AB$ ($0$ to $4.00\text{ m}$) and a downward point load $P = 12.0\text{ kN}$ acts at $C$:

1. **Replace distributed load on $AB$ for external reactions:** $R_{AB} = 4.00 \times 4.00 = 16.0\text{ kN}$ acting at $x = 2.00\text{ m}$.
2. **Moment balance about pin $A$ ($\sum M_A = 0$, CCW positive):**
   $$B_y(4.00) - 16.0(2.00) - 12.0(5.00) = 0 \implies 4.00\,B_y = 32.0 + 60.0 = 92.0 \implies B_y = +23.0\text{ kN}\ (\text{upward}).$$
3. **Force balance:** $\sum F_x = A_x = 0$, and $\sum F_y = A_y + 23.0 - 16.0 - 12.0 = 0 \implies A_y = +5.00\text{ kN}$ (upward). Checking moments about $B$: $12.0(1.00) - 16.0(2.00) + 5.00(4.00) = 12 - 32 + 20 = 0$, confirming equilibrium closure.

## 5. Model Assumptions and Scope Boundaries

Ideal support models neglect friction at pins, finite support settlement, and member flexibility. All overhang and bellcrank problems here are synthetic rigid-body exercises and provide no PE structural stamping, building-code compliance, or construction approval.
