# Repairable Systems: Two-State Markov Availability, MTBF, MTTR and Steady-State Availability

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish compliance with any standard and does not validate a real system.

For a repairable synthetic system, reliability alone does not describe how much time the system is available. Availability combines failure and repair behavior. A simple two-state model treats the system as either operating or failed, with constant failure rate $\lambda$ and repair rate $\mu$.

## Learning objectives

By the end of this lesson you should be able to:

1. Explain the two-state Markov repairable-system model, MTBF, MTTR and steady-state availability.
2. Compute steady-state availability, unavailability and MTTR from constant failure and repair rates.
3. Interpret availability results as steady-state model outputs rather than universal operational guarantees.

## Two-state arithmetic

In the two-state model, steady-state availability and unavailability are

$$
A=\frac{\mu}{\lambda+\mu},\qquad U=\frac{\lambda}{\lambda+\mu}.
$$

The mean time between failures and mean time to repair are

$$
\text{MTBF}=\frac{1}{\lambda},\qquad \text{MTTR}=\frac{1}{\mu}.
$$

These identities hold under constant-rate assumptions. They ignore wear-out, degradation, repair logistics, spare-parts delay and dependent failures. Availability can approach one as repair rate grows, but it never exceeds one in this model.

## Interpreting availability

A steady-state availability value describes long-run behavior of a model, not a promise for every startup, shift or mission. MTBF for a repairable system differs from MTTF for a non-repaired item: MTBF usually refers to mean operating time between failures excluding repair downtime. A synthetic report should state the rates, units, model assumptions and whether transient behavior or spare-delay effects are omitted.

## Fully worked example

A synthetic repairable unit has failure rate 0.002 per hour and repair rate 0.1 per hour. Its steady-state availability is $0.1/(0.002+0.1)=0.1/0.102\approx 0.98039$, with MTBF $1/0.002=500$ hours and MTTR $1/0.1=10$ hours. A second unit with rates 0.01 and 0.04 per hour has availability $0.04/(0.01+0.04)=0.8$ and MTTR $1/0.04=25$ hours. These outputs are internally consistent arithmetic. If repairs actually take variable times or spare parts are delayed, the two-state result is only a rough model, not an operational guarantee.

## Common mistakes

- Reporting availability without stating failure and repair rate units.
- Using MTTR as the reciprocal of the failure rate.
- Treating a steady-state result as exact at every startup transient.
- Ignoring spare-parts delay and repair logistics.
- Confusing availability with reliability: a system can be highly available yet fail often if repair is fast.

## Limits

All units, rates and availability values are synthetic. The two-state model is a simplified analytical tool and does not establish real-system availability, safety, certification or operational readiness. Real studies require observed repair times, maintenance logistics and dependency analysis. Lesson 7 extends repair thinking into maintenance strategy.

## Sources

NIST/SEMATECH Engineering Statistics Handbook Assessing Product Reliability chapter and basic reliability terms section (link-only references), MIT OCW 18.05 probability page (link-only comparator). No source text, table, figure or dataset is reproduced.
