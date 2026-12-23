# Planning a confirmatory study: what a pilot with one p = 0.04 can and cannot support

Small pilot experiments measure many things, and a pilot that finds one promising result among many is a normal event, not a discovery. What a pilot is good for is deciding whether a confirmatory study is worth running and how to design it. This lesson works through a synthetic version of a situation that comes up often: a pilot reports $p = 0.04$ for one of $18$ measured biomarkers, with no outcome chosen in advance and several technical readings from each animal. It uses the earlier lessons together: multiplicity, the unit of analysis, power, the exaggeration of selected effects, and the base rate of true hypotheses. The course case on this topic has a three-criterion self-assessment checklist; try it first and then compare your answer with the analysis below.

## Learning objectives

By the end of this lesson, you should be able to:

1. Re-analyze a pilot result with the independent unit and a correction for the number of outcomes examined.
2. Plan the sample size of a confirmatory study from the smallest effect of interest and the variance components, including the number of technical readings.
3. Specify the elements of a pre-specified confirmatory plan and state what the pilot supports and does not support.

## The synthetic pilot

**Design:** $n = 6$ animals per group across two groups ($12$ animals total), with $m = 3$ technical readings per animal ($36$ readings total) measured for each of $M = 18$ biomarkers; no primary outcome was named beforehand. **Observation:** for one biomarker, the group means differ by $\hat{\Delta} = \mathbf{7.0}$ arbitrary units, and a naive $t$-test on all $36$ readings gave $p = 0.04$. **Variance components estimated from the pilot:** between-animal standard deviation $\sigma_b = 8.5$ and technical standard deviation $\sigma_t = 5.0$, which imply two distinct standard deviations depending on whether one reading or an animal's mean of $m = 3$ readings is analyzed:

$$
\begin{aligned}
\sigma_{\text{animal mean}} &= \sqrt{\sigma_b^2 + \frac{\sigma_t^2}{m}} = \sqrt{8.5^2 + \frac{5.0^2}{3}} = \sqrt{72.25 + 8.333} = \sqrt{80.583} \approx 8.98, \\
\sigma_{\text{single reading}} &= \sqrt{\sigma_b^2 + \sigma_t^2} = \sqrt{8.5^2 + 5.0^2} = \sqrt{72.25 + 25.00} = \sqrt{97.25} \approx 9.86.
\end{aligned}
$$

## Step 1: how surprising is one $p < 0.05$ among $18$?

If none of the $M = 18$ biomarkers truly differed between groups and tests were independent at $\alpha = 0.05$, the family-wise false-positive probability, expected false-positive count, Bonferroni threshold, and Bonferroni-adjusted $p$-value are

$$
\begin{aligned}
\operatorname{FWER}_{18} &= 1 - (1 - 0.05)^{18} = 1 - 0.95^{18} \approx 0.603, \\
E[V] &= 18 \times 0.05 = 0.9, \\
\alpha_{\text{Bonf}} &= \frac{0.05}{18} \approx 0.0028, \qquad p_{\text{Bonf}} = \min(1,\; 18 \times 0.04) = 0.72.
\end{aligned}
$$

A single “hit” is therefore the usual outcome ($60.3\%$ chance of at least one), not an unusual surprise. Neither the uncorrected $p = 0.04$ nor the adjusted $p_{\text{Bonf}} = 0.72$ approaches the Bonferroni bar of $0.0028$.

## Step 2: what is the unit of analysis?

The reported test treated all $36$ readings ($18$ per group) as independent observations. Comparing that naive pseudoreplicated test against the valid animal-level test ($n = 6$ independent animals per group) shows how dramatically ignoring nesting distorts inference:

$$
\begin{aligned}
\text{Naive (readings):} &\quad \operatorname{SE}_{\text{naive}} = 9.86\sqrt{\frac{2}{18}} \approx 3.287, \qquad t = \frac{7.0}{3.287} \approx 2.129 \quad (\mathrm{df} = 34,\; p = 0.041), \\
\text{Correct (animals):} &\quad \operatorname{SE}_{\text{animal}} = 8.98\sqrt{\frac{2}{6}} \approx 5.183, \qquad t = \frac{7.0}{5.183} \approx 1.351 \quad (\mathrm{df} = 10,\; p = 0.21).
\end{aligned}
$$

The independent experimental units are the $12$ animals. Technical readings measure each animal more precisely (reducing $\sigma_{\text{single}} = 9.86$ to $\sigma_{\text{animal mean}} = 8.98$); they do not add animals, and the earlier lesson on variability showed how much spurious precision a naive reading-level analysis invents.

## Step 3: why the pilot's effect is not the planning effect

This biomarker was spotlighted because it was the most extreme of $18$, which biases its observed difference upward. Even without multiplicity, with $n = 6$ animals per group ($\mathrm{df} = 10$, two-sided $95\%$ critical value $t^*_{0.025,\,10} = 2.228$), a group difference must clear a very high bar to reach $p < 0.05$:

$$
|\hat{\Delta}_{\min,\text{sig}}| = t^*_{0.025,\,10}\,\operatorname{SE}_{\text{animal}} = 2.228 \times 5.183 \approx 11.5\text{ units}.
$$

That significance floor ($11.5$ units) is more than twice the $\delta = 5.0$ units that the confirmatory plan below treats as the smallest difference worth detecting, so any “significant” pilot result necessarily reports an exaggerated effect. The exact power of the pilot at a true difference of $\delta = 5.0$ would have been only $0.14$. A pilot's most defensible quantitative input is its rough estimate of the variance components $(\sigma_b^2, \sigma_t^2)$—and even those estimates carry wide uncertainty with only $6$ animals per group.

## Step 4: planning the confirmatory sample size

Choose the **smallest effect of interest** from the biological or engineering question, never from the pilot's $p$-value: here $\delta = 5.0$ units, with target power $1 - \beta = 0.80$ ($z_{0.80} = 0.8416$) and two-sided $\alpha = 0.05$ ($z_{0.975} = 1.96$) for *one* pre-specified primary outcome. Because the independent unit of analysis is the animal, the variance of an animal's mean of $m$ technical readings is $\sigma_{\text{mean}}^2(m) = \sigma_b^2 + \sigma_t^2/m$, and the two-group normal-approximation sample-size formula gives

$$
n_{\text{per group}}(m) = \frac{2\,(z_{1-\alpha/2} + z_{1-\beta})^2}{\delta^2}\left(\sigma_b^2 + \frac{\sigma_t^2}{m}\right) = \frac{2\,(1.96 + 0.8416)^2}{5.0^2}\left(8.5^2 + \frac{5.0^2}{m}\right).
$$

| Readings per animal ($m$) | Variance of an animal's mean ($\sigma_b^2 + \sigma_t^2/m$) | Animals per group ($n$) |
|---:|---:|---:|
| 1 | 97.25 | 62 |
| 3 | 80.58 | 51 |
| 6 | 76.42 | 48 |

Going from $m = 1$ to $m = 3$ readings saves $11$ animals per group; going from $m = 3$ to $m = 6$ saves only $3$ more. The exact noncentral $t$-based calculation needs $52$ animals per group for $m = 3$.

Minimizing total study cost $C(n, m) = 2n\,(c_{\text{animal}} + m\,c_{\text{reading}})$ subject to fixed precision $\operatorname{Var}(\hat{\Delta}) = \frac{2}{n}(\sigma_b^2 + \sigma_t^2/m)$ yields the optimal number of technical readings per animal $m^*$. When an animal costs $20$ times as much as a reading ($c_{\text{animal}} / c_{\text{reading}} = 20$), and checking sensitivity to a $25\%$ larger SD or an $18$-marker Bonferroni family ($z_{1 - 0.05/36} \approx 2.99$):

$$
\begin{aligned}
m^* &= \sqrt{\frac{\sigma_t^2\,c_{\text{animal}}}{\sigma_b^2\,c_{\text{reading}}}} = \sqrt{\frac{25 \times 20}{72.25 \times 1}} = \sqrt{6.920} \approx 2.63 \longrightarrow 3\text{ readings per animal}, \\
n_{+25\%\text{ SD}} &\approx (1.25)^2 \times 51 \approx 80\text{ animals per group}, \\
n_{18\text{ markers, Bonf}} &= \frac{2\,(2.99 + 0.8416)^2\,(80.583)}{5.0^2} \approx 94.7 \longrightarrow 95\text{ animals per group}.
\end{aligned}
$$

Thus $m = 3$ readings is close to cost-optimal. Because pilot variance estimates are noisy, a robust plan reports a sensitivity range (showing that a $25\%$ higher SD inflates $n$ from $51$ to about $80$ per group). Naming all $18$ markers as confirmatory outcomes with Bonferroni control would require $95$ animals per group, whereas committing to one primary outcome and reporting the remaining $17$ as exploratory requires $51$.

## Step 5: what to write down before the data exist

- The primary outcome, the contrast, the independent unit (animal), and the statistical test, with $\alpha$ and the direction of the alternative.
- The sample size from Step 4, together with the assumed variance components and a sensitivity range.
- Random assignment of animals to groups, randomized order of sample processing, and an operator blinded to group allocation.
- How technical readings enter the analysis (averaged within animal, or a nested mixed model) and rules for excluding data, decided before unblinding.
- Which other outcomes are exploratory, or how FWER or FDR is controlled across any secondary family.
- A commitment that all measured outcomes will be reported with confidence intervals.

## Step 6: reading the result honestly

Even a successful confirmation of one marker with a low prior plausibility is still one study. The base-rate lesson showed that with a low prior and moderate power, a substantial fraction of significant findings remain false, so independent replication carries much of the evidential weight. A confirmatory study that finds a difference near the planning effect with a confidence interval excluding zero supports the hypothesis; one whose interval spans both zero and the planning effect is inconclusive.

## Common mistakes

- Treating one $p < 0.05$ among many tests as a confirmed finding.
- Counting technical replicates as independent observations.
- Planning confirmatory sample size from the pilot's observed effect, which was selected for being large.
- Choosing the primary outcome after seeing which marker has the smallest $p$-value.
- Adding more technical readings to try to compensate for too few independent animals.
- Treating variance estimates from six animals per group as exact.

## Worked example

**Problem.** A synthetic pilot measured $M = 12$ outcomes in $n = 5$ animals per group with $m = 4$ technical readings each, and the best outcome had $p = 0.03$. Find the chance of at least one $p < 0.05$ among $12$ null outcomes, the Bonferroni threshold and adjusted $p$-value, and the degrees of freedom with and without pseudoreplication.

$$
\begin{aligned}
\operatorname{FWER}_{12} &= 1 - 0.95^{12} \approx 0.460, \\
\alpha_{\text{Bonf}} &= \frac{0.05}{12} \approx 0.0042, \qquad p_{\text{Bonf}} = \min(1,\; 12 \times 0.03) = 0.36, \\
\mathrm{df}_{\text{readings (wrong)}} &= 2(5 \times 4) - 2 = 40 - 2 = 38, \\
\mathrm{df}_{\text{animals (correct)}} &= 2(5) - 2 = 10 - 2 = 8.
\end{aligned}
$$

**Step 1: chance of a hit.** $1 - 0.95^{12} \approx 0.460$.

**Step 2: Bonferroni.** Threshold $0.05/12 \approx 0.0042$; adjusted $p = \min(1, 12 \times 0.03) = 0.36$.

**Step 3: units.** Reading-level degrees of freedom would be $40 - 2 = 38$; animal-level degrees of freedom are $10 - 2 = 8$.

**Step 4: conclusion.** The smallest $p$-value of $0.03$ among $12$ outcomes is completely compatible with chance, and a reading-level test wrongly treats $20$ readings per group as independent when the design has only $5$ animals per group.

## Limits of this lesson

All numbers are synthetic. The normal approximation, equal variances, and independence of animals are simplifications, and real plans also consider attrition, batch effects, multiple time points, and the sampling variability of pilot variance estimates. This is a planning exercise for analysis, not guidance for any real study or for any person or animal. The lesson draws on the earlier lessons of this package and cites no outside source.
