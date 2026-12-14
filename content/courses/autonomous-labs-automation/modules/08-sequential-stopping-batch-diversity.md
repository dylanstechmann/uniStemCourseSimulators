# Closed-Loop Experimental Design II: Stopping Rules, Batch Diversity & Model-Mismatch Safeguards

Computing an acquisition score at one point is only half of closed-loop automation. Real liquid handlers dispense 24 to 96 conditions per plate in parallel batches rather than one point per hour, campaigns must terminate automatically when further marginal improvement no longer justifies reagent cost, and surrogate hyperparameters must be protected against silent model mismatch.

## 1. Economic & Posterior-Regret Stopping Criteria

Running an autonomous campaign indefinitely wastes plates once the response plateau is resolved. Quantitative stopping rules compare acquisition upside against marginal per-experiment cost $c_{\text{step}}$ or posterior uncertainty bounds:

1. **Expected-Improvement Ceiling:** Terminate when $\max_{\mathbf{x} \in \mathcal{X}} \text{EI}(\mathbf{x}) < \epsilon_{\text{stop}}$ (for example, when maximum predicted gain drops below $c_{\text{step}}$ or below $1\sigma_{\text{assay}}$ noise floor).
2. **Posterior-Uncertainty Simple-Regret Bound:** With confidence level $1 - \delta$ under GP regularity, the gap between the true optimum $f(\mathbf{x}^*)$ and the best queried point $f(\mathbf{x}^+)$ is bounded by the maximum remaining upper-to-lower confidence difference over plausible candidates:
   $$\text{Regret}_{\text{bound}} = \max_{\mathbf{x} \in \mathcal{X}} \big(\mu_*(\mathbf{x}) + \beta^{1/2}\sigma_*(\mathbf{x})\big) - \max_{i \le t} \big(\mu_*(\mathbf{x}_i) - \beta^{1/2}\sigma_*(\mathbf{x}_i)\big)$$
3. **Consecutive Non-Improvement Patience:** Stop after $P$ consecutive batches fail to improve $y_{\text{best}}$ by at least $\Delta y_{\min}$ **and** $\max \sigma_*(\mathbf{x})$ inside the top-decile region falls below target precision. Stopping solely on consecutive non-improvement without checking $\sigma_*$ risks premature halt during an exploration phase.

## 2. Parallel Batch Diversity: Kriging Believer & Local Penalization

If a greedy optimizer picks the top $B$ points of $\alpha(x)$ simultaneously for a $B$-well batch, all $B$ points cluster tightly around the single peak of $\alpha(x)$, collapsing batch diversity. Two lightweight algorithms resolve clustering:

- **Kriging Believer (KB):** Select $x^{(1)} = \arg\max \alpha(x)$, temporarily hallucinate a pseudo-observation $y^{(1)} = \mu_*(x^{(1)})$, update the GP covariance inverse $C^{-1}$ (which shrinks $\sigma_*(x)$ near $x^{(1)}$ even though $\mu_*$ stays unchanged), and re-maximize $\alpha(x)$ for $x^{(2)}, \dots, x^{(B)}$. Because GP posterior variance depends only on input locations $X$, KB repels subsequent batch points away from already-queued wells by radius $\sim \ell$.
- **Local Penalization:** Multiply the acquisition score by a repulsive Lipschitz/kernel barrier around each already selected batch member $x^{(j)}$:
  $$\alpha_{\text{batch}}(x) = \alpha(x) \prod_{j=1}^{b-1} \left(1 - \exp\!\left(-\frac{(x - x^{(j)})^2}{2 r_{\text{pen}}^2}\right)\right)$$
  where $r_{\text{pen}}$ sets the spatial exclusion scale.

## 3. Model-Mismatch Safeguards: Lengthscale Collapse & Noise Misspecification

Maximum-likelihood GP fitting can fail silently in two ways on small automated datasets ($n < 15$):
- **Lengthscale collapse ($\ell \to 0$):** The surrogate treats every data point as isolated, making $\mu_*(x) \to 0$ and $\sigma_*(x) \to \sigma_f$ everywhere away from training points, turning BO into unguided uniform sampling.
- **Noise-floor underestimation ($\sigma_n \ll \sigma_{\text{true}}$):** Treating noisy plate-reader replicates as exact forces wild spline oscillation and causes $\text{EI}$ to repeatedly re-query near noisy outliers.

Safeguards include enforcing bounded log-uniform hyperparameter priors ($\ell_{\min} \le \ell \le \ell_{\max}$, $\sigma_n \ge \sigma_{\text{metrology}}$ fixed from control replicates), checking leave-one-out standardized residuals $z_i = (y_i - \mu_{-i}) / \sigma_{-i}$ (expecting $\approx 95\%$ within $[-2, +2]$), and reserving $10\text{–}20\%$ of each batch for space-filling Latin Hypercube / Sobol anchors.

## 4. Worked Numerical Example: Local Penalization & Stopping Budget

Suppose an optimizer with current $\text{EI}(x)$ values evaluates a 2-well batch using local penalization with $r_{\text{pen}} = 0.50$. Candidate $x_A = 1.00$ has $\text{EI}(x_A) = 0.240$ and is selected first ($x^{(1)} = 1.00$). Two remaining candidates are $x_B = 1.20$ with $\text{EI}(x_B) = 0.230$ and $x_C = 2.00$ with $\text{EI}(x_C) = 0.160$.

1. **Penalty factor at $x_B = 1.20$** ($|x_B - x^{(1)}| = 0.20$):
   $$1 - \exp\!\left(-\frac{0.20^2}{2(0.50)^2}\right) = 1 - \exp(-0.080) = 1 - 0.92312 = 0.07688$$
   $$\alpha_{\text{batch}}(x_B) = 0.230 \times 0.07688 = 0.01768$$
2. **Penalty factor at $x_C = 2.00$** ($|x_C - x^{(1)}| = 1.00$):
   $$1 - \exp\!\left(-\frac{1.00^2}{2(0.50)^2}\right) = 1 - \exp(-2.00) = 1 - 0.13534 = 0.86466$$
   $$\alpha_{\text{batch}}(x_C) = 0.160 \times 0.86466 = 0.13835$$

Even though $x_B$ had higher raw EI, local penalization selects $x_C$ ($0.1384 > 0.0177$), preventing redundant duplicate allocation in one batch. Separately, if $c_{\text{step}} = 0.050$ and the post-batch maximum $\text{EI}$ drops to $0.038 < c_{\text{step}}$, the economic stopping criterion triggers.

## 5. Model Boundaries

Local penalization heuristics do not guarantee global optimality on multimodal non-smooth objectives; they rely on calibrated $\sigma_{\text{metrology}}$ noise bounds from control plates.
