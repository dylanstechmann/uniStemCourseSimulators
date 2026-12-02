# Settlement-005 Operations & Longevity Contribution (`training-center`)

> **AI-assisted personal hobby and learning prototype.** All task hours, instructor-crew
> capacities, site allocations, and educational hallmark links in this document and its JSON
> artifacts are synthetic and illustrative (`R0` declared assumptions /
> `literature_evidence_only` / `curriculum_only` /
> `owner_review_status = not_applicable_synthetic_or_curriculum`). Every course package in
> `uniStemCourseSimulators` remains **partial, unreviewed, and formative-only**
> (`workload.estimated_total_hours = null` in all 33 manifests; 745 lessons at Phase-2 pin);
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
- **Contract schema:** `operations-contribution/3` against `settlement-operations-scenario/3` (`settlement-005`)
- **Horizon:** `week` (weekly synthetic operations hours across 9 declared sites, 14 active contributing repositories across 10 zones, and 6 pruned `settlement-004` repositories pinned read-only in `scenario.retired_repos`, enforcing strict live-only dependencies, non-overclaiming `evidence_depth` checks, and required `owner_review_status` on every `longevity_link`)
- **Phase-2 catalog pin:** `33` partial course packages / `745` lessons (`agriculture-construction-habitats` `0.12.0` with 19 lessons; `geroscience` `0.9.0` with 25 lessons); emitter and tests validate live catalog floors dynamically (`>= 33` courses, `>= 745` lessons) so Phase-4 lesson additions preserve the frozen Phase-2 contribution bytes.
- **Upstream scenario contract & validator credit:** `habitat-resource-sandbox` (`settlement_005_contract.py` and `examples/settlement-005/scenario.json`, vendored byte-exact)
- **Vendored scenario file:** [`examples/settlement-005/scenario.json`](../examples/settlement-005/scenario.json)
  - Size: `15581` bytes
  - SHA-256: `0be359efe13d7fd471f9e825d8a384507638dda0080895e984ff94ad61611217`
- **Vendored contract/validator module:** [`tools/settlement_005_contract.py`](../tools/settlement_005_contract.py)
  - Size: `66976` bytes
  - SHA-256: `e7835fac2ac0c7d4af753f0c92c229546ca0ee2c5e6a015a1b4ac8db3dfd5607`
- **Emitted contribution file:** [`examples/settlement-005/operations-contribution.json`](../examples/settlement-005/operations-contribution.json)
  - Size: `12562` bytes
  - SHA-256: `f5844d019219c004a1c415730a5aae2612784c18655136823074d26c43857fde`
  - Validated with `python3 -B tools/settlement_005_contract.py validate-contribution examples/settlement-005/operations-contribution.json --scenario examples/settlement-005/scenario.json --repo-root .` (exit 0)
- **Prior artifacts (untouched):** [`examples/settlement-001/`](../examples/settlement-001/) ([`docs/settlement-001.md`](settlement-001.md)), [`examples/settlement-002/`](../examples/settlement-002/) ([`docs/settlement-002.md`](settlement-002.md)), [`examples/settlement-003/`](../examples/settlement-003/) ([`docs/settlement-003.md`](settlement-003.md)), and [`examples/settlement-004/`](../examples/settlement-004/) ([`docs/settlement-004.md`](settlement-004.md)), along with [`tools/settlement_operations_contract.py`](../tools/settlement_operations_contract.py), [`tools/settlement_004_contract.py`](../tools/settlement_004_contract.py), [`tools/settlement_004.py`](../tools/settlement_004.py), `materials-engineering-fabrication` `0.2.0`, and [`docs/GEROSCIENCE_REVIEW_SNAPSHOT-0.8.0.md`](GEROSCIENCE_REVIEW_SNAPSHOT-0.8.0.md), remain frozen and untouched.
- **Development disclosure:** Authored and verified by coding agents; owner review and approval of the synthetic `settlement-005` operations and longevity contribution remain pending. Phase 2 emits only the contribution artifact (`content/` stays completely untouched); Phase 4 course package updates (`agriculture-construction-habitats` `0.12.0 → 0.13.0` and `geroscience` `0.9.0 → 0.10.0`) are deferred until after hub allocation.

## CLI Commands

All commands use Python 3 standard library only and verify pinned contract/scenario digests, dynamic live catalog floors (`>= 33` courses, `>= 745` lessons), `geroscience` module evidence across all 12 hallmarks plus Module 23, active-only dependencies, repo-relative `source_ref` paths, and byte-exact canonical determinism:

```sh
# Verify vendored contract/scenario pins, live catalog floors, schema/source_ref validity, and byte-exact determinism
python3 -B tools/settlement_005.py check

# Emit canonical operations-contribution/3 JSON (both subcommands are equivalent)
python3 -B tools/settlement_005.py emit-settlement-005 --out examples/settlement-005/operations-contribution.json
python3 -B tools/settlement_005.py emit --out /tmp/operations-contribution.json

# Verify an existing file matches freshly emitted canonical bytes without modifying it
python3 -B tools/settlement_005.py emit-settlement-005 --out examples/settlement-005/operations-contribution.json --check

# Validate via the vendored settlement-005 contract CLI
python3 -B tools/settlement_005_contract.py validate-contribution examples/settlement-005/operations-contribution.json --scenario examples/settlement-005/scenario.json --repo-root .
```

## Declared Capability & Weekly Operations Tasks

Active training tasks and instructor-crew capacity apply to the **8 active crewed/field/transit sites**: `deep-space-ship` (`comparative_transit_ledger` via frozen 5/5 synthetic physical ledgers in upstream `examples/settlement-004/deep-space-ship-ledgers-v2.json` with `physical_flight_ready=false` and `habitability_assessed=false`), `earth-subsurface`, `earth-surface-rural-florida`, `earth-underwater`, `mars-subsurface`, `moon-subsurface`, `orbital-station`, and `sky-island`. Only uncrewed `satellite-platform` carries no onsite training tasks or instructor-crew allocation.

### Capability (`capabilities`)

| `capability_id` | Performer | Skills | Max safety class | Readiness | Hours/week (per site) | Sites | Status | `source_ref` |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- |
| `uniStemCourseSimulators:instructor-crew` | `crew` | `teaching_training` (strictly limited) | `S3_crew_judgement_only` | `R0` | `12` | 8 active sites (incl. `deep-space-ship`) | `declared_assumption` | `tools/settlement_005.py` |

### Tasks (`tasks`)

| `task_id` | Title | Required skills | Safety class | Hours/week (per site) | Sites | Status | `source_ref` |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| `uniStemCourseSimulators:crew-stem-habitat-operations-training` | Crew STEM, habitat & operations simulator training | `teaching_training` | `S3_crew_judgement_only` | `4` | 8 active sites | `declared_assumption` | `content/courses/agriculture-construction-habitats/course.json` |
| `uniStemCourseSimulators:geroscience-curriculum-evidence-training` | Geroscience & regenerative biology evidence-appraisal training | `teaching_training` | `S3_crew_judgement_only` | `2` | 8 active sites | `declared_assumption` | `content/courses/geroscience/course.json` |
| `uniStemCourseSimulators:catalog-and-lab-validator-checks` | Course catalog & lab validator checks | `data_review_evidence` | `S0_software_only` | `2` | 8 active sites | `declared_assumption` | `tools/validate_content.py` |

Weekly `teaching_training` demand across the two `S3_crew_judgement_only` training tasks totals `6 h/wk` per active site (`4 + 2`), leaving `6 h/wk` of headroom within the `12 h/wk` `uniStemCourseSimulators:instructor-crew` allowance for cross-zone training support across all 8 active sites (including `deep-space-ship`).

## Active Dependencies (`dependencies`)

`settlement-005` enforces strict live-dependency validation against the 14 active `contributing_repos` and rejects all 6 retired `settlement-004` repositories (`open-perfusion-rig`, `organoid-oxygen-lab`, `organoid-phenotyping`, `regen-benchmark-kit`, `senescence-module-score`, `senolytic-likeness-screen`). `uniStemCourseSimulators` declares **8 active dependencies** (5 retained from `settlement-004` plus 3 active research-reference links):

| `on_repo` | Active zone | Link-only curriculum / operations context |
| --- | --- | --- |
| `artificial-womb-models` | `neonatal-support-research` | Link-only perfusion/neonatal-support educational reference cited from `geroscience` `0.9.0` |
| `base-editing-evidence` | `gene-editing-evidence` | Link-only plant base-editing evidence-appraisal context aligned with `agriculture-construction-habitats` `0.12.0` |
| `bioprinting-workbench` | `bio-lab` | Link-only biofabrication, biomaterials, and tissue-engineering educational reference context |
| `geroscience-compound-atlas` | `medical-research` | Link-only compound evidence-depth curation and title-screen appraisal context aligned with `geroscience` `0.9.0` `E0`–`E4` auditing |
| `habitat-resource-sandbox` | `life-support` | CourseLab workstation power, upstream `settlement-005` scenario contract/allocator, and habitat/deep-space reference parameters |
| `open-construction-equipment` | `fabrication-yard` | Link-only `R0`–`R5` fabrication-readiness and construction safety-gate context (`agriculture-construction-habitats` `0.12.0`, `materials-engineering-fabrication` `0.2.0`) |
| `regen-workbench` | `medical-research` | Link-only regenerative-biology reference desk aligned with `geroscience` `0.9.0` appraisal modules |
| `rural-florida-agriculture` | `farm` | Terrestrial field-site (`earth-surface-rural-florida`) farm operations reference scenarios for `agriculture-construction-habitats` `0.12.0` |

## Longevity Hallmarks Audit (`geroscience` `0.9.0`)

`uniStemCourseSimulators:geroscience-hallmarks-curriculum` (`approach: "education_training"`, `evidence_level: "literature_evidence_only"`, `evidence_depth: "curriculum_only"`, `owner_review_status: "not_applicable_synthetic_or_curriculum"`, `source_ref: "content/courses/geroscience/course.json"`) covers all **12 of 12** López-Otín et al. (2023) hallmarks of aging backed by authored modules and readings in `content/courses/geroscience/course.json` (`0.9.0`, 25 lessons), including both the conceptual dysbiosis subsection in `geroscience-module-22` (`geroscience-22`) and the cross-hallmark `E0`–`E4` evidence-depth portfolio auditing lesson in `geroscience-module-23` (`geroscience-23`). Tagging `evidence_depth: "curriculum_only"` with `owner_review_status: "not_applicable_synthetic_or_curriculum"` keeps educational appraisal strictly quarantined from non-educational research or experimental evidence.

| Hallmark (`scenario.hallmarks`) | Claimed in `settlement-005`? | `evidence_depth` | `owner_review_status` | Backing module(s) & reading(s) in `content/courses/geroscience/` (`0.9.0`) |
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
| Cross-hallmark `E0`–`E4` audit (all 12) | Yes (added in `0.9.0`) | `curriculum_only` | `not_applicable_synthetic_or_curriculum` | `geroscience-module-23` (`modules/15-evidence-depth-across-all-12-hallmarks.md`) |

All geroscience materials are educational evidence appraisal and synthetic-data quantitative checks citing link-only primary literature (`López-Otín et al., 2023`, *Cell* 186(2):243–278, `doi:10.1016/j.cell.2022.11.001`; `Saul et al., 2022`, *Nature Communications* 13:4827, `doi:10.1038/s41467-022-32552-1`, and linked studies); no clinical, wet-lab protocol, therapeutic, or human-aging intervention claims are made.

## Phase 4.5 Course Lessons & Vendored Allocation / Overlay Tables

Phase 4.5 adds two original STEM lessons backed by the frozen Phase 3 `settlement-005` CSVs (copied byte-exact from `habitat-resource-sandbox` commit `77cce813e8e77cc1556fadc1c169bbdbab8464cf`) while leaving frozen Phase-2 `examples/settlement-005/operations-contribution.json` (`12562` bytes, SHA-256 `f5844d019219c004a1c415730a5aae2612784c18655136823074d26c43857fde`) byte-untouched:

- **`agriculture-construction-habitats` `0.12.0` → `0.13.0` (Block 14 / Week 16, Lesson 20 — `agriculture-construction-habitats-20`):** [*Portfolio consolidation (20 → 14 repos), targeted 3-site fleet relief, unified workshop spares & compound microgrid stress*](../content/courses/agriculture-construction-habitats/modules/15-portfolio-consolidation-targeted-relief-and-microgrid-stress.md) and lab worksheet [`labs/settlement-005-consolidation-and-targeted-relief.md`](../content/courses/agriculture-construction-habitats/labs/settlement-005-consolidation-and-targeted-relief.md), vendoring:
  - [`labs/settlement-005-site-summary.csv`](../content/courses/agriculture-construction-habitats/labs/settlement-005-site-summary.csv) (`1841` bytes, SHA-256 `e81a89b9531c046f522dccbdb310d5dde5e80d1d0f9692a23ff97f3fc81e0c98`)
  - [`labs/settlement-005-counterfactual-cap-inc.csv`](../content/courses/agriculture-construction-habitats/labs/settlement-005-counterfactual-cap-inc.csv) (`9175` bytes, SHA-256 `2bdaa2ff855fbb68b980bcdedbb961bbfa1a27d60372391f6ccf218fec711ba4`)
  - [`labs/settlement-005-energy-thermal-overlay.csv`](../content/courses/agriculture-construction-habitats/labs/settlement-005-energy-thermal-overlay.csv) (`4311` bytes, SHA-256 `ddea3d440b0652ba734f93030590a1f3311d415f5f1f3940abb4d1ea7c190df3`)
- **`geroscience` `0.9.0` → `0.10.0` (Week 14, Lesson 24 — `geroscience-24`):** [*Primary-source citation remediation, negative-control specificity & assay-denominator audits across 12 aging hallmarks*](../content/courses/geroscience/modules/16-primary-source-remediation-and-assay-denominators.md) and lab worksheet [`labs/04-settlement-005-longevity-coverage.md`](../content/courses/geroscience/labs/04-settlement-005-longevity-coverage.md), vendoring:
  - [`labs/settlement-005-longevity-coverage.csv`](../content/courses/geroscience/labs/settlement-005-longevity-coverage.csv) (`12990` bytes, SHA-256 `1f3e23633b55df264e8c5c1dd777913d514c9b32d3394ad0c54a3a315c875bd6`)
  - Registers Fridman & Tainsky (2008, *Oncogene* 27:5975–5987, `doi:10.1038/onc.2008.213`), Gutierrez-Rodrigues et al. (2014, *PLoS One* 9(11):e113747, `doi:10.1371/journal.pone.0113747`, PMID `25409313`), and Klionsky et al. (2021, *Autophagy* 17(1):1–382, `doi:10.1080/15548627.2020.1797280`, PMID `33634751`) strictly link-only alongside Saul et al. (2022) and López-Otín et al. (2023). Previous `0.9.0` review snapshot is archived at [`docs/GEROSCIENCE_REVIEW_SNAPSHOT-0.9.0.md`](GEROSCIENCE_REVIEW_SNAPSHOT-0.9.0.md) alongside preserved [`docs/GEROSCIENCE_REVIEW_SNAPSHOT-0.8.0.md`](GEROSCIENCE_REVIEW_SNAPSHOT-0.8.0.md).
