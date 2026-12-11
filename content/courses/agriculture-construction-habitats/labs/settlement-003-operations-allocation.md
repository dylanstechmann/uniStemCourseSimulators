# Settlement-003 operations allocation and humanoid skill-gap lab

**Status:** Original zero-point lab worksheet in partial version 0.11.0; unreviewed and formative-only. The three vendored tables [settlement-003-site-summary.csv](settlement-003-site-summary.csv) (`1371` bytes, SHA-256 `5d8506448738a1e22b480001dc7b0a85fac595ae87d881731caa9fc5fa060d74`), [settlement-003-humanoid-gaps.csv](settlement-003-humanoid-gaps.csv) (`2770` bytes, SHA-256 `da9fdaae2195b0ce57226c4e484b043a212aa7acfdc6830b1498e79aae0b6605`) and [settlement-003-task-assignments.csv](settlement-003-task-assignments.csv) (`58040` bytes, SHA-256 `0e73d982f5144aea876083c8b609c3e941a16a8ce5a08a9a8041407f1d7d1d12`) are AI-assisted synthetic hobby/learning operations allocations from `settlement-003` (`examples/settlement-003/scenario.json`, SHA-256 `c5ec0463af9f6ed752ff8cb39713ca837bd8c80b98f7d0114fa46f3c4c8219c6`; hub allocation commit `00508c63`). Integrated `deep-space-ship` remains `exploratory_deferred`, all hardware remains `R0` / simulation-only, `BG-001..015` remain `UNRESOLVED` and `sustainability` remains `not_assessed`.

## What this lab checks

The [operations allocation and humanoid gaps lesson](../modules/13-operations-allocation-and-humanoid-gaps.md) allocates 235 weekly `(task, site)` units across 9 sites, 15 repositories, 6 performer classes and 4 safety classes (`S0`–`S3`). This worksheet walks through all three vendored CSVs so you can independently verify site totals, automation fractions, safety-class totals, humanoid skill-gap rankings, multi-skill overlap hours and `settlement-002` baseline surplus flags.

## Replay steps

1. Work from preserved copies of all three CSVs and verify their exact SHA-256 digests (`5d8506448738a1e22b480001dc7b0a85fac595ae87d881731caa9fc5fa060d74`, `da9fdaae2195b0ce57226c4e484b043a212aa7acfdc6830b1498e79aae0b6605` and `0e73d982f5144aea876083c8b609c3e941a16a8ce5a08a9a8041407f1d7d1d12`) before editing anything.
2. Across all **235** rows of `settlement-003-task-assignments.csv`, check exact decimal closure: `demand_hours == automated_hours + crew_hours + unallocated_hours` on every row, `unallocated_hours == 0` everywhere, and `automated_hours == 0` on all **49** `S3_crew_judgement_only` rows (`117.5` h/wk).
3. Group `settlement-003-task-assignments.csv` by `site_id` and reconcile every column of the 9-row `settlement-003-site-summary.csv`: verify `total_demand_hours == automated_hours + crew_hours + unallocated_hours`, `automated_hours == humanoid_hours + drone_hours + construction_equipment_hours + fabrication_bay_hours + software_agent_hours`, and `automation_fraction == round(automated_hours / total_demand_hours, 6)` when `total_demand_hours > 0`.
4. Compare `earth-surface-rural-florida` (`56.75 / 84.75 = 66.96%`, with `23` h/wk `construction_equipment` and `5` h/wk `drone`) against the six crewed off-surface/enclosed sites (`31.31%` on `moon-subsurface` through `39.56%` on `sky-island`) and uncrewed `satellite-platform` (`4 / 4 = 100%`, `2` units) plus deferred `deep-space-ship` (`0` units).
5. Filter `settlement-003-task-assignments.csv` to `safety_class != 'S3_crew_judgement_only'` and `crew_hours + unallocated_hours > 0`: confirm **71** task-site units totaling **`330.1875` unique h/wk** (`130.1875` `S1` + `200` `S2`), verify the rank ordering in `settlement-003-humanoid-gaps.csv` (`#1 instrument_operation` `152.1875` h/wk, `#2 liquid_handling` `81` h/wk, `#3 planting_harvesting` `58` h/wk, `#4 data_review_evidence` `35` h/wk, `#5 irrigation_maintenance` `28` h/wk, `#6 sterile_technique` `21` h/wk), and compare against the `375.1875` h/wk naive sum to isolate the **`45` h/wk** overlap from two dual-skill tasks (`perfusion-oxygen-boundary-setup` `24` h/wk and `culture-media-exchange` `21` h/wk).
6. Cross-check `humanoid_hours` in `settlement-003-site-summary.csv` against `robot_hours_net × 7` from `settlement-002-site-summary.csv`: confirm `earth-subsurface` (`27.25 > 24.581718`, excess `+2.668282` h/wk) and `orbital-station` (`15.5 > 13.219472`, excess `+2.280528` h/wk) are the two sites flagged `exceeds_settlement_002_surplus`.

## Self-check table (safety-class and gap summary)

| Category | Units | Demand (h/wk) | Automated (h/wk) | Crew (h/wk) | Notes |
| --- | ---: | ---: | ---: | ---: | --- |
| `S0_software_only` | 56 | 106 | 106 | 0 | 100% `software_agent` |
| `S1_supervised_low_risk` | 52 | 229.501 | 99.3135 | 130.1875 | `130.1875` h/wk eligible for gap audit |
| `S2_human_in_loop` | 78 | 287.5 | 87.5 | 200 | `200` h/wk eligible for gap audit |
| `S3_crew_judgement_only` | 49 | 117.5 | 0 | 117.5 | Strictly non-automatable; excluded from gaps |
| **Total portfolio** | **235** | **740.501** | **292.8135** | **447.6875** | `unallocated = 0`, auto fraction `0.395426` |

## Common mistakes

- Summing the six rows of `settlement-003-humanoid-gaps.csv` (`375.1875` h/wk) as if they were disjoint hours instead of separating the **`330.1875` h/wk** unique `<= S2` crew workload from the **`45` h/wk** multi-skill overlap.
- Including `S3_crew_judgement_only` tasks (`117.5` h/wk) as humanoid automation candidates even though safety-class gating forbids non-crew execution.
- Assuming `unallocated_hours = 0` means all sites fit inside `settlement-002` robot-hour surpluses—`earth-subsurface` (`+2.668282` h/wk) and `orbital-station` (`+2.280528` h/wk) both exceed their `settlement-002` weekly robot baselines.
- Treating `66.96%` terrestrial automation or `100%` `satellite-platform` automation as physical robotic validation, operational readiness, `BG-001..015` resolution or sustainability evidence.

## Scope and boundaries

This worksheet verifies synthetic weekly allocation arithmetic across 9 sites, 15 repositories and 235 `(task, site)` units. The rows across sites and tasks share declared scenario templates and are **not independent replicates**. All hardware performers remain `R0` / simulation-only, `BG-001..015` remain `UNRESOLVED`, `deep-space-ship` remains `exploratory_deferred`, `sustainability` remains `not_assessed`, and the course package remains partial, unreviewed and formative-only.
