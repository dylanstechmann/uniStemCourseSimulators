# Virtual lab 2: auditing a synthetic hallmarks-of-aging portfolio coverage ledger

**Activity type:** synthetic-data portfolio audit with public, ungraded formative checks
**Course package:** Geroscience & Regenerative Biology (partial version 0.8.0; unreviewed and formative-only).
**Data status:** [settlement-003-longevity-coverage.csv](settlement-003-longevity-coverage.csv) (`6740` bytes, SHA-256 `9fe88d28799b6beafa4523c1cc2beb9bda4c499903cb1129718a43ec384fce0e`) is a vendored, AI-assisted synthetic portfolio matrix from `settlement-003` (`examples/settlement-003/scenario.json`, SHA-256 `c5ec0463af9f6ed752ff8cb39713ca837bd8c80b98f7d0114fa46f3c4c8219c6`; hub allocation commit `00508c63`). Every entry is `literature_evidence_only`, `in_silico_model` or `synthetic_fixture`; nothing here is a wet-lab protocol, clinical trial or evidence about human aging.
**Taxonomy reference (link-only):** López-Otín et al. (2023), *Hallmarks of aging: An expanding universe*, *Cell* 186(2):243–278 (`doi:10.1016/j.cell.2022.11.001`; [PubMed 36599349](https://pubmed.ncbi.nlm.nih.gov/36599349/)).

## What this lab checks

The [hallmarks portfolio mapping lesson](../modules/14-mapping-a-research-portfolio-onto-the-hallmarks-of-aging.md) audits how a 15-repository synthetic portfolio maps onto all 12 hallmarks of aging in López-Otín et al. (2023). This worksheet guides an independent row-by-row verification of coverage counts, education-only versus research coverage, evidence-level boundaries, per-hallmark automated/crew shares, non-disjoint multi-hallmark hour overlaps and the uncovered `dysbiosis` gap.

## Replay steps

1. Work from a preserved copy of `settlement-003-longevity-coverage.csv` and verify its exact byte length (`6740` bytes) and SHA-256 digest (`9fe88d28799b6beafa4523c1cc2beb9bda4c499903cb1129718a43ec384fce0e`).
2. Confirm there are exactly **12** hallmark rows matching López-Otín et al. (2023). Count rows by `(covered, research_covered)`:
   - `(true, true)`: **7** research-covered hallmarks (`genomic_instability`, `epigenetic_alterations`, `deregulated_nutrient_sensing`, `mitochondrial_dysfunction`, `cellular_senescence`, `stem_cell_exhaustion`, `altered_intercellular_communication`).
   - `(true, false)`: **4** education-only hallmarks (`telomere_attrition`, `loss_of_proteostasis`, `disabled_macroautophagy`, `chronic_inflammation`), each listing `repos = uniStemCourseSimulators` and `non_educational_repo_count = 0`.
   - `(false, false)`: **1** completely uncovered hallmark (`dysbiosis`, `0` repos, `0` links, `0` tasks, `0` hours).
3. On every row, verify exact decimal closure: `lab_hours_per_week == automated_hours_per_week + crew_hours_per_week + unallocated_hours_per_week` with `unallocated_hours_per_week == 0`, and check `repo_count == len(repos)` and `non_educational_repo_count == len(non_educational_repos)` (with empty string counting as `0`).
4. Compute automated and crew percentages for key research-covered hallmarks: `mitochondrial_dysfunction` (`39 / 103 = 37.86%` automated), `genomic_instability` (`35 / 73.5 = 47.62%` automated), `stem_cell_exhaustion` (`163.6875 / 193.6875 = 84.51%` crew) and `cellular_senescence` (`117.6875 / 138.6875 = 84.86%` crew).
5. Check non-disjointness: sum `lab_hours_per_week` across all 12 rows (`708.795` h/wk) and identify the multi-hallmark tasks (`uniStemCourseSimulators:geroscience-curriculum-evidence-training` across 11 hallmarks, `regen-workbench`'s two desk tasks across 5 hallmarks, and `organoid-phenotyping`'s five tasks across 2 hallmarks) that create `369.6875` h/wk of overlap above the `339.1075` unique longevity-tagged weekly hours.
6. Inspect `evidence_levels` across all 12 rows: confirm only `literature_evidence_only`, `in_silico_model` and `synthetic_fixture` appear (no clinical, animal-trial or wet-lab-validated tier).

## Self-check summary

| Portfolio slice | Hallmarks | Count | Notes |
| --- | --- | ---: | --- |
| Covered overall (`covered = true`) | All except `dysbiosis` | 11 | Includes `education_training`-only rows |
| Research-covered (`research_covered = true`) | `genomic_instability`, `epigenetic_alterations`, `deregulated_nutrient_sensing`, `mitochondrial_dysfunction`, `cellular_senescence`, `stem_cell_exhaustion`, `altered_intercellular_communication` | 7 | Non-educational `repos >= 1` (`in_silico_model`, `synthetic_fixture`, `literature_evidence_only`) |
| Education-only (`covered = true`, `research_covered = false`) | `telomere_attrition`, `loss_of_proteostasis`, `disabled_macroautophagy`, `chronic_inflammation` | 4 | `uniStemCourseSimulators` only (`14` crew h/wk each) |
| Completely uncovered (`covered = false`) | `dysbiosis` | 1 | `0` links, `0` tasks, `0` h/wk in frozen Phase-2 baseline |

## Common mistakes

- Reporting `11/12` coverage as if all 11 hallmarks had non-educational research or modeling coverage instead of distinguishing `7/12` research-covered from `4/12` education-only and `1/12` uncovered (`dysbiosis`).
- Adding the 12 `lab_hours_per_week` entries (`708.795` h/wk) as disjoint weekly hours rather than recognizing multi-hallmark task reuse (`339.1075` unique h/wk).
- Treating `in_silico_model` or `synthetic_fixture` rows as experimental or therapeutic evidence.
- Assuming that adding Lesson 22's educational subsection on dysbiosis alters the frozen Phase-2 `examples/settlement-003/operations-contribution.json` baseline.

## Limits and provenance

This worksheet verifies synthetic portfolio-coverage arithmetic across 12 hallmark rows and 15 hobby/learning repositories. Rows share underlying multi-hallmark tasks and are not independent replicates. Frozen Phase-2 `examples/settlement-003/operations-contribution.json` remains untouched (`11/12` hallmarks, `dysbiosis` omitted); the course remains partial, unreviewed and formative-only, with no clinical or therapeutic claims. Original lab text: CC BY 4.0.
