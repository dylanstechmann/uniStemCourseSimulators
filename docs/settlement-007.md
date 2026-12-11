# Settlement-007 Operations & Longevity Contribution (`training-center`)

> **AI-assisted personal hobby and learning prototype.** All task hours, instructor-crew
> capacities, site allocations, and educational hallmark links in this document and its JSON
> artifacts are synthetic and illustrative (`R0` declared assumptions /
> `literature_evidence_only` / `curriculum_only` /
> `owner_review_status = not_applicable_synthetic_or_curriculum`). Every course package in
> `uniStemCourseSimulators` remains **partial, unreviewed, and formative-only**
> (`workload.estimated_total_hours = null` in all 33 manifests; `749` lessons at the frozen
> Phase-2 contribution pin); no academic credit, accreditation, university equivalency, course
> completion, or operational competency is claimed. `BG-001..015` remain **UNRESOLVED**,
> `sustainability` remains **`not_assessed`**, and `deep-space-ship` remains in
> **`comparative_transit_ledger`** operations bookkeeping with
> `physical_flight_ready=false` and `habitability_assessed=false`. All 6 pruned
> `settlement-004` repositories are recorded read-only in `scenario.retired_repos` and
> excluded from live dependencies. No flight, clinical, wet-lab protocol, therapeutic,
> habitation, life-support, agronomic, fabrication, or construction readiness is claimed.

## Provenance & Pinned Digests

- **Repository / Zone:** `uniStemCourseSimulators` → `training-center` (*STEM Training & Simulation Center*)
- **Contract schema:** `operations-contribution/5` against `settlement-operations-scenario/5` (`settlement-007`)
- **Horizon & tie-break policy:** `week` across 9 declared sites, 14 active contributing repositories across 10 zones, and 6 pruned `settlement-004` repositories pinned read-only in `scenario.retired_repos`, with primary stationary-first tie-break policy `prefer_non_humanoid_stationary_first` (`standard` retained for legacy comparison), strict live-only dependencies, non-overclaiming `evidence_depth` checks, required `owner_review_status` on every `longevity_link`, optional fail-closed `virtual_cell_tool_hooks` strictly capped at `in_silico_or_synthetic_only`, and fail-closed `owner-s3-adjudication-worksheet/1` verification
- **Phase-2 catalog pin vs deferred Phase-4 curriculum updates:** The frozen Phase-2 contribution pins the current live `33`-course / `749`-lesson catalog floor (`agriculture-construction-habitats` `0.14.0` with 21 lessons; `geroscience` `0.11.0` with 27 lessons). Course content and review snapshots remain untouched in Phase 2 pending Phase 4 updates after Hub Phase 3 allocation; the emitter and tests validate live catalog floors dynamically (`>= 33` courses, `>= 749` lessons) so Phase-4 lesson additions preserve the frozen Phase-2 contribution bytes untouched
- **Upstream scenario contract & validator credit:** `habitat-resource-sandbox` (`settlement_007_contract.py` and `examples/settlement-007/scenario.json`, vendored byte-exact)
- **Vendored scenario file:** [`examples/settlement-007/scenario.json`](../examples/settlement-007/scenario.json)
  - Size: `16908` bytes
  - SHA-256: `c116fd948ed6bd31aa4b4f4145330ab20ae06b77cb656273a021050c145ab475`
- **Vendored contract/validator module:** [`tools/settlement_007_contract.py`](../tools/settlement_007_contract.py)
  - Size: `107744` bytes
  - SHA-256: `90c3245a41067833281c309ffb885be0e30c7be7a5256885f92b5f444c2f511e`
- **Emitted contribution file:** [`examples/settlement-007/operations-contribution.json`](../examples/settlement-007/operations-contribution.json)
  - Size: `14458` bytes
  - SHA-256: `5f389ceeb08bc92cdd1cb140b63b042732fcf0bea8b05a11f4eb5a02d85ba740`
  - Validated with `python3 -B tools/settlement_007_contract.py validate-contribution examples/settlement-007/operations-contribution.json --scenario examples/settlement-007/scenario.json --repo-root .` (exit 0)
- **Prior artifacts (untouched):** [`examples/settlement-001/`](../examples/settlement-001/) through [`examples/settlement-006/`](../examples/settlement-006/), [`docs/settlement-001.md`](settlement-001.md) through [`docs/settlement-006.md`](settlement-006.md), [`tools/settlement_operations_contract.py`](../tools/settlement_operations_contract.py), [`tools/settlement_004_contract.py`](../tools/settlement_004_contract.py), [`tools/settlement_004.py`](../tools/settlement_004.py), [`tools/settlement_005_contract.py`](../tools/settlement_005_contract.py), [`tools/settlement_005.py`](../tools/settlement_005.py), [`tools/settlement_006_contract.py`](../tools/settlement_006_contract.py), [`tools/settlement_006.py`](../tools/settlement_006.py), all 33 course packages, and archived review snapshots (`docs/GEROSCIENCE_REVIEW_SNAPSHOT-0.7.0.md` through `0.10.0.md`) remain completely untouched in Phase 2.
- **Development disclosure:** Authored and verified by coding agents; owner review and approval of the synthetic `settlement-007` operations and longevity contribution remain pending.

## CLI Commands

All commands use Python 3 standard library only and verify pinned contract/scenario digests, dynamic live catalog floors (`>= 33` courses, `>= 749` lessons), `geroscience` module evidence across all 12 hallmarks plus Modules 23–25, `agriculture-construction-habitats` backing readings, active-only dependencies, repo-relative `source_ref` paths, and byte-exact canonical determinism:

```sh
# Verify vendored contract/scenario pins, live catalog floors, schema/source_ref validity, and byte-exact determinism
python3 -B tools/settlement_007.py check

# Emit canonical operations-contribution/5 JSON (both subcommands are equivalent)
python3 -B tools/settlement_007.py emit-settlement-007 --out examples/settlement-007/operations-contribution.json
python3 -B tools/settlement_007.py emit --out /tmp/operations-contribution.json

# Verify an existing file matches freshly emitted canonical bytes without modifying it
python3 -B tools/settlement_007.py emit-settlement-007 --out examples/settlement-007/operations-contribution.json --check

# Validate via the vendored settlement-007 contract CLI
python3 -B tools/settlement_007_contract.py validate-contribution examples/settlement-007/operations-contribution.json --scenario examples/settlement-007/scenario.json --repo-root .
```

## Declared Capability & Weekly Operations Tasks

Active training tasks and instructor-crew capacity apply to the **8 active crewed/field/transit sites**: `deep-space-ship` (`comparative_transit_ledger` via frozen 5/5 synthetic physical ledgers in upstream `examples/settlement-004/deep-space-ship-ledgers-v2.json` with `physical_flight_ready=false` and `habitability_assessed=false`), `earth-subsurface`, `earth-surface-rural-florida`, `earth-underwater`, `mars-subsurface`, `moon-subsurface`, `orbital-station`, and `sky-island`. Only uncrewed `satellite-platform` carries no onsite training tasks or instructor-crew allocation.

### Capability (`capabilities`)

| `capability_id` | Performer | Skills | Max safety class | Readiness | Hours/week (per site) | Sites | Status | `source_ref` |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- |
| `uniStemCourseSimulators:instructor-crew` | `crew` | `teaching_training` (strictly limited) | `S3_crew_judgement_only` | `R0` | `12` | 8 active sites (incl. `deep-space-ship`) | `declared_assumption` | `tools/settlement_007.py` |

### Tasks (`tasks`)

| `task_id` | Title | Required skills | Safety class | Hours/week (per site) | Sites | Status | `source_ref` |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| `uniStemCourseSimulators:crew-stem-habitat-operations-training` | Crew STEM, habitat & operations simulator training | `teaching_training` | `S3_crew_judgement_only` | `4` | 8 active sites | `declared_assumption` | `content/courses/agriculture-construction-habitats/course.json` |
| `uniStemCourseSimulators:geroscience-curriculum-evidence-training` | Geroscience & regenerative biology evidence-appraisal training | `teaching_training` | `S3_crew_judgement_only` | `2` | 8 active sites | `declared_assumption` | `content/courses/geroscience/course.json` |
| `uniStemCourseSimulators:catalog-and-lab-validator-checks` | Course catalog & lab validator checks | `data_review_evidence` | `S0_software_only` | `2` | 8 active sites | `declared_assumption` | `tools/validate_content.py` |

Weekly `teaching_training` demand across the two `S3_crew_judgement_only` training tasks totals `6 h/wk` per active site (`4 + 2`), leaving `6 h/wk` of headroom within the `12 h/wk` `uniStemCourseSimulators:instructor-crew` allowance for cross-zone training support across all 8 active sites (including `deep-space-ship`).

## Active Dependencies (`dependencies`)

`settlement-007` enforces strict live-dependency validation against the 14 active `contributing_repos` and rejects all 6 retired `settlement-004` repositories (`open-perfusion-rig`, `organoid-oxygen-lab`, `organoid-phenotyping`, `regen-benchmark-kit`, `senescence-module-score`, `senolytic-likeness-screen`). `uniStemCourseSimulators` declares **8 active dependencies**:

| `on_repo` | Active zone | Link-only curriculum / operations context |
| --- | --- | --- |
| `artificial-womb-models` | `neonatal-support-research` | Link-only perfusion/neonatal-support educational reference cited from `geroscience` `0.11.0` |
| `base-editing-evidence` | `gene-editing-evidence` | Link-only plant base-editing evidence-appraisal context aligned with `agriculture-construction-habitats` `0.14.0` |
| `bioprinting-workbench` | `bio-lab` | Link-only biofabrication, biomaterials, and tissue-engineering educational reference context |
| `geroscience-compound-atlas` | `medical-research` | Link-only compound evidence-depth curation, primary-source citation appraisal, and S3 adjudication context aligned with `geroscience` `0.11.0` `E0`–`E4`, assay-denominator, and falsification coursework |
| `habitat-resource-sandbox` | `life-support` | CourseLab workstation power, upstream `settlement-007` scenario contract/allocator (`operations-contribution/5`, `prefer_non_humanoid_stationary_first` / `standard`, optional `virtual_cell_tool_hooks`), and habitat/bus/deep-space reference parameters |
| `open-construction-equipment` | `fabrication-yard` | Link-only `R0`–`R5` fabrication-readiness and construction safety-gate context (`agriculture-construction-habitats` `0.14.0`, `materials-engineering-fabrication` `0.2.0`) |
| `regen-workbench` | `medical-research` | Link-only regenerative-biology reference desk aligned with `geroscience` `0.11.0` appraisal and virtual-cell falsification modules |
| `rural-florida-agriculture` | `farm` | Terrestrial field-site (`earth-surface-rural-florida`) farm operations and storm-resilience sizing reference scenarios for `agriculture-construction-habitats` `0.14.0` |

## Longevity Hallmarks Audit (`geroscience` `0.11.0`)

`uniStemCourseSimulators:geroscience-hallmarks-curriculum` (`approach: "education_training"`, `evidence_level: "literature_evidence_only"`, `evidence_depth: "curriculum_only"`, `owner_review_status: "not_applicable_synthetic_or_curriculum"`, `source_ref: "content/courses/geroscience/course.json"`) covers all **12 of 12** López-Otín et al. (2023) hallmarks of aging backed by authored modules and readings in `content/courses/geroscience/course.json` (`0.11.0`, 27 lessons), including the conceptual dysbiosis subsection in `geroscience-module-22` (`geroscience-22`), the cross-hallmark `E0`–`E4` evidence-depth portfolio auditing lesson in `geroscience-module-23` (`geroscience-23`), primary-source citation remediation, negative-control specificity, and assay-denominator auditing in `geroscience-module-24` (`geroscience-24`), and human S3 full-text adjudication governance, virtual-cell hypothesis generation vs wet-lab validation capped at `in_silico_or_synthetic_only`, and thin-hallmark falsification criteria in `geroscience-module-25` (`geroscience-25`). Tagging `evidence_depth: "curriculum_only"` with `owner_review_status: "not_applicable_synthetic_or_curriculum"` keeps educational appraisal strictly quarantined from non-educational research, optional `virtual_cell_tool_hooks` (omitted here because `uniStemCourseSimulators` hosts no virtual-cell model adapters), experimental evidence, and empirical `owner-s3-adjudication-worksheet/1` sign-offs.

| Hallmark (`scenario.hallmarks`) | Claimed in `settlement-007`? | `evidence_depth` | `owner_review_status` | Backing module(s) & reading(s) in `content/courses/geroscience/` (`0.11.0`) |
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
| Primary-source remediation & assay denominators (all 12) | Yes (`0.10.0+`) | `curriculum_only` | `not_applicable_synthetic_or_curriculum` | `geroscience-module-24` (`modules/16-primary-source-remediation-and-assay-denominators.md`) |
| Human S3 adjudication, virtual-cell boundaries & thin-hallmark falsification (all 12) | Yes (`0.11.0`) | `curriculum_only` | `not_applicable_synthetic_or_curriculum` | `geroscience-module-25` (`modules/17-s3-adjudication-virtual-cells-and-thin-hallmark-falsification.md`) |

All geroscience materials are educational evidence appraisal and synthetic-data quantitative checks citing link-only primary literature (`López-Otín et al., 2023`, *Cell* 186(2):243–278, `doi:10.1016/j.cell.2022.11.001`; `Saul et al., 2022`, *Nature Communications* 13:4827, `doi:10.1038/s41467-022-32552-1`; `Fridman & Tainsky, 2008`, `doi:10.1038/onc.2008.213`; `Gutierrez-Rodrigues et al., 2014`, `doi:10.1371/journal.pone.0113747`; `Klionsky et al., 2021`, `doi:10.1080/15548627.2020.1797280`; `Horvath, 2013`; `Higgins-Chen et al., 2022`; `Abad et al., 2013`); no clinical, wet-lab protocol, therapeutic, or human-aging intervention claims are made.

## Phase 4 Curriculum Integration (Post-Hub Allocation)

After Hub Phase 3 allocation, Phase 4.4 integrates the frozen `settlement-007` hub CSVs into two course packages (advancing the live catalog from `33` courses / `749` lessons to `33` courses / `751` lessons) while leaving frozen Phase-2 `examples/settlement-007/operations-contribution.json` (`14458` bytes, SHA-256 `5f389ceeb08bc92cdd1cb140b63b042732fcf0bea8b05a11f4eb5a02d85ba740`) byte-untouched:

- **`agriculture-construction-habitats` `0.14.0` → `0.15.0` (Block 16 / Week 18, Lesson 22 — `agriculture-construction-habitats-22`):** [*Post-Sabatier >50% O₂ closure (PPA/Bosch `r_O2 = 1/(2 − α)`) & transient multi-day Lunar/Mars/Florida outage storage*](../content/courses/agriculture-construction-habitats/modules/17-post-sabatier-o2-closure-and-transient-outage-storage.md) and lab worksheet [`labs/settlement-007-o2-pyrolysis-and-transient-storage.md`](../content/courses/agriculture-construction-habitats/labs/settlement-007-o2-pyrolysis-and-transient-storage.md), vendoring:
  - [`labs/settlement-007-site-summary.csv`](../content/courses/agriculture-construction-habitats/labs/settlement-007-site-summary.csv) (`2203` bytes, SHA-256 `1b05b34a101a60f4ce982014cd9f19d3675774213e8256dca9b7b25a39923a34`)
  - [`labs/settlement-007-closure-trade-summary.csv`](../content/courses/agriculture-construction-habitats/labs/settlement-007-closure-trade-summary.csv) (`27446` bytes, SHA-256 `9eca507dd842c6e962c3259d0a153405a64abfdd5d2b5812f3f8de199257efac`)
  - [`labs/settlement-007-energy-thermal-overlay.csv`](../content/courses/agriculture-construction-habitats/labs/settlement-007-energy-thermal-overlay.csv) (`7085` bytes, SHA-256 `678f5dede32d74d11b3657ab1a2d6b23b3c1a293dd4cb9f2c118bfefeaa8ade3`)
- **`geroscience` `0.11.0` → `0.12.0` (Week 14, Lesson 26 — `geroscience-26`):** [*Virtual-cell foundation-model tool adapters, spatial reconstruction vs dissociated scRNA-seq & post-hoc OOD recalibration/abstention limits*](../content/courses/geroscience/modules/18-virtual-cell-adapters-spatial-and-ood-recalibration.md) and lab worksheet [`labs/06-settlement-007-virtual-cells-and-ood-recalibration.md`](../content/courses/geroscience/labs/06-settlement-007-virtual-cells-and-ood-recalibration.md), vendoring:
  - [`labs/settlement-007-virtual-cell-adapter-readiness.csv`](../content/courses/geroscience/labs/settlement-007-virtual-cell-adapter-readiness.csv) (`23778` bytes, SHA-256 `605e65825de56c6bb4addf41485259c586b21506045d67b1b9cf2b53d1494fa7`)
  - [`labs/settlement-007-longevity-coverage.csv`](../content/courses/geroscience/labs/settlement-007-longevity-coverage.csv) (`13079` bytes, SHA-256 `7df1952b27ee1e6623a5ac17c5002b920808d7d28c0dd65e2ad851b358a15e9a`)
  - Archives the `0.11.0` review snapshot verbatim at [`docs/GEROSCIENCE_REVIEW_SNAPSHOT-0.11.0.md`](GEROSCIENCE_REVIEW_SNAPSHOT-0.11.0.md) (SHA-256 `d3b27adddb3fefdc2ff8489458f48c86b6a014ec3381a249f731dacb01548d60`) alongside preserved [`docs/GEROSCIENCE_REVIEW_SNAPSHOT-0.10.0.md`](GEROSCIENCE_REVIEW_SNAPSHOT-0.10.0.md), [`docs/GEROSCIENCE_REVIEW_SNAPSHOT-0.9.0.md`](GEROSCIENCE_REVIEW_SNAPSHOT-0.9.0.md), [`docs/GEROSCIENCE_REVIEW_SNAPSHOT-0.8.0.md`](GEROSCIENCE_REVIEW_SNAPSHOT-0.8.0.md) and [`docs/GEROSCIENCE_REVIEW_SNAPSHOT-0.7.0.md`](GEROSCIENCE_REVIEW_SNAPSHOT-0.7.0.md).
