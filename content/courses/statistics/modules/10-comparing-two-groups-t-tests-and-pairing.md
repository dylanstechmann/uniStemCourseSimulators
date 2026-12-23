# Comparing two groups: the t statistic, Welch's test, paired designs and confidence intervals for a difference

Most experiments in biology and engineering end in a comparison of two conditions, and the most common analysis is a $t$-test. The test is simple enough to do by hand, and doing it by hand makes its logic and its limits visible: what the standard error is made of, what the degrees of freedom do, why a $p$-value just above $0.05$ and a $95\%$ interval that just includes zero are the same statement, and how pairing measurements on the same unit removes a source of noise. This lesson works through one synthetic experiment in an independent-groups analysis and a paired analysis. It assumes that the units are independent, which the previous lesson on variability showed is a matter of design and not of arithmetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the standard error, $t$ statistic and Welch degrees of freedom for a difference between two independent group means.
2. Construct and interpret a confidence interval for the difference and a standardized effect size.
3. Choose between independent-groups and paired analyses, and compute a paired $t$ statistic.

## The setup

**Synthetic experiment:** $n_1 = n_2 = 6$ independent cultures per group. Control: $\bar{x}_1 = 10.2$, $s_1 = 2.0$. Treated: $\bar{x}_2 = 13.0$, $s_2 = 2.4$ (arbitrary units). The estimand is the population difference in means $\Delta = \mu_2 - \mu_1$ (treated minus control), estimated here by $\hat{\Delta} = 13.0 - 10.2 = \mathbf{2.8}$. Because both sample means are uncertain, their difference is uncertain too, and the $t$ statistic measures $\hat{\Delta}$ in units of its standard error.

## The Welch statistic

Because the two independent group means have variances $\sigma_1^2/n_1$ and $\sigma_2^2/n_2$, the variance of their difference is the sum of those two variances. Substituting sample variances gives Welch's standard error and $t$ statistic:

$$
\begin{aligned}
\operatorname{SE}(\hat{\Delta}) &= \sqrt{\frac{s_1^2}{n_1} + \frac{s_2^2}{n_2}} = \sqrt{\frac{2.0^2}{6} + \frac{2.4^2}{6}} = \sqrt{\frac{4.00 + 5.76}{6}} = \sqrt{1.6267} \approx 1.275, \\
t &= \frac{\bar{x}_2 - \bar{x}_1}{\operatorname{SE}(\hat{\Delta})} = \frac{2.8}{1.275} \approx 2.195.
\end{aligned}
$$

Welch's test does not assume equal population variances ($\sigma_1^2 = \sigma_2^2$) and approximates the null reference distribution by a $t$ distribution with the Welch–Satterthwaite degrees of freedom:

$$
\nu = \frac{\left(\dfrac{s_1^2}{n_1} + \dfrac{s_2^2}{n_2}\right)^2}{\dfrac{(s_1^2 / n_1)^2}{n_1 - 1} + \dfrac{(s_2^2 / n_2)^2}{n_2 - 1}} = \frac{(0.6667 + 0.9600)^2}{\dfrac{0.6667^2}{5} + \dfrac{0.9600^2}{5}} = \frac{2.6460}{0.0889 + 0.1843} \approx 9.69,
$$

slightly below the $\nu_{\text{pooled}} = n_1 + n_2 - 2 = 10$ of the equal-variance pooled test; with equal sample sizes and similar variances the two tests nearly coincide. The two-sided $p$-value for $t = 2.195$ on $\nu \approx 9.69$ degrees of freedom is about $p \approx 0.054$, and the two-sided $95\%$ critical value is $t^*_{0.025,\,9.69} \approx 2.238$. Because $|t| = 2.195 < 2.238$, the difference is not significant at the $5\%$ level, though only just.

## The confidence interval says more than the verdict

Inverting the two-sided Welch test yields the $95\%$ confidence interval, and dividing $\hat{\Delta}$ by the pooled standard deviation $s_p$ gives Cohen's $d$:

$$
\begin{aligned}
\operatorname{CI}_{0.95}(\Delta) &= \hat{\Delta} \pm t^*_{\alpha/2,\,\nu}\,\operatorname{SE}(\hat{\Delta}) = 2.8 \pm 2.238 \times 1.275 = (-0.05,\; 5.65), \\
s_p &= \sqrt{\frac{(n_1 - 1)s_1^2 + (n_2 - 1)s_2^2}{n_1 + n_2 - 2}} = \sqrt{\frac{2.0^2 + 2.4^2}{2}} \approx 2.21, \\
d &= \frac{\hat{\Delta}}{s_p} = \frac{2.8}{2.21} \approx 1.27.
\end{aligned}
$$

The interval and the test agree mathematically: the $95\%$ interval barely includes zero, just as $p \approx 0.054$ barely exceeds $0.05$. Yet the interval conveys far more than the binary verdict: it shows that differences from essentially zero up to more than $5.6$ units remain compatible with the data. This is an inconclusive result—not evidence of no effect, and not evidence of a large one. Cohen's $d = 1.27$ is large by conventional benchmarks, illustrating again that an estimated effect can be large and still highly uncertain when $n$ is small.

## When pairing helps

Suppose instead that the same $n = 6$ cultures were measured before and after treatment, and the $6$ within-culture differences $d_i = x_{2,i} - x_{1,i}$ had sample mean $\bar{d} = 2.8$ and standard deviation $s_d = 1.5$. The paired analysis treats the $6$ differences as a single sample on $\nu = n - 1 = 5$ degrees of freedom (two-sided $95\%$ critical value $t^*_{0.025,\,5} = 2.571$):

$$
\begin{aligned}
\operatorname{SE}(\bar{d}) &= \frac{s_d}{\sqrt{n}} = \frac{1.5}{\sqrt{6}} \approx 0.612, \\
t_{\text{paired}} &= \frac{\bar{d}}{\operatorname{SE}(\bar{d})} = \frac{2.8}{0.612} \approx 4.57 \qquad (\nu = 5,\;\; p \approx 0.006).
\end{aligned}
$$

The estimated mean difference is identical ($2.8$), but the standard error is cut in half because each culture serves as its own control and between-culture baseline variation cancels out of $d_i$. How much pairing helps depends on the correlation $\rho$ between paired measurements, because the variance of a difference subtracts twice the covariance:

$$
\begin{aligned}
s_d^2 &= s_1^2 + s_2^2 - 2\rho\,s_1 s_2, \\
\rho &= \frac{s_1^2 + s_2^2 - s_d^2}{2 s_1 s_2} = \frac{2.0^2 + 2.4^2 - 1.5^2}{2(2.0)(2.4)} = \frac{7.51}{9.60} \approx 0.78.
\end{aligned}
$$

When $\rho$ is strongly positive, $s_d^2$ is much smaller than $s_1^2 + s_2^2$, dramatically improving precision. If $\rho$ were near zero, pairing would not reduce variance and would cost degrees of freedom ($n - 1$ instead of roughly $2n - 2$). Pairing is a feature of the experimental design, so the choice of a paired versus independent analysis must be fixed at design time and never chosen after inspecting which analysis yields a smaller $p$-value.

## Assumptions

- **Independence of the units.** Technical replicates or repeated readings of one culture are not independent units.
- **Approximately normal sampling distribution of the means.** The central limit theorem makes this reasonable for moderate $n$, but for very small $n$ and strongly skewed data a transformation (for example, logarithms) or a resampling method is safer.
- **Outliers** can dominate a sample mean and inflate $s$; inspect raw distributions before testing and report any pre-specified rule.
- **The choice of analysis** is part of the design. Trying several tests and reporting the one with the smallest $p$-value inflates false positives.

## Common mistakes

- Reading $p = 0.054$ as evidence that there is no effect.
- Using the sample standard deviation $s$ instead of the standard error of the difference.
- Using the pooled equal-variance test when variances differ and sample sizes are unequal.
- Treating before-and-after measurements on the same units as independent groups.
- Choosing paired or unpaired analysis after seeing the data.
- Reporting a $p$-value without the estimated difference and its confidence interval.

## Worked example

**Problem.** In a second synthetic experiment, $n_1 = n_2 = 8$ independent animals per group give sample means $\bar{x}_1 = 50$ and $\bar{x}_2 = 56$ with standard deviations $s_1 = 5$ and $s_2 = 7$. Compute the Welch $t$ statistic and the $95\%$ confidence interval.

$$
\begin{aligned}
\operatorname{SE}(\hat{\Delta}) &= \sqrt{\frac{5^2}{8} + \frac{7^2}{8}} = \sqrt{3.125 + 6.125} = \sqrt{9.25} \approx 3.041, \\
t &= \frac{56 - 50}{3.041} = \frac{6}{3.041} \approx 1.973, \\
\nu &= \frac{(3.125 + 6.125)^2}{\dfrac{3.125^2}{7} + \dfrac{6.125^2}{7}} = \frac{85.5625}{1.3951 + 5.3594} \approx 12.67 \qquad (p \approx 0.071), \\
\operatorname{CI}_{0.95}(\Delta) &= 6 \pm 2.166 \times 3.041 = (-0.59,\; 12.59).
\end{aligned}
$$

**Step 1: standard error.** $\sqrt{5^2/8 + 7^2/8} = \sqrt{3.125 + 6.125} \approx 3.041$.

**Step 2: $t$ statistic.** $(56 - 50)/3.041 \approx 1.973$.

**Step 3: degrees of freedom and $p$-value.** Welch $\nu \approx 12.67$, giving two-sided $p \approx 0.071$ and $95\%$ critical value $t^* \approx 2.166$.

**Step 4: interval.** $6 \pm 2.166 \times 3.041 = (-0.59,\; 12.59)$.

**Step 5: reading the result.** The difference is not significant at the $5\%$ level, and the interval spans from a small negative difference to a large positive difference: more data are needed before drawing a firm conclusion.

## Limits of this lesson

All values are synthetic and in arbitrary units. The $p$-values and critical values come from the $t$ distribution, which assumes normally distributed errors or large enough samples; a different analysis may be needed for counts, proportions, or heavy-tailed data. The lesson explains how the test works and does not replace choosing an analysis in advance.
