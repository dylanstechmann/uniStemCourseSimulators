# Probability, distributions, and sampling

Statistics begins with a model of how observations could vary. A probability describes uncertainty relative to a stated population, experiment, and set of assumptions; it is not a guarantee about one result. This lesson connects conditional probability and Bayes' rule to distributions and to the variation of a sample mean across repeated samples. Throughout, keep the event, denominator, sampling unit, and independence assumption visible. A calculation can be arithmetically correct while answering the wrong probability question or treating dependent measurements as independent evidence.

## Events and conditional probability

An event $A \subseteq \Omega$ is a subset of the sample space $\Omega$ of possible outcomes. A probability measure assigns every event a number $P(A) \in [0, 1]$ with $P(\Omega) = 1$ and $P(A \cup B) = P(A) + P(B)$ whenever $A$ and $B$ are mutually exclusive ($A \cap B = \emptyset$). The probability $P(A)$ describes the long-run fraction of outcomes in event $A$ under the model. Conditional probability restricts the reference set to outcomes in which another event $B$ is known to have occurred:

$$
\begin{aligned}
P(A \mid B) &= \frac{P(A \cap B)}{P(B)}, \qquad P(B) > 0, \\
P(A \cap B) &= P(A \mid B)\,P(B) = P(B \mid A)\,P(A).
\end{aligned}
$$

The condition changes the reference set and therefore changes the denominator. The sensitivity $P(\text{test positive} \mid \text{condition})$ is the fraction of people with the condition who test positive; the positive predictive value $P(\text{condition} \mid \text{test positive})$ is the fraction of positive results that come from people with the condition. These probabilities answer different questions and are generally unequal.

Independence is an explicit multiplicative restriction on the joint model. Events $A$ and $B$ are independent when learning that $B$ occurred does not change the probability of $A$:

$$
A \perp B \iff P(A \cap B) = P(A)\,P(B) \iff P(A \mid B) = P(A) \quad \text{when } P(B) > 0.
$$

Repeated readings from one specimen often share biological and technical causes, so they should not automatically be treated as independent replicates.

## Updating a probability with Bayes' rule

Bayes' rule reverses a conditional probability by combining the prior frequency of a condition with how likely the observed evidence is under each possible state. When $A$ and its complement $A^c$ partition the sample space, the law of total probability expands the marginal probability $P(B)$ in the denominator:

$$
\begin{aligned}
P(B) &= P(B \mid A)\,P(A) + P(B \mid A^c)\,P(A^c), \\
P(A \mid B) &= \frac{P(B \mid A)\,P(A)}{P(B)} = \frac{P(B \mid A)\,P(A)}{P(B \mid A)\,P(A) + P(B \mid A^c)\,P(A^c)}.
\end{aligned}
$$

In a synthetic diagnostic example, let $10\%$ of a population have a condition, so $P(C) = 0.10$ and $P(C^c) = 0.90$. A test returns positive for $90\%$ of people with the condition ($P(+ \mid C) = 0.90$) and for $5\%$ of people without it ($P(+ \mid C^c) = 0.05$). Among $1{,}000$ people, the model predicts $100$ with the condition, of whom $90$ test positive; among $900$ without it, $45$ test positive. There are $90 + 45 = 135$ positive results, $90$ of which are true positives:

$$
\begin{aligned}
P(+) &= P(+ \mid C)\,P(C) + P(+ \mid C^c)\,P(C^c) \\
     &= (0.90)(0.10) + (0.05)(0.90) = 0.090 + 0.045 = 0.135, \\
P(C \mid +) &= \frac{P(+ \mid C)\,P(C)}{P(+)} = \frac{0.090}{0.135} = \frac{90}{135} = \frac{2}{3} \approx 0.667.
\end{aligned}
$$

The sensitivity is $90\%$, but the probability that a positive result identifies a person with the condition is about $66.7\%$ under these stated assumptions. The gap comes from the base rate and false positives. The result depends on the population prevalence and on the test-performance estimates applying to that population; a change in either changes the posterior probability. It is not a clinical interpretation for any real test or person.

## Distributions summarize possible values

A random variable $X$ assigns a numerical value to each outcome of a probability model. Its distribution records which values are possible and how probability is allocated among them. For a discrete random variable with probability mass function $p_X(x) = P(X = x)$, probabilities attach to individual values and satisfy $\sum_x p_X(x) = 1$. For a continuous random variable with probability density function $f_X(x) \ge 0$, probabilities are areas over intervals, $P(a \le X \le b) = \int_a^b f_X(x)\,dx$, with $\int_{-\infty}^{\infty} f_X(x)\,dx = 1$; the probability of any single exact point $P(X = x_0) = 0$ in the ideal continuous model.

The expected value $\mu = E[X]$ is a probability-weighted long-run average, while the variance $\sigma^2 = \operatorname{Var}(X)$ measures expected squared spread around that average:

$$
\begin{aligned}
E[X] &= \sum_x x\,p_X(x) \quad \text{(discrete)}, & E[X] &= \int_{-\infty}^{\infty} x\,f_X(x)\,dx \quad \text{(continuous)}, \\
\operatorname{Var}(X) &= E\!\left[(X - \mu)^2\right] = E[X^2] - \bigl(E[X]\bigr)^2, & \operatorname{SD}(X) &= \sigma = \sqrt{\operatorname{Var}(X)}.
\end{aligned}
$$

Neither quantity promises that one observation will equal the mean or lie near it.

Two foundational discrete families illustrate how model structure yields exact moments. A Bernoulli variable $X \in \{0, 1\}$ records success or failure with success probability $p \in [0, 1]$. If $n$ independent trials share that same probability $p$, their sum $S_n = \sum_{i=1}^n X_i$ follows a binomial distribution:

$$
\begin{aligned}
X \sim \operatorname{Bernoulli}(p): &\quad P(X = x) = p^x(1 - p)^{1 - x}, & E[X] &= p, & \operatorname{Var}(X) &= p(1 - p), \\
S_n \sim \operatorname{Binomial}(n, p): &\quad P(S_n = k) = \binom{n}{k}p^k(1 - p)^{n - k}, & E[S_n] &= np, & \operatorname{Var}(S_n) &= np(1 - p).
\end{aligned}
$$

Independence and a constant success probability $p$ are built into the binomial variance formula; if trials are positively correlated or $p$ varies across trials, the actual variance departs from $np(1 - p)$. A normal distribution $\mathcal{N}(\mu, \sigma^2)$ can approximate some sums or averages, but its adequacy depends on the data-generating process and sample size; there is no universal cutoff that repairs a biased or dependent sample.

## Sampling distributions and the standard error

A sample statistic is itself a random variable because a different random sample from the same population would usually produce a different value. The probability distribution of that statistic across repeated samples is its **sampling distribution**. Suppose $X_1, \dots, X_n$ are independent observations from a population with mean $\mu$ and finite variance $\sigma^2$. By linearity of expectation and additivity of variance for independent summands, the sample mean $\bar{X} = \frac{1}{n}\sum_{i=1}^n X_i$ has moments

$$
\begin{aligned}
E[\bar{X}] &= \frac{1}{n}\sum_{i=1}^{n} E[X_i] = \frac{n\mu}{n} = \mu, \\
\operatorname{Var}(\bar{X}) &= \frac{1}{n^2}\sum_{i=1}^{n} \operatorname{Var}(X_i) = \frac{n\sigma^2}{n^2} = \frac{\sigma^2}{n}, \\
\operatorname{SE}(\bar{X}) &= \sqrt{\operatorname{Var}(\bar{X})} = \frac{\sigma}{\sqrt{n}}.
\end{aligned}
$$

When the population standard deviation $\sigma$ is unknown, the sample standard deviation $s = \sqrt{\frac{1}{n - 1}\sum_{i=1}^n (X_i - \bar{X})^2}$ is substituted to obtain the estimated standard error:

$$
\widehat{\operatorname{SE}}(\bar{X}) = \frac{s}{\sqrt{n}}.
$$

The standard deviation $s$ describes spread among individual observations; the standard error describes the expected spread of the sample mean $\bar{X}$ across repeated independent samples under the model. They are not interchangeable. In two synthetic examples, if independent biological replicates have sample SD $s = 10$ units and $n = 25$, the estimated standard error is $\widehat{\operatorname{SE}} = 10/\sqrt{25} = 2$ units. With known population SD $\sigma = 12$ and $n = 36$, the model standard error is $\operatorname{SE} = 12/\sqrt{36} = 2$ units. In both cases, the units remain those of the measured variable.

Because the standard error scales as $1/\sqrt{n}$, quadrupling the number of independent observations halves the standard error:

$$
\operatorname{SE}_{4n}(\bar{X}) = \frac{\sigma}{\sqrt{4n}} = \frac{1}{2}\cdot\frac{\sigma}{\sqrt{n}} = \frac{1}{2}\operatorname{SE}_{n}(\bar{X}).
$$

Doubling $n$ reduces the standard error only by the factor $1/\sqrt{2} \approx 0.707$, not by half. This scaling describes sampling variability under independence, not a reduction in instrument error, systematic bias, or biological heterogeneity. If observations are clustered within animals, batches, plates, or donors, treating every within-cluster measurement as independent omits positive within-cluster covariance terms and makes the estimated standard error too small. The experimental unit and dependence structure determine what counts as an independent replicate.

For independent and identically distributed observations with common mean $\mu$ and finite variance $\sigma^2 > 0$, the **Central Limit Theorem (CLT)** states that the standardized sample mean converges in distribution to a standard normal variable as $n$ grows:

$$
Z_n = \frac{\bar{X} - \mu}{\sigma / \sqrt{n}} \xrightarrow{\;d\;} \mathcal{N}(0, 1) \qquad \text{as } n \to \infty.
$$

The approximation concerns the sampling distribution of the average $\bar{X}$, not a claim that the raw measurements $X_i$ themselves are normal. Strong skew, heavy tails, outliers, small finite $n$, dependence, and selection can degrade the normal approximation. The theorem does not create random sampling, remove confounding, or turn a technical measurement into an independent biological replicate.

## A calculation and interpretation routine

1. Define the event or measured quantity and the population or experiment the model represents.
2. For a conditional probability, identify the conditioning event and use the matching denominator. Apply Bayes' rule only after naming the prior and the likelihoods.
3. For a sampling question, identify the experimental unit, whether observations are independent, and whether the population SD $\sigma$ or sample SD $s$ is supplied.
4. Compute the probability, expected value, variance, or standard error with units where appropriate; verify that probabilities lie in $[0, 1]$ and that the standard error carries the measured quantity's units.
5. State what the calculation does and does not establish. Sampling precision is not measurement accuracy, causal evidence, or clinical validity.

The exercises use synthetic examples to develop probability and sampling reasoning. Real analyses also need a defensible sampling frame, measurement process, study design, and model checks. Later lessons address confidence intervals, testing, regression, and nested designs; this introductory reading does not replace those analyses.

## Reference

MIT OpenCourseWare, **18.05 Introduction to Probability and Statistics**, Spring 2022, Reading 3: “Conditional Probability, Independence and Bayes' Theorem.” The course material is provided as a link-only technical reference; this reading does not copy or adapt its prose, examples, exercises, figures, or other assets.
