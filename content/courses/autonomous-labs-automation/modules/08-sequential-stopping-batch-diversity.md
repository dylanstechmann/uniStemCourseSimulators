# Closed-Loop Experimental Design II: Stopping Rules, Batch Diversity & Model-Mismatch Safeguards

**Course:** Autonomous Laboratories, Liquid Handling & Closed-Loop Experimentation (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic engineering reading with no physical actuation, safety certification, clinical, or regulatory compliance claims.

Computing an acquisition score at one point is only half of closed-loop automation. Real liquid handlers dispense 24 to 96 conditions per plate in parallel batches rather than one point per hour, campaigns must terminate automatically when further marginal improvement no longer justifies reagent cost, and surrogate hyperparameters must be protected against silent model mismatch.

## 1. Economic & Posterior-Regret Stopping Criteria

Running an autonomous campaign indefinitely wastes plates once the response plateau is resolved. Quantitative stopping rules compare acquisition upside against marginal per-experiment cost $c_{\text{step}}$ or posterior uncertainty bounds:

1. **Expected-Improvement Ceiling:** Terminate when $\max_{\mathbf{x} \in \mathcal{X}} \text{EI}(\mathbf{x}) < \epsilon_{\text{stop}}$ (for example, when maximum predicted gain drops below $c_{\text{step}}$ or below $1\sigma_{\text{assay}}$ noise floor).
2. **Posterior-Uncertainty Simple-Regret Bound:** With confidence level $1 - \delta$ under GP regularity, the gap between the true optimum $f(\mathbf{x}^*)$ and the best queried point $f(\mathbf{x}^+)$ is bounded by the maximum remaining upper-to-lower confidence difference over plausible candidates:
   $$\text{Regret}_{\text{bound}} = \max_{\mathbf{x} \in \mathcal{X}} \big(\mu_*(\mathbf{x}) + \beta^{1/2}\sigma_*(\mathbf{x})\big) - \max_{i \le t} \big(\mu_*(\mathbf{x}_i) - \beta^{1/2}\sigma_*(\mathbf{x}_i)\big)$$
3. **Consecutive Non-Improvement Patience:** Stop after $P$ consecutive batches fail to improve $y_{\text{best}}$ by at least $\Delta y_{\min}$ **and** $\max \sigma_*(\mathbf{x})$ inside the top-decile region falls below target precision. Stopping solely on consecutive non-improvement without checking $\sigma_*$ risks premature halt during an exploration phase.

## First-Principles Derivation

### Group-Sequential Alpha-Spending and O'Brien–Fleming Stopping Boundaries

When an autonomous laboratory evaluates a screening campaign across $K$ sequential plates (interim looks at cumulative sample counts $n_1 < n_2 < \dots < n_K = N_{\max}$), testing a standardized effect statistic $Z_k$ at nominal two-sided significance $\alpha = 0.05$ ($|Z_k| > 1.96$) after every plate inflates the family-wise false-positive probability severely—reaching $\approx 0.14$ at $K = 5$ independent-increment looks and approaching $1$ as $K \to \infty$ (repeated-peeking bias).

Define the **information fraction** at look $k$ as $t_k = n_k / N_{\max} \in (0, 1]$ (more generally, $t_k = \mathcal{I}_k / \mathcal{I}_{\max}$ using Fisher information). Under independent plate increments, the partial-sum statistic $B(t_k) = \sqrt{t_k}\, Z_k$ behaves as standard Brownian motion with covariance $\operatorname{Cov}(B(t_j), B(t_k)) = \min(t_j, t_k)$, so $\operatorname{Corr}(Z_j, Z_k) = \sqrt{t_j / t_k}$ for $t_j \le t_k$.

To preserve overall Type I error strictly at $\alpha$ without fixing look times in advance, the **Lan–DeMets alpha-spending framework** allocates cumulative false-positive budget via a monotonically increasing spending function $\alpha^*(t)$ with $\alpha^*(0) = 0$ and $\alpha^*(1) = \alpha$. At look $k$, critical boundary $c_k$ is solved recursively so the incremental exit probability matches $\alpha^*(t_k) - \alpha^*(t_{k-1})$:

$$\mathbb{P}_{H_0}\!\Big(|Z_1| < c_1,\dots, |Z_{k-1}| < c_{k-1},\ |Z_k| \ge c_k\Big) = \alpha^*(t_k) - \alpha^*(t_{k-1})$$

The classical **O'Brien–Fleming (OBF)** stopping design keeps the Brownian-motion boundary constant in $B(t_k)$, which translates into an inverse-square-root $z$-boundary and its Lan–DeMets spending approximation:

$$c_{\text{OBF}}(t_k) = \frac{c_K}{\sqrt{t_k}}, \qquad \alpha_{\text{OBF}}^*(t) = 2\left(1 - \Phi\!\left(\frac{z_{\alpha/2}}{\sqrt{t}}\right)\right)$$

At an early interim look ($t_1 = 0.25$), $c_{\text{OBF}}(0.25) = 2\,c_K \approx 4.05$ (for $K = 4, \alpha = 0.05$), demanding overwhelming early evidence before halting a campaign prematurely, while spending so little early alpha ($\alpha_{\text{OBF}}^*(0.25) \approx 0.00008$) that the final-plate threshold $c_K \approx 2.02$ pays virtually zero penalty relative to a fixed-horizon test ($1.96$). By contrast, a constant-threshold **Pocock** boundary ($c_k = c_P \approx 2.36$ at $K = 4$) stops earlier on moderate hits but requires substantially larger final-plate evidence.

### Determinantal Batch-Diversity Maximization and Greedy Kriging-Believer Equivalence

Suppose a liquid handler must allocate $B$ parallel wells $X_B = \{x^{(1)}, \dots, x^{(B)}\}$ on the next plate given existing data $X$. Selecting the top $B$ local points of a single static acquisition $\alpha(x)$ collapses every well onto the same peak, wasting $B - 1$ wells on highly correlated replicates.

To quantify **batch diversity** from first principles, consider the joint GP posterior covariance matrix $\Sigma_B \in \mathbb{R}^{B \times B}$ across the $B$ proposed wells conditioned on prior observations $X$:

$$\Sigma_B = K(X_B, X_B) - K(X_B, X)\big(K(X, X) + \sigma_n^2 I_n\big)^{-1} K(X, X_B)$$

The Shannon **mutual information (information gain)** between the noisy batch readings $\mathbf{y}_B = \mathbf{f}_B + \boldsymbol{\varepsilon}_B$ ($\boldsymbol{\varepsilon}_B \sim \mathcal{N}(\mathbf{0}, \sigma_n^2 I_B)$) and the latent response surface $f$ is the log-determinant volume ratio of posterior-plus-noise covariance to noise covariance:

$$I(\mathbf{y}_B;\, f \mid X) = \frac{1}{2}\ln\det\!\left(I_B + \sigma_n^{-2}\Sigma_B\right)$$

For a two-well batch ($B = 2$) with marginal variances $\sigma_1^2, \sigma_2^2$ and off-diagonal posterior covariance $\Sigma_{12} = \rho\,\sigma_1 \sigma_2$, expanding the $2 \times 2$ determinant proves explicitly why redundant clustering destroys information:

$$\det\!\left(I_2 + \sigma_n^{-2}\Sigma_B\right) = \left(1 + \frac{\sigma_1^2}{\sigma_n^2}\right)\left(1 + \frac{\sigma_2^2}{\sigma_n^2}\right) - \rho^2 \frac{\sigma_1^2 \sigma_2^2}{\sigma_n^4}$$

Whenever two wells sit close together ($|x^{(1)} - x^{(2)}| \ll \ell$, so $\rho \to 1$), the negative $-\rho^2$ correlation penalty cancels the product term and drives incremental gain toward zero. Conversely, separating wells so $\rho \to 0$ maximizes the determinant volume—the exact geometric principle underlying **Determinantal Point Processes (DPPs)** and greedy submodular information maximization.

Applying the chain rule of determinants (Cholesky factorization of $I_B + \sigma_n^{-2}\Sigma_B$) decomposes total batch information gain into an exact sequential sum over conditional predictive variances $s_b^2 = \operatorname{Var}\big(f(x^{(b)}) \mid X \cup \{x^{(1)}, \dots, x^{(b-1)}\}\big)$:

$$I(\mathbf{y}_B;\, f \mid X) = \frac{1}{2}\sum_{b=1}^{B} \ln\!\left(1 + \frac{s_b^2}{\sigma_n^2}\right)$$

Now examine the **Kriging Believer (KB)** heuristic: after choosing $x^{(1)} = \arg\max \alpha(x)$, KB hallucinates a pseudo-observation $y^{(1)} = \mu_*(x^{(1)})$ and updates the GP covariance inverse. Because posterior mean does not shift when $y^{(1)} = \mu_*(x^{(1)})$, the only effect is the exact rank-1 Schur-complement variance contraction around $x^{(1)}$:

$$s_2^2(x) = \sigma_*^2(x) - \frac{\operatorname{Cov}(x, x^{(1)} \mid X)^2}{\sigma_*^2(x^{(1)}) + \sigma_n^2}$$

Thus greedy Kriging Believer performs the exact conditional variance update of submodular log-determinant maximization while keeping acquisition computation $O(B n^2)$, achieving a $(1 - 1/e) \approx 63.2\%$ submodular approximation guarantee on pure information gain! Where full Cholesky updates are expensive, **Local Penalization** approximates this repulsion directly by multiplying $\alpha(x)$ by a smooth spatial barrier:

$$\alpha_{\text{batch}}(x) = \alpha(x) \prod_{j=1}^{b-1} \left(1 - \exp\!\left(-\frac{(x - x^{(j)})^2}{2 r_{\text{pen}}^2}\right)\right)$$

## 2. Model-Mismatch Safeguards: Lengthscale Collapse & Noise Misspecification

Maximum-likelihood GP fits fail silently on small datasets ($n < 15$) via **lengthscale collapse** ($\ell \to 0$, turning BO into uniform sampling) or **noise-floor underestimation** ($\sigma_n \ll \sigma_{\text{true}}$, causing spline oscillation around noisy outliers). Safeguards enforce bounded priors ($\ell_{\min} \le \ell \le \ell_{\max}$, $\sigma_n \ge \sigma_{\text{metrology}}$ from controls), check leave-one-out residuals $z_i = (y_i - \mu_{-i}) / \sigma_{-i}$ ($\approx 95\%$ inside $[-2, +2]$), and reserve $10\text{–}20\%$ of each plate for space-filling Sobol / Latin Hypercube anchors.

## Quantitative Scaling & Regime Comparison

| Stopping / Batch Policy | Redundancy Suppression | Early-Stop Conservatism | Final-Look Power Penalty | Primary Automation Use Case |
| --- | --- | --- | --- | --- |
| Fixed-horizon stopping (no peeking) | N/A | None (runs all $K$ plates) | Zero ($z = 1.96$) | Pre-budgeted single-plate benchmark |
| Pocock group-sequential ($c_k = c_P$) | N/A | Moderate early stops | Higher ($c_4 \approx 2.36$) | Fast triage of clearly active hits |
| O'Brien–Fleming ($c_k = c_K / \sqrt{t_k}$) | N/A | Strict early threshold | Minimal ($c_4 \approx 2.02$) | Confirmatory multi-plate campaigns |
| Greedy Top-$B$ acquisition | None (clusters at peak) | N/A | Wastes $B - 1$ wells | Invalid for parallel multi-well plates |
| Local Penalization ($\alpha_{\text{batch}}$) | Heuristic radius $r_{\text{pen}}$ | N/A | Fast $O(B)$ update | Lightweight 24–96 well batch spacing |
| Kriging Believer / Determinantal DPP | Exact Schur $\Sigma_B$ repulsion | N/A | $(1 - 1/e)$ info bound | High-value parallel closed-loop plates |

## 3. Worked Numerical Example: Local Penalization & Stopping Budget

Suppose an optimizer with current $\text{EI}(x)$ values evaluates a 2-well batch using local penalization with $r_{\text{pen}} = 0.50$. Candidate $x_A = 1.00$ has $\text{EI}(x_A) = 0.240$ and is selected first ($x^{(1)} = 1.00$). Two remaining candidates are $x_B = 1.20$ with $\text{EI}(x_B) = 0.230$ and $x_C = 2.00$ with $\text{EI}(x_C) = 0.160$.

1. **Penalty factor at $x_B = 1.20$** ($|x_B - x^{(1)}| = 0.20$):
   $$1 - \exp\!\left(-\frac{0.20^2}{2(0.50)^2}\right) = 1 - \exp(-0.080) = 1 - 0.92312 = 0.07688$$
   $$\alpha_{\text{batch}}(x_B) = 0.230 \times 0.07688 = 0.01768$$
2. **Penalty factor at $x_C = 2.00$** ($|x_C - x^{(1)}| = 1.00$):
   $$1 - \exp\!\left(-\frac{1.00^2}{2(0.50)^2}\right) = 1 - \exp(-2.00) = 1 - 0.13534 = 0.86466$$
   $$\alpha_{\text{batch}}(x_C) = 0.160 \times 0.86466 = 0.13835$$

Even though $x_B$ had higher raw EI, local penalization selects $x_C$ ($0.1384 > 0.0177$), preventing redundant duplicate allocation in one batch. Separately, if $c_{\text{step}} = 0.050$ and the post-batch maximum $\text{EI}$ drops to $0.038 < c_{\text{step}}$, the economic stopping criterion triggers—provided $\sigma_*$ over the candidate optimum also satisfies precision tolerances.

## Model Breakdown & Hardware Confounders

Sequential stopping boundaries and batch-diversity updates face four laboratory confounders:
- **Delayed asynchronous readouts:** When Plate $t$ incubates overnight while Plate $t + 1$ is planned, pending wells must be hallucinated via Kriging Believer across *in-flight plates* rather than within one plate.
- **Evaporative edge confounding:** Mapping top-ranked candidates sequentially from Well A1 along plate perimeters correlates evaporation bias with predicted optimum rank; randomized well layouts are mandatory.
- **Multichannel tip discretization:** Unconstrained DPP batches force slow 1-channel cherry-picking, whereas constraining batches to 8-channel serial-dilution rows multiplies liquid-handling throughput $8\times$.
- **Heavy-tailed optical glitches:** One air bubble inflating a control well can trigger a false O'Brien–Fleming stop unless MAD gating filters raw channels before interim updates.

All statistical stopping boundaries and batch-acquisition models above are synthetic instructional methods only; they establish no clinical trial protocol, regulatory statistical plan, or live automation software.
