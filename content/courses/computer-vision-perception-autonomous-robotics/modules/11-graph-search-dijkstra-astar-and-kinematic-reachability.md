# Graph Search (Dijkstra, A*, Admissible Heuristics) & Manipulator Kinematic Reachability

## Learning aims

Once an occupancy grid and C-space inflation define which discrete states are collision-free, an autonomous laboratory shuttle or planar SCARA pipetting arm must compute a shortest feasible path from start configuration $q_{\mathrm{start}}$ to goal configuration $q_{\mathrm{goal}}$—while verifying that every Cartesian pick or dispense waypoint actually lies inside the manipulator's physical reachability envelope and away from kinematic singularities where joint velocities explode. Blindly running breadth-first search on a fine workspace grid expands tens of thousands of irrelevant cells moving *away* from the target, whereas choosing an overly aggressive, inadmissible distance heuristic can silently return suboptimal detours around deck equipment.

This lesson unites discrete deterministic graph search with continuous manipulator kinematic geometry. You will formulate **Dijkstra's algorithm** and **A* best-first search** ($f(n) = g(n) + h(n)$), prove why **admissible** and **consistent** heuristics guarantee exact shortest-path optimality, compare Manhattan ($L_1$), Euclidean ($L_2$), and **octile** grid heuristics alongside **weighted A*** suboptimality bounds, and derive the exact workspace annulus, inverse-kinematics elbow angle $\theta_2$, and **Jacobian manipulability index** $|\det J|$ for a two-link planar lab arm. All models are original synthetic teaching formulations and confer no live actuator authorization, ISO-10218 safety sign-off, or clinical validation.

## Deterministic graph search: Dijkstra, A*, and heuristic properties

Represent a discretized C-space as a weighted directed graph $G = (V, E, c)$ with nonnegative edge traversal costs $c(u, v) > 0$. Best-first graph search maintains a priority queue (open set) ordered by evaluation function $f(n)$:

$$
f(n) = g(n) + h(n),
$$

where $g(n)$ is the exact accumulated path cost discovered so far from $q_{\mathrm{start}}$ to node $n$, and $h(n)$ is a heuristic estimate of the remaining optimal cost $h^*(n)$ from $n$ to $q_{\mathrm{goal}}$.

- **Dijkstra's algorithm** sets $h(n) \equiv 0$, expanding nodes in strictly increasing order of distance $g(n)$ from the start like concentric circular wavefronts. Dijkstra is guaranteed optimal on any nonnegative-weight graph, yet wastes massive effort exploring directions opposite to the goal.
- **A* search** uses a nonzero heuristic $h(n)$ to focus wavefront expansion directly toward $q_{\mathrm{goal}}$. Two mathematical conditions govern A* optimality and efficiency:
  1. **Admissibility:** $h(n)$ never overestimates the true minimum remaining cost:
     $$
     0 \le h(n) \le h^*(n) \quad \forall n \in V.
     $$
     Admissibility guarantees that the first time A* pops $q_{\mathrm{goal}}$ from the priority queue (in tree search, or graph search with re-opening), its cost $g(q_{\mathrm{goal}}) = C^*$ is strictly optimal!
  2. **Consistency (monotonicity):** $h(n)$ satisfies the triangle inequality across every edge $(n, n') \in E$:
     $$
     h(n) \le c(n, n') + h(n'), \qquad h(q_{\mathrm{goal}}) = 0.
     $$
     Every consistent heuristic is automatically admissible (proved by induction along any optimal path), and guarantees that $f$-values along any path are non-decreasing—so graph-search A* never needs to re-expand a closed node!

Selecting the right grid heuristic requires matching the graph's exact move connectivity for integer coordinate offset $(\Delta x, \Delta y) = (|x - x_g|, |y - y_g|)$:
- **4-connected grid** (cardinal moves of cost $1$ only): **Manhattan ($L_1$) distance** $h_1 = \Delta x + \Delta y$ is exact on an obstacle-free grid, admissible, and consistent.
- **8-connected grid** (cardinal moves cost $1$, diagonal moves cost $\sqrt{2}$): Manhattan distance $h_1$ **violates admissibility** because diagonal steps move $(+1, +1)$ for cost $\sqrt{2} \approx 1.414 < 2$! Both **Euclidean ($L_2$) distance** $h_2 = \sqrt{\Delta x^2 + \Delta y^2}$ and the tighter **octile distance** $h_{\mathrm{oct}}$ are admissible and consistent:
  $$
  h_{\mathrm{oct}}(\Delta x, \Delta y) = \sqrt{2}\,\min(\Delta x, \Delta y) + \left|\Delta x - \Delta y\right|.
  $$
  Because $h_2 \le h_{\mathrm{oct}} \le h^*$ everywhere on an 8-connected grid, $h_{\mathrm{oct}}$ strictly dominates $h_2$ and expands fewer nodes while preserving exact optimality!

When real-time replanning requires faster search at the expense of a small bounded detour, **Weighted A*** inflates the heuristic by factor $w > 1$, setting $f_w(n) = g(n) + w\, h(n)$. Even though $w h(n)$ is inadmissible, one can prove cleanly that if $h$ is admissible, the first goal popped by Weighted A* satisfies the strict **bounded-suboptimality guarantee**:

$$
C_{\mathrm{found}} \le w\, C^*.
$$

## Derivation: A* optimality proof and 2-link manipulator reachability & manipulability

### 1. Proof of A* optimality and weighted suboptimality bound

Suppose $h(n)$ is admissible ($h(n) \le h^*(n)$) and let $C^*$ be the true optimal cost from start to goal. Before $q_{\mathrm{goal}}$ is popped from the open set, some node $n^*$ lying along an optimal path with exact cost $g(n^*) = g^*(n^*)$ must sit inside the open set. Its weighted evaluation score satisfies

$$
f_w(n^*) = g^*(n^*) + w\, h(n^*) \le g^*(n^*) + w\, h^*(n^*) \le w\left[g^*(n^*) + h^*(n^*)\right] = w\, C^*,
$$

using $w \ge 1$ and $g^*(n^*) + h^*(n^*) = C^*$. Because the priority queue pops the minimum-$f_w$ node first, if $q_{\mathrm{goal}}$ is popped with cost $C_{\mathrm{found}} = f_w(q_{\mathrm{goal}})$ (since $h(q_{\mathrm{goal}}) = 0$), we must have $f_w(q_{\mathrm{goal}}) \le f_w(n^*) \le w C^*$. Setting $w = 1$ proves standard A* exact optimality ($C_{\mathrm{found}} = C^*$); setting $w = 1.50$ guarantees solutions never exceed $1.50\times$ optimal length!

### 2. Planar 2-link manipulator workspace annulus and Jacobian manipulability

Now examine whether a 2-link planar laboratory arm (such as a horizontal SCARA pipetting arm with link lengths $L_1, L_2$ and joint angles $\theta_1, \theta_2$) can actually reach a planned Cartesian target $(x, y)$ at radial distance $r = \sqrt{x^2 + y^2}$ from the shoulder axis. Forward kinematics give

$$
x = L_1 \cos\theta_1 + L_2 \cos(\theta_1 + \theta_2), \qquad y = L_1 \sin\theta_1 + L_2 \sin(\theta_1 + \theta_2).
$$

Squaring and summing $x^2 + y^2$ applies the law of cosines to eliminate shoulder angle $\theta_1$:

$$
r^2 = x^2 + y^2 = L_1^2 + L_2^2 + 2 L_1 L_2 \cos\theta_2 \implies \cos\theta_2 = \frac{r^2 - L_1^2 - L_2^2}{2 L_1 L_2}.
$$

Because $|\cos\theta_2| \le 1$, a target is kinematically reachable if and only if $r$ lies inside the **reachable workspace annulus**:

$$
R_{\min} = \left|L_1 - L_2\right| \le r \le L_1 + L_2 = R_{\max}.
$$

Targets with $r > R_{\max}$ lie beyond full arm extension, while targets with $r < R_{\min}$ fall inside the central mechanical dead zone whenever $L_1 \neq L_2$. Moreover, reaching a point near the outer or inner boundary is still operationally perilous! Differentiating $(x, y)^T$ with respect to joint vector $\boldsymbol{\theta} = (\theta_1, \theta_2)^T$ gives the $2 \times 2$ **manipulator Jacobian** $J(\boldsymbol{\theta})$ mapping joint velocities $\dot{\boldsymbol{\theta}}$ to end-effector velocity $\dot{\mathbf{p}} = J \dot{\boldsymbol{\theta}}$:

$$
J(\boldsymbol{\theta}) = \begin{bmatrix} -L_1 s_1 - L_2 s_{12} & -L_2 s_{12} \\ L_1 c_1 + L_2 c_{12} & L_2 c_{12} \end{bmatrix},
$$

where $s_1 = \sin\theta_1$, $c_1 = \cos\theta_1$, $s_{12} = \sin(\theta_1 + \theta_2)$, and $c_{12} = \cos(\theta_1 + \theta_2)$. Evaluating its determinant simplifies cleanly via $\sin(\alpha - \beta) = \sin\alpha\cos\beta - \cos\alpha\sin\beta$:

$$
\det J = L_1 L_2 \left(c_1 s_{12} - s_1 c_{12}\right) = L_1 L_2 \sin\theta_2.
$$

Yoshikawa's **manipulability measure** $w(\boldsymbol{\theta}) = \sqrt{\det(J J^T)} = |\det J| = L_1 L_2 |\sin\theta_2|$ peaks at $\theta_2 = \pm 90^\circ$ ($w_{\max} = L_1 L_2$, maximal isotropic velocity dexterity) and **vanishes identically** at the outstretched singularity ($\theta_2 = 0$) and folded singularity ($\theta_2 = \pi$). Near a kinematic singularity, $J^{-1}$ blows up as $1 / \sin\theta_2$: commanding even a tiny radial pipette motion demands infinite joint angular speeds and destabilizes Cartesian controllers!

## Fully worked example

Evaluate grid heuristics and kinematic reachability for a synthetic benchtop lab-automation cell:

1. **Comparing 8-connected grid heuristics from $(0, 0)$ to $(6, 8)$ ($\Delta x = 6$, $\Delta y = 8$):**
   - Manhattan distance: $h_1 = 6 + 8 = 14.00$.
   - Euclidean distance: $h_2 = \sqrt{6^2 + 8^2} = \sqrt{100} = 10.00$.
   - Octile distance:
     $$
     h_{\mathrm{oct}} = 6\sqrt{2} + |8 - 6| = 8.4853 + 2.0000 = 10.485.
     $$
   Notice that $h_2 = 10.00 < h_{\mathrm{oct}} = 10.485 < h_1 = 14.00$: on an 8-connected grid, $h_{\mathrm{oct}}$ is exact and admissible, $h_2$ is admissible but looser, and $h_1 = 14.00$ **overestimates** the true free-space distance $10.485$ and is therefore **inadmissible**!
   Meanwhile, running Weighted A* with inflation $w = 1.50$ on a deck whose true shortest obstacle-avoiding path has length $C^* = 12.0\ \mathrm{m}$ guarantees the returned path cost never exceeds $w C^* = 1.50 \times 12.0 = 18.0\ \mathrm{m}$.

2. **Planar 2-link SCARA lab arm reachability and manipulability ($L_1 = 0.300\ \mathrm{m}$, $L_2 = 0.250\ \mathrm{m}$):**
   - Workspace annulus: $R_{\min} = |0.300 - 0.250| = 0.050\ \mathrm{m}$, $R_{\max} = 0.300 + 0.250 = 0.550\ \mathrm{m}$.
   - Target microplate well at radial distance $r = 0.400\ \mathrm{m}$:
     $$
     \cos\theta_2 = \frac{0.400^2 - 0.300^2 - 0.250^2}{2(0.300)(0.250)} = \frac{0.1600 - 0.0900 - 0.0625}{0.1500} = \frac{0.0075}{0.1500} = +0.0500,
     $$
     $$
     \theta_2 = \arccos(0.0500) = 87.13^\circ \quad (\text{or } -87.13^\circ \text{ elbow-up/down solutions}).
     $$
   - Jacobian manipulability index at this well:
     $$
     |\det J| = L_1 L_2 \sin(87.13^\circ) = (0.300)(0.250)(0.99875) = 0.07491\ \mathrm{m^2},
     $$
     achieving $99.9\%$ of peak manipulability ($0.0750\ \mathrm{m^2}$)—confirming an ideal, singularity-free workspace placement!

## Regimes and model breakdown

Grid-based A* search faces an unforgiving **curse of dimensionality**: while a 2D $100 \times 100$ mobile-base grid holds only $10^4$ nodes, discretizing a 6-DoF articulated lab manipulator into just $20$ bins per joint spawns $20^6 = 6.4 \times 10^7$ cells, exceeding real-time memory and search budgets completely (motivating the sampling-based PRM/RRT* planners in Lesson 12). In addition, pure geometric shortest-path graphs ignore nonholonomic turning-radius limits on wheeled lab carts and dynamic joint acceleration limits on manipulators, producing sharp jagged corners that must be smoothed and time-scaled (Lesson 14). All search and kinematic calculations here are synthetic educational models without operational or ISO-10218 safety authorization.
