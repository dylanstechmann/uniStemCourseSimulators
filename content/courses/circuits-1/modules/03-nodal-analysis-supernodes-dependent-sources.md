# Systematic Nodal Analysis, Supernodes, and Linear Dependent Sources

**Course:** Electrical Circuits I (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, certification, or safety-authorization claims.

## 1. Nodal Formulation and the Conductance Matrix

While series-parallel and $\Delta$–Y reductions apply only to special passive topologies, **systematic nodal analysis** solves *any* connected lumped linear network—planar or non-planar, passive or active. One node is designated as the **reference datum** ($e_0 \equiv 0\text{ V}$), and unknown scalar node potentials $e_1, e_2, \dots, e_{N-1}$ are assigned to the remaining $N - 1$ nodes. Writing KCL at every non-reference node expresses each passive branch current directly via Ohm's law as $i_{jk} = G_{jk}(e_j - e_k)$, automatically satisfying KVL around every loop because branch voltages are potential differences.

For a circuit containing only linear positive resistors and independent current sources, nodal analysis produces the canonical linear system $\mathbf{G}\mathbf{e} = \mathbf{i}_s$, where diagonal entry $G_{kk} = \sum_{m \text{ incident to } k} G_m$ sums all conductances touching node $k$, off-diagonal entry $G_{jk} = -\sum G_{\text{shared}}$ is the negative sum of conductances directly bridging nodes $j$ and $k$, and $i_{s,k}$ is the net independent current injected *into* node $k$.

## 2. Floating Voltage Sources and Supernodes

An ideal voltage source $V_{\text{src}}$ enforces a branch voltage constraint without providing a constitutive expression for its own branch current $i_{\text{src}}$. Two cases arise:
- **Grounded voltage source** (between node $j$ and datum $0$): node potential $e_j$ is pinned directly to $+V_{\text{src}}$ (or $-V_{\text{src}}$), eliminating $e_j$ as an unknown and skipping KCL at node $j$.
- **Floating voltage source** (between two non-reference nodes $j$ and $k$): enclosing both terminals inside a closed Gaussian surface forms a **supernode** $(j, k)$:
  1. Write one combined KCL equation summing all external branch currents leaving the supernode boundary (the internal source current $i_{\text{src}}$ crosses no boundary and cancels identically).
  2. Append the exact voltage constraint row $e_j - e_k = V_{\text{src}}$ (where $j$ is the $+$ terminal).

If $M$ floating voltage sources form a connected tree of $M + 1$ non-reference nodes, a single generalized supernode yields $1$ combined KCL equation plus $M$ branch voltage constraints, matching the $M + 1$ unknown node potentials exactly.

## 3. Linear Dependent Sources

Small-signal amplifier models, ideal transformers, and active feedback networks employ four linear controlled-source primitives:
- **Voltage-Controlled Current Source (VCCS):** $i_s = g_m v_x$ (transconductance $g_m$ in siemens, $\text{S} = \Omega^{-1}$).
- **Voltage-Controlled Voltage Source (VCVS):** $v_s = \mu v_x$ (dimensionless voltage gain $\mu$).
- **Current-Controlled Current Source (CCCS):** $i_s = \beta i_x$ (dimensionless current gain $\beta$).
- **Current-Controlled Voltage Source (CCVS):** $v_s = r_m i_x$ (transresistance $r_m$ in $\Omega$).

To assemble a closed linear system, every controlling voltage $v_x = e_p - e_q$ or controlling current $i_x = G_c(e_p - e_q)$ must be substituted in terms of unknown node potentials (or augmented branch currents if $i_x$ flows through a voltage source) before solving.

## 4. First-Principles Derivation: Conductance Matrix $\mathbf{G} = \mathbf{A}\mathbf{G}_b\mathbf{A}^T$, Supernode Stamping, Active Asymmetry, and Singularity

### 4.1 Matrix Assembly and Positive-Definite Uniqueness Proof

Combine the three foundational linear equations of a connected resistive network with reduced incidence matrix $\mathbf{A} \in \mathbb{R}^{(N-1)\times B}$, diagonal branch conductance matrix $\mathbf{G}_b = \operatorname{diag}(G_1, \dots, G_B)$ (with all $G_b > 0$), and branch current-source vector $\mathbf{i}_{s,b}$:

$$\mathbf{A}\mathbf{i} = \mathbf{0} \quad (\text{KCL}), \qquad \mathbf{v} = \mathbf{A}^T \mathbf{e} \quad (\text{KVL}), \qquad \mathbf{i} = \mathbf{G}_b \mathbf{v} - \mathbf{i}_{s,b} \quad (\text{branch law}).$$

Substituting the branch law and KVL directly into KCL yields the exact **nodal conductance matrix** equation:

$$\mathbf{A}\left(\mathbf{G}_b \mathbf{A}^T \mathbf{e} - \mathbf{i}_{s,b}\right) = \mathbf{0} \implies \underbrace{\left(\mathbf{A}\mathbf{G}_b \mathbf{A}^T\right)}_{\mathbf{G}}\mathbf{e} = \underbrace{\mathbf{A}\mathbf{i}_{s,b}}_{\mathbf{i}_s}.$$

From $\mathbf{G} = \mathbf{A}\mathbf{G}_b \mathbf{A}^T$, two powerful algebraic theorems follow immediately:
1. **Exact Symmetry:** Since $\mathbf{G}_b = \mathbf{G}_b^T$, $\mathbf{G}^T = (\mathbf{A}\mathbf{G}_b \mathbf{A}^T)^T = \mathbf{A}\mathbf{G}_b^T \mathbf{A}^T = \mathbf{G}$ ($G_{jk} = G_{kj}$), which is the algebraic statement of passive network **reciprocity**.
2. **Strict Positive Definiteness and Uniqueness:** For any nonzero node-potential vector $\mathbf{e} \in \mathbb{R}^{N-1}$, the quadratic form equals total passive Joule power dissipated across all resistors:
   $$\mathbf{e}^T \mathbf{G}\mathbf{e} = (\mathbf{A}^T \mathbf{e})^T \mathbf{G}_b (\mathbf{A}^T \mathbf{e}) = \mathbf{v}^T \mathbf{G}_b \mathbf{v} = \sum_{b=1}^{B} G_b v_b^2.$$
   Because the graph is connected, $\operatorname{rank}(\mathbf{A}^T) = N - 1$, so $\mathbf{e} \neq \mathbf{0} \implies \mathbf{v} = \mathbf{A}^T \mathbf{e} \neq \mathbf{0}$, forcing $\sum G_b v_b^2 > 0$. Every eigenvalue of $\mathbf{G}$ is therefore strictly positive ($\det(\mathbf{G}) > 0$), proving that every connected passive positive-resistor network possesses a **unique** DC equilibrium solution!

### 4.2 Supernode Constraint Rows and Modified Nodal Analysis (MNA)

When a floating voltage source $V_{\text{src}}$ bridges nodes $j$ ($+$) and $k$ ($-$) carrying unknown branch current $i_{\text{src}}$ leaving $j$ and entering $k$, raw KCL rows $j$ and $k$ read:

$$\sum_{m=1}^{N-1} G_{jm} e_m + i_{\text{src}} = i_{s,j}, \qquad \sum_{m=1}^{N-1} G_{km} e_m - i_{\text{src}} = i_{s,k}.$$

Adding row $j$ and row $k$ algebraically eliminates $i_{\text{src}}$ completely—producing the exact **supernode KCL row** $\sum_m (G_{jm} + G_{km}) e_m = i_{s,j} + i_{s,k}$—while replacing the remaining row with the linear constraint $e_j - e_k = V_{\text{src}}$. In circuit simulators (such as SPICE), **Modified Nodal Analysis (MNA)** instead retains $i_{\text{src}}$ as an explicit auxiliary unknown in an augmented block system:

$$\begin{bmatrix} \mathbf{G} & \mathbf{B}_v \\ \mathbf{B}_v^T & \mathbf{0} \end{bmatrix} \begin{bmatrix} \mathbf{e} \\ \mathbf{i}_v \end{bmatrix} = \begin{bmatrix} \mathbf{i}_s \\ \mathbf{v}_{\text{src}} \end{bmatrix},$$

where each column of $\mathbf{B}_v$ contains $+1$ at the source's $+$ node and $-1$ at its $-$ node. Supernode elimination is simply exact Schur elimination of $\mathbf{i}_v$ from MNA.

### 4.3 Dependent-Source Asymmetric Stiffness Matrix and Critical Singularity

Suppose a VCCS draws current $i_d = g_m (e_p - e_q)$ *from* node $m$ *to* node $n$ (so $+i_d$ leaves node $m$ and $-i_d$ leaves node $n$). Moving $i_d$ to the left-hand side stamps a rank-1 asymmetric perturbation $\Delta \mathbf{G} = g_m (\mathbf{u}_m - \mathbf{u}_n)(\mathbf{u}_p - \mathbf{u}_q)^T$ into the nodal matrix:

$$\Delta G_{mp} = +g_m, \qquad \Delta G_{mq} = -g_m, \qquad \Delta G_{np} = -g_m, \qquad \Delta G_{nq} = +g_m.$$

Whenever $\{m, n\} \neq \{p, q\}$, $\Delta \mathbf{G} \neq \Delta \mathbf{G}^T$, destroying symmetry ($G_{jk} \neq G_{kj}$) and reciprocity. Even more significantly, $\mathbf{G} + \Delta\mathbf{G}$ is no longer guaranteed positive definite! Consider a two-node passive network ($G_{11} = G_1 + G_{12}$, $G_{12} = -G_{12}$, $G_{22} = G_2 + G_{12}$) augmented by a VCCS injecting $g_m e_1$ *into* node 2 (from datum to node 2, so $m = 0, n = 2, p = 1, q = 0$, stamping $\Delta G_{21} = -g_m$):

$$\mathbf{G}(g_m) = \begin{bmatrix} G_1 + G_{12} & -G_{12} \\ -G_{12} - g_m & G_2 + G_{12} \end{bmatrix}.$$

Computing the determinant exposes a finite **critical transconductance** $g_{m,\text{crit}}$:

$$\det\!\left(\mathbf{G}(g_m)\right) = (G_1 + G_{12})(G_2 + G_{12}) - G_{12}(G_{12} + g_m) = G_1 G_2 + G_{12}(G_1 + G_2 - g_m).$$

Setting $\det(\mathbf{G}) = 0$ yields

$$g_{m,\text{crit}} = G_1 + G_2 + \frac{G_1 G_2}{G_{12}}.$$

As $g_m \to g_{m,\text{crit}}^-$, internal positive feedback drives node voltages to infinity for any nonzero excitation; for $g_m > g_{m,\text{crit}}$, $\det(\mathbf{G})$ flips sign, indicating an active DC latch or unstable negative-resistance regime that would rail in hardware.

### 4.4 Singular-Matrix Topological Checks

Before solving $\mathbf{G}\mathbf{e} = \mathbf{i}_s$ (or MNA), check four exact topological failure modes that render the matrix singular ($\det = 0$):
1. **Floating disconnected subgraph:** A subnetwork with no conductive path to datum has constant-potential null vector $\mathbf{e}_{\text{sub}} = c\,\mathbf{1}$, so $\mathbf{G}\mathbf{e}_{\text{sub}} = \mathbf{0}$.
2. **Voltage-source loop:** A closed loop consisting exclusively of ideal voltage sources either contradicts KVL (no solution if $\sum V_{\text{src}} \neq 0$) or leaves loop current indeterminate (infinitely many solutions if $\sum V_{\text{src}} = 0$).
3. **Current-source cutset:** A node or cutset incident solely to ideal current sources either violates KCL (no solution if $\sum I_{\text{src}} \neq 0$) or leaves the cutset potential floating (indeterminate if $\sum I_{\text{src}} = 0$).
4. **Exact active cancellation ($\det(\mathbf{G}_{\text{active}}) = 0$):** Dependent-source feedback exactly cancels passive damping (as at $g_m = g_{m,\text{crit}}$ above).

## 5. Quantitative Scaling and Regime Comparison

| Nodal Matrix Structure | Symmetry ($\mathbf{G} = \mathbf{G}^T$?) | Invertibility / Eigenvalue Property | Unknowns & Formulation | Physical Meaning |
| --- | --- | --- | --- | --- |
| Connected passive $R$ + $I_s$ | Strictly symmetric | SPD ($\mathbf{e}^T\mathbf{G}\mathbf{e} > 0$, $\det > 0$) | $(N - 1)$ node potentials | Unique passive equilibrium; reciprocal network |
| Grounded $V_s$ added | Symmetric on remaining nodes | SPD on reduced $(N - 2)$ block | Eliminate pinned node $e_j = V_s$ | Fixed potential boundary condition |
| Floating $V_s$ (supernode / MNA) | Symmetric in MNA block form | Indefinite MNA; unique if no $V$-loop | Supernode KCL + $e_j - e_k = V_s$ | Zero-impedance internal constraint |
| Dependent source (stable, $g_m < g_{m,\text{crit}}$) | Asymmetric ($G_{jk} \neq G_{kj}$) | $\det(\mathbf{G}) > 0$; non-reciprocal | Substitute $v_x, i_x$ into $\mathbf{G}$ | Active unilateral amplification or isolation |
| Critical active feedback ($g_m = g_{m,\text{crit}}$) | Asymmetric | Singular ($\det(\mathbf{G}) = 0$) | Linear model breaks down | Infinite DC gain; real circuit saturates or oscillates |
| Floating island / $V$-loop / $I$-cutset | Symmetric or asymmetric | Rank-deficient ($\det = 0$) | Ill-posed topology | Missing datum reference or conflicting ideal sources |

## 6. Worked Example: Supernode with a Transconductance VCCS

Consider a three-node circuit (nodes 1, 2, 3 plus datum 0): an independent current source $I_s = 6.00\text{ mA}$ enters node 1; node 1 connects to datum via $R_1 = 2.00\text{ k}\Omega$; a floating voltage source $V_0 = 4.00\text{ V}$ connects node 1 ($+$) to node 2 ($-$); node 2 connects to datum via $R_2 = 4.00\text{ k}\Omega$ and to node 3 via $R_3 = 2.00\text{ k}\Omega$; node 3 connects to datum via $R_4 = 1.00\text{ k}\Omega$ in parallel with a VCCS delivering $g_m v_2$ into node 3, where $v_2 = e_2$ and $g_m = 3.00\text{ mS}$.

1. **Supernode (1, 2) constraint and KCL:**
   $$e_1 - e_2 = 4.00\text{ V},$$
   $$\frac{e_1}{2.00\text{ k}\Omega} + \frac{e_2}{4.00\text{ k}\Omega} + \frac{e_2 - e_3}{2.00\text{ k}\Omega} = 6.00\text{ mA}.$$
   Substituting $e_1 = e_2 + 4.00$ and multiplying through by $4.00\text{ k}\Omega$ yields:
   $$2(e_2 + 4.00) + e_2 + 2(e_2 - e_3) = 24.0 \implies 5\,e_2 - 2\,e_3 = 16.0.$$
2. **Node 3 KCL (with asymmetric VCCS term $g_m = 3.00\text{ mS}$):**
   $$\frac{e_3 - e_2}{2.00\text{ k}\Omega} + \frac{e_3}{1.00\text{ k}\Omega} - 3.00\text{ mS}\cdot e_2 = 0.$$
   Multiplying by $2.00\text{ k}\Omega$ collects coefficients:
   $$3\,e_3 - 7\,e_2 = 0 \implies e_3 = \frac{7}{3}\,e_2.$$
   Notice the reduced $(e_2, e_3)$ matrix $\begin{bmatrix} 5 & -2 \\ -7 & 3 \end{bmatrix}$ is asymmetric ($-2 \neq -7$) with determinant $5(3) - (-2)(-7) = 15 - 14 = +1 > 0$—close to singular because $g_m = 3.00\text{ mS}$ approaches the critical value $g_{m,\text{crit}} = 3.25\text{ mS}$!
3. **Solve for $e_2, e_1, e_3$ and audit KCL:**
   $$5\,e_2 - 2\left(\frac{7}{3}\,e_2\right) = \frac{1}{3}\,e_2 = 16.0 \implies e_2 = 48.0\text{ V}, \qquad e_1 = 52.0\text{ V}, \qquad e_3 = 112.0\text{ V}.$$
   Checking supernode (1, 2) KCL: $52.0/2.00 + 48.0/4.00 + (48.0 - 112.0)/2.00 = 26.0 + 12.0 - 32.0 = 6.00\text{ mA}$, exact.

## 7. Model Breakdown, Bench Confounders, and Scope Boundaries

### 7.1 Model Breakdown and Bench Confounders

1. **Numerical ill-conditioning across wide resistance spans:** Combining a $10\text{ m}\Omega$ current-sense shunt ($G = 100\text{ S}$) and a $10\text{ M}\Omega$ bias resistor ($G = 10^{-7}\text{ S}$) in one nodal matrix produces a condition number $\kappa(\mathbf{G}) \gtrsim 10^9$, amplifying measurement and floating-point rounding errors unless currents and potentials are scaled carefully or solved in double precision.
2. **Floating nodes and simulator `GMIN` leakage:** Real insulators have finite surface leakage ($\sim 10^{12}\ \Omega$), whereas ideal circuit schematics with capacitively isolated nodes create singular DC matrices; numerical solvers inject a tiny artificial shunt conductance (`GMIN`) to prevent rank deficiency.
3. **Active saturation near $\det(\mathbf{G}) \to 0$:** In the worked example above, $e_3 = 112\text{ V}$ arises purely because linear controlled sources have no power-supply rails. On a physical bench powered by $\pm 15\text{ V}$ rails, the active stage clips long before $g_m$ approaches $g_{m,\text{crit}}$.
4. **Non-ideal ground loops:** Choosing a datum node assumes zero impedance between all ground points; in physical setups carrying multi-ampere return currents, trace milliohms create millivolt potential drops between distinct "ground" pads, breaking single-datum assumptions.

### 7.2 Scope Boundaries

Dependent-source coefficients ($g_m, \mu, \beta, r_m$) are idealized linear constants over unbounded voltage and current domains. Large-signal transistor biasing, sparse numerical LU solvers, PCB ground-plane EMC design, UL/IEC safety compliance, and clinical hardware are excluded.
