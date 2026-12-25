# Scope Crosswalk

## Included quantitative scope

- Energy bands, effective densities of states, Fermi-Dirac occupancy, Boltzmann non-degenerate tails, equilibrium mass-action law $n_0 p_0 = n_i^2$, charge neutrality in compensated silicon, freeze-out, and intrinsic thermal breakdown.
- Drift and diffusion carrier transport, Matthiessen phonon-plus-ionized-impurity mobility combination, bulk resistivity, planar sheet resistance $R_s = \rho / x_j$, Einstein relation $D / \mu = k_B T / q$, and high-field velocity saturation.
- Abrupt PN junction electrostatics, built-in potential $V_{bi}$, reverse-bias depletion width $W$ and asymmetric one-sided penetration depths, triangular peak electric field $|\mathcal{E}_{\max}|$, Mott-Schottky $1/C_j^2$ profiling, and Zener versus avalanche breakdown.
- Shockley diode $I$–$V$ characteristics, ideality factor $n$, illuminated photovoltaic open-circuit voltage $V_{oc}$, fill factor $\mathrm{FF}$, power conversion efficiency $\eta$, parasitic series/shunt resistance loss budgets, and temperature/bandgap limits.
- Silicon PIN photodiodes, spectral responsivity $\mathcal{R}$ and external quantum efficiency $\mathrm{EQE}$, silicon $1107\ \mathrm{nm}$ indirect bandgap cutoff, thermal dark-current doubling, and CMOS active-pixel imaging SNR across readout-noise and photon-shot-noise regimes for laboratory microscopy.
- Planar MOS capacitor electrostatics, accumulation/depletion/inversion $C$–$V$ frequency dependence, oxide capacitance $C_{\mathrm{ox}}$, bulk Fermi potential $\phi_F$, flatband voltage $V_{FB}$, strong-inversion threshold voltage $V_{th}$, reverse-substrate body effect, and high-$\kappa$ gate dielectric trade-offs.
- Long-channel MOSFET gradual-channel triode and square-law saturation models, graphical $\sqrt{I_D}$ extraction, small-signal transconductance $g_m$ and $g_m/I_D$, and subthreshold swing $S = m V_T \ln(10)$ with the $60\ \mathrm{mV/dec}$ Boltzmann ceiling at $300\ \mathrm{K}$.
- Short-channel channel-length modulation ($r_o \approx 1/(\lambda_c I_{D0})$), velocity-saturated linear overdrive current, drain-induced barrier lowering (DIBL), dynamic CMOS switching power $P_{\mathrm{dyn}} = \alpha C_{\mathrm{tot}} V_{DD}^2 f$, static leakage power $V_{DD} I_{\mathrm{leak}}$, and the end of constant-field Dennard scaling.
- Deal-Grove thermal oxidation kinetics ($x_o^2 + A x_o = B(t + \tau)$), linear interface-limited versus parabolic diffusion-limited regimes, wet versus dry ambient solubility, silicon consumption $\Delta x_{\mathrm{Si}} = 0.44 x_o$, orientation dependence, and $< 25\ \mathrm{nm}$ rapid initial growth breakdown.
- Optical projection photolithography Rayleigh resolution ($R = k_1 \lambda / \mathrm{NA}$), depth of focus ($\mathrm{DOF} = k_2 \lambda / \mathrm{NA}^2$), water immersion ($\mathrm{NA} > 1$), positive/negative resists, exposure-time budgets, BARC standing-wave suppression, and CMP planarization coupling.
- Gaussian ion implantation range/straggle, junction depth $x_j$, $7^\circ$ off-axis channeling suppression, thermal drive-in diffusion length $L_D = 2\sqrt{D t}$ and quadrature straggle broadening, RTA activation, etch selectivity mask-loss budgets, degree of anisotropy $A_f$, KOH crystallographic etching, and Bosch DRIE.
- Thin-film deposition (PVD shadowing vs. LPCVD/ALD conformality, ALD cycle thickness, trench step coverage), rectangular silicon MEMS cantilever bending stiffness $k$, static deflection $\delta$, fundamental flexural resonance $f_0$, piezoresistive Wheatstone-bridge pressure sensing, and supercritical drying against release stiction.
- Synthetic MOSFET, photodiode, and Deal-Grove oxidation virtual-lab parameter extraction, Poisson and Murphy wafer defect-density yield models, wafer diameter and area-shrinkage cost compounding, open-hardware sensor make-versus-buy break-even and MPW economics, five-link microdevice integration capstone audit, cumulative electro-optical-process synthesis, and parameter-identifiability case analysis.

## Explicitly excluded or deferred scope

- Cleanroom chemical-safety authorization, hydrofluoric-acid (HF) wet-bench handling protocols, piranha/solvent safety, pyrophoric or toxic process gas handling (silane, phosphine, arsine, chlorine), and personal protective equipment qualification.
- Commercial foundry process design kit (PDK) tape-out sign-off, GDSII DRC/LVS layout verification, wafer qualification (HTOL, ESD, TDDB, electromigration), and vendor procurement specifications.
- Class 3B/4 laser safety (ANSI Z136 / IEC 60825), high-voltage semiconductor probe-station electrical safety certification, and live laboratory equipment operation.
- Full 2D/3D TCAD drift-diffusion or quantum-mechanical NEGF solvers, rigorous coupled-wave optical proximity correction (OPC) lithography engines, and 3D finite-element MEMS squeeze-film multiphysics.
- Summative graded examinations, protected assessment keys, academic university credit, HR credentialing, and qualified human subject-matter review.

## Comparator read-status honesty

All seven link-only comparators and references in `content/sources/registry.json` (`sdpm-mit-6-012`, `sdpm-mit-6-012-syllabus`, `sdpm-mit-6-152j`, `sdpm-mit-6-152j-syllabus`, `sdpm-mit-6-777j`, `sdpm-openstax-uphy3-ch9`, and `sdpm-nist-semiconductors`) were URL-checked on 2026-12-25 (`url-checked-not-imported`). No external prose, syllabus excerpts, problem sets, figures, or foundry datasets were imported or treated as course-equivalent.

## Prerequisite alignment

Builds directly on Physics: Electricity & Magnetism (`physics-em`), Electrical Circuits I (`circuits-1`), and Materials Science (`materials-science`), with Statistical Mechanics & Quantum Physics (`statistical-quantum-physics`), Analog Electronics (`analog-electronics`), and Optics, Photonics & Scientific Microscopy (`optics-photonics-microscopy`) recommended for deeper quantum statistics, analog circuit design, and microscopy optics context. This package belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance; all materials remain strictly original, unreviewed, formative-only, and non-operational.
