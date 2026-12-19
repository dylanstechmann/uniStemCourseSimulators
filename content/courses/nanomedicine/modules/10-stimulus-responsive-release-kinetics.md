# Module 10: Stimulus-Responsive & Controlled Release Kinetics — Diffusion, Erosion, pH/Redox Triggers & Burst Audit

**Scope notice:** All release exponents, rate constants, and burst fractions in this module are synthetic kinetic teaching examples. No manufacturing release specification or therapeutic dosing schedule is implied.

## Learning objectives

1. Fit and distinguish first-order, Higuchi diffusion-controlled, and Korsmeyer–Peppas power-law release profiles within their valid fractional-release windows.
2. Quantify stimulus-gated switching ratios between off-target baseline release (pH 7.4, low glutathione) and triggered target release (acidic endosome or reducing cytosol).
3. Audit early-time burst release (f_burst) and explain how premature leakage erodes the effective delivered payload fraction.

## Empirical and mechanistic release models

Payload release from nanocarriers before and after reaching a target site determines whether the drug arrives intact inside the carrier or leaks prematurely into systemic plasma. Three canonical continuum models describe fractional release F(t) = M(t) / M_∞ in synthetic sink buffers:

1. **First-order reservoir/partition release:**
   F(t) = 1 − exp(−k t).
   Half-release time is t_50 = ln(2) / k. First-order kinetics arise when permeation across a thin shell or dissolution from a uniform reservoir is proportional to remaining concentration gradient.

2. **Higuchi planar/matrix diffusion limit (valid only for early release, typically F ≤ 0.60):**
   F(t) = k_H t^(1/2).
   Doubling release fraction requires four times the elapsed time. Evaluating Higuchi at large times produces unphysical F > 1 because the semi-infinite boundary assumption breaks down once the depletion zone reaches the core.

3. **Korsmeyer–Peppas power law (valid for F ≤ 0.60):**
   F(t) = k_KP t^n.
   Taking base-10 or natural logarithms gives ln F = ln k_KP + n ln t, allowing the release exponent n to be extracted as the slope on a log–log plot. For spherical carriers, n ≈ 0.43 indicates Fickian diffusion, 0.43 < n < 0.85 indicates anomalous (coupled diffusion + polymer relaxation/swelling) transport, and n ≥ 0.85 approaches Case-II swelling or surface-erosion control.

## Stimulus-responsive switching and burst audit

Stimulus-responsive carriers suppress release during circulation (state "off": pH 7.4, extracellular glutathione ~2–10 µM) and accelerate release upon encountering a local trigger (state "on": endosomal pH 5.5 or cytosolic glutathione ~2–10 mM). For a first-order acid-labile linker with k_off = 0.0080 h⁻¹ at pH 7.4 and k_on = 0.40 h⁻¹ at pH 5.5, the kinetic switching ratio is S = k_on / k_off = 50. Over a 12 h circulation window at pH 7.4, premature plasma leakage is F_off(12 h) = 1 − exp(−0.0080 × 12) = 0.0915 (9.2% lost), whereas within 4 h at pH 5.5, F_on(4 h) = 1 − exp(−0.40 × 4) = 0.798 (79.8% released).

By contrast, suppose a poorly washed matrix particle exhibits a **burst release** f_burst = 0.35 within the first 0.5 h from surface-adsorbed drug before vascular extravasation. Even if the remaining 65% releases with a 50-fold pH switch, only (1 − f_burst) = 0.65 of the initial dose remains carrier-associated to benefit from targeting! Auditing f_burst separately from sustained Korsmeyer–Peppas slopes prevents misleading fits where a large t = 0 intercept masquerades as zero-order or Fickian release.

## Common mistakes

- Applying Higuchi or Korsmeyer–Peppas formulas above F = 0.60, where core depletion violates early-time asymptotics.
- Fitting ln F vs ln t without subtracting an initial burst fraction M_burst, artificially lowering the fitted exponent n below 0.43.
- Reporting high triggered release at pH 5.5 without checking premature baseline leakage over realistic circulation times at pH 7.4.

## Comparator link

Compare diffusion-controlled and matrix-erosion release systems with [MIT OCW 3.051J](https://ocw.mit.edu/courses/3-051j-materials-for-biomedical-applications-spring-2006/pages/syllabus/).
