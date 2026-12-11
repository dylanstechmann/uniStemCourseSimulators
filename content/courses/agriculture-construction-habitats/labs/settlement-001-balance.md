# Settlement-001 resource balance lab

**Status:** Original zero-point lab worksheet in partial version 0.9.0; unreviewed and formative-only. The vendored table [settlement-001-balance.csv](settlement-001-balance.csv) (690 bytes, SHA-256 `1f316d2cb7da83cb782042406801cd2b065cad6a9f2cc16baf88fc4cb5bbc594`) is an AI-assisted synthetic hobby/learning balance ledger from `settlement-001` (`examples/settlement-001/scenario.json`, SHA-256 `7f0afd3e4553a3ba2560fba8256aba6ba68c4c8fb0c75b495e51cb2317f73e00`). `BG-001..015` remain `UNRESOLVED` and `sustainability` remains `not_assessed`.

## What this lab checks

The [settlement resource balance and cross-zone dependencies lesson](../modules/11-settlement-resource-balance-and-cross-zone-dependencies.md) distinguishes assessed arithmetic, explicit `not_assessed` accounting and repository participation classes. This worksheet walks row by row through [settlement-001-balance.csv](settlement-001-balance.csv) so every `net` value, status classification and `not_assessed` decomposition is checked independently; `not_assessed` entries are counted explicitly and never imputed.

## Replay steps

1. Work from a preserved copy of `settlement-001-balance.csv` and verify its SHA-256 digest (`1f316d2cb7da83cb782042406801cd2b065cad6a9f2cc16baf88fc4cb5bbc594`) before editing anything.
2. For each of the nine canonical resources, recompute `net = supply_total − demand_total` using exact decimal arithmetic and verify it matches the `net` column.
3. Verify the `status` column rule:
   - `no_assessed_values` when `derived_count + declared_assumption_count == 0`,
   - `deficit` when assessed count `> 0` and `net < 0`,
   - `surplus_or_balanced` when assessed count `> 0` and `net ≥ 0`.
4. Count the rows in each status category: confirm **6 deficits**, **2 surpluses** and **1 fully unassessed resource** (`food_kcal_per_day`).
5. Sum `not_assessed_count` across all nine rows (`91` total entries) and separate the `3 × 9 = 27` by-design entries from the three `evidence_or_dimensionless_only` repositories (`artificial-womb-models`, `base-editing-evidence`, `iris-color-without-contacts`) from operational `not_assessed` entries (`not_assessed_count − 3` per resource, `64` operational entries total).
6. Report every row with its units, assessed counts, unassessed count and open gates (`BG-001..015` `UNRESOLVED`, `sustainability: not_assessed`).

## Self-check table

| Resource | Supply | Demand | Net | Assessed (`derived` + `assumed`) | Total `not_assessed` | Operational `not_assessed` (`− 3`) | Status |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `electricity_kwh_per_day` | 144 | 982.747419 | -838.747419 | 11 | 4 | 1 | `deficit` |
| `water_l_per_day` | 48 | 216.8884 | -168.8884 | 4 | 11 | 8 | `deficit` |
| `floor_area_m2` | 9 | 812 | -803 | 3 | 11 | 8 | `deficit` |
| `crew_hours_per_day` | 0 | 42.791191 | -42.791191 | 9 | 5 | 2 | `deficit` |
| `robot_hours_per_day` | 7.671429 | 4.159755 | 3.511674 | 5 | 9 | 6 | `surplus_or_balanced` |
| `drone_flight_minutes_per_day` | 1.5 | 180 | -178.5 | 2 | 12 | 9 | `deficit` |
| `oxygen_kg_per_day` | 2.3 | 1.68001 | 0.61999 | 3 | 12 | 9 | `surplus_or_balanced` |
| `consumables_kg_per_day` | 0 | 0.023543 | -0.023543 | 1 | 13 | 10 | `deficit` |
| `food_kcal_per_day` | 0 | 0 | 0 | 0 | 14 | 11 | `no_assessed_values` |

## Common mistakes

- Reading `food_kcal_per_day` (`supply_total = 0`, `demand_total = 0`, `net = 0`) as balanced or zero caloric need instead of checking `not_assessed_count = 14` and `status = no_assessed_values`.
- Imputing missing `not_assessed` entries as zero or inventing unverified conversion factors (such as kcal/kg or unmeasured facility floor area).
- Counting the three `evidence_or_dimensionless_only` repositories (`artificial-womb-models`, `base-editing-evidence`, `iris-color-without-contacts`) as operational data gaps when their all-`not_assessed` physical entries are intentional scope boundaries.
- Treating positive synthetic net numbers on `robot_hours_per_day` or `oxygen_kg_per_day`, or `0` unmet service needs, as habitability, sustainability or construction authorization.

## Scope and boundaries

This worksheet checks synthetic balance arithmetic across one illustrative 30-day `earth-subsurface` snapshot (`24` reference residents, `14` repositories, `10` zones). The nine rows are not independent replicates and cannot be pooled into a single readiness score. `BG-001..015` remain `UNRESOLVED`, `sustainability` remains `not_assessed`, and the package remains partial, unreviewed and formative-only.
