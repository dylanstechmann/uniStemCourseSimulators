# Common-Cause Failure: Beta-Factor and Alpha-Factor Arithmetic and Dependence Bounds

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish compliance with any standard and does not validate a real system.

Redundancy helps only when failures are sufficiently independent. Common-cause failure is a shared event that can fail multiple redundant channels together, such as a shared power supply, sensor, software defect, maintenance error or environmental stressor. Ignoring it makes parallel reliability look better than the evidence supports.

## Learning objectives

By the end of this lesson you should be able to:

1. Explain common-cause failure and the beta-factor and alpha-factor models in synthetic system analysis.
2. Compute beta-factor pair unreliability, alpha-factor shares and compare them with independence.
3. Evaluate when shared resources, maintenance or environment make independence assumptions unsafe.

## Beta and alpha factors

The beta-factor model partitions failure contributions and approximates pair unreliability as

$$
Q_{\text{pair}}=(1-\beta)q^2+\beta q,\qquad \lambda_{\text{tot}}=\lambda_{\text{ind}}+\lambda_{\text{ccf}}.
$$

Here $q$ is individual channel unreliability and $\beta$ is the fraction of failure rate assigned to common-cause events. The alpha-factor model instead classifies failure events by the number of components involved:

$$
\alpha_k=\frac{n_k}{\sum_j n_j}.
$$

An alpha factor is a share of total failure events, not a probability of system failure by itself. Both models are approximate screening tools; dependence bounds show how much the result can move between independence and full correlation.

## When independence is unsafe

Shared sensors, power supplies, control software, maintenance procedures, calibration errors, harsh environments and common test gaps create dependence. A large beta estimate relative to the random-failure term is a warning that independent multiplication is optimistic. The defensible response is to document the shared cause, choose a model, and present a bounded range rather than a single precise number.

## Fully worked example

A synthetic redundant pair has individual channel unreliability $q=0.05$ and beta factor $\beta=0.1$. The beta-factor unreliability is $(1-0.1)(0.05)^2+0.1(0.05)=0.00225+0.005=0.00725$, compared with the independent value $0.05^2=0.0025$. A second synthetic pair with $q=0.02$ and $\beta=0.15$ gives $(0.85)(0.0004)+0.15(0.02)=0.00034+0.003=0.00334$, versus 0.0004 under independence. In an event table with 50 total failure events and 10 two-component joint events, the alpha factor is $10/50=0.2$, or 20%. These numbers show how a shared cause can dominate pair risk even when individual channels look reliable.

## Common mistakes

- Multiplying channel unreliabilities while ignoring shared supplies, sensors or software.
- Treating beta or alpha as a certification or SIL figure.
- Using a beta estimate without stating its source or uncertainty.
- Assuming common-cause failure only affects systems with three or more channels.
- Reporting a single dependence number instead of a sensitivity range.

## Limits

All pairs, rates, beta and alpha values are synthetic. The models are approximations and do not establish real system reliability, safety, certification or compliance. Real common-cause analysis requires event data, qualified review and sensitivity to model choice. Lesson 3 introduces block diagrams and lesson 6 moves to repairable-system availability.

## Sources

NIST/SEMATECH Engineering Statistics Handbook Assessing Product Reliability chapter and basic reliability terms section, MIT OCW 18.05 probability page (link-only references and comparators). No source text, table, figure or dataset is reproduced.
