# 3D Space Trusses, Compound Trusses, and Spatial Determinacy Limits

**Course:** Engineering Statics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE structural certification, building-code compliance, or construction-approval claims.

## 1. Space Truss Determinacy and Tetrahedral Construction

Three-dimensional **space trusses** model spatial towers, aerospace booms, and three-legged tripods as networks of straight axial bars joined at **ball-and-socket** pins with loads applied strictly at the joints. Because each spatial pin joint admits three scalar force equations ($\sum F_x = 0, \sum F_y = 0, \sum F_z = 0$), a statically determinate 3D space truss with $b$ bars, $r$ independent external support reactions, and $j$ joints satisfies:

$$b + r = 3j.$$

The fundamental internally rigid building block in 3D is the **tetrahedron** ($j = 4$ joints, $b = 6$ bars), which requires $r = 6$ properly arranged external reactions ($6 + 6 = 3 \times 4$). Each additional non-coplanar joint added to a rigid base requires **three** non-coplanar bars ($\Delta b = 3\,\Delta j$).

## 2. Spatial Zero-Force Rules and Compound Trusses

Inspecting unloaded spatial joints speeds up hand and matrix solutions:
- **Out-of-plane bar rule:** If all bars meeting at an unloaded, unsupported 3D joint except one lie in a common plane, summing forces normal to that plane forces the single out-of-plane bar to carry **zero** force.
- **Non-coplanar triad rule:** If only three non-coplanar bars meet at an unloaded, unsupported joint, all three carry zero force.

A **compound truss** connects two or more internally rigid simple trusses using non-parallel, non-concurrent connecting links (or a pin plus links) providing the exact degrees of freedom needed for rigid assembly (3 connectors in 2D; 6 in 3D). Removing a diagonal bar from one bay while doubling up a redundant bar in an adjacent bay preserves the total $b + r = 3j$ count yet creates a local collapsible mechanism—confirming that counting equations is necessary but never sufficient without geometric stability verification.

## 3. Solving Concurrent 3D Joints via Unit Vectors

At an apex joint $D$ connected to base anchors $A, B, C$, write each bar force vector as $T_{DA}\,\hat{\mathbf{u}}_{DA}$, where $\hat{\mathbf{u}}_{DA} = (\mathbf{r}_A - \mathbf{r}_D)/|\mathbf{r}_A - \mathbf{r}_D|$ points away from $D$ for assumed tension. Solving the $3 \times 3$ linear system $\sum \mathbf{F}_D = \mathbf{0}$ yields positive values for tension and negative values for compression.

## 4. Worked Example: Symmetric Tetrahedral Space Tripod

Consider a 3D tripod with apex $D(0, 0, 4.00)\text{ m}$ supported by three $5.00\text{ m}$ struts anchored to ball-and-socket pins $A(3.00, 0, 0)$, $B(-1.50, 2.598, 0)$, and $C(-1.50, -2.598, 0)\text{ m}$, carrying a pure downward vertical load $\mathbf{P} = -1500\,\hat{\mathbf{k}}\text{ N}$ at $D$:

1. **Unit direction vectors from $D$ to anchors:** Each strut has vertical component $u_z = -4.00/5.00 = -0.800$, while horizontal projections lie symmetrically at $0^\circ, 120^\circ, 240^\circ$ with radial magnitude $3.00/5.00 = 0.600$.
2. **Horizontal equilibrium ($\sum F_x = 0, \sum F_y = 0$):** Azimuthal $120^\circ$ symmetry forces equal strut tensions $T_A = T_B = T_C = T$ so horizontal vector projections cancel identically.
3. **Vertical equilibrium ($\sum F_z = 0$):** $-1500 + 3\,T\,(-0.800) = 0 \implies T = -625.0\text{ N}$, meaning each strut carries $625.0\text{ N}$ in axial compression and transfers $+500.0\text{ N}$ upward vertical reaction at each base anchor.

## 5. Model Assumptions and Scope Boundaries

Space-truss calculations neglect ball-joint friction, bar self-weight bending, and elastic buckling of compression struts. All models here are strictly educational examples and provide no structural tower certification, crane boom rating, or PE construction sign-off.
