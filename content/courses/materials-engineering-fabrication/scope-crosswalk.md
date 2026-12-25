# Materials Engineering for Fabrication scope crosswalk

This crosswalk covers version 0.5.0, an explicitly partial advanced university/industry design-review survey with fourteen routes grouped into twelve modules across a fourteen-week semester sequence (100 formative practice items including 54 authored numeric variants and +2 AST-allowlisted `symbolic` / +2 fixed-axis `graph` items added in Wave 16D on 2026-12-24, alongside 54 retrieval cards and 6 zero-point Case Studio entries). It was compiled with AI assistance on 2026-11-26, updated on 2026-12-01 for 0.2.0, expanded on 2026-12-14 for 0.3.0, deepened on 2026-12-22 for 0.4.0 with first-principles KaTeX derivations across all twelve core modules from the original local readings and official public comparator pages, and updated on 2026-12-24 for 0.5.0. It is an **agent-run comparison**, not scientific, engineering, statistical, metrology, standards or release review. Topic alignment establishes no equivalence, credit, endorsement, physical validation, supplier approval or production readiness.

## Comparator boundaries

[MIT OCW 2.008 Design and Manufacturing II, Spring 2025 — calendar](https://ocw.mit.edu/courses/2-008-design-and-manufacturing-ii-spring-2025/pages/calendar/) sequences injection molding, thermoforming, CAD/CAM and CNC, metal cutting, assembly/disassembly, joining, quality and SPC, design review, manufacturing planning/cost/system simulation, forming, casting and additive processes, plus a yo-yo project. This package compares those topics at a non-operational design-review level. It deliberately imports none of the lectures, labs, CAD/CAM, homework, quizzes, project or machine settings.

[MIT OCW 2.830J Control of Manufacturing Processes (SMA 6303), Spring 2008 — calendar](https://ocw.mit.edu/courses/2-830j-control-of-manufacturing-processes-sma-6303-spring-2008/pages/calendar/) covers manufacturing variation, probability models, parameter estimation, sampling, hypotheses, Shewhart SPC, capability, alternative/advanced/multivariate SPC, yield, ANOVA, factorial/fractional models, response surfaces, robustness, nested variance components and sequential experimentation. The local package selects measurement/subgroup/control/capability/yield foundations only. The requested short URL without `sma-6303` returned HTTP 404; the verified official calendar linked here is the registered source.

[MIT OCW 3.032 Mechanical Behavior of Materials, Fall 2007 — syllabus](https://ocw.mit.edu/courses/3-032-mechanical-behavior-of-materials-fall-2007/pages/syllabus/) connects continuum and atomistic/molecular mechanical behavior, elastic/plastic deformation, creep, fracture and processing across metals, ceramics and (bio)polymers, with physical laboratories. Local process–structure–property instruction is selective and paper-only; it does not reproduce those laboratories or deeper mechanical behavior.

The [NIST/SEMATECH Engineering Statistics Handbook process monitoring/control chapter](https://www.itl.nist.gov/div898/handbook/pmc/pmc.htm) covers process-control concepts, capability, acceptance sampling, univariate/multivariate charts, time-series models and a case study. It is a link-only methods reference; no acceptance-sampling plan, source table, dataset or procedure is imported.

[MIT OCW 3.044 Materials Processing, Spring 2013 — syllabus](https://ocw.mit.edu/courses/3-044-materials-processing-spring-2013/pages/syllabus/) develops heat/mass transport scaling, solidification, viscous forming and powder consolidation. Local Module 8 extracts Chvorinov scaling, linearized pattern shrinkage and elastic thermal-mismatch bounds without numerical solidification PDEs or pouring recipes.

[MIT OCW 3.063 Polymer Physics, Spring 2007 — syllabus](https://ocw.mit.edu/courses/3-063-polymer-physics-spring-2007/pages/syllabus/) and [MIT OCW 3.11 Mechanics of Materials, Fall 1999 — syllabus](https://ocw.mit.edu/courses/3-11-mechanics-of-materials-fall-1999/pages/syllabus/) cover polymer structure/viscoelasticity, composite micromechanics, laminate theory, stress concentration and fatigue. Local Module 9 develops calorimetric conversion, Voigt/Reuss bounds and simplified bilayer warpage scaling without autoclave schedules or full tensor finite-element codes.

[MIT OCW 2.002 Mechanics and Materials II, Spring 2004 — syllabus](https://ocw.mit.edu/courses/2-002-mechanics-and-materials-ii-spring-2004/pages/syllabus/) develops multiaxial stress, fracture mechanics, fatigue and time-dependent deformation. Local Module 10 pairs Merchant shear-plane force decomposition and kinematic cusp geometry with fatigue notch factor bounds while keeping machine speeds, feeds and toolpaths absent.

[MIT OCW 3.37 Welding and Joining Processes, Fall 2002 — syllabus](https://ocw.mit.edu/courses/3-37-welding-and-joining-processes-fall-2002/pages/syllabus/) explores joining physics, thermal metallurgy, brazing and adhesive bonding. Local Module 11 covers weld dilution, Volkersen shear-lag decay length and independent NDE detectability bounds without operational welding procedures or currents.

The [NIST/SEMATECH Engineering Statistics Handbook Assessing Product Reliability chapter](https://www.itl.nist.gov/div898/handbook/apr/apr.htm) covers lifetime distributions including Weibull modeling, censoring and reliability estimation. Local Module 12 uses two-parameter Weibull survival, bounded corrosion wall margin, series survival and R0–R5 readiness synthesis without importing handbook tables or datasets.

Existing MIT 3.091SC and 3.012 records provide materials foundations; `mechanics` supports load/mechanics prerequisites; `statistics` supports variance, sampling and independence. Their old mappings remain intact. Chemical Engineering Foundations is an optional acyclic process/monitoring cross-link, not evidence of deeper cure, transport, reaction or quality coverage.

## Topic status

**Covered** means an original local reading develops the topic with examples and public practice. **Shallow** means selected foundations are present but substantial depth remains. **Absent/deferred** means deliberately not taught here.

| Topic | Local route and status | Comparator and remaining boundary |
| --- | --- | --- |
| Service requirements and selection | [Lesson 1](modules/01-service-requirements-selection.md): **covered at design-review level** | Loads/temperature/media/wear/lifecycle/cost/throughput and evidence uncertainty are included. Full design optimization, supplier analysis and qualification are deferred. |
| Process–structure–property and defects | [Lesson 2](modules/02-process-structure-property-defects.md): **covered conceptually with bounded arithmetic** | Heat treatment, forming, residual stress, porosity, cure, fiber orientation and scatter are included. Detailed constitutive, transformation, fatigue/fracture and physical testing depth remains in later work. |
| Machining/casting/forming/molding/additive/powder routes | [Lesson 3](modules/03-process-comparison-dfm-dfa.md): **covered comparatively; shallow by design** | MIT 2.008 develops many with laboratories and analysis. Local comparison omits process physics derivations and all operating settings. |
| Welding/adhesive joining and DFM/DFA | Lesson 3: **covered at evidence-plan level** | Joint mechanisms, distortion, interface, aging, inspection and process-plan logic are included. Detailed joint design, procedures and qualification are absent/deferred. |
| Datums/GD&T/fits/stacks | [Lesson 4](modules/04-datums-gdt-fits-tolerance-stacks.md): **covered conceptually with synthetic arithmetic** | Worst-case and independent RSS are distinct. Full GD&T standards syntax, GPS standards, covariance/tail models and drawing approval are deferred. |
| Metrology and gauge R&R | [Lesson 5](modules/05-metrology-spc-capability-yield.md): **covered at concepts/evidence-design level** | Resolution, bias, repeatability/reproducibility and repeated-reading boundaries are included. Real ANOVA gauge R&R and calibration procedures are absent/deferred. |
| Subgrouping, charts, Cp/Cpk and yield | Lesson 5 and [lab](labs/fabrication-evidence-lab.md): **covered with stability/pooling boundaries** | MIT 2.830J and NIST cover much broader SPC, DOE and time-series material. Local unstable/improperly pooled Cp/Cpk is withheld, not rescued by arithmetic. |
| Drawing/BOM, risk and supplier evidence | [Lesson 6](modules/06-release-evidence-governance.md): **covered as evidence-gap review** | Revision, risk, control-plan, lot, first-article, nonconformance and change-control links are included. Standard-specific compliance and supplier approval are excluded. |
| Fabrication evidence lab | [Lab](labs/fabrication-evidence-lab.md): **covered for one original synthetic CSV** | Sixteen actual parts across four lots, repeated readings, clearances, stable-only capability and yields are recomputed. No physical validation or production capability exists. |
| Release-evidence project | [Project](assignments/release-gap-analysis-project-guide.md): **covered as zero-point fictional rehearsal** | Five scenarios test evidence gates and dispositions. Only R04 is synthetic_review_complete; real authorized release remains outside. |
| R0–R5 fabrication readiness levels and holds | [Lesson 9](modules/07-fabrication-readiness-levels.md) and [readiness ladder CSV](labs/readiness-ladder.csv): **covered as synthetic readiness-gate review** | Ten synthetic rows enforce R0/R1 concept/visual caps, R2 automated slicer bounds, mandatory R3/R4 uncertainty and role-only zero-PII attribution, and fail-closed R5 holds. Cross-linked with [agriculture-construction-habitats Lessons 15–17](#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-15) (`BG-001..015` unresolved build gates and multi-site applicability boundaries). Real hardware testing and manual R5 release remain outside. |
| Solidification, pattern shrinkage and thermal stress | [Lesson 10](modules/08-solidification-shrinkage-thermal-stress.md): **covered with bounded scaling models** | Chvorinov modulus hierarchy, linearized β_V/3 pattern allowance and elastic mismatch upper bounds are included. Coupled CFD solidification and pouring recipes remain absent/deferred. |
| Polymer cure conversion, warpage and composite bounds | [Lesson 11](modules/09-polymer-cure-composite-laminates.md): **covered with analytical laminate bounds** | Calorimetric conversion, Voigt/Reuss bounds and simplified bilayer warpage scaling are included. Full ABD tensor FEA and thermal cure schedules remain absent/deferred. |
| Subtractive mechanics, surface integrity and fatigue notch | [Lesson 12](modules/10-subtractive-surface-integrity-fatigue.md): **covered at mechanistic and notch-knockdown level** | Orthogonal shear force, parabolic cusp geometry and Neuber/Peterson notch knockdown are included. Machine speeds, feeds, toolpaths and physical fatigue testing remain absent/deferred. |
| Joining dilution, Volkersen shear-lag and NDE POD | [Lesson 13](modules/11-joining-mechanics-nde-pod.md): **covered at analytical screening level** | Fusion dilution, symmetric Volkersen shear-lag length and independent NDE probability combination are included. Weld procedures, currents and probe calibration remain absent/deferred. |
| Weibull reliability, corrosion margin and DFM synthesis | [Lesson 14](modules/12-weibull-reliability-dfm-synthesis.md): **covered as bounded synthesis review** | Two-parameter Weibull survival, uniform wall-loss margin, galvanic area hazards, series survival and fail-closed R0–R5 synthesis are included. Censored MLE fitting and real lot release remain outside. |

## Link-only sources by module

| Module | Registered sources and exact use |
| --- | --- |
| 1 | MIT 2.008, MIT 3.032, existing mechanics and owner open-construction-equipment application link. No source exercises or design artifacts imported. |
| 2 | MIT 3.032, existing MIT 3.091SC/3.012/mechanics and MIT 2.830J for materials, mechanics and variation breadth. |
| 3 | MIT 2.008 for process-family breadth and owner application context. Every scenario and arithmetic input is newly invented. |
| 4 | MIT 2.008 for assembly/design review/measurement context and existing statistics for variance/independence. No GD&T standard copied. |
| 5 | MIT 2.830J, NIST/SEMATECH and statistics for monitoring/capability/metrology context. No source data or sampling plan imported. |
| 6 | MIT/NIST/statistics plus three owner repositories as link-only evidence/application context. Lab/project CSVs are original synthetic files. |
| 7 | Four owner repositories (`open-construction-equipment`, `follow-me-drone-agent`, `open-perfusion-rig`, `bioprinting-workbench`) as link-only R0–R5 readiness context plus cross-link to `agriculture-construction-habitats` Lessons 15–17. `readiness-ladder.csv` is an original synthetic file. |
| 8 | MIT OCW 3.044 (`fab2-mit-ocw-3-044-spring-2013-syllabus`) for solidification and thermal-mismatch processing breadth. |
| 9 | MIT OCW 3.063 (`fab2-mit-ocw-3-063-spring-2007-syllabus`) and MIT OCW 3.11 (`fab2-mit-ocw-3-11-fall-1999-syllabus`) for polymer conversion and composite laminate bounds. |
| 10 | MIT OCW 2.002 (`fab2-mit-ocw-2-002-spring-2004-syllabus`) and MIT OCW 3.11 (`fab2-mit-ocw-3-11-fall-1999-syllabus`) for cutting mechanics and fatigue-notch sensitivity breadth. |
| 11 | MIT OCW 3.37 (`fab2-mit-ocw-3-37-fall-2002-syllabus`) for fusion-zone dilution, adhesive shear-lag and joining inspection breadth. |
| 12 | NIST/SEMATECH Assessing Product Reliability (`fab2-nist-sematech-product-reliability`) and MIT OCW 2.002 (`fab2-mit-ocw-2-002-spring-2004-syllabus`) for Weibull reliability and structural-margin context. |

## Remaining gaps

- Detailed process physics, machine operation, feeds/speeds, CNC toolpaths, weld parameters, cure schedules, machine setups and process qualification.
- Full GD&T/GPS standards, formal drawing approval, advanced covariance/tail tolerance models and geometric inspection procedures.
- Physical gauge R&R/calibration, DOE, multivariate/time-series SPC, acceptance sampling, validated capability, censored Weibull MLE fitting and independently collected production data.
- Full mechanical design, coupled multi-physics casting/cure FEA, detailed joint/life design, quality-system regulation, supplier approval, procurement and production release.
- Qualified scientific/engineering/safety/statistical/metrology/standards/accessibility review, measured workload and named authorized human release.
