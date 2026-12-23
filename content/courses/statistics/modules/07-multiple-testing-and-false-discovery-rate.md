# Many tests at once: family-wise error, Bonferroni and the false discovery rate

Modern biology rarely tests one hypothesis. An expression study compares thousands of genes, a screen tests hundreds of compounds, and an aging study may examine dozens of biomarkers. At a $5\%$ significance level, each true null hypothesis has a $5\%$ chance of a false positive, so across many tests some false positives are nearly certain. This lesson quantifies that problem, applies the Bonferroni correction, and walks through the Benjamini–Hochberg procedure for controlling the false discovery rate, using a synthetic set of ten $p$-values.

## Learning objectives

By the end of this lesson, you should be able to:

1. Calculate the family-wise error rate and the expected number of false positives across many independent tests.
2. Apply the Bonferroni correction and the Benjamini–Hochberg procedure to a list of $p$-values and count the rejections each allows.
3. Choose between family-wise and false-discovery control for a study goal, and interpret an adjusted result correctly.

## How false positives accumulate

Suppose $m$ independent tests are each run at significance level $\alpha$ and all $m$ null hypotheses $H_{0,1}, \dots, H_{0,m}$ are true. Let $V = \sum_{j=1}^m \mathbb{I}(p_j \le \alpha)$ be the random number of false positives. The **family-wise error rate (FWER)**—the probability of at least one false positive—and the expected count of false positives are

$$
\begin{aligned}
\operatorname{FWER} &= P(V \ge 1) = 1 - (1 - \alpha)^m, \qquad E[V] = m\alpha, \\
m = 20,\; \alpha = 0.05 &: \quad \operatorname{FWER} = 1 - 0.95^{20} \approx 0.642, \\
m = 1{,}000,\; \alpha = 0.05 &: \quad E[V] = 1{,}000 \times 0.05 = 50.
\end{aligned}
$$

For $20$ tests at $\alpha = 0.05$, at least one false positive is more likely than not ($64.2\%$). In a screen of $1{,}000$ genes with no real differences, about $50$ would pass $p < 0.05$ by chance alone. A list of “significant” hits from such a screen, reported without correction, is likely to contain many false positives.

## Bonferroni: control the chance of any false positive

The **Bonferroni correction** tests each of the $m$ hypotheses at per-test threshold $\alpha_{\text{Bonf}} = \alpha / m$. Letting $\mathcal{H}_0$ denote the subset of $m_0 \le m$ true nulls, Boole's union bound guarantees $\operatorname{FWER} \le \alpha$ regardless of any dependence structure among the test statistics:

$$
\operatorname{FWER} = P\!\left(\bigcup_{j \in \mathcal{H}_0} \left\{p_j \le \frac{\alpha}{m}\right\}\right) \le \sum_{j \in \mathcal{H}_0} P\!\left(p_j \le \frac{\alpha}{m}\right) \le \frac{m_0}{m}\,\alpha \le \alpha.
$$

Consider the following **synthetic $p$-values from ten tests**: $0.001$, $0.004$, $0.012$, $0.020$, $0.031$, $0.040$, $0.18$, $0.33$, $0.52$, $0.81$. With $\alpha = 0.05$ and $m = 10$, the Bonferroni threshold is

$$
\alpha_{\text{Bonf}} = \frac{0.05}{10} = 0.005,
$$

and only $2$ tests pass ($0.001$ and $0.004$). Bonferroni is simple and strict; with many tests it sacrifices substantial power because $\alpha / m$ becomes very small.

## Benjamini–Hochberg: control the false discovery rate

Often the goal is not to avoid every single false positive, but to keep the **false discovery rate (FDR)**—the expected fraction of rejected hypotheses that are false—at or below a target level $q \in (0, 1)$:

$$
\operatorname{FDR} = E\!\left[\frac{V}{\max(R, 1)}\right],
$$

where $R$ is the total number of rejections and $V$ is the number of false rejections. The **Benjamini–Hochberg (BH)** step-up procedure works as follows:

1. Sort the $p$-values from smallest to largest: $p_{(1)} \le p_{(2)} \le \dots \le p_{(m)}$.
2. For each rank $i \in \{1, \dots, m\}$, compute the linear threshold $(i / m)\,q$.
3. Find the largest rank $k^*$ satisfying $p_{(i)} \le (i / m)\,q$:

$$
k^* = \max\!\left\{i \in \{1, \dots, m\} : p_{(i)} \le \frac{i}{m}\,q\right\}.
$$

4. Reject all hypotheses with ranks $1, 2, \dots, k^*$ (or reject none if no rank qualifies).

Applying BH with $q = 0.05$ and $m = 10$ to the synthetic $p$-values gives the rank-by-rank comparison:

$$
\begin{aligned}
i = 1 &: \quad p_{(1)} = 0.001 \le \frac{1}{10}(0.05) = 0.005 \quad (\text{passes}), \\
i = 2 &: \quad p_{(2)} = 0.004 \le \frac{2}{10}(0.05) = 0.010 \quad (\text{passes}), \\
i = 3 &: \quad p_{(3)} = 0.012 \le \frac{3}{10}(0.05) = 0.015 \quad (\text{passes}), \\
i = 4 &: \quad p_{(4)} = 0.020 \le \frac{4}{10}(0.05) = 0.020 \quad (\text{passes} \;\leftarrow k^* = 4), \\
i = 5 &: \quad p_{(5)} = 0.031 > \frac{5}{10}(0.05) = 0.025 \quad (\text{fails}), \\
i = 6 &: \quad p_{(6)} = 0.040 > \frac{6}{10}(0.05) = 0.030 \quad (\text{fails}).
\end{aligned}
$$

Ranks $7$ through $10$ ($0.18, 0.33, 0.52, 0.81$) also exceed their thresholds ($0.035, 0.040, 0.045, 0.050$). Thus $k^* = 4$, and BH rejects **4** hypotheses—twice as many as Bonferroni. Notice that the step-up rule searches from the largest rank downward (equivalently, finds the largest qualifying rank $k^*$); an earlier failure at some rank $i < k^*$ does not stop the search.

**Adjusted $p$-values** (often called BH $q$-values in this context) summarize the same rule per test by enforcing monotonicity from the top rank downward:

$$
q_{(i)} = \min\!\left(1,\; \min_{j \ge i} \left\{\frac{m}{j}\,p_{(j)}\right\}\right).
$$

For rank $4$, the raw scaled value is $\frac{10}{4}(0.020) = 0.050$, and every higher rank has a larger scaled value (for instance $\frac{10}{5}(0.031) = 0.062$), so $q_{(4)} = 0.050$. A test is rejected at FDR level $q$ if and only if $q_{(i)} \le q$.

## Choosing and interpreting

- Use **FWER control** (Bonferroni or less conservative step-down variants such as Holm) when any false positive is costly, for instance when a small number of confirmatory endpoints will drive a decision.
- Use **FDR control** for discovery: screens and omics studies whose hits go on to independent validation. An FDR of $5\%$ means that, on average across repeated studies, about $5\%$ of the reported hits are expected to be false; it says nothing about which specific hits are false.
- BH guarantees $\operatorname{FDR} \le (m_0/m)\,q \le q$ under independence or positive regression dependence (PRDS) among test statistics; other procedures (such as Benjamini–Yekutieli) exist for arbitrary dependence.
- Correction must cover every test performed, including ones not reported. Testing many outcomes and reporting only the smallest $p$-values without correction is a common way that aging-biomarker and intervention studies overstate findings.

## Common mistakes

- Correcting only the tests that look interesting.
- Treating an FDR-controlled list as if each individual item had a $5\%$ chance of being false.
- Stopping the BH procedure at the first failure instead of finding the largest qualifying rank $k^*$.
- Forgetting that pre-registered primary endpoints reduce the multiplicity problem by design.

## Worked example

**Problem.** A synthetic study measures $m = 12$ blood markers before and after an intervention and reports the single marker with $p = 0.03$ as the main finding. How should that result be read?

$$
\begin{aligned}
\operatorname{FWER}_{12} &= 1 - (1 - 0.05)^{12} = 1 - 0.95^{12} \approx 0.460, \\
\alpha_{\text{Bonf}} &= \frac{0.05}{12} \approx 0.0042, \\
q_{(1),\,\text{BH threshold}} &= \frac{1}{12}(0.05) \approx 0.0042.
\end{aligned}
$$

**Step 1.** If none of the $12$ markers truly changed, the chance that at least one of $12$ independent tests would reach $p < 0.05$ is $1 - 0.95^{12} \approx 0.46$.

**Step 2.** The Bonferroni threshold is $0.05/12 \approx 0.0042$, so $p = 0.03$ does not pass. With BH at $q = 0.05$, a single smallest $p$-value $p_{(1)} = 0.03$ at rank $1$ also needs $p_{(1)} \le 0.05/12 \approx 0.0042$ if the other $11$ markers fail their thresholds, so it fails BH as well.

**Step 3.** The result is a hypothesis for a new study with that marker named in advance as the primary endpoint, not evidence that the intervention changed it.

## Limits of this lesson

All $p$-values are synthetic. The lesson covers the basic procedures; permutation-based corrections, hierarchical testing, and estimating the proportion of true nulls ($m_0 / m$) are not covered.
