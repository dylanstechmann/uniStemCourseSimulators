# Mendelian randomization: using genetic variants to test whether an exposure causes an outcome

Observational studies find that many measurable traits, such as blood lipids, inflammatory markers and body weight, are associated with disease and survival. Whether they cause those outcomes is harder to establish, because people with different levels also differ in many other ways. Mendelian randomization (MR) uses genetic variants as natural experiments: alleles are assigned at conception, largely independently of later lifestyle and environment, so a variant that shifts an exposure can act like a randomized treatment assignment. This lesson computes a simple MR estimate with synthetic numbers and lays out the assumptions that decide whether it can be trusted.

## Learning objectives

By the end of this lesson, you should be able to:

1. State the three core instrumental-variable assumptions and explain why genetic variants can satisfy them.
2. Compute a Wald-ratio causal estimate with its approximate standard error and convert a log-odds estimate to an odds ratio.
3. Evaluate an MR result for weak instruments and pleiotropy, and distinguish it from an observational association.

## The logic

An instrumental variable $Z$ (a genetic variant) is used to estimate the causal effect $\beta_{XY}$ of an exposure $X$ (for example, a circulating protein level) on an outcome $Y$ (a disease) in the presence of unmeasured confounders $U$. Under linear structural equations $X = \beta_{ZX} Z + \gamma_X U + \varepsilon_X$ and $Y = \beta_{XY} X + \gamma_Y U + \varepsilon_Y$, three core assumptions are required:

1. **Relevance:** $Z$ is associated with $X$ ($\beta_{ZX} \ne 0$).
2. **Independence:** $Z$ is independent of confounders $U$ of $X$ and $Y$ ($Z \perp U$). Random assortment of alleles at meiosis supports this within a homogeneous population.
3. **Exclusion restriction:** $Z$ affects $Y$ exclusively through $X$, with no direct path $Z \to Y$ (no horizontal pleiotropy).

When all three hold, taking covariances with $Z$ eliminates $U$ ($\mathrm{Cov}(Z, U) = 0$), yielding $\mathrm{Cov}(Z, Y) = \beta_{XY}\,\mathrm{Cov}(Z, X)$ and identifying the causal slope from reduced-form associations:

$$
\beta_{XY} = \frac{\mathrm{Cov}(Z, Y)}{\mathrm{Cov}(Z, X)} = \frac{\beta_{ZY}}{\beta_{ZX}}.
$$

## The Wald ratio

With GWAS summary statistics for a single genetic instrument $Z$, the instrumental-variable **Wald ratio** estimator divides the variant–outcome association $\hat{\beta}_{ZY}$ by the variant–exposure association $\hat{\beta}_{ZX}$, with first-order delta-method standard error (ignoring uncertainty in $\hat{\beta}_{ZX}$ when the instrument is strong):

$$
\hat{\beta}_{\text{IV}} = \hat{\beta}_{XY} = \frac{\hat{\beta}_{ZY}}{\hat{\beta}_{ZX}}, \qquad \mathrm{SE}(\hat{\beta}_{\text{IV}}) \approx \frac{\mathrm{SE}(\hat{\beta}_{ZY})}{|\hat{\beta}_{ZX}|}.
$$

**Synthetic data:** each copy of the effect allele raises the exposure by $\hat{\beta}_{ZX} = 0.1$ units ($\mathrm{SE} = 0.01$) and raises the log-odds of disease by $\hat{\beta}_{ZY} = 0.05$ ($\mathrm{SE} = 0.01$). Then:

$$
\begin{aligned}
\hat{\beta}_{\text{IV}} &= \frac{0.05}{0.1} = 0.50\text{ log-odds per unit of } X, \\
\widehat{\mathrm{OR}} &= e^{\hat{\beta}_{\text{IV}}} = e^{0.50} \approx 1.65\text{ per unit of } X, \\
\mathrm{SE}(\hat{\beta}_{\text{IV}}) &\approx \frac{0.01}{0.1} = 0.10.
\end{aligned}
$$

This yields an approximate $95\%$ confidence interval on the log-odds scale of $0.50 \pm 1.96(0.10) = (0.304, 0.696) \approx (0.30, 0.70)$, or exponentiated odds ratios from $e^{0.304} \approx 1.36$ to $e^{0.696} \approx 2.01$. The first-order SE approximation ignores uncertainty in $\hat{\beta}_{ZX}$ (the second-order delta-method variance adds $\frac{\hat{\beta}_{ZY}^2}{\hat{\beta}_{ZX}^4}\,\mathrm{SE}(\hat{\beta}_{ZX})^2$), which is negligible only when the instrument is strong.

In practice, $J$ independent instruments are combined by **inverse-variance weighting (IVW)**, weighting each variant's Wald ratio $\hat{\beta}_{\text{IV},j} = \hat{\beta}_{ZY,j}/\hat{\beta}_{ZX,j}$ by $w_j = \hat{\beta}_{ZX,j}^2 / \mathrm{SE}(\hat{\beta}_{ZY,j})^2$:

$$
\hat{\beta}_{\text{IVW}} = \frac{\sum_{j=1}^{J} w_j\,\hat{\beta}_{\text{IV},j}}{\sum_{j=1}^{J} w_j} = \frac{\sum_{j=1}^{J} \hat{\beta}_{ZX,j}\,\hat{\beta}_{ZY,j} / \mathrm{SE}(\hat{\beta}_{ZY,j})^2}{\sum_{j=1}^{J} \hat{\beta}_{ZX,j}^2 / \mathrm{SE}(\hat{\beta}_{ZY,j})^2}.
$$

Comparing individual variant ratios $\hat{\beta}_{\text{IV},j}$ tests heterogeneity: if variants disagree by more than sampling error allows, some instruments likely violate the exclusion restriction.

## Instrument strength

A weak instrument explains little variance in the exposure $X$. For one variant, the first-stage $F$-statistic is approximately the squared Wald $z$-score of the variant–exposure association:

$$
F \approx \left(\frac{\hat{\beta}_{ZX}}{\mathrm{SE}(\hat{\beta}_{ZX})}\right)^2.
$$

For our strong synthetic instrument, $F = (0.1 / 0.01)^2 = 100$. A common rule of thumb treats $F < 10$ as weak, because weak instruments bias $\hat{\beta}_{\text{IV}}$ (toward the confounded observational association in one-sample designs, and toward the null in two-sample designs with non-overlapping samples) and make confidence intervals unreliable. By contrast, a variant with $\hat{\beta}_{ZX} = 0.02$ and $\mathrm{SE} = 0.01$ has $F = (0.02 / 0.01)^2 = 4$, which is weak by that rule.

## Pleiotropy and other threats

- **Horizontal pleiotropy:** the variant affects $Y$ through a pathway other than $X$ (violating assumption 3). Sensitivity analyses (MR-Egger, weighted median, mode-based estimators) estimate the causal effect under weaker assumptions; agreement across methods adds confidence.
- **Population structure:** if allele frequencies and outcome rates both differ between ancestral groups, independence ($Z \perp U$) fails; analyses adjust for ancestry or use within-family designs.
- **Linkage disequilibrium:** the instrument $Z$ may be correlated with a nearby variant affecting another gene that influences $Y$.
- **Lifelong exposure:** MR estimates the effect of a lifelong genetic shift in $X$, which can differ from the effect of changing $X$ later in life via a drug or behavioral intervention.

MR has been applied widely in aging research, for example to ask whether circulating factors or metabolic traits causally influence age-related disease or lifespan. Its results are strongest when they agree with other kinds of evidence, such as experiments and clinical trials, and when sensitivity analyses do not undermine them.

## Common mistakes

- Treating an MR estimate as free of assumptions because genes are "randomized".
- Ignoring weak-instrument bias ($F < 10$).
- Reading a lifelong genetic effect as identical to the effect of a short-term intervention.
- Using variants whose effect on the exposure is uncertain or tissue-specific without checking.

## Worked example

**Problem.** A second synthetic variant raises the exposure by $\hat{\beta}_{ZX,2} = 0.08$ units per allele and the log-odds of disease by $\hat{\beta}_{ZY,2} = 0.12$. Is it consistent with the first variant's estimate?

**Step 1.** Compute its Wald ratio:

$$
\hat{\beta}_{\text{IV},2} = \frac{\hat{\beta}_{ZY,2}}{\hat{\beta}_{ZX,2}} = \frac{0.12}{0.08} = 1.50\text{ log-odds per unit},
$$

which is three times the first variant's estimate of $0.50$.

**Step 2.** If both variants act exclusively through the exposure $X$ with linear homogeneous effects, their Wald ratios should agree within sampling error ($\hat{\beta}_{\text{IV},1} \approx \hat{\beta}_{\text{IV},2}$). A threefold discrepancy with small standard errors suggests that at least one variant affects $Y$ via a pleiotropic route.

**Step 3.** The next steps are to examine the second variant's associations with other traits (a pleiotropy check) and to apply estimators robust to invalid instruments before drawing a causal conclusion.

## Limits of this lesson

All effect sizes are synthetic. The lesson covers the core idea with one or two variants; multi-variant sensitivity estimators, colocalization and two-sample design details are beyond its scope.
