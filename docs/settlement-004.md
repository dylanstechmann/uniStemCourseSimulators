# Settlement-004 Operations & Longevity Contribution (`training-center`)

> **AI-assisted personal hobby and learning prototype.** All task hours, instructor-crew
> capacities, site allocations, and educational hallmark links in this document and its JSON
> artifacts are synthetic and illustrative (`R0` declared assumptions /
> `literature_evidence_only` / `curriculum_only`). Every course package in
> `uniStemCourseSimulators` remains **partial, unreviewed, and formative-only**
> (`workload.estimated_total_hours = null` in all 33 manifests); no academic credit,
> accreditation, university equivalency, course completion, or operational competency is
> claimed. `BG-001..015` remain **UNRESOLVED**, `sustainability` remains **`not_assessed`**,
> and `deep-space-ship` enters **`comparative_transit_ledger`** operations bookkeeping with
> `physical_flight_ready=false` and `habitability_assessed=false`. No flight, clinical,
> wet-lab protocol, therapeutic, habitation, life-support, agronomic, fabrication, or
> construction readiness is claimed.

## Provenance & Pinned Digests

- **Repository / Zone:** `uniStemCourseSimulators` → `training-center` (*STEM Training & Simulation Center*)
- **Contract schema:** `operations-contribution/2` against `settlement-operations-scenario/2` (`settlement-004`)
- **Horizon:** `week` (weekly synthetic operations hours across 9 declared sites and 20 contributing repositories, adding 5 sibling longevity repositories in `medical-research`, upgrading `deep-space-ship` to `comparative_transit_ledger`, and adding structured `evidence_depth` grading on longevity links)
- **Upstream scenario contract & validator credit:** `habitat-resource-sandbox` (`settlement_004_contract.py` and `examples/settlement-004/scenario.json`, vendored byte-exact)
- **Vendored scenario file:** [`examples/settlement-004/scenario.json`](../examples/settlement-004/scenario.json)
  - Size: `12094` bytes
  - SHA-256: `a6294aebab8d506ac3039c3cfb3256060952581cf8ce54d9908264246b12846b`
- **Vendored contract/validator module:** [`tools/settlement_004_contract.py`](../tools/settlement_004_contract.py)
  - Size: `47100` bytes
  - SHA-256: `79caca0e4e5c874382bf08ba822a8ce6b73cd934e2cd99ef1244705afa416a47`
- **Emitted contribution file:** [`examples/settlement-004/operations-contribution.json`](../examples/settlement-004/operations-contribution.json)
  - Size: `10116` bytes
  - SHA-256: `2fb21dc796a04ffe78b50da8c63ca770abf2381afa55572b5640c5d85217050a`
  - Validated with `python3 -B /workspace/habitat-resource-sandbox/settlement_004_contract.py validate-contribution examples/settlement-004/operations-contribution.json --scenario examples/settlement-004/scenario.json --repo-root .` (exit 0)
- **Prior artifacts (untouched):** [`examples/settlement-001/`](../examples/settlement-001/) ([`docs/settlement-001.md`](settlement-001.md)), [`examples/settlement-002/`](../examples/settlement-002/) ([`docs/settlement-002.md`](settlement-002.md)), and [`examples/settlement-003/`](../examples/settlement-003/) ([`docs/settlement-003.md`](settlement-003.md)), along with [`tools/settlement_operations_contract.py`](../tools/settlement_operations_contract.py) (`43666` bytes, SHA-256 `fb45a5010c0db2917913efa9fc7dfab8d63b81b9a0612ff7718751b9122ec402`), remain frozen and untouched.
- **Development disclosure:** Authored and verified by coding agents; owner review and approval of the synthetic `settlement-004` operations and longevity contribution remain pending. Phase 2 emits only the contribution artifact; course package updates (`agriculture-construction-habitats` `0.12.0` and `geroscience` `0.9.0`) are deferred to Phase 4 after hub allocation.

## CLI Commands

All commands use Python 3 standard library only and verify pinned contract/scenario digests, `geroscience` 0.8.0 module evidence across all 12 hallmarks, repo-relative `source_ref` paths, and byte-exact canonical determinism:

```sh
# Verify vendored contract/scenario pins, schema/source_ref validity, and byte-exact determinism
python3 -B tools/settlement_004.py check

# Emit canonical operations-contribution/2 JSON (both subcommands are equivalent)
python3 -B tools/settlement_004.py emit-settlement-004 --out examples/settlement-004/operations-contribution.json
python3 -B tools/settlement_004.py emit --out /tmp/operations-contribution.json

# Verify an existing file matches freshly emitted canonical bytes without modifying it
python3 -B tools/settlement_004.py emit-settlement-004 --out examples/settlement-004/operations-contribution.json --check
```

## Declared Capability & Weekly Operations Tasks

Active training tasks and instructor-crew capacity apply to the **8 active crewed/field/transit sites**: `deep-space-ship` (`comparative_transit_ledger`, upgraded from `exploratory_deferred` via 5/5 synthetic physical ledgers in upstream `examples/settlement-004/deep-space-ship-ledgers-v2.json` with `physical_flight_ready=false` and `habitability_assessed=false`), `earth-subsurface`, `earth-surface-rural-florida`, `earth-underwater`, `mars-subsurface`, `moon-subsurface`, `orbital-station`, and `sky-island`. Only uncrewed `satellite-platform` carries no onsite training tasks or instructor-crew allocation.

### Capability (`capabilities`)

| `capability_id` | Performer | Skills | Max safety class | Readiness | Hours/week (per site) | Sites | Status | `source_ref` |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- |
| `uniStemCourseSimulators:instructor-crew` | `crew` | `teaching_training` (strictly limited) | `S3_crew_judgement_only` | `R0` | `12` | 8 active sites (incl. `deep-space-ship`) | `declared_assumption` | `tools/settlement_004.py` |

### Tasks (`tasks`)

| `task_id` | Title | Required skills | Safety class | Hours/week (per site) | Sites | Status | `source_ref` |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| `uniStemCourseSimulators:crew-stem-habitat-operations-training` | Crew STEM, habitat & operations simulator training | `teaching_training` | `S3_crew_judgement_only` | `4` | 8 active sites | `declared_assumption` | `content/courses/agriculture-construction-habitats/course.json` |
| `uniStemCourseSimulators:geroscience-curriculum-evidence-training` | Geroscience & regenerative biology evidence-appraisal training | `teaching_training` | `S3_crew_judgement_only` | `2` | 8 active sites | `declared_assumption` | `content/courses/geroscience/course.json` |
| `uniStemCourseSimulators:catalog-and-lab-validator-checks` | Course catalog & lab validator checks | `data_review_evidence` | `S0_software_only` | `2` | 8 active sites | `declared_assumption` | `tools/validate_content.py` |

Weekly `teaching_training` demand across the two `S3_crew_judgement_only` training tasks totals `6 h/wk` per active site (`4 + 2`), leaving `6 h/wk` of headroom within the `12 h/wk` `uniStemCourseSimulators:instructor-crew` allowance for cross-zone training support across all 8 active sites (including `deep-space-ship`).

## Longevity Hallmarks Audit (`geroscience` `0.8.0`)

`uniStemCourseSimulators:geroscience-hallmarks-curriculum` (`approach: "education_training"`, `evidence_level: "literature_evidence_only"`, `evidence_depth: "curriculum_only"`, `source_ref: "content/courses/geroscience/course.json"`) covers all **12 of 12** López-Otín et al. (2023) hallmarks of aging now backed by authored modules and readings in `content/courses/geroscience/course.json` (`0.8.0`). In `settlement-003`, `dysbiosis` was intentionally omitted because `geroscience` `0.7.1` lacked authored dysbiosis instruction; `geroscience` `0.8.0` subsequently added `geroscience-module-22` (`geroscience-22`) with a conceptual dysbiosis subsection introducing microbiome–age confounding and causal study-design limits. Tagging `evidence_depth: "curriculum_only"` explicitly distinguishes educational coverage from non-educational research, modeling, or experimental evidence.

| Hallmark (`scenario.hallmarks`) | Claimed in `settlement-004`? | `evidence_depth` | Backing module(s) & reading(s) in `content/courses/geroscience/` (`0.8.0`) |
| --- | --- | --- | --- |
| `genomic_instability` | Yes | `curriculum_only` | `geroscience-module-9` (`modules/05-genome-instability-and-repair-capacity.md`) |
| `telomere_attrition` | Yes | `curriculum_only` | `geroscience-module-18` (`modules/telomere-maintenance-short-ends-and-evidence.md`), `geroscience-module-19` (`assignments/coursework-01-telomere-rescue-comparison.md`) |
| `epigenetic_alterations` | Yes | `curriculum_only` | `geroscience-module-8` (`modules/04b-aging-clocks-and-partial-reprogramming.md`) |
| `loss_of_proteostasis` | Yes | `curriculum_only` | `geroscience-module-10` (`modules/06-proteostasis-autophagy-and-mitochondria.md`) |
| `disabled_macroautophagy` | Yes | `curriculum_only` | `geroscience-module-10` (`modules/06-proteostasis-autophagy-and-mitochondria.md`) |
| `deregulated_nutrient_sensing` | Yes | `curriculum_only` | `geroscience-module-11` (`modules/07-nutrient-sensing-and-lifespan-interventions.md`) |
| `mitochondrial_dysfunction` | Yes | `curriculum_only` | `geroscience-module-10` (`modules/06-proteostasis-autophagy-and-mitochondria.md`) |
| `cellular_senescence` | Yes | `curriculum_only` | `geroscience-module-2` (`modules/02-senescence-inflammation-and-tissue-context.md`), `geroscience-module-6` (`modules/02b-testing-senescent-cell-causality.md`) |
| `stem_cell_exhaustion` | Yes | `curriculum_only` | `geroscience-module-3` (`modules/03-stem-cells-niches-and-regenerative-capacity.md`), `geroscience-module-7` (`modules/03b-clonal-hematopoiesis-and-circulating-factors.md`) |
| `altered_intercellular_communication` | Yes | `curriculum_only` | `geroscience-module-1` (`modules/01-aging-as-a-systems-process.md`), `geroscience-module-2` (`modules/02-senescence-inflammation-and-tissue-context.md`), `geroscience-module-3` (`modules/03-stem-cells-niches-and-regenerative-capacity.md`), `geroscience-module-7` (`modules/03b-clonal-hematopoiesis-and-circulating-factors.md`) |
| `chronic_inflammation` | Yes | `curriculum_only` | `geroscience-module-2` (`modules/02-senescence-inflammation-and-tissue-context.md`), `geroscience-module-7` (`modules/03b-clonal-hematopoiesis-and-circulating-factors.md`) |
| `dysbiosis` | Yes (conceptual, added in `0.8.0`) | `curriculum_only` | `geroscience-module-22` (`modules/14-mapping-a-research-portfolio-onto-the-hallmarks-of-aging.md`) |

All geroscience materials are educational evidence appraisal and synthetic-data quantitative checks citing link-only primary literature (`López-Otín et al., 2023`, *Cell* 186(2):243–278, `doi:10.1016/j.cell.2022.11.001` and linked studies); no clinical, wet-lab protocol, therapeutic, or human-aging intervention claims are made.

## Phase 4 Course Lessons & Vendored Transit / Allocation Tables

Phase 4 adds two original STEM lessons backed by the frozen Phase 1 & Phase 3 `settlement-004` CSVs (copied byte-exact from `habitat-resource-sandbox` commits `9a95640` and `6bc04917`) while leaving frozen Phase-2 `examples/settlement-004/operations-contribution.json` (`10116` bytes, SHA-256 `2fb21dc796a04ffe78b50da8c63ca770abf2381afa55572b5640c5d85217050a`) byte-untouched:

- **`agriculture-construction-habitats` `0.11.0` → `0.12.0` (Block 13 / Week 15, Lesson 19 — `agriculture-construction-habitats-19`):** [*Deep-space closed-loop transit ledgers & humanoid fleet-relief tradeoffs*](../content/courses/agriculture-construction-habitats/modules/14-deep-space-transit-ledgers-and-fleet-relief.md) and lab worksheet [`labs/settlement-004-deep-space-and-cap-inc.md`](../content/courses/agriculture-construction-habitats/labs/settlement-004-deep-space-and-cap-inc.md), vendoring:
  - [`labs/settlement-004-deep-space-ledgers.csv`](../content/courses/agriculture-construction-habitats/labs/settlement-004-deep-space-ledgers.csv) (`12886` bytes, SHA-256 `d74f01ba36f5a07f094bfa60ea0c5212a9f37fa6e86b2c90c53f2304d7dad22a`)
  - [`labs/settlement-004-site-summary.csv`](../content/courses/agriculture-construction-habitats/labs/settlement-004-site-summary.csv) (`1432` bytes, SHA-256 `14bfa63719dc28f845a0505269a60aeffb91675e274f39c168cc789db6f5aac2`)
  - [`labs/settlement-004-counterfactual-cap-inc.csv`](../content/courses/agriculture-construction-habitats/labs/settlement-004-counterfactual-cap-inc.csv) (`6279` bytes, SHA-256 `dda2488f7ee05d3e9878482934e469fc5c8245400f486cda65e166008ebf0776`)
- **`geroscience` `0.8.0` → `0.9.0` (Week 13, Lesson 23 — `geroscience-23`):** [*Evidence depth across all 12 hallmarks: grading E0–E4 compound, senolytic, SenMayo, and mini-organ portfolios*](../content/courses/geroscience/modules/15-evidence-depth-across-all-12-hallmarks.md) and lab worksheet [`labs/03-settlement-004-longevity-coverage.md`](../content/courses/geroscience/labs/03-settlement-004-longevity-coverage.md), vendoring:
  - [`labs/settlement-004-longevity-coverage.csv`](../content/courses/geroscience/labs/settlement-004-longevity-coverage.csv) (`13876` bytes, SHA-256 `50fe6c5a7379c5803c39717cc62bdc82ba320baa7fa91c711a2320b43b892a86`)
  - Registers Saul et al. (2022), *A new gene set identifies senescent cells and predicts senescence-associated pathways across tissues*, *Nature Communications* 13:4827 (`doi:10.1038/s41467-022-32552-1`) strictly link-only alongside López-Otín et al. (2023), teaching why `12/12` research coverage still leaves `7/12` `thin_evidence_flag = true` hallmarks and `0/12` `E4_human_or_lifespan` claims alongside `R0` simulation-only counterfactual bio-lab automation (`40.85% → 72.80%`). Previous `0.8.0` review snapshot is archived at [`docs/GEROSCIENCE_REVIEW_SNAPSHOT-0.8.0.md`](GEROSCIENCE_REVIEW_SNAPSHOT-0.8.0.md).
