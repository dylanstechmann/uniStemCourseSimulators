# Sampling-Based Motion Planning (PRM, RRT/RRT*) & Collision-Clearance Margins

## Learning aims

Deterministic grid-based search excels in two- and three-dimensional mobile navigation, yet collides directly with the **curse of dimensionality** on articulated 6-DoF or 7-DoF laboratory manipulators: discretizing every joint into even modest angular bins generates tens of millions to billions of cells that no benchtop controller can store or expand. Rather than constructing an explicit grid over all of configuration space $\mathcal{C}$, **sampling-based motion planners** probe $\mathcal{C}_{\mathrm{free}}$ stochastically using a fast black-box collision checker, building sparse collision-free graphs (**Probabilistic Roadmaps, PRM**) or single-query trees (**Rapidly-Exploring Random Trees, RRT and RRT***) directly in continuous high-dimensional joint space.

This lesson derives the mathematical structure and performance limits of PRM, RRT, and asymptotically optimal RRT*. You will quantify the exponential grid-size explosion ($K^d$), formulate exact **narrow-passage sampling probability bounds** ($N = \ln(1 - p)/\ln(1 - p_{\mathrm{pass}})$), evaluate the **RRT* rewiring radius scaling law** $r_n = \gamma (\ln n / n)^{1/d}$, and compute discrete **swept-edge collision-checking subdivision densities** so planners never tunnel silently through thin reagent vials or pipette racks. All planning models are original synthetic teaching formulations and provide no physical robot ISO-10218 safety certification, live actuator authorization, or clinical validation.

## High-dimensional C-space and PRM versus RRT/RRT*

In a $d$-dimensional robot configuration space $\mathcal{C} \subset \mathbb{R}^d$, partitioning each joint coordinate into $K$ discrete bins yields $K^d$ cells. For $d = 2$ and $K = 20$, $20^2 = 400$ cells search instantaneously; for a $d = 6$ articulated benchtop arm, $20^6 = 64{,}000{,}000$ cells overwhelm memory before a single obstacle is checked! Sampling-based planners sidestep explicit C-space discretization by relying solely on two primitives: (1) drawing random configurations $\mathbf{q}_{\mathrm{rand}} \in \mathcal{C}$ and testing point collision validity ($\mathbf{q} \in \mathcal{C}_{\mathrm{free}}$), and (2) running a local planner to test whether the straight-line segment connecting $\mathbf{q}_a$ to $\mathbf{q}_b$ stays strictly inside $\mathcal{C}_{\mathrm{free}}$.

Three foundational algorithms define modern robotic motion planning:

1. **Probabilistic Roadmap (PRM — multi-query):**
   In an offline learning phase, PRM draws $n$ collision-free configurations and connects each node to its $k$ nearest neighbors (or all neighbors within radius $r$) via local collision-free segments, forming an undirected roadmap graph. In the online query phase, start and goal configurations connect to the roadmap and run fast A* search. PRM shines in **static laboratory workcells** where the same arm repeatedly executes hundreds of plate transfers among fixed instruments.
2. **Rapidly-Exploring Random Tree (RRT — single-query):**
   When obstacles move frequently between tasks, RRT grows a single tree rooted at $\mathbf{q}_{\mathrm{start}}$: on each iteration it samples $\mathbf{q}_{\mathrm{rand}}$, finds the nearest existing tree vertex $\mathbf{q}_{\mathrm{near}}$, steers a bounded step $\eta$ toward $\mathbf{q}_{\mathrm{rand}}$ to create $\mathbf{q}_{\mathrm{new}}$, and adds edge $(\mathbf{q}_{\mathrm{near}}, \mathbf{q}_{\mathrm{new}})$ if collision-free. Because the probability of extending any tree vertex is strictly proportional to the volume of its **Voronoi region** in $\mathcal{C}$, RRT exhibits powerful **Voronoi bias**—automatically pulling branches rapidly into the largest unexplored volumes!
   While RRT is **probabilistically complete** (the probability of finding a valid path, if one exists, approaches $1$ as sample count $n \to \infty$), Karaman and Frazzoli proved a landmark limitation: standard RRT is **almost surely suboptimal**, locking in jagged early detours that never converge to the shortest path even as $n \to \infty$!
3. **Optimal RRT (RRT* — asymptotically optimal):**
   RRT* adds two lightweight local graph operations inside a shrinking hypersphere neighborhood of radius $r_n$ around every newly added node $\mathbf{q}_{\mathrm{new}}$:
   - **Choose best parent:** instead of attaching blindly to $\mathbf{q}_{\mathrm{near}}$, connect $\mathbf{q}_{\mathrm{new}}$ to whichever collision-free neighbor inside radius $r_n$ minimizes total path cost from $\mathbf{q}_{\mathrm{start}}$.
   - **Rewire neighbors:** check every other neighbor inside radius $r_n$ and reparent it through $\mathbf{q}_{\mathrm{new}}$ whenever routing through $\mathbf{q}_{\mathrm{new}}$ strictly lowers its cost-to-come!

## Derivation: narrow-passage sampling, RRT* rewiring radius, and edge-tunneling guards

### 1. Narrow-passage sampling bottleneck

Sampling-based planners struggle most when a feasible path must squeeze through a **narrow C-space passage** (such as reaching a robotic gripper between two tall reagent carboys or into an incubator bay door) occupying tiny relative volume fraction $p_{\mathrm{pass}} = V_{\mathrm{pass}} / V_{\mathrm{free}} \ll 1$. Under uniform random sampling of $\mathcal{C}_{\mathrm{free}}$, the number of samples until the first valid configuration lands inside the passage follows a geometric distribution with expected sample count

$$
\mathbb{E}[N] = \frac{1}{p_{\mathrm{pass}}}.
$$

Across $N$ independent uniform samples, the probability of missing the passage completely is $(1 - p_{\mathrm{pass}})^N$. Guaranteeing at least one sample inside the passage with confidence probability $p_{\mathrm{hit}} \in (0, 1)$ requires

$$
1 - \left(1 - p_{\mathrm{pass}}\right)^N \ge p_{\mathrm{hit}} \implies N \ge \frac{\ln(1 - p_{\mathrm{hit}})}{\ln\!\left(1 - p_{\mathrm{pass}}\right)} \approx \frac{-\ln(1 - p_{\mathrm{hit}})}{p_{\mathrm{pass}}}.
$$

Notice the exact structural parallel to Lesson 6's RANSAC bound: as passage clearance narrows in $d$ dimensions, $p_{\mathrm{pass}}$ shrinks as $(\text{clearance})^d$, causing required uniform samples $N$ to explode—explaining why practical lab planners combine goal-biased bidirectional trees (**RRT-Connect**), Gaussian/bridge obstacle-boundary sampling, and informed ellipsoidal sampling (**Informed RRT***).

### 2. RRT* asymptotic optimality rewiring radius

For RRT* to guarantee **asymptotic optimality** (path cost converging almost surely to $C^*$ as $n \to \infty$) while keeping average neighbor degree logarithmic $O(\ln n)$ rather than linear $O(n)$, the neighborhood search radius $r_n$ must shrink slowly enough that every ball still contains $\Omega(\ln n)$ vertices for percolation across the optimal path. Karaman and Frazzoli proved that setting

$$
r_n = \min\!\left(\gamma_{\mathrm{RRT}^*} \left(\frac{\ln n}{n}\right)^{1/d},\ \eta\right)
$$

with scaling constant $\gamma_{\mathrm{RRT}^*} > \left(2(1 + 1/d)\right)^{1/d} \left(\mu(\mathcal{C}_{\mathrm{free}}) / \zeta_d\right)^{1/d}$ (where $\mu(\mathcal{C}_{\mathrm{free}})$ is free-space volume and $\zeta_d$ is the unit $d$-ball volume) achieves asymptotic optimality while preserving fast $O(n \ln n)$ total runtime! Observe the crucial exponent $1/d$: in $d = 2$, $r_n$ shrinks as $(\ln n / n)^{1/2}$, whereas in $d = 6$, the sixth root $(\ln n / n)^{1/6}$ shrinks very slowly, meaning high-dimensional RRT* inspects far more neighbors per step.

### 3. Swept-edge collision-checking step size (preventing obstacle tunneling)

A subtle yet catastrophic implementation bug in RRT and PRM occurs when checking collisions only at discrete points spaced too far apart along candidate edge $(\mathbf{q}_a, \mathbf{q}_b)$ of length $L_e$: if step size $\delta_{\mathrm{check}}$ exceeds obstacle thickness, consecutive test samples land cleanly on opposite sides of a thin glass capillary or microplate rack divider, allowing the robot arm to **tunnel straight through a solid obstacle**!

Consider a point in inflated C-space passing outside a circular obstacle of inflated radius $R_{\mathrm{eff}}$ with minimum allowed clearance $c_{\mathrm{min}}$ (or requiring discrete chord sagitta $\le c_{\mathrm{min}}$). By elementary circle chord geometry, a straight chord of length $\delta_{\mathrm{check}}$ whose endpoints lie at radius $R_{\mathrm{eff}} + c_{\mathrm{min}}$ stays strictly outside radius $R_{\mathrm{eff}}$ if and only if the midpoint distance $\sqrt{(R_{\mathrm{eff}} + c_{\mathrm{min}})^2 - (\delta_{\mathrm{check}}/2)^2} \ge R_{\mathrm{eff}}$:

$$
\delta_{\mathrm{check}} \le 2\sqrt{c_{\mathrm{min}}\left(2 R_{\mathrm{eff}} + c_{\mathrm{min}}\right)}.
$$

When thin uninflated barriers or sharp fixture edges exist (small local curvature $R_{\mathrm{eff}} \to 0$), robotics engineers enforce the strict conservative subdivision bound $\delta_{\mathrm{check}} \le \frac{1}{2} c_{\mathrm{min}}$ (requiring at least $M = \lceil L_e / \delta_{\mathrm{check}} \rceil$ intermediate collision checks along every segment—or exact continuous collision detection via swept bounding volumes!).

## Fully worked example

Audit a synthetic benchtop robotic motion-planning benchmark for a 6-DoF manipulator and a 3-DoF Cartesian gantry stage:

1. **Curse of dimensionality for a 6-DoF joint grid:**
   Discretizing each of $d = 6$ rotary joints into $K = 20$ coarse angular bins ($18^\circ$ resolution over $360^\circ$) produces
   $$
   N_{\mathrm{grid}} = 20^6 = 64{,}000{,}000 = 64.0\ \text{million cells},
   $$
   showing immediately why uniform joint-space A* is intractable for articulated arms.

2. **Narrow-passage sample budget ($p_{\mathrm{pass}} = 0.005$, $p_{\mathrm{hit}} = 0.95$):**
   On a $1.00\ \mathrm{m^2}$ free deck where a tight passage between pipette racks occupies $0.005\ \mathrm{m^2}$ ($p_{\mathrm{pass}} = 0.005$), expected uniform samples to hit the passage once is $\mathbb{E}[N] = 1 / 0.005 = 200$ samples. Guaranteeing $95\%$ hit probability demands
   $$
   N_{95\%} = \frac{\ln(1 - 0.95)}{\ln(1 - 0.005)} = \frac{-2.99573}{-0.0050125} = 597.65 \implies 598\ \text{samples}.
   $$

3. **RRT* rewiring radius in $d = 3$ space ($\gamma = 0.80\ \mathrm{m}$, $n = 1000$ nodes):**
   $$
   r_{1000} = 0.80 \left(\frac{\ln 1000}{1000}\right)^{1/3} = 0.80 \left(\frac{6.9078}{1000}\right)^{1/3} = 0.80 \times 0.19045 = 0.1524\ \mathrm{m}.
   $$
   Growing the tree tenfold to $n = 10{,}000$ nodes shrinks $r_{10{,}000} = 0.80 (9.2103 / 10{,}000)^{1/3} = 0.0778\ \mathrm{m}$—nearly halving the local search radius while continuing to polish path optimality.

4. **Swept-edge collision-checking subdivisions:**
   To test a candidate segment of length $L_e = 180.0\ \mathrm{mm}$ safely under conservative step limit $\delta_{\mathrm{check}} \le 0.50\, c_{\mathrm{min}} = 6.0\ \mathrm{mm}$ (for clearance margin $c_{\mathrm{min}} = 12.0\ \mathrm{mm}$), the planner must evaluate at least
   $$
   M = \left\lceil \frac{180.0}{6.0} \right\rceil = 30\ \text{subdivisions}.
   $$
   Checking only the start and end endpoints would blindly tunnel through any $20\ \mathrm{mm}$ sample vial sitting along the chord!

## Regimes and model breakdown

Sampling-based planners carry three operational caveats that every robotics engineer must respect: (1) **probabilistic completeness cannot prove infeasibility**—if a passage is completely blocked, RRT runs endlessly until an arbitrary timeout expires without certifying that no path exists; (2) **random variance and jerky geometry** mean repeated RRT runs on identical scenes produce different paths containing superfluous detours, requiring post-processing **shortcutting**, B-spline smoothing, and deterministic seeded regression benchmarks; and (3) **kinodynamic differential constraints** (bounded joint acceleration, torque, and velocity) are ignored by pure geometric straight-line C-space segments unless combined with trajectory time-scaling (Lesson 14) or kinodynamic steering. All planning benchmarks here are synthetic teaching models without ISO-10218 physical safety or live actuator authorization.
