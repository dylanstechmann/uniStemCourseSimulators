# Categorical outcomes: proportions, 2 × 2 tables and confounding

Many outcomes are counts of yes or no: whether a mouse developed a lesion, whether a culture was contaminated, or whether a patient responded. Comparing two groups on such an outcome means comparing proportions. This lesson sets out the $2 \times 2$ table, three ways of measuring the difference (risk difference, risk ratio, and odds ratio), Pearson's $\chi^2$ test and Fisher's exact test, and what happens when a third confounding variable is ignored. All data are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Arrange binary outcomes for two groups in a $2 \times 2$ table and compute the risk difference, risk ratio and odds ratio, with a confidence interval for the odds ratio.
2. Compute expected counts and the Pearson $\chi^2$ statistic for independence, and state when it is unreliable.
3. Compute an exact $p$-value with Fisher's test from the hypergeometric distribution for a small table.
4. Recognize Simpson's paradox, and combine strata with the Mantel–Haenszel odds ratio.

## The $2 \times 2$ table and three measures

In a synthetic study, $n_1 = 40$ aged mice receive a treatment and $n_2 = 40$ receive vehicle, and lesions are counted at the end:

| Group | Lesion | No lesion | Total |
| --- | ---: | ---: | ---: |
| Treated | $a = 12$ | $b = 28$ | $n_1 = 40$ |
| Vehicle | $c = 24$ | $d = 16$ | $n_2 = 40$ |
| Total | $36$ | $44$ | $N = 80$ |

The sample risks (proportions) are $\hat{p}_1 = a/n_1 = 12/40 = 0.30$ and $\hat{p}_2 = c/n_2 = 24/40 = 0.60$. Comparing the two groups on the risk scale gives the **risk difference** ($\mathrm{RD}$) with its Wald standard error and approximate $95\%$ confidence interval, and the **risk ratio** ($\mathrm{RR}$):

$$
\begin{aligned}
\widehat{\mathrm{RD}} &= \hat{p}_1 - \hat{p}_2 = 0.30 - 0.60 = -0.30, \\
\operatorname{SE}(\widehat{\mathrm{RD}}) &= \sqrt{\frac{\hat{p}_1(1 - \hat{p}_1)}{n_1} + \frac{\hat{p}_2(1 - \hat{p}_2)}{n_2}} = \sqrt{\frac{0.30(0.70)}{40} + \frac{0.60(0.40)}{40}} \approx 0.106, \\
\operatorname{CI}_{0.95}(\mathrm{RD}) &= -0.30 \pm 1.96(0.106) \approx (-0.51,\; -0.09), \\
\widehat{\mathrm{RR}} &= \frac{\hat{p}_1}{\hat{p}_2} = \frac{0.30}{0.60} = 0.50.
\end{aligned}
$$

Thus the treatment shows thirty fewer lesions per hundred mice ($-0.51$ to $-0.09$), or half the risk ($\widehat{\mathrm{RR}} = 0.50$). On the odds scale, the lesion odds are $12/28 \approx 0.43$ with treatment and $24/16 = 1.50$ with vehicle. The **odds ratio** ($\mathrm{OR}$) and its Woolf log-scale standard error and $95\%$ confidence interval are

$$
\begin{aligned}
\widehat{\mathrm{OR}} &= \frac{a/b}{c/d} = \frac{ad}{bc} = \frac{12 \times 16}{28 \times 24} = \frac{192}{672} = \frac{2}{7} \approx 0.286, \\
\operatorname{SE}(\ln \widehat{\mathrm{OR}}) &= \sqrt{\frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{1}{d}} = \sqrt{\frac{1}{12} + \frac{1}{28} + \frac{1}{24} + \frac{1}{16}} \approx 0.472, \\
\operatorname{CI}_{0.95}(\mathrm{OR}) &= \exp\!\bigl(\ln(0.286) \pm 1.96 \times 0.472\bigr) = [0.113,\; 0.721].
\end{aligned}
$$

The interval $0.113$ to $0.721$ excludes $1$, the value corresponding to no association. Note the exact algebraic relation linking the odds ratio and risk ratio:

$$
\mathrm{OR} = \frac{p_1 / (1 - p_1)}{p_2 / (1 - p_2)} = \mathrm{RR}\cdot\frac{1 - p_2}{1 - p_1}.
$$

Consequently, $\mathrm{OR} \approx \mathrm{RR}$ only when the outcome is rare ($p_1, p_2 \ll 1$, so $(1 - p_2)/(1 - p_1) \approx 1$). Here the outcome is common, so $\widehat{\mathrm{OR}} = 0.286$ is substantially farther from $1$ than $\widehat{\mathrm{RR}} = 0.50$ and must not be described as a risk ratio. Odds ratios remain widely used because logistic regression and case-control studies directly estimate them.

## The $\chi^2$ test of independence

Under the null hypothesis that treatment and outcome are independent, each cell's expected count is $E_{ij} = (\text{row } i\text{ total})(\text{column } j\text{ total}) / N$: here $40 \times 36 / 80 = 18$ lesions and $40 \times 44 / 80 = 22$ non-lesions in each group. Pearson's $\chi^2$ statistic compares observed ($O$) and expected ($E$) counts across all four cells:

$$
\begin{aligned}
\chi^2 &= \sum_{i,j} \frac{(O_{ij} - E_{ij})^2}{E_{ij}} = \frac{(12 - 18)^2}{18} + \frac{(28 - 22)^2}{22} + \frac{(24 - 18)^2}{18} + \frac{(16 - 22)^2}{22} \\
&= 2.000 + 1.636 + 2.000 + 1.636 = \frac{80}{11} \approx 7.27.
\end{aligned}
$$

A $2 \times 2$ table has $\mathrm{df} = (2 - 1)(2 - 1) = 1$ degree of freedom. On $1$ degree of freedom, a $\chi^2_1$ random variable is the square of a standard normal variable $Z^2$, so the exact two-sided asymptotic $p$-value is

$$
p = P(\chi^2_1 \ge 7.27) = \operatorname{erfc}\!\left(\sqrt{\frac{\chi^2}{2}}\right) \approx 0.0070.
$$

The $\chi^2$ reference distribution is a large-sample approximation that requires adequate expected cell counts. A common rule requires every expected count $E_{ij} \ge 5$; when that condition fails, use an exact test.

## Fisher's exact test

Suppose a small pilot finds a lesion in $1$ of $8$ treated mice and $6$ of $8$ vehicle mice ($7$ total lesions among $16$ mice). The expected lesion count per group is $8 \times 7 / 16 = 3.5 < 5$, so the $\chi^2$ approximation is unreliable. **Fisher's exact test** conditions on all four marginal totals ($8, 8$ rows; $7, 9$ columns). Under independence, the upper-left cell count $X$ follows a hypergeometric distribution:

$$
\begin{aligned}
P(X = x) &= \frac{\binom{7}{x}\binom{9}{8 - x}}{\binom{16}{8}}, \qquad x \in \{0, 1, \dots, 7\}, \\
P(X = 1) &= \frac{\binom{7}{1}\binom{9}{7}}{\binom{16}{8}} = \frac{7 \times 36}{12{,}870} \approx 0.0196, \\
P(X = 0) &= \frac{\binom{7}{0}\binom{9}{8}}{\binom{16}{8}} = \frac{1 \times 9}{12{,}870} \approx 0.0007, \\
p_{\text{one-sided}} &= P(X \le 1) = 0.0196 + 0.0007 = 0.0203, \\
p_{\text{two-sided}} &= \sum_{x:\, P(X=x) \le P(X=1)} P(X = x) = P(X \in \{0, 1, 6, 7\}) = 2(0.0203) = 0.0406.
\end{aligned}
$$

Here the two-sided $p$-value sums all tables no more probable than the observed table, adding the symmetric mirror-image tables $X = 6$ and $X = 7$ to obtain $p = 0.0406$.

## Simpson's paradox and stratification

A third variable can reverse an apparent association when ignored. In a synthetic observational dataset, a drug is prescribed far more often in severe cases, and disease severity strongly affects improvement:

| Stratum | Drug improved | Placebo improved | Stratum odds ratio |
| --- | --- | --- | ---: |
| Mild | $81/87 = 93.1\%$ | $234/270 = 86.7\%$ | $2.08$ |
| Severe | $192/263 = 73.0\%$ | $55/80 = 68.8\%$ | $1.23$ |
| Pooled | $273/350 = 78.0\%$ | $289/350 = 82.6\%$ | $0.75$ |

The drug shows a higher improvement proportion inside *both* strata ($93.1\% > 86.7\%$ in Mild; $73.0\% > 68.8\%$ in Severe), yet a *lower* proportion in the pooled table ($78.0\% < 82.6\%$, pooled $\widehat{\mathrm{OR}} = 0.75$), because most drug-treated cases are severe. Severity is a **confounder**: associated with both treatment assignment and outcome.

The **Mantel–Haenszel estimator** combines the $K$ stratified $2 \times 2$ tables $(a_k, b_k, c_k, d_k)$ with stratum totals $n_k = a_k + b_k + c_k + d_k$ into a single confounder-adjusted odds ratio:

$$
\begin{aligned}
\widehat{\mathrm{OR}}_{\mathrm{MH}} &= \frac{\sum_{k=1}^{K} \dfrac{a_k d_k}{n_k}}{\sum_{k=1}^{K} \dfrac{b_k c_k}{n_k}} = \frac{\dfrac{81 \times 36}{357} + \dfrac{192 \times 25}{343}}{\dfrac{6 \times 234}{357} + \dfrac{71 \times 55}{343}} = \frac{8.168 + 13.994}{3.933 + 11.385} = \frac{22.162}{15.318} \approx 1.45.
\end{aligned}
$$

The Mantel–Haenszel estimate weights strata by precision and is appropriate when stratum odds ratios are broadly similar; when stratum odds ratios differ markedly (effect modification), report them separately. Randomization prevents systematic baseline confounding in experiments, which is why randomized designs are preferred over observational pooling.

## Common mistakes

- Reporting an odds ratio as if it were a risk ratio when the outcome is common.
- Using Pearson's $\chi^2$ test when expected cell counts fall well below $5$.
- Building a $2 \times 2$ table from repeated subsamples when the independent unit is the animal or culture, which is the pseudoreplication of the [nested-designs lab](../labs/01-pseudoreplication-and-nested-designs.md).
- Pooling across a confounder and reading the pooled association as causal.
- Computing a confidence interval for an odds ratio symmetrically on the ratio scale instead of on the log-odds-ratio scale.

## Worked example

**Problem.** In a synthetic screen, $9$ of $60$ treated cultures and $21$ of $60$ control cultures became contaminated. Compute the risk ratio, odds ratio, and Pearson $\chi^2$ statistic, and decide whether the $\chi^2$ test is appropriate.

$$
\begin{aligned}
\hat{p}_1 &= \frac{9}{60} = 0.150, \qquad \hat{p}_2 = \frac{21}{60} = 0.350, \qquad \widehat{\mathrm{RR}} = \frac{0.150}{0.350} = \frac{3}{7} \approx 0.429, \\
\widehat{\mathrm{OR}} &= \frac{9 \times 39}{51 \times 21} = \frac{351}{1{,}071} \approx 0.328, \\
E_{\text{contam}} &= \frac{60 \times 30}{120} = 15, \qquad E_{\text{clean}} = \frac{60 \times 90}{120} = 45 \qquad (\text{all } E_{ij} \ge 5), \\
\chi^2 &= \frac{(9 - 15)^2}{15} + \frac{(51 - 45)^2}{45} + \frac{(21 - 15)^2}{15} + \frac{(39 - 45)^2}{45} \\
&= 2.40 + 0.80 + 2.40 + 0.80 = 6.40 \qquad (\mathrm{df} = 1,\;\; p = 0.011).
\end{aligned}
$$

**Step 1: risks.** $\hat{p}_1 = 0.150$, $\hat{p}_2 = 0.350$, giving $\widehat{\mathrm{RR}} = 0.429$.

**Step 2: odds ratio.** $(9 \times 39)/(51 \times 21) = 351/1{,}071 \approx 0.328$.

**Step 3: expected counts.** Contaminated: $15$ per group; clean: $45$ per group. Every expected count exceeds $5$, so the $\chi^2$ approximation is appropriate.

**Step 4: $\chi^2$ test.** $\chi^2 = 6.40$ on $1$ degree of freedom, giving $p = 0.011$.

## Limits of this lesson

All data are synthetic. Continuity corrections, exact confidence intervals for proportions, contingency tables larger than $2 \times 2$, McNemar's test for paired binary data, tests of homogeneity of odds ratios, and logistic regression are not covered here.
