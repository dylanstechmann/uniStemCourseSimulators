# Finite Bayesian updating: likelihood, posterior and prediction

A probability for an event is not the same as a probability for an unknown model parameter. This lesson starts with a small, fully specified Bernoulli model and a finite prior over three possible success probabilities. Every number is synthetic. The goal is to calculate how the evidence reweights the candidate states, predict a separate holdout, and keep those statements distinct from a $p$-value.

## Learning objectives

1. Calculate a likelihood and normalize prior-weighted likelihoods into a posterior over a finite set of parameter values.
2. Compute posterior odds and posterior predictive probabilities, then compare a prediction with separately held-out data.
3. Distinguish likelihood, posterior probability, predictive probability and $p$-value; state the model assumptions behind each.

## A discrete prior over a Bernoulli parameter

Let $\theta \in (0, 1)$ be the unknown success probability on each trial. Before seeing data, assign a finite prior distribution over three candidate parameter states $H_1, H_2, H_3$:

| State | Parameter $\theta_i$ | Prior $P(H_i)$ |
|---|---:|---:|
| $H_1$ | 0.2 | 0.5 |
| $H_2$ | 0.5 | 0.3 |
| $H_3$ | 0.8 | 0.2 |

Assume trials are conditionally independent given the same fixed $\theta$. The observed training data are an ordered pair of two successes, $D = (S, S)$. For a finite set of mutually exclusive, exhaustive hypotheses, Bayes' theorem updates the prior through the likelihood $P(D \mid H_i)$ and normalizes by the marginal model evidence $P(D)$:

$$
P(H_i \mid D) = \frac{P(D \mid H_i)\,P(H_i)}{P(D)}, \qquad P(D) = \sum_{j=1}^{3} P(D \mid H_j)\,P(H_j).
$$

For each candidate state, the likelihood of the ordered sequence $(S, S)$ is $P(D \mid H_i) = \theta_i^2$, yielding $0.04$, $0.25$, and $0.64$. A likelihood is a probability for the observed data conditional on a candidate state; it is not the probability that the state is true (note that $0.04 + 0.25 + 0.64 = 0.93 \ne 1$).

Multiplying each likelihood by its prior probability gives the unnormalized posterior weights, summing them gives the model evidence $P(D)$, and dividing normalizes the posterior:

$$
\begin{aligned}
P(D \mid H_1)\,P(H_1) &= (0.2)^2(0.5) = (0.04)(0.5) = 0.020, \\
P(D \mid H_2)\,P(H_2) &= (0.5)^2(0.3) = (0.25)(0.3) = 0.075, \\
P(D \mid H_3)\,P(H_3) &= (0.8)^2(0.2) = (0.64)(0.2) = 0.128, \\
P(D) &= 0.020 + 0.075 + 0.128 = 0.223, \\
P(H_1 \mid D) &= \frac{20}{223} \approx 0.090, \qquad P(H_2 \mid D) = \frac{75}{223} \approx 0.336, \qquad P(H_3 \mid D) = \frac{128}{223} \approx 0.574.
\end{aligned}
$$

Comparing two hypotheses in odds form cancels the normalizing constant $P(D)$ and expresses posterior odds as prior odds times the likelihood ratio (Bayes factor):

$$
\frac{P(H_3 \mid D)}{P(H_1 \mid D)} = \frac{P(H_3)}{P(H_1)} \cdot \frac{P(D \mid H_3)}{P(D \mid H_1)} = \frac{0.2}{0.5} \cdot \frac{0.64}{0.04} = 0.4 \times 16 = \frac{128}{20} = 6.4.
$$

State $H_3$ has the largest likelihood ($0.64$) and is the maximum-likelihood state within this discrete grid, yet it does not receive posterior probability $1$: the prior weights and the remaining candidate states still carry $9.0\% + 33.6\% = 42.6\%$ of the posterior mass.

## Predicting a separate holdout

The **posterior predictive probability** for success on one new conditionally independent trial averages each state's predictive probability over the posterior distribution:

$$
\begin{aligned}
P(S_{\text{next}} \mid D) &= \sum_{i=1}^{3} P(S_{\text{next}} \mid H_i)\,P(H_i \mid D) = \sum_{i=1}^{3} \theta_i\,P(H_i \mid D) \\
&= 0.2\!\left(\frac{20}{223}\right) + 0.5\!\left(\frac{75}{223}\right) + 0.8\!\left(\frac{128}{223}\right) = \frac{4.0 + 37.5 + 102.4}{223} = \frac{143.9}{223} \approx 0.645.
\end{aligned}
$$

Before viewing a separate two-trial holdout, consider the event $K = 1$: exactly one success in two new trials, with order ignored. Conditional on fixed $\theta_i$, the binomial probability is $P(K = 1 \mid H_i) = \binom{2}{1}\theta_i(1 - \theta_i) = 2\theta_i(1 - \theta_i)$, which equals $0.32$ for $H_1$, $0.50$ for $H_2$, and $0.32$ for $H_3$. Averaging over the posterior gives

$$
\begin{aligned}
P(K = 1_{\text{next}} \mid D) &= \sum_{i=1}^{3} 2\theta_i(1 - \theta_i)\,P(H_i \mid D) \\
&= 0.32\!\left(\frac{20}{223}\right) + 0.50\!\left(\frac{75}{223}\right) + 0.32\!\left(\frac{128}{223}\right) = \frac{6.4 + 37.5 + 40.96}{223} = \frac{84.86}{223} \approx 0.381.
\end{aligned}
$$

If the held-out pair contains one success, the observation is compatible with this prediction. One pair is a small check, not proof that the Bernoulli assumptions or three-state prior are adequate. Never update the posterior on the held-out values and then present them as an out-of-sample prediction.

## Why this is not a $p$-value

Under the point null $H_0: \theta = 0.5$, two independent Bernoulli trials have binomial probabilities $P(K = 0 \mid H_0) = 0.25$, $P(K = 1 \mid H_0) = 0.50$, and $P(K = 2 \mid H_0) = 0.25$. With $K = 2$ observed, the exact two-sided $p$-value summing all outcomes no more probable than the observed outcome is

$$
p = P(K = 2 \mid \theta = 0.5) + P(K = 0 \mid \theta = 0.5) = 0.25 + 0.25 = 0.50 \ne P(H_2 \mid D) \approx 0.336.
$$

This $p$-value is $P(\text{data at least this extreme} \mid \text{fixed null } \theta = 0.5)$, not $P(\theta = 0.5 \mid \text{data})$. The posterior above answers a different question because it specifies and reweights a prior distribution across candidate $\theta$ values. Neither calculation supplies a universal probability that a scientific claim is true.

## Limits and common mistakes

- Keep $P(D \mid H)$ (likelihood) separate from $P(H \mid D)$ (posterior).
- Normalize $\text{prior} \times \text{likelihood}$ by the total evidence $P(D)$ before interpreting posterior probabilities.
- A maximum-likelihood state need not have posterior probability $1$.
- A posterior predictive probability averages future outcomes over parameter uncertainty; holdout data must remain separate for a genuine predictive check.
- Do not interpret a $p$-value as a posterior probability of the null hypothesis.
- The three-state prior and conditionally independent Bernoulli trials are stipulated teaching assumptions, not a fitted model for real data.

This bounded lesson covers the finite-prior strand in MIT 18.05, not its continuous priors, beta conjugacy, broader MLE theory, or complete Bayesian unit. All values are synthetic; the lesson is not medical or research advice.
