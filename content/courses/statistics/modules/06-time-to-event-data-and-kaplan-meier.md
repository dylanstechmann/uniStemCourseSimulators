# Time-to-event data: censoring, Kaplan–Meier estimates and hazard ratios

Many outcomes in biology and medicine are times until something happens: death, disease onset, relapse, or a cell line's senescence. Two features make them different from ordinary measurements. The event time $T > 0$ is always positive and often right-skewed, and, more importantly, some subjects have not yet experienced the event when observation ends. This lesson shows how to handle those subjects without discarding information, how the Kaplan–Meier estimate is built by hand, and how to compare groups with a rate ratio, which approximates a hazard ratio under stated assumptions.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute a Kaplan–Meier survival estimate at a stated time from event and censoring times.
2. Explain why censored observations must not be dropped or treated as events.
3. Compare two groups with an event rate per person-time and interpret a rate ratio and its limits as an estimate of a hazard ratio.

## Censoring

Let $T_i > 0$ be subject $i$'s true event time and $C_i > 0$ be subject $i$'s censoring time. Under right-censoring, we observe only the shorter duration $Y_i$ together with an event indicator $\delta_i$:

$$
Y_i = \min(T_i, C_i), \qquad \delta_i = \begin{cases}
1, & \text{if } T_i \le C_i \text{ (event observed)}, \\
0, & \text{if } T_i > C_i \text{ (right-censored)}.
\end{cases}
$$

An observation is **censored** ($\delta_i = 0$) when the event has not been seen by the end of follow-up, or the subject leaves the study before the event. A censored subject still carries information: we know $T_i > C_i$, meaning they were event-free for the time they were observed. Dropping censored subjects throws away that survival information and biases the estimate toward shorter times. Treating the censoring time $C_i$ as an event time makes survival look worse than it is. The standard analysis keeps each subject in the **risk set** $\mathcal{R}(t) = \{i : Y_i \ge t\}$, the set still under observation and event-free just before time $t$, up to their censoring time and then removes them without counting an event.

Censoring methods assume the reason for censoring is unrelated to the outcome (**non-informative censoring**, formally $T_i \perp C_i$ conditional on modeled covariates). If animals are removed because they look unwell, or participants drop out because they feel worse, censoring is informative and the survival estimate is biased. Reporting why subjects were censored is part of the analysis.

## The Kaplan–Meier estimator

The **survival function** $S(t) = P(T > t)$ gives the probability of remaining event-free beyond time $t$. By the chain rule of conditional probability across ordered distinct event times $t_1 < t_2 < \dots < t_k$, survival beyond $t_k$ factors into conditional survival across each interval. The **Kaplan–Meier (product-limit) estimator** estimates each conditional factor by $1 - d_i/n_i$:

$$
\begin{aligned}
\hat{S}(t) &= \prod_{t_i \le t} \left(1 - \frac{d_i}{n_i}\right), \\
\hat{t}_{0.5} &= \inf\!\bigl\{t \ge 0 : \hat{S}(t) \le 0.5\bigr\},
\end{aligned}
$$

where $d_i$ is the number of events at time $t_i$ and $n_i = |\mathcal{R}(t_i)|$ is the number at risk just before $t_i$. Across any step where $d_i$ events and $c_i$ censorings occur, the risk set updates for subsequent times as

$$
n_{i+1} = n_i - d_i - c_i, \qquad \text{and when } d_i = 0, \quad 1 - \frac{0}{n_i} = 1.
$$

Thus censoring reduces $n_i$ for later event times but never creates a downward step in $\hat{S}(t)$. The curve is a right-continuous staircase that drops only at event times, typically marked with small tick marks at censoring times. The **median survival** $\hat{t}_{0.5}$ is the first time $\hat{S}(t)$ falls to $0.5$ or below, and it is undefined if the curve never reaches $0.5$.

A figure with a Kaplan–Meier curve should show the number at risk below the time axis, because the curve at late times rests on few subjects and becomes unreliable there.

## Comparing groups: rates and hazards

The **hazard function** $h(t)$ is the instantaneous event rate at time $t$ among subjects still event-free at $t$, and integrating the hazard determines the survival curve:

$$
\begin{aligned}
h(t) &= \lim_{\Delta t \to 0^+} \frac{P(t \le T < t + \Delta t \mid T \ge t)}{\Delta t} = -\frac{d}{dt}\ln S(t), \\
S(t) &= \exp\!\left(-\int_0^t h(u)\,du\right).
\end{aligned}
$$

When the hazard is approximately constant in each group ($h_g(t) \approx \lambda_g$), the empirical event **rate** per unit of person-time estimates $\lambda_g$, and the **rate ratio** estimates the **hazard ratio (HR)**:

$$
\hat{\lambda}_g = \frac{\sum_{i \in g} \delta_i}{\sum_{i \in g} Y_i} = \frac{\text{events in group } g}{\text{total person-time in group } g}, \qquad \widehat{\mathrm{HR}} = \frac{\hat{\lambda}_{\text{treated}}}{\hat{\lambda}_{\text{control}}}.
$$

A hazard ratio of $0.5$ means that at any time $t$, subjects in the treated group who are still at risk experience half the instantaneous event rate of controls. Hazard ratios from proportional-hazards models rest on the assumption that $h_{\text{treated}}(t) / h_{\text{control}}(t)$ is constant over time. If survival curves cross, or if an early benefit fades, a single HR misleads, and the median survival or restricted mean survival time may be easier to interpret. An HR of $0.5$ is not a statement that subjects live “twice as long” (that equality holds only under an exponential constant-hazard model), and it says nothing about absolute risk without the baseline hazard.

## Synthetic data: ten subjects

The values below are **synthetic teaching data**: follow-up time in months and whether the event was observed.

| Subject | Time (months) | Status |
|---:|---:|---|
| 1 | 2 | event |
| 2 | 3 | event |
| 3 | 4 | censored |
| 4 | 5 | event |
| 5 | 6 | censored |
| 6 | 8 | event |
| 7 | 9 | censored |
| 8 | 10 | event |
| 9 | 12 | censored |
| 10 | 12 | censored |

## Common mistakes

- Dropping censored subjects, or treating a censoring time as an event time.
- Forgetting that a censored subject stays in the risk set until the censoring time.
- Drawing a step down in the curve at a censoring time.
- Assuming that censoring is unrelated to the outcome when subjects left because they felt worse.
- Reading a hazard ratio of $0.5$ as halving the chance of surviving, or using one hazard ratio when the curves cross.
- Reading the late part of a curve without checking the number at risk.

## Worked example: the Kaplan–Meier table

| Time | At risk $n_i$ | Events $d_i$ | Censored $c_i$ | $\hat{S}(t)$ |
|---:|---:|---:|---:|---:|
| 2 | 10 | 1 | 0 | 0.9000 |
| 3 | 9 | 1 | 0 | 0.8000 |
| 4 | 8 | 0 | 1 | 0.8000 |
| 5 | 7 | 1 | 0 | 0.6857 |
| 6 | 6 | 0 | 1 | 0.6857 |
| 8 | 5 | 1 | 0 | 0.5486 |
| 9 | 4 | 0 | 1 | 0.5486 |
| 10 | 3 | 1 | 0 | 0.3657 |
| 12 | 2 | 0 | 2 | 0.3657 |

Multiplying the conditional survival factors step by step across the event times gives

$$
\begin{aligned}
\hat{S}(2) &= 1 - \frac{1}{10} = \frac{9}{10} = 0.9000, \\
\hat{S}(3) &= \hat{S}(2)\left(1 - \frac{1}{9}\right) = \frac{9}{10}\cdot\frac{8}{9} = 0.8000, \\
\hat{S}(5) &= \hat{S}(3)\left(1 - \frac{1}{7}\right) = \frac{4}{5}\cdot\frac{6}{7} = \frac{24}{35} \approx 0.6857, \\
\hat{S}(8) &= \hat{S}(5)\left(1 - \frac{1}{5}\right) = \frac{24}{35}\cdot\frac{4}{5} = \frac{96}{175} \approx 0.5486, \\
\hat{S}(10) &= \hat{S}(8)\left(1 - \frac{1}{3}\right) = \frac{96}{175}\cdot\frac{2}{3} = \frac{64}{175} \approx 0.3657.
\end{aligned}
$$

The subject censored at month $4$ leaves the risk set without creating a step, reducing $n$ from $8$ to $7$ before month $5$; similarly, censoring at months $6$, $9$, and $12$ leaves $\hat{S}(t)$ unchanged. The estimate first falls to or below $0.5$ at month $10$ ($\hat{S}(10) \approx 0.3657$), while at month $8$ it is still $0.5486$, so the median survival is $\hat{t}_{0.5} = 10$ months.

For a group comparison, suppose treated participants had $12$ events over $480$ person-months and controls had $20$ events over $400$ person-months:

$$
\begin{aligned}
\hat{\lambda}_{\text{treated}} &= \frac{12}{480\text{ person-months}} = 0.025\text{ month}^{-1}, \\
\hat{\lambda}_{\text{control}} &= \frac{20}{400\text{ person-months}} = 0.050\text{ month}^{-1}, \\
\text{Rate ratio} &= \frac{\hat{\lambda}_{\text{treated}}}{\hat{\lambda}_{\text{control}}} = \frac{0.025}{0.050} = 0.50.
\end{aligned}
$$

This rate ratio of $0.50$ estimates the hazard ratio under the assumption that each group's hazard is approximately constant over follow-up.

## Limits of this lesson

The data are synthetic and ten subjects are far too few for inference. The lesson shows how the arithmetic works. It does not cover confidence intervals for the curve (such as Greenwood's formula), the log-rank test, or models with covariates, and it gives no clinical advice.
