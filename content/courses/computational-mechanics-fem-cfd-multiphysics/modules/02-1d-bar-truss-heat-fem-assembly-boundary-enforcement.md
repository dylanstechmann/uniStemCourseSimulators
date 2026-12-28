# 1D Bar, Truss & Steady Heat-Conduction Finite Elements: Stiffness Assembly & Boundary Enforcement

## Learning aims

Translating the abstract Galerkin weak form $a(u_h, v_h) = L(v_h)$ into working finite element software requires a systematic, element-by-element computational architecture: partition a complex domain into simple subdomains ("elements"), define local **Lagrange shape functions** with the Kronecker-delta interpolation property, integrate compact element stiffness matrices $\mathbf{k}^{(e)}$ and work-equivalent consistent nodal load vectors $\mathbf{f}^{(e)}$, map local degrees of freedom into a global linear system $\mathbf{K}\mathbf{U} = \mathbf{F}$ via **direct stiffness assembly**, rotate 1D axial members into 2D/3D global coordinates for structural trusses, and enforce essential (Dirichlet) and natural (Neumann/Robin) boundary conditions without corrupting symmetry or matrix conditioning.

This module implements the complete end-to-end 1D finite element pipeline across both structural bars/trusses and steady convective heat conduction: deriving linear two-node stiffness matrices and consistent load vectors, rotating truss stiffness matrices into 2D global coordinates, incorporating Robin convective boundary stiffness into thermal conduction systems, and contrasting **exact row/column elimination** against the **penalty method** for Dirichlet boundary enforcement.

## Element shape functions, direct stiffness assembly, and coordinate transformations

Partition the 1D domain $[0, L]$ into $M$ linear two-node elements, where element $e$ spans $[x_1, x_2]$ with length $L_e = x_2 - x_1$. Inside element $e$, interpolate the primary field $u_h(x)$ between nodal values $u_1$ and $u_2$ using linear Lagrange shape functions:

$$
N_1(x) = \frac{x_2 - x}{L_e}, \qquad N_2(x) = \frac{x - x_1}{L_e}, \qquad u_h(x) = N_1(x)\,u_1 + N_2(x)\,u_2.
$$

These basis functions satisfy two essential algebraic properties: the **Kronecker delta property** $N_i(x_j) = \delta_{ij}$ (ensuring nodal coefficients $u_j$ equal exact physical displacements or temperatures at the nodes) and **partition of unity** $N_1(x) + N_2(x) = 1$ (guaranteeing exact representation of rigid-body translations or uniform constant temperatures with zero spurious strain or heat flux). Differentiating with respect to $x$ yields the constant strain–displacement (or gradient) row matrix $\mathbf{B}^{(e)}$:

$$
\varepsilon_h(x) = \frac{du_h}{dx} = \begin{bmatrix} -\dfrac{1}{L_e} & \dfrac{1}{L_e} \end{bmatrix} \begin{bmatrix} u_1 \\ u_2 \end{bmatrix} = \mathbf{B}^{(e)}\,\mathbf{u}^{(e)}.
$$

Substituting the element basis into the weak-form integral $\int_{x_1}^{x_2} EA\,u_h'\,v_h'\,dx$ produces the classic $2 \times 2$ **linear 1D element stiffness matrix** $\mathbf{k}^{(e)}$ and **work-equivalent consistent nodal load vector** $\mathbf{f}^{(e)}$ for distributed axial loading $q(x)$:

$$
\mathbf{k}^{(e)} = \int_{x_1}^{x_2} \left(\mathbf{B}^{(e)}\right)^T EA\,\mathbf{B}^{(e)}\,dx = \frac{EA}{L_e}\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}, \qquad f_i^{(e)} = \int_{x_1}^{x_2} N_i(x)\,q(x)\,dx.
$$

Observe that $\mathbf{k}^{(e)}$ is symmetric positive semidefinite with rank $1$ and null vector $[1, 1]^T$: an unconstrained element can translate rigidly without storing strain energy! Only after assembling all connected elements and imposing at least one essential Dirichlet constraint does the global matrix $\mathbf{K}$ become strictly symmetric positive definite (SPD) and invertible.

For **steady 1D heat conduction** across a rod of thermal conductivity $k$, cross-sectional area $A$, and length $L_e$, the mathematical structure is identical—simply replace $EA/L_e$ by thermal conductance $k_c = kA/L_e$! When the end node $x = L$ exchanges heat by Newton convection with ambient fluid temperature $T_\infty$ and heat-transfer coefficient $h$, the natural Robin boundary integral $h A (T(L) - T_\infty) v(L)$ splits automatically into a diagonal stiffness contribution $k_h = h A$ added directly to the boundary node's diagonal entry in $\mathbf{K}$ AND a known source term $h A T_\infty$ added to the global right-hand side $\mathbf{F}$!

## Derivation: 2D truss rotation, series stiffness, consistent loads, and Dirichlet enforcement

### 1. Equivalent series axial stiffness and 2D inclined truss transformation

Consider two 1D axial elements connected in series (element 1 of modulus $E$, area $A_1$, length $L_1$, stiffness $k_1 = EA_1/L_1$; element 2 of modulus $E$, area $A_2$, length $L_2$, stiffness $k_2 = EA_2/L_2$) clamped at node 1 ($u_1 = 0$) and pulled by tip force $P$ at node 3. Direct stiffness assembly produces the $3 \times 3$ global matrix, which upon eliminating row/column 1 reduces to:

$$
\begin{bmatrix} k_1 + k_2 & -k_2 \\ -k_2 & k_2 \end{bmatrix} \begin{bmatrix} u_2 \\ u_3 \end{bmatrix} = \begin{bmatrix} 0 \\ P \end{bmatrix} \implies u_2 = \frac{P}{k_1}, \quad u_3 = P\left(\frac{1}{k_1} + \frac{1}{k_2}\right).
$$

Therefore, the equivalent overall tip stiffness $k_{\mathrm{eq}} = P / u_3$ combines reciprocally like springs in series:

$$
k_{\mathrm{eq}} = \left(\frac{L_1}{E A_1} + \frac{L_2}{E A_2}\right)^{-1} = \frac{E\,A_1\,A_2}{A_1\,L_2 + A_2\,L_1}.
$$

Now place a 1D axial bar at inclination angle $\theta$ in the 2D $x$–$y$ plane with direction cosines $c = \cos\theta$ and $s = \sin\theta$. Projecting global nodal displacements $\mathbf{u}_{\mathrm{glob}} = [u_{1x}, u_{1y}, u_{2x}, u_{2y}]^T$ onto local axial coordinates $\mathbf{u}_{\mathrm{loc}} = [u_{1}', u_{2}']^T$ via transformation matrix $\mathbf{T}$ gives the $4 \times 4$ **global 2D truss element stiffness matrix**:

$$
\mathbf{k}_{\mathrm{glob}}^{(e)} = \mathbf{T}^T\,\mathbf{k}_{\mathrm{loc}}^{(e)}\,\mathbf{T} = \frac{EA}{L_e}\begin{bmatrix} c^2 & cs & -c^2 & -cs \\ cs & s^2 & -cs & -s^2 \\ -c^2 & -cs & c^2 & cs \\ -cs & -s^2 & cs & s^2 \end{bmatrix}.
$$

Every 2D pin-jointed truss frame—bridges, roof trusses, or spacecraft booms—assembles purely by stamping this $4 \times 4$ block into the global DOF table!

### 2. Work-equivalent consistent nodal loads versus naive lumping

For a linearly increasing distributed axial load $q(x) = q_0 (x / L_e)$ on $[0, L_e]$, total static load is $Q_{\mathrm{tot}} = \frac{1}{2} q_0 L_e$. Integrating against the linear shape functions $N_1(x) = 1 - x/L_e$ and $N_2(x) = x/L_e$ yields the exact **consistent nodal load vector**:

$$
f_1^{(e)} = \int_0^{L_e} \left(1 - \frac{x}{L_e}\right) q_0\frac{x}{L_e}\,dx = \frac{q_0 L_e}{6}, \qquad f_2^{(e)} = \int_0^{L_e} \left(\frac{x}{L_e}\right)^2 q_0\,dx = \frac{q_0 L_e}{3}.
$$

Notice that $f_1^{(e)} + f_2^{(e)} = \frac{1}{2} q_0 L_e$ preserves total force AND locates the resultant centroid exactly at $x = \frac{2}{3}L_e$, matching virtual work identically for every linear displacement field! Naive equal lumping ($q_0 L_e / 4$ at each node) violates moment/work equivalence and introduces avoidable $O(h)$ loading bias.

### 3. Essential Dirichlet enforcement: elimination versus penalty method

To enforce $u_1 = g_1$ in $\mathbf{K}\mathbf{U} = \mathbf{F}$, two classical techniques dominate FEA codes:
- **Exact partitioning / symmetric elimination:** Transfer known column products $K_{i1} g_1$ to the right-hand side ($F_i \leftarrow F_i - K_{i1} g_1$ for all free DOFs $i \neq 1$), zero row 1 and column 1, set $K_{11} = 1$, and set $F_1 = g_1$. This preserves exact symmetry, exact enforcement ($u_1 = g_1$ to machine precision), and optimal matrix conditioning, after which the unknown support reaction is recovered from the original unreduced row 1: $R_1 = \sum_j K_{1j}^{\mathrm{orig}} U_j - F_1^{\mathrm{orig}}$.
- **Penalty method:** Add a huge artificial spring $k_p \gg k_{\max}$ to $K_{11}$ and add $k_p g_1$ to $F_1$, solving $(K_{11} + k_p) u_1 + \dots = F_1 + k_p g_1$. For a single DOF with $g_1 = 0$ and external load $F$, the constraint error is $u_1 = F / (k + k_p) \neq 0$. Choosing $k_p$ too small leaks unacceptable constraint error; choosing $k_p$ too large (say $k_p / k_{\max} > 10^{12}$ in IEEE-754 double precision) destroys the matrix condition number $\kappa(\mathbf{K}) \propto k_p / k_{\min}$ and wipes out significant digits during Gaussian elimination or CG!

| Dirichlet Method | Symmetry Preserved? | Constraint Accuracy | Matrix Conditioning Impact | Implementation Complexity |
|---|---|---|---|---|
| Exact row/column elimination | Yes (with RHS shift) | Exact to machine precision | Optimal (removes DOF) | Moderate (re-indexing / RHS update) |
| Penalty method ($k_p \sim 10^6 k_{\max}$) | Yes (in-place diagonal add) | Approximate $O(k/k_p)$ error | Degrades $\kappa(\mathbf{K})$ linearly with $k_p$ | Trivial (two line additions) |
| Lagrange multipliers | Symmetric indefinite | Exact to machine precision | Saddle-point (zero diagonal block) | Requires indefinite solver / pivoting |

## Fully worked example

Work through all five foundational 1D FEM calculations using consistent SI and millimeter-Newton units ($1\ \mathrm{MPa} = 1\ \mathrm{N/mm^2}$).

1. **Two-element stepped axial steel bar ($E = 200{,}000\ \mathrm{MPa}$):**
   Element 1 has $A_1 = 400\ \mathrm{mm^2}$, $L_1 = 500\ \mathrm{mm}$; element 2 has $A_2 = 200\ \mathrm{mm^2}$, $L_2 = 500\ \mathrm{mm}$. Node 1 is fixed ($u_1 = 0$) and node 3 carries an axial tension load $P = 40{,}000\ \mathrm{N}$.
   - Element stiffnesses: $k_1 = (200{,}000 \times 400)/500 = 160{,}000\ \mathrm{N/mm}$, $k_2 = (200{,}000 \times 200)/500 = 80{,}000\ \mathrm{N/mm}$.
   - Assembled reduced equilibrium system for $[u_2, u_3]^T$:

$$
\begin{bmatrix} 240{,}000 & -80{,}000 \\ -80{,}000 & 80{,}000 \end{bmatrix} \begin{bmatrix} u_2 \\ u_3 \end{bmatrix} = \begin{bmatrix} 0 \\ 40{,}000 \end{bmatrix} \implies u_2 = \frac{40{,}000}{160{,}000} = 0.250\ \mathrm{mm}, \quad u_3 = 0.250 + \frac{40{,}000}{80{,}000} = 0.750\ \mathrm{mm}.
$$

   *(Check scaling: raising the tip load by $50\%$ to $P = 60{,}000\ \mathrm{N}$ scales displacements linearly to $u_2 = 0.375\ \mathrm{mm}$ and $u_3 = 1.125\ \mathrm{mm}$, while equivalent stiffness $k_{\mathrm{eq}} = (160{,}000 \times 80{,}000)/240{,}000 = 53{,}333\ \mathrm{N/mm}$ stays constant.)*

2. **2D inclined truss member global stiffness entry ($k_{xx}$):**
   A steel truss strut has $E = 200{,}000\ \mathrm{MPa}$, $A = 500\ \mathrm{mm^2}$, and $L = 2000\ \mathrm{mm}$, oriented along a $3$–$4$–$5$ triangle with $\cos\theta = 0.80$ and $\sin\theta = 0.60$.
   - Local axial stiffness: $k_{\mathrm{loc}} = (200{,}000 \times 500)/2000 = 50{,}000\ \mathrm{N/mm} = 50.0\ \mathrm{kN/mm}$.
   - Global $x$-direction diagonal stiffness entry:

$$
k_{xx} = \frac{EA}{L}\,\cos^2\theta = 50.0\,(0.80)^2 = 50.0\,(0.64) = 32.00\ \mathrm{kN/mm}.
$$

3. **1D steady heat-conduction element with Robin convective tip:**
   A metallic cooling fin element has $k = 50.0\ \mathrm{W/(m\cdot K)}$, cross-sectional area $A = 0.010\ \mathrm{m^2}$, and length $L = 0.200\ \mathrm{m}$. The base is fixed at $T_1 = 400.0\ \mathrm{K}$ while the tip convects to air at $T_\infty = 300.0\ \mathrm{K}$ with $h = 250.0\ \mathrm{W/(m^2\cdot K)}$.
   - Conductive stiffness $k_c = kA/L = 50.0(0.010)/0.200 = 2.50\ \mathrm{W/K}$; convective Robin stiffness $k_h = hA = 250.0(0.010) = 2.50\ \mathrm{W/K}$.
   - Eliminating $T_1 = 400.0\ \mathrm{K}$ leaves the single nodal energy balance for $T_2$:

$$
(k_c + k_h)\,T_2 = k_c\,T_1 + k_h\,T_\infty \implies (2.50 + 2.50)\,T_2 = 2.50(400.0) + 2.50(300.0) = 1750\ \mathrm{W} \implies T_2 = 350.0\ \mathrm{K}.
$$

4. **Penalty-method constraint leakage and consistent triangular load vector:**
   - Enforcing $u_1 = 0$ on a 1-DOF spring of stiffness $k = 1000\ \mathrm{N/mm}$ carrying $F = 5000\ \mathrm{N}$ via a penalty spring $k_p = 1.00 \times 10^6\ \mathrm{N/mm}$ leaves residual displacement:

$$
u_1 = \frac{F}{k + k_p} = \frac{5000}{1000 + 1{,}000{,}000} = 4.995 \times 10^{-3}\ \mathrm{mm} = 4.995\ \mu\mathrm{m}.
$$

   - For a triangularly distributed load $q(x) = q_0 (x/L)$ with $q_0 = 1200\ \mathrm{N/m}$ over $L = 1.50\ \mathrm{m}$, the work-equivalent consistent right-node force is $f_2 = q_0 L / 3 = 1200(1.50)/3 = 600.0\ \mathrm{N}$ (and $f_1 = 300.0\ \mathrm{N}$, summing to the exact $900.0\ \mathrm{N}$ static resultant).

## Regimes, assumptions, and non-operational scope boundaries

Linear two-node bar and truss elements assume small strains, uniaxial stress with zero bending moment resistance (pin joints), and linear elastic Hookean materials; real bolted or welded frames carry significant bending moments requiring Euler–Bernoulli or Timoshenko beam elements, and slender compressed members can fail by Euler buckling well below material yield (Module 5). Similarly, 1D fin conduction assumes negligible transverse temperature gradients (Biot number $\mathrm{Bi} \ll 1$, checked in Module 11) and temperature-independent conductivity. All models and examples in this personal hobby and learning open-source STEM module are strictly `synthetic-original` AI-assisted educational materials (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no Professional Engineer (PE) structural stamp, no ASME BPVC pressure-vessel approval, no FAA/EASA flight certification, no university academic credit, and no HR credentialing**.
