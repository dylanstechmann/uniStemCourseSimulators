# Continuous Bayesian updating: Beta–Binomial conjugacy and prediction

The finite-prior lesson updates a short list of candidate rates. Here the unknown success probability is continuous: let $\theta \in (0, 1)$ be the probability of a positive result on one trial, and represent uncertainty about it with a Beta distribution. This is a **conjugate** model because binomial data update the two Beta parameters directly by addition, keeping the posterior in the exact same parametric family as the prior.

## Learning objectives

By the end of this lesson, you should be able to:

1. Update a Beta prior after binomial observations and identify the posterior parameters.
2. Compute a posterior mean and integrate over posterior uncertainty for a future count.
3. Explain how prior concentration and the conditional-independence assumptions affect the result.

## Why a Beta prior is conjugate to binomial data

For positive shape parameters $\alpha > 0$ and $\beta > 0$, the $\operatorname{Beta}(\alpha, \beta)$ probability density, normalizing Beta function, mean, variance, and interior mode ($\alpha, \beta > 1$) are

$$
\begin{aligned}
f(\theta; \alpha, \beta) &= \frac{\theta^{\alpha - 1}(1 - \theta)^{\beta - 1}}{B(\alpha, \beta)}, \qquad 0 < \theta < 1, \\
B(\alpha, \beta) &= \int_0^1 u^{\alpha - 1}(1 - u)^{\beta - 1}\,du = \frac{\Gamma(\alpha)\,\Gamma(\beta)}{\Gamma(\alpha + \beta)}, \\
E[\theta] &= \frac{\alpha}{\alpha + \beta}, \qquad \operatorname{Var}(\theta) = \frac{\alpha\beta}{(\alpha + \beta)^2(\alpha + \beta + 1)}, \qquad \operatorname{Mode}(\theta) = \frac{\alpha - 1}{\alpha + \beta - 2}.
\end{aligned}
$$

If $s$ successes and $f$ failures are observed in $n = s + f$ conditionally independent Bernoulli trials given $\theta$, the binomial likelihood is $P(D \mid \theta) = \binom{n}{s}\theta^s(1 - \theta)^f \propto \theta^s(1 - \theta)^f$. Multiplying prior density and likelihood yields the kernel of another Beta distribution:

$$
\begin{aligned}
f(\theta \mid D) &\propto f(\theta)\,P(D \mid \theta) \propto \theta^{\alpha - 1}(1 - \theta)^{\beta - 1} \cdot \theta^s(1 - \theta)^f = \theta^{(\alpha + s) - 1}(1 - \theta)^{(\beta + f) - 1}, \\
\theta \mid D &\sim \operatorname{Beta}(\alpha + s,\; \beta + f).
\end{aligned}
$$

The binomial coefficient $\binom{n}{s}$ and prior normalizing constant $1/B(\alpha, \beta)$ do not depend on $\theta$, so they cancel upon normalizing the posterior over $\theta \in (0, 1)$, leaving the exact normalizing constant $1/B(\alpha + s, \beta + f)$. The prior is a probability distribution over plausible values of the unknown rate $\theta$; it is not a claim that the unknown rate itself fluctuates from trial to trial.

## Worked example: a continuous prior and ten outcomes

Suppose a synthetic teaching assay starts with prior $\theta \sim \operatorname{Beta}(2, 2)$, whose prior mean is $2/(2 + 2) = 0.5$ and prior concentration (pseudo-count) is $\alpha + \beta = 4$. In a synthetic set of $n = 10$ conditionally independent trials, $s = 8$ are positive and $f = 2$ are negative. Updating the shape parameters directly gives

$$
\begin{aligned}
\theta \mid D &\sim \operatorname{Beta}(2 + 8,\; 2 + 2) = \operatorname{Beta}(10, 4), \\
E[\theta \mid D] &= \frac{10}{10 + 4} = \frac{10}{14} = \frac{5}{7} \approx 0.714, \\
\operatorname{Mode}(\theta \mid D) &= \frac{10 - 1}{10 + 4 - 2} = \frac{9}{12} = 0.75, \qquad \hat{\theta}_{\mathrm{MLE}} = \frac{8}{10} = 0.80.
\end{aligned}
$$

Notice that the posterior mean is a weighted average of the prior mean ($\mu_0 = \alpha / (\alpha + \beta)$) and the sample proportion ($\hat{\theta} = s/n$), with weights proportional to prior concentration $\alpha + \beta$ and sample size $n$:

$$
E[\theta \mid D] = \frac{\alpha + \beta}{\alpha + \beta + n}\left(\frac{\alpha}{\alpha + \beta}\right) + \frac{n}{\alpha + \beta + n}\left(\frac{s}{n}\right) = \frac{4}{14}(0.5) + \frac{10}{14}(0.8) = \frac{5}{7}.
$$

The posterior mean ($0.714$), posterior mode ($0.75$), and observed fraction ($0.80$) are distinct summaries; the mean is pulled toward the prior mean $0.5$. With a uniform $\operatorname{Beta}(1, 1)$ prior (concentration $2$) and the exact same data, the posterior would instead be $\operatorname{Beta}(1 + 8, 1 + 2) = \operatorname{Beta}(9, 3)$, with posterior mean $9/12 = 0.75$. This small sensitivity comparison makes the prior's contribution transparent.

## Prediction averages over parameter uncertainty

For one new conditionally independent Bernoulli trial $X_{\text{new}} \in \{0, 1\}$, integrating $P(X_{\text{new}} = 1 \mid \theta) = \theta$ against the posterior density recovers the posterior mean:

$$
P(X_{\text{new}} = 1 \mid D) = \int_0^1 \theta\,f(\theta \mid D)\,d\theta = E[\theta \mid D] = \frac{10}{14} = \frac{5}{7} \approx 0.714.
$$

For $m = 3$ future trials, the probability of observing exactly $K = 2$ successes integrates the binomial mass function over the entire $\operatorname{Beta}(10, 4)$ posterior, giving a **Beta–Binomial** predictive probability:

$$
\begin{aligned}
P(K = 2 \mid D) &= \int_0^1 \binom{3}{2}\theta^2(1 - \theta)^1\,\frac{\theta^{10 - 1}(1 - \theta)^{4 - 1}}{B(10, 4)}\,d\theta \\
&= \binom{3}{2}\frac{B(10 + 2,\; 4 + 1)}{B(10, 4)} = 3\,\frac{\Gamma(12)\,\Gamma(5)}{\Gamma(17)} \cdot \frac{\Gamma(14)}{\Gamma(10)\,\Gamma(4)} \\
&= 3\,\frac{10 \cdot 11 \cdot 4}{14 \cdot 15 \cdot 16} = \frac{1{,}320}{3{,}360} = \frac{11}{28} \approx 0.393.
\end{aligned}
$$

Compare this exact integrated predictive probability with naively plugging the point estimate $\hat{\theta}_{\text{post}} = 5/7$ into a fixed-parameter binomial formula:

$$
P_{\text{plug-in}}(K = 2) = \binom{3}{2}\left(\frac{5}{7}\right)^2\left(\frac{2}{7}\right) = \frac{150}{343} \approx 0.437 \ne \frac{11}{28} \approx 0.393.
$$

Integrating over the shared uncertain rate $\theta$ widens the predictive distribution relative to the plug-in binomial (placing slightly more probability in the extremes $K = 0, 3$ and less in the interior $K = 1, 2$): future trials are conditionally independent given $\theta$, but marginally dependent once $\theta$ is averaged out.

## Assumptions and limits

- The observations are exchangeable Bernoulli trials conditional on one common $\theta$; the model has no treatment covariate, time trend, or subgroup effect.
- The Beta prior is specified before seeing these data. Different prior concentrations $\alpha + \beta$ can shift the posterior appreciably, especially when $n$ is small.
- Extra variation across subjects or batches (overdispersion) may make a single-rate binomial model too narrow; a hierarchical model or a different likelihood may be needed.
- A posterior probability is conditional on the model and prior. It is not a $p$-value, a guarantee about an individual, or proof that the assumptions fit a real assay.
- All values here are synthetic teaching examples, not medical, laboratory, or research advice.

MIT OCW 18.05 includes continuous-prior updating and Beta conjugacy in its undergraduate Bayesian unit. This original lesson develops one Beta–Binomial case only; the course does not cover the full Bayesian sequence, general conjugate families, or broad likelihood theory. A [normal-mean companion](normal-conjugacy-and-shared-prediction.md) now develops one known-variance case, and a [likelihood companion](likelihood-estimation-and-censored-exposure.md) derives selected exponential/binomial estimates.
