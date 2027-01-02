# Wet-lab practice track: layer outlines

Drafted with AI assistance on 2026-10-30 as a planning record for the [wet-lab practice plan](WET_LAB_PRACTICE_PLAN.md). These are outlines, not instruction: layers 0–4 are built at the versions shown, while later layers remain outlines, and nothing here has been reviewed by a laboratory professional, a biosafety officer or a certifying body. Scope sources are named for each layer; public-domain US federal works may be adapted with attribution, and everything else is link-only.

## Layer 0: `lab-measurement` (built, 0.5.0 — 9 lessons, 99 practice items, 40 cards)

The original six-lesson outline (the built package now runs 9 lessons across 8 blocks, adding titration/volumetric analysis and formal uncertainty at the bench): concentration and solution preparation; dilutions and dilution series; measuring volume and checking pipettes; balances and weighing; pH measurement and buffer preparation; spectrophotometry and standard curves. Bench protocols: micropipette gravimetric verification; decimal dilutions and the aerobic plate count.

## Layer 1: `lab-biosafety` (built, 0.5.0 — 9 lessons, 99 practice items, 40 cards)

Scope: BMBL 6th edition (Sections II–IV, Appendices A, B, C, H), OSHA 29 CFR 1910.1030, 1910.1450 and 1910.1200; all US federal works.

| Lesson | Main source | Bench protocol |
| --- | --- | --- |
| 1. Biological risk assessment: hazard and risk, agent and procedure hazards, routes of laboratory-associated infection, hierarchy of controls, the six-step process | BMBL Section II | — |
| 2. Biosafety Levels 1 and 2: containment elements, BSL-2 standard and special practices, safety equipment and facilities, entrance signs | BMBL Sections III–IV | — |
| 3. Biological safety cabinets: protections, Class I/II/III and Class II types, inflow volume, selection, placement, certification and UV | BMBL Appendix A | Class II BSC session with a spill (built) |
| 4. Decontamination, disinfection and sterilization: definitions, resistance ranking, disinfectant activity, bleach dilution, D-values and SAL, autoclave verification | BMBL Appendix B | Autoclave waste-load validation (built) |
| 5. Human cells and tissues, bloodborne pathogens and exposure response | BMBL Appendix H; OSHA 1910.1030 | Exposure incident first response (built) |
| 6. Chemical hygiene, hazard communication and transport of infectious substances | OSHA 1910.1450 and 1910.1200; BMBL Appendix C | Planned: read an SDS and a label under time pressure |

Currently `0.5.0` with 99 practice items (including Wave 6M numeric and Wave 18D symbolic/graph additions), 40 cards, a self-check case, an optional iPSC biosafety plan project and a crosswalk against the ABSA CBSP examination outline. The table records the original six-lesson outline; the package now adds lessons 7–8 on respiratory protection and occupational exposure awareness, and on oversight beyond BSL-2 (NIH Guidelines, IBC review, select agents and higher containment). Still planned: an SDS and label protocol.

## Layer 2: `cell-culture-practice` (ten-lesson partial, 0.9.1 — 10 lessons, 127 practice items, 40 cards; all outlined lessons plus two bounded gap-closing lessons written)

Scope: BMBL Appendix H (human and primate cells); FDA aseptic-processing guidance; Geraghty et al. cell-line guidelines (link only); ISSCR *Standards for Human Stem Cell Use in Research* (2023, link only, used in lesson 7); manufacturer-neutral practice. Candidate open protocols are to be checked one by one for license and parameters.

| Lesson | Topics | Bench protocol |
| --- | --- | --- |
| 1. Aseptic technique (**built**) | working order in the cabinet, what breaks sterility, media and reagent handling, contamination routes | Aseptic medium change with hidden contamination events (built) |
| 2. Media, supplements and reagent preparation (**built**) | osmolality and pH of media, serum and serum-free systems, filter sterilization, storage and expiry | Filter-sterilize and QC a supplemented medium (built) |
| 3. Passaging adherent and suspension cells (**built**) | confluence, dissociation agents, split ratios, seeding density arithmetic, population doublings | Passage an adherent line to a target density (built) |
| 4. Counting cells and viability (**built**) | hemocytometer geometry, trypan blue, counting rules, Poisson error; automated counters named only | Hemocytometer count with sampling error (built) |
| 5. Cryopreservation and thawing (**built**) | cryoprotectants, cooling rate, storage in liquid nitrogen vapour, thaw and recovery | Freeze and thaw with viability outcomes (built; 13 actions, 15 checkpoints) |
| 6. Contamination: bacteria, fungi, mycoplasma and cross-contamination (**built**) | recognition, mycoplasma testing methods, quarantine, authentication by STR profiling | Diagnose a contaminated culture from clues (built; nine actions, 13 checkpoints) |
| 7. Human pluripotent stem cells (**built**) | feeder-free culture on matrix, colony morphology and differentiation, passaging as clumps, karyotype and pluripotency checks (link-only ISSCR reporting standards) | Maintain an hPSC culture without spontaneous differentiation (built; 12 actions, 17 checkpoints) |
| 8. Records and traceability (**built**) | cell-bank tiers, passage/PDL records, lot tracking, labelling and ALCOA handoff | —; no protocol by design |
| 9. Suspension-culture growth and seeding/split arithmetic (**built**) | suspension growth modes, seeding density, split-ratio and fresh-medium arithmetic, PDL/doubling time, vessel and aggregate awareness, sampling representativeness | —; no protocol by design |
| 10. Manual versus automated and fluorescent counting comparison (**built**) | manual hemocytometer versus automated image-based versus fluorescent AO/PI-type viability counting awareness, paired method-comparison arithmetic from a synthetic CSV, Poisson comparison, interference, validation and linearity | —; no protocol by design |

The aseptic protocol is built with synthetic labels and hidden events: an expired medium lot, a dirty cabinet interior, a visibly culturable medium contaminant and a mollicute-contaminated lot that can pass 0.22 µm filtration. It checks pre-work inspection, clean-to-dirty layout, one-cell-line rules, sterile-to-sterile manipulation, containment, waste decontamination, sterility-control incubation and a dedicated mycoplasma test. Its T-75 volume, zone labels, one-bottle rule, probabilities, visible-growth threshold and simplified assay are declared simulation values, not laboratory acceptance criteria. Lesson 1 cites FDA aseptic-processing guidance, Geraghty et al. (2014) and current BMBL Appendix H.

The supplemented-medium protocol is built with 14 actions and 14 checkpoints for supply inspection, stock-volume and pre-filtration QC decisions, filter selection/priming/assembly, integrity testing, inventory and lot traceability, sterility incubation, dedicated mollicute testing, storage and release quarantine. Its 500 mL formulation, QC windows, 98% recovery, dates, hidden events and simplified assays are simulation choices, not laboratory acceptance criteria or physical validation. Lesson 2 uses Eagle (1955), three Thermo Fisher pages and Geraghty et al. as link-only references, with the FDA incubation schedule adapted with attribution.

The adherent-passage protocol is built with 15 actions and 16 checkpoints for inspection/disposition, wash and dissociation, detachment, neutralization, collection, learner-entered counts, target-density seeding and PDL records. Suspension passaging is conceptual only. Confluence thresholds, exact T-75 volumes, tally transformations, viability penalties, target density, PDL convention and tolerances are simulation choices. Incubation records conditions without predicting attachment or growth. Lesson 3 uses three Thermo Fisher Gibco pages as link-only references.

The hemocytometer protocol is built with synthetic non-human fields, interactive top/left versus bottom/right boundary decisions, stain classification, two-chamber tallies and calculations for viable-cell concentration, viability and Poisson counting uncertainty. Its geometry, dilution and acceptance ranges are declared simulation values, not a reproduced manufacturer protocol. Lesson 4 cites Marienfeld counting-chamber documents for geometry, Student (1907) for Poisson counting error, Strober (2015) for trypan blue and BMBL Appendix H pp. 466–468. Protocol 0.1.1 narrows the generated concentration to 0.5–1.5 × 10⁶ cells/mL so that a correctly mixed twofold field stays inside the 20–80-cell range; under 0.1.0 most runs exceeded it, and the density checkpoint could not be met without failing the dilution checkpoint.

The package `cell-culture-practice` 0.9.1 now contains all eight outlined lessons plus two bounded gap-closing lessons with KaTeX `latex-with-text-alternative` mathematical rendering (upgraded in Wave 19D), 127 practice items and 176 points (including Wave 18D symbolic and fixed-axis graph additions, Wave 21D structured analytic-rubric additions and Wave 23 lesson 9–10 arithmetic), 40 cards, ten zero-point self-check cases, one synthetic CSV and a source crosswalk; it has no project. Lesson 5 adds a 13-action/15-checkpoint synthetic freeze/thaw model with presentation-only number formatting and quarantine pending QC. Lesson 6 adds a nine-action/13-checkpoint contamination model requiring all five linked flasks to be inspected and quarantined before interventions and a learner-recorded STR match for reviewed clear release. Lesson 7 adds a 12-action/17-checkpoint synthetic hPSC maintenance model with public pre-score evidence, current-day completion locks, independent QC request gates and terminal missed-feed accounting. Lesson 8 adds synthetic three-table lot genealogy, PDL repair and ALCOA handoff with no bench protocol, model, simulator link or checkpoint count. Lesson 9 adds conceptual suspension-culture seeding, split, PDL and doubling-time arithmetic with vessel and aggregate awareness; lesson 10 adds awareness-level manual versus automated and fluorescent counting comparison with a synthetic paired CSV and no new bench protocol or simulator. All seven protocols and every lesson remain synthetic and physically unvalidated. No protocol or lesson here establishes human-cell handling competency.

## Layer 3: `molecular-lab-practice` (built, 0.1.0 — 14 lessons, 78 practice items, 56 cards)

Scope: ASCP BOC MB(ASCP) examination content guideline, molecular techniques and laboratory operations sections (link only; the March 2023 revision was read from an archived copy, and the current revision must be checked before revising or deepening layer 3). The table records the original eight-lesson outline; the built `0.1.0` package extends it to 14 lessons. None of the original layer-3 outline protocols in the table below is built; the `0.1.0` package links only the optional existing `ddpcr-vector-titer-and-contamination-triage` protocol in lesson 7.

| Lesson | Topics | Bench protocol |
| --- | --- | --- |
| 1. Nucleic acid isolation | manual and automated methods, lysis chemistry, column and bead binding | Extract DNA and RNA with yield outcomes |
| 2. Quantity and quality of nucleic acid | A260 conversions, A260/A280 and A260/A230 ratios, fluorometry, integrity numbers | Read a spectrum and decide whether to proceed |
| 3. Gel and capillary electrophoresis | agarose percentage and resolution, ladders, staining, capillary sizing | Run and interpret a gel with hidden errors |
| 4. PCR design and optimization | primer design rules, Tm, annealing, Mg²⁺, controls, gradient PCR | Optimize a failing PCR |
| 5. Real-time PCR and RT-qPCR | efficiency from standard curves, Cq, ΔΔCq, melt curves, reference genes, no-template and no-RT controls | Analyse a qPCR run with contamination clues |
| 6. Sequencing | Sanger chemistry and traces, next-generation library basics, coverage and quality scores | Read a Sanger trace and call a variant |
| 7. Contamination control and one-way workflow | pre- and post-amplification areas, UNG, decontamination, monitoring | Trace the source of amplicon contamination |
| 8. Assay validation and troubleshooting | accuracy, precision, LOD, reportable range, controls and proficiency testing | — |

## Layer 4: `lab-quality-systems` (built, 0.1.0 — 14 lessons, 84 practice items, 56 cards)

Scope: ASCP MB laboratory-operations section (link only); 21 CFR Part 58 (GLP) and 42 CFR Part 493 (CLIA), both US federal works.

Built as a 14-lesson, 14-block `0.1.0` partial package: record integrity and documentation (ALCOA-plus, review, retention, attribution), SOP and document control, change control and training linkage, equipment qualification/calibration/maintenance, equipment-investigation arithmetic, QC and proficiency testing, QC arithmetic and rule limits, deviations/nonconformities/investigations, CAPA, competency assessment and training records, training/competency audit arithmetic, test-system categories (RUO, ASR, IVD, LDT) and the regulators, and an integrated quality-system audit capstone. It ships four synthetic lab tables, 84 formative items, 56 retrieval cards, 6 self-assessment cases and a capstone project guide, and links no bench protocol. Authorship is AI-assisted and unreviewed; the lessons are awareness-level systems reasoning and make no compliance, legal or accreditation determination.

## Layer 5 and the MB applications package

Protein methods, microscopy and flow cytometry, a CRISPR workflow, organoids, and a cell-therapy manufacturing awareness lesson remain to be scoped one topic at a time. The applications third of the MB outline (infectious disease, oncology, genetic disorders, histocompatibility, identity, engraftment and pharmacogenomics) would follow layer 3 and reuse the genetics package where it can.
