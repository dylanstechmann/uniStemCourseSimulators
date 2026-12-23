# Effect sizes, confidence intervals and regression to the mean: reading a result for what it can support

A $p$-value answers a narrow question: how surprising would data like these be if there were no effect? It does not say how large the effect is, how precisely it is estimated, or whether an apparent change after an intervention is real. This lesson builds the tools that answer those questions with synthetic data: the difference in means with its confidence interval, a standardized effect size, the dependence of precision on sample size, and regression to the mean, the statistical artifact that makes extreme measurements look like they improved.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute a difference in means, its standard error and a $95\%$ confidence interval, and interpret the interval.
2. Calculate a standardized effect size and explain how sample size changes precision but not the effect.
3. Predict the expected remeasurement of an extreme value under regression to the mean and evaluate study designs that guard against it.

## Difference in means and its confidence interval

**Synthetic two-group study:** treated mean $\bar{x}_1 = 12.0$, control mean $\bar{x}_2 = 10.5$, common sample standard deviation $s = 3.0$ in each group, and $n = 20$ independent units per group. The observed difference in means is $\hat{\Delta} = \bar{x}_1 - \bar{x}_2 = 1.5$. For two independent groups of equal size $n$ and equal standard deviation $s$, the standard error and $95\%$ $t$ confidence interval on $\nu = 2n - 2 = 38$ degrees of freedom (with two-sided critical value $t^*_{0.025,\,38} \approx 2.024$) are

$$
\begin{aligned}
\hat{\Delta} &= \bar{x}_1 - \bar{x}_2 = 12.0 - 10.5 = 1.5, \\
\operatorname{SE}(\hat{\Delta}) &= \sqrt{\frac{s^2}{n} + \frac{s^2}{n}} = s\sqrt{\frac{2}{n}} = 3.0\sqrt{\frac{2}{20}} = 3.0\sqrt{0.10} \approx 0.949, \\
\operatorname{CI}_{0.95}(\Delta) &= \hat{\Delta} \pm t^*_{0.025,\,38}\,\operatorname{SE}(\hat{\Delta}) = 1.5 \pm 2.024 \times 0.949 = (-0.42,\; 3.42).
\end{aligned}
$$

The interval includes zero, so a two-sided test at $\alpha = 0.05$ would not reject “no difference.” However, the interval also includes differences as large as $3.42$. The data are compatible both with no effect and with a substantial one: the honest summary is “imprecise,” not “no effect.” A confidence interval describes the range of effect sizes reasonably compatible with the data under the model; a $95\%$ interval procedure captures the fixed true value in $95\%$ of repeated studies, which is a property of the repeated-sampling procedure, not a probability for this one realized interval.

## Standardized effect size

Cohen's $d$ expresses the raw mean difference in units of the pooled within-group standard deviation $s_p$:

$$
d = \frac{\bar{x}_1 - \bar{x}_2}{s_p} = \frac{1.5}{3.0} = 0.50.
$$

Standardized effects help compare outcomes measured on different scales, but they depend directly on the variability $s_p$ of the sampled population: the exact same raw difference of $1.5$ units produces a larger $d$ in a homogeneous sample than in a heterogeneous one. Always report the raw difference $\hat{\Delta}$ with its physical or measurement units alongside $d$.

## Sample size changes precision, not the effect

Increasing the number of independent units per group shrinks the standard error as $1/\sqrt{n}$ while leaving the underlying effect size unchanged. With four times as many independent units per group ($n = 80$, $\nu = 158$, $t^*_{0.025,\,158} \approx 1.975$):

$$
\begin{aligned}
\operatorname{SE}_{80}(\hat{\Delta}) &= 3.0\sqrt{\frac{2}{80}} = \frac{1}{2}\,\operatorname{SE}_{20}(\hat{\Delta}) \approx 0.474, \\
\operatorname{CI}_{0.95}(\Delta) &\approx 1.5 \pm 1.975 \times 0.474 \approx 1.5 \pm 0.94 \approx (0.56,\; 2.44),
\end{aligned}
$$

roughly $1.5 \pm 0.95$, which now excludes zero. The estimated effect ($1.5$ units, $d = 0.50$) did not change; only the precision changed. Conversely, a very large study can shrink $\operatorname{SE}(\hat{\Delta})$ until a trivially small effect becomes “statistically significant.” Effect size and confidence interval together tell whether a result matters scientifically; the $p$-value alone cannot.

## Regression to the mean

When a quantity is measured with error or fluctuates temporally, individuals selected because their first measurement $X_1$ is extreme will on average be less extreme when remeasured ($X_2$), even with no intervention. In a bivariate model with common population mean $\mu$, common variance $\sigma^2$, and test–retest correlation $r = \operatorname{Corr}(X_1, X_2) \in [0, 1)$, the linear conditional expectation of the second measurement given $X_1 = x_1$ is

$$
\begin{aligned}
E[X_2 \mid X_1 = x_1] &= \mu + r\,(x_1 - \mu), \\
E[X_2 - X_1 \mid X_1 = x_1] &= -(1 - r)(x_1 - \mu).
\end{aligned}
$$

With population mean $\mu = 100$, test–retest correlation $r = 0.7$, and a first reading of $x_1 = 130$:

$$
\begin{aligned}
E[X_2 \mid X_1 = 130] &= 100 + 0.7\,(130 - 100) = 100 + 21 = 121, \\
E[X_2 - X_1 \mid X_1 = 130] &= -(1 - 0.7)(30) = -9.
\end{aligned}
$$

A study that enrolls people because a marker is high ($x_1 = 130$), treats them, and remeasures will see an average “improvement” of about $9$ units from regression to the mean alone. This artifact affects studies of blood pressure, inflammatory markers, biological-age scores, and any noisy biomarker.

**Defenses:** If both treated and control groups are selected by the same rule $X_1 \in S$ and then randomized, both groups share the identical regression shift $-(1 - r)(E[X_1 \mid X_1 \in S] - \mu)$. Taking the between-group difference cancels the regression artifact and isolates an additive treatment effect $\tau$:

$$
\begin{aligned}
E[X_{2,\text{treat}} - X_{1,\text{treat}} \mid X_1 \in S] &= \tau - (1 - r)\bigl(E[X_1 \mid X_1 \in S] - \mu\bigr), \\
E[X_{2,\text{ctrl}} - X_{1,\text{ctrl}} \mid X_1 \in S] &= -(1 - r)\bigl(E[X_1 \mid X_1 \in S] - \mu\bigr), \\
\text{Difference in changes} &= \tau.
\end{aligned}
$$

Additional safeguards include averaging multiple baseline measurements before selection (which raises $r$ by shrinking measurement error) and selecting on one measurement while evaluating change from a separate baseline measurement.

## Common mistakes

- Reading “$p > 0.05$” as “no effect” when the confidence interval is wide.
- Reporting only $d$, which hides the measurement units and the clinical or biological scale.
- Attributing within-group change after selection on an extreme value to the intervention.
- Interpreting a $95\%$ interval as a $95\%$ probability that the true value is inside this particular realized interval.

## Worked example

**Problem.** People whose synthetic biological-age score was at least $10$ years above their chronological age are given a supplement and retested; the average excess falls from $12$ to $8$ years. The test–retest correlation of the score is $r = 0.6$ and the population mean excess is $\mu = 0$. What change is expected without any effect?

$$
\begin{aligned}
E[X_2 \mid \bar{x}_1 = 12] &= \mu + r\,(\bar{x}_1 - \mu) = 0 + 0.6 \times (12 - 0) = 7.2\text{ years}, \\
\text{Expected apparent change} &= 7.2 - 12 = -4.8\text{ years}, \\
\text{Observed apparent change} &= 8.0 - 12 = -4.0\text{ years}.
\end{aligned}
$$

**Step 1.** Without any intervention, the expected retest excess is $0 + 0.6 \times 12 = 7.2$ years.

**Step 2.** The observed retest mean of $8$ years is close to $7.2$ years, so the apparent improvement of $4$ years is roughly what regression to the mean alone predicts (in fact slightly less than the $4.8$-year drop expected from noise alone).

**Step 3.** Only a randomized comparison group selected the same way could show whether the supplement had any effect beyond regression to the mean; the uncontrolled before–after change cannot.

## Limits of this lesson

All data are synthetic. The confidence-interval formulas assume independent observations and roughly normal sampling distributions, and the regression-to-the-mean formula assumes a stable population mean $\mu$, equal variances at baseline and retest, and a linear relationship between measurements.
