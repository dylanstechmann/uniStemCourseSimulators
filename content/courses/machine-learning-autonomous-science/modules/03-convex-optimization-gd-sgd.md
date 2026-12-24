# Convex Optimization, Gradient Descent Conditioning & SGD Variance

## Learning aims

Closed-form normal equations do not scale to nonlinear neural networks, non-quadratic losses such as logistic cross-entropy, or datasets with millions of measurements. Numerical optimization via gradient descent (GD) and stochastic gradient descent (SGD) powers virtually all modern machine learning. This module establishes convexity, $L$-smoothness, $\mu$-strong convexity, exact step-size stability bounds ($\eta < 2/L$), linear convergence rates governed by the condition number $\kappa = L/\mu$, and the variance floor of constant-step-size SGD.

## Convexity, smoothness, and strong convexity

A differentiable function $f: \mathbb{R}^p \to \mathbb{R}$ is **convex** if it lies everywhere above its first-order tangent hyperplane:

$$f(\mathbf{v}) \ge f(\mathbf{w}) + \nabla f(\mathbf{w})^\top (\mathbf{v} - \mathbf{w}) \qquad \forall\, \mathbf{w}, \mathbf{v} \in \mathbb{R}^p.$$

For twice-differentiable objectives, convexity is equivalent to a positive semidefinite Hessian $\nabla^2 f(\mathbf{w}) \succeq \mathbf{0}$ everywhere, guaranteeing that every stationary point ($\nabla f(\mathbf{w}^*) = \mathbf{0}$) is a global minimizer. Convergence speed depends on two spectral bounds on curvature:

1. **$L$-smoothness (upper curvature bound):** $\|\nabla f(\mathbf{v}) - \nabla f(\mathbf{w})\|_2 \le L\|\mathbf{v} - \mathbf{w}\|_2$, which for twice-differentiable $f$ means $\nabla^2 f(\mathbf{w}) \preceq L\mathbf{I}_p$ and guarantees the quadratic upper bound

$$f(\mathbf{v}) \le f(\mathbf{w}) + \nabla f(\mathbf{w})^\top(\mathbf{v} - \mathbf{w}) + \frac{L}{2}\|\mathbf{v} - \mathbf{w}\|_2^2.$$

2. **$\mu$-strong convexity (lower curvature bound):** $\nabla^2 f(\mathbf{w}) \succeq \mu \mathbf{I}_p$ with $\mu > 0$, ensuring a unique global minimizer $\mathbf{w}^*$ and the quadratic growth lower bound $f(\mathbf{v}) \ge f(\mathbf{w}) + \nabla f(\mathbf{w})^\top(\mathbf{v} - \mathbf{w}) + \frac{\mu}{2}\|\mathbf{v} - \mathbf{w}\|_2^2$.

The ratio $\kappa = L / \mu \ge 1$ is the **condition number** of the optimization landscape. For ridge-regularized linear least squares $f(\mathbf{w}) = \frac{1}{2n}\|\mathbf{X}\mathbf{w} - \mathbf{y}\|_2^2 + \frac{\lambda}{2}\|\mathbf{w}\|_2^2$, the Hessian is $\mathbf{H} = \frac{1}{n}\mathbf{X}^\top \mathbf{X} + \lambda \mathbf{I}_p$, so $L = \lambda_{\max}(\mathbf{H})$ and $\mu = \lambda_{\min}(\mathbf{H})$. Notice how $\ell_2$ regularization simultaneously improves generalization and shrinks $\kappa$ by lifting $\mu$ away from zero!

## Derivation: exact GD stability ($\eta < 2/L$), contraction rate, and SGD noise floor

Consider full-batch gradient descent with fixed learning rate $\eta > 0$: $\mathbf{w}_{t+1} = \mathbf{w}_t - \eta \nabla f(\mathbf{w}_t)$. First apply the $L$-smoothness upper bound to one step:

$$\begin{aligned}
f(\mathbf{w}_{t+1}) &\le f(\mathbf{w}_t) - \eta \|\nabla f(\mathbf{w}_t)\|_2^2 + \frac{L\eta^2}{2}\|\nabla f(\mathbf{w}_t)\|_2^2 \\
&= f(\mathbf{w}_t) - \eta\!\left(1 - \frac{L\eta}{2}\right)\|\nabla f(\mathbf{w}_t)\|_2^2.
\end{aligned}$$

Strict monotonic descent for every non-stationary point requires $1 - L\eta/2 > 0$, i.e.,

$$0 < \eta < \frac{2}{L},$$

with the single-step quadratic upper-bound reduction maximized at $\eta = 1/L$, giving $f(\mathbf{w}_{t+1}) \le f(\mathbf{w}_t) - \frac{1}{2L}\|\nabla f(\mathbf{w}_t)\|_2^2$.

For a strictly convex quadratic $f(\mathbf{w}) = \frac{1}{2}(\mathbf{w} - \mathbf{w}^*)^\top \mathbf{H}(\mathbf{w} - \mathbf{w}^*)$ with eigenvalues $\mu = \lambda_p \le \dots \le \lambda_1 = L$, the error vector $\mathbf{e}_t = \mathbf{w}_t - \mathbf{w}^*$ evolves along each eigenvector $\mathbf{q}_j$ independently as

$$e_{t+1, j} = (1 - \eta \lambda_j) e_{t, j}, \qquad \|\mathbf{e}_{t+1}\|_2 \le \rho(\eta)\|\mathbf{e}_t\|_2, \qquad \rho(\eta) = \max\!\left(|1 - \eta \mu|,\, |1 - \eta L|\right).$$

If $\eta > 2/L$, then $|1 - \eta L| > 1$ and iterates oscillate with exponentially growing amplitude along the sharpest curvature eigenvector. Balancing the two extremes $1 - \eta \mu = \eta L - 1$ gives the optimal constant step size for quadratics:

$$\eta^* = \frac{2}{L + \mu}, \qquad \rho(\eta^*) = \frac{L - \mu}{L + \mu} = \frac{\kappa - 1}{\kappa + 1}.$$

Consequently, reaching relative parameter error $\|\mathbf{e}_t\|_2 / \|\mathbf{e}_0\|_2 \le \epsilon$ requires $t \ge \frac{\ln(1/\epsilon)}{\ln((\kappa + 1)/(\kappa - 1))} \approx \frac{\kappa}{2}\ln(1/\epsilon)$ iterations at large $\kappa$. Poorly scaled scientific features (say, temperature in kelvin near 300 alongside catalyst molarity near $0.001$) produce $\kappa \sim 10^8$, crippling plain gradient descent; standardizing features or adding Nesterov momentum accelerates the iteration complexity from $O(\kappa \ln(1/\epsilon))$ to $O(\sqrt{\kappa}\ln(1/\epsilon))$.

Now consider mini-batch SGD with batch size $B$ sampled uniformly from $n$ training points: $\mathbf{g}_t = \frac{1}{B}\sum_{i \in \mathcal{B}_t} \nabla \ell_i(\mathbf{w}_t)$. Assuming unbiased gradients $\mathbb{E}[\mathbf{g}_t \mid \mathbf{w}_t] = \nabla f(\mathbf{w}_t)$ and per-example gradient variance $\mathbb{E}[\|\nabla \ell_i(\mathbf{w}_t) - \nabla f(\mathbf{w}_t)\|_2^2] \le \sigma_g^2$, sampling with replacement scales the mini-batch gradient variance inversely with batch size:

$$\operatorname{Var}(\mathbf{g}_t \mid \mathbf{w}_t) \le \frac{\sigma_g^2}{B}.$$

Taking expectations in the $L$-smoothness inequality for a $\mu$-strongly convex objective (which also satisfies the Polyak-Łojasiewicz inequality $\|\nabla f(\mathbf{w})\|_2^2 \ge 2\mu(f(\mathbf{w}) - f^*)$) with $\eta \le 1/L$ yields

$$\mathbb{E}\!\left[f(\mathbf{w}_{t+1}) - f^*\right] \le (1 - \mu \eta)\,\mathbb{E}\!\left[f(\mathbf{w}_t) - f^*\right] + \frac{L\eta^2 \sigma_g^2}{2B}.$$

Unrolling this recursion shows that constant-step-size SGD converges linearly only down to a stationary noise ball of radius $\frac{L\eta \sigma_g^2}{2\mu B} = \frac{\kappa \eta \sigma_g^2}{2B}$ around $f^*$. Eliminating that variance floor requires either decaying the learning rate ($\sum_t \eta_t = \infty$, $\sum_t \eta_t^2 < \infty$, such as $\eta_t \propto 1/t$) or increasing the batch size $B$ over training.

## Fully worked example

A synthetic spectroscopic regression objective has Hessian eigenvalues $L = 20.0$ and $\mu = 2.0$. Compute the condition number, maximum stable step size, optimal quadratic step size, optimal contraction factor $\rho(\eta^*)$, the number of steps needed to shrink the worst-case parameter error by a factor of $100$, and the single-step SGD variance term $\frac{L\eta^2\sigma_g^2}{2B}$ when $\eta = 0.05$, $\sigma_g^2 = 16.0$, and $B = 32$.

1. **Condition number:** $\kappa = L / \mu = 20.0 / 2.0 = 10.0$.
2. **Stability ceiling:** $\eta_{\max} = 2 / L = 2 / 20.0 = 0.100$. Choosing $\eta = 0.11$ yields $1 - 0.11(20) = -1.20$, diverging in oscillation!
3. **Optimal quadratic step size and contraction factor:**

$$\eta^* = \frac{2}{20.0 + 2.0} = \frac{2}{22.0} = 0.09091, \qquad \rho(\eta^*) = \frac{10.0 - 1}{10.0 + 1} = \frac{9}{11} = 0.8182.$$

4. **Iterations for $100\times$ error reduction:** solving $(9/11)^t \le 0.01$ gives $t \ge \frac{\ln(100)}{\ln(11/9)} = \frac{4.6052}{0.20067} = 22.95$, so $23$ full-batch steps guarantee $\le 1\%$ remaining parameter error.
5. **SGD noise contribution:** at $\eta = 0.05 = 1/L$, $\sigma_g^2 = 16.0$, and $B = 32$, the mini-batch gradient variance is $\sigma_g^2/B = 16.0 / 32 = 0.50$, and the per-step excess-loss noise term is $\frac{20.0 \times 0.05^2 \times 16.0}{2 \times 32} = \frac{0.80}{64} = 0.0125$. The asymptotic SGD excess-risk floor is $\frac{0.0125}{\mu \eta} = \frac{0.0125}{2.0 \times 0.05} = 0.125$. Doubling batch size to $B = 64$ or halving $\eta$ to $0.025$ cuts that noise floor in half to $0.0625$.

## Regimes and model breakdown

The global bounds above assume fixed smoothness $L$ and strong convexity $\mu$ across the trajectory. Deep neural networks are non-convex with saddle points, locally varying curvature, and layer-scale disparities where one global step size cannot fit every layer simultaneously; adaptive optimizers (Adam, RMSProp) and cosine/step learning-rate schedules address local curvature changes, though adaptive methods can converge to different generalizing solutions than momentum SGD. Moreover, if $L$ is underestimated on an unnormalized scientific dataset, gradient descent can diverge within a few steps even on a strictly convex quadratic. All numerical parameters here are synthetic teaching models and do not prescribe production optimizer configurations for real autonomous hardware.
