# Sources of variability: biological variation, technical error and the standard error

Two experiments can both produce twelve numbers and yet contain very different amounts of information. If twelve numbers come from twelve independent animals, they say a lot about animals in general. If they are three readings from each of four animals, they say much less, because readings from the same animal share that animal's biology. Statistical inference works only when its unit of analysis matches the unit that could vary independently. This lesson separates the two main sources of variation in a measurement, shows how each enters the standard error of a mean, quantifies how badly a naive analysis can overstate precision when nested readings are treated as independent, and answers the practical question of where to spend replication effort. All values are in arbitrary units.

## Learning objectives

By the end of this lesson, you should be able to:

1. Distinguish biological variation from technical (measurement) error and estimate the technical error from replicate measurements.
2. Compute the standard error of a mean for nested data, the intraclass correlation and the effective sample size.
3. Evaluate how replication should be allocated between independent biological units and repeated measurements, and what a naive analysis overstates.

## Two kinds of variation

A measurement on a sample varies for two different reasons.

- **Biological (between-unit) variation** is real difference among the units being studied: animals, donors, or cultures prepared on different days. It is what a conclusion about a population must account for.
- **Technical (measurement) error** is the scatter you get when the same unit is measured again: pipetting, instrument noise, or plate position. It carries no information about other units.

A simple two-level random-effects model writes reading $j \in \{1, \dots, k\}$ on biological unit $i \in \{1, \dots, n\}$ as

$$
y_{ij} = \mu + b_i + e_{ij}, \qquad b_i \sim (0,\, \sigma_b^2), \qquad e_{ij} \sim (0,\, \sigma_t^2),
$$

where $b_i$ is unit $i$'s biological deviation from the population mean $\mu$ (standard deviation $\sigma_b$) and $e_{ij}$ is the independent technical measurement error (standard deviation $\sigma_t$). Readings from the same unit share $b_i$ and differ only through $e_{ij}$; readings from different units differ through both $b_i$ and $e_{ij}$.

**Estimating technical error.** Measure each of several samples twice. Taking the within-unit difference $d_i = y_{i1} - y_{i2}$ cancels the shared biological effect $b_i$ and leaves only the difference of two independent errors:

$$
\begin{aligned}
d_i &= y_{i1} - y_{i2} = (\mu + b_i + e_{i1}) - (\mu + b_i + e_{i2}) = e_{i1} - e_{i2}, \\
\operatorname{Var}(d_i) &= \operatorname{Var}(e_{i1}) + \operatorname{Var}(e_{i2}) = 2\sigma_t^2 \implies \operatorname{SD}(d_i) = \sqrt{2}\,\sigma_t, \\
\hat{\sigma}_t &= \frac{s_d}{\sqrt{2}} = \frac{7.07}{\sqrt{2}} \approx 5.0.
\end{aligned}
$$

## The standard error with nested readings

Suppose $n$ independent units are each measured $k$ times and the unit means $\bar{y}_{i\cdot} = \mu + b_i + \bar{e}_{i\cdot}$ are averaged into the grand mean $\bar{y}_{\cdot\cdot} = \frac{1}{n}\sum_{i=1}^n \bar{y}_{i\cdot}$. Because $\bar{b}$ averages $n$ independent biological deviations while $\bar{e}_{\cdot\cdot}$ averages $nk$ independent technical errors, averaging $k$ readings per unit reduces only the technical variance component:

$$
\operatorname{Var}(\bar{y}_{\cdot\cdot}) = \frac{\sigma_b^2}{n} + \frac{\sigma_t^2}{nk}, \qquad \operatorname{SE}(\bar{y}_{\cdot\cdot}) = \sqrt{\frac{\sigma_b^2}{n} + \frac{\sigma_t^2}{nk}}.
$$

**Synthetic values:** $\sigma_b = 10$ ($\sigma_b^2 = 100$) and $\sigma_t = 5$ ($\sigma_t^2 = 25$). Evaluating three allocation designs gives

$$
\begin{aligned}
\text{Baseline } (n = 4,\, k = 1): &\quad \operatorname{SE} = \sqrt{\frac{100}{4} + \frac{25}{4}} = \sqrt{31.25} \approx 5.59, \\
\text{More readings } (n = 4,\, k = 3): &\quad \operatorname{SE} = \sqrt{\frac{100}{4} + \frac{25}{12}} = \sqrt{27.083} \approx 5.20, \\
\text{More animals } (n = 12,\, k = 1): &\quad \operatorname{SE} = \sqrt{\frac{100}{12} + \frac{25}{12}} = \sqrt{10.417} \approx 3.23.
\end{aligned}
$$

| Design | Animals $n$ | Readings per animal $k$ | Standard error |
|---|---:|---:|---:|
| Baseline | 4 | 1 | 5.59 |
| More readings | 4 | 3 | 5.20 |
| More animals | 12 | 1 | 3.23 |

Tripling the readings per animal lowers the standard error by only $7\%$, because it shrinks only the $\sigma_t^2/(nk)$ term while the dominant $\sigma_b^2/n$ term is untouched. Tripling the number of animals lowers the standard error by $42\%$. Beyond a small number of replicates per unit, further technical replication adds almost nothing, while each additional independent unit directly shrinks both terms.

## What a naive analysis overstates

Suppose the $4$ animals $\times$ $3$ readings are analyzed as $N = nk = 12$ independent observations. The total standard deviation of a single reading is $\sigma_{\text{total}} = \sqrt{\sigma_b^2 + \sigma_t^2}$, so the naive formula understates the true standard error:

$$
\begin{aligned}
\sigma_{\text{total}} &= \sqrt{\sigma_b^2 + \sigma_t^2} = \sqrt{100 + 25} = \sqrt{125} \approx 11.18, \\
\operatorname{SE}_{\text{naive}} &= \frac{\sigma_{\text{total}}}{\sqrt{nk}} = \frac{11.18}{\sqrt{12}} \approx 3.23, \\
\frac{\operatorname{SE}_{\text{correct}}}{\operatorname{SE}_{\text{naive}}} &= \frac{5.20}{3.23} \approx 1.61.
\end{aligned}
$$

The correct standard error ($5.20$) is $1.61$ times larger than the naive value ($3.23$). The naive analysis reports a precision that belongs to $12$ independent animals, not $4$. Confidence intervals become too narrow and $p$-values become artificially small. This error is called **pseudoreplication**.

Two dimensionless summaries quantify clustering and its impact on precision:

$$
\begin{aligned}
\mathrm{ICC} &= \frac{\sigma_b^2}{\sigma_b^2 + \sigma_t^2} = \frac{100}{100 + 25} = 0.80, \\
R_k &= \frac{\sigma_b^2}{\sigma_b^2 + \sigma_t^2 / k} = \frac{100}{100 + 25/3} = \frac{12}{13} \approx 0.923 \;\; (92\%), \\
\mathrm{DEFF} &= \frac{\operatorname{Var}(\bar{y}_{\cdot\cdot})}{\sigma_{\text{total}}^2 / (nk)} = 1 + (k - 1)\,\mathrm{ICC} = 1 + 2(0.80) = 2.6, \\
n_{\text{eff}} &= \frac{nk}{\mathrm{DEFF}} = \frac{12}{2.6} \approx 4.6\text{ independent observations}.
\end{aligned}
$$

- The **intraclass correlation** ($\mathrm{ICC} = 0.80$) is the share of total variance that lies between units, and also the correlation between two readings on the same unit. It equals the **reliability** of a single reading ($80\%$ real between-unit signal); averaging $k = 3$ readings raises unit-mean reliability to $R_3 \approx 92\%$.
- The **design effect** ($\mathrm{DEFF} = 2.6$) inflates the true variance of the grand mean relative to simple random sampling, so the $12$ correlated readings carry the information of only $n_{\text{eff}} \approx 4.6$ independent observations—close to the $4$ actual animals. Notice also that $\sqrt{\mathrm{DEFF}} = \sqrt{2.6} \approx 1.61$, matching the exact standard-error inflation ratio above.

## Allocating replication

The practical question is which variance component dominates. When $\sigma_b$ is large relative to $\sigma_t$, as here, invest in more independent units. When measurement error is large and units are scarce or expensive, technical replicates per unit are valuable up to the point where $\sigma_t^2/k$ is small relative to $\sigma_b^2$. Solving $\operatorname{SE}(\bar{y}_{\cdot\cdot}) = \operatorname{SE}_{\text{target}}$ for $n$ at fixed $k$ gives

$$
n = \frac{\sigma_b^2 + \sigma_t^2/k}{\operatorname{SE}_{\text{target}}^2} = \frac{100 + 25/3}{3.0^2} = \frac{108.33}{9} \approx 12.04 \approx 12\text{ animals}
$$

for $k = 3$ and target standard error $3.0$. The calculation always uses the unit that varies independently: for a mouse experiment, the mouse; for cell culture, the independent culture or day; for a human study, the person.

## Where this matters

- A pilot with three technical replicates per sample has the biological sample size of the number of samples, not three times that number.
- Wells in one plate, images from one well, and sections from one animal are nested; analyzing them as independent inflates confidence.
- The right analysis averages within units first (or fits a linear mixed model with unit as a random effect) and carries the number of independent units into the inference.

## Extension: paired summaries with unequal coverage

A team compares two image-analysis methods on archived calibration objects. The objects are the units for this question. Multiple frames of one object are repeated readings, and the same frames within each object are to be used for both methods. Every number in this exercise is invented. The study asks how the two algorithms differ on these records.

Suppose the predeclared list has three objects. The table gives the means over matched frames in each object. Object C has baseline frames but no usable comparison frames, so there is no within-object mean difference for that object.

| Object | Matched frames $m_i$ | Mean A on matched frames | Mean B on matched frames |
| --- | ---: | ---: | ---: |
| A | 9 | 10 | 15 |
| B | 1 | 10 | 9 |
| C | 0 | unavailable | unavailable |

Declare the estimand before choosing weights. Writing the within-object difference as $d_i = \bar{B}_i - \bar{A}_i$ (so $d_A = 15 - 10 = +5$ and $d_B = 9 - 10 = -1$), the equal-weight object mean and the frame-weighted mean over the $2$ covered objects are

$$
\begin{aligned}
\bar{d}_{\text{object}} &= \frac{d_A + d_B}{2} = \frac{5 - 1}{2} = 2\text{ score units} \qquad (\text{paired coverage: } 2\text{ of } 3\text{ objects}), \\
\bar{d}_{\text{frame}} &= \frac{m_A d_A + m_B d_B}{m_A + m_B} = \frac{9(5) + 1(-1)}{9 + 1} = \frac{44}{10} = 4.4\text{ score units} \qquad (10\text{ matched frames}).
\end{aligned}
$$

The per-frame average gives $9\times$ more weight to object A than to object B. It answers a frame-weighted question and carries no evidence of ten independent objects. Neither summary tells you C's paired difference.

Suppose a recovered comparison for object C supplies $m_C = 2$ matched frames with means $12$ for A and $6$ for B, giving $d_C = 6 - 12 = -6$. Recomputing both summaries, object coverage, and the frame denominator yields

$$
\begin{aligned}
\bar{d}_{\text{object}}^{\text{(full)}} &= \frac{5 - 1 - 6}{3} = -\frac{2}{3}\text{ score units} \qquad (\text{paired coverage: } 3\text{ of } 3\text{ objects}), \\
\bar{d}_{\text{frame}}^{\text{(full)}} &= \frac{9(5) + 1(-1) + 2(-6)}{9 + 1 + 2} = \frac{45 - 1 - 12}{12} = \frac{32}{12} = \frac{8}{3}\text{ score units} \qquad (12\text{ matched frames}).
\end{aligned}
$$

The opposite signs ($-2/3$ versus $+8/3$) arise purely from different weighting schemes. The sign reversal in the object mean also shows why incomplete coverage ($2$ of $3$ objects) must travel with the first number. The exercise does not specify a sampling process, so a population confidence interval is outside the data given.

For a handoff, name the unit, the planned and covered denominators, the match key, the missing reason, and how each average weights the data. When reviewing an evidence catalog, distinguish absence of a catalog row from a source that explicitly reports an absent result. In a replay panel, pair scenarios by their declared shared template and report the per-scenario differences, preserving the limited scope of the comparison. The [habitat audit lab](../../agriculture-construction-habitats/labs/habitat-audit-lab.md) gives a separate exercise on units that share a fixture. The standard-error model above remains a balanced repeated-measures derivation. This extension develops descriptive reporting for an unequal, incomplete table.

[MIT OCW 18.05, Spring 2022](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/pages/calendar/) supplies a comparison for sampling and inference. This worked table and the coverage exercise are original. They cover descriptive estimates with stated weights, while the comparator includes a broader inference sequence.

## Common mistakes

- Counting technical replicates as biological replicates.
- Trying to reduce the standard error by adding readings per unit when $\sigma_b$ dominates.
- Computing a standard error from all readings pooled as if independent.
- Estimating technical error from different units rather than repeated measurements of the same unit.
- Forgetting the factor $\sqrt{2}$ when converting the standard deviation of paired duplicate differences to a single-reading measurement error $\sigma_t$.
- Treating the $\mathrm{ICC}$ as a fixed property of the instrument, when it also depends on the between-unit variance $\sigma_b^2$ of the population being measured.

## Worked example

**Problem.** Five synthetic animals ($n = 5$) are each measured twice ($k = 2$), with $\sigma_b = 6$ and $\sigma_t = 6$. Compare the correct and naive standard errors of the grand mean, and find the effective sample size.

$$
\begin{aligned}
\operatorname{SE}_{\text{correct}} &= \sqrt{\frac{\sigma_b^2}{n} + \frac{\sigma_t^2}{nk}} = \sqrt{\frac{6^2}{5} + \frac{6^2}{5 \times 2}} = \sqrt{7.2 + 3.6} = \sqrt{10.8} \approx 3.29, \\
\sigma_{\text{total}} &= \sqrt{6^2 + 6^2} = \sqrt{72} \approx 8.49, \qquad \operatorname{SE}_{\text{naive}} = \frac{8.49}{\sqrt{10}} \approx 2.68, \\
\frac{\operatorname{SE}_{\text{correct}}}{\operatorname{SE}_{\text{naive}}} &= \frac{3.29}{2.68} \approx 1.22, \\
\mathrm{ICC} &= \frac{36}{36 + 36} = 0.50, \qquad \mathrm{DEFF} = 1 + (2 - 1)(0.50) = 1.50, \qquad n_{\text{eff}} = \frac{10}{1.50} \approx 6.7.
\end{aligned}
$$

**Step 1: correct standard error.** $\sqrt{6^2/5 + 6^2/(5 \times 2)} = \sqrt{7.2 + 3.6} \approx 3.29$.

**Step 2: naive standard error.** The total standard deviation is $\sqrt{6^2 + 6^2} \approx 8.49$, so the naive standard error is $8.49/\sqrt{10} \approx 2.68$, which is $1.22$ times too small.

**Step 3: clustering.** $\mathrm{ICC} = 36/72 = 0.50$, $\mathrm{DEFF} = 1 + (2 - 1) \times 0.50 = 1.50$, and $n_{\text{eff}} = 10/1.50 \approx 6.7$.

**Step 4: reading the result.** Ten readings carry the information of $6.7$ independent observations; the experiment has five independent animals, and its inference must reflect that.

## Limits of this lesson

All values are synthetic and in arbitrary units. The two-level model assumes equal variances and balanced data; real designs can have more levels (cells within wells within animals within litters), unequal replication, and variances that change with the mean. The lesson explains the logic and does not replace fitting a mixed model.
