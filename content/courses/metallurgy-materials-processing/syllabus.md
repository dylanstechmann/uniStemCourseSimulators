# Metallurgy and Materials Processing: Microstructure, Heat Treatment & Failure Analysis

Version: 0.1.0.

## Course description

A university-level survey of physical metallurgy and materials processing built around quantitative calculations rather than descriptive recall. The package starts with crystal structures, planar density and defect populations, moves through binary phase diagrams and the lever rule, Fick and Arrhenius diffusion with carburising profiles, classical nucleation and JMAK transformation kinetics, Fe-Fe3C microstructures and pearlite spacing, TTT and CCT behaviour with austenitising, quenching and Hollomon-Jaffe tempering, Orowan precipitation hardening and Lifshitz-Slyozov-Wagner coarsening in aluminium alloys and nickel superalloys, Hollomon and Taylor strain hardening with recovery and recrystallisation, Chvorinov solidification and riser feeding, weld heat input and heat-affected-zone metallurgy, Faraday and Pilling-Bedworth corrosion with parabolic oxidation, Griffith, stress-intensity, Paris-law and Larson-Miller failure analysis, and hardness, tensile and materials-selection testing, and closes with a five-link synthetic alloy and process dossier. Original, unreviewed and formative-only.

## Status and scope

This package is part of a personal hobby and learning open-source STEM project developed with substantial AI assistance. It is an original, unreviewed, formative-only partial package (maturity: partial) and provides no university credit or semester equivalency. Every alloy composition, hardness value, hardenability and tempering table, casting modulus, weld heat input, corrosion rate and fatigue life is a `synthetic-original` teaching model; all third-party sources are link-only comparators or references. The material is strictly non-operational: it includes no heat-treatment specification, no welding procedure qualification, no machine-safety authorization, no production release approval and no structural sign-off, and it must not be used to certify a real component.

## Prerequisites

Materials Science (`materials-science`), Thermodynamics (`thermodynamics`), Mechanics of Materials (`mechanics-of-materials`) and Materials Engineering & Fabrication (`materials-engineering-fabrication`); recommended Statistics (`statistics`), Physical Chemistry (`physical-chemistry`) and Fluid Mechanics (`fluid-mechanics`).

## 14-week schedule

| Week | Topic | Lesson | Assessment |
|---|---|---|---|
| 1 | Crystal structures, planar density and point and line defects | mmp-1 | mmp-1-practice |
| 2 | Binary phase diagrams, the lever rule and the Gibbs phase rule | mmp-2 | mmp-2-practice |
| 3 | Diffusion: Fick's laws, Arrhenius dependence and carburising profiles | mmp-3 | mmp-3-practice |
| 4 | Nucleation, grain growth and transformation kinetics | mmp-4 | mmp-4-practice |
| 5 | Iron-carbon steels: Fe-Fe3C microstructures and pearlite | mmp-5 | mmp-5-practice |
| 6 | TTT and CCT curves, austenitising, quenching and tempering | mmp-6 | mmp-6-practice |
| 7 | Precipitation hardening: aluminium alloys and nickel superalloys | mmp-7 | mmp-7-practice |
| 8 | Work hardening, recovery and recrystallisation | mmp-8 | mmp-8-practice |
| 9 | Casting and solidification: Chvorinov, risers and shrinkage | mmp-9 | mmp-9-practice |
| 10 | Welding, joining and heat-affected zones | mmp-10 | mmp-10-practice |
| 11 | Aqueous corrosion and high-temperature oxidation | mmp-11 | mmp-11-practice |
| 12 | Fracture, fatigue and creep failure analysis | mmp-12 | mmp-12-practice |
| 13 | Materials selection and mechanical testing | mmp-13 | mmp-13-practice |
| 14 | Capstone dossier rehearsal, alloy and process project, and failure case | mmp-14 | mmp-project-rehearsal-practice, mmp-integrative-project, mmp-case |

## Learning outcomes

- **mmp-outcome-1** (analyze): Quantify crystal structure, defect populations, phase equilibria and diffusion kinetics from lattice geometry, mass balance and Arrhenius transport.
- **mmp-outcome-2** (analyze): Predict microstructure evolution from a thermal schedule across nucleation, grain growth, Fe-Fe3C transformations, TTT/CCT behaviour, precipitation and recrystallisation.
- **mmp-outcome-3** (apply): Specify and audit heat-treatment, casting and welding parameters using hardenability, cooling-rate, modulus, heat-input and feeding calculations.
- **mmp-outcome-4** (evaluate): Evaluate corrosion, oxidation, fracture, fatigue and creep failure modes with electrochemical, fracture-mechanics and life-prediction models.
- **mmp-outcome-5** (evaluate): Audit synthetic test and process datasets with strict missing-data hygiene and independently recompute hardness, tensile and materials-selection quantities.
- **mmp-outcome-6** (create): Integrate composition, process, life and cost screens into an alloy and process dossier while stating the non-operational scope of every result.

## Assessment and grading

All 16 assessments are formative or self-assessment: 13 topical practice sets, one data-analysis rehearsal set covering the synthetic dossier, one optional ungraded Case Studio project and one ungraded Case Studio failure-mechanism case. Public practice solutions are released after an attempt for self-study. There are no summative grades, deadlines, late penalties or protected exam keys, and the project is worth zero points.

## Readings and synthetic resources

Each of the 14 lessons includes an original Markdown reading of roughly one thousand words with LaTeX derivations and a fully worked numerical example, and between five and eight public practice items (96 in total: 48 numeric, 14 single-choice, 14 multiple-select, 13 data-interpretation, 3 AST-allowlisted SymPy symbolic, 2 fixed-axis coordinate-graph and 2 four-criterion structured items, 13 of the numeric items carrying seeded variant sets), and four retrieval cards (56 in total). Three synthetic laboratory tables support reconciliation (`labs/tensile-hardness-microstructure-synthetic.csv`, `labs/jominy-tempering-hardenability-synthetic.csv` and `labs/casting-weld-solidification-synthetic.csv`), together with `assignments/capstone-alloy-process-dossier-candidates.csv` and a separate worked example (`assignments/capstone-alloy-process-worked-example.md`). Every CSV row is tagged `synthetic-original`.

## Comparator alignment

The nearest open-course comparators are MIT OCW 3.091SC Introduction to Solid State Chemistry (Fall 2010 edition), which covers crystal structures, unit cells, point defects, phase diagrams and diffusion from a chemistry standpoint, at [https://ocw.mit.edu/courses/3-091sc-introduction-to-solid-state-chemistry-fall-2010/](https://ocw.mit.edu/courses/3-091sc-introduction-to-solid-state-chemistry-fall-2010/), and MIT OCW 3.012 Fundamentals of Materials Science (Fall 2005 edition), which covers phase equilibria, diffusion, nucleation and growth, and the iron-carbon system from a materials-science standpoint, at [https://ocw.mit.edu/courses/3-012-fundamentals-of-materials-science-fall-2005/](https://ocw.mit.edu/courses/3-012-fundamentals-of-materials-science-fall-2005/). Both comparators are link-only: no lecture notes, problem sets, figures or prose are reproduced, and this package is not equivalent to either course.

| Topic | Status in this package | Basis |
|---|---|---|
| Crystal structure, planar density, defect populations | Covered | Lesson 1 computes density, planar density, Burgers vector, Schmid-resolved shear and vacancy fractions |
| Phase diagrams and the lever rule | Covered | Lesson 2 applies the lever rule forwards and in reverse and counts degrees of freedom |
| Diffusion and carburising | Covered | Lesson 3 derives Fick's laws, evaluates Arrhenius diffusivity and solves the error-function profile |
| Nucleation, growth and JMAK kinetics | Covered | Lesson 4 derives the critical nucleus, wetting factor and transformation fraction |
| Fe-Fe3C microstructures | Covered | Lesson 5 computes proeutectoid, pearlite and cementite fractions and spacing |
| TTT/CCT, quenching and tempering | Covered | Lesson 6 computes cooling rates, martensite fraction and the Hollomon-Jaffe parameter |
| Precipitation hardening | Covered | Lesson 7 computes Orowan stress, particle spacing and coarsening |
| Strain hardening and annealing | Covered | Lesson 8 computes Hollomon flow stress, Taylor stress and recrystallisation kinetics |
| Casting and solidification | Covered | Lesson 9 applies Chvorinov's rule, riser sizing and shrinkage accounting |
| Welding and heat-affected zones | Covered | Lesson 10 computes heat input, t8/5, carbon equivalent and dilution |
| Corrosion and oxidation | Covered | Lesson 11 applies Faraday's law, the Pilling-Bedworth ratio and the parabolic rate law |
| Fracture, fatigue and creep | Covered | Lesson 12 computes Griffith stress, stress intensity, Paris life and Larson-Miller rupture time |
| Mechanical testing and selection | Covered | Lesson 13 computes hardness conversion, tensile quantities and material indices |
| CALPHAD multicomponent equilibria | Absent | Only binary diagrams and simple lever-rule bookkeeping are treated; no thermodynamic database calculation is implemented |
| Thermo-mechanical finite-element simulation | Deferred | No residual-stress, distortion or quench simulation is implemented; the dossier screens are closed-form teaching correlations |
| Grossmann hardenability and Jominy correlation | Shallow | A synthetic teaching correlation stands in for the standard multiplying-factor analysis and is labelled as such |
| Fitness-for-service and defect-tolerance standards | Deferred | Failure calculations are teaching models and do not implement a recognised assessment procedure |

## Sources and comparator access

All six third-party comparator and reference sources are strictly link-only and registered in `content/sources/registry.json`: `mmp-mit-3-091`, `mmp-mit-3-012`, `mmp-mit-3-032`, `mmp-mit-3-37`, `mmp-nist-mml` and `mmp-doe-material-science`. Access status logged on 2027-01-01: `url-checked-not-imported`. Link-only URLs do not imply endorsement, licensing or course equivalence; zero third-party prose, figures, problems or measured datasets were imported.

## Library and accessibility notes

Equations are authored in LaTeX with plain-text interpretations. No third-party figures or diagrams are imported. Formal accessibility review and assistive-technology verification of LaTeX and tabular CSV summaries remain pending (`unreviewed`). Learners can open the synthetic CSV files in any plain-text editor, spreadsheet or Python script.
