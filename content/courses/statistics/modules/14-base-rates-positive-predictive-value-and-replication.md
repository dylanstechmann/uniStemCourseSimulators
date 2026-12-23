# From p-values to evidence: base rates, positive predictive value and replication

A $p$-value answers the question “if there were no effect, how often would data like these arise?” Readers usually want the reverse: “given these data, how likely is it that the effect is real?” The two questions have different answers, and the gap between them is set by something the data alone cannot reveal—namely, how plausible the hypothesis was before the experiment. The same Bayesian arithmetic governs both diagnostic tests, where a positive result from an accurate test can still mean the person is probably unaffected, and biological screens, where a large fraction of “significant” findings can be false even when every statistical test was performed properly. This lesson uses Bayes' rule in natural-frequency and odds form to compute how likely a positive finding is to be true and what that implies for replication.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the positive predictive value of a diagnostic test from prevalence, sensitivity and specificity, and express the update with a likelihood ratio.
2. Compute the probability that a statistically significant finding is true from the prior probability of a real effect, the power and the significance level.
3. Evaluate what a significant result, a replication and a screening pipeline can support.

## Natural frequencies for a test

Let $\pi = P(D)$ denote prevalence, $\mathrm{Sens} = P(+ \mid D)$ sensitivity, and $\mathrm{Spec} = P(- \mid D^c)$ specificity. By Bayes' theorem, the **positive predictive value (PPV)** and **negative predictive value (NPV)** are

$$
\begin{aligned}
\mathrm{PPV} &= P(D \mid +) = \frac{\mathrm{Sens}\cdot\pi}{\mathrm{Sens}\cdot\pi + (1 - \mathrm{Spec})(1 - \pi)}, \\
\mathrm{NPV} &= P(D^c \mid -) = \frac{\mathrm{Spec}\cdot(1 - \pi)}{\mathrm{Spec}\cdot(1 - \pi) + (1 - \mathrm{Sens})\,\pi}.
\end{aligned}
$$

**Synthetic screening test:** prevalence $\pi = 2\%$ ($0.02$), sensitivity $90\%$ ($0.90$), and specificity $95\%$ ($0.95$). Consider a cohort of $10{,}000$ people:

- $200$ have the condition; $90\%$ test positive, giving **$180$ true positives** and $20$ false negatives.
- $9{,}800$ do not have the condition; $5\%$ test falsely positive, giving **$490$ false positives** and $9{,}310$ true negatives.

Evaluating PPV and NPV directly from the natural-frequency counts gives

$$
\begin{aligned}
\mathrm{PPV} &= \frac{180}{180 + 490} = \frac{180}{670} \approx 0.269, \\
\mathrm{NPV} &= \frac{9{,}310}{9{,}310 + 20} = \frac{9{,}310}{9{,}330} \approx 0.998.
\end{aligned}
$$

A positive result from a test with $90\%$ sensitivity and $95\%$ specificity is still more likely a false alarm than a true case ($1 - 0.269 = 73.1\%$ false), because the condition is rare. Conversely, the negative predictive value is $0.998$ because most tested individuals are unaffected.

The exact same update is compact in odds form via the **positive likelihood ratio** $\mathrm{LR}^+$:

$$
\begin{aligned}
\mathrm{LR}^+ &= \frac{P(+ \mid D)}{P(+ \mid D^c)} = \frac{\mathrm{Sens}}{1 - \mathrm{Spec}} = \frac{0.90}{0.05} = 18, \\
\operatorname{Odds}_{\text{post}} &= \operatorname{Odds}_{\text{prior}} \times \mathrm{LR}^+ = \frac{0.02}{0.98} \times 18 \approx 0.0204 \times 18 \approx 0.367, \\
\mathrm{PPV} &= \frac{\operatorname{Odds}_{\text{post}}}{1 + \operatorname{Odds}_{\text{post}}} = \frac{0.367}{1.367} \approx 0.269.
\end{aligned}
$$

A strong test multiplies the odds by $18$, but when it starts from very small prior odds ($0.0204$), the posterior odds remain well below $1$.

## The same arithmetic for significant findings

Map the diagnostic symbols directly onto hypothesis testing: replace “has the condition” with “the alternative hypothesis $H_1$ is true,” prevalence with the **prior probability** $\pi = P(H_1)$ that a tested hypothesis is true, sensitivity with study **power** $(1 - \beta)$, and the false-positive rate $(1 - \mathrm{Spec})$ with the significance level $\alpha$:

$$
\begin{aligned}
\mathrm{PPV} &= P(H_1 \mid \text{significant}) = \frac{(1 - \beta)\,\pi}{(1 - \beta)\,\pi + \alpha\,(1 - \pi)}, \\
\pi = 0.10,\; 1 - \beta = 0.50,\; \alpha = 0.05 &: \quad \mathrm{PPV} = \frac{0.50(0.10)}{0.50(0.10) + 0.05(0.90)} = \frac{0.050}{0.095} \approx 0.526, \\
\pi = 0.10,\; 1 - \beta = 0.80,\; \alpha = 0.05 &: \quad \mathrm{PPV} = \frac{0.80(0.10)}{0.80(0.10) + 0.05(0.90)} = \frac{0.080}{0.125} = 0.640, \\
\pi = 0.01,\; 1 - \beta = 0.80,\; \alpha = 0.05 &: \quad \mathrm{PPV} = \frac{0.80(0.01)}{0.80(0.01) + 0.05(0.99)} = \frac{0.008}{0.0575} \approx 0.139 \approx 0.14.
\end{aligned}
$$

With $\pi = 0.10$ (one tested hypothesis in ten is real), $\alpha = 0.05$, and power $0.50$, only $\mathrm{PPV} \approx 0.526$ (roughly half) of significant findings are true, and the posterior probability that $H_0$ is actually true given a significant result is $1 - 0.526 = 0.474 \approx 0.47$—far from the $0.05$ that a naive reading of $\alpha$ suggests. Raising power to $0.80$ lifts PPV to $0.64$. In a high-risk exploratory screen where $\pi = 0.01$, even $80\%$ power gives $\mathrm{PPV} \approx 0.14$.

Three levers follow directly from the formula:

- **Higher power** ($1 - \beta$, via larger samples or lower noise) raises the ratio $(1 - \beta)/\alpha$ and increases the fraction of significant findings that are true.
- **A higher prior** $\pi$, grounded in strong mechanistic rationale or prior independent evidence, raises PPV even more sharply.
- **A stricter threshold $\alpha$ or multiplicity control** cuts the false-positive denominator $\alpha(1 - \pi)$, as developed in the multiple-testing lesson.

Selective reporting, flexible analytical choices, and testing many unreported outcomes increase the effective $\alpha$ and lower the effective $\pi$, driving PPV downward.

## What it means for replication

Suppose a significant result (with posterior truth probability $\mathrm{PPV}$) is tested in a fresh, independent replication study that also has power $(1 - \beta)$ and level $\alpha$. By the law of total probability, the probability that the replication is also significant is

$$
\begin{aligned}
P(\text{replication sig.} \mid \text{initial sig.}) &= \mathrm{PPV}\cdot(1 - \beta) + (1 - \mathrm{PPV})\cdot\alpha \\
&= (0.526)(0.50) + (0.474)(0.05) = 0.263 + 0.024 \approx 0.287 \approx 0.29.
\end{aligned}
$$

A failed replication of a single underpowered significant finding is therefore expected most of the time ($1 - 0.29 = 71\%$), and does not prove that the first result was fraudulent or that the second was flawed. Conversely, when a pre-specified independent replication *does* succeed, the odds multiply by the likelihood ratio a second time:

$$
\operatorname{Odds}(\text{true} \mid \text{initial sig. and replication sig.}) = \frac{\pi}{1 - \pi}\cdot\left(\frac{1 - \beta}{\alpha}\right)^2.
$$

Replication is most informative when it is adequately powered, pre-specified, and genuinely independent. A single result, however small its $p$-value, is a hypothesis to be confirmed.

## Common mistakes

- Reading “$p = 0.04$” as “a $4\%$ chance the finding is false.”
- Treating a positive result from a sensitive, specific test as near-certain regardless of prevalence.
- Ignoring the base rate when interpreting hits from a screen of many candidates.
- Using the post-hoc power of an observed effect to argue for the truth of a finding.
- Expecting a significant result at $\alpha = 0.05$ to replicate with probability $95\%$.
- Treating the prior $\pi$ as something the single study's data supply, rather than prior evidence and domain judgment.

## Worked example

**Problem.** A second synthetic test has prevalence $\pi = 10\%$, sensitivity $80\%$, and specificity $90\%$. Find the positive predictive value and the positive likelihood ratio, and verify the result in odds form.

$$
\begin{aligned}
\mathrm{PPV} &= \frac{80}{80 + 90} = \frac{80}{170} \approx 0.471, \\
\mathrm{LR}^+ &= \frac{0.80}{1 - 0.90} = \frac{0.80}{0.10} = 8, \\
\operatorname{Odds}_{\text{prior}} &= \frac{0.10}{0.90} = \frac{1}{9} \approx 0.111, \qquad \operatorname{Odds}_{\text{post}} = \frac{1}{9}\times 8 = \frac{8}{9} \approx 0.889, \\
\mathrm{PPV} &= \frac{8/9}{1 + 8/9} = \frac{8}{17} \approx 0.471.
\end{aligned}
$$

**Step 1: $1{,}000$ people.** $100$ have the condition ($80$ test positive, $20$ negative); $900$ do not ($90$ test positive, $810$ negative).

**Step 2: PPV.** $80/(80 + 90) = 8/17 \approx 0.471$.

**Step 3: likelihood ratio.** $\mathrm{LR}^+ = 0.80/0.10 = 8$.

**Step 4: odds check.** Prior odds $0.111 \times 8 = 0.889$, converting back to probability $0.889/1.889 \approx 0.471$, matching the natural-frequency PPV.

## Limits of this lesson

All values are synthetic. The prior probability $\pi$ of a scientific hypothesis is rarely known and varies widely across fields and labs; the formula for significant findings treats each test as a binary yes-or-no event and ignores continuous effect-size distributions, systematic bias, and selective reporting. The aim is to clarify how base rate, power, and $\alpha$ combine, not to estimate any real field's false-discovery rate. The same Bayes' rule appears in the genetics lesson on carrier risk.
