# Resampling and rank-based methods: permutation tests, the bootstrap and the Mann–Whitney test

The usual $t$-test and $t$-interval rest on a parametric model of how an estimate varies: a normal distribution, or a large enough sample for averages to behave approximately normally. When samples are small, data are skewed, or the statistic is unusual, that parametric model may be a poor description. Resampling methods replace the closed-form sampling distribution with direct computation. A **permutation test** asks how often a difference as large as the observed one arises when group labels are shuffled; the **bootstrap** asks how much an estimate varies when the sample itself is resampled with replacement. Rank-based tests, such as the Mann–Whitney test, analyze the ordering of observations rather than their raw magnitudes. These methods require fewer distributional assumptions, but they do not relax design assumptions: independence of units and valid randomization still matter. This lesson works through each method by hand on a very small synthetic experiment so that every step can be counted.

## Learning objectives

By the end of this lesson, you should be able to:

1. Carry out an exact permutation test for a difference in means and compute its $p$-value by counting arrangements.
2. Explain the logic of the bootstrap and compute simple properties of bootstrap resamples.
3. Compute rank sums and a Mann–Whitney statistic, and choose among $t$-test, permutation and rank-based analyses for a given design.

## An exact permutation test

**Synthetic experiment:** $n_1 = n_2 = 4$ independent animals per group. Control: $12, 15, 14, 16$ ($\bar{x}_{\text{ctrl}} = 14.25$). Treated: $18, 20, 17, 21$ ($\bar{x}_{\text{treat}} = 19.00$). The observed difference in means is $\Delta_{\text{obs}} = 19.00 - 14.25 = \mathbf{4.75}$.

Under the sharp null hypothesis that the treatment has zero effect on every unit, the $N = 8$ responses are fixed and the allocation of $4$ units to treatment is drawn uniformly from all $\binom{8}{4}$ equally likely splits. Computing the difference in means $\Delta_\pi$ for every allocation $\pi \in \Pi$ defines the exact two-sided permutation $p$-value:

$$
\begin{aligned}
|\Pi| &= \binom{8}{4} = \frac{8!}{4!\,4!} = 70, \\
p_{\text{exact}} &= \frac{1}{|\Pi|}\sum_{\pi \in \Pi} \mathbb{I}\!\left(|\Delta_\pi| \ge |\Delta_{\text{obs}}|\right) = \frac{2}{70} = \frac{1}{35} \approx 0.0286.
\end{aligned}
$$

Here the observed allocation places the four smallest values $\{12, 14, 15, 16\}$ in control and the four largest $\{17, 18, 20, 21\}$ in treated—the single most extreme split in the positive direction ($\Delta = +4.75$). Only its mirror image ($\Delta = -4.75$) matches that magnitude, so $2$ of $70$ allocations satisfy $|\Delta_\pi| \ge 4.75$. This $p$-value relies only on random assignment (exchangeability under $H_0$), so it is exact for any underlying distribution of values. Notice also that $2/70 \approx 0.029$ is the *smallest possible* two-sided $p$-value with $4$ units per group, illustrating why tiny experiments cannot attain very small $p$-values regardless of effect size.

For larger samples $\binom{n_1 + n_2}{n_1}$ becomes huge, so software draws $B$ random permutations (for example $B = 10{,}000$) and estimates the $p$-value with Monte Carlo standard error:

$$
\hat{p}_{\text{MC}} = \frac{1 + \sum_{b=1}^{B} \mathbb{I}\!\left(|\Delta_b| \ge |\Delta_{\text{obs}}|\right)}{B + 1}, \qquad \operatorname{SE}_{\text{MC}}(\hat{p}) \approx \sqrt{\frac{p(1 - p)}{B}}.
$$

## The bootstrap

To estimate how much a statistic $\hat{\theta} = T(x_1, \dots, x_n)$ varies across repeated samples, the nonparametric **bootstrap** treats the empirical distribution $\hat{F}_n$ as a stand-in for the population and draws $B$ independent resamples $x^{*(b)} = (x_1^{*(b)}, \dots, x_n^{*(b)})$ of size $n$ *with replacement* from the original sample. Computing $\hat{\theta}^{*(b)} = T(x^{*(b)})$ for $b = 1, \dots, B$ yields the bootstrap standard error and percentile interval:

$$
\bar{\theta}^* = \frac{1}{B}\sum_{b=1}^{B} \hat{\theta}^{*(b)}, \qquad \widehat{\operatorname{SE}}_{\text{boot}} = \sqrt{\frac{1}{B - 1}\sum_{b=1}^{B}\left(\hat{\theta}^{*(b)} - \bar{\theta}^*\right)^2}.
$$

Basic combinatorial properties of sampling with replacement can be computed exactly. An ordered resample of size $n$ has $n^n$ equally likely outcomes (for $n = 4$, $4^4 = 256$). Any fixed observation $x_i$ is missed on one draw with probability $1 - 1/n$, so the probability that $x_i$ appears at least once in a resample of size $n$ is

$$
\begin{aligned}
P(x_i \in x^*) &= 1 - \left(1 - \frac{1}{n}\right)^n, \\
n = 4 &: \quad 1 - \left(\frac{3}{4}\right)^4 = \frac{175}{256} \approx 0.684, \\
n = 10 &: \quad 1 - (0.9)^{10} \approx 0.651, \\
\lim_{n \to \infty} \left[1 - \left(1 - \frac{1}{n}\right)^n\right] &= 1 - e^{-1} \approx 0.632.
\end{aligned}
$$

Thus roughly $e^{-1} \approx 36.8\%$ of the original sample is omitted from any single large-$n$ bootstrap resample.

The bootstrap requires the observed sample to approximate the population distribution reasonably well; it performs poorly for very small $n$, for boundary statistics such as the sample maximum $\max_i X_i$, and for dependent or clustered data if individual subsamples are resampled naively. As with every other method, the units resampled must be the independent units.

## Rank-based tests

The **Mann–Whitney (Wilcoxon rank-sum)** test replaces the $N = n_1 + n_2$ pooled values by their ranks $1, \dots, N$. In our synthetic experiment, the control values $\{12, 14, 15, 16\}$ receive ranks $1, 2, 3, 4$ and the treated values $\{17, 18, 20, 21\}$ receive ranks $5, 6, 7, 8$. The rank sums $R_{\text{ctrl}}, R_{\text{treat}}$ and the pairwise Mann–Whitney $U$ statistic satisfy

$$
\begin{aligned}
R_{\text{ctrl}} &= 1 + 2 + 3 + 4 = 10, \qquad R_{\text{treat}} = 5 + 6 + 7 + 8 = 26, \\
U_{\text{ctrl}} &= \sum_{i=1}^{n_1}\sum_{j=1}^{n_2} \mathbb{I}(X_i > Y_j) = R_{\text{ctrl}} - \frac{n_1(n_1 + 1)}{2} = 10 - \frac{4 \times 5}{2} = 0.
\end{aligned}
$$

Because $U_{\text{ctrl}} = 0$ is the smallest possible count of control-exceeds-treated pairs (and its mirror image $U_{\text{ctrl}} = 16$ is the largest), its exact two-sided $p$-value is again $2/70 \approx 0.0286$: with no ties, the Mann–Whitney test is literally a permutation test on the ranks. Ranks make the test insensitive to outliers and monotone transformations, at the cost of ignoring effect magnitude; always report an interpretable effect estimate alongside the test (such as the difference in medians or Hodges–Lehmann shift with a bootstrap or rank-based interval).

## Choosing a method

- **Roughly symmetric data with moderate $n$:** a Welch $t$-test and $t$-interval are usually adequate.
- **Small $n$, skewed data, or heavy tails:** an exact permutation test or rank test is safer for testing; a bootstrap or a monotone transformation (such as logarithms) can help construct intervals.
- **Complicated statistics** (a ratio, median, or quantile difference): the bootstrap is often the most practical route to a standard error.
- **Dependent or nested data:** none of these methods is valid until the unit of permutation or resampling matches the independent experimental unit.

## Common mistakes

- Permuting or bootstrapping technical readings instead of independent units, which destroys the clustering structure.
- Reading an exact permutation $p$-value as free of assumptions, when it still requires random assignment or exchangeability under $H_0$.
- Believing that a rank test cannot lose power or hit a discrete $p$-value floor at small sample size.
- Resampling without replacement and calling it a bootstrap.
- Expecting a bootstrap interval to fix a biased or non-representative sample.
- Reporting only a $p$-value from a rank test without an effect estimate.

## Worked example

**Problem.** A second synthetic experiment has control values $11, 14, 13, 18$ and treated values $15, 17, 16, 19$, with $n_1 = n_2 = 4$ independent animals per group. Find the observed difference in means, the exact two-sided permutation $p$-value, and the rank sum of the treated group.

$$
\begin{aligned}
\bar{x}_{\text{ctrl}} &= \frac{11 + 14 + 13 + 18}{4} = 14.00, \qquad \bar{x}_{\text{treat}} = \frac{15 + 17 + 16 + 19}{4} = 16.75, \\
\Delta_{\text{obs}} &= 16.75 - 14.00 = 2.75, \qquad p_{\text{exact}} = \frac{14}{\binom{8}{4}} = \frac{14}{70} = 0.20, \\
R_{\text{treat}} &= 4 + 5 + 6 + 8 = 23, \qquad R_{\text{ctrl}} = 1 + 2 + 3 + 7 = 13.
\end{aligned}
$$

**Step 1: difference.** $16.75 - 14.00 = 2.75$.

**Step 2: permutations.** Among the $\binom{8}{4} = 70$ equally likely allocations, $14$ give $|\Delta_\pi| \ge 2.75$, so the exact two-sided $p$-value is $14/70 = 0.20$.

**Step 3: ranks.** Sorting all eight values ($11, 13, 14, 15, 16, 17, 18, 19$) assigns the treated values ranks $4, 5, 6, 8$, giving treated rank sum $R_{\text{treat}} = 23$ (and control rank sum $R_{\text{ctrl}} = 13$).

**Step 4: reading the result.** The observed difference is not unusual under random assignment ($p = 0.20$); with only four independent animals per group, only a near-complete separation can produce a small $p$-value.

## Limits of this lesson

All values are synthetic and the samples are deliberately tiny so that every arrangement can be enumerated by hand. Exact counting is feasible only for small samples; larger analyses sample random permutations or use software. Permutation and rank tests probe differences in distribution rather than exclusively shifts in means unless a shift model is additionally assumed, and the bootstrap has several variants (percentile, basic, studentized, BCa) with different small-sample properties.
