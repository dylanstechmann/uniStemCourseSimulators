# Multi-site settlement bottlenecks: Earth, Moon, Mars, underwater, and orbital tradeoffs

**Status:** Original lesson in partial version 0.10.0; unreviewed and formative-only. All quantities, site applicability classifications, module-scaling ceilings and cross-zone balances below come from the synthetic, AI-assisted `settlement-002` comparative scenario (`examples/settlement-002/scenario.json`, SHA-256 `6ea84242c01b3dfdb44ce62723e6de99651c0ccab531f7f120cfd0ea1b35e9ea`; hub balance commit `2feab69d06a23e8ac1e15c232879393cad516d17`, 30 synthetic days, 24 reference residents on crewed sites, 14 repositories, 10 zones). Integrated `deep-space-ship` remains explicitly `deferred`, `BG-001..015` remain `UNRESOLVED` and `sustainability` remains `not_assessed`. This is descriptive comparative bookkeeping, not physical engineering design, mission architecture, sustainability certification or authorization to build or operate anything.

## Learning objectives

1. Read a seven-site synthetic settlement balance matrix (`earth-subsurface`, `moon-subsurface`, `mars-subsurface`, `earth-underwater`, `orbital-station`, `satellite-platform`, `sky-island`) to explain why resident shift supply (`144` crew-hours/day) flips `crew_hours_per_day` to surplus on crewed sites and why `oxygen_kg_per_day` flips from surplus on Earth (`+0.61999`) and Moon (`+0.199995`) to deficit on Mars (`-0.030005`).
2. Interpret environment-driven applicability counts (`applicable`, `limited_envelope`, `not_applicable`) and deferred scope (`deep-space-ship`), separating physical domain boundaries—such as `not_applicable` open-air drones in vacuum or subsea and `not_applicable` farm/training zones on uncrewed `satellite-platform`—from unassessed data gaps (`not_assessed`).
3. Compute diagnostic single-module scaling ceilings (`ceil(demand_total / supply_total)`) and state why synthetic scaling ratios and illustrative dietary/caloric assumptions are descriptive bookkeeping rather than engineering design, `BG-001..015` resolution or sustainability evidence.

## Why multi-site comparison adds environment physics and applicability

In `settlement-001` (Lesson 16), every repository reported a single `earth-subsurface` profile, `crew_hours_per_day` had no modeled resident supply (`supply_total = 0`, deficit `-42.791191` h/day), and `food_kcal_per_day` carried zero assessed entries (`14` `not_assessed`). In `settlement-002`, all 14 repositories report across **seven modeled sites**—three `priority_integrated` subsurface profiles (`earth-subsurface`, `moon-subsurface`, `mars-subsurface`) and four `comparative_exploration` fixtures (`earth-underwater`, `orbital-station`, `satellite-platform`, `sky-island`)—while keeping integrated **`deep-space-ship`** explicitly **`deferred`** pending the five physical ledgers in `examples/spaceship-concept-boundary.json`.

Comparing seven sites forces four bookkeeping distinctions to remain explicit:

1. **Modeled resident shift supply flips `crew_hours_per_day` on crewed sites.** Adding an illustrative declared crew labor supply of `24 residents × 6.0 productive operations shift hours/day = 144 crew-hours/day` flips `crew_hours_per_day` from deficit to `surplus_or_balanced` on all six crewed sites (`+93.400476` on `earth-subsurface`, `+98.918809` on `moon-subsurface`, `+98.376666` on `mars-subsurface`, `+106.376667` on `earth-underwater`, `+108.726667` on `orbital-station`, and `+103.776667` on `sky-island`). On uncrewed `satellite-platform`, both resident shift supply and resident demand are `0` (`net = 0`).
2. **Oxygen flips sign between Earth/Moon and Mars.** Among the three priority subsurface sites with integrated atmosphere fixtures, `oxygen_kg_per_day` is positive on `earth-subsurface` (`2.3 − 1.68001 = +0.61999 kg/day`) and `moon-subsurface` (`2.3 − 2.100005 = +0.199995 kg/day`), but flips to **`deficit`** on `mars-subsurface` (`1.65 − 1.680005 = −0.030005 kg/day`) because the synthetic Mars single-module plant-plus-makeup O₂ supply (`1.65 kg/day`) falls just short of modeled demand (`1.680005 kg/day`). Meanwhile, `earth-underwater`, `orbital-station` and `sky-island` have no integrated atmosphere O₂ supply fixture (`supply_total = 0`, `demand_total = 0.000005` from bio-lab transport models), and uncrewed `satellite-platform` records `14` `not_assessed` entries (`status = no_assessed_values`).
3. **Site physics governs `applicability` (`not_applicable` vs `not_assessed`).** Repositories declare `applicable`, `limited_envelope` or `not_applicable` per site:
   - Open-air rotorcraft repositories (`follow-me-drone-agent`, `aerial-workload-study`) are **`not_applicable`** on vacuum `moon-subsurface`, submerged `earth-underwater`, and uncrewed microgravity `satellite-platform` (`0` drone supply, `0` drone demand), while remaining `limited_envelope` on pressurized indoor corridors (`mars-subsurface`), ducted free-flyer scope (`orbital-station`) or high-altitude flight (`sky-island`).
   - On uncrewed `satellite-platform`, **11 of 14 repositories** are marked **`not_applicable`**—including controlled-environment farming (`rural-florida-agriculture`), resident STEM training (`uniStemCourseSimulators`), subsurface construction (`open-construction-equipment`), bio-lab wet-lab runs, aerial drones and the three evidence-only/dimensionless repositories—leaving only `3` `limited_envelope` repositories (`habitat-resource-sandbox`, `humanoid-robotics`, `regen-workbench`).
4. **Diagnostic module scaling exposes single-module mismatch without sizing hardware.** Because `habitat-resource-sandbox` models a single habitat utility module and a miniature 3-level bunker consumer fixture (`2.0 m × 1.5 m × 3 = 9 m²`) while farm, fabrication and 24-resident demand totals reflect multi-zone settlement loads, the hub report computes a diagnostic ceiling ratio:

> diagnostic modules needed = `ceil(demand_total / supply_total)` when `demand_total > 0` and `supply_total > 0`; `0` when `demand_total = 0`; and `n/a` when `demand_total > 0` and `supply_total = 0`.

## Seven-site comparative summary

The two vendored tables—[settlement-002-site-summary.csv](../labs/settlement-002-site-summary.csv) (`945` bytes, SHA-256 `69d83fcdc2fd104a902ecb43b885813c4e6a98acb0128f0215e8840536a3f9e5`) and [settlement-002-multisite-balance.csv](../labs/settlement-002-multisite-balance.csv) (`6556` bytes, SHA-256 `69cc79ec72242a33ae59ce1be3ca4ec757ac9fb83f8facecf94d3d624debc133`)—are served byte-exact alongside the worksheet `labs/settlement-002-multisite-balance.md`:

| Site | Tier | App / Lim / N/A | Deficits / Surpluses / Unassessed | Electricity net (kWh/d) | Water net (L/d) | Crew net (h/d) | Robot net (h/d) | Drone net (min/d) | Food net (kcal/d) |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `earth-subsurface` | `priority_integrated` | 14 / 0 / 0 | 6 / 3 / 0 | -844.650014 | -168.8884 | 93.400476 | 3.511674 | -60 | -40536.706849 |
| `moon-subsurface` | `priority_integrated` | 2 / 10 / 2 | 5 / 4 / 0 | -835.379466 | -168.3692 | 98.918809 | 2.087418 | 0 | -41382.706849 |
| `mars-subsurface` | `priority_integrated` | 2 / 12 / 0 | 7 / 2 / 0 | -835.206642 | -168.3692 | 98.376666 | 2.902219 | -28.5 | -41382.706849 |
| `earth-underwater` | `comparative_exploration` | 0 / 12 / 2 | 6 / 3 / 0 | -485.267786 | -156.4442 | 106.376667 | 3.998598 | 0 | -47091.353425 |
| `orbital-station` | `comparative_exploration` | 0 / 14 / 0 | 7 / 2 / 0 | -214.036569 | -56.8817 | 108.726667 | 1.888496 | -20 | -49945.676712 |
| `satellite-platform` | `comparative_exploration` | 0 / 3 / 11 | 2 / 6 / 1 | -6.24 | -50.4 | 0 | 1 | 0 | 0 |
| `sky-island` | `comparative_exploration` | 2 / 12 / 0 | 7 / 2 / 0 | -240.253151 | -72.4817 | 103.776667 | 4.123598 | -30 | -49945.676712 |

## Oxygen sign flip and diagnostic module-scaling ceilings

| Site | `oxygen_kg_per_day` supply | `oxygen_kg_per_day` demand | `oxygen_kg_per_day` net | `oxygen_kg_per_day` status | Electricity modules | Water modules | Floor modules |
| --- | ---: | ---: | ---: | --- | ---: | ---: | ---: |
| `earth-subsurface` | 2.3 | 1.68001 | 0.61999 | `surplus_or_balanced` | 7 | 5 | 93 |
| `moon-subsurface` | 2.3 | 2.100005 | 0.199995 | `surplus_or_balanced` | 8 | 5 | 49 |
| `mars-subsurface` | 1.65 | 1.680005 | -0.030005 | `deficit` | 8 | 5 | 52 |
| `earth-underwater` | 0 | 0.000005 | -0.000005 | `deficit` | 5 | 2 | n/a |
| `orbital-station` | 0 | 0.000005 | -0.000005 | `deficit` | 4 | 2 | n/a |
| `satellite-platform` | 0 | 0 | 0 | `no_assessed_values` | 2 | 4 | 0 |
| `sky-island` | 0 | 0.000005 | -0.000005 | `deficit` | 6 | 2 | n/a |

## Worked examples

1. **Verifying the Mars oxygen deficit.** On `mars-subsurface`, `oxygen_kg_per_day` has `supply_total = 1.65` and `demand_total = 1.680005`, so `net = 1.65 − 1.680005 = −0.030005 kg/day` (`status = deficit`). By contrast, `earth-subsurface` (`2.3 − 1.68001 = +0.61999 kg/day`) and `moon-subsurface` (`2.3 − 2.100005 = +0.199995 kg/day`) are `surplus_or_balanced`, and `satellite-platform` has `derived_count = 0`, `declared_assumption_count = 0`, `not_assessed_count = 14`, so its status is `no_assessed_values` rather than balanced.
2. **Reading the crew-hours surplus on crewed sites.** On `earth-subsurface`, `crew_hours_per_day` records `supply_total = 144` (`24 residents × 6.0 h/day`, `declared_assumption`) and `demand_total = 50.599524`, giving `net = 144 − 50.599524 = +93.400476 crew-hours/day` (`surplus_or_balanced`). Every one of the six crewed sites stays in surplus (`+93.400476` to `+108.726667` h/day), whereas uncrewed `satellite-platform` records `0 − 0 = 0`.
3. **Computing diagnostic single-module scaling ceilings.** On `mars-subsurface`, electrical supply is `120 kWh/day` and demand is `955.206642 kWh/day`, so `ceil(955.206642 / 120) = ceil(7.960055...) = 8` electrical supply modules (never truncated to `7`). On `earth-subsurface`, floor area demand is `836 m²` against a single `9 m²` miniature bunker fixture, giving `ceil(836 / 9) = ceil(92.888...) = 93` modules; on `earth-underwater`, `orbital-station` and `sky-island`, standalone exploration fixtures do not model floor area (`supply_total = 0`, `demand_total > 0`), so floor modules are reported honestly as `n/a` rather than imputed.
4. **Checking repository applicability totals.** Across all 7 sites, `applicable_repos + limited_repos + not_applicable_repos = 14`. On `earth-subsurface` the split is `14 / 0 / 0`; on `moon-subsurface` and `earth-underwater` `2` open-air drone repositories are `not_applicable` (`2 / 10 / 2` and `0 / 12 / 2`); and on uncrewed `satellite-platform` `0 / 3 / 11` reflects `11` repositories whose physical or resident-crew scope does not apply to an uncrewed platform.

## Reporting and boundaries

Report each site and resource separately with its tier, applicability counts, `supply_total`, `demand_total`, `net`, assessed counts, `not_assessed_count` and `status`. The 63 site-resource rows and 7 site summary rows are not independent replicates and cannot be pooled into a single score. Illustrative caloric food bands (`food_kcal_per_day` supply and `24 × 2200 = 52800 kcal/day` reference dietary demand) are `declared_assumption` values, not agronomic yield forecasts or nutrition plans, and diagnostic module ceilings (`ceil(demand / supply)`) do not design hardware, resolve `BG-001..015`, unlock `deep-space-ship` or assess sustainability (`sustainability: not_assessed`). All linked owner repositories (`habitat-resource-sandbox`, `rural-florida-agriculture`, `open-construction-equipment`, `base-editing-evidence` and sibling portfolio projects) remain personal hobby and learning prototypes; [MIT OCW 1.040](https://ocw.mit.edu/courses/1-040-project-management-spring-2004/pages/syllabus/), [MIT OCW 1.74](https://ocw.mit.edu/courses/1-74-land-water-food-and-climate-fall-2020/pages/syllabus) and [NASA ECLSS](https://www.nasa.gov/reference/environmental-control-and-life-support-systems-eclss) remain link-only comparators.

## Cross-checks

The [settlement resource balance and cross-zone dependencies lesson](#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-16) introduces single-site `settlement-001` non-imputed `not_assessed` accounting and participation classes, and the [construction gates and staged build evidence lesson](#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-15) explains why `BG-001..015` stay `UNRESOLVED` regardless of arithmetic balance or module counts.
