# Spares and Logistics: Poisson Demand and the (s, S) Fill-Rate and Availability Trade-off

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish compliance with any standard and does not authorize logistics or operational decisions.

Spares availability links reliability engineering to logistics. If a failed synthetic unit cannot be replaced, repair time and availability models overstate performance. A simple demand model assumes spare demand arrives independently with a constant mean rate and Poisson counts.

## Learning objectives

By the end of this lesson you should be able to:

1. Explain Poisson demand and the (s, S) spares policy fill-rate and availability trade-off.
2. Compute Poisson point probabilities, fill-rate probabilities, mean demand and safety stock arithmetic.
3. Evaluate Poisson and (s, S) assumptions and distinguish arithmetic buffers from stockout guarantees.

## Poisson and (s, S) arithmetic

For Poisson mean demand $m$, the probability of at most $s$ demands and the point probability are

$$
P(N\le s)=\sum_{k=0}^{s}e^{-m}\frac{m^k}{k!},\qquad P(N=k)=e^{-m}\frac{m^k}{k!}.
$$

In a simple $(s,S)$ policy, stock is replenished to level $S$ when inventory reaches reorder point $s$. Arithmetic safety stock is

$$
SS=s-\lambda L,
$$

where $\lambda$ is mean demand per period and $L$ is lead time. A higher reorder point improves fill rate but raises holding cost; a lower point saves inventory but increases stockout risk. Real systems also have repair lead times, multi-echelon networks and demand correlation.

## Assumptions and interpretation

The simple Poisson model treats demands as independent, stationary and parameter-known. It makes no guarantee that stockouts cannot occur and is not a certification of logistics readiness. Fill rate is a probability statement under the model, not a promise for every period. Safety stock from mean-demand arithmetic is a buffer relative to expected lead-time demand, not a guaranteed service level.

## Fully worked example

A synthetic spares model has Poisson mean demand 2.0 units per replenishment period and reorder point 3. The probability of demand exactly 2 is $e^{-2}2^2/2\approx 0.27067$. Summing terms from zero through three gives fill rate $P(N\le 3)\approx 0.85712$. A reorder point of 4 with mean demand 5 units per month and lead time 0.6 month gives expected lead-time demand $5\times 0.6=3$ units and safety stock $4-3=1.0$ unit. A synthetic demand history of 2, 3, 5 and 2 units has mean $12/4=3$ units per month; with lead time 0.5 month and reorder point 3, safety stock is $3-3\times 0.5=1.5$ units. These are arithmetic buffers under stated assumptions, not guarantees.

## Common mistakes

- Treating a Poisson fill-rate probability as a guaranteed stockout-free level.
- Ignoring uncertainty in mean demand and lead time.
- Forgetting that replenishment lead time delays receipt even when an order is placed at $s$.
- Comparing costs without holding, downtime and shortage consequences.
- Presenting spares arithmetic as operational logistics certification.

## Limits

All demands, policies, lead times and probabilities are synthetic. The arithmetic does not establish real spares readiness, availability, certification or operational suitability. Real logistics models require demand data, supplier performance and review. Lesson 6 connects spares delay to availability assumptions.

## Sources

NIST/SEMATECH Engineering Statistics Handbook Process or Product Monitoring and Control chapter and basic reliability terms section, MIT OCW 16.842 syllabus and MIT OCW 18.05 probability page (link-only references and comparators). No source text, table, figure or dataset is reproduced.
