# Comparing several groups: one-way analysis of variance

A dose–response experiment, a comparison of three culture media, or a test of four donor lines all compare more than two groups. Running a separate $t$-test for every pair inflates the chance of a false positive and ignores variance information shared across groups. **One-way analysis of variance (ANOVA)** asks one omnibus question first: is there more variation among the group means than within-group variability alone would produce by chance? This lesson builds the ANOVA table from first principles, interprets its $F$ statistic and $\eta^2$, and follows a significant $F$ with planned comparisons. All data are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Partition the total variation into between-group and within-group sums of squares, and compute the mean squares, the $F$ statistic and its degrees of freedom.
2. State the null hypothesis of one-way ANOVA and its assumptions, and interpret $\eta^2$ as an effect size.
3. Explain why separate pairwise $t$ tests inflate the family-wise error rate, and compute pairwise comparisons that use the pooled within-group variance with a Bonferroni adjustment.
4. Compute an ANOVA from group means, standard deviations and sizes alone.

## Partitioning variation

Suppose $N = 18$ independent cultures are randomized across $k = 3$ conditions—vehicle, low dose, and high dose—with $n_j = 6$ cultures per group, and a viability index $y_{ij}$ is measured:

| Group | Values | Group mean $\bar{y}_j$ |
| --- | --- | ---: |
| Vehicle | $48, 52, 50, 55, 47, 48$ | $50.0$ |
| Low dose | $53, 58, 51, 57, 55, 56$ | $55.0$ |
| High dose | $60, 57, 63, 59, 62, 59$ | $60.0$ |

The grand mean is $\bar{y} = 55.0$. Splitting each observation's deviation from $\bar{y}$ as $y_{ij} - \bar{y} = (\bar{y}_j - \bar{y}) + (y_{ij} - \bar{y}_j)$ and squaring yields the fundamental **ANOVA sum-of-squares identity** (the cross-product vanishes because $\sum_{i=1}^{n_j} (y_{ij} - \bar{y}_j) = 0$ inside every group $j$):

$$
\underbrace{\sum_{j=1}^{k}\sum_{i=1}^{n_j} (y_{ij} - \bar{y})^2}_{\mathrm{SS}_{\text{total}}} = \underbrace{\sum_{j=1}^{k} n_j (\bar{y}_j - \bar{y})^2}_{\mathrm{SS}_B\text{ (between)}} + \underbrace{\sum_{j=1}^{k}\sum_{i=1}^{n_j} (y_{ij} - \bar{y}_j)^2}_{\mathrm{SS}_W\text{ (within)}}.
$$

Evaluating the two components on the $18$ synthetic viability measurements (with $\mathrm{df}_B = k - 1 = 2$ and $\mathrm{df}_W = N - k = 15$):

$$
\begin{aligned}
\mathrm{SS}_B &= \sum_{j=1}^{3} n_j(\bar{y}_j - \bar{y})^2 = 6(-5)^2 + 6(0)^2 + 6(5)^2 = 150 + 0 + 150 = 300, \\
\mathrm{SS}_W &= \sum_{j=1}^{3}\sum_{i=1}^{6}(y_{ij} - \bar{y}_j)^2 = 46 + 34 + 24 = 104, \\
\mathrm{SS}_{\text{total}} &= 300 + 104 = 404 \qquad (\mathrm{df}_{\text{total}} = N - 1 = 17).
\end{aligned}
$$

| Source | $\mathrm{SS}$ | $\mathrm{df}$ | Mean square ($\mathrm{MS}$) | $F$ |
| --- | ---: | ---: | ---: | ---: |
| Between | $300$ | $2$ | $150.0$ | $21.6$ |
| Within | $104$ | $15$ | $6.93$ | |
| Total | $404$ | $17$ | | |

Dividing each sum of squares by its degrees of freedom gives the mean squares $\mathrm{MS}_B = \mathrm{SS}_B/(k - 1)$ and $\mathrm{MS}_W = \mathrm{SS}_W/(N - k)$. The within-group mean square $\mathrm{MS}_W = 104/15 \approx 6.93$ is the pooled variance estimator across all $k$ groups—the direct multi-group generalization of the pooled variance in the [two-group lesson](10-comparing-two-groups-t-tests-and-pairing.md). Under $H_0: \mu_1 = \mu_2 = \mu_3$, both $\mathrm{MS}_B$ and $\mathrm{MS}_W$ have expectation $\sigma^2$, so their ratio $F = \mathrm{MS}_B/\mathrm{MS}_W$ follows an $F_{k-1,\,N-k}$ distribution centered near $1$. Here the $F$ statistic and the proportion-of-variance effect size $\eta^2$ are

$$
\begin{aligned}
\mathrm{MS}_B &= \frac{300}{2} = 150.0, \qquad \mathrm{MS}_W = \frac{104}{15} \approx 6.933, \\
F &= \frac{\mathrm{MS}_B}{\mathrm{MS}_W} = \frac{150.0}{6.933} \approx 21.6 \qquad (\mathrm{df} = (2, 15),\;\; p = 3.8 \times 10^{-5}), \\
\eta^2 &= \frac{\mathrm{SS}_B}{\mathrm{SS}_{\text{total}}} = \frac{300}{404} \approx 0.743.
\end{aligned}
$$

Roughly $74.3\%$ of the total sum of squares in these synthetic data lies between groups.

## What a significant $F$ does and does not say

The omnibus null hypothesis is $H_0: \mu_1 = \mu_2 = \dots = \mu_k$; the alternative $H_A$ asserts only that *at least one* pair of group means differs. A large $F$ does not identify which groups differ. Standard one-way ANOVA assumes independent observations (one per culture, not repeated measurements from the same well), approximately normal within-group errors, and homogeneous group variances ($\sigma_1^2 = \dots = \sigma_k^2$). With balanced group sizes, the $F$ test is reasonably robust to modest departures from normality or equal variance; when group variances differ sharply—especially with unequal $n_j$—Welch's heteroscedastic ANOVA is safer.

## Following up without inflating error

Running all $\binom{3}{2} = 3$ pairwise $t$-tests at $\alpha = 0.05$ under independent true nulls inflates the family-wise error rate as in the [multiple-testing lesson](07-multiple-testing-and-false-discovery-rate.md). Better follow-up contrasts pool information through $\mathrm{MS}_W$ (gaining $\mathrm{df}_W = N - k = 15$ degrees of freedom instead of only $n_i + n_j - 2 = 10$) and apply an explicit multiplicity adjustment:

$$
\begin{aligned}
\operatorname{FWER}_{3\text{ pairs}} &= 1 - 0.95^3 \approx 0.143, \\
\operatorname{SE}_{\text{pair}} &= \sqrt{\mathrm{MS}_W\!\left(\frac{1}{n_i} + \frac{1}{n_j}\right)} = \sqrt{6.933\!\left(\frac{1}{6} + \frac{1}{6}\right)} \approx 1.52 \qquad (\mathrm{df} = 15), \\
\text{High vs. Vehicle:} &\quad t = \frac{60.0 - 50.0}{1.52} \approx 6.58 \qquad (p = 8.8 \times 10^{-6},\;\; p_{\text{Bonf}} = 2.6 \times 10^{-5}), \\
\text{Low vs. Vehicle / High vs. Low:} &\quad t = \frac{5.0}{1.52} \approx 3.29 \qquad (p = 0.0050,\;\; p_{\text{Bonf}} = 3 \times 0.0050 = 0.015).
\end{aligned}
$$

With a Bonferroni adjustment for $3$ comparisons, all three differences remain below $0.05$. Tukey's honestly significant difference (HSD) procedure, tailored specifically to all pairwise comparisons using the Studentized range distribution, is a standard less-conservative alternative. A contrast pre-specified before seeing the data (such as high dose versus vehicle) carries stronger confirmatory weight than post-hoc comparisons chosen after inspecting the group means.

## ANOVA from summary statistics

Published papers often report only group sizes $n_j$, sample means $\bar{y}_j$, and sample standard deviations $s_j$ (or variances $s_j^2$). Those sufficient statistics reconstruct the entire one-way ANOVA table exactly because $\sum_{i=1}^{n_j} (y_{ij} - \bar{y}_j)^2 = (n_j - 1)s_j^2$:

$$
\begin{aligned}
N &= \sum_{j=1}^{k} n_j, \qquad \bar{y} = \frac{1}{N}\sum_{j=1}^{k} n_j \bar{y}_j, \\
\mathrm{SS}_B &= \sum_{j=1}^{k} n_j (\bar{y}_j - \bar{y})^2, \qquad \mathrm{SS}_W = \sum_{j=1}^{k} (n_j - 1) s_j^2.
\end{aligned}
$$

## Common mistakes

- Running every unadjusted pairwise $t$-test and reporting only the significant ones.
- Treating replicate wells from one culture as independent observations.
- Concluding from a significant omnibus $F$ that *every* group differs from every other group.
- Reading a non-significant $F$ as proof that all group means are equal; see the [power lesson](11-power-sample-size-and-small-studies.md).
- Using unordered one-way ANOVA when groups represent ordered concentrations and a dose–response trend is the primary scientific question; regression on concentration tests that trend directly.

## Worked example

**Problem.** Four culture media ($k = 4$) are each tested on $n_j = 5$ independent cultures ($N = 20$). The sample means are $10.0, 12.0, 13.0, 15.0$, with sample variances $s_j^2 = 4.0, 5.0, 3.0, 4.0$. Build the ANOVA table and compute $F$.

$$
\begin{aligned}
\bar{y} &= \frac{10.0 + 12.0 + 13.0 + 15.0}{4} = 12.5, \\
\mathrm{SS}_B &= 5\bigl[(-2.5)^2 + (-0.5)^2 + (0.5)^2 + (2.5)^2\bigr] = 5(13.0) = 65.0 \qquad (\mathrm{df}_B = 3,\;\; \mathrm{MS}_B = \frac{65.0}{3} \approx 21.7), \\
\mathrm{SS}_W &= 4(4.0 + 5.0 + 3.0 + 4.0) = 4(16.0) = 64.0 \qquad (\mathrm{df}_W = 20 - 4 = 16,\;\; \mathrm{MS}_W = \frac{64.0}{16} = 4.00), \\
F &= \frac{\mathrm{MS}_B}{\mathrm{MS}_W} = \frac{21.7}{4.00} = 5.42 \qquad (\mathrm{df} = (3, 16),\;\; p = 0.0092).
\end{aligned}
$$

**Step 1: grand mean.** With balanced sizes $n_j = 5$, $\bar{y} = 12.5$.

**Step 2: between groups.** $\mathrm{SS}_B = 65.0$ on $3$ degrees of freedom, so $\mathrm{MS}_B = 21.7$.

**Step 3: within groups.** $\mathrm{SS}_W = 64.0$ on $16$ degrees of freedom, so $\mathrm{MS}_W = 4.00$.

**Step 4: $F$ test.** $F = 5.42$ on $(3, 16)$ degrees of freedom ($p = 0.0092$). At least one medium differs; pre-specified follow-up comparisons identify which pairs differ.

## Limits of this lesson

All data are synthetic. Two-way and repeated-measures ANOVA, random-effects models, Tukey's HSD distribution in detail, Welch's ANOVA, rank-based alternatives such as the Kruskal–Wallis test, and the general linear-model (regression) formulation of ANOVA are not covered.
