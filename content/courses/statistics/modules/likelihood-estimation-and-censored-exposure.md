# Likelihood estimation and censored exposure

Probability describes possible observations under a specified parameter value. **Likelihood** holds the observed data fixed and compares candidate parameter values through that same sampling model. It is a function of the parameter, not automatically a probability distribution over that parameter. This original foundation develops maximum-likelihood estimation (MLE) through an exponential waiting-time model and explicitly incorporates right-censored exposure.

## Start with a complete waiting-time sample

Stipulate independent exponential waiting times $T_1, \dots, T_n$ with constant positive hazard rate $\lambda > 0$. For $t \ge 0$, the probability density and survival probability beyond $t$ are

$$
f(t; \lambda) = \lambda\,e^{-\lambda t}, \qquad S(t; \lambda) = P(T > t \mid \lambda) = \int_t^{\infty} \lambda\,e^{-\lambda u}\,du = e^{-\lambda t}.
$$

Both expressions belong to a stipulated mathematical model; constant hazard is an assumption, not a logical consequence of calling an outcome “survival.”

For a complete uncensored sample $t_1, \dots, t_n$ with total exposure $T = \sum_{i=1}^n t_i > 0$, multiplying the densities gives the likelihood, log-likelihood, score (first derivative), interior maximum-likelihood estimate, and second derivative:

$$
\begin{aligned}
L(\lambda) &= \prod_{i=1}^{n} \lambda\,e^{-\lambda t_i} = \lambda^n e^{-\lambda T}, \qquad \ell(\lambda) = \ln L(\lambda) = n\ln\lambda - \lambda T, \\
\ell'(\lambda) &= \frac{n}{\lambda} - T = 0 \implies \hat{\lambda} = \frac{n}{T}, \qquad \ell''(\lambda) = -\frac{n}{\lambda^2} < 0.
\end{aligned}
$$

Because $\ell''(\lambda) < 0$ everywhere on $\lambda > 0$, $\ell(\lambda)$ is strictly concave and $\hat{\lambda} = n/T$ is the unique global maximizer. In the worked synthetic complete sample $(1, 2, 3, 4)$ in normalized time units, $n = 4$ and $T = 10$, giving rate estimate $\hat{\lambda} = 4/10 = 0.4$ per time unit and estimated mean waiting time $\hat{m} = 1/\hat{\lambda} = 2.5$ time units. That point estimate does not assert that any observed waiting time equals $2.5$ or that four numbers confirm an exponential model.

## Include censored observations through their actual contribution

If an observation ends without an event at censoring time $c_i$ ($\delta_i = 0$), we know only $T_i > c_i$, so it contributes the survival probability $S(c_i; \lambda) = e^{-\lambda c_i}$—not an event density $\lambda e^{-\lambda c_i}$. Under independent, noninformative censoring whose censoring mechanism does not depend on $\lambda$, combining $d = \sum_i \delta_i$ observed events and total exposure $T = \sum_i y_i$ (summing both event times and censored durations) gives

$$
\begin{aligned}
L(\lambda) &\propto \left(\prod_{i:\,\delta_i = 1} \lambda\,e^{-\lambda y_i}\right)\!\left(\prod_{i:\,\delta_i = 0} e^{-\lambda y_i}\right) = \lambda^d e^{-\lambda T}, \\
\ell(\lambda) &= d\ln\lambda - \lambda T \quad (\text{up to a constant independent of } \lambda), \\
\hat{\lambda} &= \frac{d}{T}, \qquad \hat{m} = \frac{1}{\hat{\lambda}} = \frac{T}{d} \qquad (d > 0).
\end{aligned}
$$

A fixed observation horizon is one design for which this factorized likelihood holds. Informative stopping or censoring tied to the unobserved event process requires a joint censoring-and-event model.

For a distinct rehearsal, consider four synthetic records: event at $2$, censor at $3$, event at $5$, and censor at $6$. The total exposure is $T = 2 + 3 + 5 + 6 = 16$ time units and the event count is $d = 2$, yielding $\hat{\lambda} = 2/16 = 1/8 = 0.125$ per time unit and estimated mean waiting time $\hat{m} = 16/2 = 8$ time units. Treating the two censored records as events would wrongly put $4$ instead of $2$ in the numerator; discarding them would wrongly strip $3 + 6 = 9$ time units of event-free exposure out of the denominator.

## Curvature, approximation and a boundary

The **observed Fisher information** $J(\hat{\lambda}) = -\ell''(\hat{\lambda})$ measures the downward curvature of the log-likelihood at the interior maximum and defines the inverse-curvature asymptotic standard error:

$$
\begin{aligned}
J(\hat{\lambda}) &= -\ell''(\hat{\lambda}) = \frac{d}{\hat{\lambda}^2} = \frac{T^2}{d} = \frac{16^2}{2} = 128\text{ (time units)}^2, \\
\widehat{\operatorname{SE}}(\hat{\lambda}) &\approx \frac{1}{\sqrt{J(\hat{\lambda})}} = \frac{1}{\sqrt{128}} \approx 0.08838835\text{ per time unit}.
\end{aligned}
$$

This standard error is a local quadratic (asymptotic) approximation. With only $d = 2$ observed events, it does not guarantee nominal frequentist coverage and must not be used blindly to construct a symmetric interval extending into impossible negative rates ($\hat{\lambda} - 1.96\,\widehat{\operatorname{SE}} < 0$).

Now examine the boundary case $d = 0$ with $T > 0$:

$$
L(\lambda) = e^{-\lambda T}, \qquad \frac{dL}{d\lambda} = -T e^{-\lambda T} < 0, \qquad \sup_{\lambda > 0} L(\lambda) = \lim_{\lambda \to 0^+} e^{-\lambda T} = 1.
$$

Over the strictly positive open parameter domain $\lambda \in (0, \infty)$, the likelihood is strictly decreasing and approaches its supremum $1$ as $\lambda \to 0^+$, so no positive interior maximum exists. Only if the model explicitly extends the parameter domain to $\lambda \in [0, \infty)$ (admitting a zero-hazard boundary limit) is $\hat{\lambda} = 0$ attained on the boundary. Always declare the parameter space before labeling a boundary value an MLE.

## Compare likelihoods without inventing posterior probabilities

Comparing a candidate rate $\lambda = 1/4$ against the rehearsal MLE $\hat{\lambda} = 1/8$ produces the **relative likelihood (likelihood ratio)** and log-likelihood ratio:

$$
\begin{aligned}
\frac{L(1/4)}{L(1/8)} &= \frac{(1/4)^2 e^{-16(1/4)}}{(1/8)^2 e^{-16(1/8)}} = 4\,e^{-2} \approx 0.54134113, \\
\ln\frac{L(1/4)}{L(1/8)} &= 2\ln 2 - 2 \approx -0.61370564.
\end{aligned}
$$

This ratio quantifies how strongly those two fixed rate values support the observed dataset under the exponential model. It is neither a posterior probability of one rate nor a $p$-value.

A likelihood built from continuous densities carries physical units, and rescaling time (for instance halving the time unit, which doubles every exposure $y_i$ and halves $\lambda$) multiplies $L(\lambda)$ by a parameter-independent Jacobian constant that leaves the maximizing physical rate invariant. By functional invariance of maximum likelihood, reparameterizing via mean waiting time $m = 1/\lambda$ gives $\hat{m} = T/d$ for $d > 0$, directly matching $\ell_m(m) = -d\ln m - T/m$. Even so, invariance does not turn $L(\lambda)$ or $L(m)$ into a normalized probability density over the parameter without specifying a prior and applying the change-of-variables Jacobian.

For a second sampling family, $s = 7$ successes in $n = 10$ independent common-probability Bernoulli trials give the binomial likelihood, interior maximum, and relative likelihood comparing $p = 0.5$ against $\hat{p} = 0.7$:

$$
\begin{aligned}
L(p) &\propto p^7(1 - p)^3, \qquad \ell'(p) = \frac{7}{p} - \frac{3}{1 - p} = 0 \implies \hat{p} = \frac{7}{10} = 0.7, \\
\frac{L(0.5)}{L(0.7)} &= \left(\frac{0.5}{0.7}\right)^7\left(\frac{0.5}{0.3}\right)^3 \approx 0.43934092.
\end{aligned}
$$

Combining this same likelihood with a Beta prior yields a separate normalized posterior distribution whose mean generally differs from the MLE $\hat{p} = 0.7$.

## Retain the evidence that the calculation needs

A complete likelihood report should document observed durations, event indicators, total exposure $T$, score $\ell'(\lambda)$, curvature $\ell''(\lambda)$, parameter domain, and units. Compare the proper censored likelihood against a deliberately flawed event-count or dropped-censoring ledger and explain the resulting bias. An opaque optimizer output without those checks cannot prove it solved the intended statistical model. Keep empirical goodness-of-fit checks, censoring assumptions, and numerical convergence distinct.

[MIT OCW 18.05 Spring 2022 calendar](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/pages/calendar/) class 10 supplies link-only likelihood/MLE scope. The censored example is an original extension connecting the existing survival reading. No source problem or dataset is imported. All records are invented; this is not an empirical survival analysis. The course remains partial and unreviewed.
