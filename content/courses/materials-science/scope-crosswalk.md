# Materials Science scope crosswalk

This crosswalk covers version 0.5.1, an explicitly partial university survey with fourteen routes grouped into twelve thematic modules across fourteen proposed periods (102 formative practice items including 24 seeded numeric variants, +2 AST-allowlisted `symbolic` / +2 fixed-axis `graph` items added in Wave 16D on 2026-12-24, and +2 four-criterion `structured` analytic-rubric items added in Wave 20D-2 on 2026-12-28, alongside 54 retrieval cards and 6 zero-point Case Studio entries). It was updated with AI assistance on 2026-12-22 from the deepened first-principles KaTeX readings, on 2026-12-24 for Wave 16D, and on 2026-12-28 for Wave 20D-2 from the official public comparator pages. It is an **agent-run comparison**, not scientific or engineering review. Topic alignment establishes no equivalence, credit, endorsement, physical validation or material approval.

## Comparator boundaries

[MIT OCW 3.091SC Introduction to Solid State Chemistry, Fall 2010 — syllabus](https://ocw.mit.edu/courses/3-091sc-introduction-to-solid-state-chemistry-fall-2010/pages/syllabus/) spans atomic/electronic structure, bonding, electronic materials, crystallography and XRD, defects, amorphous materials, reaction kinetics and diffusion, aqueous chemistry, polymers/biochemistry and phase diagrams. It is a chemistry-centered semester sequence. This package links its syllabus only and develops selected materials-science foundations; it neither imports nor reproduces its lectures, assessments, figures or data.

[MIT OCW 3.012 Fundamentals of Materials Science, Fall 2005 — calendar](https://ocw.mit.edu/courses/3-012-fundamentals-of-materials-science-fall-2005/pages/calendar/) combines structure/bonding with thermodynamics, including quantum models, lattices and XRD, free energy and solutions, phase diagrams, polymers and noncrystalline materials. The local survey uses the calendar only to identify breadth and remaining gaps. Full quantum and statistical thermodynamics remain deliberately deferred.

[MIT OCW 3.024 Electronic, Optical and Magnetic Properties of Materials, Spring 2013 — syllabus](https://ocw.mit.edu/courses/3-024-electronic-optical-and-magnetic-properties-of-materials-spring-2013/pages/syllabus/) covers quantum mechanics of solids, band theory, semiconductors, dielectric polarization, magnetism and optical properties. This package links its syllabus only as a comparator for Modules 9, 10 and 12; full quantum band derivations, p–n junction device physics, photonic waveguiding and micromagnetic simulations remain deferred.

Existing `chemistry`, `mechanics` and `biomaterials-materials-3-051j` records provide prerequisite or application links. General Chemistry I supports bonding and composition; Classical Mechanics supports the failure vocabulary; MIT 3.051J supplies a broader material-application comparator. No old mapping is removed and no content is inherited from those records.

## Topic status

**Covered** means an original local reading develops the topic with examples and public practice. **Shallow** means selected foundations are present but substantial depth remains. **Absent/deferred** means deliberately not taught here.

| Topic | Local route and status | Comparator and remaining boundary |
| --- | --- | --- |
| Atomic/electronic models and quantum mechanics | Lesson 1 prerequisite link: **shallow prerequisite only** | MIT 3.091SC, 3.012 and 3.024 develop wave mechanics and Bloch theory extensively. Full quantum derivations are **absent/deferred**. |
| Bonding, material classes and functional properties | [Lesson 1](modules/01-bonding-structure-material-classes.md): **covered at introductory level** | Ionic, covalent, metallic and secondary bonding are linked to classes and bounded thermal/electrical calculations. Molecular-orbital depth is deferred. |
| Crystallography and Miller indices | [Lesson 2](modules/02-crystallography-miller-bragg.md): **covered for notation and cubic geometry** | MIT comparators include broader lattices, symmetry and reciprocal-space ideas. Seven-system/Bravais enumeration, point groups and tensors are deferred. |
| Bragg XRD and structural inference | Lesson 2, [lab](labs/materials-characterization-lab.md) and [synthesis](assignments/coursework-01-process-microstructure-synthesis.md): **covered for supplied first-order synthetic records** | Learners compute d and cubic a. X-ray generation, Ewald construction, structure factors, refinement, texture and instrument methods are **absent/deferred**. |
| Defects, steady diffusion and slip | [Lesson 3](modules/03-defects-diffusion-slip-strengthening.md): **covered with idealized models** | Point/line/interface defects, Arrhenius D, steady flux and Hall–Petch are included. Detailed dislocation-core mechanics remain deferred. |
| Nonsteady diffusion and erf profiles | [Lesson 9](modules/07-nonsteady-diffusion-error-function.md): **covered for 1D constant-D similarity models** | Fick's second law, 2√(Dt) scaling and erfc profiles are covered. Concentration-dependent D(C), grain-boundary diffusion and operational thermal recipes are **absent/deferred**. |
| Binary phase diagrams and transformations | [Lesson 4](modules/04-phase-diagrams-transformations-heat-treatment.md): **covered at tie-line and conceptual kinetics level** | Phase fields, lever rule and synthetic Avrami fraction are included. Detailed heat treatment and all recipes, cycles and fabrication settings are deliberately excluded. |
| Solution thermodynamics and spinodal stability | [Lesson 10](modules/08-solution-thermodynamics-spinodal-stability.md): **covered for ideal and symmetric regular solutions** | ΔGmix, chemical-potential common tangents, Tc and spinodal boundary Ts are covered. Statistical thermodynamics, CALPHAD multi-component databases and coherent-elastic phase fields remain deferred. |
| Electronic bands and semiconductor carriers | [Lesson 11](modules/09-electronic-bands-semiconductor-carriers.md): **covered for Fermi–Dirac and drift models** | Fermi–Dirac occupancy, mass-action np = ni², extrinsic doping and σ = q(nμn + pμp) are covered. Band-structure DFT, p–n junctions, transistors and foundry processing are **absent/deferred**. |
| Dielectric, magnetic and optical properties | [Lesson 12](modules/10-dielectric-magnetic-optical-properties.md): **covered at foundational model level** | Ideal capacitance, AC loss tangent, B = μ₀(1+χm)H, hysteresis trade-offs, Fresnel R and Beer–Lambert α are covered. Broadband spectroscopy, domain dynamics and optical devices remain deferred. |
| Strength, toughness, creep, fatigue and Weibull fracture | [Lesson 5](modules/05-mechanical-environmental-failure.md) and [synthesis](assignments/coursework-01-process-microstructure-synthesis.md): **covered at foundational model level** | Stress–strain area, Miner sum, K = Yσ√(πa) and Weibull Pf are synthetic. Full fatigue/fracture testing, life prediction and structural derivations remain in later/prerequisite mechanics work. |
| Quantitative electrochemistry and corrosion kinetics | Lesson 5 and [Lesson 13](modules/11-electrochemistry-corrosion-kinetics.md): **covered at idealized Nernst/Faraday/area-ratio level** | Nernst potential, Faraday mass loss, galvanic area ratio and conditional passivity/pitting limits are covered. Experimental polarization procedures and real compatibility are deferred. |
| Polymers, ceramics and composites | [Lesson 6](modules/06-polymers-ceramics-composites.md): **covered at introductory level** | Mn/Mw/PDI, Tg/Tm, ceramic flaws and Voigt–Reuss bounds are included. Polymer synthesis, ceramic processing and full anisotropic elasticity are deferred. |
| Multi-technique characterization | [Lab](labs/materials-characterization-lab.md): **covered for one synthetic CSV** | Structural, thermal, mass and mechanical channels are reconciled. No real acquisition, calibration experiment, instrument procedure or unique identification is supplied. |
| Constraints-based selection and cumulative synthesis | [Project](assignments/material-selection-project-guide.md) and [synthesis assignment](assignments/coursework-01-process-microstructure-synthesis.md): **covered as zero-point fictional rehearsals** | Hard constraints, specific stiffness, mass, energy, XRD, diffusion, corrosion and Weibull trade-offs are included. Standards, qualification, procurement and approval remain unresolved. |

## Link-only sources by module

| Module | Registered sources and exact use |
| --- | --- |
| 1 | MIT 3.091SC and 3.012 official comparators; existing `chemistry` prerequisite link. No source prose or exercises imported. |
| 2 | MIT 3.091SC syllabus and 3.012 calendar for crystallography/XRD breadth. Every crystal and peak value is newly invented. |
| 3 | Both MIT comparators for defects, kinetics and diffusion context. Fictional parameters are not empirical coefficients. |
| 4 | Both MIT comparators for phase and thermodynamic breadth. Local diagrams are prose-only and no heat-treatment procedure is given. |
| 5 | Existing `mechanics` prerequisite and MIT 3.091SC link. No structural derivation or source failure dataset imported. |
| 6 | Both MIT comparators plus existing `biomaterials-materials-3-051j` application link. Lab/project CSVs are original synthetic files. |
| 7 | MIT 3.091SC and 3.012 links for nonsteady diffusion breadth. All profile values are synthetic and non-operational. |
| 8 | MIT 3.012 and 3.091SC links for solution thermodynamics and spinodal context. Interaction parameters are invented. |
| 9 | MIT 3.024 Spring 2013 and 3.091SC links for electronic bands and semiconductor statistics. No device recipe imported. |
| 10 | MIT 3.024 Spring 2013 and 3.012 links for dielectric, magnetic and optical responses. All inputs are synthetic. |
| 11 | MIT 3.091SC and 3.012 links for electrochemistry and corrosion kinetics. No electrochemical test setting or alloy approval supplied. |
| 12 | MIT 3.091SC, 3.012 and 3.024 links for cumulative synthesis scope. Synthetic lot table is original and non-operational. |

## Remaining gaps

- Full quantum mechanics, Bloch band theory, statistical mechanics and semiconductor-device fabrication/physics.
- CALPHAD multi-component phase equilibria, coherent phase-field kinetics and composition-dependent diffusion modeling.
- Full diffraction physics, pattern refinement, microscopy/spectroscopy theory and validated multi-technique experiments.
- Advanced mechanical constitutive models, fatigue/fracture testing, experimental polarization curves and life prediction.
- Polymer synthesis/rheology, ceramic/composite fabrication and detailed anisotropic design.
- Instrument operation, heat-treatment recipes, fabrication settings, standard-specific compliance and material approval, deliberately excluded.
- Qualified scientific/engineering review, measured workload, independently collected physical data and graded assessment.
