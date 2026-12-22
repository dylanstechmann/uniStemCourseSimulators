# Mapping a research portfolio onto the hallmarks of aging

**Status:** Original lesson in partial version 0.8.0; unreviewed and formative-only. All repository counts, hallmark links, evidence-level tags and weekly lab-hour totals below come from the synthetic, AI-assisted `settlement-003` portfolio allocation (`examples/settlement-003/scenario.json`, SHA-256 `c5ec0463af9f6ed752ff8cb39713ca837bd8c80b98f7d0114fa46f3c4c8219c6`; hub allocation commit `00508c63`, 15 contributing repositories, 19 `longevity_links`). The 12-hallmark taxonomy follows López-Otín et al. (2023), *Hallmarks of aging: An expanding universe*, *Cell* 186(2):243–278 (`doi:10.1016/j.cell.2022.11.001`; [PubMed record](https://pubmed.ncbi.nlm.nih.gov/36599349/), strictly link-only). Every portfolio entry is `literature_evidence_only`, `in_silico_model` or `synthetic_fixture`: this is educational portfolio-mapping and evidence-appraisal instruction for a personal hobby and learning project—it makes **no** clinical, wet-lab protocol, therapeutic, supplement or human anti-aging claim.

## Learning objectives

By the end of this lesson, you should be able to:

1. Map a synthetic multi-repository portfolio onto the 12 López-Otín et al. (2023) hallmarks of aging, separating overall coverage (`11/12`), non-educational research/modeling/evidence coverage (`7/12`), education-only coverage (`4/12`) and completely uncovered gaps (`dysbiosis`, `0` links).
2. Reconcile per-hallmark weekly lab, automated and crew hours in [settlement-003-longevity-coverage.csv](../labs/settlement-003-longevity-coverage.csv), explaining why multi-hallmark task tags make rows non-disjoint (`708.795` summed vs `339.1075` unique h/wk) and why `literature_evidence_only`, `in_silico_model` and `synthetic_fixture` tags establish no experimental or clinical efficacy.
3. Explain the conceptual role of **dysbiosis** as the 12th hallmark of aging (López-Otín et al., 2023) and identify the confounding and causal-inference limits that separate microbiome–age correlations from intervention evidence.

## Why portfolio mapping separates educational links from research coverage

Organizing aging biology around the twelve hallmarks introduced and expanded by López-Otín et al. (2023)—*genomic instability*, *telomere attrition*, *epigenetic alterations*, *loss of proteostasis*, *disabled macroautophagy*, *deregulated nutrient sensing*, *mitochondrial dysfunction*, *cellular senescence*, *stem cell exhaustion*, *altered intercellular communication*, *chronic inflammation* and *dysbiosis*—is useful for auditing what a research or educational portfolio actually touches and, equally important, what it leaves untouched.

A common portfolio-reporting mistake is to count *any* mention—such as a single course syllabus that discusses a hallmark qualitatively—as equivalent to active modeling, assay curation or bench-workflow research. The vendored `settlement-003` coverage ledger ([settlement-003-longevity-coverage.csv](../labs/settlement-003-longevity-coverage.csv), `6740` bytes, SHA-256 `9fe88d28799b6beafa4523c1cc2beb9bda4c499903cb1129718a43ec384fce0e`; companion worksheet `labs/02-settlement-003-longevity-coverage.md`) enforces two distinct boolean indicators on every hallmark row:

- **`covered`** (`true` for **11/12** hallmarks): at least one `longevity_link` across the 15 contributing repositories tags that hallmark, including `education_training` links from `uniStemCourseSimulators`.
- **`research_covered`** (`true` for **7/12** hallmarks): at least one **non-`education_training`** link (such as `gene_editing`, `in_vitro_models`, `pharmacological`, `tissue_engineering` or `organ_replacement_or_perfusion` literature audits, in-silico models or synthetic fixtures) tags that hallmark.

Comparing those two columns exposes **five research-uncovered hallmarks** (`research_covered = false`):
- **Four education-only hallmarks** (`covered = true`, `research_covered = false`, `non_educational_repo_count = 0`): `telomere_attrition`, `loss_of_proteostasis`, `disabled_macroautophagy` and `chronic_inflammation`. In the frozen Phase-2 portfolio, each appears only through `uniStemCourseSimulators:geroscience-hallmarks-curriculum` (`1` link, `1` task, `14` crew h/wk across 7 crewed sites).
- **One completely uncovered hallmark** (`covered = false`, `research_covered = false`, `link_count = 0`): **`dysbiosis`** has **zero** repository links, **zero** tagged tasks and **zero** weekly hours across both the frozen Phase-2 portfolio and the pre-existing `geroscience` 0.7.1 modules.

## The twelve-hallmark synthetic coverage matrix

Every row below reproduces the exact counts and weekly hours from [settlement-003-longevity-coverage.csv](../labs/settlement-003-longevity-coverage.csv):

| Hallmark | Covered | Research Covered | Repos | Non-Ed Repos | Links | Tasks | Lab (h/wk) | Automated (h/wk) | Crew (h/wk) | Unalloc (h/wk) |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `genomic_instability` | `true` | `true` | 3 | 2 | 4 | 5 | 73.5 | 35 | 38.5 | 0 |
| `telomere_attrition` | `true` | `false` | 1 | 0 | 1 | 1 | 14 | 0 | 14 | 0 |
| `epigenetic_alterations` | `true` | `true` | 2 | 1 | 2 | 3 | 49 | 21 | 28 | 0 |
| `loss_of_proteostasis` | `true` | `false` | 1 | 0 | 1 | 1 | 14 | 0 | 14 | 0 |
| `disabled_macroautophagy` | `true` | `false` | 1 | 0 | 1 | 1 | 14 | 0 | 14 | 0 |
| `deregulated_nutrient_sensing` | `true` | `true` | 2 | 1 | 2 | 3 | 49 | 21 | 28 | 0 |
| `mitochondrial_dysfunction` | `true` | `true` | 4 | 3 | 6 | 6 | 103 | 39 | 64 | 0 |
| `cellular_senescence` | `true` | `true` | 3 | 2 | 4 | 8 | 138.6875 | 21 | 117.6875 | 0 |
| `stem_cell_exhaustion` | `true` | `true` | 3 | 2 | 5 | 9 | 193.6875 | 30 | 163.6875 | 0 |
| `altered_intercellular_communication` | `true` | `true` | 3 | 2 | 4 | 5 | 45.92 | 25.92 | 20 | 0 |
| `chronic_inflammation` | `true` | `false` | 1 | 0 | 1 | 1 | 14 | 0 | 14 | 0 |
| `dysbiosis` | `false` | `false` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Three structural features stand out immediately when you inspect the CSV:

1. **Evidence levels stay strictly pre-experimental or educational.** Across all 11 covered rows, `evidence_levels` contains only `literature_evidence_only`, `in_silico_model` and `synthetic_fixture`. Even the seven `research_covered = true` hallmarks represent literature audits (`base-editing-evidence`, `regen-workbench`), dimensionless/diffusion simulations (`artificial-womb-models`, `organoid-oxygen-lab`, `bioprinting-workbench`) or synthetic bench/imaging fixtures (`open-perfusion-rig`, `organoid-phenotyping`)—never animal efficacy trials or human clinical validation.
2. **Rows are non-disjoint across multi-hallmark tasks.** Each row sums weekly hours across every `(task, site)` unit tagged with that hallmark. Summing `lab_hours_per_week` down all 12 rows gives **`708.795` h/wk** (`192.92` automated + `515.875` crew), whereas the underlying 113 longevity-tagged `(task, site)` units (20 unique tasks) across the portfolio total **`339.1075` unique h/wk** (`108.92` automated + `230.1875` crew). The **`369.6875` h/wk** difference comes from tasks tagging multiple hallmarks simultaneously:
   - `uniStemCourseSimulators:geroscience-curriculum-evidence-training` (`14` crew h/wk across 7 crewed sites) tags 11 hallmarks, adding `14 × 10 = 140` duplicate h/wk to the naive column sum;
   - `regen-workbench`'s two desk tasks (`21` automated + `14` crew = `35` h/wk) each tag 5 hallmarks, adding `35 × 4 = 140` duplicate h/wk;
   - `organoid-phenotyping`'s five tasks (`89.6875` crew h/wk) tag both `cellular_senescence` and `stem_cell_exhaustion`, adding `89.6875` duplicate h/wk (`140 + 140 + 89.6875 = 369.6875`).
3. **Lab-heavy hallmarks remain crew-dominated.** `stem_cell_exhaustion` (`163.6875 / 193.6875 = 84.51%` crew) and `cellular_senescence` (`117.6875 / 138.6875 = 84.86%` crew) carry the largest weekly workloads because microscopy (`instrument_operation`), media exchange (`liquid_handling`, `sterile_technique`) and bioink handling (`S3_crew_judgement_only`) remain crew-bound.

Formally, let $A_{hu} \in \{0, 1\}$ indicate whether longevity-tagged `(task, site)` unit $u \in \mathcal{U}$ (with weekly workload $w_u$) tags hallmark $h \in \{1, \dots, 12\}$, and let $m_u = \sum_{h=1}^{12} A_{hu}$ be the hallmark multiplicity of unit $u$. Then the exact non-disjoint bookkeeping identity linking the 12-row column sum $H_{\text{naive}}$ to the deduplicated portfolio workload $H_{\text{unique}}$ is:

$$H_{\text{naive}} = \sum_{h=1}^{12}\sum_{u \in \mathcal{U}} A_{hu}\,w_u = \sum_{u \in \mathcal{U}} m_u\,w_u = \underbrace{\sum_{u \in \mathcal{U}} w_u}_{H_{\text{unique}} = 339.1075} + \underbrace{\sum_{u \in \mathcal{U}} (m_u - 1)\,w_u}_{H_{\text{overlap}} = 369.6875} = 708.795\text{ h/wk},$$

and within each hallmark row $h$, exact conservation of weekly effort and automated/crew shares satisfy:

$$H_{\text{lab},h} = H_{\text{auto},h} + H_{\text{crew},h} + H_{\text{unalloc},h}, \qquad s_{\text{auto},h} = \frac{H_{\text{auto},h}}{H_{\text{lab},h}} \times 100\%, \qquad s_{\text{crew},h} = \frac{H_{\text{crew},h}}{H_{\text{lab},h}} \times 100\%.$$

## Introducing the twelfth hallmark: dysbiosis

In their 2023 update, López-Otín et al. (*Cell* 186(2):243–278, `doi:10.1016/j.cell.2022.11.001`) added **dysbiosis** alongside disabled macroautophagy and chronic inflammation, expanding the original 2013 nine-hallmark framework to twelve. Conceptually, **dysbiosis** refers to age-associated shifts in the composition, diversity and metabolic output of host-associated microbial communities—especially the gut microbiota—and the resulting bidirectional interactions with epithelial barrier integrity, nutrient processing, systemic immune tone and chronic low-grade inflammation.

From an evidence-appraisal standpoint, dysbiosis illustrates why moving from *age correlation* to *causal aging mechanism* is exceptionally difficult:

- **Severe confounding in observational cohorts.** Cross-sectional differences between younger and older human microbiome samples are heavily confounded by diet, fiber intake, medications (antibiotics, proton-pump inhibitors, metformin and other prescriptions), living environment, physical activity and comorbid illness. Finding that a taxon's relative abundance correlates with chronological age does not show that the taxon drives aging rather than reflecting altered lifestyle, drug exposure or host physiology.
- **Compositional and assay pitfalls.** Relative-abundance sequencing profiles lie on the unit simplex $\Delta^{K-1}$ where $x_j = n_j / \sum_{\ell=1}^{K} n_\ell$ and $\sum_{j=1}^{K} x_j = 1$. Differentiating with respect to another taxon's absolute abundance $n_k$ ($k \neq j$) shows the mechanical closure artifact:

$$\sum_{j=1}^{K} x_j = 1, \qquad \frac{\partial x_j}{\partial n_k} = -\frac{n_j}{\left(\sum_{\ell=1}^{K} n_\ell\right)^2} < 0 \quad (k \neq j).$$

  Consequently, a drop in one bacterial group ($dn_k < 0$) mechanically raises the reported percentage $x_j$ of every other taxon even when $n_j$ is unchanged; likewise, an observational covariance $\operatorname{Cov}(x_j, \text{Age}) = \operatorname{Cov}_{\text{direct}} + \operatorname{Cov}_{\text{confounded}}(\text{Diet}, \text{Drugs}, \text{Comorbidity})$ cannot isolate causal aging effects, and technical batch effects across DNA extraction kits and sequencing platforms can exceed biological variation.
- **What causal evidence requires.** As in earlier modules on senescence and circulating factors, causal claims require prospective perturbation studies—for example, randomized, controlled designs in defined animal models (such as gnotobiotic or controlled transfer designs with appropriate sham/vehicle arms, sex and housing controls) followed by independent replication and prespecified functional endpoints—before any causal link in model organisms can be asserted, and randomized human clinical trials with hard health outcomes before any clinical claim can be made.

**Provenance boundary for `settlement-003`:** Adding this introductory educational subsection in `geroscience` 0.8.0 does **not** retroactively rewrite the frozen Phase-2 artifact `examples/settlement-003/operations-contribution.json` (SHA-256 `45aa85c60c5f7281ffbfd1263983908fead8e3ce83b19a7659e90adb164a888c`), which accurately recorded `11/12` covered hallmarks and omitted `dysbiosis` as unauthored in the `geroscience` 0.7.1 baseline. Nor does a single introductory reading turn `dysbiosis` into `research_covered = true`—filling that research gap would require independent non-educational modeling or empirical evidence outside this course.

## Worked example

Using [settlement-003-longevity-coverage.csv](../labs/settlement-003-longevity-coverage.csv):

1. **Counting research-uncovered vs education-only hallmarks.** Out of 12 rows, 7 have `research_covered = true` and **5** have `research_covered = false` (`telomere_attrition`, `loss_of_proteostasis`, `disabled_macroautophagy`, `chronic_inflammation`, `dysbiosis`). Exactly **4** of those 5 have `covered = true` (`education_training`-only via `uniStemCourseSimulators`), leaving **1** completely uncovered hallmark (`dysbiosis`, `0` links).
2. **Computing per-hallmark automated and crew shares.** On every row, `lab_hours_per_week = automated_hours_per_week + crew_hours_per_week + unallocated_hours_per_week` (with `unallocated_hours_per_week = 0`). For `mitochondrial_dysfunction`, `39 / 103 × 100 = 37.86%` of tagged weekly hours are automated and `64 / 103 × 100 = 62.14%` are crew-assigned. For `genomic_instability`, `35 / 73.5 × 100 = 47.62%` are automated. For `stem_cell_exhaustion`, `163.6875 / 193.6875 × 100 = 84.51%` are crew-assigned, and for `cellular_senescence`, `117.6875 / 138.6875 × 100 = 84.86%` are crew-assigned.
3. **Reconciling non-disjoint column sums.** Summing `lab_hours_per_week` down all 12 rows produces `708.795` h/wk, which exceeds the `339.1075` unique longevity-tagged h/wk by `369.6875` h/wk because multi-hallmark tasks contribute their full weekly hours to every hallmark they tag.

## Common mistakes

- Treating `covered = true` (`11/12`) as equivalent to `research_covered = true` (`7/12`), thereby hiding four education-only hallmarks (`telomere_attrition`, `loss_of_proteostasis`, `disabled_macroautophagy`, `chronic_inflammation`).
- Summing `lab_hours_per_week` across all 12 hallmark rows (`708.795` h/wk) as though the rows were mutually exclusive instead of accounting for `369.6875` h/wk of multi-hallmark tag overlap.
- Equating `in_silico_model`, `synthetic_fixture` or `literature_evidence_only` links with wet-lab confirmation, preclinical efficacy or human anti-aging evidence.
- Assuming a cross-sectional correlation between gut microbial relative abundance and chronological age establishes that dysbiosis causes aging, without addressing dietary, medication, compositional and reverse-causality confounders.
- Mutating a frozen Phase-2 provenance snapshot (`operations-contribution.json`) after writing a new educational reading instead of documenting the baseline and the later curriculum addition separately.

## Limits of this lesson

All counts, weekly hours and hallmark links in `settlement-003-longevity-coverage.csv` are synthetic bookkeeping outputs from an AI-assisted personal hobby and learning portfolio. This lesson cites López-Otín et al. (2023) strictly as a link-only scientific reference (`doi:10.1016/j.cell.2022.11.001`; PMID `36599349`) and imports no third-party text, figure or dataset. The owner repositories (`regen-workbench`, `artificial-womb-models` and sibling portfolio projects) remain link-only hobby/learning context. Nothing in this lesson is medical advice, a wet-lab protocol, a probiotic/dietary recommendation or evidence that any intervention alters human aging. For the site-level task allocation and humanoid skill-gap ledger that generates these weekly hours, see [Agriculture, Construction and Closed-Loop Habitats Lesson 18](#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-18).
