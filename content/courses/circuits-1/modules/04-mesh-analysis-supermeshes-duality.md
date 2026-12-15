# Planar Mesh Analysis, Supermeshes, Source Transformation, and Duality

**Course:** Electrical Circuits I (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, certification, or safety-authorization claims.

## 1. Planar Meshes and Window Currents

While nodal analysis uses KCL to solve for node potentials, **mesh analysis** uses KVL to solve for circulating loop currents around the interior "windows" (meshes) of a planar circuit graph. A **planar** network can be drawn on a plane with zero crossing wires; a non-planar graph (such as $K_{3,3}$ or $K_5$) lacks a valid mesh basis and must be solved using general nodal analysis or fundamental loop matrices.

Assigning clockwise mesh currents $i_1, i_2, \dots, i_M$ automatically satisfies KCL at every node because each interior branch carries the difference of two adjacent mesh currents, $i_{jk} = i_j - i_k$. Writing KVL around each mesh produces a linear system $\mathbf{R}\mathbf{i} = \mathbf{v}_s$. For purely resistive planar networks with independent voltage sources, the mesh resistance matrix $\mathbf{R}$ is symmetric: diagonal entry $R_{kk}$ is the sum of all resistances around mesh $k$'s perimeter, while off-diagonal entry $R_{jk}$ is the negative sum of resistances shared between meshes $j$ and $k$.

## 2. Current Sources and Supermeshes

If a current source lies on the outer perimeter of only one mesh $k$, it immediately pins $i_k$ to the source value (respecting orientation). If an independent or dependent current source bridges two meshes $j$ and $k$, its terminal voltage is unknown; mesh analysis encloses both meshes into a **supermesh**:
1. Trace KVL around the outer boundary of the combined supermesh, avoiding the current-source branch.
2. Append the current constraint linking the two mesh currents, e.g., $i_j - i_k = I_{\text{src}}$.

## 3. Source Transformation and Topological Duality

An independent voltage source $V_s$ in series with $R_s$ is externally indistinguishable at its port from an independent current source $I_s = V_s / R_s$ in parallel with the same $R_s$. Source transformation holds identically for dependent sources provided the controlling variable resides strictly *outside* the transformed branch.

Notice the exact mathematical symmetry (**duality**) between nodal and mesh analysis:
- Node voltage $e_k \leftrightarrow$ mesh current $i_k$
- Conductance $G \leftrightarrow$ resistance $R$
- KCL at a node $\leftrightarrow$ KVL around a mesh
- Supernode (voltage source) $\leftrightarrow$ supermesh (current source)
- Series connection $\leftrightarrow$ parallel connection

## 4. Worked Example: Two-Mesh Supermesh with Source Resistance

Consider two adjacent clockwise meshes 1 and 2: mesh 1 contains a $V_1 = 30.0\text{ V}$ source (raising potential clockwise) in series with $R_1 = 5.00\ \Omega$ on the left leg; the shared middle branch holds an upward current source $I_0 = 2.00\text{ A}$ in series with $R_m = 3.00\ \Omega$ (note that $R_m$ in series with an ideal current source does not alter the branch current, though it carries voltage drop); mesh 2 contains $R_2 = 10.0\ \Omega$ on the right leg and a $V_2 = 10.0\text{ V}$ source opposing clockwise current on the bottom leg.

1. **Current constraint across shared upward source $I_0$:**
   $$i_2 - i_1 = 2.00\text{ A} \implies i_2 = i_1 + 2.00.$$
2. **Supermesh KVL around outer perimeter (meshes 1 and 2 combined):**
   $$-30.0 + 5.00\,i_1 + 10.0\,i_2 + 10.0 = 0 \implies 5.00\,i_1 + 10.0\,i_2 = 20.0.$$
3. **Substitute $i_2 = i_1 + 2.00$:**
   $$5.00\,i_1 + 10.0(i_1 + 2.00) = 20.0 \implies 15.0\,i_1 = 0.00\text{ A}, \quad i_2 = 2.00\text{ A}.$$
4. **Voltage across the middle branch:** Going bottom-to-top through $R_2$ and $V_2$, node potential above the shared branch is $30.0 - 5.00(0) = 30.0\text{ V}$, and the ideal current source develops $30.0 - 3.00(2.00) = 24.0\text{ V}$ across its terminals.

## 5. Model Assumptions and Scope Boundaries

Mesh analysis assumes strictly planar topology and ideal lumped branches. Transforming a source containing a controlling variable destroys the internal variable reference and invalidates the model.
