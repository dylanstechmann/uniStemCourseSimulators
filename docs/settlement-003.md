# Settlement-003 Operations & Longevity Contribution (`training-center`)

> **AI-assisted personal hobby and learning prototype.** All task hours, instructor-crew
> capacities, site allocations, and educational hallmark links in this document and its JSON
> artifacts are synthetic and illustrative (`R0` declared assumptions /
> `literature_evidence_only`). Every course package in `uniStemCourseSimulators` remains
> **partial, unreviewed, and formative-only** (`workload.estimated_total_hours = null` in all
> 33 manifests); no academic credit, accreditation, university equivalency, course completion,
> or operational competency is claimed. `BG-001..015` remain **UNRESOLVED**, `sustainability`
> remains **`not_assessed`**, and `deep-space-ship` remains **`exploratory_deferred`**. No
> clinical, wet-lab protocol, therapeutic, habitation, life-support, agronomic, fabrication, or
> construction readiness is claimed.

## Provenance & Pinned Digests

- **Repository / Zone:** `uniStemCourseSimulators` → `training-center` (*STEM Training & Simulation Center*)
- **Contract schema:** `operations-contribution/1` against `settlement-operations-scenario/1` (`settlement-003`)
- **Horizon:** `week` (weekly synthetic operations hours across 9 declared sites and 15 contributing repositories)
- **Upstream scenario contract & validator credit:** `habitat-resource-sandbox` (`settlement_operations.py` and `examples/settlement-003/scenario.json`, vendored byte-exact)
- **Vendored scenario file:** [`examples/settlement-003/scenario.json`](../examples/settlement-003/scenario.json)
  - Size: `11221` bytes
  - SHA-256: `c5ec0463af9f6ed752ff8cb39713ca837bd8c80b98f7d0114fa46f3c4c8219c6`
- **Vendored contract/validator module:** [`tools/settlement_operations_contract.py`](../tools/settlement_operations_contract.py)
  - Size: `43666` bytes
  - SHA-256: `fb45a5010c0db2917913efa9fc7dfab8d63b81b9a0612ff7718751b9122ec402`
- **Emitted contribution file:** [`examples/settlement-003/operations-contribution.json`](../examples/settlement-003/operations-contribution.json)
  - Size: `9187` bytes
  - SHA-256: `45aa85c60c5f7281ffbfd1263983908fead8e3ce83b19a7659e90adb164a888c`
  - Validated with `python3 -B /workspace/habitat-resource-sandbox/settlement_operations.py validate-contribution examples/settlement-003/operations-contribution.json --scenario examples/settlement-003/scenario.json --repo-root .` (exit 0)
- **Prior artifacts (untouched):** [`examples/settlement-001/`](../examples/settlement-001/) ([`docs/settlement-001.md`](settlement-001.md)) and [`examples/settlement-002/`](../examples/settlement-002/) ([`docs/settlement-002.md`](settlement-002.md)) remain frozen and untouched.
- **Development disclosure:** Authored and verified by coding agents; owner review and approval of the synthetic `settlement-003` operations and longevity contribution remain pending.

## CLI Commands

All commands use Python 3 standard library only and verify pinned contract/scenario digests, `geroscience` module evidence, repo-relative `source_ref` paths, and byte-exact canonical determinism:

```sh
# Verify vendored contract/scenario pins, schema/source_ref validity, and byte-exact determinism
python3 -B tools/settlement_operations.py check

# Emit canonical operations-contribution/1 JSON (both subcommands are equivalent)
python3 -B tools/settlement_operations.py emit-settlement-003 --out examples/settlement-003/operations-contribution.json
python3 -B tools/settlement_operations.py emit --out /tmp/operations-contribution.json

# Verify an existing file matches freshly emitted canonical bytes without modifying it
python3 -B tools/settlement_operations.py emit-settlement-003 --out examples/settlement-003/operations-contribution.json --check
```

## Declared Capability & Weekly Operations Tasks

Active training tasks and instructor-crew capacity apply to the **7 crewed sites** (`earth-subsurface`, `earth-surface-rural-florida`, `earth-underwater`, `mars-subsurface`, `moon-subsurface`, `orbital-station`, `sky-island`). Uncrewed `satellite-platform` and `exploratory_deferred` `deep-space-ship` carry no onsite training tasks or instructor-crew allocation.

### Capability (`capabilities`)

| `capability_id` | Performer | Skills | Max safety class | Readiness | Hours/week (per site) | Status | `source_ref` |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| `uniStemCourseSimulators:instructor-crew` | `crew` | `teaching_training` (strictly limited) | `S3_crew_judgement_only` | `R0` | `12` | `declared_assumption` | `tools/settlement_operations.py` |

### Tasks (`tasks`)

| `task_id` | Title | Required skills | Safety class | Hours/week (per site) | Sites | Status | `source_ref` |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| `uniStemCourseSimulators:crew-stem-habitat-operations-training` | Crew STEM, habitat & operations simulator training | `teaching_training` | `S3_crew_judgement_only` | `4` | 7 crewed sites | `declared_assumption` | `content/courses/agriculture-construction-habitats/course.json` |
| `uniStemCourseSimulators:geroscience-curriculum-evidence-training` | Geroscience & regenerative biology evidence-appraisal training | `teaching_training` | `S3_crew_judgement_only` | `2` | 7 crewed sites | `declared_assumption` | `content/courses/geroscience/course.json` |
| `uniStemCourseSimulators:catalog-and-lab-validator-checks` | Course catalog & lab validator checks | `data_review_evidence` | `S0_software_only` | `2` | 7 crewed sites | `declared_assumption` | `tools/validate_content.py` |

Weekly `teaching_training` demand across the two `S3_crew_judgement_only` training tasks totals `6 h/wk` per active crewed site (`4 + 2`), leaving `6 h/wk` of headroom within the `12 h/wk` `uniStemCourseSimulators:instructor-crew` allowance for cross-zone training support.

## Longevity Hallmarks Audit (`geroscience`)

`uniStemCourseSimulators:geroscience-hallmarks-curriculum` (`approach: "education_training"`, `evidence_level: "literature_evidence_only"`, `source_ref: "content/courses/geroscience/course.json"`) lists only the **11 of 12** López-Otín et al. (2023) hallmarks of aging that have authored modules and readings in the Phase 2 baseline `content/courses/geroscience/course.json` manifest:

| Hallmark (`scenario.hallmarks`) | Claimed in Phase 2? | Backing module(s) & reading(s) in `content/courses/geroscience/` |
| --- | --- | --- |
| `genomic_instability` | Yes | `geroscience-module-9` (`modules/05-genome-instability-and-repair-capacity.md`) |
| `telomere_attrition` | Yes | `geroscience-module-18` (`modules/telomere-maintenance-short-ends-and-evidence.md`), `geroscience-module-19` (`assignments/coursework-01-telomere-rescue-comparison.md`) |
| `epigenetic_alterations` | Yes | `geroscience-module-8` (`modules/04b-aging-clocks-and-partial-reprogramming.md`) |
| `loss_of_proteostasis` | Yes | `geroscience-module-10` (`modules/06-proteostasis-autophagy-and-mitochondria.md`) |
| `disabled_macroautophagy` | Yes | `geroscience-module-10` (`modules/06-proteostasis-autophagy-and-mitochondria.md`) |
| `deregulated_nutrient_sensing` | Yes | `geroscience-module-11` (`modules/07-nutrient-sensing-and-lifespan-interventions.md`) |
| `mitochondrial_dysfunction` | Yes | `geroscience-module-10` (`modules/06-proteostasis-autophagy-and-mitochondria.md`) |
| `cellular_senescence` | Yes | `geroscience-module-2` (`modules/02-senescence-inflammation-and-tissue-context.md`), `geroscience-module-6` (`modules/02b-testing-senescent-cell-causality.md`) |
| `stem_cell_exhaustion` | Yes | `geroscience-module-3` (`modules/03-stem-cells-niches-and-regenerative-capacity.md`), `geroscience-module-7` (`modules/03b-clonal-hematopoiesis-and-circulating-factors.md`) |
| `altered_intercellular_communication` | Yes | `geroscience-module-1` (`modules/01-aging-as-a-systems-process.md`), `geroscience-module-2` (`modules/02-senescence-inflammation-and-tissue-context.md`), `geroscience-module-3` (`modules/03-stem-cells-niches-and-regenerative-capacity.md`), `geroscience-module-7` (`modules/03b-clonal-hematopoiesis-and-circulating-factors.md`) |
| `chronic_inflammation` | Yes | `geroscience-module-2` (`modules/02-senescence-inflammation-and-tissue-context.md`), `geroscience-module-7` (`modules/03b-clonal-hematopoiesis-and-circulating-factors.md`) |
| `dysbiosis` | **No (omitted)** | Not covered in the Phase 2 baseline `geroscience` manifest; intentionally excluded rather than over-claimed |

All geroscience materials are educational evidence appraisal and synthetic-data quantitative checks citing link-only primary literature (`López-Otín et al., 2023`, `doi:10.1016/j.cell.2022.11.001` and linked studies); no clinical, wet-lab protocol, therapeutic, or human-aging intervention claims are made.

## Phase 4 Course Lessons & Vendored Allocation Tables

Phase 4 adds two original STEM lessons backed by the frozen Phase 3 `settlement-003` allocation CSVs (copied byte-exact from `habitat-resource-sandbox` commit `00508c63`) while leaving frozen Phase-2 `examples/settlement-003/operations-contribution.json` (`9187` bytes, SHA-256 `45aa85c60c5f7281ffbfd1263983908fead8e3ce83b19a7659e90adb164a888c`) untouched:

- **`agriculture-construction-habitats` `0.10.0` → `0.11.0` (Lesson 18 — `agriculture-construction-habitats-18`):** [*Who does the work? Allocating tasks across crew, humanoids, drones and construction equipment*](../content/courses/agriculture-construction-habitats/modules/13-operations-allocation-and-humanoid-gaps.md) and lab worksheet [`labs/settlement-003-operations-allocation.md`](../content/courses/agriculture-construction-habitats/labs/settlement-003-operations-allocation.md), vendoring:
  - [`labs/settlement-003-site-summary.csv`](../content/courses/agriculture-construction-habitats/labs/settlement-003-site-summary.csv) (`1371` bytes, SHA-256 `5d8506448738a1e22b480001dc7b0a85fac595ae87d881731caa9fc5fa060d74`)
  - [`labs/settlement-003-humanoid-gaps.csv`](../content/courses/agriculture-construction-habitats/labs/settlement-003-humanoid-gaps.csv) (`2770` bytes, SHA-256 `da9fdaae2195b0ce57226c4e484b043a212aa7acfdc6830b1498e79aae0b6605`)
  - [`labs/settlement-003-task-assignments.csv`](../content/courses/agriculture-construction-habitats/labs/settlement-003-task-assignments.csv) (`58040` bytes, SHA-256 `0e73d982f5144aea876083c8b609c3e941a16a8ce5a08a9a8041407f1d7d1d12`)
- **`geroscience` `0.7.1` → `0.8.0` (Week 12, Lesson 22 — `geroscience-22`):** [*Mapping a research portfolio onto the hallmarks of aging*](../content/courses/geroscience/modules/14-mapping-a-research-portfolio-onto-the-hallmarks-of-aging.md) and lab worksheet [`labs/02-settlement-003-longevity-coverage.md`](../content/courses/geroscience/labs/02-settlement-003-longevity-coverage.md), vendoring:
  - [`labs/settlement-003-longevity-coverage.csv`](../content/courses/geroscience/labs/settlement-003-longevity-coverage.csv) (`6740` bytes, SHA-256 `9fe88d28799b6beafa4523c1cc2beb9bda4c499903cb1129718a43ec384fce0e`)
  - Honestly documents `11/12` overall coverage, `7/12` non-educational research coverage, `5` research-uncovered hallmarks (`telomere_attrition`, `loss_of_proteostasis`, `disabled_macroautophagy`, `chronic_inflammation`, `dysbiosis`) and `0` links for `dysbiosis` in the frozen Phase-2 baseline, while adding a concise educational subsection introducing dysbiosis as the 12th hallmark (citing López-Otín et al., 2023, *Cell* 186(2):243–278, `doi:10.1016/j.cell.2022.11.001`).
