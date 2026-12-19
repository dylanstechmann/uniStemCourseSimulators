# Module 11: Preclinical Compartmental Delivery Kinetics & Mass Balance (Non-Clinical)

**Scope notice:** This module uses synthetic non-clinical two-compartment bookkeeping models strictly for quantitative mass-balance education. It explicitly excludes human dosing, clinical trial design, allometric human scaling, therapeutic efficacy claims, and regulatory pharmacokinetics.

## Learning objectives

1. Formulate linear two-compartment mass-balance equations connecting a central circulation pool and a peripheral target-tissue pool.
2. Compute biexponential area under the curve (AUC_0→∞), systemic clearance (CL), and mean residence time from synthetic plasma profiles.
3. Evaluate cumulative target delivery efficiency (% injected mass delivered vs MPS/renal sink) and diagnose why high peak plasma concentration does not ensure high target accumulation.

## Two-compartment synthetic mass balance

Suppose an idealized synthetic bolus of total payload mass M_0 is introduced at t = 0 into a central plasma compartment (mass A_1(t), apparent distribution volume V_1, concentration C_1(t) = A_1(t)/V_1). First-order exchange carries carriers reversibly to and from a peripheral target compartment (mass A_2(t), transfer rates k_12 and k_21), while irreversible elimination from the central compartment occurs at rate k_10 (representing combined renal + MPS clearance) and irreversible target retention/uptake occurs at rate k_20:

dA_1 / dt = − (k_10 + k_12) A_1 + k_21 A_2,
dA_2 / dt = k_12 A_1 − (k_21 + k_20) A_2.

With initial conditions A_1(0) = M_0 and A_2(0) = 0, mass conservation across all sinks at any time t requires:

M_0 = A_1(t) + A_2(t) + M_elim(t) + M_retained(t),

where dM_elim/dt = k_10 A_1 and dM_retained/dt = k_20 A_2. Because the ODE system is linear with constant coefficients, C_1(t) follows a biexponential decay:

C_1(t) = A exp(−α t) + B exp(−β t),

where α > β > 0 are the fast distribution and slow elimination hybrid rate constants (h⁻¹), and C_1(0) = A + B = M_0 / V_1.

## AUC, clearance, and targeting efficiency

Integrating C_1(t) from t = 0 to ∞ yields the area under the concentration-time curve:

AUC_0→∞ = ∫_0^∞ [ A exp(−α t) + B exp(−β t) ] dt = A / α + B / β.

Systemic clearance CL (volume cleared per hour) is defined by mass conservation:

CL = M_0 / AUC_0→∞.

**Worked calculation:** Consider a synthetic preclinical dataset with M_0 = 100 µg in V_1 = 2.0 mL, yielding C_1(t) = 32.0 exp(−1.60 t) + 18.0 exp(−0.15 t) in µg/mL (t in h).
Check t = 0: C_1(0) = 32.0 + 18.0 = 50.0 µg/mL = 100 µg / 2.0 mL (consistent).
AUC_0→∞ = 32.0 / 1.60 + 18.0 / 0.15 = 20.0 + 120.0 = 140.0 µg·h/mL.
Clearance is CL = 100 µg / (140.0 µg·h/mL) = 0.7143 mL/h.
Notice that the terminal slow phase (B/β = 120.0 µg·h/mL) contributes 120.0 / 140.0 = 85.7% of total AUC even though B = 18.0 is smaller than A = 32.0 at t = 0.

Now connect plasma exposure to net target delivery. Total mass irreversibly retained in the target sink as t → ∞ is M_retained,∞ = k_20 ∫_0^∞ A_2(t) dt. In the absence of recirculation (or under quasi-steady A_2 balance), integrating the A_2 ODE from 0 to ∞ (with A_2(0) = A_2(∞) = 0) gives:

(k_21 + k_20) ∫_0^∞ A_2 dt = k_12 ∫_0^∞ A_1 dt = k_12 V_1 AUC_0→∞.

Therefore, the net fraction of input mass delivered to the target sink is:

η_target = M_retained,∞ / M_0 = [ k_12 k_20 / (k_21 + k_20) ] × (V_1 / CL).

If k_12 = 0.040 h⁻¹, k_21 = 0.080 h⁻¹, k_20 = 0.020 h⁻¹, V_1 = 2.0 mL, and CL = 0.7143 mL/h, then η_target = [0.040 × 0.020 / 0.100] × (2.0 / 0.7143) = 0.0080 × 2.80 = 0.0224 (2.24% of injected mass!). Even long-circulating carriers commonly deliver only a few percent of total injected payload to the target compartment unless both vascular extravasation (k_12) and irreversible cellular uptake (k_20) outpace washout (k_21) and systemic clearance.

## Common mistakes

- Summing (A + B) / (α + β) instead of A/α + B/β when integrating biexponential AUC.
- Confusing "% injected mass per gram of tissue" (a concentration) with cumulative fraction η_target (dimensionless total mass ratio).
- Extrapolating synthetic preclinical compartmental parameters to human dosing, therapeutic indices, or clinical trial predictions, which is invalid and strictly outside this course.

## Comparator link

Compare compartmental engineering systems analysis with [MIT OCW 20.380J](https://ocw.mit.edu/courses/20-380j-biological-engineering-design-spring-2010/pages/syllabus/).
