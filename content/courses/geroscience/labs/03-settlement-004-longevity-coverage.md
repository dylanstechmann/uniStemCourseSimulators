# Virtual lab 3: auditing 12-hallmark evidence depth (`E0`–`E4`) and thin-evidence flags

**Activity type:** synthetic-data portfolio evidence-depth audit with public, ungraded formative checks
**Course package:** Geroscience & Regenerative Biology (partial version 0.9.0; unreviewed and formative-only).
**Data status:** [settlement-004-longevity-coverage.csv](settlement-004-longevity-coverage.csv) (`13876` bytes, SHA-256 `50fe6c5a7379c5803c39717cc62bdc82ba320baa7fa91c711a2320b43b892a86`) is a vendored, AI-assisted synthetic portfolio matrix from `settlement-004` (`examples/settlement-004/scenario.json`, SHA-256 `a6294aebab8d506ac3039c3cfb3256060952581cf8ce54d9908264246b12846b`; hub allocation commit `6bc04917`). Every entry is `literature_evidence_only`, `in_silico_model` or `synthetic_fixture` with **`0/12` `E4_human_or_lifespan`** claims; counterfactual bio-lab automation (`40.85% → 72.80%`) stays **`R0` / simulation-only** (`physical_operation_authorized=false`, `sterile_fluid_path=false`, `BG-001..015 UNRESOLVED`). Nothing here is a wet-lab protocol, clinical trial or evidence about human aging.
**Primary references (link-only):** López-Otín et al. (2023), *Hallmarks of aging: An expanding universe*, *Cell* 186(2):243–278 (`doi:10.1016/j.cell.2022.11.001`; [PubMed 36599349](https://pubmed.ncbi.nlm.nih.gov/36599349/)); Saul et al. (2022), *A new gene set identifies senescent cells and predicts senescence-associated pathways across tissues*, *Nature Communications* 13:4827 (`doi:10.1038/s41467-022-32552-1`; [DOI link](https://doi.org/10.1038/s41467-022-32552-1)).

## What this lab checks

The [12-hallmark evidence-depth lesson](../modules/15-evidence-depth-across-all-12-hallmarks.md) audits how expanding a synthetic portfolio to 20 repositories achieves `12/12` `research_covered = true` while still leaving **`7/12` thin-evidence hallmarks** and **`0/12` `E4_human_or_lifespan`** claims. This worksheet walks through every column of `settlement-004-longevity-coverage.csv` to verify evidence-depth counts, `thin_evidence_flag` logic, domain caveats (compound title-screen downgrades, SenMayo `GSE268487`, descriptor triage, mini-organ evidence maps), non-disjoint weekly hours and counterfactual `R0` boundaries.

## Replay steps

1. Work from a preserved copy of `settlement-004-longevity-coverage.csv` and verify its exact byte length (`13876` bytes) and SHA-256 digest (`50fe6c5a7379c5803c39717cc62bdc82ba320baa7fa91c711a2320b43b892a86`). Also verify that frozen Phase-2 `examples/settlement-004/operations-contribution.json` (`10116` bytes, SHA-256 `2fb21dc796a04ffe78b50da8c63ca770abf2381afa55572b5640c5d85217050a`) remains untouched.
2. Confirm all **12** López-Otín et al. (2023) hallmarks appear with `covered = true` and `research_covered = true`, and check exact link-count closure on every row:
   - `link_count == non_educational_link_count + depth_count_curriculum_only` (with `depth_count_curriculum_only == 1` on all 12 rows).
   - `non_educational_link_count == depth_count_E4_human_or_lifespan + depth_count_E3_in_vivo_model + depth_count_E2_target_engagement + depth_count_E1_in_vitro_or_correlative + depth_count_E0_hypothesis_or_slogan + depth_count_in_silico_or_synthetic_only`.
   - `depth_count_E4_human_or_lifespan == 0` across all 12 rows (`0/12` hallmarks claim `E4`).
3. Recompute `thin_evidence_flag` independently from the rubric (`highest_research_evidence_depth` in `{E0_hypothesis_or_slogan, E1_in_vitro_or_correlative, in_silico_or_synthetic_only}` OR `non_educational_link_count <= 2`):
   - **Thin (`7/12`):** `telomere_attrition` (`E0`, `1` non-ed link, `0/2` title-screened), `loss_of_proteostasis` (`E0`, `1` non-ed link, `0/2` title-screened), `epigenetic_alterations` (`E1`, `2` non-ed links), `disabled_macroautophagy` (`E3`, `1` non-ed link), `deregulated_nutrient_sensing` (`E3`, `2` non-ed links), `chronic_inflammation` (`E3`, `2` non-ed links), and single-edge `dysbiosis` (`E3`, `1` non-ed link).
   - **Non-thin (`5/12`):** `genomic_instability` (`E3`, `3` non-ed links), `mitochondrial_dysfunction` (`E3`, `6` non-ed links), `cellular_senescence` (`E3`, `6` non-ed links), `stem_cell_exhaustion` (`E3`, `6` non-ed links), and `altered_intercellular_communication` (`E2`, `5` non-ed links).
4. Inspect domain-specific depth ceilings across links:
   - Verify `senescence-module-score` (`E1_in_vitro_or_correlative`, citing Saul et al., 2022 `doi:10.1038/s41467-022-32552-1`) and note its `GSE268487` quiescent-fibroblast ranking caveat (`AUROC 0.000`, mean difference `−0.4125`).
   - Verify `senolytic-likeness-screen` contributes `in_silico_or_synthetic_only` descriptor triage (not biological efficacy) alongside `organoid-phenotyping`, `organoid-oxygen-lab`, `bioprinting-workbench`, `artificial-womb-models` and `open-perfusion-rig` (`12` `in_silico_or_synthetic_only` link occurrences across 4 hallmarks).
   - Verify `anagen` maps mini-organ regeneration (`E3_in_vivo_model` on `stem_cell_exhaustion`) and niche signaling (`E2_target_engagement` on `altered_intercellular_communication`) strictly as evidence maps.
5. Reconcile weekly hours: check `lab_hours_per_week == automated_hours_per_week + crew_hours_per_week + unallocated_hours_per_week` (`unallocated == 0`) on all 12 rows, sum `lab_hours_per_week` (`1245.115` h/wk = `493.24` auto + `751.875` crew), and subtract deduplicated unique longevity workload (`453.4275` h/wk) to confirm **`791.6875` h/wk** of multi-hallmark overlap.
6. Check the counterfactual bio-lab automation comparison (`R0` simulation-only): `40.85%` (`185.24 / 453.4275`) baseline → `63.83%` (`289.440003`) same-fleet → `72.80%` (`330.115`, `+144.875` automated h/wk) with fleet relief, leaving `123.3125` crew h/wk (`118.5` irreducible longevity `S3` + `4.8125` `<= S2` overflow on `orbital-station`).

## Self-check summary

| Audit tier | Hallmarks | Count | Notes |
| --- | --- | ---: | --- |
| `E4_human_or_lifespan` claimed | none | 0 | Zero human longevity or verified lifespan claims |
| `E3_in_vivo_model`, non-thin (`>= 3` non-ed links) | `genomic_instability`, `mitochondrial_dysfunction`, `cellular_senescence`, `stem_cell_exhaustion` | 4 | Multi-link portfolios (3–6 non-ed links; still includes `in_silico` links) |
| `E2_target_engagement`, non-thin (`>= 3` non-ed links) | `altered_intercellular_communication` | 1 | `5` non-ed links (`anagen` `E2`, compound atlas `E0`, 3 `in_silico`) |
| `E3_in_vivo_model`, thin (`<= 2` non-ed links) | `disabled_macroautophagy`, `deregulated_nutrient_sensing`, `chronic_inflammation`, `dysbiosis` | 4 | Includes single-edge `dysbiosis` (`1` non-ed link) |
| Sub-`E2`, thin (`E1` or `E0` AND `<= 2` non-ed links) | `epigenetic_alterations` (`E1`), `telomere_attrition` (`E0`), `loss_of_proteostasis` (`E0`) | 3 | `telomere_attrition` and `loss_of_proteostasis` have `0/2` title-screened citations |

## Common mistakes

- Assuming `12/12` `research_covered = true` eliminates thin evidence (`7/12` remain `thin_evidence_flag = true`).
- Counting `curriculum_only` links toward `highest_research_evidence_depth` or `non_educational_link_count`.
- Treating SenMayo (`Saul et al., 2022`) control-bin scores as validated senescence or age diagnostics despite `GSE268487` quiescent-fibroblast ranking reversal (`AUROC 0.000`).
- Treating `in_silico_or_synthetic_only` descriptor proximity (`senolytic-likeness-screen`) as senolytic efficacy, or counterfactual `72.80%` `R0` bio-lab automation as sterile wet-lab authorization.

## Limits and provenance

This worksheet verifies synthetic evidence-depth arithmetic across 12 hallmark rows and 20 hobby/learning repositories. Rows share underlying multi-hallmark tasks and are **not independent replicates**. Frozen Phase-2 `examples/settlement-004/operations-contribution.json` remains byte-untouched; the course remains partial, unreviewed and formative-only, with no clinical, wet-lab protocol or therapeutic claims. Original lab text: CC BY 4.0.
