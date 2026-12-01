# Settlement resource balance and cross-zone dependencies

**Status:** Original lesson in partial version 0.9.0; unreviewed and formative-only. All quantities, zones, participation classes and service edges below come from the synthetic, AI-assisted `settlement-001` learning scenario (`earth-subsurface`, 30 synthetic days, 24 reference residents). `BG-001..015` remain `UNRESOLVED` and `sustainability` remains `not_assessed`. This is descriptive cross-zone bookkeeping, not a life-support design, an engineering feasibility review, a sustainability assessment or an authorization to build or operate anything.

## Learning objectives

1. Read `supply_total`, `demand_total`, `net` and `status` across the nine canonical resources in a synthetic settlement balance table, classifying deficits, surpluses and fully unassessed resources.
2. Count `derived`, `declared_assumption` and `not_assessed` entries across contributors and explain why unassessed entries are recorded explicitly and never imputed into numeric totals.
3. Distinguish operational repositories from evidence-only or dimensionless-model repositories whose all-`not_assessed` entries are by design, and state why a synthetic settlement balance does not resolve `BG-001..015` or assess sustainability.

## Why a settlement balance separates arithmetic, gaps and scope

When ten synthetic zones and fourteen repositories report daily resource ledgers under one shared contract (`examples/settlement-001/scenario.json`, SHA-256 `7f0afd3e4553a3ba2560fba8256aba6ba68c4c8fb0c75b495e51cb2317f73e00`), three different questions must stay visibly separate:

1. **Assessed balance arithmetic:** Among entries that carry a finite numeric `derived` value or an explicit `declared_assumption`, what is `net = supply_total − demand_total`?
2. **Unassessed entries (`not_assessed`):** Which repositories emitted `value: null` because a physical quantity is outside their model or lacks a grounded conversion factor? Those entries are counted in `not_assessed_count` and are **never imputed** or coerced to zero.
3. **Participation class (scope boundary vs operational gap):** Why did a repository emit `not_assessed`? Eleven participating repositories are **`operational`** (they model synthetic equipment, habitat utilities, farm loads, robotics, drone surveys, bio-lab runs, research desk workloads or courseware training). Three participating repositories are **`evidence_or_dimensionless_only`**: `artificial-womb-models`, `base-editing-evidence` and `iris-color-without-contacts`. They emit all nine physical resources as `not_assessed` **by design** because they are evidence-auditing or dimensionless research models rather than facility energy/mass ledgers; their `not_assessed` entries are intentional scope boundaries, not operational data gaps.

## Declared balance model

> net = supply_total − demand_total (computed strictly over assessed `derived` and `declared_assumption` entries; `not_assessed` entries with `value: null` are excluded from sums and counted explicitly).

> status = `no_assessed_values` when `derived_count + declared_assumption_count = 0`; else `deficit` when `net < 0`; else `surplus_or_balanced` when `net ≥ 0`.

> operational `not_assessed` count = total `not_assessed_count` − 3 (subtracting the three `evidence_or_dimensionless_only` repositories that emit `not_assessed` on every resource by design).

The model evaluates one synthetic daily steady-state snapshot across 14 repositories and 10 zones. It does not simulate transient outages, storage dispatch, thermal coupling, human metabolism, clinical validation or physical build readiness, and its nine resource rows are not independent replicates.

## Fields in `settlement-001-balance.csv`

| Field | Meaning and use |
| --- | --- |
| `resource` | One of the nine canonical daily resource names in `examples/settlement-001/scenario.json` |
| `supply_total` | Sum of assessed numeric `supply` entries (`derived` + `declared_assumption`) |
| `demand_total` | Sum of assessed numeric `demand` entries (`derived` + `declared_assumption`) |
| `net` | `supply_total − demand_total` across assessed numeric entries only |
| `derived_count` | Count of numeric entries derived directly from repository fixtures |
| `declared_assumption_count` | Count of numeric entries computed with explicit synthetic assumptions |
| `not_assessed_count` | Count of `not_assessed` (`null`) entries across the 14 repositories; never imputed |
| `status` | `deficit`, `surplus_or_balanced`, or `no_assessed_values` |
| `has_unassessed_gaps` | `true` whenever `not_assessed_count > 0` (`true` for every row here) |

## Nine-resource synthetic balance (`earth-subsurface`)

The machine-readable table [settlement-001-balance.csv](../labs/settlement-001-balance.csv) (vendored byte-exact from the synthetic `settlement-001` portfolio balance, SHA-256 `1f316d2cb7da83cb782042406801cd2b065cad6a9f2cc16baf88fc4cb5bbc594`) is served as a learner resource alongside the worksheet `labs/settlement-001-balance.md`:

| Resource | Supply | Demand | Net | Derived | Assumed | `not_assessed` | Status |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `electricity_kwh_per_day` | 144 | 982.747419 | -838.747419 | 5 | 6 | 4 | `deficit` |
| `water_l_per_day` | 48 | 216.8884 | -168.8884 | 3 | 1 | 11 | `deficit` |
| `floor_area_m2` | 9 | 812 | -803 | 3 | 0 | 11 | `deficit` |
| `crew_hours_per_day` | 0 | 42.791191 | -42.791191 | 5 | 4 | 5 | `deficit` |
| `robot_hours_per_day` | 7.671429 | 4.159755 | 3.511674 | 4 | 1 | 9 | `surplus_or_balanced` |
| `drone_flight_minutes_per_day` | 1.5 | 180 | -178.5 | 2 | 0 | 12 | `deficit` |
| `oxygen_kg_per_day` | 2.3 | 1.68001 | 0.61999 | 3 | 0 | 12 | `surplus_or_balanced` |
| `consumables_kg_per_day` | 0 | 0.023543 | -0.023543 | 1 | 0 | 13 | `deficit` |
| `food_kcal_per_day` | 0 | 0 | 0 | 0 | 0 | 14 | `no_assessed_values` |

## Worked examples

1. **Classifying the nine resources.** Checking `net` and `status` row by row gives **6 deficits** (`electricity_kwh_per_day`, `water_l_per_day`, `floor_area_m2`, `crew_hours_per_day`, `drone_flight_minutes_per_day`, `consumables_kg_per_day`), **2 surpluses** (`robot_hours_per_day` at `7.671429 − 4.159755 = +3.511674` and `oxygen_kg_per_day` at `2.3 − 1.68001 = +0.61999`), and **1 fully unassessed resource** (`food_kcal_per_day`, `no_assessed_values`).
2. **Reading electricity and water deficits.** For `electricity_kwh_per_day`, `net = 144 − 982.747419 = −838.747419 kWh/day` (combining 5 `derived` entries and 6 `declared_assumption` entries; note that a repository such as `habitat-resource-sandbox` can contribute both a supply row and a demand row). For `water_l_per_day`, `net = 48 − 216.8884 = −168.8884 L/day`.
3. **Why `food_kcal_per_day` is not balanced at zero.** Its row shows `supply_total = 0`, `demand_total = 0` and `net = 0` only because `derived_count = 0` and `declared_assumption_count = 0` while `not_assessed_count = 14`. Zero assessed entries means missing numeric conversion models (for example, kcal/kg food conversions are not imputed), never zero resident caloric demand and never a balanced food supply.
4. **Separating operational gaps from evidence-only scope.** Across all nine rows there are `4 + 11 + 11 + 5 + 9 + 12 + 12 + 13 + 14 = 91` `not_assessed` entries, of which `3 × 9 = 27` come from the three `evidence_or_dimensionless_only` repositories (`artificial-womb-models`, `base-editing-evidence`, `iris-color-without-contacts`) by design. On `electricity_kwh_per_day`, `4` total `not_assessed` entries decompose into `3` evidence/dimensionless-only entries plus `4 − 3 = 1` operational `not_assessed` entry (`aerial-workload-study`).

## Participation classes and cross-zone dependencies

- **Operational repositories (11):** `aerial-workload-study`, `bioprinting-workbench`, `follow-me-drone-agent`, `habitat-resource-sandbox`, `humanoid-robotics`, `open-construction-equipment`, `organoid-oxygen-lab`, `organoid-phenotyping`, `regen-workbench`, `rural-florida-agriculture`, `uniStemCourseSimulators`.
- **Evidence or dimensionless only repositories (3):** `artificial-womb-models`, `base-editing-evidence`, `iris-color-without-contacts`.
- **Cross-zone service graph:** Across the ten declared zones (`life-support`, `farm`, `fabrication-yard`, `robotics-bay`, `drone-ops`, `bio-lab`, `gene-editing-evidence`, `medical-research`, `neonatal-support-research`, `training-center`), all 17 canonical services have at least one declared provider and at least one declared consumer (`0` unmet needs, `0` unused provides). That service closure is a contract-wiring property only: it does not close physical resource deficits, resolve `BG-001..015`, or assess sustainability.

## Reporting and boundaries

Report each resource with its `supply_total`, `demand_total`, `net`, assessed counts (`derived` and `declared_assumption`), `not_assessed_count` and `status` rather than collapsing unlike units or imputing missing conversions. Do not treat the nine rows as independent replicates or pool deficits and surpluses into a single readiness score. Positive synthetic net values on `robot_hours_per_day` and `oxygen_kg_per_day` reflect single-module fixtures rather than a 24-resident life-support proof. `BG-001..015` remain `UNRESOLVED`, `sustainability` remains `not_assessed`, and all linked owner projects (`habitat-resource-sandbox`, `rural-florida-agriculture`, `open-construction-equipment`, `base-editing-evidence` and sibling portfolio repositories) are personal hobby and learning prototypes; [MIT OCW 1.040](https://ocw.mit.edu/courses/1-040-project-management-spring-2004/pages/syllabus/), [MIT OCW 1.74](https://ocw.mit.edu/courses/1-74-land-water-food-and-climate-fall-2020/pages/syllabus) and [NASA ECLSS](https://www.nasa.gov/reference/environmental-control-and-life-support-systems-eclss) remain link-only comparators.

## Cross-checks

The [cross-ledger reconciliation lab](#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-13) introduces keeping unlike clocks and ledgers separate without imputing missing entries, and the [construction gates and staged build evidence lesson](#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-15) explains why `BG-001..015` stay `UNRESOLVED` even when dependency arithmetic closes.
