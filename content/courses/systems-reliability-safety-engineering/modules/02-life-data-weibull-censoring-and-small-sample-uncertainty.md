# Life-Data Estimation: Weibull MLE, Probability Plots, Right-Censoring and Small-Sample Uncertainty

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish compliance with any standard, does not claim software execution or validation, and does not validate a real system.

Life-data estimation asks what distribution parameters are plausible given observed failure and survival times. For a Weibull model the reliability and hazard functions are

$$
R(t)=\exp\left[-\left(\frac{t}{\eta}\right)^{\beta}\right],\qquad h(t)=\frac{\beta}{\eta}\left(\frac{t}{\eta}\right)^{\beta-1}.
$$

Maximum-likelihood estimation conceptually chooses $\beta$ and $\eta$ that maximize the likelihood of the observed failures and censored survival times. This lesson reasons about that procedure and its arithmetic; it makes no claim that software performed a fit.

## Learning objectives

By the end of this lesson you should be able to:

1. Explain Weibull maximum-likelihood and probability-plot reasoning conceptually without claiming software execution.
2. Describe right-censoring and small-sample uncertainty in synthetic life-data estimation.
3. Compute Weibull reliability and hazard values from stated parameters and interpret their uncertainty limits.

## Censoring and likelihood reasoning

Right-censoring occurs when a synthetic unit leaves observation without failing, for example when a test ends at 500 hours. The likelihood contribution of a failure is its density; the contribution of a right-censored observation is its survival probability to the censoring time. Discarding censored units throws away information, while counting them as failures biases the estimate toward shorter life. A conceptual likelihood statement is

$$
L(\beta,\eta)=\prod_{i\in F} f(t_i)\,\prod_{j\in C} R(t_j),
$$

where $F$ is the set of observed failures and $C$ is the set of right-censored observations.

Probability plots linearize a candidate distribution and let analysts inspect curvature. They are visual diagnostics and rough parameter checks, not proof of fit. Scaling choices, plotting positions and small samples can change the impression of straightness.

## Small-sample uncertainty

A six-unit test with four failures and two censored observations produces a numerical estimate but weak precision. Uncertainty is driven by the number of observed failures, the spread of failure times, censoring patterns and model adequacy. Reporting a single Weibull pair without uncertainty misrepresents what the synthetic data support. A conceptual argument should say which parameters are poorly identified and how censoring affects them.

## Fully worked example

A synthetic bearing model uses $\eta=1200$ hours and $\beta=2.0$. At $t=600$ hours the ratio is $600/1200=0.5$, its square is $0.25$, and the reliability is $\exp(-0.25)\approx 0.77880$. The hazard at that time is $(2/1200)\times 0.5 \approx 0.000833$ per hour. A second synthetic model with $\eta=500$ hours and $\beta=2.0$ has hazard $(2/500)\times 2 = 0.008$ per hour at 1000 hours. A life test with 6 units, 4 failures and 2 right-censored units has an observed failure fraction of $4/6\times 100\%\approx 66.67\%$ and a censoring fraction of 33.33%. The censored units remain survival observations; they are neither discarded nor converted into failures.

## Common mistakes

- Deleting censored units or treating them as failures at the stop time.
- Presenting a probability plot straight line as proof that a Weibull model is correct.
- Reporting point estimates without sample size, censoring or uncertainty.
- Claiming that a hand calculation is a validated software fit.
- Ignoring different censoring times and treating all surviving units as identical.

## Limits

All units, times, shapes and scales are synthetic. This lesson makes no software, validation or standards claim and does not establish a real asset failure distribution. Real life-data estimation requires documented data collection, qualified statistical review and explicit model checks. Lessons 1 and 3 connect these estimates to hazard models and system structure.

## Sources

NIST/SEMATECH Engineering Statistics Handbook Assessing Product Reliability chapter and basic reliability terms section (link-only references), MIT OCW 18.05 probability and statistics course page (link-only comparator). No source text, table, figure or dataset is reproduced.
