# Power and sample size: what an experiment can detect, and what a non-significant result means

A statistical test answers a narrow question—“are these data unlikely under no effect?”—and whether it can answer “yes” when a real effect exists depends on how much information the experiment holds. That property is the **power** of the test: the probability of obtaining a statistically significant result when a specified true effect $\delta$ exists. Power is chosen at the design stage by selecting the sample size and variance-reduction strategy, and it explains why small experiments produce results that are both frequently inconclusive and, when they happen to cross significance, frequently exaggerated. This lesson computes power and sample size for a two-group comparison, shows how they depend on effect size and noise, and draws out two consequences for reading scientific literature: a non-significant result from a small study means little, and a significant one from a small study overstates the effect.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the signal-to-noise ratio, the approximate power and the sample size per group for a two-group comparison.
2. Show how the required sample size scales with the effect size and the variability.
3. Evaluate a small study's results, including the smallest significant difference and the exaggeration of significant estimates, and state what a non-significant result does and does not show.

## Power and the noise in the estimate

For two independent groups of size $n$ with common standard deviation $\sigma$, the standard error of the difference in sample means is $\operatorname{SE} = \sigma\sqrt{2/n}$. If the true mean difference is $\delta > 0$, the standardized test statistic $Z = \hat{\Delta}/\operatorname{SE}$ has mean $\delta/\operatorname{SE}$—the **signal-to-noise ratio** (noncentrality parameter)—and variance $1$ under the normal approximation. For a two-sided test at level $\alpha$ with critical value $z_{1-\alpha/2}$ (ignoring the negligible opposite-tail rejection probability), the approximate power is

$$
\operatorname{SE} = \sigma\sqrt{\frac{2}{n}}, \qquad \operatorname{Power}(\delta) = P\!\left(|Z| > z_{1-\alpha/2} \;\middle|\; \Delta = \delta\right) \approx \Phi\!\left(\frac{\delta}{\operatorname{SE}} - z_{1-\alpha/2}\right),
$$

where $\Phi$ is the standard normal cumulative distribution function.

**Synthetic planning values:** $\sigma = 2.2$, $\delta = 2.8$, and $n = 6$ per group at two-sided $\alpha = 0.05$ ($z_{0.975} = 1.96$):

$$
\begin{aligned}
\operatorname{SE} &= 2.2\sqrt{\frac{2}{6}} \approx 1.270, \qquad \frac{\delta}{\operatorname{SE}} = \frac{2.8}{1.270} \approx 2.204, \\
\operatorname{Power}_{\text{normal}} &\approx \Phi(2.204 - 1.96) = \Phi(0.244) \approx 0.60.
\end{aligned}
$$

The exact calculation using the noncentral $t$ distribution on $\nu = 2n - 2 = 10$ degrees of freedom (critical value $t^*_{0.025,\,10} = 2.228$) gives $\operatorname{Power}_{\text{exact}} \approx 0.51$, somewhat lower because estimating $\sigma$ adds tail weight: the normal approximation is optimistic for small $n$. With power near one half, such an experiment misses a real difference of size $2.8$ roughly half the time.

## Sample size

Setting $\Phi(\delta/\operatorname{SE} - z_{1-\alpha/2}) = 1 - \beta$ implies $\delta/\operatorname{SE} = z_{1-\alpha/2} + z_{1-\beta}$, and solving $\operatorname{SE} = \sigma\sqrt{2/n}$ for $n$ yields the two-group normal-approximation sample-size formula:

$$
\begin{aligned}
\frac{\delta}{\sigma\sqrt{2/n}} &= z_{1-\alpha/2} + z_{1-\beta} \implies n_{\text{per group}} = \frac{2\,(z_{1-\alpha/2} + z_{1-\beta})^2\,\sigma^2}{\delta^2}, \\
n_{\text{per group}} &= \frac{2\,(1.96 + 0.8416)^2\,(2.2)^2}{(2.8)^2} \approx 9.69 \longrightarrow 10\text{ per group},
\end{aligned}
$$

using $z_{0.975} = 1.96$ for $\alpha = 0.05$ and $z_{0.80} = 0.8416$ for $80\%$ power ($\beta = 0.20$). The exact noncentral $t$ calculation requires $11$ per group. Two fundamental scaling laws follow directly from the quadratic ratio $(\sigma/\delta)^2$:

$$
n \propto \left(\frac{\sigma}{\delta}\right)^2: \qquad \delta \mapsto \frac{\delta}{2} \implies n \mapsto 4n \approx 38.8 \;\; (\ge 39\text{ per group}), \qquad \sigma \mapsto 2\sigma \implies n \mapsto 4n.
$$

Halving the target effect to $\delta = 1.4$ quadruples the required sample size to $38.8$ per group (at least $39$ by normal approximation, and slightly more under the exact $t$ distribution), and doubling $\sigma$ does the same. The smallest effect worth detecting scientifically—not an optimistic hoped-for effect—should anchor $\delta$, and $\sigma$ should come from comparable prior data rather than optimistic guesses.

Inverting the same relation for fixed $n = 6$ gives the **minimum detectable effect (MDE)** at $80\%$ power:

$$
\delta_{0.80} = (z_{1-\alpha/2} + z_{1-\beta})\,\operatorname{SE} = (1.96 + 0.8416)(1.270) \approx 3.56 \approx 1.6\,\sigma.
$$

With $6$ per group, only a very large effect ($\approx 1.6$ standard deviations) can be detected reliably.

## Two consequences of low power

**A non-significant result is inconclusive.** With exact power $0.51$ for the planning effect $\delta = 2.8$, and only $0.17$ for a true effect of $\delta = 1.4$, failing to reach $p < 0.05$ provides weak evidence against a real difference. The confidence interval, not the binary verdict, shows which effect sizes remain compatible with the data.

**A significant result from a small study overstates the effect.** With $n = 6$ per group ($\nu = 10$, $t^* = 2.228$), any statistically significant observed difference must cross the significance threshold:

$$
|\hat{\Delta}| > t^*_{0.025,\,10}\,\operatorname{SE} = 2.228 \times 1.270 \approx 2.83, \qquad \frac{|\hat{\Delta}_{\min,\text{sig}}|}{\delta_{\text{true}}} = \frac{2.83}{1.4} \approx 2.0.
$$

If the true difference is $\delta = 1.4$, then *every* statistically significant estimate from this study is at least $2.0$ times the truth. Conditioning publication or follow-up on statistical significance in underpowered studies systematically inflates reported magnitudes (the **winner's curse** or Type M error), and unbiased replications naturally find smaller effects.

## Power is not only about $n$

- **Reduce $\sigma$** through better measurement precision, matched or paired designs, blocking, or adjustment for prognostic covariates.
- **Increase the signal** $\delta$ the experiment can register, for example with a more responsive readout.
- **Use the right $n$.** The $n$ in the formula is the number of independent experimental units, as shown in the lesson on variability and pseudoreplication.
- **Pre-specify** the primary comparison, because testing many outcomes with a fixed $n$ increases $z_{1-\alpha/(2m)}$ under multiplicity control and lowers per-test power.
- **Do not compute “observed power”** by plugging $\hat{\Delta}$ back into the power formula: it is a deterministic one-to-one decreasing function of the observed $p$-value,

$$
\widehat{\operatorname{Power}}_{\text{obs}} = \Phi\!\left(|z_{\text{obs}}| - z_{1-\alpha/2}\right), \qquad |z_{\text{obs}}| = \Phi^{-1}\!\left(1 - \frac{p}{2}\right),
$$

so it carries zero information beyond the $p$-value already reported.

## Common mistakes

- Computing sample size from the effect observed in a small pilot, which is noisy and often inflated by selection.
- Treating “not significant” as “no effect.”
- Plugging technical replicate counts into $n$ instead of independent experimental units.
- Forgetting that halving the target effect quadruples $n$.
- Treating the normal-approximation sample size as exact for small samples.
- Reporting post-hoc “observed power” from the study's own observed effect.

## Worked example

**Problem.** An experiment will compare two independent groups with $\sigma = 3$ and a smallest effect of interest $\delta = 2$. How many animals per group are needed for $80\%$ power at two-sided $\alpha = 0.05$? What power would $n = 6$ per group have, and what effect would $n = 6$ per group reliably detect?

$$
\begin{aligned}
n_{\text{per group}} &= \frac{2\,(1.96 + 0.8416)^2\,(3)^2}{2^2} \approx 35.3 \longrightarrow 36\text{ per group}, \\
\operatorname{SE}_{n=6} &= 3\sqrt{\frac{2}{6}} \approx 1.73, \qquad \frac{\delta}{\operatorname{SE}_{n=6}} = \frac{2}{1.73} \approx 1.15, \\
\operatorname{Power}_{n=6} &\approx \Phi(1.15 - 1.96) = \Phi(-0.81) \approx 0.21, \\
\delta_{0.80,\;n=6} &= (1.96 + 0.8416)(1.73) \approx 4.85.
\end{aligned}
$$

**Step 1: sample size.** $n = 2(1.96 + 0.8416)^2(3^2)/2^2 \approx 35.3$, so at least $36$ animals per group.

**Step 2: power at $6$ per group.** $\operatorname{SE} = 3\sqrt{2/6} \approx 1.73$, $\delta/\operatorname{SE} \approx 1.15$, and approximate power is $\Phi(-0.81) \approx 0.21$.

**Step 3: detectable effect.** With $6$ per group, $80\%$ power requires $\delta \approx (1.96 + 0.8416)(1.73) \approx 4.85$, more than twice the effect of interest.

**Step 4: decision.** Either enroll at least $36$ per group, reduce $\sigma$ through design, or acknowledge explicitly that a $6$-per-group study can reliably answer only a question about a much larger effect.

## Limits of this lesson

All values are synthetic. The normal approximation assumes known $\sigma$ and symmetric two-sided tests; exact power for $t$-tests, and power for unequal variances, nested designs, binary outcomes, or survival endpoints, requires the corresponding exact distributions or simulation. Choosing the smallest scientifically meaningful effect $\delta$ is a substantive judgment that no formula supplies.
