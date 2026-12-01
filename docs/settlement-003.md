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
