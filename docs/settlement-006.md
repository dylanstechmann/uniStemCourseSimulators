# Settlement-006 Operations & Longevity Contribution (`training-center`)

> **AI-assisted personal hobby and learning prototype.** All task hours, instructor-crew
> capacities, site allocations, and educational hallmark links in this document and its JSON
> artifacts are synthetic and illustrative (`R0` declared assumptions /
> `literature_evidence_only` / `curriculum_only` /
> `owner_review_status = not_applicable_synthetic_or_curriculum`). Every course package in
> `uniStemCourseSimulators` remains **partial, unreviewed, and formative-only**
> (`workload.estimated_total_hours = null` in all 33 manifests; `747` lessons at the frozen
> Phase-2 contribution pin, `749` lessons after the Phase-4 curriculum integration below);
> no academic credit, accreditation, university equivalency, course completion, or
> operational competency is claimed. `BG-001..015` remain **UNRESOLVED**, `sustainability`
> remains **`not_assessed`**, and `deep-space-ship` remains in
> **`comparative_transit_ledger`** operations bookkeeping with
> `physical_flight_ready=false` and `habitability_assessed=false`. All 6 pruned
> `settlement-004` repositories are recorded read-only in `scenario.retired_repos` and
> excluded from live dependencies. No flight, clinical, wet-lab protocol, therapeutic,
> habitation, life-support, agronomic, fabrication, or construction readiness is claimed.

## Provenance & Pinned Digests

- **Repository / Zone:** `uniStemCourseSimulators` → `training-center` (*STEM Training & Simulation Center*)
- **Contract schema:** `operations-contribution/4` against `settlement-operations-scenario/4` (`settlement-006`)
- **Horizon & tie-break policy:** `week` across 9 declared sites, 14 active contributing repositories across 10 zones, and 6 pruned `settlement-004` repositories pinned read-only in `scenario.retired_repos`, with primary stationary-first tie-break policy `prefer_non_humanoid_stationary_first` (`standard` retained for legacy comparison), strict live-only dependencies, non-overclaiming `evidence_depth` checks, required `owner_review_status` on every `longevity_link`, and fail-closed `owner-s3-adjudication-worksheet/1` verification
- **Phase-2 catalog pin vs live Phase-4 catalog:** The frozen Phase-2 contribution pins the `33`-course / `747`-lesson Phase-2 catalog floor (`agriculture-construction-habitats` `0.13.0` with 20 lessons; `geroscience` `0.10.0` with 26 lessons). Following Hub Phase-3 allocation, the completed Phase-4 curriculum integration (below) advances the live catalog to `33` partial course packages / `749` lessons (`agriculture-construction-habitats` `0.14.0` with 21 lessons; `geroscience` `0.11.0` with 27 lessons); the emitter and tests validate live catalog floors dynamically (`>= 33` courses, `>= 747` lessons) so Phase-4 lesson additions preserve the frozen Phase-2 contribution bytes untouched
- **Upstream scenario contract & validator credit:** `habitat-resource-sandbox` (`settlement_006_contract.py` and `examples/settlement-006/scenario.json`, vendored byte-exact)
- **Vendored scenario file:** [`examples/settlement-006/scenario.json`](../examples/settlement-006/scenario.json)
  - Size: `16069` bytes
  - SHA-256: `ede4fbba0218b1fc2a05c4cf329e0730f952c81094161a45395d13ed16e92ff8`
- **Vendored contract/validator module:** [`tools/settlement_006_contract.py`](../tools/settlement_006_contract.py)
  - Size: `96957` bytes
  - SHA-256: `334ecabac318a5b1de02e80c9c0de48862f680bea3ca8269428d02e5cadc6aca`
- **Emitted contribution file:** [`examples/settlement-006/operations-contribution.json`](../examples/settlement-006/operations-contribution.json)
  - Size: `13805` bytes
  - SHA-256: `693ce394de8746cabfbd19a4f27fcecad0f8945216817853832ec8b391498a6d`
  - Validated with `python3 -B tools/settlement_006_contract.py validate-contribution examples/settlement-006/operations-contribution.json --scenario examples/settlement-006/scenario.json --repo-root .` (exit 0)
- **Prior artifacts (untouched):** [`examples/settlement-001/`](../examples/settlement-001/) through [`examples/settlement-005/`](../examples/settlement-005/), [`docs/settlement-001.md`](settlement-001.md) through [`docs/settlement-005.md`](settlement-005.md), [`tools/settlement_operations_contract.py`](../tools/settlement_operations_contract.py), [`tools/settlement_004_contract.py`](../tools/settlement_004_contract.py), [`tools/settlement_004.py`](../tools/settlement_004.py), [`tools/settlement_005_contract.py`](../tools/settlement_005_contract.py), [`tools/settlement_005.py`](../tools/settlement_005.py), all 31 untouched course packages, and archived review snapshots (`docs/GEROSCIENCE_REVIEW_SNAPSHOT-0.7.0.md` through `0.10.0.md`) remain untouched.
- **Development disclosure:** Authored and verified by coding agents; owner review and approval of the synthetic `settlement-006` operations and longevity contribution and Phase-4 curriculum updates remain pending. The frozen Phase-2 pin itself covered only the contract, scenario, emitter, contribution, documentation, and tests (leaving `content/` and snapshots unmodified at Phase-2 time); the completed post-Hub Phase-4 curriculum updates to `agriculture-construction-habitats` (`0.14.0`) and `geroscience` (`0.11.0`) are recorded in the Phase-4 integration section below while preserving the frozen Phase-2 contribution bytes untouched.

## CLI Commands

All commands use Python 3 standard library only and verify pinned contract/scenario digests, dynamic live catalog floors (`>= 33` courses, `>= 747` lessons), `geroscience` module evidence across all 12 hallmarks plus Modules 23–24, `agriculture-construction-habitats` backing readings, active-only dependencies, repo-relative `source_ref` paths, and byte-exact canonical determinism:

```sh
# Verify vendored contract/scenario pins, live catalog floors, schema/source_ref validity, and byte-exact determinism
python3 -B tools/settlement_006.py check

# Emit canonical operations-contribution/4 JSON (both subcommands are equivalent)
python3 -B tools/settlement_006.py emit-settlement-006 --out examples/settlement-006/operations-contribution.json
python3 -B tools/settlement_006.py emit --out /tmp/operations-contribution.json

# Verify an existing file matches freshly emitted canonical bytes without modifying it
python3 -B tools/settlement_006.py emit-settlement-006 --out examples/settlement-006/operations-contribution.json --check

# Validate via the vendored settlement-006 contract CLI
python3 -B tools/settlement_006_contract.py validate-contribution examples/settlement-006/operations-contribution.json --scenario examples/settlement-006/scenario.json --repo-root .
```

## Declared Capability & Weekly Operations Tasks

Active training tasks and instructor-crew capacity apply to the **8 active crewed/field/transit sites**: `deep-space-ship` (`comparative_transit_ledger` via frozen 5/5 synthetic physical ledgers in upstream `examples/settlement-004/deep-space-ship-ledgers-v2.json` with `physical_flight_ready=false` and `habitability_assessed=false`), `earth-subsurface`, `earth-surface-rural-florida`, `earth-underwater`, `mars-subsurface`, `moon-subsurface`, `orbital-station`, and `sky-island`. Only uncrewed `satellite-platform` carries no onsite training tasks or instructor-crew allocation.

### Capability (`capabilities`)

| `capability_id` | Performer | Skills | Max safety class | Readiness | Hours/week (per site) | Sites | Status | `source_ref` |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- |
| `uniStemCourseSimulators:instructor-crew` | `crew` | `teaching_training` (strictly limited) | `S3_crew_judgement_only` | `R0` | `12` | 8 active sites (incl. `deep-space-ship`) | `declared_assumption` | `tools/settlement_006.py` |

### Tasks (`tasks`)

| `task_id` | Title | Required skills | Safety class | Hours/week (per site) | Sites | Status | `source_ref` |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| `uniStemCourseSimulators:crew-stem-habitat-operations-training` | Crew STEM, habitat & operations simulator training | `teaching_training` | `S3_crew_judgement_only` | `4` | 8 active sites | `declared_assumption` | `content/courses/agriculture-construction-habitats/course.json` |
| `uniStemCourseSimulators:geroscience-curriculum-evidence-training` | Geroscience & regenerative biology evidence-appraisal training | `teaching_training` | `S3_crew_judgement_only` | `2` | 8 active sites | `declared_assumption` | `content/courses/geroscience/course.json` |
| `uniStemCourseSimulators:catalog-and-lab-validator-checks` | Course catalog & lab validator checks | `data_review_evidence` | `S0_software_only` | `2` | 8 active sites | `declared_assumption` | `tools/validate_content.py` |

Weekly `teaching_training` demand across the two `S3_crew_judgement_only` training tasks totals `6 h/wk` per active site (`4 + 2`), leaving `6 h/wk` of headroom within the `12 h/wk` `uniStemCourseSimulators:instructor-crew` allowance for cross-zone training support across all 8 active sites (including `deep-space-ship`).

## Active Dependencies (`dependencies`)

`settlement-006` enforces strict live-dependency validation against the 14 active `contributing_repos` and rejects all 6 retired `settlement-004` repositories (`open-perfusion-rig`, `organoid-oxygen-lab`, `organoid-phenotyping`, `regen-benchmark-kit`, `senescence-module-score`, `senolytic-likeness-screen`). `uniStemCourseSimulators` declares **8 active dependencies**:

| `on_repo` | Active zone | Link-only curriculum / operations context |
| --- | --- | --- |
| `artificial-womb-models` | `neonatal-support-research` | Link-only perfusion/neonatal-support educational reference cited from `geroscience` `0.10.0` |
| `base-editing-evidence` | `gene-editing-evidence` | Link-only plant base-editing evidence-appraisal context aligned with `agriculture-construction-habitats` `0.13.0` |
| `bioprinting-workbench` | `bio-lab` | Link-only biofabrication, biomaterials, and tissue-engineering educational reference context |
| `geroscience-compound-atlas` | `medical-research` | Link-only compound evidence-depth curation and primary-source citation appraisal context aligned with `geroscience` `0.10.0` `E0`–`E4` and assay-denominator coursework |
| `habitat-resource-sandbox` | `life-support` | CourseLab workstation power, upstream `settlement-006` scenario contract/allocator (`prefer_non_humanoid_stationary_first` / `standard`), and habitat/deep-space reference parameters |
| `open-construction-equipment` | `fabrication-yard` | Link-only `R0`–`R5` fabrication-readiness and construction safety-gate context (`agriculture-construction-habitats` `0.13.0`, `materials-engineering-fabrication` `0.2.0`) |
| `regen-workbench` | `medical-research` | Link-only regenerative-biology reference desk aligned with `geroscience` `0.10.0` appraisal modules |
| `rural-florida-agriculture` | `farm` | Terrestrial field-site (`earth-surface-rural-florida`) farm operations reference scenarios for `agriculture-construction-habitats` `0.13.0` |

## Longevity Hallmarks Audit (`geroscience` `0.10.0`)

`uniStemCourseSimulators:geroscience-hallmarks-curriculum` (`approach: "education_training"`, `evidence_level: "literature_evidence_only"`, `evidence_depth: "curriculum_only"`, `owner_review_status: "not_applicable_synthetic_or_curriculum"`, `source_ref: "content/courses/geroscience/course.json"`) covers all **12 of 12** López-Otín et al. (2023) hallmarks of aging backed by authored modules and readings in `content/courses/geroscience/course.json` (`0.10.0`, 26 lessons), including the conceptual dysbiosis subsection in `geroscience-module-22` (`geroscience-22`), the cross-hallmark `E0`–`E4` evidence-depth portfolio auditing lesson in `geroscience-module-23` (`geroscience-23`), and primary-source citation remediation, negative-control specificity, and assay-denominator auditing in `geroscience-module-24` (`geroscience-24`). Tagging `evidence_depth: "curriculum_only"` with `owner_review_status: "not_applicable_synthetic_or_curriculum"` keeps educational appraisal strictly quarantined from non-educational research, experimental evidence, and empirical `owner-s3-adjudication-worksheet/1` sign-offs.

| Hallmark (`scenario.hallmarks`) | Claimed in `settlement-006`? | `evidence_depth` | `owner_review_status` | Backing module(s) & reading(s) in `content/courses/geroscience/` (`0.10.0`) |
| --- | --- | --- | --- | --- |
| `genomic_instability` | Yes | `curriculum_only` | `not_applicable_synthetic_or_curriculum` | `geroscience-module-9` (`modules/05-genome-instability-and-repair-capacity.md`) |
| `telomere_attrition` | Yes | `curriculum_only` | `not_applicable_synthetic_or_curriculum` | `geroscience-module-18` (`modules/telomere-maintenance-short-ends-and-evidence.md`), `geroscience-module-19` (`assignments/coursework-01-telomere-rescue-comparison.md`) |
| `epigenetic_alterations` | Yes | `curriculum_only` | `not_applicable_synthetic_or_curriculum` | `geroscience-module-8` (`modules/04b-aging-clocks-and-partial-reprogramming.md`) |
| `loss_of_proteostasis` | Yes | `curriculum_only` | `not_applicable_synthetic_or_curriculum` | `geroscience-module-10` (`modules/06-proteostasis-autophagy-and-mitochondria.md`) |
| `disabled_macroautophagy` | Yes | `curriculum_only` | `not_applicable_synthetic_or_curriculum` | `geroscience-module-10` (`modules/06-proteostasis-autophagy-and-mitochondria.md`) |
| `deregulated_nutrient_sensing` | Yes | `curriculum_only` | `not_applicable_synthetic_or_curriculum` | `geroscience-module-11` (`modules/07-nutrient-sensing-and-lifespan-interventions.md`) |
| `mitochondrial_dysfunction` | Yes | `curriculum_only` | `not_applicable_synthetic_or_curriculum` | `geroscience-module-10` (`modules/06-proteostasis-autophagy-and-mitochondria.md`) |
| `cellular_senescence` | Yes | `curriculum_only` | `not_applicable_synthetic_or_curriculum` | `geroscience-module-2` (`modules/02-senescence-inflammation-and-tissue-context.md`), `geroscience-module-6` (`modules/02b-testing-senescent-cell-causality.md`) |
| `stem_cell_exhaustion` | Yes | `curriculum_only` | `not_applicable_synthetic_or_curriculum` | `geroscience-module-3` (`modules/03-stem-cells-niches-and-regenerative-capacity.md`), `geroscience-module-7` (`modules/03b-clonal-hematopoiesis-and-circulating-factors.md`) |
| `altered_intercellular_communication` | Yes | `curriculum_only` | `not_applicable_synthetic_or_curriculum` | `geroscience-module-1` (`modules/01-aging-as-a-systems-process.md`), `geroscience-module-2` (`modules/02-senescence-inflammation-and-tissue-context.md`), `geroscience-module-3` (`modules/03-stem-cells-niches-and-regenerative-capacity.md`), `geroscience-module-7` (`modules/03b-clonal-hematopoiesis-and-circulating-factors.md`) |
| `chronic_inflammation` | Yes | `curriculum_only` | `not_applicable_synthetic_or_curriculum` | `geroscience-module-2` (`modules/02-senescence-inflammation-and-tissue-context.md`), `geroscience-module-7` (`modules/03b-clonal-hematopoiesis-and-circulating-factors.md`) |
| `dysbiosis` | Yes | `curriculum_only` | `not_applicable_synthetic_or_curriculum` | `geroscience-module-22` (`modules/14-mapping-a-research-portfolio-onto-the-hallmarks-of-aging.md`) |
| Cross-hallmark `E0`–`E4` audit (all 12) | Yes (`0.9.0+`) | `curriculum_only` | `not_applicable_synthetic_or_curriculum` | `geroscience-module-23` (`modules/15-evidence-depth-across-all-12-hallmarks.md`) |
| Primary-source remediation & assay denominators (all 12) | Yes (`0.10.0`) | `curriculum_only` | `not_applicable_synthetic_or_curriculum` | `geroscience-module-24` (`modules/16-primary-source-remediation-and-assay-denominators.md`) |

All geroscience materials are educational evidence appraisal and synthetic-data quantitative checks citing link-only primary literature (`López-Otín et al., 2023`, *Cell* 186(2):243–278, `doi:10.1016/j.cell.2022.11.001`; `Saul et al., 2022`, *Nature Communications* 13:4827, `doi:10.1038/s41467-022-32552-1`; `Fridman & Tainsky, 2008`, `doi:10.1038/onc.2008.213`; `Gutierrez-Rodrigues et al., 2014`, `doi:10.1371/journal.pone.0113747`; `Klionsky et al., 2021`, `doi:10.1080/15548627.2020.1797280`); no clinical, wet-lab protocol, therapeutic, or human-aging intervention claims are made.

## Phase 4 Curriculum Integration (Post-Hub Allocation)

After Hub Phase 3 allocation, Phase 4 integrates the frozen `settlement-006` hub CSVs into two course packages (advancing the live catalog from `33` courses / `747` lessons to `33` courses / `749` lessons) while leaving frozen Phase-2 `examples/settlement-006/operations-contribution.json` (`13805` bytes, SHA-256 `693ce394de8746cabfbd19a4f27fcecad0f8945216817853832ec8b391498a6d`) byte-untouched:

- **`agriculture-construction-habitats` `0.13.0` → `0.14.0` (Block 15 / Week 17, Lesson 21 — `agriculture-construction-habitats-21`):** [*Radiator area, O₂ closure, 6-habitat electrical bus closure & Florida storm-resilience sizing*](../content/courses/agriculture-construction-habitats/modules/16-radiator-o2-bus-closure-and-florida-storm-sizing.md) and lab worksheet [`labs/settlement-006-closure-trades-and-storm-sizing.md`](../content/courses/agriculture-construction-habitats/labs/settlement-006-closure-trades-and-storm-sizing.md), vendoring:
  - [`labs/settlement-006-site-summary.csv`](../content/courses/agriculture-construction-habitats/labs/settlement-006-site-summary.csv) (`2203` bytes, SHA-256 `1b05b34a101a60f4ce982014cd9f19d3675774213e8256dca9b7b25a39923a34`)
  - [`labs/settlement-006-closure-trade-summary.csv`](../content/courses/agriculture-construction-habitats/labs/settlement-006-closure-trade-summary.csv) (`8409` bytes, SHA-256 `35b575569169488e8d92e5d7fadd0c59c5988b72dbea6f9f9d8eb27b41210338`)
  - [`labs/settlement-006-energy-thermal-overlay.csv`](../content/courses/agriculture-construction-habitats/labs/settlement-006-energy-thermal-overlay.csv) (`5981` bytes, SHA-256 `91258a6c29a733860122159c8f7932dad87f58c2677cd7331429af1a7cfe512c`)
  - [`labs/settlement-006-counterfactual-cap-inc.csv`](../content/courses/agriculture-construction-habitats/labs/settlement-006-counterfactual-cap-inc.csv) (`11704` bytes, SHA-256 `bc39b6f51908caf6dbcbe7c8473b204e8fa582f126d1e1a22d8274f9923d794f`)
- **`geroscience` `0.10.0` → `0.11.0` (Week 14, Lesson 25 — `geroscience-25`):** [*Human S3 full-text adjudication governance, virtual-cell hypothesis generation vs wet-lab validation & thin-hallmark falsification criteria*](../content/courses/geroscience/modules/17-s3-adjudication-virtual-cells-and-thin-hallmark-falsification.md) and lab worksheet [`labs/05-settlement-006-longevity-coverage.md`](../content/courses/geroscience/labs/05-settlement-006-longevity-coverage.md), vendoring:
  - [`labs/settlement-006-longevity-coverage.csv`](../content/courses/geroscience/labs/settlement-006-longevity-coverage.csv) (`13079` bytes, SHA-256 `7df1952b27ee1e6623a5ac17c5002b920808d7d28c0dd65e2ad851b358a15e9a`)
  - Archives the `0.10.0` review snapshot verbatim at [`docs/GEROSCIENCE_REVIEW_SNAPSHOT-0.10.0.md`](GEROSCIENCE_REVIEW_SNAPSHOT-0.10.0.md) alongside preserved [`docs/GEROSCIENCE_REVIEW_SNAPSHOT-0.9.0.md`](GEROSCIENCE_REVIEW_SNAPSHOT-0.9.0.md), [`docs/GEROSCIENCE_REVIEW_SNAPSHOT-0.8.0.md`](GEROSCIENCE_REVIEW_SNAPSHOT-0.8.0.md) and [`docs/GEROSCIENCE_REVIEW_SNAPSHOT-0.7.0.md`](GEROSCIENCE_REVIEW_SNAPSHOT-0.7.0.md).
