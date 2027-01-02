# Parallel Course-Authoring Plan & Worktree Isolation

This document defines the operational workflow for authoring new university-grade course packages and deepening existing partial packages concurrently across `uniStemCourseSimulators` without git conflicts, validation drift, or cross-branch interference.

This is a personal hobby and learning project developed with AI assistance. All newly authored courses remain `partial`, `unreviewed`, and `formative-only` per [CONTENT_QUALITY_STANDARD.md](CONTENT_QUALITY_STANDARD.md) until independent subject review and full-course gate evidence exist.

---

## 1. Preserving Active `main` WIP (`general-chemistry-2` `0.7.0`)

`/workspace/uniStemCourseSimulators` on branch `main` holds active uncommitted work for `general-chemistry-2` (`0.7.0` entropy / second- and third-law batch). **No parallel course worker, integrator, test writer, or verifier may edit, stage, stash, checkout, reset, or clean `/workspace/uniStemCourseSimulators`.**

All parallel course authoring and integration work runs in dedicated git worktrees branched from a clean base commit (for example `main` HEAD `b7bfb6b` or a wave integration branch `integration/<wave>`).

---

## 2. Branch & Worktree Topology

| Role | Branch pattern | Worktree path pattern | Lifetime |
| :--- | :--- | :--- | :--- |
| **Wave integration branch** | `integration/<wave>` (e.g., `feat/tracks-parallel-plan-initial-batch`) | `/workspace/uniStemCourseSimulators-wt-tracks` | Created from clean base commit; collects validated course branches sequentially |
| **Per-course authoring worker** | `author/<course-id>-<target-version>` (e.g., `author/biophysics-0.1.0`, `author/nuclear-engineering-0.1.0`) | `/workspace/uniStemCourseSimulators-wt-<course-id>` (or `/tmp/wt-<course-id>` in constrained containers) | Branched from wave integration head; removed after sequential integration |

### Creating and Cleaning Up a Course Worktree

```sh
# 1. Create an isolated worktree from the wave base commit (never touch main's working tree)
git -C /workspace/uniStemCourseSimulators worktree add \
  -b author/<course-id>-<version> \
  /workspace/uniStemCourseSimulators-wt-<course-id> <wave-base-ref>

# 2. Reuse the existing Python virtualenv read-only without modifying /workspace/uniStemCourseSimulators
/workspace/uniStemCourseSimulators/.venv/bin/python -u tools/validate_content.py --help

# 3. If frontend checks are needed in a worktree, copy node_modules or run npm ci inside the worktree
cp -a /workspace/uniStemCourseSimulators/frontend/node_modules \
  /workspace/uniStemCourseSimulators-wt-<course-id>/frontend/node_modules

# 4. After sequential integration into integration/<wave>, remove the worktree and branch
git -C /workspace/uniStemCourseSimulators worktree remove /workspace/uniStemCourseSimulators-wt-<course-id>
git -C /workspace/uniStemCourseSimulators branch -d author/<course-id>-<version>
```

---

## 3. Disjoint File Ownership & Conflict Prevention

Parallel workers never edit shared repository-wide registries, maps, or generated reports directly. Instead, each worker owns only its course directory, course-specific tests/snapshots, and an out-of-repo integration fragment.

### 3.1 Per-Course Isolated Ownership (Safe for Parallel Workers)

| Artifact | Ownership Rule |
| :--- | :--- |
| `content/courses/<course-id>/**` | Exclusive to the worker for `<course-id>` (`course.json`, `syllabus.md`, `scope-crosswalk.md`, `source-map.json`, `modules/`, `labs/`, `assignments/`, `question-banks/`, `assessment-specs/`). |
| `tests/content/test_<course_id_snake>_*.py` | Exclusive per-course recalculation, schema, and non-operational guardrail tests. |
| `docs/<COURSE_ID>_REVIEW_SNAPSHOT*.md` / `docs/reviews/<course-id>-*.md` | Course-specific review snapshot archive and handoff documents. |
| `<scratch>/fragments/<course-id>.json` | Out-of-tree staging fragment specifying: (a) new entries for `content/sources/registry.json`, (b) `curriculum-map.json` promotion/track linkage delta, and (c) `COURSE_ZONE_MAPPING` entry for `tools/settlement_contribution.py`. |

### 3.2 Shared Central Files (Single Sequential Integrator Only)

Parallel course workers **MUST NOT** modify any of the following shared files in their branches:

1. **`content/curriculum-map.json`**:
   - Promoting a `catalog_only` planning node into an authored course package requires removing its entry from `catalog_only` and verifying `pathways` and `degree_tracks` references.
   - `tools/validate_content.py` enforces `duplicate-curriculum-node` (failing if an ID exists simultaneously in `catalog_only` and under `content/courses/`) and `degree-track-stage-inversion` (failing if a course's required hard prerequisite in `prerequisites.course_ids` appears in a strictly later stage—`foundation` < `core` < `advanced`, i.e., `foundation_course_ids` < `core_course_ids` < `advanced_or_queued_course_ids`—of the same degree track; same-stage co-placement, prerequisites outside that track, and `recommended_course_ids`/`concurrent_course_ids` edges are exempt).
2. **`content/sources/registry.json` and `content/SOURCES_AND_LICENSES.md`**:
   - Note the `mapped_courses` test invariant: several existing `tests/content/test_*_package.py` suites assert exact list equality on `source["mapped_courses"]` for legacy source IDs (e.g., `mit-ocw-3-091sc-fall-2010-syllabus`, `mit-ocw-3-032-fall-2007-syllabus`).
   - Therefore, newly authored courses **must register distinct link-only comparator/reference source IDs** in their registry fragment rather than appending to `mapped_courses` on unrelated existing source IDs.
3. **`tools/settlement_contribution.py` (`COURSE_ZONE_MAPPING`)**:
   - `COURSE_ZONE_MAPPING` must exhaustively partition every directory in `content/courses/*/course.json` into exactly one `primary_zone` (checked by `tests/test_settlement_contribution.py` and `tests/test_settlement_multisite.py`).
   - Do **not** mutate `examples/settlement-001/contribution.json` (pinned by `FROZEN_PHASE2_CONTRIBUTION_SHA256`).
4. **Generated Reports & Shared Repository Docs/Indexes**:
   - `docs/ASSESSMENT_CANDIDATE_REPORT.md`
   - `docs/COURSE_GAP_REPORT.md`
   - `docs/OBJECTIVE_COVERAGE_REPORT.md`
   - `docs/COURSE_SCOPE_AUDIT.md`
   - `docs/COURSE_PLAN_COMPLETION.md`
   - `docs/SEMESTER_DEPTH_EXPANSION.md`
   - `docs/ROADMAP.md`
   - `docs/ARCHITECTURE.md`
   - `docs/CURRICULUM_MAP.md`
   - `docs/WET_LAB_PRACTICE_PLAN.md`
   - `docs/AUTHORING_GUIDE.md`
   - `docs/AUTOGRADER_DESIGN.md`
   - `README.md`

### 3.3 Cross-Course Uniqueness Rules

Even when files are disjoint, `tools/validate_content.py` enforces two global invariants across all courses:
- **Globally unique `question["prompt"]` (and variant prompts)**: prefix or domain-contextualize every prompt so normalized text never collides with another course (`duplicate-question`).
- **Globally unique normalized lesson prose**: every non-legacy reading must be >= 250 words (`prose_only`), `worked_example` >= 35 words, with zero `TODO`/`TBD`/placeholder tokens and zero repeated 35-word paragraphs.

---

## 4. Per-Course Isolated Pre-Integration Validation Gate

Before a parallel worker hands off `author/<course-id>-<version>` to the Integrator, it runs isolated checks inside `/workspace/uniStemCourseSimulators-wt-<course-id>`:

1. **Build an out-of-tree merged source registry** in scratch space (e.g., `/tmp/<course-id>-registry.json`) combining `content/sources/registry.json` with the course's new link-only source records.
2. **Run content validation with `--source-registry`**:
   ```sh
   /workspace/uniStemCourseSimulators/.venv/bin/python -u tools/validate_content.py \
     --root /workspace/uniStemCourseSimulators-wt-<course-id> \
     --source-registry /tmp/<course-id>-registry.json
   ```
   > **Important limitation of `tools/validate_content.py`:** `validate_content.py` provides `--source-registry` to override `content/sources/registry.json`, but it has **no** `--curriculum-map` CLI override flag. When an isolated branch authors a course that promotes an existing `catalog_only` node (such as `nuclear-engineering` or `organic-chemistry-2`), `validate_content.py` will report `duplicate-curriculum-node` for that single promoted ID until integration. Workers must verify either:
   > - **(a)** against a temporary scratch copy of the worktree where only that promoted ID has been removed from `catalog_only` (confirming 0 errors and 0 unexpected warnings), **or**
   > - **(b)** that the sole error in the unmerged worker branch is `duplicate-curriculum-node` for `<course-id>`, which the Integrator clears upon merging.
3. **Verify URL reachability for new comparator links**:
   ```sh
   /workspace/uniStemCourseSimulators/.venv/bin/python -u tools/validate_content.py \
     --root /workspace/uniStemCourseSimulators-wt-<course-id> \
     --source-registry /tmp/<course-id>-registry.json \
     --check-links
   ```
4. **Run course-scoped tests, lint, security, and digest checks**:
   ```sh
   /workspace/uniStemCourseSimulators/.venv/bin/python -m pytest tests/content/test_<course_id_snake>_*.py -q
   /workspace/uniStemCourseSimulators/.venv/bin/python tools/check_security.py
   ruff check tests/content/test_<course_id_snake>_*.py
   /workspace/uniStemCourseSimulators/.venv/bin/python tools/course_package_digest.py --course-id <course-id>
   ```
5. **Check `test_course_plan_completion.py` contract**:
   - Every course with a project guide under `assignments/` must have at most **one** lesson matching `"project" in lesson["id"] and lesson["reading"].startswith("assignments/")` (additional coursework assignments must omit `"project"` from `lesson["id"]`).
   - Courses with a project guide must include one scheduled `practice` rehearsal assessment covering `guide["question_ids"]`, one scheduled `type: "project", mode: "self-assessment", points: 0, question_ids: []` assessment, and >= 5 `:project-m*` cases in `case-studio.json`.

---

## 5. Sequential Merge & Integration Protocol

The single Integrator merges validated worker branches one at a time onto `integration/<wave>` using this checklist:

1. **Merge or cherry-pick** `author/<course-id>-<version>` into `integration/<wave>` (`content/courses/<course-id>/**`, `tests/content/test_<course_id_snake>_*.py`, and course review snapshots).
2. **Apply `content/sources/registry.json` delta** from the course's fragment (confirming `reuse_mode: "link-only-comparator"` or `"link-only-reference"`, `permissions.linking: true`, `quotation/adaptation/redistribution: false`, `imported_assets: []`, `checksum: null`, and no unintended `mapped_courses` mutations on legacy source IDs) and update `content/SOURCES_AND_LICENSES.md`.
3. **Update `content/curriculum-map.json`**:
   - If `<course-id>` was previously in `catalog_only`, remove its `catalog_only` object while preserving all references in `pathways`, `alignment_maps`, and `degree_tracks` (and checking prerequisite acyclicity).
   - If `<course-id>` is brand-new, confirm it is linked into the appropriate `degree_tracks` and `pathways`.
4. **Update `tools/settlement_contribution.py`**:
   - Add `<course-id>` to `COURSE_ZONE_MAPPING` with one `primary_zone` and appropriate `secondary_zones`.
   - Never modify `examples/settlement-001/contribution.json`.
5. **Update shared documentation and regenerate automated reports**:
   - Update `docs/COURSE_PLAN_COMPLETION.md` (required by `tests/content/test_course_plan_completion.py` for every manifest's `syllabus.md` link, `version`, `len(weeks)`, and project guide path).
   - Regenerate:
     ```sh
     /workspace/uniStemCourseSimulators/.venv/bin/python tools/assessment_candidates.py --write docs/ASSESSMENT_CANDIDATE_REPORT.md
     /workspace/uniStemCourseSimulators/.venv/bin/python tools/objective_coverage.py > docs/COURSE_GAP_REPORT.md
     /workspace/uniStemCourseSimulators/.venv/bin/python tools/objective_coverage.py > docs/OBJECTIVE_COVERAGE_REPORT.md
     ```
   - Update `docs/COURSE_SCOPE_AUDIT.md`, `docs/SEMESTER_DEPTH_EXPANSION.md`, `docs/ROADMAP.md`, `docs/ARCHITECTURE.md`, `docs/CURRICULUM_MAP.md`, `docs/WET_LAB_PRACTICE_PLAN.md`, `docs/AUTHORING_GUIDE.md`, `docs/AUTOGRADER_DESIGN.md`, and `README.md`.
6. **Update repository-count assertions cleanly** where needed (e.g., `tests/content/test_content_validation.py`, `tests/content/test_course_plan_completion.py`, `tests/content/test_assessment_candidates.py`, `tests/content/test_robotics_recalculations.py`, and `catalog_only` count checks in `tests/content/test_*_package.py`).
7. **Run full integration verification gate**:
   ```sh
   /workspace/uniStemCourseSimulators/.venv/bin/python -u tools/validate_content.py
   /workspace/uniStemCourseSimulators/.venv/bin/python tools/worked_arithmetic_audit.py --check
   /workspace/uniStemCourseSimulators/.venv/bin/python tools/assessment_candidates.py --check docs/ASSESSMENT_CANDIDATE_REPORT.md
   /workspace/uniStemCourseSimulators/.venv/bin/python tools/objective_coverage.py --check docs/COURSE_GAP_REPORT.md
   /workspace/uniStemCourseSimulators/.venv/bin/python tools/objective_coverage.py --check docs/OBJECTIVE_COVERAGE_REPORT.md
   /workspace/uniStemCourseSimulators/.venv/bin/python -m pytest tests -q
   npm run test:legacy
   cd backend && /workspace/uniStemCourseSimulators/.venv/bin/python -m pytest -q
   cd ../frontend && npm run lint && npm test && npm run build
   cd .. && /workspace/uniStemCourseSimulators/.venv/bin/python tools/check_security.py --bundle frontend/dist
   ruff check backend tools tests
   ```

---

## 6. Wave-Scheduled Course Status Across All 16 Requested Disciplines

Every discipline requested for self-study and open-source engineering capability now has full authored partial packages across **116 total courses** (`0` remaining `catalog_only` nodes in `content/curriculum-map.json`; `26` snapshot-pinned legacy courses—untouched by Wave 21/22 feature authoring, with 17 patch-bumped in the 2026-12-28 arithmetic/tolerance audit alongside verbatim archived prior snapshots—plus `90` unpinned packages, organized across `11` pathways and `28` degree tracks [`4` mission + `24` discipline, `83` open-source projects], with `91` study tools across 4 UI categories / 9 internal lazy chunks [`< 54 kB` raw per chunk], `53` bench practice protocols across `15` lazy WCAG 2.1 SC 1.4.11 SVG chunks, `401` `structured` items across `115` courses, `209` `symbolic` items across `92` courses, `207` `graph` items across `91` courses [`93` courses union = `100%` of all `90` unpinned packages plus `3` pre-freeze legacy courses], `2,272` seeded `authored-variants-v1` variants across `116/116` [`100%`] courses, and `112/116` [`100%` of `90` unpinned] on KaTeX `latex-with-text-alternative`):
- **Wave 1 (`b7bfb6b`, 2026-12-13)**: `biomaterials` (`0.6.0`), `biophysics` (`0.1.0`), `nanomedicine` (`0.1.0`), `materials-science` (`0.2.0`), alongside the 31 prior packages (`general-chemistry-2` `0.7.0` WIP remains untouched on `main`).
- **Wave 2 (`checkpoint/wave2-tracks-2026-12-14`, 2026-12-14)**: Deepened `chemical-engineering-foundations` (`0.2.0`), `materials-engineering-fabrication` (`0.3.0`), and `biochemistry` (`0.8.0`), and promoted 12 new 14-week partial packages out of `catalog_only`: `thermodynamics`, `molecular-biology`, `organic-chemistry-2`, `analytical-chemistry`, `nuclear-engineering`, `power-systems-lab-energy`, `immunology`, `stem-cell-biology`, `regenerative-medicine`, `construction-engineering`, `autonomous-labs-automation`, and `computer-architecture-embedded-systems`.
- **Wave 3 (2026-12-14 / 2026-12-15)**: Promoted all **31 remaining `catalog_only` nodes** to 14-week `0.1.0` partial packages, authored **2 net-new 14-week `0.1.0` packages** (`statistical-quantum-physics`, `structural-design-site-systems`), and deepened `chemical-process-design-scale-up` to 14 weeks (`0.2.0`), bringing the catalog to `80` courses.
- **Wave 6–14 (2026-12-19 to 2026-12-24)**: Deepened existing partial packages with KaTeX derivations and seeded variants, added `radiation-detection-measurement` (`0.4.0`, Wave 13) and `nuclear-systems-integration-capstone` (`0.2.0`, Wave 14), bringing the catalog to `82` courses, `10` degree tracks, `59` study tools, and `33` bench protocols.
- **Wave 15 (2026-12-24)**: Added **4 net-new 17-lesson `0.2.0` packages** (`optics-photonics-microscopy`, `microfluidics-lab-on-a-chip`, `computational-biology-bioinformatics`, `machine-learning-autonomous-science`), expanding to `86` courses, `15` degree tracks, `63` study tools, `35` bench protocols, `57` symbolic, and `68` graph items.
- **Wave 16 (2026-12-24 / 2026-12-25)**: Added **4 net-new 17-lesson `0.2.0` packages** (`electrochemistry-batteries-energy-storage`, `precision-manufacturing-open-hardware-fabrication`, `synthetic-biology-genetic-circuits`, `hvac-cleanrooms-environmental-control`) plus Wave 16D `+2 symbolic`/`+2 graph` deepening across 8 engineering/bioprocess courses (`biotherapeutic-manufacturing` `0.3.0`, `chemical-process-design-scale-up` `0.4.0`, `circuits-2` `0.3.0`, `digital-electronics` `0.3.0`, `instrumentation-and-sensors` `0.3.0`, `materials-engineering-fabrication` `0.5.0`, `materials-science` `0.4.0`, `mechanical-design` `0.3.0`), bringing the catalog to `90` partial courses, `18` degree tracks, `67` study tools, `37` bench protocols, `81` symbolic, and `92` graph items.
- **Wave 17 (2026-12-25)**: Added **4 net-new 17-lesson `0.2.0` packages** (`semiconductor-devices-photonics-microfabrication`, `protein-engineering-structural-bioinformatics`, `computer-vision-perception-autonomous-robotics`, `water-resources-closed-loop-environmental-engineering`) plus Wave 17D `+2 symbolic`/`+2 graph` deepening across 8 unpinned core courses (`statics` `0.3.0`, `precalculus` `0.3.0`, `embedded-systems` `0.3.0`, `computer-architecture-embedded-systems` `0.3.0`, `construction-engineering` `0.3.0`, `autonomous-labs-automation` `0.3.0`, `medicinal-chemistry` `0.3.0`, `regenerative-medicine` `0.3.0`), bringing the catalog to `94` partial courses, `20` degree tracks (`track_group` schema), `71` study tools, `39` bench protocols, `105` symbolic, and `116` graph items.
- **Wave 18 (2026-12-25)**: Added **4 net-new 17-lesson `0.2.0` packages** (`biomedical-imaging-medical-physics-diagnostics`, `power-electronics-motor-drives-actuation`, `chemical-reaction-engineering-catalysis-separations`, `epigenetics-multiomics-aging-biomarkers`) plus Wave 18D `+2 symbolic`/`+2 graph` closure across **all `16/16` remaining unpinned courses** (`organic-chemistry-2` `0.3.0`, `engineering-design-experimental-methods` `0.3.0`, `biomedical-engineering-design` `0.3.0`, `lab-measurement` `0.3.0`, `molecular-biology` `0.3.0`, `microbiology` `0.3.0`, `gene-therapy` `0.3.0`, `tissue-engineered-drug-discovery` `0.3.0`, `immunology` `0.3.0`, `stem-cell-biology` `0.3.0`, `developmental-biology` `0.3.0`, `drug-discovery-translation` `0.3.0`, `bioethics` `0.3.0`, `cell-culture-practice` `0.6.0`, `cell-culture-stem-cell-lab` `0.3.0`, `lab-biosafety` `0.3.0`), bringing the catalog to `98` partial courses, `22` degree tracks (`4` mission + `18` discipline, with automated `degree-track-stage-inversion` validation), `75` lazy-split study tools, `41` bench protocols, `145` symbolic (`73` courses), and `156` graph (`74` courses).
- **Wave 19 (2026-12-26)**: Added **4 net-new 17-lesson `0.2.0` packages** (`cryobiology-biopreservation-low-temperature-biophysics`, `mass-spectrometry-proteomics-bioanalytical-instrumentation`, `optimal-control-state-estimation-robot-manipulation`, `plasma-physics-fusion-vacuum-cryogenic-systems`), closed **100% (`102/102`) seeded variants** (`1,995` `authored-variants-v1` items) by adding `17` variants to `nuclear-systems-integration-capstone` (`0.3.0`), upgraded `cell-culture-practice` (`0.7.0`) to KaTeX `latex-with-text-alternative` (`98/102` total = `100%` of all `76` unpinned packages), and added Wave 19D `+24` `structured` analytic-rubric items across `12` unpinned courses (`analog-electronics` `0.4.0`, `biophysics` `0.4.0`, `embedded-systems` `0.4.0`, `feedback-control` `0.4.0`, `fluid-mechanics` `0.4.0`, `heat-mass-transfer` `0.4.0`, `molecular-biology` `0.4.0`, `nuclear-engineering` `0.5.0`, `nuclear-thermal-hydraulics-materials` `0.5.0`, `regenerative-medicine` `0.4.0`, `robotics-mechatronics` `0.4.0`, `stem-cell-biology` `0.4.0`), bringing the catalog to `102` partial courses, `11` pathways (`nuclear-plasma-radiation-systems`), `24` degree tracks (`4` mission + `20` discipline, `71` open-source projects), `79` study tools, `44` bench protocols across `11` lazy SVG chunks, `261` structured (`66` courses), `153` symbolic (`77` courses), and `164` graph (`78` courses).
- **Wave 20 (2026-12-28)**: Added **4 net-new 17-lesson `0.2.0` packages** (`quantitative-neuroscience-neural-engineering`, `algorithms-data-structures-scientific-software`, `rf-microwave-electromagnetics-antennas`, `computational-mechanics-fem-cfd-multiphysics`) and Wave 20D `+24` `structured` analytic-rubric items across `12` unpinned courses (`gene-therapy` `0.4.0`, `pharmacology` `0.4.0`, `medicinal-chemistry` `0.4.0`, `developmental-biology` `0.4.0`, `physical-chemistry` `0.4.0`, `mechanics-of-materials` `0.4.0`, `signals-and-systems` `0.4.0`, `digital-electronics` `0.4.0`, `statistical-quantum-physics` `0.4.0`, `materials-science` `0.5.0`, `chemical-engineering-foundations` `0.5.0`, `chemical-process-design-scale-up` `0.5.0`), bringing the catalog to `106` partial courses, `11` pathways, `26` degree tracks (`4` mission + `22` discipline, `77` open-source projects), `83` study tools, `47` bench protocols, `305` structured (`82` courses), `161` symbolic (`81` courses), and `172` graph (`82` courses).
- **2026-12-28 catalog-wide arithmetic, hint, and tolerance audit**: Ran `python tools/worked_arithmetic_audit.py --check` across all 106 packages and patch-bumped 75 affected packages (including 17 of the 26 snapshot-pinned legacy courses, preserving every prior review snapshot verbatim; see [2026-12-28-catalog-arithmetic-and-tolerance-audit.md](reviews/ai-assisted/2026-12-28-catalog-arithmetic-and-tolerance-audit.md)).
- **Wave 21 (2026-12-29)**: Added **4 net-new 16-lesson `0.2.0` packages** (`systems-pharmacology-pkpd-drug-metabolism`, `flow-cytometry-single-cell-spatial-omics`, `operating-systems-realtime-distributed-lab-computing`, `polymer-science-hydrogels-biofabrication-3d-printing`) and Wave 21D-1 `+24` `structured` analytic-rubric items across `12` unpinned courses (`bioethics` `0.4.0`, `biomedical-engineering-design` `0.4.0`, `biotherapeutic-manufacturing` `0.4.0`, `cell-culture-practice` `0.8.0`, `cell-culture-stem-cell-lab` `0.4.0`, `circuits-1` `0.4.0`, `circuits-2` `0.4.0`, `computer-architecture-embedded-systems` `0.4.0`, `construction-engineering` `0.4.0`, `drug-discovery-translation` `0.4.0`, `dynamics` `0.4.0`, `engineering-design-experimental-methods` `0.4.0`), bringing the catalog to **110 partial, unreviewed, formative-only courses**, `11` pathways, `28` degree tracks (`4` mission + `24` discipline, `83` open-source projects, `110/110` courses in `>= 2` tracks, adding *Systems Pharmacology, Single-Cell Omics & Longevity Therapeutics* and *Real-Time Lab Computing, Polymer Science & Open Biofabrication*), `87` study tools across `4` UI categories / `8` internal lazy chunks (`< 54 kB` raw per chunk, splitting `autonomous-labs` into `autonomousRoboticsTools.ts` and `autonomousComputingTools.ts`), `50` bench protocols across `13` lazy SVG chunks (`wave21FrontierLabsViews.tsx`), `349` structured (`98` courses), `169` symbolic (`85` courses), `180` graph (`86` courses; `87` courses union = `100%` of `84` unpinned + `3` legacy), `56` CSV file-upload items, `2,135` seeded variants across `110/110` (`100%`) courses, `106/110` (`100%` of `84` unpinned) on KaTeX `latex-with-text-alternative`, `2,073` lessons, `6,023` objectives (`0` unpracticed), `13,847` formative questions, `8,792` retrieval cards, `665` Case Studio prompts, `1,240` link-only comparators, and Wave 21 Medium/Low backend resilience and frontend UX/a11y hardening, reflected in the live discipline table below.
- **Wave 22 (2026-12-31 / 2027-01-01)**: Added **4 net-new 14-lesson `0.1.0` frontier packages** (`molecular-oncology`, `pcb-design-fabrication`, `metallurgy-materials-processing`, `molecular-lab-practice`; `82`, `82`, `96`, and `78` formative items, `56` retrieval cards and `6` zero-point Case Studio prompts each) and Wave 22D `+11` `structured` analytic-rubric items that close the last `11` zero-structured packages (`instrumentation-and-sensors` `0.4.0`, `lab-biosafety` `0.4.0`, `lab-measurement` `0.4.0`, `materials-engineering-fabrication` `0.6.0`, `mechanical-design` `0.4.0`, `microbiology` `0.4.0`, `numerical-methods` `0.4.0`, `precalculus` `0.4.0`, `statics` `0.4.0`, `structural-design-site-systems` `0.4.0`, `tissue-engineered-drug-discovery` `0.4.0`), bringing the catalog to **114 partial, unreviewed, formative-only courses**, `11` pathways, `28` degree tracks (`4` mission + `24` discipline, `83` open-source projects, `114/114` courses in `>= 2` tracks), `91` study tools across `4` UI categories / `9` internal lazy chunks (`< 54 kB` raw per chunk, splitting `facilities-energy-nuclear` into `facilitiesNuclearReactorTools.ts` and `facilitiesRadiationEnergyTools.ts` and adding `uncertainty-propagation-sigfigs`, `bioreactor-kla-otr`, `servo-actuator-torque-inertia`, and `pv-array-battery-autonomy`), `53` bench protocols across `15` lazy SVG chunks (`wave22ProteinEditingViews.tsx` and `wave22CellTherapyViews.tsx` added in Wave 22C), `369` structured (`113` courses), `179` symbolic (`89` courses), `186` graph (`89` courses; `91` courses union = `100%` of `88` unpinned + `3` legacy), `56` CSV file-upload items, `2,167` seeded variants across `114/114` (`100%`) courses, `110/114` (`100%` of `88` unpinned) on KaTeX `latex-with-text-alternative`, `2,129` lessons, `6,191` objectives (`0` unpracticed), `14,196` formative questions, `9,016` retrieval cards, `689` Case Studio prompts, `1,280` link-only comparators, and Wave 22E open study UX upgrades (keyboard-accessible practice-set and assessment-plan filters, study-portfolio and bench pre-run checklist Markdown exports, and cancellable review-queue refresh/rating), reflected in the live discipline table below.
- **Wave 23 (2027-01-01)**: Added the **net-new 14-lesson `0.1.0` `lab-quality-systems`** package (`84` formative items, `56` retrieval cards, `6` case prompts, four synthetic lab tables) and deepened `lab-measurement` `0.5.0`, `lab-biosafety` `0.5.0`, `cell-culture-practice` `0.9.0`, and `statistics` `0.11.0` (`+25` link-only registry records, `1,305` total), bringing the catalog to `115` partial courses, `2,151` lessons, `14,373` questions, `9,104` cards, and `697` cases.
- **Wave 24 (2027-01-01)**: Deepened `statistical-quantum-physics` `0.5.0` (19 lessons, 144 items, 88 cards), `physical-chemistry` `0.5.0` (19 lessons, 144 items, 88 cards), `immunology` `0.4.0` (18 lessons, 136 items, 84 cards), `numerical-methods` `0.5.0` (19 lessons, 141 items, 88 cards), and `materials-science` `0.6.0` (16 lessons, 126 items, 62 cards), adding one link-only source record (`1,306` total).
- **Wave 25 (2027-01-01)**: Added the **net-new 14-lesson `0.1.0` `systems-reliability-safety-engineering`** package (`42` objectives, `84` formative items including `4` structured, `2` symbolic, `2` graph, and `14` seeded items with `28` variants, `56` retrieval cards, `6` case prompts, four synthetic CSV tables, and a dry-lab project guide) plus five link-only source records (`1,311` total), and deepened `nuclear-systems-integration-capstone` `0.4.0` (10 lessons, 76 items, 48 cards), `power-systems-lab-energy` `0.4.0` (18 lessons, 136 items, 84 cards), `chemical-reaction-engineering-catalysis-separations` `0.3.0` (19 lessons, 142 items, 88 cards), and `construction-engineering` `0.5.0` (18 lessons, 138 items, 84 cards). The catalog now holds **116 partial courses**, `11` pathways, `28` degree tracks, `91` study tools, `53` bench protocols, `2,183` lessons, `6,353` objectives, `14,671` questions, `9,232` cards, `703` cases, and `401` structured items across `115` courses.

| Discipline | Authored Partial Packages (116 total) | Remaining Queued `catalog_only` Nodes (0 total) | Deepening & Next Gates |
| :--- | :--- | :--- | :--- |
| **1. Biology** | `cell-biology` (`0.62.1`), `genetics` (`0.11.0`), `cell-culture-practice` (`0.9.1`, Wave 23; 0.9.1 combined title and lesson-8 handoff wording), `geroscience` (`0.13.1`), `physiology` (`0.9.0`), `molecular-biology` (`0.4.1`, Wave 19D), `immunology` (`0.4.0`, Wave 18D), `stem-cell-biology` (`0.4.0`, Wave 19D), `developmental-biology` (`0.4.0`, Wave 20D), `microbiology` (`0.4.0`, Wave 18D), `cell-culture-stem-cell-lab` (`0.4.0`, Wave 21D), `computational-biology-bioinformatics` (`0.2.1`, Wave 15), `synthetic-biology-genetic-circuits` (`0.2.1`, Wave 16), `epigenetics-multiomics-aging-biomarkers` (`0.2.1`, Wave 18), `cryobiology-biopreservation-low-temperature-biophysics` (`0.2.0`, Wave 19A), `quantitative-neuroscience-neural-engineering` (`0.2.1`, Wave 20A), `flow-cytometry-single-cell-spatial-omics` (`0.2.0`, Wave 21A) , `molecular-oncology` (`0.1.0`, Wave 22A), `molecular-lab-practice` (`0.1.0`, Wave 22A)| — | Independent subject review and measured workload. |
| **2. Biochemistry** | `biochemistry` (`0.9.1`), `protein-engineering-structural-bioinformatics` (`0.2.0`, Wave 17), `mass-spectrometry-proteomics-bioanalytical-instrumentation` (`0.2.1`, Wave 19A), `systems-pharmacology-pkpd-drug-metabolism` (`0.2.0`, Wave 21A) | — | Independent subject review and measured workload. |
| **3. Chemistry** | `general-chemistry-1` (`0.8.1`), `general-chemistry-2` (`0.8.1`, reconciled while `main` WIP remains untouched), `lab-measurement` (`0.5.0`, Wave 18D), `analytical-chemistry` (`0.3.1`), `physical-chemistry` (`0.5.0`, Wave 20D), `electrochemistry-batteries-energy-storage` (`0.2.1`, Wave 16), `mass-spectrometry-proteomics-bioanalytical-instrumentation` (`0.2.1`, Wave 19A) | — | Independent subject review and measured workload. |
| **4. Organic Chemistry** | `organic-chemistry` (`0.8.1`), `organic-chemistry-2` (`0.3.0`, Wave 18D), `medicinal-chemistry` (`0.4.1`, Wave 20D) | — | Independent subject review and measured workload. |
| **5. Physics** | `physics-mechanics` (`0.8.1`), `physics-em` (`0.9.1`), `biophysics` (`0.4.1`, Wave 19D), `statistical-quantum-physics` (`0.5.0`, Wave 20D), `optics-photonics-microscopy` (`0.2.0`, Wave 15), `plasma-physics-fusion-vacuum-cryogenic-systems` (`0.2.1`, Wave 19A), `quantitative-neuroscience-neural-engineering` (`0.2.1`, Wave 20A), `rf-microwave-electromagnetics-antennas` (`0.2.1`, Wave 20A) | — | Independent subject review and measured workload. |
| **6. Electronics** | `circuits` (`0.9.1`), `circuits-1` (`0.4.0`, Wave 21D), `circuits-2` (`0.4.0`, Wave 21D), `analog-electronics` (`0.4.0`, Wave 19D), `digital-electronics` (`0.4.0`, Wave 20D), `semiconductor-devices-photonics-microfabrication` (`0.2.1`, Wave 17), `power-electronics-motor-drives-actuation` (`0.2.0`, Wave 18), `rf-microwave-electromagnetics-antennas` (`0.2.1`, Wave 20A) , `pcb-design-fabrication` (`0.1.0`, Wave 22A)| — | Independent subject review and measured workload. |
| **7. Materials Science** | `materials-science` (`0.6.0`, Wave 20D), `materials-engineering-fabrication` (`0.6.0`, Wave 16D), `biomaterials` (`0.7.3`), `precision-manufacturing-open-hardware-fabrication` (`0.2.1`, Wave 16), `polymer-science-hydrogels-biofabrication-3d-printing` (`0.2.0`, Wave 21A) , `metallurgy-materials-processing` (`0.1.0`, Wave 22A)| — | Independent subject review and measured workload. |
| **8. Mechanics** | `statics-materials` (`0.10.0`), `cellular-biomechanics` (`0.6.0`), `statics` (`0.4.0`, Wave 17D), `dynamics` (`0.4.0`, Wave 21D), `mechanics-of-materials` (`0.4.1`, Wave 20D), `mechanical-design` (`0.4.0`, Wave 16D), `computational-mechanics-fem-cfd-multiphysics` (`0.2.1`, Wave 20A) , `metallurgy-materials-processing` (`0.1.0`, Wave 22A)| — | Independent subject review and measured workload. |
| **9. Thermodynamics** | `transport` (`0.8.1`), `thermodynamics` (`0.3.1`), `fluid-mechanics` (`0.4.1`, Wave 19D), `heat-mass-transfer` (`0.4.1`, Wave 19D), `hvac-cleanrooms-environmental-control` (`0.2.1`, Wave 16), `cryobiology-biopreservation-low-temperature-biophysics` (`0.2.0`, Wave 19A), `plasma-physics-fusion-vacuum-cryogenic-systems` (`0.2.1`, Wave 19A), `computational-mechanics-fem-cfd-multiphysics` (`0.2.1`, Wave 20A) | — | Independent subject review and measured workload. |
| **10. Chemical Engineering** | `chemical-engineering-foundations` (`0.5.1`, Wave 20D), `chemical-process-design-scale-up` (`0.5.1`, Wave 20D), `biotherapeutic-manufacturing` (`0.4.0`, Wave 21D), `water-resources-closed-loop-environmental-engineering` (`0.2.1`, Wave 17), `chemical-reaction-engineering-catalysis-separations` (`0.3.0`, Wave 18), `polymer-science-hydrogels-biofabrication-3d-printing` (`0.2.0`, Wave 21A) | — | Independent subject review and measured workload. |
| **11. Biomedical Engineering** | `biomaterials` (`0.7.3`), `bioreactors` (`0.8.0`), `biophysics` (`0.4.1`, Wave 19D), `nanomedicine` (`0.3.1`), `lab-biosafety` (`0.5.0`, Wave 18D), `regenerative-medicine` (`0.4.1`, Wave 19D), `instrumentation-and-sensors` (`0.4.0`, Wave 16D), `biomedical-engineering-design` (`0.4.0`, Wave 21D), `biomedical-imaging-medical-physics-diagnostics` (`0.2.1`, Wave 18), `gene-therapy` (`0.4.0`, Wave 20D), `tissue-engineered-drug-discovery` (`0.4.0`, Wave 18D), `pharmacology` (`0.4.1`, Wave 20D), `drug-discovery-translation` (`0.4.0`, Wave 21D), `bioethics` (`0.4.0`, Wave 21D), `microfluidics-lab-on-a-chip` (`0.2.1`, Wave 15), `protein-engineering-structural-bioinformatics` (`0.2.0`, Wave 17), `epigenetics-multiomics-aging-biomarkers` (`0.2.1`, Wave 18), `cryobiology-biopreservation-low-temperature-biophysics` (`0.2.0`, Wave 19A), `mass-spectrometry-proteomics-bioanalytical-instrumentation` (`0.2.1`, Wave 19A), `quantitative-neuroscience-neural-engineering` (`0.2.1`, Wave 20A), `systems-pharmacology-pkpd-drug-metabolism` (`0.2.0`, Wave 21A), `flow-cytometry-single-cell-spatial-omics` (`0.2.0`, Wave 21A), `polymer-science-hydrogels-biofabrication-3d-printing` (`0.2.0`, Wave 21A) , `molecular-oncology` (`0.1.0`, Wave 22A), `molecular-lab-practice` (`0.1.0`, Wave 22A)| — | Independent subject review and measured workload. |
| **12. Electrical Engineering** | `signals-control` (`0.7.1`), `circuits` (`0.9.1`), `power-systems-lab-energy` (`0.4.0`), `signals-and-systems` (`0.4.1`, Wave 20D), `feedback-control` (`0.4.1`, Wave 19D), `semiconductor-devices-photonics-microfabrication` (`0.2.1`, Wave 17), `power-electronics-motor-drives-actuation` (`0.2.0`, Wave 18), `optimal-control-state-estimation-robot-manipulation` (`0.2.0`, Wave 19A), `rf-microwave-electromagnetics-antennas` (`0.2.1`, Wave 20A) | — | Independent subject review and measured workload. |
| **13. Computer Engineering** | `programming` (`0.8.1`), `computer-architecture-embedded-systems` (`0.4.0`, Wave 21D), `embedded-systems` (`0.4.1`, Wave 19D), `digital-electronics` (`0.4.0`, Wave 20D), `numerical-methods` (`0.5.0`), `precalculus` (`0.4.0`, Wave 17D), `calculus-1` (`0.8.1`), `calculus-2` (`0.8.1`), `calculus-3` (`0.8.1`), `linear-algebra` (`0.6.0`), `differential-equations` (`0.8.0`), `statistics` (`0.11.0`), `machine-learning-autonomous-science` (`0.2.1`, Wave 15), `algorithms-data-structures-scientific-software` (`0.2.1`, Wave 20A), `operating-systems-realtime-distributed-lab-computing` (`0.2.0`, Wave 21A) , `pcb-design-fabrication` (`0.1.0`, Wave 22A)| — | Independent subject review and measured workload. |
| **14. Autonomous Labs & Robotics** | `robotics` (`0.9.2`), `autonomous-labs-automation` (`0.3.1`, Wave 17D), `robotics-mechatronics` (`0.4.1`, Wave 19D), `engineering-design-experimental-methods` (`0.4.0`, Wave 21D), `machine-learning-autonomous-science` (`0.2.1`, Wave 15), `computer-vision-perception-autonomous-robotics` (`0.2.0`, Wave 17), `power-electronics-motor-drives-actuation` (`0.2.0`, Wave 18), `optimal-control-state-estimation-robot-manipulation` (`0.2.0`, Wave 19A), `algorithms-data-structures-scientific-software` (`0.2.1`, Wave 20A), `operating-systems-realtime-distributed-lab-computing` (`0.2.0`, Wave 21A) | — | Independent subject review and measured workload. |
| **15. Construction Engineering** | `agriculture-construction-habitats` (`0.16.1`), `construction-engineering` (`0.5.0`, Wave 21D), `structural-design-site-systems` (`0.4.0`), `hvac-cleanrooms-environmental-control` (`0.2.1`, Wave 16), `water-resources-closed-loop-environmental-engineering` (`0.2.1`, Wave 17), `computational-mechanics-fem-cfd-multiphysics` (`0.2.1`, Wave 20A) | — | Independent subject review and measured workload. |
| **16. Nuclear Engineering** | `nuclear-engineering` (`0.5.1`, Wave 19D), `nuclear-thermal-hydraulics-materials` (`0.5.1`, Wave 19D), `radiation-detection-measurement` (`0.4.1`, Wave 13), `nuclear-systems-integration-capstone` (`0.4.0`, Wave 19D), `plasma-physics-fusion-vacuum-cryogenic-systems` (`0.2.1`, Wave 19A), `computational-mechanics-fem-cfd-multiphysics` (`0.2.1`, Wave 20A) | — | Independent subject review and measured workload. |

### Parallel Wave Execution Example

Because worktrees and course directories are strictly disjoint, up to 4–6 workers can run concurrently per wave (e.g., Wave 2A: `author/nuclear-engineering-0.1.0`, `author/construction-engineering-0.1.0`, `author/autonomous-labs-automation-0.1.0`, `author/power-systems-lab-energy-0.1.0`, `author/thermodynamics-0.1.0`, `author/molecular-biology-0.1.0`), followed by a single sequential Integrator pass to merge fragments into `content/curriculum-map.json`, `content/sources/registry.json`, `tools/settlement_contribution.py`, and regenerated reports.
