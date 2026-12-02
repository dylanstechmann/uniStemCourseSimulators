# Who does the work? Allocating tasks across crew, humanoids, drones and construction equipment

**Status:** Original lesson in partial version 0.11.0; unreviewed and formative-only. All weekly task hours, performer capacities, safety-class gates, humanoid skill-gap rankings and `settlement-002` baseline crosschecks below come from the synthetic, AI-assisted `settlement-003` operations-allocation scenario (`examples/settlement-003/scenario.json`, SHA-256 `c5ec0463af9f6ed752ff8cb39713ca837bd8c80b98f7d0114fa46f3c4c8219c6`; hub allocation commit `00508c63`, 1 synthetic week, 9 sites, 15 contributing repositories, 62 task definitions, 235 expanded `(task, site)` units, 30 declared capabilities). Integrated `deep-space-ship` remains `exploratory_deferred` (`0` units), all hardware performers remain **`R0` / simulation-only**, `BG-001..015` remain **`UNRESOLVED`** and `sustainability` remains **`not_assessed`**. This is descriptive operations-allocation bookkeeping for an AI-assisted personal hobby and learning simulation—not operational staffing, robotic control authorization, physical fabrication readiness, construction scheduling or life-support certification.

## Learning objectives

1. Read per-site weekly operations allocations across six performer classes (`crew`, `humanoid`, `drone`, `construction_equipment`, `fabrication_bay`, `software_agent`) and four safety classes (`S0_software_only` through `S3_crew_judgement_only`), verifying why `earth-surface-rural-florida` reaches `66.96%` automation (`56.75 / 84.75`) while crewed subsurface and orbital sites fall between `31.31%` and `39.56%` and `deep-space-ship` stays deferred at `0` units.
2. Interpret the ranked humanoid skill-gap ledger (`<= S2_human_in_loop`)—led by `instrument_operation` (`152.1875` h/wk), `liquid_handling` (`81` h/wk) and `planting_harvesting` (`58` h/wk)—distinguishing overlapping per-skill hours (`375.1875` h/wk naive sum) from unique automatable crew workload (`330.1875` h/wk) and strictly non-automatable `S3_crew_judgement_only` work (`117.5` h/wk).
3. Cross-check weekly allocated humanoid and crew hours against `settlement-002` baseline weekly surpluses (`exceeds_settlement_002_surplus` on `earth-subsurface` and `orbital-station`) while preserving `R0` simulation-only, unresolved `BG-001..015` and `sustainability: not_assessed` boundaries.

## Why task allocation separates safety gates from skill matching

In `settlement-002` (Lesson 17), daily balances totaled `crew_hours_per_day` and `robot_hours_per_day` as aggregate pools without asking *which* tasks a robot, drone, equipment unit or software agent is permitted to touch. In `settlement-003`, all 15 contributing repositories emit weekly operational tasks and declared capabilities across **9 sites**—the 7 `settlement-002` sites plus the terrestrial field site `earth-surface-rural-florida` and the explicitly `exploratory_deferred` `deep-space-ship`. Every `(task, site)` unit is matched against **six performer classes** (`crew`, `humanoid`, `drone`, `construction_equipment`, `fabrication_bay`, `software_agent`) under **two hard gates**:

1. **Safety-class gating (`S0`–`S3`).** Every task declares one safety class and every performer capability declares a maximum safety class (`max_safety_class`):
   - **`S0_software_only`** (`56` units, `106` h/wk): automated audits, simulation sweeps and provenance checks; matched `100%` to `software_agent` (`106` automated h/wk, `0` crew h/wk).
   - **`S1_supervised_low_risk`** (`52` units, `229.501` h/wk): routine bench prep, spares printing, filter swaps, aerial spot inspections and field equipment work; `99.3135` h/wk automated and `130.1875` h/wk remaining with `crew` where automated performers lack a required skill.
   - **`S2_human_in_loop`** (`78` units, `287.5` h/wk): supervised maintenance, thermal/water-loop servicing and field work requiring human oversight; `87.5` h/wk automated and `200` h/wk assigned to `crew`.
   - **`S3_crew_judgement_only`** (`49` units, `117.5` h/wk): clinical/evidence adjudication, sterile bioink handling, STEM curriculum instruction and safety signoffs; **strictly non-automatable** (`0` automated h/wk, `117.5` crew h/wk). No robot or software agent can legally absorb an `S3` task regardless of spare capacity.
2. **Exact skill-set matching.** A non-crew performer can receive hours for a `<= S2_human_in_loop` task only when the capability's declared skill list contains **every** skill in `required_skills` and the performer is active at that site. When a task needs two skills—such as `instrument_operation;machine_maintenance` for thermal-loop servicing or `liquid_handling;machine_maintenance` for water-loop maintenance—holding `machine_maintenance` alone does not unlock automation; the hours fall back to `crew` (or `unallocated` if crew capacity were exhausted, though `unallocated_hours = 0` across all 235 units in this scenario).

Across the entire 9-site portfolio, weekly demand totals **`740.501` h/wk**: **`292.8135` h/wk automated** (`108.75` `humanoid`, `106` `software_agent`, `44.0635` `fabrication_bay`, `23` `construction_equipment`, `11` `drone`), **`447.6875` h/wk `crew`**, and **`0` h/wk unallocated**—a portfolio-wide automation fraction of **`0.395426`** (`39.54%`).

## Nine-site allocation and performer breakdown

The three vendored tables—[settlement-003-site-summary.csv](../labs/settlement-003-site-summary.csv) (`1371` bytes, SHA-256 `5d8506448738a1e22b480001dc7b0a85fac595ae87d881731caa9fc5fa060d74`), [settlement-003-humanoid-gaps.csv](../labs/settlement-003-humanoid-gaps.csv) (`2770` bytes, SHA-256 `da9fdaae2195b0ce57226c4e484b043a212aa7acfdc6830b1498e79aae0b6605`) and [settlement-003-task-assignments.csv](../labs/settlement-003-task-assignments.csv) (`58040` bytes, SHA-256 `0e73d982f5144aea876083c8b609c3e941a16a8ce5a08a9a8041407f1d7d1d12`)—are served byte-exact alongside the lab worksheet `labs/settlement-003-operations-allocation.md`:

| Site | Tier | Units | Demand (h/wk) | Automated (h/wk) | Crew (h/wk) | Unalloc (h/wk) | Auto Fraction | `settlement-002` Crosscheck |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `earth-subsurface` | `priority_integrated` | 40 | 139.37395 | 53.49895 | 85.875 | 0 | 0.383852 | `exceeds_settlement_002_surplus` |
| `moon-subsurface` | `priority_integrated` | 32 | 106.369427 | 33.306927 | 73.0625 | 0 | 0.313125 | `within_settlement_002_surplus` |
| `mars-subsurface` | `priority_integrated` | 33 | 109.682048 | 36.619548 | 73.0625 | 0 | 0.33387 | `within_settlement_002_surplus` |
| `earth-underwater` | `comparative_exploration` | 32 | 96.6337 | 32.5712 | 64.0625 | 0 | 0.337058 | `within_settlement_002_surplus` |
| `orbital-station` | `comparative_exploration` | 33 | 93.696775 | 34.134275 | 59.5625 | 0 | 0.364306 | `exceeds_settlement_002_surplus` |
| `satellite-platform` | `comparative_exploration` | 2 | 4 | 4 | 0 | 0 | 1 | `within_settlement_002_surplus` |
| `sky-island` | `comparative_exploration` | 37 | 105.9951 | 41.9326 | 64.0625 | 0 | 0.395609 | `within_settlement_002_surplus` |
| `earth-surface-rural-florida` | `terrestrial_field_site` | 26 | 84.75 | 56.75 | 28 | 0 | 0.669617 | `no_baseline` |
| `deep-space-ship` | `exploratory_deferred` | 0 | 0 | 0 | 0 | 0 | 0 | `no_baseline` |

Why does **`earth-surface-rural-florida`** reach **`66.96%`** automation (`56.75 / 84.75 = 0.669617`), almost double the **`31.31%`–`39.56%`** band across the six crewed subsurface, underwater, orbital and sky-island habitats? Look at the performer-class columns in `settlement-003-site-summary.csv`:

- `earth-surface-rural-florida` is the only site where `construction_equipment` contributes weekly hours (**`23` h/wk**), alongside **`11.25` h/wk** `fabrication_bay`, **`11.5` h/wk** `software_agent`, **`6` h/wk** `humanoid` and **`5` h/wk** `drone`, while carrying no closed-loop habitat bio-lab/perfusion life-support workload.
- By contrast, the six crewed off-surface and enclosed sites (`earth-subsurface` `38.39%`, `moon-subsurface` `31.31%`, `mars-subsurface` `33.39%`, `earth-underwater` `33.71%`, `orbital-station` `36.43%`, `sky-island` `39.56%`) have `0` h/wk `construction_equipment`, `0` h/wk `drone` on vacuum/subsea/orbital sites (`3` h/wk each only on `earth-subsurface` and `sky-island`), and heavy crew-bound `instrument_operation`, `liquid_handling`, `planting_harvesting` and `S3` workloads.
- Uncrewed `satellite-platform` reaches `100%` (`4 / 4` h/wk `humanoid`) only because it hosts just `2` automated units and `0` crew tasks, and `deep-space-ship` stays `exploratory_deferred` (`0` units, `0` hours).

## Humanoid skill gaps (`<= S2_human_in_loop`) and multi-skill overlap

To ask which new humanoid skills would relieve the largest share of automatable (`<= S2_human_in_loop`) crew hours, `settlement-003-humanoid-gaps.csv` checks every `(task, site)` unit with `safety_class <= S2_human_in_loop` and `crew_hours + unallocated_hours > 0` against the union of skills held by active humanoid capabilities at that site (`S3_crew_judgement_only` tasks are excluded by rule):

| Rank | Skill | Crew + Unallocated (h/wk) | Sites | Tasks | Longevity-Linked Tasks |
| ---: | --- | ---: | ---: | ---: | ---: |
| 1 | `instrument_operation` | 152.1875 | 7 | 8 | 5 |
| 2 | `liquid_handling` | 81 | 6 | 3 | 2 |
| 3 | `planting_harvesting` | 58 | 7 | 4 | 0 |
| 4 | `data_review_evidence` | 35 | 6 | 2 | 2 |
| 5 | `irrigation_maintenance` | 28 | 7 | 4 | 0 |
| 6 | `sterile_technique` | 21 | 6 | 1 | 1 |

**Critical accounting trap—do not sum the gap column as disjoint hours.** Adding the six rows gives `152.1875 + 81 + 58 + 35 + 28 + 21 = 375.1875` h/wk, whereas the actual unique `<= S2_human_in_loop` crew workload across the 71 affected `(task, site)` units in `settlement-003-task-assignments.csv` is **`330.1875` h/wk** (`130.1875` in `S1` + `200` in `S2`). The **`45` h/wk** difference (`375.1875 − 330.1875`) arises from two multi-skill tasks that each miss two humanoid skills across 6 sites:
- `organoid-oxygen-lab:perfusion-oxygen-boundary-setup` (`4` h/wk × 6 sites = `24` h/wk) requires both `instrument_operation` and `liquid_handling`;
- `organoid-phenotyping:culture-media-exchange` (`3.5` h/wk × 6 sites = `21` h/wk) requires both `liquid_handling` and `sterile_technique`.

Adding `24 + 21 = 45` h/wk accounts for the overlap exactly. Automating a multi-skill task requires acquiring **every** missing prerequisite skill, not just the top-ranked one. Notice also that `447.6875 − 330.1875 = 117.5` h/wk of total crew time belongs to `S3_crew_judgement_only` and stays with human crew regardless of humanoid skill expansion.

## `settlement-002` baseline crosscheck

For the 7 sites present in `settlement-002`, the allocator compares weekly allocated `humanoid` and `crew` hours against `settlement-002` net weekly surpluses (`robot_hours_per_day.net × 7` and `crew_hours_per_day.net × 7` from `labs/settlement-002-multisite-balance.csv`):

- **`earth-subsurface`** is flagged **`exceeds_settlement_002_surplus`**: allocated humanoid time (`27.25` h/wk) exceeds the `settlement-002` baseline robot surplus (`3.511674 × 7 = 24.581718` h/wk) by **`2.668282` h/wk**, even though crew allocation (`85.875` h/wk) stays far below the baseline crew surplus (`653.803332` h/wk).
- **`orbital-station`** is also flagged **`exceeds_settlement_002_surplus`**: allocated humanoid time (`15.5` h/wk) exceeds the `settlement-002` baseline robot surplus (`1.888496 × 7 = 13.219472` h/wk) by **`2.280528` h/wk**, while crew allocation (`59.5625` h/wk) stays within the baseline crew surplus (`761.086669` h/wk).
- The remaining five `settlement-002` sites (`moon-subsurface`, `mars-subsurface`, `earth-underwater`, `satellite-platform`, `sky-island`) are `within_settlement_002_surplus`; `earth-surface-rural-florida` and `deep-space-ship` carry `no_baseline` because they had no `settlement-002` balance fixture.

## Worked examples

1. **Terrestrial vs subsurface automation fraction.** On `earth-surface-rural-florida`, automated hours (`6 + 5 + 23 + 11.25 + 11.5 = 56.75` h/wk) divided by total demand (`84.75` h/wk) equal `56.75 / 84.75 = 0.669617`, or **`66.96%`**. On `moon-subsurface`, `33.306927 / 106.369427 = 0.313125`, or **`31.31%`**, because lunar subsurface operations carry `0` `construction_equipment` and `0` `drone` hours alongside `73.0625` h/wk of crew-assigned work.
2. **Computing the `settlement-002` humanoid excess.** On `earth-subsurface`, `27.25 − 24.581718 = 2.668282` h/wk above the weekly robot surplus implied by `settlement-002` (`3.511674 × 7`). On `orbital-station`, `15.5 − 13.219472 = 2.280528` h/wk above baseline (`1.888496 × 7`). Both sites therefore report `exceeds_settlement_002_surplus` even though `unallocated_hours = 0`.
3. **Separating gap overlap from `S3` crew-only hours.** Summing the 6 rows of `settlement-003-humanoid-gaps.csv` gives `375.1875` h/wk, which exceeds the `330.1875` h/wk of unique `<= S2_human_in_loop` crew work by **`45` h/wk** (`24` h/wk for `perfusion-oxygen-boundary-setup` + `21` h/wk for `culture-media-exchange`). Meanwhile, total crew hours (`447.6875` h/wk) minus `330.1875` h/wk equals **`117.5` h/wk**, the exact `S3_crew_judgement_only` workload across 49 task units.

## Reporting and boundaries

Report every site, performer class, safety class, humanoid skill gap and `settlement-002` crosscheck flag separately. The 9 site summary rows, 6 humanoid gap rows and 235 `(task, site)` assignment rows are synthetic illustrative allocations—they are **not independent replicates** and cannot be pooled into a readiness score or staffing plan. All hardware performers (`humanoid`, `drone`, `construction_equipment`, `fabrication_bay`) remain **`R0` / simulation-only**; `unallocated_hours = 0` or `within_settlement_002_surplus` does not authorize physical robot deployment, fabrication, construction, clinical/wet-lab work or human occupancy. `BG-001..015` remain **`UNRESOLVED`**, `deep-space-ship` remains **`exploratory_deferred`**, and `sustainability` remains **`not_assessed`**. All linked owner repositories (`habitat-resource-sandbox`, `rural-florida-agriculture`, `open-construction-equipment`, `humanoid-robotics`, `follow-me-drone-agent`, `aerial-workload-study`) remain personal hobby and learning prototypes; [MIT OCW 1.040](https://ocw.mit.edu/courses/1-040-project-management-spring-2004/pages/syllabus/), [MIT OCW 1.74](https://ocw.mit.edu/courses/1-74-land-water-food-and-climate-fall-2020/pages/syllabus) and [NASA ECLSS](https://www.nasa.gov/reference/environmental-control-and-life-support-systems-eclss) remain link-only comparators.

## Cross-checks

The [multi-site settlement bottlenecks lesson](#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-17) provides the `settlement-002` daily robot and crew surplus baselines used in the weekly crosscheck here, the [construction gates and staged build evidence lesson](#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-15) explains why `BG-001..015` stay `UNRESOLVED` regardless of allocated hours, and [Geroscience Lesson 22](#/course/geroscience/lesson/geroscience-22) audits the longevity-hallmark coverage matrix attached to the same `settlement-003` portfolio.
