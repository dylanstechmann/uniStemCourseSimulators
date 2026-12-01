# Settlement-002 multi-site bottlenecks lab

**Status:** Original zero-point lab worksheet in partial version 0.10.0; unreviewed and formative-only. The vendored tables [settlement-002-site-summary.csv](settlement-002-site-summary.csv) (`945` bytes, SHA-256 `69d83fcdc2fd104a902ecb43b885813c4e6a98acb0128f0215e8840536a3f9e5`) and [settlement-002-multisite-balance.csv](settlement-002-multisite-balance.csv) (`6556` bytes, SHA-256 `69cc79ec72242a33ae59ce1be3ca4ec757ac9fb83f8facecf94d3d624debc133`) are AI-assisted synthetic hobby/learning balance ledgers from `settlement-002` (`examples/settlement-002/scenario.json`, SHA-256 `6ea84242c01b3dfdb44ce62723e6de99651c0ccab531f7f120cfd0ea1b35e9ea`; hub commit `2feab69d06a23e8ac1e15c232879393cad516d17`). Integrated `deep-space-ship` remains `deferred`, `BG-001..015` remain `UNRESOLVED` and `sustainability` remains `not_assessed`.

## What this lab checks

The [multi-site settlement bottlenecks lesson](../modules/12-multi-site-settlement-bottlenecks.md) compares seven modeled environments—three priority subsurface profiles and four comparative exploration sites—across nine canonical daily resources and fourteen repositories. This worksheet walks through both CSVs so every `net` value, status classification, applicability split, oxygen sign flip, crew-hours surplus and diagnostic module ceiling is checked independently; `not_assessed` entries are counted explicitly and never imputed.

## Replay steps

1. Work from preserved copies of `settlement-002-site-summary.csv` and `settlement-002-multisite-balance.csv` and verify both SHA-256 digests (`69d83fcdc2fd104a902ecb43b885813c4e6a98acb0128f0215e8840536a3f9e5` and `69cc79ec72242a33ae59ce1be3ca4ec757ac9fb83f8facecf94d3d624debc133`) before editing anything.
2. Across all **63** rows (`7 sites × 9 resources`) in `settlement-002-multisite-balance.csv`, recompute `net = supply_total − demand_total` with exact decimal arithmetic and verify the `status` rule (`no_assessed_values` when `derived_count + declared_assumption_count == 0`; else `deficit` when `net < 0`; else `surplus_or_balanced`).
3. Roll the 63 detail rows up to the 7 rows of `settlement-002-site-summary.csv`: confirm `deficit_count + surplus_count + unassessed_resource_count == 9` and `applicable_repos + limited_repos + not_applicable_repos == 14` on every site, and verify each site's net columns match the detail table exactly.
4. Trace `crew_hours_per_day` across all seven sites: confirm that the declared `144` crew-hours/day supply flips all six crewed sites to `surplus_or_balanced` (`+93.400476` on `earth-subsurface` through `+108.726667` on `orbital-station`), while uncrewed `satellite-platform` records `0 − 0 = 0`.
5. Trace `oxygen_kg_per_day` across all seven sites: confirm positive net on `earth-subsurface` (`+0.61999`) and `moon-subsurface` (`+0.199995`), the sign flip to `deficit` on `mars-subsurface` (`−0.030005`), tiny un-supplied bio-lab demand (`−0.000005`) on `earth-underwater`, `orbital-station` and `sky-island`, and `no_assessed_values` (`14` `not_assessed`) on `satellite-platform`.
6. Recompute diagnostic single-module scaling ceilings `ceil(demand_total / supply_total)` for `electricity_kwh_per_day`, `water_l_per_day` and `floor_area_m2` across all seven sites, recording `0` when demand is `0` and `n/a` when demand is positive while single-module supply is `0`.

## Self-check table (7 sites)

| Site | App / Lim / N/A | Def / Sur / Unass | `crew_hours_per_day` net | `oxygen_kg_per_day` net | `oxygen_kg_per_day` status | Elec mods | Water mods | Floor mods |
| --- | --- | --- | ---: | ---: | --- | ---: | ---: | ---: |
| `earth-subsurface` | 14 / 0 / 0 | 6 / 3 / 0 | 93.400476 | 0.61999 | `surplus_or_balanced` | 7 | 5 | 93 |
| `moon-subsurface` | 2 / 10 / 2 | 5 / 4 / 0 | 98.918809 | 0.199995 | `surplus_or_balanced` | 8 | 5 | 49 |
| `mars-subsurface` | 2 / 12 / 0 | 7 / 2 / 0 | 98.376666 | -0.030005 | `deficit` | 8 | 5 | 52 |
| `earth-underwater` | 0 / 12 / 2 | 6 / 3 / 0 | 106.376667 | -0.000005 | `deficit` | 5 | 2 | n/a |
| `orbital-station` | 0 / 14 / 0 | 7 / 2 / 0 | 108.726667 | -0.000005 | `deficit` | 4 | 2 | n/a |
| `satellite-platform` | 0 / 3 / 11 | 2 / 6 / 1 | 0 | 0 | `no_assessed_values` | 2 | 4 | 0 |
| `sky-island` | 2 / 12 / 0 | 7 / 2 / 0 | 103.776667 | -0.000005 | `deficit` | 6 | 2 | n/a |

## Common mistakes

- Truncating instead of taking the ceiling in `ceil(demand_total / supply_total)` (for example reporting `7` instead of `8` electrical modules for `mars-subsurface` where `955.206642 / 120 = 7.960055...`).
- Reading `satellite-platform`'s `oxygen_kg_per_day` row (`0 / 0 / 0`, `not_assessed_count = 14`, `status = no_assessed_values`) as balanced instead of unassessed, or confusing `not_applicable` environment boundaries (`11` repos on `satellite-platform`; `2` drone repos on `moon-subsurface` and `earth-underwater`) with missing data.
- Treating `ceil(836 / 9) = 93` floor modules, illustrative caloric bands (`52800 kcal/day` demand), or crew-hour surpluses as physical engineering sizing, sustainability proof or `BG-001..015` authorization.
- Forgetting that `deep-space-ship` is explicitly `deferred` rather than one of the seven modeled sites.

## Scope and boundaries

This worksheet checks synthetic balance arithmetic across seven illustrative 30-day comparative site fixtures (`24` reference residents on crewed sites, `14` repositories, `10` zones). The 63 site-resource rows and 7 site summary rows are not independent replicates and cannot be pooled into a single readiness or site-ranking score. `BG-001..015` remain `UNRESOLVED`, integrated `deep-space-ship` remains `deferred`, `sustainability` remains `not_assessed`, and the package remains partial, unreviewed and formative-only.
