# Occupancy Grids, Log-Odds Sensor Fusion & Configuration-Space (C-Space) Obstacle Inflation

## Learning aims

Knowing a robot's pose via EKF or SLAM is useless for collision-free navigation unless the robot also maintains a metric map of free space and obstacles—and converts raw physical obstacle shapes into the exact forbidden regions of its own planning space. In automated laboratory workcells populated by reagent bottles, centrifuge housings, pipettor towers, and occasional misplaced tool trays, depth cameras and planar LiDAR sensors generate thousands of noisy range returns per second. Fusing those returns directly in raw probability space requires repeated nonlinear Bayes normalizations and suffers severe numerical underflow near $p \to 0$ or $p \to 1$.

This lesson formulates **occupancy-grid mapping** in numerically stable **log-odds (logit) coordinates**, derives the exact additive binary Bayes update rule and dynamic-environment clamping bounds, and constructs **Configuration-Space (C-space) obstacle inflation** via the Minkowski sum $O_{\mathrm{C}} = O \oplus (-R)$ so that a finite-radius robot or manipulator wrist can be planned cleanly as a single mathematical point. You will quantify exact corridor passability margins and discrete grid quantization padding. All models are original synthetic teaching formulations and confer no ISO-10218 physical safety certification, live actuator authorization, or clinical validation.

## Binary Bayes occupancy mapping in log-odds form

Discretize a 2D workspace (or 3D voxel benchtop volume) into a uniform grid of cells $m_i$ of side length $\Delta g$, where each cell holds a binary occupancy state $m_i \in \{0, 1\}$ ($1$ = occupied, $0$ = free). Assuming conditional independence across cells given known robot poses $\mathbf{x}_{1:t}$, the posterior map factors into independent per-cell probabilities $p(m_i \mid \mathbf{z}_{1:t}, \mathbf{x}_{1:t})$.

To convert multiplicative Bayes updates into simple floating-point additions, map any probability $p \in (0, 1)$ onto its **log-odds** (logit) value $l \in (-\infty, +\infty)$, with exact logistic-sigmoid inverse:

$$
l = \operatorname{logit}(p) = \ln\!\left(\frac{p}{1 - p}\right), \qquad p = \sigma(l) = \frac{1}{1 + e^{-l}} = \frac{e^l}{1 + e^l}.
$$

Verify key anchor points immediately: complete uncertainty $p = 0.50$ maps to $l = \ln(1) = 0$; high confidence occupied $p = 0.80$ maps to $l = \ln(4) = +1.3863$; and symmetric confidence free $p = 0.20$ maps to $l = -\ln(4) = -1.3863$.

Now apply Bayes' rule to a static binary cell $m_i$ receiving a new sensor scan $\mathbf{z}_t$ (whose inverse sensor model reports hit/miss occupancy probability $p_{\mathrm{sens}} = p(m_i = 1 \mid \mathbf{z}_t, \mathbf{x}_t)$ along the ray):

$$
\frac{p(m_i = 1 \mid \mathbf{z}_{1:t})}{p(m_i = 0 \mid \mathbf{z}_{1:t})} = \frac{p(m_i = 1 \mid \mathbf{z}_t)}{p(m_i = 0 \mid \mathbf{z}_t)} \cdot \frac{p(m_i = 0)}{p(m_i = 1)} \cdot \frac{p(m_i = 1 \mid \mathbf{z}_{1:t-1})}{p(m_i = 0 \mid \mathbf{z}_{1:t-1})}.
$$

Taking natural logarithms of both sides collapses recursive Bayesian sensor fusion into a single subtraction and addition per ray-traced grid cell:

$$
l_t(m_i) = l_{t-1}(m_i) + \underbrace{\ln\!\left(\frac{p(m_i = 1 \mid \mathbf{z}_t)}{1 - p(m_i = 1 \mid \mathbf{z}_t)}\right)}_{l_{\mathrm{sens}}} - \underbrace{\ln\!\left(\frac{p_0}{1 - p_0}\right)}_{l_0}.
$$

When the uninformative prior is $p_0 = 0.50$ ($l_0 = 0$), every occupied beam endpoint simply adds constant $+l_{\mathrm{occ}} > 0$ while every free cell traversed along the ray adds constant $l_{\mathrm{free}} < 0$! No divisions, no exponentials during scan integration, and zero numerical underflow—converting $l_t \to p_t$ only when rendering or thresholding the map for motion planning!

Crucially, however, real autonomous labs are *not* permanently static: technicians remove empty solvent bottles and place new microplate racks onto the bench. If a cell accumulates $1000$ consecutive occupied hits from a bottle sitting on the deck for ten minutes, unclamped log-odds soar to $l = +1386$; once a human picks up the bottle, clearing that cell with $l_{\mathrm{free}} = -1.10$ would require more than $1260$ consecutive free scans before the cell flips back below $0.50$! **Log-odds clamping** restricts every cell to a finite saturation band:

$$
l_t(m_i) = \operatorname{clip}\!\left(l_{t-1}(m_i) + l_{\mathrm{sens}} - l_0,\ l_{\min},\ l_{\max}\right) \quad (\text{e.g., } l_{\min} = -4.0,\ l_{\max} = +4.0).
$$

Clamping caps certainty near $98.2\%$ while guaranteeing that a removed obstacle clears cleanly within just $4\text{ to }6$ fresh sensor frames!

## Derivation: Minkowski-sum C-space obstacle inflation and corridor passability

Planning paths for a physical robot body $R(\mathbf{q})$ among workspace obstacles $O \subset \mathbb{R}^2$ requires checking whether $R(\mathbf{q}) \cap O \neq \emptyset$ at every candidate configuration $\mathbf{q}$. Repeating full polygon-intersection tests inside a graph search or sampling planner is slow and error-prone. Lozano-Pérez's **Configuration-Space (C-space)** transformation shifts the robot's geometry directly onto the obstacles once up front, reducing the robot to an infinitesimal point $\mathbf{q}$!

### 1. Minkowski sum for translational rigid bodies

For a rigid robot translating in the plane with reference point at $\mathbf{q} = (x, y)^T$, the swept footprint is $R(\mathbf{q}) = \{ \mathbf{q} + \mathbf{r} \mid \mathbf{r} \in R(\mathbf{0}) \}$. A collision occurs if and only if there exist $\mathbf{o} \in O$ and $\mathbf{r} \in R(\mathbf{0})$ such that $\mathbf{q} + \mathbf{r} = \mathbf{o}$, i.e., $\mathbf{q} = \mathbf{o} - \mathbf{r}$. Therefore, the exact forbidden C-space obstacle set $O_{\mathrm{C}}$ is the **Minkowski sum** of obstacle $O$ with the reflected robot shape $-R(\mathbf{0})$:

$$
O_{\mathrm{C}} = O \oplus \left(-R(\mathbf{0})\right) = \left\{ \mathbf{o} - \mathbf{r} \;\middle|\; \mathbf{o} \in O,\ \mathbf{r} \in R(\mathbf{0}) \right\}.
$$

When the robot wrist or mobile shuttle is bounded conservatively by a disk of radius $r_{\mathrm{rob}}$, an obstacle is bounded by a disk of radius $r_{\mathrm{obs}}$, and engineers add a mandatory safety clearance buffer $c_{\mathrm{safe}}$ (accounting for localization covariance, braking distance, and mechanical tolerance), the Minkowski sum is simply a concentric disk of **inflated C-space radius**:

$$
R_{\mathrm{eff}} = r_{\mathrm{obs}} + r_{\mathrm{rob}} + c_{\mathrm{safe}}.
$$

### 2. Narrow-corridor passability and grid discretization padding

Now place two cylindrical lab obstacles of radius $r_{\mathrm{obs}}$ whose centers are separated by distance $D_c$. The physical edge-to-edge gap between their surfaces is $W_{\mathrm{gap}} = D_c - 2 r_{\mathrm{obs}}$. Each obstacle inflates into C-space by $r_{\mathrm{rob}} + c_{\mathrm{safe}}$ toward the corridor centerline, consuming $2(r_{\mathrm{rob}} + c_{\mathrm{safe}})$ from the open gap. The remaining **free C-space channel width** $W_{\mathrm{C}}$ for the robot center point is therefore

$$
W_{\mathrm{C}} = D_c - 2 R_{\mathrm{eff}} = W_{\mathrm{gap}} - 2\left(r_{\mathrm{rob}} + c_{\mathrm{safe}}\right).
$$

Equivalently, the one-sided clearance margin from the robot perimeter to each obstacle wall along the corridor centerline is $c_{\mathrm{margin}} = W_{\mathrm{gap}} / 2 - r_{\mathrm{rob}}$, requiring $c_{\mathrm{margin}} \ge c_{\mathrm{safe}}$ (i.e., $W_{\mathrm{C}} \ge 0$) for a feasible passage!

Finally, when rasterizing continuous C-space obstacles onto a discrete occupancy grid of cell width $\Delta g$, a cell center can sit up to half a cell diagonal $\frac{\sqrt{2}}{2} \Delta g \approx 0.707\, \Delta g$ away from an obstacle boundary inside the same cell. Conservative discrete planning therefore inflates occupied grid cells by at least $\lceil (r_{\mathrm{rob}} + c_{\mathrm{safe}} + \frac{\sqrt{2}}{2}\Delta g) / \Delta g \rceil$ cells—ensuring no discrete grid corner can graze a physical flask, at the cost of narrowing tight corridors by roughly $\sqrt{2}\,\Delta g$ if grid resolution $\Delta g$ is chosen too coarsely!

## Fully worked example

Audit log-odds sensor fusion and C-space obstacle inflation for a synthetic benchtop liquid-handling deck mapped on a $\Delta g = 10.0\ \mathrm{mm}$ occupancy grid:

1. **Log-odds hit update and multi-scan posterior occupancy:**
   An optical depth camera reports occupied hit probability $p_{\mathrm{hit}} = 0.80$ and free miss probability $p_{\mathrm{miss}} = 0.25$ starting from uniform prior $p_0 = 0.50$ ($l_0 = 0$). Compute the additive increments:
   $$
   l_{\mathrm{occ}} = \ln\!\left(\frac{0.80}{1 - 0.80}\right) = \ln(4) = +1.3863, \qquad l_{\mathrm{free}} = \ln\!\left(\frac{0.25}{1 - 0.25}\right) = \ln\!\left(\frac{1}{3}\right) = -1.0986.
   $$
   After $n = 3$ consecutive occupied hits on a reagent bottle wall, the log-odds sum to $l_3 = 3 \ln 4 = \ln 64 = 4.1589$, giving exact posterior occupancy probability
   $$
   p_3 = \frac{1}{1 + e^{-\ln 64}} = \frac{64}{64 + 1} = \frac{64}{65} = 0.9846 \quad (98.46\%).
   $$
   By contrast, if a cell receives $2$ occupied hits followed by $1$ free pass-through observation, $l = 2 \ln 4 - \ln 3 = \ln(16/3) = 1.6740$, yielding exact posterior probability
   $$
   p = \frac{16/3}{1 + 16/3} = \frac{16}{19} = 0.8421 \quad (84.21\%).
   $$

2. **Minkowski C-space inflation and reagent-bottle corridor clearance:**
   Two cylindrical reagent bottles ($r_{\mathrm{obs}} = 35.0\ \mathrm{mm}$) stand on the deck with center-to-center spacing $D_c = 200.0\ \mathrm{mm}$, leaving an open edge-to-edge gap $W_{\mathrm{gap}} = 200.0 - 2(35.0) = 130.0\ \mathrm{mm}$. A gripper-wrist assembly with bounding radius $r_{\mathrm{rob}} = 45.0\ \mathrm{mm}$ requires a minimum safety clearance buffer $c_{\mathrm{safe}} = 10.0\ \mathrm{mm}$. Compute the inflated C-space obstacle radius and free C-space channel:
   $$
   R_{\mathrm{eff}} = 35.0 + 45.0 + 10.0 = 90.0\ \mathrm{mm},
   $$
   $$
   W_{\mathrm{C}} = 200.0 - 2(90.0) = 20.0\ \mathrm{mm} > 0, \qquad c_{\mathrm{margin}} = \frac{130.0}{2} - 45.0 = 20.0\ \mathrm{mm} \ge 10.0\ \mathrm{mm}.
   $$
   The wrist center enjoys a $20.0\ \mathrm{mm}$-wide collision-free channel (two full $10\ \mathrm{mm}$ grid cells wide!). However, notice what happens if localization drift forces engineers to raise the safety buffer to $c_{\mathrm{safe}} = 25.0\ \mathrm{mm}$: $R_{\mathrm{eff}}$ expands to $105.0\ \mathrm{mm}$ and $W_{\mathrm{C}} = 200.0 - 210.0 = -10.0\ \mathrm{mm} < 0$, completely pinching the corridor shut!

## Regimes and model breakdown

Standard 2D occupancy grids rely on three simplifying assumptions that break down in dense laboratory workcells: (1) **cell independence** ignores spatial correlation along extended rays, causing oblique grazing beams on glass flasks to double-count evidence and inflate false-free carving; (2) **planar 2D slicing** cannot represent overhangs (such as a raised gantry bridge or pipette rack sitting above an open deck slot), requiring 3D OctoMap or Euclidean Signed Distance Field (ESDF) voxel representations; and (3) **circular robot bounding disks** become overly conservative for elongated asymmetric grippers or articulated multi-link robot arms, whose true C-space obstacles are complex curved manifolds inside 6D joint space rather than simple 2D Minkowski circles. All occupancy and clearance calculations here are synthetic educational models and provide no ISO-10218 physical safety certification or live robot deployment clearance.
