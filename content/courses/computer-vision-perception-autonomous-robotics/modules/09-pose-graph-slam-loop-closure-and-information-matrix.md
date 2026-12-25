# Pose-Graph SLAM, Loop Closure & Information-Matrix Conditioning

## Learning aims

Recursive EKF filtering marginalizes past robot poses away at every step, permanently locking in linearization errors made when the robot was still uncertain. Whenever a mobile laboratory shuttle navigates a full circuit around an analytical facility without an external motion-capture system—Simultaneous Localization and Mapping (**SLAM**)—returning to a previously visited docking bench provides a **loop closure** that retroactively corrects *every* pose along the entire trajectory! Modern robotics solves this global estimation problem as a sparse nonlinear **pose-graph optimization** (factor graph), exploiting the mathematical sparsity of the information matrix $H = J^T \Omega J$ so trajectories spanning thousands of poses optimize in milliseconds.

This lesson formulates maximum a posteriori (MAP) pose-graph SLAM, derives the Gauss-Newton sparse normal equations and gauge-freedom anchoring, proves analytically how loop closure slashes both end-node variance and the **condition number $\kappa(H)$** of the information matrix, shows how closure residuals distribute smoothly across odometry chains, and develops **Huber robust M-estimation** to prevent a single false-positive loop closure from tearing the entire laboratory map apart. All models are original synthetic teaching formulations and confer no live actuator authorization, ISO-10218 safety certification, or clinical validation.

## Factor graphs, MAP pose optimization, and Gauss-Newton normal equations

Represent a robot trajectory by a set of $N + 1$ pose nodes $\mathbf{x} = (\mathbf{x}_0, \mathbf{x}_1, \dots, \mathbf{x}_N)^T$, where consecutive nodes $(i, i + 1)$ are linked by noisy **odometry factors** $\mathbf{z}_{i, i+1}$ with information matrix $\Omega_{i, i+1} = \Sigma_{i, i+1}^{-1}$, and revisited non-adjacent locations $(i, j)$ are linked by **loop-closure factors** $\mathbf{z}_{ij}$ with information $\Omega_{ij}$. Let $\mathbf{e}_{ij}(\mathbf{x}_i, \mathbf{x}_j) = \hat{\mathbf{z}}_{ij}(\mathbf{x}_i, \mathbf{x}_j) - \mathbf{z}_{ij}$ denote the residual error vector on edge $(i, j) \in \mathcal{E}$.

Under independent Gaussian edge noise, maximizing the joint posterior probability over the entire trajectory is strictly equivalent to minimizing the negative log-likelihood sum of squared Mahalanobis edge errors:

$$
\mathbf{x}^* = \arg\min_{\mathbf{x}} F(\mathbf{x}), \qquad F(\mathbf{x}) = \sum_{(i, j) \in \mathcal{E}} \mathbf{e}_{ij}(\mathbf{x}_i, \mathbf{x}_j)^T\, \Omega_{ij}\, \mathbf{e}_{ij}(\mathbf{x}_i, \mathbf{x}_j).
$$

Notice immediately a fundamental physical symmetry: shifting or rotating *all* poses rigidly by the same global transform leaves every relative edge residual $\mathbf{e}_{ij}$ unchanged! Without anchoring at least one pose (typically fixing the starting dock $\mathbf{x}_0 = \mathbf{0}$ or adding a strong prior factor $\mathbf{x}_0^T \Omega_0 \mathbf{x}_0$), the global Hessian $H$ is strictly singular—a property called **gauge freedom**.

Starting from an initial odometry guess $\breve{\mathbf{x}}$, linearize each edge residual via its Jacobian blocks $A_{ij} = \partial \mathbf{e}_{ij} / \partial \mathbf{x}_i$ and $B_{ij} = \partial \mathbf{e}_{ij} / \partial \mathbf{x}_j$:

$$
\mathbf{e}_{ij}(\breve{\mathbf{x}} + \Delta\mathbf{x}) \approx \mathbf{e}_{ij}(\breve{\mathbf{x}}) + J_{ij}\, \Delta\mathbf{x}.
$$

Differentiating the resulting quadratic approximation with respect to increment $\Delta\mathbf{x}$ and setting the gradient to zero yields the **Gauss-Newton normal equations**:

$$
H\, \Delta\mathbf{x} = -\mathbf{b}, \qquad H = \sum_{(i, j) \in \mathcal{E}} J_{ij}^T\, \Omega_{ij}\, J_{ij}, \qquad \mathbf{b} = \sum_{(i, j) \in \mathcal{E}} J_{ij}^T\, \Omega_{ij}\, \mathbf{e}_{ij}(\breve{\mathbf{x}}).
$$

Observe the profound structural advantage of the **information matrix** $H$: whereas the covariance matrix $\Sigma = H^{-1}$ becomes completely *dense* after a single loop closure (correlating every pose with every other pose), the information matrix $H$ stays **strictly sparse**, holding nonzero off-diagonal blocks *only* at entries $(i, j)$ directly connected by an observed graph edge! Sparse Cholesky or QR factorization solves $H \Delta\mathbf{x} = -\mathbf{b}$ in near-linear time $O(N)$ instead of dense $O(N^3)$, enabling real-time large-scale SLAM.

## Derivation: loop-closure variance collapse, residual distribution, and matrix conditioning

To grasp the exact mechanics of pose-graph SLAM without burying insight inside high-dimensional Lie algebra, derive closed-form solutions for a 1D anchored pose graph with anchor $x_0 = 0$ and free nodes $\mathbf{x} = (x_1, \dots, x_N)^T$.

### 1. Open odometry chain versus loop-closed precision addition

Consider $N$ sequential odometry measurements $z_{k-1, k} = x_k - x_{k-1} + \epsilon_k$ each carrying equal scalar information $\omega_o = 1 / \sigma_o^2$. Before loop closure, each node estimate simply accumulates odometry increments: $\bar{x}_k = \sum_{m=1}^{k} z_{m-1, m}$, and the end-node variance grows linearly as $\sigma_{N,\mathrm{open}}^2 = N \sigma_o^2$, giving chain information $\omega_{\mathrm{chain}} = \omega_o / N$.

Now add a direct loop-closure edge connecting anchor $x_0 = 0$ to end node $x_N$ measuring $z_{0N}$ with information $\omega_L = 1 / \sigma_L^2$. Because the $N$-step odometry chain and the direct loop edge represent two independent Gaussian information paths linking $x_0$ to $x_N$, the exact posterior precision and MAP estimate at node $N$ follow precision addition:

$$
\omega_{N,\mathrm{post}} = \frac{\omega_o}{N} + \omega_L \implies \sigma_{N,\mathrm{post}}^2 = \frac{1}{\omega_o / N + \omega_L},
$$

$$
\hat{x}_N = \frac{(\omega_o / N)\,\bar{x}_N + \omega_L\, z_{0N}}{(\omega_o / N) + \omega_L}.
$$

How does the total closure discrepancy $\Delta_N = \hat{x}_N - \bar{x}_N$ propagate backward into intermediate nodes $x_1, \dots, x_{N-1}$? Minimize $\sum_{k=1}^{N} \omega_o (x_k - x_{k-1} - z_{k-1,k})^2$ subject to fixed endpoints $x_0 = 0$ and $x_N = \hat{x}_N$. Setting partial derivatives $\partial / \partial x_k = 0$ forces equal residual stress across every identical odometry link:

$$
\hat{x}_k - \hat{x}_{k-1} - z_{k-1,k} = \frac{\Delta_N}{N} \implies \hat{x}_k = \bar{x}_k + \frac{k}{N}\, \Delta_N.
$$

Every edge absorbs an equal share $\Delta_N / N$ of the loop correction (an exact mechanical analogy to a chain of $N$ identical linear springs stretched across a fixed boundary!). If an edge has higher information (smaller $\sigma$), it behaves like a stiffer spring and bends proportionally less.

### 2. Information-matrix eigenvalues and condition number $\kappa(H)$

Examine how loop closure stabilizes numerical solving by comparing the $2 \times 2$ anchored information matrices for $N = 2$ free poses $(x_1, x_2)$ with unit odometry information $\omega_o = 1$:
- **Open chain** ($e_{01} = x_1 - z_{01}$, $e_{12} = x_2 - x_1 - z_{12}$):
  $$
  H_{\mathrm{open}} = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix} + \begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix} = \begin{bmatrix} 2 & -1 \\ -1 & 1 \end{bmatrix}.
  $$
  Solving $\det(H_{\mathrm{open}} - \lambda I) = \lambda^2 - 3\lambda + 1 = 0$ yields eigenvalues $\lambda_{\max} = (3 + \sqrt{5})/2 = 2.6180$ and $\lambda_{\min} = (3 - \sqrt{5})/2 = 0.3820$, giving condition number
  $$
  \kappa(H_{\mathrm{open}}) = \frac{\lambda_{\max}}{\lambda_{\min}} = \frac{2.6180}{0.3820} = 6.854.
  $$
  More generally, for an $N$-node open chain, the smallest eigenvalue shrinks as $\lambda_{\min} \sim \pi^2 / (4 N^2)$, causing $\kappa(H_{\mathrm{open}})$ to blow up quadratically as $O(N^2)$!
- **Loop-closed ring** (adding loop edge $e_{02} = x_2 - z_{02}$ with $\omega_L = 1$):
  $$
  H_{\mathrm{loop}} = \begin{bmatrix} 2 & -1 \\ -1 & 1 \end{bmatrix} + \begin{bmatrix} 0 & 0 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}.
  $$
  Its characteristic equation $(2 - \lambda)^2 - 1 = 0$ yields exact eigenvalues $\lambda_{\max} = 3.000$ and $\lambda_{\min} = 1.000$, slashing condition number more than in half to
  $$
  \kappa(H_{\mathrm{loop}}) = \frac{3.000}{1.000} = 3.000!
  $$

### 3. Robust Huber M-estimation against false loop closures

Standard quadratic loss $\rho(r) = \frac{1}{2} r^2$ assumes zero false-positive loop closures. In a repetitive laboratory with nearly identical incubator bays, a place-recognition front end occasionally asserts a false loop closure with massive residual $|r| \gg \delta$. Under quadratic loss, that single bad edge bends the whole map wildly. Replacing quadratic error with the **Huber robust kernel** (threshold $\delta > 0$) preserves quadratic efficiency for small inlier residuals while capping outlier influence linearly:

$$
\rho_{\mathrm{H}}(r) = \begin{cases} \frac{1}{2} r^2, & |r| \le \delta, \\[4pt] \delta \left(|r| - \frac{1}{2}\delta\right), & |r| > \delta, \end{cases} \qquad w_{\mathrm{H}}(r) = \frac{\rho_{\mathrm{H}}'(r)}{r} = \begin{cases} 1, & |r| \le \delta, \\[4pt] \dfrac{\delta}{|r|}, & |r| > \delta. \end{cases}
$$

Inside Iteratively Reweighted Least Squares (IRLS), each edge's information is scaled by $w_{\mathrm{H}}(r)$, automatically down-weighting gross loop-closure outliers (or paired with switchable/Cauchy kernels that attenuate severe outliers even further toward zero).

## Fully worked example

Audit a synthetic 4-node anchored 1D laboratory-corridor pose graph ($x_0 = 0$, free nodes $x_1, x_2, x_3$) with three sequential odometry edges measuring $z_{01} = z_{12} = z_{23} = 1.00\ \mathrm{m}$ at equal precision $\omega_o = 1.00\ \mathrm{m}^{-2}$ ($\sigma_o = 1.00\ \mathrm{m}$):

1. **Open-chain state before loop closure:**
   Dead-reckoning estimates are $\bar{x}_1 = 1.00\ \mathrm{m}$, $\bar{x}_2 = 2.00\ \mathrm{m}$, and $\bar{x}_3 = 3.00\ \mathrm{m}$, with end-node variance $\sigma_{3,\mathrm{open}}^2 = 3 \times 1.00^2 = 3.00\ \mathrm{m^2}$ ($\sigma_{3,\mathrm{open}} = 1.732\ \mathrm{m}$) and chain precision $\omega_{\mathrm{chain}} = 1/3\ \mathrm{m}^{-2}$.

2. **Loop-closure update ($z_{03} = 2.60\ \mathrm{m}$, $\omega_L = 1.00\ \mathrm{m}^{-2}$):**
   Combining the 3-edge chain and direct loop edge yields posterior precision and variance at node $3$:
   $$
   \omega_{3,\mathrm{post}} = \frac{1}{3} + 1 = \frac{4}{3}\ \mathrm{m}^{-2} \implies \sigma_{3,\mathrm{post}}^2 = \frac{3}{4} = 0.750\ \mathrm{m^2}, \qquad \sigma_{3,\mathrm{post}} = \sqrt{0.750} = 0.866\ \mathrm{m}.
   $$
   Notice that a single equal-precision loop closure cuts end-node variance fourfold (standard deviation halved!). The posterior MAP pose at node $3$ is
   $$
   \hat{x}_3 = \frac{(1/3)(3.00) + (1.00)(2.60)}{4/3} = \frac{1.00 + 2.60}{4/3} = \frac{3.60}{4/3} = 2.700\ \mathrm{m}.
   $$

3. **Smooth residual distribution across intermediate nodes:**
   The total correction $\Delta_3 = 2.700 - 3.000 = -0.300\ \mathrm{m}$ splits equally as $-0.100\ \mathrm{m}$ per odometry edge, yielding updated poses $\hat{x}_1 = 0.900\ \mathrm{m}$, $\hat{x}_2 = 1.800\ \mathrm{m}$, and $\hat{x}_3 = 2.700\ \mathrm{m}$. Check equilibrium at node $3$: chain force $1.0(2.70 - 1.80 - 1.00) = -0.10$ balances loop force $1.0(2.70 - 2.60) = +0.10$ identically!

4. **Huber robust down-weighting check:**
   Suppose an erroneous loop-closure candidate shows residual $|r| = 8.00\ \mathrm{m}$ against a Huber threshold $\delta = 1.00\ \mathrm{m}$. Its IRLS weight drops to $w_{\mathrm{H}} = 1.00 / 8.00 = 0.125$, reducing its effective information eightfold relative to quadratic least squares.

## Regimes and model breakdown

Even with Huber kernels, pose-graph SLAM remains vulnerable to **non-convex local minima** when large heading drift ($\gg 30^\circ$) causes Gauss-Newton linearization around the odometry initial guess to converge into a folded map—requiring Levenberg-Marquardt damping or chordal rotation initialization. Furthermore, **perceptual aliasing** (multiple consecutive false loop closures across symmetric lab rooms) can overwhelm Huber weights (which still grow linearly as $|r| \to \infty$), motivating non-convex redescending kernels (Cauchy, Geman-McClure, or graduated non-convexity) plus geometric consistency verification. Finally, unmodeled **dynamic obstacles** (rolling lab carts or moved reagent trays) corrupt visual loop descriptors unless segmented out. All SLAM formulations here are synthetic teaching models without operational deployment or safety approval.
