# Crop lineage-by-environment lab: descriptive means, rank order and yield-normalized resource use

**Status:** Original, synthetic, substantially AI-assisted lab in partial version 0.16.0; unreviewed and formative-only. Work on paper or a spreadsheet. The lab supplies no operational production guide, nutrient dosing recommendation, field-performance claim, interval estimate or mixed model.

## Worksheet and dictionary

Download [crop-lineage-environment.csv](crop-lineage-environment.csv). It has eight rows and one plant per lineage-by-environment cell.

- `row_id`: R01 to R08, unique.
- `lineage_id`: L1 to L4. Each lineage appears once in each environment.
- `marker_class`: `carrier_A` for L1 and L3; `carrier_B` for L2 and L4. A lineage-level label, not a remeasured assay.
- `environment_id`: `E1_cool_22c_400ppm` or `E2_warm_28c_700ppm`.
- `mean_temp_c` and `co2_ppm`: declared settings, not logged chamber records.
- `phenotype_score_0_4`: bounded visual score.
- `yield_g_per_plant`, `water_l_per_plant`, `n_g_per_plant`: one harvest and its water and nitrogen quantities.
- `observation_basis`: `one_plant_one_harvest` in every row.
- `data_status`: `synthetic-original` in every row.

## Structure and marker check

Before calculating, confirm the 4 × 2 design: eight unique row identifiers, four lineages, two environments, and exactly one row per lineage-environment pair. Confirm marker class is constant within a lineage: L1 and L3 are `carrier_A`, L2 and L4 are `carrier_B`. Confirm every basis is `one_plant_one_harvest` and every status is `synthetic-original`. A repeated cell or a lineage with two labels would need reconciliation first.

Read the claim ladder in the [lesson](../modules/18-crop-lineage-by-environment-evidence.md). Marker, phenotype, yield and resource use are separate rungs. This lab stays below the field/system rung and treats field and system claims as deferred.

## Environment means

Sum each environment separately and divide by four.

- Cool yield: (42 + 36 + 44 + 34) / 4 = **39.0 g/plant**.
- Cool water: (5.4 + 5.8 + 5.2 + 6.0) / 4 = **5.6 L/plant**.
- Cool nitrogen: (1.20 + 1.15 + 1.25 + 1.10) / 4 = **1.175 g/plant**.
- Cool phenotype score: (3 + 2 + 3 + 1) / 4 = **2.25**.
- Warm yield: (38 + 47 + 39 + 43) / 4 = **41.75 g/plant**.
- Warm water: (7.2 + 6.8 + 7.0 + 6.6) / 4 = **6.9 L/plant**.
- Warm nitrogen: (1.35 + 1.30 + 1.40 + 1.26) / 4 = **1.3275 g/plant**.
- Warm phenotype score: (2 + 4 + 2 + 3) / 4 = **2.75**.

The warm-minus-cool descriptive differences are +2.75 g/plant, +1.3 L/plant, +0.1525 g N/plant and +0.5 score. The overall two-environment mean yield, 40.375 g/plant, is bookkeeping only.

## Contrasts and rank reversal

Compute each lineage's warm-minus-cool yield: L1 −4, L2 +11, L3 −5, L4 +9 g/plant. Their average is +2.75 g/plant, exactly the difference of the environment means. Check that equality; it verifies the arithmetic but not independence.

Rank each environment, where A/B/C/D abbreviate L1/L2/L3/L4. Cool is C (44) > A (42) > B (36) > D (34). Warm is B (47) > D (43) > C (39) > A (38). C falls from first to fourth; B rises from third to first. A single mean hides the crossover.

Now contrast marker classes. `carrier_A` minus `carrier_B` is mean(42, 44) − mean(36, 34) = **+8.0 g/plant** in cool, but mean(38, 39) − mean(47, 43) = **−6.5 g/plant** in warm. The sign reverses, so "carrier A is better" is incomplete without naming the environment.

## Water and nitrogen per measured yield

Divide each group mean by its own measured mean yield, then multiply by 1000 for kilograms.

- Cool water intensity: 5.6 / 39.0 × 1000 = **143.5897 L/kg**.
- Warm water intensity: 6.9 / 41.75 × 1000 = **165.2695 L/kg**.
- Change: **+21.6797 L/kg**, or **+15.0984%**.
- Cool nitrogen intensity: 1.175 / 39.0 × 1000 = **30.1282 g N/kg**.
- Warm nitrogen intensity: 1.3275 / 41.75 × 1000 = **31.7964 g N/kg**.
- Change: **+1.6682 g N/kg**, or **+5.5370%**.

Keep L/kg and g/kg visible and never compare the two bare numbers as if they shared units. For a lineage-level contrast, L2 nitrogen intensity falls from 1.15 / 36.0 × 1000 = 31.9444 g N/kg to 1.30 / 47.0 × 1000 = 27.6596 g N/kg, a reduction of **4.2849 g N/kg**. L2 water intensity falls from 161.1111 to 144.6809 L/kg, a reduction of **16.4303 L/kg**. Group and lineage directions can differ; report both descriptively.

## Self-check values

Cool: yield 39.0, water 5.6, nitrogen 1.175, score 2.25, water intensity 143.5897 L/kg, nitrogen intensity 30.1282 g/kg. Warm: yield 41.75, water 6.9, nitrogen 1.3275, score 2.75, water intensity 165.2695, nitrogen intensity 31.7964. Deltas: +2.75, +21.6797 L/kg (+15.0984%), +1.6682 g/kg (+5.5370%), +0.5 score. Lineage deltas: L1 −4, L2 +11, L3 −5, L4 +9. Cool ranks C>A>B>D; warm ranks B>D>C>A. Marker contrast +8.0 cool, −6.5 warm.

## Common mistakes

- Ranking by the pooled mean and missing the reversal.
- Dividing by nominal yield, plant count or area rather than the measured yield in the row set.
- Mixing L/kg and g/kg in one bare comparison.
- Treating the marker label as a measured genotype.
- Adding a standard error, interval, p-value or mixed-model result that the table cannot support.
- Calling the warm mean a field-warming forecast or a nutrient prescription.

## Scope

This is synthetic descriptive bookkeeping. The two rows per lineage are reused, not independent replicates; there is one observation per cell, so there is no standard error. Replication, interval estimates, true genotype-by-environment interaction models, growing-degree-day or suitability mapping, yield-gap analysis, field trials and nutrient dosing all remain deferred.
