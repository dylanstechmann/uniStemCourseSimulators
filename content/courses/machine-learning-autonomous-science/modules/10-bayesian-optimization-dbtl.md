# Bayesian Optimization Acquisition Functions (UCB, Expected Improvement) for DBTL Loops

## Learning aims

When evaluating a black-box scientific objective $f(\mathbf{x})$—synthesizing a new catalyst formulation, expressing an engineered enzyme variant, or running a multi-hour crystallization ramp—costs hours of bench time and expensive reagents, brute-force grid search and random search waste most of the experimental budget. **Bayesian optimization (BO)** pairs a probabilistic surrogate (typically a Gaussian process) with an **acquisition function** $\alpha(\mathbf{x})$ that quantitatively balances **exploitation** (high predicted mean $\mu(\mathbf{x})$) against **exploration** (high epistemic uncertainty $\sigma(\mathbf{x})$) across Design-Build-Test-Learn (DBTL) cycles. This module formulates the DBTL loop, derives closed-form Probability of Improvement (PI), Expected Improvement (EI), and Upper Confidence Bound (UCB) acquisition rules, and analyzes failure modes under noisy observations and miscalibrated surrogates.

## The Design-Build-Test-Learn (DBTL) optimization loop

Consider maximizing an unknown expensive assay response $f(\mathbf{x})$ over a bounded feasible experimental space $\mathcal{X}$. At iteration $t$ with historical dataset $\mathcal{D}_t = \{(\mathbf{x}_i, y_i)\}_{i=1}^t$ and incumbent best observation $y_t^+ = \max_{1 \le i \le t} y_i$ (or, under high measurement noise, the best posterior mean $\mu_t^+ = \max_i \mu_t(\mathbf{x}_i)$):

1. **Learn:** Update the GP posterior mean $\mu_t(\mathbf{x})$ and epistemic standard deviation $\sigma_t(\mathbf{x})$ from $\mathcal{D}_t$.
2. **Design:** Choose the next candidate condition by maximizing a cheap analytical acquisition function:

$$\mathbf{x}_{t+1} = \arg\max_{\mathbf{x} \in \mathcal{X}} \alpha_t(\mathbf{x}).$$

3. **Build & Test (simulated here):** Evaluate the synthetic assay response $y_{t+1} = f(\mathbf{x}_{t+1}) + \varepsilon_{t+1}$, append $(\mathbf{x}_{t+1}, y_{t+1})$ to $\mathcal{D}_{t+1}$, and check stopping criteria (Lesson 12).

Notice why pure greedy exploitation ($\alpha(\mathbf{x}) = \mu_t(\mathbf{x})$) fails: if initial sampling misses the global peak, the surrogate stays flat near the prior mean in unexplored regions and repeatedly queries near a mediocre local maximum. Conversely, pure uncertainty sampling ($\alpha(\mathbf{x}) = \sigma_t(\mathbf{x})$) wastes assays characterizing clearly terrible corners of reagent space. Acquisition functions unify both goals mathematically.

## Derivation: UCB, Probability of Improvement, and closed-form Expected Improvement

1. **Upper Confidence Bound (GP-UCB):** Optimism in the face of uncertainty selects the upper credible envelope:

$$\alpha_{\mathrm{UCB}}(\mathbf{x}) = \mu(\mathbf{x}) + \kappa\,\sigma(\mathbf{x}), \qquad \kappa > 0.$$

Tuning $\kappa$ explicitly dials the exploration-exploitation trade-off: small $\kappa$ ($\approx 0.5$–$1.0$) favors local refinement around promising hits; larger $\kappa$ ($\approx 2.0$–$3.0$, or growing logarithmically as $\kappa_t = \sqrt{2\ln(t^{d/2+2}\pi^2 / (3\delta))}$ in theoretical no-regret schedules) forces wider search across high-variance domains. Notice that $\alpha_{\mathrm{UCB}}$ is directly interpretable in the same physical units as $y$!

2. **Probability of Improvement (PI):** Let $f(\mathbf{x}) \sim \mathcal{N}(\mu(\mathbf{x}), \sigma^2(\mathbf{x}))$ with $\sigma(\mathbf{x}) > 0$, and let $\xi \ge 0$ be an optional minimum improvement margin above the incumbent $y^+$. Define the standardized improvement score:

$$z(\mathbf{x}) = \frac{\mu(\mathbf{x}) - y^+ - \xi}{\sigma(\mathbf{x})}.$$

Then the probability that $f(\mathbf{x})$ beats $y^+ + \xi$ is simply the standard normal cumulative distribution function $\Phi$:

$$\alpha_{\mathrm{PI}}(\mathbf{x}) = \mathbb{P}\!\left(f(\mathbf{x}) > y^+ + \xi\right) = \Phi(z(\mathbf{x})) = \frac{1}{2}\!\left(1 + \operatorname{erf}\!\left(\frac{z(\mathbf{x})}{\sqrt{2}}\right)\right).$$

When $\xi = 0$, PI can be overly exploitative because a point predicted to beat $y^+$ by $0.001$ units with tiny $\sigma$ receives higher PI than a point with moderate probability of beating $y^+$ by $5.0$ units.

3. **Expected Improvement (EI):** Instead of counting *whether* improvement occurs, EI computes the expected *magnitude* of positive improvement $I(\mathbf{x}) = \max(f(\mathbf{x}) - y^+ - \xi,\, 0)$. Writing $f(\mathbf{x}) = \mu + \sigma U$ with $U \sim \mathcal{N}(0, 1)$, improvement is strictly positive whenever $U > -z$:

$$\begin{aligned}
\alpha_{\mathrm{EI}}(\mathbf{x}) &= \mathbb{E}\!\left[\max(\mu + \sigma U - y^+ - \xi,\, 0)\right] \\
&= \int_{-z}^{\infty} \left[(\mu - y^+ - \xi) + \sigma u\right] \phi(u)\, du \\
&= (\mu - y^+ - \xi)\int_{-z}^{\infty} \phi(u)\, du + \sigma \int_{-z}^{\infty} u\, \frac{1}{\sqrt{2\pi}} e^{-u^2/2}\, du.
\end{aligned}$$

By symmetry of the standard normal density $\phi(u) = \frac{1}{\sqrt{2\pi}}e^{-u^2/2}$, the first integral equals $\Phi(z)$. For the second integral, notice that $\frac{d}{du}\left(-\phi(u)\right) = u\,\phi(u)$, so

$$\int_{-z}^{\infty} u\,\phi(u)\,du = \left[-\phi(u)\right]_{-z}^{\infty} = 0 - (-\phi(-z)) = \phi(z).$$

Combining both terms yields the closed-form Expected Improvement formula (with $\alpha_{\mathrm{EI}}(\mathbf{x}) = 0$ whenever $\sigma(\mathbf{x}) = 0$):

$$\alpha_{\mathrm{EI}}(\mathbf{x}) = (\mu(\mathbf{x}) - y^+ - \xi)\,\Phi(z) + \sigma(\mathbf{x})\,\phi(z) = \sigma(\mathbf{x})\left[z\,\Phi(z) + \phi(z)\right].$$

Inspecting the partial derivatives confirms EI's balanced mechanics: $\frac{\partial \alpha_{\mathrm{EI}}}{\partial \mu} = \Phi(z) > 0$ (strictly increasing in posterior mean) and $\frac{\partial \alpha_{\mathrm{EI}}}{\partial \sigma} = \phi(z) > 0$ (strictly increasing in posterior standard deviation)! At $z = 0$ ($\mu = y^+$, zero margin $\xi = 0$), $\Phi(0) = 0.5$ and $\phi(0) = 1/\sqrt{2\pi} \approx 0.39894$, so $\alpha_{\mathrm{EI}} = 0.39894\,\sigma(\mathbf{x})$—purely driven by epistemic uncertainty.

## Fully worked example

In a synthetic catalyst-yield DBTL campaign, the current best observed yield is $y^+ = 10.0$ units ($\xi = 0$). Compare two candidate reagent conditions under a GP surrogate with $\kappa = 2.0$:
- **Candidate A (exploitation-leaning):** $\mu_A = 10.40$ units, $\sigma_A = 0.40$ units.
- **Candidate B (exploration-leaning):** $\mu_B = 9.60$ units, $\sigma_B = 1.60$ units.

Compute UCB, PI, and EI for both candidates to decide which condition each acquisition rule recommends.

1. **UCB ($\kappa = 2.0$):**
   - $\alpha_{\mathrm{UCB}}(A) = 10.40 + 2.0(0.40) = 11.20$ units.
   - $\alpha_{\mathrm{UCB}}(B) = 9.60 + 2.0(1.60) = 12.80$ units.
   UCB favors **Candidate B** by $1.60$ units because its large epistemic uncertainty opens high upside.

2. **Standardized scores and PI:**
   - $z_A = (10.40 - 10.00)/0.40 = +1.00 \implies \Phi(1.00) = 0.84134$, $\phi(1.00) = 0.24197$.
   - $z_B = (9.60 - 10.00)/1.60 = -0.25 \implies \Phi(-0.25) = 0.40129$, $\phi(-0.25) = 0.38667$.
   PI favors **Candidate A** ($84.1\%$ chance of beating $10.0$ vs. $40.1\%$ for B).

3. **Expected Improvement:**

$$\begin{aligned}
\alpha_{\mathrm{EI}}(A) &= 0.40(0.84134) + 0.40(0.24197) = 0.33654 + 0.09679 = 0.4333\ \mathrm{units}, \\
\alpha_{\mathrm{EI}}(B) &= (-0.40)(0.40129) + 1.60(0.38667) = -0.16052 + 0.61867 = 0.4582\ \mathrm{units}.
\end{aligned}$$

Look at the diagnostic contrast: even though Candidate B has a *lower* mean than the incumbent ($9.60 < 10.00$) and less than half the PI of Candidate A, its upper tail delivers slightly higher **Expected Improvement** ($0.4582$ vs. $0.4333$ units)! That quantitative separation explains why PI can get trapped refining tiny gains while EI and UCB explore promising unmeasured valleys.

## Regimes and model breakdown

Standard EI assumes nearly noiseless observations when setting $y^+ = \max_i y_i$; if measurement noise $\sigma_n$ is large, a lucky noisy outlier inflates $y^+$ artificially, crushing $z(\mathbf{x})$ and stalling EI everywhere (noisy expected improvement or plug-in $y^+ = \max_i \mu(\mathbf{x}_i)$ mitigates this trap). Acquisition optimization itself also suffers in high dimensions ($d > 15$–$20$): isotropic kernels spread probability thin on boundary corners, causing UCB and EI to query boundary vertices repeatedly unless low-dimensional physics/ARD subspaces or trust-region BO (TuRBO) are imposed. Crucially, BO is only as trustworthy as its surrogate's calibration: an overconfident surrogate underestimates $\sigma(\mathbf{x})$ and stops exploring prematurely. All DBTL examples here are purely synthetic teaching simulations and do not authorize autonomous control of physical laboratory robots, fluid handlers, or chemical synthesis hardware.
