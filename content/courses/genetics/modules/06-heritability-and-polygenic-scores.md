# Heritability, polygenic scores and the limits of genetic prediction

Many traits that matter for health, including height, blood lipids and the age at which chronic diseases appear, are influenced by thousands of variants of small effect together with environment. Two ideas organize the evidence about such traits: heritability, which partitions variation in a population, and polygenic scores, which sum many small effects into a prediction for an individual. Both are frequently misread. This lesson computes each from synthetic numbers and then spells out what they do and do not mean.

## Learning objectives

By the end of this lesson, you should be able to:

1. Estimate additive genetic, shared-environment and unique-environment variance components from twin correlations under stated assumptions.
2. Compute a polygenic score from effect sizes and allele dosages and convert variance explained into a correlation.
3. Evaluate claims about heritability and polygenic prediction, including portability across populations and the difference between population variance and individual destiny.

## Heritability as a ratio of variances

For a quantitative trait $Y$ measured in a population under an additive ACE model (omitting gene-by-environment interaction and non-additive genetic dominance), total phenotypic variance $V_P$ decomposes into additive genetic variance $V_A$, shared-environment variance $V_C$, and unique-environment (plus measurement-error) variance $V_E$:

$$
V_P = V_A + V_C + V_E, \qquad h^2 = \frac{V_A}{V_P}, \qquad c^2 = \frac{V_C}{V_P}, \qquad e^2 = \frac{V_E}{V_P},
$$

with $h^2 + c^2 + e^2 = 1$. **Narrow-sense heritability** $h^2 = V_A / V_P$ is the fraction of phenotypic variance attributable to additive genetic effects (by contrast, broad-sense heritability $H^2 = V_G / V_P$ also includes dominance and interaction variance $V_D + V_I$). In quantitative genetics, narrow-sense heritability governs the one-generation response $R$ to truncation or directional selection with selection differential $S = \mu_{\text{selected}} - \mu_0$ via the **breeder's equation**:

$$
R = h^2 S, \qquad S = \mu_{\text{selected}} - \mu_0.
$$

Because both $V_A$ and $V_P$ depend on allele frequencies and environmental variance in a specific cohort, $h^2$ is a property of a population in a given environment, not of a trait in general and not of a single person.

## Estimating components from twins

Monozygotic (MZ) twins share essentially $100\%$ of their segregating genome ($\mathrm{Cov}_{\text{MZ}} = V_A + V_C$); dizygotic (DZ) twins share on average half of their segregating variants ($\mathrm{Cov}_{\text{DZ}} = \frac{1}{2}V_A + V_C$). Under the equal-environments assumption, dividing each covariance by $V_P$ gives the linear system $r_{\text{MZ}} = h^2 + c^2$ and $r_{\text{DZ}} = \frac{1}{2}h^2 + c^2$. Solving for $(h^2, c^2, e^2)$ yields the classical (Falconer) estimators:

$$
\begin{aligned}
h^2 &= 2(r_{\text{MZ}} - r_{\text{DZ}}), \\
c^2 &= 2r_{\text{DZ}} - r_{\text{MZ}}, \\
e^2 &= 1 - r_{\text{MZ}},
\end{aligned}
$$

where $r_{\text{MZ}}$ and $r_{\text{DZ}}$ are the within-pair trait correlations.

**Synthetic teaching data:** $r_{\text{MZ}} = 0.5$ and $r_{\text{DZ}} = 0.3$. Substituting gives:

$$
h^2 = 2(0.5 - 0.3) = 0.40, \qquad c^2 = 2(0.3) - 0.5 = 0.10, \qquad e^2 = 1 - 0.5 = 0.50.
$$

The equal-environments assumption is the weak point: if MZ pairs experience more correlated environments than DZ pairs ($\mathrm{Cov}_{C,\text{MZ}} > \mathrm{Cov}_{C,\text{DZ}}$), the excess environmental covariance inflates $r_{\text{MZ}} - r_{\text{DZ}}$ and biases $h^2$ upward. Non-additive genetic effects (dominance, epistasis) and assortative mating also bias the simple formulas. Modern designs also estimate SNP-based heritability ($h^2_{\text{SNP}}$) from measured genotypes in unrelated people. These estimates are usually lower than twin estimates for the same trait, and the gap is part of what is called "missing heritability".

## Polygenic scores

A polygenic score ($\mathrm{PGS}$, also called a polygenic risk score, $\mathrm{PRS}$) forms a weighted sum across $M$ variants of each variant's estimated GWAS per-allele effect $\hat{\beta}_i$ times an individual's effect-allele dosage $g_i \in \{0, 1, 2\}$:

$$
\mathrm{PGS} = \sum_{i=1}^{M} \hat{\beta}_i\, g_i, \qquad g_i \in \{0, 1, 2\}.
$$

**Synthetic four-variant example:** effects $\hat{\boldsymbol{\beta}} = [0.1,\; -0.05,\; 0.2,\; 0.04]$ (trait units per allele) and dosages $\mathbf{g} = [2,\; 1,\; 0,\; 2]$ give:

$$
\mathrm{PGS} = (0.1)(2) + (-0.05)(1) + (0.2)(0) + (0.04)(2) = 0.20 - 0.05 + 0 + 0.08 = 0.23.
$$

Real scores sum thousands to millions of variants, and the scale of a raw score only has meaning relative to a reference distribution (for example, standardized to a $z$-score $z_{\text{PGS}} = (\mathrm{PGS} - \mu_{\text{PGS}})/\sigma_{\text{PGS}}$).

Predictive accuracy is summarized by the proportion of trait variance $R^2$ explained in an independent test sample, which equals the squared Pearson correlation $r^2$ between $\mathrm{PGS}$ and $Y$:

$$
r = \sqrt{R^2}, \qquad \sigma_{Y \mid \mathrm{PGS}} = \sigma_Y \sqrt{1 - R^2}.
$$

If a score explains $R^2 = 0.08$ of trait variance, its correlation with the trait is $r = \sqrt{0.08} \approx 0.283$ (reported as $0.28$). At that correlation, people with the same score still differ widely; the score shifts the average of a group more than it fixes any individual's value.

## What these numbers do not mean

- **High heritability does not mean unchangeable.** Heritability describes variation under current environments. A change in environment that affects everyone can shift the population mean $\mu_Y$ substantially without changing $h^2$.
- **Heritability is not the fraction of one person's trait caused by genes.** It is a ratio of population variances ($V_A / V_P$).
- **Scores travel poorly.** Effect estimates $\hat{\beta}_i$ come from the populations studied; differences in allele frequencies and linkage disequilibrium patterns mean that a score trained in one ancestry group usually achieves lower $R^2$ in others.
- **A predictive variant is not necessarily causal.** Association studies identify variants correlated with the trait; the causal variant may be nearby, and the association may partly reflect population structure or indirect effects through relatives' environments.
- **Prediction of a group average is not a diagnosis.** A small shift in risk at the population level can be real and useful for research while saying little about one person.

## Why this matters for aging research

Lifespan and age-related traits are studied with these same tools. The same cautions apply: a heritability estimate for longevity in one cohort describes that cohort, a polygenic score for an age-related trait is a statistical summary with limited individual accuracy, and neither identifies an intervention. Moving from association to mechanism requires the causal designs discussed in the gene-regulation lesson.

## Common mistakes

- Treating $h^2$ as the fraction of one person's trait that is caused by genes.
- Assuming a highly heritable trait cannot be changed by environment.
- Applying Falconer's formulas without asking whether the equal-environments assumption holds.
- Quoting a polygenic score's variance explained $R^2$ from the sample it was trained on instead of an independent sample.
- Assuming a score trained in one ancestry group predicts equally well in another.

## Worked example

**Problem.** For a second synthetic trait, $r_{\text{MZ}} = 0.7$ and $r_{\text{DZ}} = 0.45$. Estimate the three components, then ask how much a polygenic score with $R^2 = 0.08$ narrows the spread of the trait among people who share the same score.

**Step 1: components.** Applying Falconer's equations:

$$
h^2 = 2(0.7 - 0.45) = 0.50, \qquad c^2 = 2(0.45) - 0.7 = 0.20, \qquad e^2 = 1 - 0.7 = 0.30.
$$

The three components sum to $0.50 + 0.20 + 0.30 = 1$, as they must under the ACE model.

**Step 2: check the assumption.** If MZ pairs share more environment than DZ pairs, part of the $0.50$ attributed to additive genes is environmental, and $h^2 = 0.50$ is an upper estimate.

**Step 3: prediction spread.** Among people with the same polygenic score, the residual standard deviation relative to the population standard deviation $\sigma_Y$ is:

$$
\frac{\sigma_{Y \mid \mathrm{PGS}}}{\sigma_Y} = \sqrt{1 - R^2} = \sqrt{1 - 0.08} = \sqrt{0.92} \approx 0.959.
$$

Conditioning on the score narrows the spread by only $1 - 0.959 \approx 4\%$. A score can shift group averages measurably while leaving individual outcomes highly uncertain.

## Limits of this lesson

All correlations, effects and dosages are synthetic. The Falconer formulas are a first approximation; the lesson does not cover structural-equation twin models, genomic relatedness methods or score construction and validation in detail.
