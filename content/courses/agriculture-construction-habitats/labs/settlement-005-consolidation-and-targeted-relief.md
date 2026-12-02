# Settlement-005 portfolio consolidation, targeted 3-site fleet relief & energy-thermal overlay lab

**Status:** Original zero-point lab worksheet in partial version 0.13.0; unreviewed and formative-only. The three vendored tables [settlement-005-site-summary.csv](settlement-005-site-summary.csv) (`1841` bytes, SHA-256 `e81a89b9531c046f522dccbdb310d5dde5e80d1d0f9692a23ff97f3fc81e0c98`), [settlement-005-counterfactual-cap-inc.csv](settlement-005-counterfactual-cap-inc.csv) (`9175` bytes, SHA-256 `2bdaa2ff855fbb68b980bcdedbb961bbfa1a27d60372391f6ccf218fec711ba4`) and [settlement-005-energy-thermal-overlay.csv](settlement-005-energy-thermal-overlay.csv) (`4311` bytes, SHA-256 `ddea3d440b0652ba734f93030590a1f3311d415f5f1f3940abb4d1ea7c190df3`) are AI-assisted synthetic hobby/learning outputs from `settlement-005` (`examples/settlement-005/scenario.json`, SHA-256 `0be359efe13d7fd471f9e825d8a384507638dda0080895e984ff94ad61611217`; hub Phase 3 commit `77cce813e8e77cc1556fadc1c169bbdbab8464cf`; 14 active repositories, 6 read-only retired repositories, 9 sites, 270 `(task, site)` units). `physical_flight_ready=false`, `habitability_assessed=false`, `counterfactual_simulation_only=true`, `readiness=R0`, `physical_operation_authorized=false`, `sterile_fluid_path=false`, `BG-001..015` remain `UNRESOLVED`, `G0`–`G7` remain `not_met`, and `sustainability` remains `not_assessed`.

## What this lab checks

The [portfolio consolidation, targeted 3-site fleet relief and microgrid stress lesson](../modules/15-portfolio-consolidation-targeted-relief-and-microgrid-stress.md) joins the 14-repo 9-site baseline (`718.152354` h/wk) and dual `settlement-002` crosscheck (`9` rows) with the four-scenario counterfactual `CAP-INC` replay (`40` rows) and the site-specific energy-thermal overlay (`10` rows). This worksheet guides independent verification of every sum, saturation flag, `64.29%` targeted charging saving, `48` h/wk fabrication-bay displacement, Florida wet-season compound midday share, and 14-repo `deep-space-ship` Ledger 1/2/4 sensitivity delta.

## Replay steps

1. Work from preserved copies of all three CSVs and verify their exact byte lengths and SHA-256 digests (`e81a89b9531c046f522dccbdb310d5dde5e80d1d0f9692a23ff97f3fc81e0c98`, `2bdaa2ff855fbb68b980bcdedbb961bbfa1a27d60372391f6ccf218fec711ba4`, `ddea3d440b0652ba734f93030590a1f3311d415f5f1f3940abb4d1ea7c190df3`). Also verify that all 17 prior course CSVs and frozen Phase-2 `examples/settlement-005/operations-contribution.json` (`12562` bytes, SHA-256 `f5844d019219c004a1c415730a5aae2612784c18655136823074d26c43857fde`) remain byte-untouched.
2. In `settlement-005-site-summary.csv` (9 site rows), check exact closure on every row (`total_demand_hours == automated_hours + crew_hours + unallocated_hours`, `crew_hours == s2_or_lower_crew_and_unallocated_hours + s3_crew_hours`, `unallocated_hours == 0`) and sum across all 9 sites:
   - `270` `(task, site)` units; `718.152354` h/wk total demand (`347.652354` automated, `370.5` crew [`219.5` `<= S2` + `151` `S3` floor], `48.41%` automation); `48.152354` h/wk baseline `fabrication_bay`.
   - Dual `settlement-002` crosscheck: under `settlement_002_frozen_crosscheck_status`, `earth-subsurface` and `orbital-station` remain `exceeds_settlement_002_surplus`; under `settlement_002_adjusted_14_repo_status`, **all `7/7` modeled baseline sites** clear `within_active_14_repo_adjusted_surplus` (while `earth-surface-rural-florida` and `deep-space-ship` stay `no_baseline`).
3. In `settlement-005-counterfactual-cap-inc.csv` (4 scenarios × 10 rows = 40 rows), confirm every row stamps `counterfactual_simulation_only=true`, `readiness=R0`, `physical_operation_authorized=false`, `sterile_fluid_path=false`, `gates_status=BG-001..015 UNRESOLVED`, and reconcile all four `PORTFOLIO_TOTAL` rows against the sum of the 9 site rows:
   - `baseline_r0`: `48.41%` (`0.484093`), `0` saturated, `108.5 / 300.38001` humanoid h/wk, `48.152354` fab-bay h/wk, `600.76002 / 217` Pocket Pal kWh/wk.
   - `post_cap_inc_same_fleet`: `75.66%` (`0.75657`), **3 saturated sites** (`moon-subsurface` `5.794997` + `mars-subsurface` `2.524996` + `orbital-station` `15.5` = `23.819993` h/wk `<= S2` overflow), `195.680007` crew h/wk freed, `80.652354` fab-bay h/wk.
   - `post_cap_inc_targeted_fleet_relief`: adds **`+105` h/wk (`+210` kWh/wk)** only on the 3 saturated sites (`+42` moon, `+42` mars, `+21` orbital) → **`78.97%` (`0.789738`)**, **`0` saturated**, **`0` `<= S2` overflow**, exact **`151` h/wk `S3` floor**, **`219.5` crew h/wk freed**, `77.652354` fab-bay h/wk, `810.76002 / 597` kWh/wk.
   - `post_cap_inc_full_fleet_relief`: adds **`+294` h/wk (`+588` kWh/wk)** across 8 sites → identical `78.97%`, `0` overflow, `151` `S3` floor and `219.5` crew h/wk freed, while displacing **`77.652354 − 29.652354 = 48` h/wk** from `fabrication_bay` to `humanoid` and consuming `693 − 597 = 96` extra allocated kWh/wk (`1188.76002 − 810.76002 = 378` kWh/wk = `64.29%` extra capacity charging).
4. In `settlement-005-energy-thermal-overlay.csv` (10 rows), verify:
   - On `earth-surface-rural-florida`, seasonal solar is `444 / 355.2 / 488.4` kWh/d, curtailed solar is `170.2 / 78 / 217.4` kWh/d, OCE workshop reference is `5.65` kWh/d, and 5-repo compound midday load is `31.351548` kWh/d base (`40.19%` of `78` kWh/d wet curtailed; `46.648452` kWh/d headroom) vs `43.351548` kWh/d `+1` Pocket Pal (`55.58%`; `34.648452` kWh/d headroom).
   - On `deep-space-ship`, Ledger 1 primary heat falls `15.651524 → 15.360326` kW (`−0.291198` kW; `50 m^2` margins `+1.669442` at `50 K`, `−2.171351` at `200 K`, `−6.310997` at `240 K`), Ledger 4 augmented heat falls `18.661022 → 18.367228` kW (`−0.293794` kW; margins remain negative at `−1.337461`, `−5.178254` and `−9.317899` kW), and Ledger 2 water throughput falls `186.4817 → 185.9625` L/d (`−0.5192` L/d) while transit endurance stays O2-limited at `238.095238` days.
   - On `PORTFOLIO_TOTAL`, verify that ONLY Pocket Pal charging columns (`600.76002`, `810.76002`, `1188.76002`, `217`, `543.360014`, `597`, `693`, `378`, `96`) are populated, while incompatible site-specific electrical/solar/thermal columns stay blank.

## Self-check summary

| Quantity | Value | Status / Boundary |
| --- | --- | --- |
| 14-repo portfolio baseline (`baseline_r0`) | `718.152354` h/wk (`270` units, `48.41%` auto, `151` `S3` floor) | `0` dangling retired deps; `7/7` dual `s002` adjusted surplus cleared |
| Targeted 3-site vs full 8-site capacity charging | `+210` vs `+588` kWh/wk → saves **`378` kWh/wk (`64.29%`)** | Clears `0` overflow (`151` `S3` floor) with `0` lost crew relief |
| Allocated charging & workshop displacement avoided | Saves **`96` kWh/wk** alloc & **`48` h/wk** `fabrication_bay` shift | Preserves unified 14-repo spares (`WO-LS-001` restored to `5.25` h/wk) |
| Florida wet-season compound midday share (`78` kWh/d) | `31.351548` (`40.19%`) base vs `43.351548` (`55.58%`) `+1` Pocket Pal | Targeted relief adds `0` Pocket Pal units in Florida |
| `deep-space-ship` 14-repo Ledger 1 / 2 / 4 delta | `−0.291198` kW primary, `−0.293794` kW aug, `−0.5192` L/d water | `50 K` `+L4` margin `−1.337461` kW; O2-limited `238.095238` d; `physical_flight_ready=false` |

## Common mistakes

- Summing site-specific electrical deficits, Florida curtailed solar and `deep-space-ship` thermal loads across rows instead of restricting `PORTFOLIO_TOTAL` strictly to Pocket Pal charging.
- Treating full 8-site relief (`+294` h/wk) as superior to targeted 3-site relief (`+105` h/wk) despite identical `219.5` h/wk crew relief, `64.29%` higher capacity charging waste (`378` kWh/wk) and `48` h/wk of unnecessary `fabrication_bay → humanoid` displacement.
- Editing frozen `settlement-002` or `deep-space-ship-ledgers-v2.json` files instead of auditing read-only adjusted overlay columns.
- Treating `7/7` dual `settlement-002` adjusted surplus clearance or `0` `<= S2` overflow as hardware, fabrication, microgrid or flight readiness (`R0`, `physical_flight_ready=false`, `habitability_assessed=false`, `BG-001..015 UNRESOLVED`, `sustainability=not_assessed`).

## Scope and boundaries

This worksheet verifies synthetic 14-repository weekly allocation, targeted counterfactual `CAP-INC` fleet-relief and site-specific energy-thermal overlay arithmetic across 9 sites and 270 `(task, site)` units. Rows share declared scenario templates and are **not independent replicates**. `physical_flight_ready=false`, `habitability_assessed=false`, `readiness=R0`, `physical_operation_authorized=false`, `sterile_fluid_path=false`, `BG-001..015` remain `UNRESOLVED`, `G0`–`G7` remain `not_met`, `sustainability` remains `not_assessed`, and the course package remains partial, unreviewed and formative-only. Original lab text: CC BY 4.0.
