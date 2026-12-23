# Estimation, confidence intervals, and effect sizes

An estimate is a summary computed from observed data; it changes from sample to sample. A confidence interval combines a point estimate with a measure of sampling uncertainty under a stated procedure. An effect size describes the magnitude of a contrast or association. These ideas answer related but different questions: how large is the estimated difference, how precisely is it estimated, and what range of values does a procedure cover over repeated samples? Keep the estimand, units, study design, and assumptions clear before interpreting any interval.

## What a confidence procedure promises

In the frequentist framework, a $(1 - \alpha)$ confidence procedure has nominal coverage $(1 - \alpha)$ when its sampling and distributional assumptions hold: if the same sampling and analysis process were repeated many times, a fraction $1 - \alpha$ (for example, $95\%$ when $\alpha = 0.05$) of the random intervals $[L(X),\, U(X)]$ would include the fixed parameter $\theta$:

$$
P_{\theta}\!\bigl(L(X) \le \theta \le U(X)\bigr) = 1 - \alpha.
$$

Once one particular interval $[l, u]$ has been calculated from realized data, the parameter $\theta$ is fixed and the interval is observed—no longer random. The $95\%$ confidence level does not mean there is a 95% probability that this fixed value is inside this realized interval. That probability statement about the parameter belongs to a Bayesian framework and requires a prior probability distribution for $\theta$.

An interval depends on both the point estimate and the uncertainty calculation. For a mean difference under a symmetric pivotal statistic, a $t$ interval takes the form

$$
\text{estimate} \;\pm\; (\text{critical value}) \times (\text{standard error}).
$$

Specifically, for $n$ independent paired differences $d_1, \dots, d_n$ drawn from an approximately normal distribution with true mean $\mu_d$, sample mean $\bar{d} = \frac{1}{n}\sum_{i=1}^n d_i$, and sample standard deviation $s_d = \sqrt{\frac{1}{n-1}\sum_{i=1}^n (d_i - \bar{d})^2}$, the pivotal statistic $T$ follows Student's $t$ distribution on $\nu = n - 1$ degrees of freedom, which inverts directly to the two-sided $(1 - \alpha)$ confidence interval:

$$
\begin{aligned}
T &= \frac{\bar{d} - \mu_d}{s_d / \sqrt{n}} \sim t_{n-1}, \\
P\!\left(-t^*_{\alpha/2,\,n-1} \le \frac{\bar{d} - \mu_d}{s_d / \sqrt{n}} \le t^*_{\alpha/2,\,n-1}\right) &= 1 - \alpha, \\
\operatorname{CI}_{1-\alpha}(\mu_d) &= \left[\bar{d} - t^*_{\alpha/2,\,n-1}\,\frac{s_d}{\sqrt{n}},\;\; \bar{d} + t^*_{\alpha/2,\,n-1}\,\frac{s_d}{\sqrt{n}}\right].
\end{aligned}
$$

This simple construction assumes the paired differences are independent sampling units and that the $t$ procedure is appropriate for their distribution. Other designs require other standard errors and procedures. A $95\%$ label does not repair a poor sampling frame, dependence, unmodeled bias, or a mismatch between the estimand and the analysis.

As a synthetic calculation, suppose $n = 25$ independent paired-difference records have sample mean change $\bar{d} = 4.0\text{ mm}$ and sample standard deviation $s_d = 2.0\text{ mm}$. With $\nu = n - 1 = 24$ degrees of freedom and two-sided $95\%$ critical value $t^*_{0.025,\,24} \approx 2.064$:

$$
\begin{aligned}
\operatorname{SE}(\bar{d}) &= \frac{s_d}{\sqrt{n}} = \frac{2.0}{\sqrt{25}} = 0.40\text{ mm}, \\
\text{margin of error} &= t^*_{0.025,\,24} \cdot \operatorname{SE}(\bar{d}) = 2.064 \times 0.40 = 0.8256\text{ mm}, \\
\operatorname{CI}_{0.95}(\mu_d) &= 4.0 \pm 0.8256\text{ mm} = [3.1744,\; 4.8256]\text{ mm} \approx [3.17,\; 4.83]\text{ mm}.
\end{aligned}
$$

Under the stated model, this interval excludes zero. It does not by itself tell us whether $4.0\text{ mm}$ is practically important, whether the pairing was appropriate, or whether the sample represents the intended population.

## Magnitude, precision, and practical importance

The point estimate describes the measured magnitude on its scale. The interval width $2\,t^*\,\operatorname{SE}$ describes precision under the statistical procedure: narrower intervals usually indicate less sampling uncertainty for that estimand and model. They do not show that the estimate is unbiased or free of measurement error. Mean squared error separates systematic bias from sampling variance:

$$
\operatorname{MSE}(\hat{\theta}) = E\!\left[(\hat{\theta} - \theta)^2\right] = \bigl(E[\hat{\theta}] - \theta\bigr)^2 + \operatorname{Var}(\hat{\theta}) = \bigl(\operatorname{Bias}(\hat{\theta})\bigr)^2 + \operatorname{Var}(\hat{\theta}).
$$

A large sample from a selected or systematically mismeasured group shrinks $\operatorname{Var}(\hat{\theta})$ while leaving $\operatorname{Bias}(\hat{\theta})$ untouched, producing a narrow interval around the wrong target. Precision is not accuracy.

The scale matters. A raw mean difference $\Delta = \bar{X}_1 - \bar{X}_2 = 4.0\text{ mm}$ has a direct physical interpretation when the measured variable is length. A standardized effect size divides a difference by a reference standard deviation, producing a unitless quantity, while a ratio effect such as a risk ratio compares proportions multiplicatively:

$$
\hat{\Delta} = \bar{X}_1 - \bar{X}_2, \qquad d = \frac{\bar{X}_1 - \bar{X}_2}{s_{\text{ref}}}, \qquad \widehat{\mathrm{RR}} = \frac{\hat{p}_1}{\hat{p}_2}.
$$

Standardized effects can help compare outcomes measured on different scales, but changing the reference standard deviation $s_{\text{ref}}$ or the homogeneity of the sampled population changes $d$ even when $\Delta$ is unchanged. A ratio effect requires a meaningful reference group and a defined outcome. Report a scale that supports the scientific question rather than selecting a metric only because it yields a familiar label.

Compare the two estimates in the preserved practice item:

$$
\begin{aligned}
\text{Study A:} &\quad \hat{\Delta}_A = 5.0, & \operatorname{CI}_{0.95} &= [4.8,\; 5.2], & \text{half-width} &= 0.2, \\
\text{Study B:} &\quad \hat{\Delta}_B = 0.5, & \operatorname{CI}_{0.95} &= [-0.2,\; 1.2], & \text{half-width} &= 0.7.
\end{aligned}
$$

Study A estimates a larger magnitude and is more precise in the stated units. Study B estimates a smaller magnitude and is less precise, and its interval is compatible with zero as well as with modest effects in either direction. Study A's interval excluding zero is not proof of importance, and Study B's interval including zero is not proof of no effect. If a practically meaningful threshold $\Delta_{\min}$ is known, compare the entire interval with $\Delta_{\min}$, not just with zero.

The interval's width reflects the data, sample size, variability, and chosen confidence procedure. Increasing sample size reduces sampling uncertainty as $1/\sqrt{n}$, but it does not automatically reduce measurement error or bias. A tiny effect can be estimated very precisely in a large sample; a potentially important effect can remain imprecise in a small one. State the units and define an interpretable threshold when the goal is to discuss practical importance.

## Regression to the mean

Measurements combine a persistent component with random variation. In a simple additive model with repeated observations on the same unit, write

$$
X_1 = \theta + e_1, \qquad X_2 = \theta + e_2,
$$

where $\theta$ is the unit's underlying level with population mean $\mu = E[\theta]$ and variance $\sigma_\theta^2$, and $e_1, e_2$ are independent zero-mean measurement deviations with common variance $\sigma_e^2$, independent of $\theta$. The test–retest correlation between $X_1$ and $X_2$ is the variance ratio $r = \sigma_\theta^2 / (\sigma_\theta^2 + \sigma_e^2) \in [0, 1)$. Under linear conditional expectation (as in a bivariate normal model), the expected second measurement given an extreme first reading $x_1$ and the expected apparent change are

$$
\begin{aligned}
r &= \operatorname{Corr}(X_1, X_2) = \frac{\sigma_\theta^2}{\sigma_\theta^2 + \sigma_e^2}, \\
E[X_2 \mid X_1 = x_1] &= \mu + r\,(x_1 - \mu), \\
E[X_2 - X_1 \mid X_1 = x_1] &= -(1 - r)(x_1 - \mu).
\end{aligned}
$$

If people or specimens are selected because their first measurement $x_1$ is unusually high ($x_1 > \mu$), that selection preferentially captures positive deviations $e_1 > 0$. On a repeat measurement with a fresh independent deviation $e_2$, the expected change $-(1 - r)(x_1 - \mu)$ is negative, so the selected group moves closer to $\mu$ on average even when no intervention has acted. The symmetric upward drift occurs when selecting unusually low observations ($x_1 < \mu$).

This movement toward the average is **regression to the mean**. It is a consequence of selection on a noisy measurement, not proof that an intervention worked or that a biological process reversed. A randomized comparison group selected in the same way, repeated baseline observations averaged before selection, an appropriate design, and a prespecified estimand help separate this statistical artifact from a treatment effect. An interval around a selected group's before–after change quantifies sampling variation while leaving the selection mechanism unaddressed. The later effect-size reading develops this issue in more detail.

## A disciplined interpretation

1. Name the estimand, comparison, population, units, and sampling unit.
2. State the design and assumptions that support the standard error and interval procedure.
3. Report the point estimate and interval together; interpret the interval as a property of the repeated-sampling procedure in the frequentist framework.
4. Separate magnitude from precision and compare results with a meaningful threshold when one is available.
5. Consider bias, measurement error, selection, dependence, and practical importance before drawing a broader conclusion.

These steps do not establish causation, biological relevance, clinical value, or reproducibility. Those conclusions need evidence matched to the question and study design. All quantities in the examples are synthetic teaching values, not results about a real intervention, organism, or person.

## Reference

MIT OpenCourseWare, **18.05 Introduction to Probability and Statistics**, Spring 2022, Reading 23a: “Confidence Intervals: Three Views.” This is a link-only technical reference; the reading, examples, exercises, figures, and other assets are not copied or adapted here.
