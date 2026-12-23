# ROC, AUC and held-out decision evaluation

A score can rank synthetic iris images, drone alerts, organoid review flags, or monitoring events without itself specifying a decision. A **receiver operating characteristic (ROC)** curve summarizes the true-positive and false-positive rates as a classification threshold moves. The **area under that curve (AUC)** summarizes ranking discrimination—not calibration, prevalence, decision cost, or readiness for deployment. This lesson derives both the geometric area and the positive/negative-pair concordance interpretation from one small invented table, then separates model and threshold selection from final held-out evaluation.

## Learning objectives

By the end of this lesson, you should be able to:

1. Construct empirical ROC threshold points with an explicit equality and tie convention, and compute AUC by area and exhaustive pair concordance.
2. Explain reversed scores, discrimination versus calibration, and why AUC alone does not choose a threshold, predictive value or decision-cost trade-off.
3. Separate threshold/model selection from final held-out evaluation and identify independent groups and scenario-transfer limits.

## Scores, labels and one threshold rule

The following eight independent synthetic units belong to a Research Desk teaching exercise. The labels and scores are invented and describe no real classifier or workflow. Larger scores are intended to indicate label $y = 1$.

| Unit | $y$ | Score $s$ |
| --- | ---: | ---: |
| a | 1 | 0.9 |
| b | 0 | 0.8 |
| c | 1 | 0.8 |
| d | 1 | 0.6 |
| e | 0 | 0.6 |
| f | 0 | 0.4 |
| g | 1 | 0.4 |
| h | 0 | 0.2 |

Use the decision rule **predict positive when $s \ge t$**. Let $P = \sum_i \mathbb{I}(y_i = 1) = 4$ be the count of positives and $N = \sum_i \mathbb{I}(y_i = 0) = 4$ be the count of negatives. At threshold $t = 0.8$, units a, b, and c are positive calls ($\mathrm{TP} = 2$, $\mathrm{FP} = 1$), while the remaining two positives are false negatives ($\mathrm{FN} = 2$) and the remaining three negatives are true negatives ($\mathrm{TN} = 3$):

$$
\begin{aligned}
\mathrm{TPR}(t) &= \frac{\mathrm{TP}(t)}{P} = \frac{2}{4} = 0.500, \\
\mathrm{FPR}(t) &= \frac{\mathrm{FP}(t)}{N} = \frac{1}{4} = 0.250.
\end{aligned}
$$

A confusion-matrix primer and additional threshold calculations appear in [Programming lesson 13](../../programming/modules/13-grouped-validation-thresholds-and-reproducibility.md) ([programming-13](#/course/programming/lesson/programming-13)); this lesson focuses on the full ROC path and what its area does and does not measure.

## Empirical ROC points and ties

Start at a threshold strictly above every observed score ($t > 0.9$), where no unit is called positive, giving $(\mathrm{FPR}, \mathrm{TPR}) = (0, 0)$. Lower $t$ sequentially through each **distinct** score value and admit *all* units tied at that score simultaneously. End at or below the smallest score ($t \le 0.2$), where all units are called positive, giving $(1, 1)$.

| Threshold action | Newly included units | $\mathrm{TPR}$ | $\mathrm{FPR}$ |
| --- | --- | ---: | ---: |
| Above $0.9$ | none | $0.00$ | $0.00$ |
| $t = 0.9$ | a | $0.25$ | $0.00$ |
| $t = 0.8$ | b, c | $0.50$ | $0.25$ |
| $t = 0.6$ | d, e | $0.75$ | $0.50$ |
| $t = 0.4$ | f, g | $1.00$ | $0.75$ |
| $t = 0.2$ | h | $1.00$ | $1.00$ |

At a mixed-label tie, arbitrary row order must never fabricate extra intermediate vertices. For example, b and c enter together at $t = 0.8$, producing a diagonal step from $(0.00, 0.25)$ to $(0.25, 0.50)$. Connecting the listed vertices with straight segments defines the empirical ROC curve used here. Vertical moves (width $\Delta\mathrm{FPR} = 0$) add zero area, whereas the final horizontal segment along $\mathrm{TPR} = 1$ from $\mathrm{FPR} = 0.75$ to $1.00$ contributes its full height times width to the area.

## AUC as geometric area

Summing trapezoids across the $K = 5$ adjacent ROC vertex pairs $(\mathrm{FPR}_{k-1}, \mathrm{TPR}_{k-1}) \to (\mathrm{FPR}_k, \mathrm{TPR}_k)$ gives

$$
\begin{aligned}
\mathrm{AUC} &= \sum_{k=1}^{K} \bigl(\mathrm{FPR}_k - \mathrm{FPR}_{k-1}\bigr)\,\frac{\mathrm{TPR}_{k-1} + \mathrm{TPR}_k}{2} \\
&= 0\cdot\frac{0 + 0.25}{2} + 0.25\cdot\frac{0.25 + 0.50}{2} + 0.25\cdot\frac{0.50 + 0.75}{2} + 0.25\cdot\frac{0.75 + 1.00}{2} + 0.25\cdot\frac{1.00 + 1.00}{2} \\
&= 0 + 0.09375 + 0.15625 + 0.21875 + 0.25 = 0.71875 = \frac{23}{32}.
\end{aligned}
$$

This is a descriptive value for these eight invented records, not an estimate with a reported uncertainty interval.

## AUC as positive/negative pair concordance

An independent algebraic formulation confirms the geometric area. Form every one-positive/one-negative pair $(i, j) \in \mathcal{P} \times \mathcal{N}$: there are $|\mathcal{P}|\,|\mathcal{N}| = 4 \times 4 = 16$ pairs. Award credit $1$ when $s_i > s_j$, $0$ when $s_i < s_j$, and $1/2$ for a tie ($s_i = s_j$):

| Positive score | Credit against negative scores $0.8, 0.6, 0.4, 0.2$ | Row total |
| ---: | --- | ---: |
| 0.9 | 1, 1, 1, 1 | 4.0 |
| 0.8 | 0.5, 1, 1, 1 | 3.5 |
| 0.6 | 0, 0.5, 1, 1 | 2.5 |
| 0.4 | 0, 0, 0.5, 1 | 1.5 |

Summing pairwise credits recovers the exact trapezoidal area:

$$
\mathrm{AUC}(s) = \frac{1}{|\mathcal{P}|\,|\mathcal{N}|}\sum_{i \in \mathcal{P}}\sum_{j \in \mathcal{N}}\left[\mathbb{I}(s_i > s_j) + \frac{1}{2}\mathbb{I}(s_i = s_j)\right] = \frac{4.0 + 3.5 + 2.5 + 1.5}{16} = \frac{11.5}{16} = \frac{23}{32} = 0.71875.
$$

A random ordering under the pair model has expected $\mathrm{AUC} = 1/2$; perfect separation of all positives above all negatives yields $\mathrm{AUC} = 1$. Reversing every score ($s \mapsto -s$) swaps every strictly concordant pair ($s_i > s_j$) with a strictly discordant pair ($-s_i < -s_j$) while leaving ties ($-s_i = -s_j$) worth $1/2$, which yields the exact complement identity:

$$
\begin{aligned}
\mathrm{AUC}(-s) &= 1 - \mathrm{AUC}(s) = 1 - 0.71875 = 0.28125 = \frac{9}{32}, \\
\mathrm{AUC}\bigl(g(s)\bigr) &= \mathrm{AUC}(s) \qquad \text{for every strictly increasing } g.
\end{aligned}
$$

A low AUC can therefore still carry ranking signal if the score orientation was accidentally inverted, but silently flipping a score's sign after inspecting final held-out results is a selection step that must be disclosed and re-evaluated on fresh data.

## Discrimination is not calibration

**Discrimination** concerns whether positive units tend to receive higher scores than negative units. **Calibration** concerns whether records assigned a predicted probability such as $0.7$ actually experience event frequency near $0.7$ in the target evaluation population. Because $\mathrm{AUC}(g(s)) = \mathrm{AUC}(s)$ for every strictly increasing map $g$ (such as $2s$, $s^3$, or a logit transform), ROC and AUC stay completely invariant even if the numerical scores become wildly miscalibrated or a fixed numeric threshold shifts drastically.

AUC also does not choose an operating threshold. At $t = 0.8$ in our balanced table ($\pi = P/(P + N) = 0.50$), the positive predictive value (precision) is

$$
\mathrm{PPV}(t) = \frac{\mathrm{TP}(t)}{\mathrm{TP}(t) + \mathrm{FP}(t)} = \frac{\pi\,\mathrm{TPR}(t)}{\pi\,\mathrm{TPR}(t) + (1 - \pi)\,\mathrm{FPR}(t)}, \qquad \mathrm{PPV}(0.8) = \frac{2}{2 + 1} = \frac{2}{3} \approx 0.667.
$$

Crucially, $\mathrm{PPV}(t)$ shifts sharply whenever prevalence $\pi$ changes, even if $\mathrm{TPR}(t)$ and $\mathrm{FPR}(t)$ remain fixed; the base-rate distinction in [lesson 14](14-base-rates-positive-predictive-value-and-replication.md) remains essential. Decision costs matter as well: under misclassification costs $c_{\mathrm{FN}}$ for a missed positive and $c_{\mathrm{FP}}$ for a false positive, expected cost per unit is

$$
E[\text{Cost}(t)] = c_{\mathrm{FN}}\,\pi\,\bigl(1 - \mathrm{TPR}(t)\bigr) + c_{\mathrm{FP}}\,(1 - \pi)\,\mathrm{FPR}(t).
$$

Minimizing expected cost requires both prevalence $\pi$ and the relative cost ratio $c_{\mathrm{FN}} / c_{\mathrm{FP}}$—neither of which is determined by maximizing AUC or picking a visually appealing corner on the ROC curve.

## Keep selection separate from final held-out evaluation

Suppose researchers compare score models on a bioprinting simulation and try several thresholds. Every comparison on a dataset can inform selection. Once the model and threshold have been chosen using development data, evaluate that frozen rule on a held-out set not used for those choices. If the held-out results prompt another model tweak or threshold change, that set has entered selection and is no longer an untouched final evaluation. A new independent evaluation set is then required for an unbiased assessment under the intended design.

Independence follows the unit that must generalize. Multiple frames from one drone flight, repeated wells from one organoid batch, or several edits from one donor are grouped records, not automatically independent held-out units. Keep groups disjoint between development and final evaluation when group-level transfer is the target. [Statistics lesson 9](09-variability-technical-error-and-pseudoreplication.md) develops dependent/paired-unit reasoning; the programming link above addresses grouped splitting mechanics. Splitting rows while the same group appears on both sides leaks shared group information.

Finally, held-out does not mean universally transferable. A rule evaluated on one synthetic monitoring scenario need not transfer to another site, instrument, donor mix, prevalence, or future time. Small tables cannot establish transfer. Report the evaluation units, grouping, prevalence, threshold, selection history, and target scenario alongside ROC and AUC.

## Common mistakes

- Resolving tied scores in an arbitrary row order to manufacture extra ROC vertices.
- Computing pair concordance without half credit ($1/2$) for positive/negative ties.
- Reporting AUC as accuracy, calibration, PPV, or a chosen operating threshold.
- Assuming reversing scores leaves AUC unchanged rather than transforming it to $1 - \mathrm{AUC}$ when ties are handled consistently.
- Tuning on the final held-out set and still describing the result as untouched evaluation.
- Splitting correlated frames across development and evaluation, or transferring a threshold to a new scenario without evidence.

## Limits and comparator scope

This lesson covers empirical binary ROC geometry and pair concordance only. Confidence intervals for AUC, partial AUC, multi-class extensions, calibration-model fitting, cost curves, and formal decision analysis remain outside scope. The numeric examples are exact for the displayed synthetic tables and imply no real performance or clinical benefit.

The University of South Carolina [STAT 205 Fall 2011 syllabus and schedule](https://people.stat.sc.edu/hansont/stat205/SyllabusF11.pdf) lists sensitivity, specificity and ROC curves on December 1; those rows were re-read on 2026-11-28. The MIT OpenCourseWare [18.05 Spring 2022 syllabus](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/pages/syllabus/) and [calendar](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/pages/calendar/), re-read on the same date, do not list ROC sessions. These are link-only comparisons. All wording, tables, calculations, and practice are original and AI-assisted; no comparator prose, questions, figures, notes, or data were imported.
