# Process–structure–property relationships, defects and property scatter

**Status:** Original reading in partial Materials Engineering for Fabrication 0.4.0; unreviewed and formative-only. All materials, microstructures, and values are fictional and synthetic. Heat treatment, forming, and cure are analyzed conceptually without operational recipes, feeds/speeds, schedules, material qualification, standard-specific compliance, or production approval.

## Learning objectives

1. Derive conditional process–structure–property links—including Hall–Petch grain-size strengthening, Griffith–Irwin flaw bounds, porosity knockdown, and uniaxial residual-stress superposition—without substituting process recipes.
2. Recompute percentage property-change, residual-stress, porosity-strength, and Hall–Petch examples while retaining every physical and unit boundary condition.
3. Distinguish true part-to-part property scatter from measurement repeatability and lot-to-lot structure so nominal datasheet averages are never mistaken for qualified lot distributions.

## 1. Processing leaves an indelible structural record

Fabrication never alters geometry alone. Every thermal cycle, plastic forming pass, solidification front, or polymer cross-linking step rewrites internal state variables: phase fractions, grain diameter $d$, crystallographic texture, dislocation density $\rho_d$, self-equilibrating residual stress fields $\boldsymbol{\sigma}_{\text{res}}(\mathbf{x})$, interfacial bond quality, and defect size distributions. In semi-crystalline and thermoset polymers, cooling history and reaction kinetics govern crystallinity, free volume, and cross-link density; in continuous-fiber composites, layup flow and consolidation dictate local fiber volume fraction, waviness, and void morphology. Consequently, an engineering drawing specifying only external dimensions and a generic alloy or resin label leaves load-bearing performance underconstrained.

Treat process–structure–property relationships as *conditional review hypotheses* rather than deterministic recipes. Equilibrium phase diagrams indicate thermodynamic driving forces, not kinetic transformation schedules or section-thickness cooling gradients. Cold forming elevates dislocation density and yield strength while reducing ductility and introducing local thinning or springback. Residual stress locks in wherever spatially inhomogeneous plastic or phase-transformation strain occurs; its sign, depth profile, and equilibrium balance across the section dictate whether it helps or harms surface crack initiation.

## 2. First-principles derivations: microstructure, flaws, and scatter

### A. Hall–Petch grain-boundary strengthening from dislocation pile-up

In polycrystalline metals deforming by slip at low-to-moderate homologous temperatures ($T / T_m \lesssim 0.35$), mobile dislocations glide along favored crystallographic planes until arrested at a grain boundary. Consider a single-ended pile-up of $n$ dislocations occupying a slip segment of length proportional to grain diameter $d$ under effective resolved shear stress $\tau_{\text{eff}} = \tau - \tau_0$, where $\tau_0$ is the lattice friction stress resisting glide inside an infinitely large single crystal. Continuum elastic dislocation theory shows that the equilibrium number of piled-up dislocations scales linearly with pile-up length and driving stress:

$$n = \frac{\pi (1 - \nu)\, d\, (\tau - \tau_0)}{G\, b},$$

where $G$ is shear modulus, $b$ is Burgers-vector magnitude, and $\nu$ is Poisson's ratio. The stress concentrated on the leading dislocation at the grain-boundary barrier equals $n$ times the driving stress, $\tau_{\text{tip}} = n\,\tau_{\text{eff}}$. Macroscopic yielding propagates into the neighboring grain once $\tau_{\text{tip}}$ reaches the critical grain-boundary transmission shear stress $\tau_c$:

$$\tau_{\text{tip}} = \frac{\pi (1 - \nu)\, d\, (\tau_y - \tau_0)^2}{G\, b} = \tau_c \implies \tau_y = \tau_0 + \left(\frac{G\, b\, \tau_c}{\pi (1 - \nu)}\right)^{1/2} d^{-1/2}.$$

Converting resolved shear stress to uniaxial polycrystalline yield stress via the Taylor orientation factor $M_T$ ($\sigma = M_T \tau$) yields the classical **Hall–Petch equation**:

$$\sigma_y(d) = \sigma_0 + k_y\, d^{-1/2},$$

where $\sigma_0 = M_T \tau_0$ is the intrinsic friction stress ($\text{MPa}$) and $k_y$ is the Hall–Petch locking coefficient ($\text{MPa}\cdot\text{m}^{1/2}$). Unit discipline is essential: when $k_y$ is expressed in $\text{MPa}\cdot\text{m}^{1/2}$, grain diameter $d$ must be converted to meters ($1\ \mu\text{m} = 10^{-6}\text{ m}$, so $d^{-1/2}$ for $d = 16\ \mu\text{m}$ is $(16 \times 10^{-6})^{-1/2} = 250\text{ m}^{-1/2}$, not $16^{-1/2} = 0.25$). Refining grain size by a factor of four doubles the grain-boundary strengthening increment $k_y d^{-1/2}$.

### B. Flaw-controlled fracture, porosity reduction, and signed residual superposition

Defects act as statistical populations characterized by morphology, size $a$, location, and orientation rather than a single average percentage. Under linear-elastic fracture mechanics (LEFM), a sharp planar flaw such as an additive lack-of-fusion void or weld crack of half-length $a$ under remote tensile stress $\sigma$ produces a Mode I stress intensity factor $K_I = Y \sigma \sqrt{\pi a}$, where $Y$ is a dimensionless geometry factor. Unstable cleavage occurs when $K_I$ reaches plane-strain fracture toughness $K_{Ic}$:

$$\sigma_f = \frac{K_{Ic}}{Y\sqrt{\pi a}}.$$

This inverse square-root scaling demonstrates why a single sharp surface-connected lack-of-fusion flaw can slash strength far below what total volume porosity predicts.

When pores are small, roughly spherical, and uniformly distributed, load-bearing cross-section loss and elastic stress concentration are often screened with bounded phenomenological models. In our synthetic practice bank, a stipulated **square-law porosity model** scales nominal fully dense strength $\sigma_{\text{nom}}$ with pore volume fraction $p \in [0, 1)$ as:

$$\sigma(p) = \sigma_{\text{nom}}\,(1 - p)^2,$$

whereas ceramic literature frequently fits the Ryshkewitch exponential form $\sigma(p) = \sigma_{\text{nom}}\exp(-b_{\text{pore}}\,p)$ (for small $p$, $(1 - p)^2 \approx 1 - 2p$, matching $b_{\text{pore}} \approx 2$). Always declare which empirical porosity law is being used; neither is a universal material law or an acceptance substitute for fractography and NDE.

At a single spatial location and uniaxial loading direction within the linear-elastic regime, applied stress $\sigma_{\text{app}}$ and pre-existing fabrication residual stress $\sigma_{\text{res}}$ combine by signed algebraic superposition:

$$\sigma_{\text{net}} = \sigma_{\text{app}} + \sigma_{\text{res}},$$

where tensile stress is positive ($+$) and compressive stress is negative ($-$). Because residual stress fields are self-equilibrating ($\int_A \sigma_{\text{res}}\,dA = 0$ and $\int_A y\,\sigma_{\text{res}}\,dA = 0$ over any unloaded cross-section), beneficial compressive surface stress *must* be balanced by internal tensile residual stress elsewhere in the part.

### C. Baseline property shifts and variance decomposition of scatter

Percentage change in a processed property mean from baseline $\mu_0$ to post-process $\mu_1$ is always anchored to the initial baseline:

$$\Delta_{\%} = \frac{\mu_1 - \mu_0}{\mu_0} \times 100\%.$$

Separately, observed test scatter $\sigma_{\text{obs}}^2$ across independent parts from a single stable lot combines true part-to-part manufacturing variability $\sigma_{\text{part}}^2$ with measurement-system error variance $\sigma_{\text{gauge}}^2$:

$$\sigma_{\text{obs}}^2 = \sigma_{\text{part}}^2 + \sigma_{\text{gauge}}^2.$$

Repeated readings on *one* coupon sample only $\sigma_{\text{gauge}}^2$; they contribute zero degrees of freedom toward estimating $\sigma_{\text{part}}^2$ or lot-to-lot drift $\sigma_{\text{lot}}^2$. Pooling measurements across distinct heats, build plates, or orientations without modeling between-lot variance conceals lower-tail risks where brittle or fatigue failures initiate.

## 3. Quantitative scaling and defect regime comparison

| Microstructure / Defect Mechanism | Governing Analytical Scaling | Dominant Sensitivity Parameter | Regime Breakdown / Failure Limit |
| --- | --- | --- | --- |
| Polycrystalline slip (Hall–Petch) | $\sigma_y = \sigma_0 + k_y d^{-1/2}$ | Mean grain size $d$ ($d \sim 1\text{–}200\ \mu\text{m}$) | Inverse Hall–Petch ($d \lesssim 15\text{ nm}$); grain-boundary creep ($T/T_m > 0.4$) |
| Sharp planar flaw (LEFM) | $\sigma_f = K_{Ic} / (Y\sqrt{\pi a})$ | Largest oriented crack half-length $a$ | Small-scale yielding fails when plastic zone $r_p \sim a$ |
| Spherical dispersed porosity | $\sigma(p) = \sigma_{\text{nom}}(1 - p)^2$ (synthetic) | Pore fraction $p$ and spacing | Breaks down for clustered, near-surface, or sharp lack-of-fusion pores |
| Uniaxial residual stress | $\sigma_{\text{net}} = \sigma_{\text{app}} + \sigma_{\text{res}}$ | Sign & depth profile of $\sigma_{\text{res}}$ | Plastic relaxation upon yielding; multiaxial distortion; machining redistribution |
| Part vs measurement scatter | $\sigma_{\text{obs}}^2 = \sigma_{\text{part}}^2 + \sigma_{\text{gauge}}^2$ | Independent part count $N_{\text{part}}$ | Repeated readings on one specimen never expand $N_{\text{part}}$ |

## 4. Worked synthetic examples

1. **Property change, residual superposition, and square-law porosity:** A fictional processed mean rising from $\mu_0 = 200$ to $\mu_1 = 230$ arbitrary units increases by $(230 - 200) / 200 \times 100\% = 15\%$ (reporting $230 / 200 \times 100\% = 115\%$ gives the ratio, not the percentage increase). At one location, applied tensile stress $+120\text{ MPa}$ superposed with compressive residual stress $-45\text{ MPa}$ yields $\sigma_{\text{net}} = 120 + (-45) = 75\text{ MPa}$ (subtracting $-45$ flips the sign to an erroneous $165\text{ MPa}$). Under the stipulated square-law porosity model with $\sigma_{\text{nom}} = 250\text{ MPa}$ and $p = 0.04$, $\sigma(0.04) = 250(1 - 0.04)^2 = 250 \times 0.9216 = 230.4\text{ MPa}$ (a linear $(1 - p)$ error gives $240\text{ MPa}$).
2. **Hall–Petch grain-refinement calculation:** Consider a fictional polycrystalline alloy with $\sigma_0 = 120\text{ MPa}$ and $k_y = 0.60\text{ MPa}\cdot\text{m}^{1/2}$ refined from $d_1 = 64\ \mu\text{m}$ to $d_2 = 16\ \mu\text{m}$ ($16 \times 10^{-6}\text{ m}$). First compute $d_2^{-1/2} = (16 \times 10^{-6}\text{ m})^{-1/2} = 1 / (4 \times 10^{-3}\text{ m}^{1/2}) = 250\text{ m}^{-1/2}$. Substituting yields $\sigma_y(d_2) = 120 + 0.60 \times 250 = 120 + 150 = 270\text{ MPa}$ (up from $120 + 0.60 \times 125 = 195\text{ MPa}$ at $d_1$). Dropping the $\mu\text{m} \to \text{m}$ conversion gives a nonsensical $120.15\text{ MPa}$.

## 5. Fabrication failure modes and model-boundary limits

1. **High-temperature creep inversion:** While fine grains raise room-temperature yield strength via Hall–Petch, at elevated service temperatures ($T / T_m > 0.4$) Coble grain-boundary diffusion creep rate scales as $\dot{\varepsilon} \propto d^{-3}$, causing fine-grained alloys to creep orders of magnitude faster than coarse or single-crystal structures.
2. **Residual-stress distortion after stock removal:** Removing a compressive outer skin during post-heat-treatment machining unbalances $\int_A \sigma_{\text{res}}\,dA = 0$, causing finished thin walls to bow out of tolerance immediately after unclamping.
3. **Hidden lower tails under rising means:** A process modification that lifts mean strength by $15\%$ while introducing occasional lack-of-fusion pores or bimodal grain growth can worsen minimum lot survival despite an improved average.
4. **Non-operational evidence boundary:** Structure–property equations translate into inspection, coupon-sampling, and traceability requirements in the fabrication plan—never into heat-treatment temperatures, soak times, cure schedules, or production release without qualified testing and named authorized human release.

## 6. Scope and sources

[MIT 3.032 Mechanical Behavior of Materials Fall 2007](https://ocw.mit.edu/courses/3-032-mechanical-behavior-of-materials-fall-2007/pages/syllabus/) is a link-only comparator for deformation, creep, fracture, and processing across material classes; its physical laboratories are not reproduced. Existing MIT 3.091SC, 3.012, and mechanics mappings supply foundational links, and [MIT 2.830J Spring 2008](https://ocw.mit.edu/courses/2-830j-control-of-manufacturing-processes-sma-6303-spring-2008/pages/calendar/) supplies a variation-modeling comparator. No source prose, dataset, or operational instruction is imported, and this package remains partial, unreviewed, and formative-only.
