# Chemical Engineering Foundations

**Maturity: partial. Version: 0.5.0.**

This original package is an **explicitly partial university-level survey and 14-week semester deepening**, not a complete or measured course. It offers **fourteen lesson routes in twelve thematic modules**: process variables/BFD-PFD/stream tables/units/degrees of freedom/balances; multistream/reactive/recycle systems and reconciliation; energy and simple binary VLE; fluid/heat/mass-transfer concepts; ideal reactors/selectivity/RTD; separation concepts with a synthetic process-reconciliation lab and optional integrated model-audit project in module six; followed by six semester-depth modules covering multicomponent/nonideal VLE, momentum shell balances and packed-bed/compressible bounds, transient Biot/Fourier/Sherwood scaling, multi-reaction selectivity and nonisothermal coupling, McCabe–Thiele and Kremser staged cascades, and linear process dynamics with inherent-safety boundary synthesis.

The package was developed with substantial AI assistance. It is **partial, unreviewed and formative-only**. It confers no credit, competency record, professional qualification, physical validation, process design or safety/release approval. All species are generic A/B/C/S and every process, scenario and datum is original synthetic teaching material.

## Prerequisites and distinct packages

General Chemistry II and Calculus II are required. Thermodynamics & Transport in Bioengineering, Probability, Biostatistics & Experimental Design, and Laboratory Measurement and Solution Preparation are recommended where the curriculum graph permits. These project-planned dependencies establish no university equivalency or admission eligibility.

Catalog-only thermodynamics, fluid-mechanics and heat-mass-transfer nodes are **not promoted** by this package. Their specialized full coverage, along with advanced process control, detailed plant design and quantitative risk assessment, remains separate in distinct packages.

## Routes and 14-week schedule

The fourteen weeks below are proposed study blocks, not measured instructional hours. Twelve manifest modules group the fourteen routes; module 6 contains the reconciliation lab and integrated project guide at weeks 7–8, and modules 7–12 span weeks 9–14.

| Week | Manifest module and lesson route |
| --- | --- |
| 1 | Module 1: [Process variables, flowsheets, units and material balances](modules/01-process-variables-flowsheets-balances.md) |
| 2 | Module 2: [Multistream and reactive balances, recycle and reconciliation](modules/02-reactive-balances-recycle-reconciliation.md) |
| 3 | Module 3: [State properties, energy balances and binary phase equilibrium](modules/03-energy-phase-equilibrium-flash.md) |
| 4 | Module 4: [Fluid, heat and mass transfer model concepts](modules/04-fluid-heat-mass-transfer.md) |
| 5 | Module 5: [Ideal reactors, selectivity, RTD and model boundaries](modules/05-ideal-reactors-selectivity-rtd.md) |
| 6 | Module 6: [Separation concepts and recovery–purity–energy trade-offs](modules/06-separation-concepts-tradeoffs.md) |
| 7 | Module 6: [Original synthetic process-reconciliation lab](labs/process-reconciliation-lab.md) and [CSV](labs/process-reconciliation.csv) |
| 8 | Module 6: [Integrated conceptual flowsheet and model-audit project guide](assignments/flowsheet-model-audit-project-guide.md) and [rehearsal CSV](assignments/flowsheet-audit-rehearsal.csv) |
| 9 | Module 7: [Multicomponent and nonideal vapor–liquid equilibrium](modules/07-multicomponent-nonideal-vle.md) |
| 10 | Module 8: [Momentum shell balances, packed beds and compressible bounds](modules/08-momentum-shell-balances-packed-beds.md) |
| 11 | Module 9: [Transient heat and mass transfer and analogy scaling](modules/09-transient-heat-mass-transfer-scaling.md) |
| 12 | Module 10: [Multi-reaction kinetics, selectivity and nonisothermal coupling](modules/10-multi-reaction-kinetics-nonisothermal.md) |
| 13 | Module 11: [Staged separation cascades: McCabe–Thiele and Kremser limits](modules/11-staged-separation-cascades.md) |
| 14 | Module 12: [Process dynamics, surge buffering and inherent-safety synthesis](modules/12-process-dynamics-safety-synthesis.md) |

## Assessment and study policy

Every route has three lesson objectives: eight of the twelve core reading routes carry seven public formative items and four retrieval cards each, Lessons 2, 12 and 14 carry eight items and four cards each, Lesson 5 carries nine items and four cards, the reconciliation lab (Week 7) carries seven items and three retrieval cards, and the integrated model-audit project guide (Week 8) carries six items and three retrieval cards, totaling **42 objectives, 14 outcomes, 102 items worth 128 practice points and 54 cards** overall (including 2 symbolic rational-expression checks and 2 interactive SVG coordinate-graph checks added in version 0.4.0, plus 2 four-criterion structured analytic-rubric audits added in version 0.5.0). Every lesson objective and course outcome has public practice mapping. Numerical practice comprises 52 base numeric items (24 from version 0.1.0 without variants, 16 from version 0.2.0 with seeded `authored-variants-v1` alternate variants, and 12 derivation-level items from version 0.3.0 with seeded `authored-variants-v1` alternate variants — 28 variant-backed items total) plus two two-field data-interpretation items (four numeric fields), all with authored absolute tolerances and independent arithmetic/misconception tests. None requires unit entry, significant-figure checking or dimensional checking in the grader, so learners must show units and derivations themselves.

The Case studio contains **six zero-point cases**: one integrative case and five optional project milestones. All rubric criteria carry zero points and all cases are self-assessment. Nothing is graded, and there are no protected examinations, deadlines or late penalties.

Rows reused within a lab scenario are **correlated records, not independent replicates**. Reconciliation is deterministic closure practice, not uncertainty-qualified inference. Missing measurements stay blank and unknown, never zero. Learners should report descriptive per-scenario closure rather than pooled-scenario independence claims.

## Honest boundaries

The lab and rehearsal CSVs are synthetic and public. No real production recipe, chemical identifier, hazardous operational condition, plant operating target, controller setting, line or pump sizing, equipment rating or relief sizing is supplied. No safety, release or operating approval is granted. Arithmetic closure is not proof of safe or feasible operation.

VLE exercises use declared synthetic K values or two-suffix symmetric Margules parameters only and reject invalid two-phase branches. Fluid, packed-bed, transient transfer, exchanger, reactor, cascade and surge results are conditional on reduced models. They do not establish correlation validity, detailed design, scale-up, controller tuning, operability or process safety.

## Sources and licensing

Readings, items, cards, cases and CSVs are original CC BY 4.0 content. Official comparator records from version 0.1.0 are [MIT 10.302 Transport Processes Fall 2004](https://ocw.mit.edu/courses/10-302-transport-processes-fall-2004/pages/syllabus/), [MIT 10.40 Chemical Engineering Thermodynamics Fall 2003](https://ocw.mit.edu/courses/10-40-chemical-engineering-thermodynamics-fall-2003/pages/syllabus/), [MIT 10.37 Chemical and Biological Reaction Engineering Spring 2007](https://ocw.mit.edu/courses/10-37-chemical-and-biological-reaction-engineering-spring-2007/pages/syllabus/) and [MIT 10.32 Separation Processes Spring 2005](https://ocw.mit.edu/courses/10-32-separation-processes-spring-2005/pages/syllabus/). Additional semester-depth comparators verified on 2026-12-14 for version 0.2.0 are [MIT 10.40 Calendar Fall 2003](https://ocw.mit.edu/courses/10-40-chemical-engineering-thermodynamics-fall-2003/pages/calendar/), [MIT 10.302 Calendar Fall 2004](https://ocw.mit.edu/courses/10-302-transport-processes-fall-2004/pages/calendar/), [MIT 2.51 Intermediate Heat and Mass Transfer Fall 2008](https://ocw.mit.edu/courses/2-51-intermediate-heat-and-mass-transfer-fall-2008/pages/syllabus/), [MIT 10.37 Lecture Notes Spring 2007](https://ocw.mit.edu/courses/10-37-chemical-and-biological-reaction-engineering-spring-2007/pages/lecture-notes/), [MIT 10.32 Calendar Spring 2005](https://ocw.mit.edu/courses/10-32-separation-processes-spring-2005/pages/calendar/), [MIT 10.450 Process Dynamics, Operations, and Control Spring 2006](https://ocw.mit.edu/courses/10-450-process-dynamics-operations-and-control-spring-2006/pages/syllabus/) and [MIT 10.34 Numerical Methods Applied to Chemical Engineering Fall 2015](https://ocw.mit.edu/courses/10-34-numerical-methods-applied-to-chemical-engineering-fall-2015/pages/syllabus/).

**Term verification:** the requested Spring 2012 10.40 and Fall 2005 10.32 URLs returned HTTP 404 on 2026-11-26. Official search and retrieved pages identify 10.40 as Fall 2003 and 10.32 as Spring 2005; those verified records are used rather than fabricating the requested terms. Existing chemistry, transport, statistics and control mappings provide prerequisite/concept links where accurate.

All sources are **link-only**: no third-party prose, figures, tables, problems, datasets, code or operating procedures are imported. See the [source map](source-map.json), [scope crosswalk](scope-crosswalk.md) and [source registry](../../sources/registry.json). Topic alignment establishes no scientific review, course equivalence or endorsement.
