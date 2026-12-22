# Biomarkers of aging under scrutiny: reliability, the smallest detectable change and surrogate endpoints

Aging research increasingly relies on biomarkers: epigenetic clocks, blood-based scores, frailty indices and functional tests. They promise to show whether an intervention is working years before outcomes such as disease or death could be counted. Two questions decide whether that promise holds for a given marker: is the measurement reliable enough that a change in one person can be distinguished from noise, and does changing the marker actually change the outcome it predicts? This lesson works through the first quantitatively with synthetic numbers and the second conceptually.

## Learning objectives

By the end of this lesson, you should be able to:

1. Calculate the intraclass correlation coefficient from between-person and within-person variance and interpret it as test–retest reliability.
2. Compute the smallest detectable change for an individual and show how averaging repeated measurements improves it.
3. Evaluate whether a biomarker can serve as a surrogate endpoint for an intervention, distinguishing prediction from causal mediation.

## Reliability: how much of the variation is real

In a classical random-effects measurement model, reading $j$ on individual $i$ decomposes as $X_{ij} = \mu + b_i + \varepsilon_{ij}$, where true individual values vary with between-person variance $\sigma_{\text{between}}^2$ and independent repeat measurements vary with within-person error variance $\sigma_{\text{within}}^2$. Suppose a synthetic biological-age score has $\sigma_{\text{between}} = 5$ years and $\sigma_{\text{within}} = 3$ years. The **intraclass correlation coefficient ($\text{ICC}$)** is the share of total variance due to real differences between people:

$$\text{ICC}_1 = \frac{\sigma_{\text{between}}^2}{\sigma_{\text{between}}^2 + \sigma_{\text{within}}^2} = \frac{5^2}{5^2 + 3^2} = \frac{25}{34} \approx 0.735.$$

An $\text{ICC}$ of $0.74$ means about $26\%$ of the variation in a single reading is measurement noise. That can be acceptable for comparing groups, where noise averages out over many people, while still being too noisy for judging one person.

## The smallest detectable change

For one person measured twice ($X_{i2} - X_{i1} = \varepsilon_{i2} - \varepsilon_{i1}$ under zero true change), independent errors add in variance, so $\operatorname{SD}(X_{i2} - X_{i1}) = \sqrt{2}\,\sigma_{\text{within}}$. A change is distinguishable from measurement noise at $95\%$ confidence ($z_{0.975} \approx 1.96$) only if its magnitude exceeds the **smallest detectable change ($\text{SDC}$)**:

$$\text{SDC}_1 = 1.96\sqrt{2}\,\sigma_{\text{within}} = 1.96 \times 1.4142 \times 3 \approx 8.32\text{ years}.$$

So an individual whose score drops by $4$ years between two tests has not shown a change the measurement can detect. Claims such as "my biological age fell by four years" based on two readings of a marker with these properties are within noise.

**Averaging helps.** If each time point uses the mean of $k$ independent measurements, the within-person variance drops by $1/k$ ($\sigma_{\text{within},k} = \sigma_{\text{within}}/\sqrt{k}$), shrinking $\text{SDC}$ and raising $\text{ICC}$ (the Spearman–Brown scaling law):

$$\text{SDC}_k = \frac{\text{SDC}_1}{\sqrt{k}}, \qquad \text{ICC}_k = \frac{\sigma_{\text{between}}^2}{\sigma_{\text{between}}^2 + \sigma_{\text{within}}^2 / k}.$$

For $k = 3$, $\sigma_{\text{within},3} = 3/\sqrt{3} \approx 1.732$ years, $\text{SDC}_3 = 8.316/\sqrt{3} \approx 4.80$ years, and $\text{ICC}_3 = 25/(25 + 3) = 25/28 \approx 0.893$. Technical replicates reduce only the technical component of noise; day-to-day biological fluctuation needs measurements on different days.

## From predictor to surrogate endpoint

A marker that predicts outcomes across people is a **predictor** (high observational $\text{AUROC}$ or hazard gradient). To serve as a **surrogate endpoint** for an intervention, the **proportion of treatment effect explained ($\text{PTE}$)** must be close to $1$:

$$\text{PTE} = 1 - \frac{\tau_{\text{direct (unmediated)}}}{\tau_{\text{total}}}.$$

Several things can break this relation:

- **Confounding of the prediction:** the marker may track something else that causes the outcome (overall health, smoking, socioeconomic factors).
- **Off-pathway effects:** an intervention can move the marker without touching the processes that cause disease, or change the outcome by a route the marker does not capture.
- **Measurement artifacts:** some interventions can change the composition of the sampled tissue (for example, the proportions of blood cell types), shifting a blood-based score without changing aging in other tissues.

Medicine has examples where drugs improved a well-established predictor without improving, or while worsening, the outcomes that mattered. That history is why regulators accept surrogates only after validation in trials that measured both the marker and the hard outcome. For aging biomarkers that validation is still largely ahead; an intervention that lowers a clock score has shown that it lowers the score.

## Common mistakes

- Treating a high correlation with chronological age as evidence that a score measures aging rates.
- Reading an individual's change from two measurements without comparing it with the SDC.
- Using the same sample to build a marker and to test it.
- Equating "predicts mortality across people" with "changing it changes mortality".

## Worked example

**Problem.** A synthetic study plans to show that an intervention lowers the score by 2 years in a group. Is the marker reliable enough at the group level?

**Step 1.** With $n$ people per group, within-person repeat noise contributes $\text{SE}_{\text{group}} = \sigma_{\text{within}}/\sqrt{n}$ to the group mean; for $n = 100$, $\text{SE}_{\text{group}} = 3/\sqrt{100} = 0.3$ years (and $\sqrt{2}\times 0.3 \approx 0.42$ years for a paired pre–post group change).

**Step 2.** Between-person variation in true change also contributes, and a randomized control group is needed to remove regression to the mean and drift (see the statistics lessons).

**Step 3.** A 2-year group difference is detectable with enough people even though it is far below the individual SDC of 8.3 years. Whether that difference matters for health is a separate, surrogate-validation question that this design does not answer.

## Limits of this lesson

All variances are synthetic and describe no specific biomarker. The lesson does not assess any commercial test, and it makes no claim that any intervention changes human aging.
