# Settlement-004 deep-space transit ledgers and counterfactual `CAP-INC` fleet-relief lab

**Status:** Original zero-point lab worksheet in partial version 0.12.0; unreviewed and formative-only. The three vendored tables [settlement-004-deep-space-ledgers.csv](settlement-004-deep-space-ledgers.csv) (`12886` bytes, SHA-256 `d74f01ba36f5a07f094bfa60ea0c5212a9f37fa6e86b2c90c53f2304d7dad22a`), [settlement-004-site-summary.csv](settlement-004-site-summary.csv) (`1432` bytes, SHA-256 `14bfa63719dc28f845a0505269a60aeffb91675e274f39c168cc789db6f5aac2`) and [settlement-004-counterfactual-cap-inc.csv](settlement-004-counterfactual-cap-inc.csv) (`6279` bytes, SHA-256 `dda2488f7ee05d3e9878482934e469fc5c8245400f486cda65e166008ebf0776`) are AI-assisted synthetic hobby/learning outputs from `settlement-004` (`examples/settlement-004/scenario.json`, SHA-256 `a6294aebab8d506ac3039c3cfb3256060952581cf8ce54d9908264246b12846b`; hub commits `9a95640` and `6bc04917`). `physical_flight_ready=false`, `habitability_assessed=false`, `counterfactual_simulation_only=true`, `readiness=R0`, `physical_operation_authorized=false`, `sterile_fluid_path=false`, `BG-001..015` remain `UNRESOLVED` and `sustainability` remains `not_assessed`.

## What this lab checks

The [deep-space transit ledgers and fleet-relief lesson](../modules/14-deep-space-transit-ledgers-and-fleet-relief.md) combines all five synthetic physical ledgers for `deep-space-ship` (`43` CSV rows) with the nine-site `settlement-004` weekly baseline (`9` rows, `341` task units, `911.079854` h/wk) and the three-scenario counterfactual `CAP-INC` replay (`30` rows). This worksheet guides independent verification of every ledger equation, saturation flag, fleet-relief increment and `S3` crew floor.

## Replay steps

1. Work from preserved copies of all three CSVs and verify their exact byte sizes and SHA-256 digests (`d74f01ba36f5a07f094bfa60ea0c5212a9f37fa6e86b2c90c53f2304d7dad22a`, `14bfa63719dc28f845a0505269a60aeffb91675e274f39c168cc789db6f5aac2`, `dda2488f7ee05d3e9878482934e469fc5c8245400f486cda65e166008ebf0776`).
2. In `settlement-004-deep-space-ledgers.csv` (43 rows across 5 `ledger_id` values), confirm every row stamps `ledgers_present=5/5;boundary_ledgers_complete=true;comparative_ledger_ready=true;physical_flight_ready=false;habitability_assessed=false;sustainability=not_assessed`:
   - **Ledger 1 (`deep_space_radiator_sink`):** Recompute $A_{\text{req}} = 15651.523708 / (0.85 \times 5.670\,374\,419 \times 10^{-8} \times (290^4 - T_{\text{sink}}^4))$ at `2.7 K` (`45.91282 m^2`), `50.0 K` (`45.953428 m^2`), `200.0 K` (`59.335634 m^2`, `+29.12%`) and `240.0 K` (`86.478916 m^2`, `+88.19%`).
   - **Ledger 2 (`zero_local_isru_collection`):** Confirm all three local ISRU rates equal `0`, open-loop endurance equals `12000 / 186.4817 = 64.349478` days (water-limited), and nominal partial closure (`75%` water / `50%` O2) equals `2400 / 10.08 = 238.095238` days (O2-limited).
   - **Ledger 3 (`tanked_propellant_and_consumable_resupply_mass`):** Recompute $m_{\text{wet}} = 139860.0 \exp(\Delta v / (I_{\text{sp}} \times 9.80665))$ for `320 s`, `450 s` and `900 s` across `1.0`, `3.2` and `4.5 km/s`; verify `m_prop = 446901.155423` kg (`storable_chemical_320s@4.5km/s`) vs `93014.580789` kg (`nuclear_thermal_ref_900s@4.5km/s`), and check the four discrete docking cargo manifests (`8662.993988` to `48363.8319` kg).
   - **Ledger 4 (`microgravity_fluid_and_ventilation_separation`):** Verify `blower_power_kw` scales linearly with `ACH` (`1.279485` to `2.55897` kW) and `1.70598 + 1.182408 + 0.12111 = 3.009499` kW (within `1e-6` rounding) at nominal `8.0 ACH`.
   - **Ledger 5 (`radiation_shielding_and_dose_budget`):** Using `1 g/cm^2 = 10 kg/m^2`, check `habitable_cylinder` (`703.716754 m^2`: `140743.350881`, `281486.701762`, `422230.052642` kg) vs `spe_storm_shelter` (`175.929189 m^2`: `35185.83772`, `70371.67544`, `105557.513161` kg, exact `4:1` ratio) and `years_to_nasa_600_msv_with_one_annual_spe = 600 / annual_dose` (`1.2`, `1.5`, `1.764706` yr).
3. In `settlement-004-site-summary.csv` (9 rows), verify `total_demand_hours == automated_hours + crew_hours + unallocated_hours`, `unallocated_hours == 0`, portfolio demand `911.079854` h/wk (`401.392354` automated, `509.6875` crew, `341` task units), `deep-space-ship` at `comparative_transit_ledger` (`36` units, `68.02` h/wk, `53.69%` automated), and `exceeds_settlement_002_surplus` on `earth-subsurface` (`26.25` humanoid h/wk) and `orbital-station` (`15.5`).
4. In `settlement-004-counterfactual-cap-inc.csv` (3 scenarios × 10 rows = 30 rows), verify every row carries `counterfactual_simulation_only=true`, `readiness=R0`, `physical_operation_authorized=false`, `sterile_fluid_path=false`, `gates_status=BG-001..015 UNRESOLVED`, and reconcile all `PORTFOLIO_TOTAL` rows against the sum of the 9 site rows in each scenario:
   - `baseline_r0`: `44.06%` (`0.440568`), `0` sites saturated, `117.5 / 300.38001` humanoid h/wk.
   - `post_cap_inc_same_fleet`: `69.73%` (`0.697274`), **6 sites saturated** (`earth-subsurface`, `moon-subsurface`, `mars-subsurface`, `earth-underwater`, `orbital-station`, `sky-island`), `283.88001 / 300.38001` humanoid h/wk, `233.88001` crew h/wk freed.
   - `post_cap_inc_with_fleet_relief` (`+1` Pocket Pal unit): `80.81%` (`0.808126`, `+11.0852` percentage points over same-fleet), **only `orbital-station` saturated (`42/42`)**, `420.875 / 594.38001` humanoid h/wk, `334.875` crew h/wk freed, remaining crew `174.8125 = 164.5` irreducible `S3` + `10.3125` `<= S2` overflow on `orbital-station`.

## Self-check summary

| Quantity | Value | Status / Boundary |
| --- | --- | --- |
| Radiator area jump (`50 K → 240 K`) | `45.953428 → 86.478916 m^2` (`+88.19%`) | Stefan–Boltzmann `T^4` compression; `physical_flight_ready=false` |
| Zero-ISRU endurance (`open-loop → partial closure`) | `64.349478 d` (water) → `238.095238 d` (O2) | `local_water = local_o2 = local_regolith = 0` in transit |
| Propellant mass @ `4.5 km/s` (`320 s` vs `900 s`) | `446,901.155423 kg` vs `93,014.580789 kg` | Ideal Tsiolkovsky; staging/boil-off/reactor dry mass excluded |
| Microgravity nominal `8 ACH` fluid/vent overhead | `3.009499 kW` (`1.70598 + 1.182408 + 0.12111`) | Zero buoyancy (`0 g`); forced blowers + rotary separator + capillary loop |
| Shielding mass saving (`40 g/cm^2`, hull vs shelter) | `281,486.701762 − 70,371.67544 = 211,115.026322 kg` | Thin-shell areal density only; NOT Geant4/HZETRN/OLTARIS transport |
| Counterfactual portfolio automation (`baseline → same → relief`) | `44.06% → 69.73% → 80.81%` (`164.5` h/wk `S3` floor) | `R0` simulation-only; `physical_operation_authorized=false`, `BG-001..015 UNRESOLVED` |

## Common mistakes

- Treating `ledgers_present=5/5` and `comparative_ledger_ready=true` as flight qualification, ECLSS sizing or habitability approval (`physical_flight_ready` and `habitability_assessed` remain `false`).
- Assuming `post_cap_inc_same_fleet` unlocks all `<= S2` crew hours without hitting capacity saturation (`6/9` sites hit `humanoid_remaining_hours = 0`).
- Confusing thin-shell `g/cm^2 → kg/m^2` shielding mass arithmetic (`1 g/cm^2 = 10 kg/m^2`) with a particle-transport radiation dose simulation.
- Expecting fleet relief to drive crew hours to zero despite the `164.5` h/wk irreducible `S3_crew_judgement_only` floor and residual saturation on `orbital-station` (`10.3125` h/wk `<= S2` overflow).

## Scope and boundaries

This worksheet verifies synthetic transit-ledger physics arithmetic and weekly counterfactual `CAP-INC` allocation across 9 sites, 20 repositories and 341 `(task, site)` units. Rows share declared scenario templates and are **not independent replicates**. `physical_flight_ready=false`, `habitability_assessed=false`, `readiness=R0`, `physical_operation_authorized=false`, `sterile_fluid_path=false`, `BG-001..015` remain `UNRESOLVED`, `sustainability` remains `not_assessed`, and the course package remains partial, unreviewed and formative-only. Original lab text: CC BY 4.0.
