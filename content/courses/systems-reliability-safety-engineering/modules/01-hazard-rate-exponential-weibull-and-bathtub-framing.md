# Hazard Rate, Exponential vs Weibull, and Bathtub Framing

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish compliance with any reliability or safety standard, does not validate a real system and makes no operational claim.

Reliability analysis describes how the probability of failure accumulates over time. Two functions organize that description: the survival or reliability function $R(t)$, the probability that a synthetic item functions at time $t$, and the hazard rate $h(t)$, the instantaneous failure rate conditional on surviving to time $t$. They are linked by

$$
h(t)=\lim_{\Delta t\to 0}\frac{P(t<T\le t+\Delta t\mid T>t)}{\Delta t},\qquad R(t)=\exp\left(-\int_0^t h(u)\,du\right).
$$

When the hazard rate is constant, the integral collapses and the survival function becomes exponential. If the hazard increases, a Weibull shape parameter above one can describe wear-out; if it decreases, a shape below one can describe early defects. These are model choices, not facts proven by the curve.

## Learning objectives

By the end of this lesson you should be able to:

1. Define hazard rate and survival probability and explain their relationship in continuous-time reliability models.
2. Compare exponential and Weibull assumptions and describe where the bathtub framing is heuristic rather than a law.
3. Compute exponential reliability, unreliability and mean time to failure for synthetic constant-rate examples.

## Constant-rate and Weibull assumptions

For a constant failure rate $\lambda$, the survival function is

$$
R(t)=e^{-\lambda t},\qquad h(t)=\lambda,\qquad \mathrm{MTTF}=\frac{1}{\lambda}.
$$

The model is memoryless: a synthetic unit that has survived for a hundred hours has the same modeled residual reliability as a new unit. That property makes arithmetic simple and makes the model dangerous when wear-out or infant defects dominate. A Weibull model adds a shape parameter $\beta$ and scale parameter $\eta$:

$$
R(t)=\exp\left[-\left(\frac{t}{\eta}\right)^{\beta}\right],\qquad h(t)=\frac{\beta}{\eta}\left(\frac{t}{\eta}\right)^{\beta-1}.
$$

For $\beta=1$ the Weibull model reduces to the exponential model. For $\beta>1$ the hazard increases with time, and for $\beta<1$ it decreases.

## Bathtub framing as a heuristic

The bathtub curve sketches three phases: a declining infant-mortality hazard, a roughly flat useful-life region and an increasing wear-out region. It is a communication device, not a theorem. Real populations mix subpopulations, repair policies, operating environments and inspection effects, so a smooth bathtub drawing can hide heterogeneity. A synthetic analysis should state which phase or assumption is being represented and should avoid treating a constant-rate estimate as proof that the real asset has entered a flat useful-life phase.

## Fully worked example

A synthetic coolant pump is modeled with constant rate 0.002 per operating hour over 250 hours. The exponent is $0.002 \times 250 = 0.5$, so the modeled reliability is $\exp(-0.5) \approx 0.60653$ and unreliability is approximately 0.39347. The MTTF is $1/0.002 = 500$ hours. A second synthetic actuator with rate 0.0025 per hour has MTTF $1/0.0025 = 400$ hours. If a Weibull fit on a different synthetic bearing has scale 1200 hours and shape 2.0, its reliability at 600 hours is $\exp(-(600/1200)^2)=\exp(-0.25)\approx 0.77880$, not an exponential value. The differences illustrate why assumptions must be stated before comparing numbers.

## Common mistakes

- Treating a fitted constant rate as a property of every future operating condition.
- Using the bathtub curve as proof that wear-out is absent rather than as a heuristic sketch.
- Confusing MTTF of a non-repaired item with MTBF of a repairable system.
- Reporting a reliability number without stating time units and the hazard assumption.
- Forgetting that a Weibull model with shape one is the exponential special case.

## Limits

All pumps, actuators, bearings, rates and times are synthetic teaching data. The equations describe model behavior under stated assumptions; they do not establish real failure rates, service life, certification or operational suitability. Constants and distributions must be estimated and reviewed for any real system by qualified practitioners. Lessons 2 and 3 extend these ideas into censoring, block diagrams and dependence.

## Sources

NIST/SEMATECH Engineering Statistics Handbook Assessing Product Reliability chapter and basic reliability terms section (link-only references), MIT OCW 18.05 probability and statistics course page (link-only comparator). No source text, table, figure or dataset is reproduced.
