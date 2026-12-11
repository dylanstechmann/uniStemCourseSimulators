# Crop lineage-by-environment evidence: from molecular and phenotypic observations to bounded yield and resource-use claims

**Status:** Original, synthetic, substantially AI-assisted evidence lesson in partial version 0.16.0; unreviewed and formative-only. Every row in the worksheet is an invented teaching record. The lesson supplies no operational production guide, nutrient dosing recipe, field-performance claim or yield-gap analysis.

## Learning objectives

1. Separate marker-class and phenotype observations from yield and resource-use claims, and place each on an explicit claim ladder.
2. Compute environment means and lineage warm-minus-cool contrasts, identify a rank crossover, and explain why linked rows are not independent replicates.
3. Normalize water and nitrogen use by measured yield, carry L/kg and g/kg units, and report group intensity ratios descriptively.
4. Evaluate the limits of one observation per cell: no standard error, interval, p-value or mixed model, and no field or nutrient recommendation.

## Where this lesson sits

[Lesson 4](04-plant-base-editing-evidence.md) separates a molecular editing outcome from a phenotype, an agronomic result and a system result. This lesson continues that discipline with a different kind of evidence: a small synthetic observation table in which lineages carry a marker class and are grown in two declared environments. The marker label is useful for grouping rows, but it is not a measured genotype and it is not remeasured independently. A marker association can organize a comparison; it cannot by itself establish yield or resource-use superiority.

The worksheet is [synthetic observations (CSV)](../labs/crop-lineage-environment.csv), with a companion lab worksheet `labs/crop-lineage-environment-lab.md`. Four lineages are observed once in a cool environment and once in a warm environment. The design has eight rows, four lineages and two environments, so each lineage-by-environment cell holds exactly one plant and one harvest. That structure makes the arithmetic transparent and makes the independence limitation sharp.

## The claim ladder

A claim ladder keeps each statement at the level the data can support. Here the rungs are:

- **Marker.** A declared carrier class such as `carrier_A` or `carrier_B`. It groups lineages but is not itself a measured molecular result in this table.
- **Phenotype.** A bounded visual score from 0 to 4. It is an organismal observation, not a yield measurement.
- **Yield.** Harvested mass per plant in grams. This is the first agronomic quantity in the table, and it is still a single controlled observation.
- **Resource use.** Water litres and nitrogen grams consumed per plant. These become intensities only after division by the measured yield.
- **Field or system.** Multi-season field performance, yield-gap decomposition and operational recommendations. These sit above the table and remain deferred.

Moving down the ladder loses information; moving up adds unsupported claims. A higher phenotype score does not automatically imply a higher yield. A higher yield does not automatically imply lower water or nitrogen intensity. A lower intensity does not prove a field benefit. The ladder is a reading aid, not a statistical model.

## What the table contains

Each row records a `row_id`, a `lineage_id` from L1 to L4, a `marker_class`, an `environment_id`, the declared mean temperature and carbon dioxide concentration, a `phenotype_score_0_4`, `yield_g_per_plant`, `water_l_per_plant`, `n_g_per_plant`, a fixed `observation_basis` of `one_plant_one_harvest`, and `data_status` of `synthetic-original`. Environment E1 is labelled `E1_cool_22c_400ppm`; environment E2 is labelled `E2_warm_28c_700ppm`. The labels are declared settings, not measured chamber records, and no other environmental variable is controlled or reported.

A useful first check is structural. There should be eight unique row identifiers, four lineages, two environments and one row for every lineage-by-environment pair. Marker class should be constant within a lineage: L1 and L3 are `carrier_A`; L2 and L4 are `carrier_B`. A row that breaks the 4 × 2 pattern, repeats a cell, changes a lineage's marker label or carries a different observation basis would need to be reconciled before any arithmetic.

## Means by environment

The cool environment has yields 42, 36, 44 and 34 g/plant in lineage order L1 to L4. The mean is (42 + 36 + 44 + 34) / 4 = 156 / 4 = **39.0 g/plant**. Cool water use is 5.4, 5.8, 5.2 and 6.0 L/plant, mean **5.6 L/plant**. Cool nitrogen is 1.20, 1.15, 1.25 and 1.10 g/plant, mean **1.175 g/plant**. Cool phenotype scores are 3, 2, 3 and 1, mean **2.25**.

The warm environment has yields 38, 47, 39 and 43 g/plant. The mean is (38 + 47 + 39 + 43) / 4 = 167 / 4 = **41.75 g/plant**. Warm water use is 7.2, 6.8, 7.0 and 6.6 L/plant, mean **6.9 L/plant**. Warm nitrogen is 1.35, 1.30, 1.40 and 1.26 g/plant, mean **1.3275 g/plant**. Warm phenotype scores are 2, 4, 2 and 3, mean **2.75**.

The descriptive warm-minus-cool differences are +2.75 g/plant yield, +1.3 L/plant water, +0.1525 g/plant nitrogen and +0.5 phenotype score. These are differences between two four-row means. They are not a treatment effect in the inferential sense, because the rows are reused across the contrast and no uncertainty is estimated.

## Lineage contrasts and the rank crossover

For each lineage, subtract the cool yield from the warm yield: L1 gives 38 − 42 = **−4 g/plant**; L2 gives 47 − 36 = **+11**; L3 gives 39 − 44 = **−5**; L4 gives 43 − 34 = **+9**. The average of those four lineage contrasts is (−4 + 11 − 5 + 9) / 4 = 11 / 4 = **+2.75 g/plant**. This equals the difference of the environment means, which is a useful bookkeeping check, not independent confirmation.

Now rank the lineages. In compact form the cool order is C>A>B>D (C 44 > A 42 > B 36 > D 34), where the letters abbreviate L3, L1, L2 and L4. The warm order reverses to B>D>C>A (B 47 > D 43 > C 39 > A 38). Lineage C is first in cool and fourth in warm; lineage B is third in cool and first in warm. That is a rank crossover. The overall mean across both environments is 40.375 g/plant, but a single pooled mean would hide the reversal: averaging each lineage's two rows gives A 40.0, B 41.5, C 41.5 and D 38.5, which places B and C level at the top and preserves none of the environment-specific order.

The marker contrast tells a similar cautionary story. Averaging `carrier_A` (L1 and L3) against `carrier_B` (L2 and L4) gives +8.0 g/plant in cool (mean 43.0 versus 35.0) but −6.5 g/plant in warm (mean 38.5 versus 45.0). A single marker main effect would therefore be near zero while the sign reverses between environments. Calling one carrier class superior across the board would be a pooled-summary claim, not an environment-specific one.

## Normalizing water and nitrogen by yield

Resource totals cannot be compared fairly when yields differ, so divide each group's mean resource use by its mean measured yield and scale to kilograms: water intensity is litres per plant divided by grams per plant, multiplied by 1000 to give L/kg. Cool water intensity is 5.6 / 39.0 × 1000 = **143.5897 L/kg**. Warm water intensity is 6.9 / 41.75 × 1000 = **165.2695 L/kg**. The warm-minus-cool change is **+21.6797 L/kg**, or **+15.0984%** relative to the cool value.

Nitrogen intensity follows the same denominator. Cool nitrogen intensity is 1.175 / 39.0 × 1000 = **30.1282 g N/kg**. Warm nitrogen intensity is 1.3275 / 41.75 × 1000 = **31.7964 g N/kg**. The warm-minus-cool change is **+1.6682 g N/kg**, or **+5.5370%**. Every denominator is a measured yield from this synthetic table. The units must travel with the number; a bare 143.5897 is ambiguous, and 143.5897 L/kg is a different statement from 143.5897 g/kg.

A lineage-level check shows why group means are not the whole story. L2 reduces nitrogen intensity from 1.15 / 36.0 × 1000 = 31.9444 g N/kg in cool to 1.30 / 47.0 × 1000 = 27.6596 g N/kg in warm, a reduction of **4.2849 g N/kg**. L2 also reduces water intensity from 161.1111 to 144.6809 L/kg, a reduction of **16.4303 L/kg**. These reductions coexist with the group-level warm increase, because the other lineages move the other way. Contrasting a group ratio with a lineage ratio is legitimate description; treating either as a significance result is not.

## Independence, intervals and the boundaries

The eight rows are not eight independent trials. Each lineage appears twice, once per environment, so the two rows for a lineage share lineage history and marker label. The warm and cool group means are computed from the same four lineages. The rows also reuse one arithmetic template and one harvest basis. With one observation per cell there is no within-cell replication, so there is no standard error, no confidence interval, no p-value and no variance component. A true genotype-by-environment interaction model or mixed model is deferred.

The marker reasoning is deliberately shallow. The table does not remeasure the marker in each environment, does not show copy number, expression or sequence, and does not randomize lineages within marker class. Any marker statement is therefore a grouping description. The lesson also declines three larger claims: growing-degree-day accumulation and suitability mapping are absent; yield-gap decomposition is absent; and field, multi-season and operational nutrient claims are absent. The table's `agronomic_ready` status, if carried forward, would remain false.

Because reuse matters, report per-cell observations alongside every mean and label the means descriptive. Do not add a standard error column, do not attach a p-value and do not call a warm-minus-cool difference an effect. If a later table adds replicates, those additions can support more; this table cannot be retrofitted into replication.

## Link-only comparisons

Four MIT OpenCourseWare 1.74 pages provide only a scope comparison. The [syllabus](https://ocw.mit.edu/courses/1-74-land-water-food-and-climate-fall-2020/pages/syllabus/) shows the graduate seminar's breadth. The [crop-yield page](https://ocw.mit.edu/courses/1-74-land-water-food-and-climate-fall-2020/pages/reconciling-demand-and-supply-i/crop-yield/) sits closest to this lesson's yield language. The [global variability in climate, crop suitability and crop yield page](https://ocw.mit.edu/courses/1-74-land-water-food-and-climate-fall-2020/pages/food-and-natural-resources/global-variability-in-climate-crop-suitability-and-crop-yield/) motivates the environment contrast. The [new technologies and practices page](https://ocw.mit.edu/courses/1-74-land-water-food-and-climate-fall-2020/pages/reconciling-demand-and-supply-i/new-technologies-and-practices/) frames technology context. No OCW prose, table, figure or dataset is imported, and a topic match establishes no equivalence.

## Common mistakes

- Reading the marker class as a measured genotype or as proof of superiority.
- Promoting a phenotype score directly to a yield or resource-use claim.
- Ranking lineages by the pooled mean and missing the B/C and A/D rank reversals.
- Dividing by planted area, plant count or a nominal yield instead of the measured yield in the table.
- Reporting L/kg values without units or comparing a water ratio with a nitrogen ratio.
- Counting eight rows as eight independent trials, or adding a standard error that the design cannot support.
- Treating a synthetic warm mean as a forecast of field warming or as a nutrient recommendation.

## Scope and sources

This is evidence literacy over one synthetic table. It is not an operational guide, not a nutrient dosing recipe and not field validation. The next evidence steps would be replicated cells, more environments, interval estimates, a real interaction model and independent field trials; each remains deferred here.
