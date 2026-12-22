# Monte Carlo estimates: what the samples estimate and what the seed preserves

**Status:** original instruction and ungraded practice with substantial AI assistance. All distributions, outputs and thresholds are invented teaching models. Work locally in your own Python environment; no learner code runs on the server. This reading extends the probability foundations into computational estimation in week 12.

## Write the estimand first

For a random input $U$ with a specified probability distribution and output $Y = g(U)$, the target $\mu = \mathbb{E}[g(U)]$ is a mathematical expectation. **Monte Carlo** replaces $\mu$ with the sample average of $N$ independent identically distributed (i.i.d.) simulated outputs $Y_i = g(U_i)$. Whenever $\sigma_Y^2 = \operatorname{Var}(Y) < \infty$, the estimator is unbiased with variance and standard error obeying the canonical **$O(N^{-1/2})$ convergence rate**:

$$
\hat{\mu}_N = \frac{1}{N}\sum_{i=1}^{N} g(U_i), \qquad \mathbb{E}[\hat{\mu}_N] = \mu, \qquad \operatorname{Var}(\hat{\mu}_N) = \frac{\sigma_Y^2}{N}, \qquad \mathrm{SE}(\hat{\mu}_N) = \frac{\sigma_Y}{\sqrt{N}} = O\!\left(N^{-1/2}\right).
$$

Because error shrinks like $N^{-1/2}$, four times as many independent samples are needed to halve the standard error ($2^2 = 4$); doubling $N$ reduces it only by $\sqrt{2}$, not $2$. Unlike grid-based quadrature whose cost explodes exponentially with dimension, this $O(N^{-1/2})$ rate is independent of dimension $d$.

A definite integral can be written directly as an expectation. If $U \sim \mathrm{Uniform}(a, b)$ has density $1/(b - a)$ on $[a, b]$, then

$$
I = \int_a^b f(x)\,dx = (b - a)\,\mathbb{E}[f(U)] \implies \hat{I}_N = \frac{b - a}{N}\sum_{i=1}^{N} f(U_i).
$$

Leaving out the interval width $(b - a)$ changes both units and numerical value. Sampling from a different distribution without importance-sampling density weights changes the target as well.

For $U \sim \mathrm{Uniform}(0, 1)$, estimate $\int_0^1 u^2\,du$. Exact integration gives $\mu = \mathbb{E}[U^2] = \frac{1}{3}$ and $\mathbb{E}[U^4] = \frac{1}{5}$, so the output variance and model standard error at $N = 4000$ are

$$
\operatorname{Var}(U^2) = \mathbb{E}[U^4] - \bigl(\mathbb{E}[U^2]\bigr)^2 = \frac{1}{5} - \frac{1}{9} = \frac{4}{45}, \qquad \mathrm{SE}_{4000} = \sqrt{\frac{4/45}{4000}} = \frac{1}{150\sqrt{2}} \approx 0.00471405.
$$

This is the standard deviation of repeated simulated estimates under the declared distribution. It is not a measurement error in a physical system.

## Estimate uncertainty from a finite run

When $\sigma_Y^2 = \operatorname{Var}(Y)$ is unknown, estimate it with the unbiased sample variance $s^2$ (denominator $N - 1$), yielding the estimated standard error and large-sample normal (Central Limit Theorem) $95\%$ confidence interval:

$$
s^2 = \frac{1}{N - 1}\sum_{i=1}^{N} (Y_i - \bar{Y})^2, \qquad \widehat{\mathrm{SE}}(\bar{Y}) = \frac{s}{\sqrt{N}}, \qquad \bar{Y} \pm 1.96\,\frac{s}{\sqrt{N}}.
$$

The $N - 1$ correction applies to the sample variance, while the mean still divides by $N$. This interval is not a guaranteed bound, and its normal approximation may be poor for small samples, rare events, strong dependence or heavy tails.

For a hand-checkable illustration, take outputs $[0, 1, 1, 2]$. Their mean is $\bar{Y} = 1$, sample variance is $s^2 = (1 + 0 + 0 + 1)/3 = \frac{2}{3}$, and estimated standard error is $\sqrt{(2/3)/4} = \sqrt{1/6} \approx 0.408248$. These four values demonstrate the arithmetic only. They do not justify a normal confidence interval merely because the formula can be evaluated.

Distinguish the scatter of individual outputs $s$ from uncertainty in their mean $s / \sqrt{N}$. Reporting the latter as the spread of possible individual outcomes understates variability. Conversely, a reproducible average does not show that the simulated input distribution represents the real population.

## Indicators estimate probabilities

To estimate an event probability $p = \mathbb{P}(g(U) > c)$, define indicators $I_i = \mathbf{1}\{g(U_i) > c\} \in \{0, 1\}$. Under $N$ independent Bernoulli draws, $\hat{p}_N = \frac{1}{N}\sum_{i=1}^N I_i$ has exact variance $\operatorname{Var}(\hat{p}_N) = \frac{p(1 - p)}{N}$. The plug-in standard error $\sqrt{\hat{p}_N(1 - \hat{p}_N)/N}$ collapses to $0$ when zero events are observed. Zero observed events do not prove $p = 0$.

For zero observed events in $N$ independent Bernoulli trials, the exact one-sided $95\%$ upper confidence bound solves $\mathbb{P}(\text{0 events} \mid p) = (1 - p)^N = 0.05$:

$$
(1 - p_{\text{upper}})^N = 0.05 \implies p_{\text{upper}} = 1 - 0.05^{1/N} \approx \frac{-\ln(0.05)}{N} \approx \frac{3}{N}.
$$

At $N = 1000$, this gives $p_{\text{upper}} = 1 - 0.05^{1/1000} \approx 0.00299125$. The "rule of three" ($3/N$) is useful here, but always name the one-sided confidence convention. If simulation draws are dependent or the event definition changes after inspection, this calculation no longer supplies that bound.

For a different run with $30$ events in $200$ independent trials, $\hat{p} = 0.15$ and the plug-in standard error is $\sqrt{0.15(0.85)/200} \approx 0.025249$. A normal approximation is an instructional calculation, not an automatic endorsement for every event-count regime. An exact or better-calibrated interval may be preferable for a reported analysis.

## Reproducibility is a contract, not a repeated result by itself

A pseudorandom generator is a deterministic algorithm with state. Recording a seed lets a compatible implementation reconstruct a stream; it does not establish randomness quality, independence, correct code or model truth. Record the generator and software version, seed or state, draw distribution, sample size, batching order and estimator. Different libraries can use different generators even when they accept the same integer seed.

Do not reset the generator to the same seed inside every replicate. That can create identical outputs and destroy the assumed independence between replicates. Give independent runs distinct documented streams, or use a justified stream-splitting mechanism. A sequence that looks irregular in a plot is not evidence that it meets a theorem's assumptions.

```python
import math
import random
import statistics


def estimate_square_mean(count, seed):
    if isinstance(count, bool) or not isinstance(count, int) or count < 2:
        raise ValueError("at least two simulated draws are required")
    generator = random.Random(seed)
    values = [generator.random() ** 2 for _ in range(count)]
    mean = statistics.fmean(values)
    standard_error = math.sqrt(statistics.variance(values) / count)
    return mean, standard_error
```

This small reference uses a private generator rather than mutating global random state. It intentionally stores the outputs to keep the arithmetic visible. A streaming implementation can reduce memory while preserving the estimator; it must implement a stable variance update and test it against the two-pass version. Reproducing this code's numeric output requires the same relevant software behavior, not only the seed label.

## Variance reduction changes the sampling design

For $f(U) = U^2$ with $U \sim \mathrm{Uniform}(0, 1)$, **antithetic variates** pair each independent draw $U$ with $1 - U$ and average them into $Z = \frac{1}{2}\,\bigl[U^2 + (1 - U)^2\bigr]$. Because $1 - U$ has the same distribution as $U$, $\mathbb{E}[Z] = \frac{1}{3}$ remains unbiased, while the paired variance benefits from negative covariance:

$$
\operatorname{Var}(Z) = \frac{1}{2}\operatorname{Var}\!\bigl(f(U)\bigr) + \frac{1}{2}\operatorname{Cov}\!\bigl(f(U),\, f(1 - U)\bigr) = \mathbb{E}[Z^2] - \bigl(\mathbb{E}[Z]\bigr)^2 = \frac{7}{60} - \frac{1}{9} = \frac{1}{180}.
$$

For $M$ independent antithetic pairs ($2M$ function evaluations), the estimator variance is $\frac{1}{180M}$ (standard error $\sqrt{1/(180M)}$). Comparing at the exact same evaluation budget ($2M$ calls), ordinary Monte Carlo has variance $\frac{4/45}{2M} = \frac{2}{45M} = \frac{8}{180M}$, so antithetic sampling achieves an $8$-fold variance reduction (a $\sqrt{8} \approx 2.83$-fold reduction in standard error) for this monotone integrand. The improvement follows from $\operatorname{Cov}(f(U), f(1 - U)) < 0$ and is not universal: a function symmetric about $u = \frac{1}{2}$ can receive no benefit or even worse variance. The $M$ pairs are the independent sampling units; the two outputs within a pair are correlated and must not be treated as $2M$ independent observations when computing a standard error.

A control variate or importance sampler likewise requires an estimator derivation and a variance/cost comparison. A biased shortcut can look precise. Validate against an analytically solvable problem before using a method where truth is unavailable.

## Separate three sources of uncertainty

Sampling error comes from a finite number of simulated draws $N$. Numerical approximation error comes from replacing exact $g$ by a discretized solver $g_h$ (such as an ODE grid of step $h$) inside each draw. Model uncertainty comes from assumptions about input distributions, parameters and structure. For the discretized estimator $\hat{\mu}_{N,h} = \frac{1}{N}\sum_{i=1}^N g_h(U_i)$, the mean squared error decomposes into squared discretization bias plus Monte Carlo sampling variance:

$$
\operatorname{MSE}(\hat{\mu}_{N,h}) = \mathbb{E}\!\left[(\hat{\mu}_{N,h} - \mu)^2\right] = \underbrace{\bigl(\mathbb{E}[g_h(U)] - \mathbb{E}[g(U)]\bigr)^2}_{\text{inner numerical bias}^2} + \underbrace{\frac{\operatorname{Var}(g_h(U))}{N}}_{\text{sampling variance}}.
$$

Increasing $N$ shrinks only the second term and can expose — rather than remove — inner bias from the first term. It does not validate the third (model structure).

If $g$ is approximated on a time grid, run both a grid-refinement comparison and a sample-size comparison. Prefer matched random inputs (common random numbers) when comparing two numerical solvers so input variability does not obscure their difference, but account for that dependence when analyzing the paired comparison. Record whether the same random draws were intentionally reused.

## Rehearsal and reporting

Use outputs $[1, 2, 3, 4, 5]$ for an arithmetic rehearsal: calculate the sample mean, unbiased sample variance and estimated standard error. Separately estimate the model standard error for $f(U) = U^2$ with $N = 10{,}000$ independent draws. Decide how many draws would reduce that standard error by a factor of $3$. For zero events among $N = 500$ draws, calculate the stated exact one-sided $95\%$ upper bound rather than reporting impossibility.

A report should identify the target expectation or event, its units, sampling distribution, draw count, generator provenance, estimator, uncertainty convention and known-answer checks. Show a convergence comparison without selecting the seed that gives the prettiest answer. A discrepancy with a known integral should trigger diagnosis of sampling, implementation and approximation error; changing the reference truth to match the run is not validation.

## Scope and provenance

[MIT OCW 2.086 Fall 2014 calendar](https://ocw.mit.edu/courses/2-086-numerical-computation-for-mechanical-engineers-fall-2014/pages/calendar/) places probability, estimation and Monte Carlo in its second unit. This original local lesson covers independent sampling, simple estimators and one variance-reduction calculation; MCMC, rare-event algorithms and general stochastic differential equations remain beyond it. All examples and code are original, CC BY 4.0, developed with AI assistance. No comparator assessment or text was imported. Tests are agent-run consistency checks; qualified review and measured workload remain open.
