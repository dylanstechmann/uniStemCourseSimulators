# Hypothesis tests and multiple comparisons

A hypothesis test compares observed data with a probability model specified under a null hypothesis. It can summarize how unusual the data would be under that model, but it cannot by itself tell us whether a scientific claim is true, whether an effect matters, or whether a study was designed well. Interpret the test together with the question chosen before analysis, the sampling and measurement process, the effect estimate, and the uncertainty around that estimate.

## State the question before calculating

The null hypothesis, $H_0$, describes a reference condition such as no mean difference in a defined population ($\Delta = 0$). An alternative, $H_A$, describes the departures that count as evidence against that reference. A two-sided alternative ($H_A: \Delta \ne 0$) includes deviations in either direction; a one-sided alternative ($H_A: \Delta > 0$ or $H_A: \Delta < 0$) restricts the direction and must be justified before the data are examined. The test statistic $T$ summarizes a feature of the observed data, and its null distribution describes how $T$ varies across repeated samples under $H_0$ and the assumptions of the analysis.

For a two-sided test of a mean difference against the null value $\Delta_0 = 0$, a standard pivotal test statistic scales the estimated difference by its standard error:

$$
H_0: \Delta = 0 \quad \text{vs.} \quad H_A: \Delta \ne 0, \qquad T = \frac{\hat{\Delta} - 0}{\widehat{\operatorname{SE}}(\hat{\Delta})}.
$$

If the null model specifies $\Delta = 0$, a large value of $|T|$ is less compatible with that model. The statistic and reference distribution depend on the design: paired observations call for a paired analysis, independently sampled groups need an independent-group analysis, and nested measurements do not become independent merely because they appear as separate rows. The chosen model should follow the unit randomized or sampled and the target quantity, not the software menu that is easiest to select.

A $p$-value is calculated under $H_0$, the specified analysis plan $\mathcal{M}$, and its model assumptions. It is the probability of obtaining data at least as incompatible with $H_0$ as the observed data, using the chosen test statistic and tail direction:

$$
\begin{aligned}
p_{\text{two-sided}} &= P\!\left(|T| \ge |t_{\text{obs}}| \;\middle|\; H_0,\, \mathcal{M}\right), \\
p_{\text{two-sided}} &\ne P(H_0 \text{ is true} \mid \text{data}).
\end{aligned}
$$

For example, if a prespecified two-sided analysis gives $p = 0.03$, then data this incompatible or more incompatible would occur in about $3\%$ of repetitions under $H_0$ and the model assumptions. It does not mean there is a $3\%$ probability that $H_0$ is true. It also is not the probability that the finding will fail to replicate, a measure of the effect's size, or the chance that the result arose “by chance” without specifying a probability model.

The $p$-value is conditional on choices and assumptions. Changing the outcome, exclusions, stopping rule, transformation, subgroup, or direction after looking at the results changes the procedure $\mathcal{M}$ that produced it. A nominal $p$-value does not account for unreported attempts. Planning the primary outcome, comparison, sample, and analysis before seeing results makes the inferential target clearer; a protocol still cannot fix a biased sample, poor measurement, dependence, or a misspecified model.

## A threshold is a decision rule, not a scientific boundary

If a test uses significance level $\alpha = 0.05$, that threshold is a rule for rejecting $H_0$ in repeated use under the stated procedure. The operating characteristics of a test are defined by its conditional error probabilities under $H_0$ and under a specific alternative $\Delta = \delta$:

$$
\begin{aligned}
\alpha &= P(\text{reject } H_0 \mid H_0 \text{ is true}) \qquad &&\text{(Type I error rate)}, \\
\beta(\delta) &= P(\text{fail to reject } H_0 \mid \Delta = \delta) \qquad &&\text{(Type II error rate)}, \\
\operatorname{Power}(\delta) &= 1 - \beta(\delta) = P(\text{reject } H_0 \mid \Delta = \delta).
\end{aligned}
$$

When $H_0$ is true and model assumptions hold, $\alpha$ is the long-run probability of a Type I error for that single test. Rejecting means the observation crossed the specified threshold ($p \le \alpha$); it does not prove the alternative or show that the effect is practically important. Because $\widehat{\operatorname{SE}}(\hat{\Delta}) \propto 1/\sqrt{n}$, even a tiny effect can produce a very small $p$-value in a large sample. Report the estimate $\hat{\Delta}$ in its scientific units together with a confidence interval or other uncertainty summary so readers can assess plausible magnitudes.

When $p > \alpha$, the data do not meet that decision rule. “Fail to reject” is not proof of no effect. The result might be compatible with no effect, with a useful effect, or with a harmful effect when the interval is wide. The Type II error probability $\beta(\delta)$ and power $1 - \beta(\delta)$ depend on the true effect $\delta$, variability $\sigma$, sample size $n$, design, and analysis. Increasing sample size improves precision and power, but it cannot remove systematic bias or turn an irrelevant outcome into a meaningful one.

## Repeating tests changes the chance of a false positive

Suppose $m$ independent tests are run, every null hypothesis $H_{0,1}, \dots, H_{0,m}$ is true, and each test uses level $\alpha$. Each test avoids a false positive with probability $1 - \alpha$. Under independence, the probability of avoiding false positives in all $m$ tests is $(1 - \alpha)^m$, so the **family-wise error rate (FWER)**—the probability of one or more false positives in the family—is

$$
\begin{aligned}
\operatorname{FWER} &= P\!\left(\bigcup_{j=1}^{m} \{\text{reject } H_{0,j}\} \;\middle|\; \text{all } H_{0,j} \text{ true}\right) = 1 - (1 - \alpha)^m, \\
m = 10,\; \alpha = 0.05 &: \quad \operatorname{FWER} = 1 - (1 - 0.05)^{10} = 1 - 0.95^{10} \approx 0.401 \;\; (\approx 40\%), \\
m = 20,\; \alpha = 0.05 &: \quad \operatorname{FWER} = 1 - (1 - 0.05)^{20} = 1 - 0.95^{20} \approx 0.642 \;\; (\approx 64\%).
\end{aligned}
$$

The $m = 10$ value ($\approx 40\%$) is the calculation in the preserved ten-test check. These exact product values rely on independence and on all nulls being true; for tests with correlated outcomes the product formula changes. The broader lesson remains: testing a family of questions and reporting only whichever pass an unadjusted threshold can mislead, even when each individual calculation is correct.

The **Bonferroni correction** provides a simple way to control FWER at level $\alpha$ for a family of $m$ tests by setting the per-test threshold to $\alpha_{\text{Bonf}} = \alpha / m$. By Boole's union bound, the chance of at least one false rejection among the subset $\mathcal{H}_0$ of $m_0 \le m$ true nulls is bounded without requiring independence:

$$
\begin{aligned}
\operatorname{FWER} &= P\!\left(\bigcup_{j \in \mathcal{H}_0} \left\{p_j \le \frac{\alpha}{m}\right\}\right) \le \sum_{j \in \mathcal{H}_0} P\!\left(p_j \le \frac{\alpha}{m}\right) \le \frac{m_0}{m}\,\alpha \le \alpha, \\
\alpha_{\text{Bonf}} &= \frac{0.05}{20} = 0.0025 \qquad (\alpha = 0.05,\; m = 20).
\end{aligned}
$$

The method can be conservative, especially when tests are numerous or positively correlated, so the tradeoff is fewer false alarms at the cost of reduced power. The preserved twenty-test item asks for this per-test threshold ($0.0025$), not for a claim that every $p$-value is a posterior probability.

**False-discovery-rate (FDR)** procedures answer a different question. Let $R$ denote the total number of rejected hypotheses and $V$ denote the number of true nulls wrongly rejected among them; FDR is the expected false discovery proportion:

$$
\operatorname{FDR} = E\!\left[\frac{V}{\max(R, 1)}\right] = E\!\left[\frac{V}{R} \;\middle|\; R > 0\right]\,P(R > 0).
$$

FDR control aims to keep this expectation below a target level $q$ under the procedure's conditions. This can suit a broad exploratory screen where many candidates will be followed up. It is not the probability that each named hit is false, and it is not a guarantee that a fixed maximum number of hits is false. A confirmatory decision with a costly consequence may instead prioritize family-wise control. The course's later multiple-testing lesson compares Bonferroni with Benjamini–Hochberg and develops that choice in detail.

## Separate confirmatory tests from exploration

A confirmatory analysis starts with a defined primary question, outcome, contrast, direction when justified, exclusion rules, and error-control plan. If several endpoints or contrasts can each support the same headline claim, define the family and choose an error criterion before examining results. A correction cannot rescue selective reporting if the family itself was hidden. Transparent reporting should list the planned tests and disclose deviations or additional analyses.

Exploration is useful for discovering patterns, checking data quality, and generating hypotheses. It should be labeled as exploratory rather than presented as if every choice had been fixed in advance. The same data can inspire a hypothesis, but evidence from an independent confirmatory sample or a design with valid selective-inference procedures is needed to evaluate that hypothesis without treating discovery and confirmation as independent steps. Optional stopping, repeated interim looks, unplanned subgroup searches, and many alternative outcomes all enlarge the analysis process and may need explicit adjustment or a sequential design.

## A disciplined reading of a result

For a reported test, identify the population and experimental unit; state $H_0$, $H_A$, the direction, and test family; verify that the sampling and model assumptions match the design; read $p$ as a conditional tail probability; and identify the threshold and any adjustment. Then examine the effect estimate and its interval in meaningful units, compare them with a prespecified practical threshold if one exists, and distinguish confirmatory evidence from exploratory follow-up. If the result is not significant, ask whether the interval rules out effects worth detecting or is simply too imprecise. If many tests were run, ask which ones were planned and which error criterion fits the decision.

All numerical examples in this reading are synthetic. The formulas illustrate idealized error control under their stated assumptions; they do not certify a real study or establish causation. MIT OpenCourseWare readings and problem solutions are optional link-only technical references. No outside exercise, wording, figure, table, or dataset has been copied or adapted.
