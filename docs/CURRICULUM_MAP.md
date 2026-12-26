# Curriculum map

`content/curriculum-map.json` is the curriculum planning layer. The FastAPI endpoint serves it at `/api/v1/curriculum`; the catalog UI renders expandable **24 goal-driven self-study degree tracks** (`4` interdisciplinary `mission` tracks + `20` focused `discipline` degrees carrying explicit `track_group`, `71` open-source cost-reducing projects, `102/102` courses in `>= 2` tracks, with a Degree Track keyword filter; see [DEGREE_TRACKS.md](DEGREE_TRACKS.md)), `11` pathway sequences, prerequisite relations, source links, maturity labels, and links to related partial packages. Pure graph helpers in `frontend/src/curriculumGraph.ts` power both Course Overview `"Unlocks next"` downstream prerequisite navigation and degree-track filters, while Pinned Target Degree Tracks persist strictly in browser-local storage under `unistem:pref:pinned-tracks` (cleared on sign-out, account switch, or account deletion and excluded from server-side learner exports). The data contract is in `content/schemas/curriculum-map.schema.json`, and the repository validator checks references, `track_group`, `degree-track-stage-inversion` prerequisite stage monotonicity, and prerequisite cycles across package manifests, degree tracks, and any planned catalog nodes.

## Maturity and limits

The repository currently has **102 authored partial course packages** (`26` snapshot-pinned legacy courses untouched plus `76` unpinned packages, all marked **partial**, **unreviewed**, and **formative-only**) and **0 remaining `catalog-only` topic nodes** (the 36 formerly `catalog-only` science and engineering planning nodes were promoted across Waves 2–3, followed by Wave 13–19 net-new partial courses). Where `catalog_only` is used in schema validation or synthetic test fixtures, a catalog-only node describes a planned subject without lessons or assessments and cannot be enrolled in. No authored package or degree track is complete, externally reviewed, or credit-bearing.

Pathway order is an exploration sequence. `prerequisites.course_ids`, `recommended_course_ids`, and `concurrent_course_ids` form the explicit project planning graph. These edges do not establish a university's admission rules, course equivalency, transfer credit, or affiliation. Local programs may order or scope subjects differently.

## Pathways

The eleven pathway IDs are:

1. `science-mathematics-foundation`
2. `electrical-computer-engineering`
3. `mechanical-engineering-robotics`
4. `biomedical-engineering`
5. `tissue-regenerative-medicine`
6. `geroscience-aging`
7. `drug-discovery-translational-science`
8. `jhu-regenerative-stem-cell-prerequisites`
9. `agriculture-construction-habitat-systems`
10. `chemical-process-engineering`
11. `nuclear-plasma-radiation-systems`

The planning map separates the engineering subjects that were previously bundled into broad prototype packages—including numerical methods, statics, dynamics, mechanics of materials, thermodynamics, fluid mechanics, heat and mass transfer, Circuits I and II, analog electronics, digital logic, signals and systems, feedback control, instrumentation and sensors, embedded systems, mechanical design, robotics and mechatronics, and engineering design/experimental methods—alongside Wave 13–19 additions in nuclear systems, optics/photonics, microfluidics, bioinformatics, scientific ML, electrochemistry/batteries, precision manufacturing, synthetic biology, HVAC/cleanrooms, semiconductor devices/microfabrication, protein engineering/structural bioinformatics, computer vision/3D perception/autonomous robotics, water treatment/closed-loop environmental utilities, biomedical imaging physics, power electronics/motor drives, heterogeneous catalysis/separations, epigenetics/multi-omics aging biomarkers, cryobiology/biopreservation/vitrification, mass spectrometry/proteomics/bioanalytical instrumentation, optimal control/nonlinear state estimation/MPC/compliant robot manipulation, and plasma physics/magnetic confinement/high-vacuum/cryogenic systems. All formerly `catalog-only` science and engineering topics (including physical and analytical chemistry, molecular and developmental biology, microbiology and immunology, stem-cell biology, regenerative medicine, gene therapy, bioethics, engineered-tissue systems, biotherapeutic manufacturing, medicinal chemistry, pharmacology, and drug discovery) have now been promoted to authored `partial` packages (`0` `catalog-only` nodes remain). All retain `partial`, `unreviewed`, and `formative-only` status until qualified human subject review and full-course gates are satisfied.

## Johns Hopkins topic alignment

The JHU regenerative/stem-cell map includes organic chemistry, biochemistry, molecular biology, and cell biology as foundational topics. Its advanced topic list includes developmental biology, gene therapy, regenerative medicine, bioethics, stem-cell biology, tissue-engineered systems for drug discovery, biotherapeutic manufacturing, and cell-culture/stem-cell laboratory concepts. The map cites public catalog pages in `content/sources/registry.json` and documents link-only use there. No Johns Hopkins instructional text or assessment has been copied; uniStemCourseSimulators makes no affiliation, admission, equivalency, or credit claim. See [curriculum reference notes](CURRICULUM_REFERENCE_NOTES.md).

## Validation

`tools/validate_content.py` checks the map schema, required pathway set (`11` pathways), `24` degree tracks (`track_group` partition—`4` mission + `20` discipline, including *Bioanalytical Instrumentation, Proteomics & Biopreservation Engineering* [`track-bioanalytical-proteomics-cryopreservation`] and *Plasma Physics, Fusion Energy, High-Vacuum & Cryogenic Systems* [`track-plasma-fusion-vacuum-cryogenic-engineering`]—`102/102` courses in `>= 2` tracks, and `degree-track-stage-inversion` stage monotonicity with `0` inversions), topic coverage, package/catalog ID collisions, unknown prerequisite or source references, duplicate catalog descriptions, placeholders, and dependency cycles spanning package and catalog nodes. Backend tests confirm public API maturity and dependency fields; frontend tests cover `curriculumGraph.ts`, `pinnedTracks.ts` (`unistem:pref:pinned-tracks`), `"Unlocks next"` readiness chips, and the catalog and degree-track explorer; Playwright verifies the JHU reference path, track workflows, and automated WCAG 2.1 AA accessibility scans.

`chemical-process-design-scale-up` (`0.4.0`) is appended after `chemical-engineering-foundations` (`0.4.0`) in the existing `chemical-process-engineering` pathway and links to `signals-control`, `materials-engineering-fabrication` (`0.5.0`), `statistics`, and `lab-biosafety` through the valid acyclic package graph, while the eleventh pathway (`nuclear-plasma-radiation-systems`) connects physics, thermo-fluids, materials, fission reactor physics, nuclear thermal-hydraulics, radiation spectroscopy, systems integration, and magnetic-confinement plasma, high-vacuum, and cryogenic engineering. The pathway count is eleven, the degree-track count is twenty-four (`71` open-source projects), and `0` `catalog-only` nodes remain in `content/curriculum-map.json`.
