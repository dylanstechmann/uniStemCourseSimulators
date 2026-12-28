# Scope Crosswalk

## Included quantitative scope

- Aqueous cryobiology solution thermodynamics: ideal freezing-point depression $\Delta T_f = K_f m_{\mathrm{osm}}$, unfrozen liquid channel fraction $U(\Delta T) = K_f m_0 / \Delta T$, molar ice-formation driving force $\Delta\mu = \Delta H_f(1 - T/T_m)$, equilibrium ice-solution water activity $a_w(T)$, and van 't Hoff osmotic pressure $\Pi = C R T$.
- Boyle–van 't Hoff osmotic equilibrium $V/V_0 = V_b + (1 - V_b)(C_0 / C_e)$, osmotically inactive volume fraction $V_b$, hypertonic shrinkage and hypotonic swelling tolerance limits $[C_{\min}, C_{\max}]$, and two-point $V_b$ extraction.
- Kedem–Katchalsky coupled membrane water ($L_p$) and cryoprotectant ($P_s$) fluxes with Staverman reflection coefficient $\sigma$, spherical CPA permeation time constant $\tau_s = (1 - V_b)r / (3 P_s)$, Arrhenius permeability scaling $L_p(T)$, shrink-swell equilibration transients, and non-permeating sucrose-buffered stepwise washout.
- Cryogenic heat transfer: Biot-number lumped-vs-gradient cooling regimes ($\mathrm{Bi} = h L_c / k$), lumped thermal time constant $\tau_{\mathrm{th}} = \rho c_p L_c / h$, Stefan number $\mathrm{Ste} = c_p \Delta T / L_f$, 1D quasi-steady Stefan moving-boundary freezing front $x_f(t) = \sqrt{2 k_i \Delta T t / (\rho_i L_f)}$, and $L_c^2$ conduction lag scaling.
- Classical nucleation theory (CNT): spherical critical ice nucleus radius $r^* = 2\gamma_{sl} T_m / (\rho_i L_f \Delta T)$, homogeneous barrier $\Delta G_{\mathrm{hom}}^* / (k_B T)$, heterogeneous wetting factor $f(\theta) = (2 + \cos\theta)(1 - \cos\theta)^2 / 4$, droplet volume-time unfrozen survival $P_{\mathrm{unfrozen}} = \exp(-J V t)$, and controlled extracellular ice seeding.
- Mazur's two-factor hypothesis: coupled solution-effects and intracellular ice formation (IIF) survival curve $S(B) = \exp(-a/B - b B)$, analytical optimal cooling rate $B_{\mathrm{opt}} = \sqrt{a/b}$, peak survival $\exp(-2\sqrt{ab})$, cell-size $A/V_0$ scaling, and surface-catalyzed nucleation probability $P_{\mathrm{IIF}}$.
- Cryoprotectant chemical toxicity kinetics: Arrhenius concentration-power exposure integral $J_{\mathrm{tox}} = \int k_0 C(t)^\alpha \exp(-E_{a,\mathrm{tox}}/(R T))\,dt$, survival $S_{\mathrm{tox}} = \exp(-J_{\mathrm{tox}})$, maximum safe hold times, differential activation energy $E_{a,\mathrm{tox}} - E_{a,P}$ loading-temperature optimization, and multi-CPA cocktails.
- Vitrification biophysics: glass transition viscosity criterion ($10^{12}\ \mathrm{Pa\cdot s}$), Gordon–Taylor binary mixture $T_g(w_1)$, Vogel–Fulcher–Tammann (VFT) fragile-liquid viscosity divergence, Time–Temperature–Transformation (TTT) C-curve nose and Critical Cooling Rate $\mathrm{CCR} = (T_m - T_{\mathrm{nose}})/t_{\mathrm{nose}}$, and exponential CPA suppression of CCR.
- Devitrification kinetics, CWR-to-CCR asymmetry ($10\times$ to $1000\times$), volumetric nanoparticle/electromagnetic nanowarming rate $B_w = 60\,c_{\mathrm{NP}}\,\mathrm{SAR} / (\rho c_p)$, devitrification-band transit duration, and $R_c^{-2}$ convective core-warming collapse.
- Thermo-mechanical glass fracture below $T_g$: constrained biaxial thermal stress $\sigma_{\mathrm{th}} = E\alpha_T \Delta T / (1 - \nu)$, steady parabolic center-to-wall temperature gradient $\Delta T_{\mathrm{cw}} = B a^2 / (2\alpha_{\mathrm{th}})$, free-slab safe cooling rate ceiling $B_{\max}$, container-wall expansion mismatch, and linear-elastic fracture mechanics critical flaw size $a_c = (1/\pi)(K_{Ic}/(Y\sigma))^2$.
- Lyophilization (freeze-drying) biophysics: Clausius–Clapeyron ice sublimation vapor pressure $P_{\mathrm{ice}}(T)$, primary drying mass flux $\dot{m}_{\mathrm{sub}} = A_p (P_{\mathrm{ice}} - P_c)/R_p$, shelf heat balance $\dot{Q} = \dot{m}_{\mathrm{sub}} L_{\mathrm{sub}} = K_v A_v (T_s - T_p)$, collapse temperature $T_c$ constraint, and secondary drying bound-water desorption.
- Hypothermic biostasis ($0\text{–}10^\circ\mathrm{C}$), $Q_{10}$ metabolic suppression and active-pump vs. passive-leak mismatch, dry-state trehalose glass margin ($T_g - T_{\mathrm{store}} \ge 50\ \mathrm{K}$), and evacuated MLI cryogen dewar boil-off and hold-time physics.
- Synthetic osmotic, Arrhenius toxicity, and LN2 boil-off virtual-lab CSV reconciliation, open-hardware LN2-vapor vs. Stirling cryocooler synthetic CU BOM break-even economics, five-link multi-scale biopreservation capstone audit, cumulative elasticity synthesis, and rank-1 kinetic identifiability case analysis.

## Non-overlap with sibling courses

- **Biophysics (`biophysics`):** Covers statistical mechanics of macromolecules, polymer elasticity, diffusion, and general membrane potentials. This course focuses specifically on subzero water phase transitions, Kedem–Katchalsky CPA cotransport, vitrification glasses, and cryogenic injury mechanics.
- **Thermodynamics (`thermodynamics`) and Heat and Mass Transfer (`heat-mass-transfer`):** Establish general first/second laws, Rankine/Brayton cycles, and standard conduction/convection/diffusion theory. This course specializes those tools to aqueous CPA phase diagrams, Stefan freezing fronts, VFT glass fragility, nanowarming volumetric energy balances, lyophilization sublimation, and LN2/Stirling cryostorage.
- **Cell Culture Practice (`cell-culture-practice`):** Covers aseptic laboratory bench technique, media preparation, passaging, and basic routine freezing checklists. This course provides strictly computational, quantitative biophysical modeling of cryobiology without wet-lab clinical preservation SOPs.

## Explicitly excluded or deferred scope

- Clinical biopreservation, clinical cryobanking, human organ transplant perfusion or cold-ischemia surgical protocols, and human clinical gamete, embryo, hematopoietic stem-cell, or blood-bank preservation instructions.
- FDA (21 CFR Part 1271), AATB (American Association of Tissue Banks), FACT, AABB, EU Tissues and Cells Directive, or hospital tissue-bank regulatory certification, QA release, or clinical compliance sign-off.
- Wet-lab handling of liquid nitrogen pressurized vessels, cryogenic asphyxiation safety licensing, RF/magnetic induction coil high-voltage hardware wiring, or live animal/human specimen preservation.
- Full 3D coupled thermo-poroelastic finite-element solvers, molecular-dynamics ice nucleation trajectories, and full nonlinear multi-solute non-ideal Pitzer/UNIFAC activity-coefficient engines.
- Summative graded examinations, protected assessment keys, academic university credit, HR credentialing, and qualified human subject-matter review.

## Comparator read-status honesty

All seven link-only comparators and references in `content/sources/registry.json` (`cblb-mit-2-51`, `cblb-mit-2-51-syl`, `cblb-mit-20-320`, `cblb-mit-5-60`, `cblb-nist-fluids`, `cblb-ncbi-membrane`, and `cblb-openstax-thermo`) were URL-checked on 2026-12-26 (`url-checked-not-imported`). No external prose, syllabus excerpts, problem sets, figures, or clinical/tissue-bank datasets were imported or treated as course-equivalent.

## Prerequisite alignment

Builds directly on Biophysics (`biophysics`), Thermodynamics (`thermodynamics`), Heat and Mass Transfer (`heat-mass-transfer`), and Cell Culture Practice (`cell-culture-practice`), with Physical Chemistry (`physical-chemistry`), Differential Equations (`differential-equations`), and Materials Science (`materials-science`) recommended for complementary phase-equilibrium, ODE, and brittle-fracture foundations. This package belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance; all materials remain strictly computational, synthetic, original, unreviewed, formative-only, and non-clinical.
