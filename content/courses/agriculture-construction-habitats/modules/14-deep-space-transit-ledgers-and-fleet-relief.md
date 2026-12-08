# Deep-space closed-loop transit ledgers & humanoid fleet-relief tradeoffs

**Status:** Original lesson in partial version 0.12.0; unreviewed and formative-only. All physical deep-space transit ledgers, nine-site weekly allocations and counterfactual `CAP-INC` humanoid fleet-relief replays below come from the synthetic, AI-assisted `settlement-004` scenario (`examples/settlement-004/scenario.json`, SHA-256 `a6294aebab8d506ac3039c3cfb3256060952581cf8ce54d9908264246b12846b`; hub Phase 1 ledger commit `9a95640` and Phase 3 allocation commit `6bc04917`; 1 synthetic week, 9 sites, 20 contributing repositories, 88 task definitions, 341 expanded `(task, site)` units, 32 capabilities, 35 longevity links). Although `deep-space-ship` completes all `5/5` comparative transit ledgers (`ledgers_present=5/5; boundary_ledgers_complete=true; comparative_ledger_ready=true`) and enters `comparative_transit_ledger` weekly bookkeeping, **`physical_flight_ready` remains `false`**, **`habitability_assessed` remains `false`**, all hardware and counterfactual replays remain **`R0` / simulation-only** (`counterfactual_simulation_only=true`, `physical_operation_authorized=false`, `sterile_fluid_path=false`), **`BG-001..015` remain `UNRESOLVED`** and **`sustainability` remains `not_assessed`**. This is educational comparative bookkeeping for a personal hobby and learning prototype—not spacecraft design, mission qualification, radiation transport simulation, robotic deployment approval or life-support certification.

## Learning objectives

1. Compute and compare all five synthetic deep-space transit physical ledgers in [settlement-004-deep-space-ledgers.csv](../labs/settlement-004-deep-space-ledgers.csv)—Stefan–Boltzmann radiator area, zero-ISRU reserve endurance, Tsiolkovsky propellant wet-mass growth, microgravity forced ventilation and phase separation power, and areal-density radiation shielding mass—while keeping `physical_flight_ready=false` and `habitability_assessed=false`.
2. Audit the nine-site baseline allocation in [settlement-004-site-summary.csv](../labs/settlement-004-site-summary.csv) alongside the three-scenario counterfactual `CAP-INC` replay in [settlement-004-counterfactual-cap-inc.csv](../labs/settlement-004-counterfactual-cap-inc.csv), tracing why unlocking skills without adding robots stalls portfolio automation at `69.73%` (saturating 6 of 9 sites), how adding `+1` Pocket Pal unit lifts automation to `80.81%` (leaving only `orbital-station` saturated), and why `164.5` h/wk of `S3_crew_judgement_only` work forms an irreducible crew floor.
3. Enforce explicit non-readiness boundaries separating `5/5` comparative transit ledgers and counterfactual `R0` sensitivity replays from flight qualification, Monte Carlo radiation transport modeling, sterile fluid-path authorization, `BG-001..015` gate resolution and sustainability claims.

## Why `deep-space-ship` leaves `exploratory_deferred` without becoming flight-ready

In `settlement-002` (Lesson 17) and `settlement-003` (Lesson 18), `deep-space-ship` stayed `exploratory_deferred` (`0` task units) because a transit vessel without planetary ground conduction, local water/oxygen/regolith extraction or gravity-driven buoyancy cannot inherit surface-habitat balance sheets. In `settlement-004`, the upstream hub supplies **all five synthetic boundary ledgers** (`ledgers_present=5/5`, `boundary_ledgers_complete=true`, `comparative_ledger_ready=true`) in [settlement-004-deep-space-ledgers.csv](../labs/settlement-004-deep-space-ledgers.csv) (`12886` bytes, SHA-256 `d74f01ba36f5a07f094bfa60ea0c5212a9f37fa6e86b2c90c53f2304d7dad22a`). That unlocks comparative operations bookkeeping—giving `deep-space-ship` **36 weekly `(task, site)` units** totaling `68.02` h/wk (`36.52` automated, `31.5` crew, `0.536901` = `53.69%` automation) in [settlement-004-site-summary.csv](../labs/settlement-004-site-summary.csv) (`1432` bytes, SHA-256 `14bfa63719dc28f845a0505269a60aeffb91675e274f39c168cc789db6f5aac2`)—while **every single row** of `settlement-004-deep-space-ledgers.csv` explicitly stamps `physical_flight_ready=false; habitability_assessed=false; sustainability=not_assessed`.

## The five physical deep-space transit ledgers

The companion worksheet `labs/settlement-004-deep-space-and-cap-inc.md` walks through all 43 data rows of `settlement-004-deep-space-ledgers.csv` across five distinct physical bookkeeping domains for a declared 24-resident transit manifest:

### 1. Stefan–Boltzmann radiator sink (`deep_space_radiator_sink`)

With planetary ground conduction identically zero (`0` W), steady-state heat rejection depends solely on thermal radiation:

$$A_{\text{req}} = \frac{Q_{\text{load}}}{\varepsilon \sigma (T_r^4 - T_{\text{sink}}^4)}$$

Using CODATA exact $\sigma = 5.670\,374\,419 \times 10^{-8}\ \text{W}/(\text{m}^2\cdot\text{K}^4)$, declared emissivity $\varepsilon = 0.85$, radiator temperature $T_r = 290.0\ \text{K}$ ($16.85^\circ\text{C}$), and baseline load $Q_{\text{load}} = 15.651524\ \text{kW}$ ($13.251524\ \text{kW}$ orbital-station electrical demand plus $2.4\ \text{kW}$ metabolic heat for 24 residents):

| Sink case (`T_sink`) | Required radiator area (`m^2`) | Area vs `50.0 K` baseline | Fits `50.0 m^2` nominal panel? |
| --- | ---: | ---: | --- |
| `T_sink=2.7K` (ideal CMB) | 45.91282 | −0.09% | Yes |
| `T_sink=50.0K` (nominal deep-space cruise) | 45.953428 | 0.00% | Yes |
| `T_sink=200.0K` (sunlit / near-planet conservative) | 59.335634 | +29.12% | No |
| `T_sink=240.0K` (warm planetary / high-beta stress) | 86.478916 | +88.19% | No |

Because the fourth power suppresses cold sinks ($50^4 / 290^4 \approx 0.00088$) yet compresses warm sinks sharply ($240^4 / 290^4 \approx 0.469$), raising `T_sink` from `50.0 K` to `240.0 K` increases required radiator area by **`88.19%`** (`(86.478916 − 45.953428) / 45.953428 × 100 = 88.188172%`), overwhelming a `50.0 m^2` nominal radiator even before two-sided view factors, fin efficiency, fluid-loop pumping power or coating degradation are modeled.

### 2. Zero local ISRU collection and reserve endurance (`zero_local_isru_collection`)

During deep-space transit, all three local extraction rates are hard transit invariants: `local_water_l_per_hour = 0`, `local_o2_kg_per_hour = 0`, and `local_regolith_kg_per_hour = 0`. Every net loss must come from pre-loaded tanked reserves (`12000` L potable/process water and `2400` kg breathable oxygen) until discrete docking resupply. Against 24-resident gross demand (`186.4817` L/day water including habitat, hydroponic transpiration and bio-lab streams; `20.16` kg/day O2 at `0.84` kg/resident/day):

- **Conservative open-loop (`0%` water recovery, `0%` O2 recovery):** Water lasts `12000 / 186.4817 = 64.349478` days while oxygen lasts `2400 / 20.16 = 119.047619` days, so **water** sets `transit_endurance_bound_days = 64.349478` days.
- **Declared nominal partial closure (`75%` water recovery, `50%` O2 recovery):** Net water drawdown drops to `46.620425` L/day (`257.397911` days), while net O2 drawdown drops to `10.08` kg/day (`238.095238` days), flipping the limiting consumable to **oxygen** at `transit_endurance_bound_days = 238.095238` days.

### 3. Tsiolkovsky propellant exponential penalty and docking cargo (`tanked_propellant_and_consumable_resupply_mass`)

For the declared 24-resident, 180-day dry-mass manifest (`total_dry_mass_m_dry_kg = 139860.0` kg: `120600` kg dry hardware plus `19260` kg initial tanked water, O2, dry food and spares), the ideal rocket equation with standard gravity $g_0 = 9.80665\ \text{m/s}^2$ gives:

$$m_{\text{wet}} = m_{\text{dry}} \exp\!\left(\frac{\Delta v}{I_{\text{sp}} g_0}\right), \qquad m_{\text{prop}} = m_{\text{wet}} - m_{\text{dry}}$$

| Propulsion mode (`I_sp`) | Wet mass @ `1.0 km/s` (kg) | Wet mass @ `3.2 km/s` (kg) | Wet mass @ `4.5 km/s` (kg) | Propellant mass @ `4.5 km/s` (kg) |
| --- | ---: | ---: | ---: | ---: |
| `storable_chemical_320s` | 192,347.42438 | 387,748.965949 | 586,761.155423 | 446,901.155423 (`76.16%`) |
| `cryo_hydrolox_450s` | 175,430.951222 | 288,811.276268 | 387,748.965949 | 247,888.965949 (`63.93%`) |
| `nuclear_thermal_ref_900s` | 156,638.988882 | 200,980.459495 | 232,874.580789 | 93,014.580789 (`39.94%`) |

Notice the exponential sensitivity: for `storable_chemical_320s` at $\Delta v = 4.5\ \text{km/s}$, propellant mass (`446901.155423` kg) is `3.20×` the entire dry ship (`139860.0` kg), whereas `nuclear_thermal_ref_900s` cuts propellant to `93014.580789` kg (still excluding reactor dry mass, neutron shielding and cryogenic boil-off). Separately, discrete docking cargo manifests (including a `15%` packaging/transfer tare) show how partial closure saves mass per resupply: `8662.993988` kg (90-day nominal) vs `24181.91595` kg (90-day open-loop), and `17325.987975` kg (180-day nominal) vs `48363.8319` kg (180-day open-loop).

### 4. Microgravity forced ventilation and two-phase separation (`microgravity_fluid_and_ventilation_separation`)

With natural buoyancy convection identically zero (`0 g`), exhaled $\text{CO}_2$ (`23.04` kg/day across 24 residents) forms stagnant pockets unless continuous blowers circulate the `1206.371579 m^3` cabin, and liquid/gas mixtures require centrifugal or capillary separation:

- **Forced cabin ventilation** (`blower_power_kw`): scales linearly with air changes per hour (`ACH`) at declared `350 Pa` drop and `0.55` efficiency—`1.279485` kW (`6.0 ACH`), `1.70598` kW (nominal `8.0 ACH`), `2.132475` kW (`10.0 ACH`) and `2.55897` kW (`12.0 ACH`).
- **Rotary centrifugal two-phase separator**: processes `total_two_phase_throughput_l_per_day = 186.4817` L/day (`144` L habitat + `41.9625` L hydroponics + `0.5192` L bio-lab) at `total_separator_power_kw = 1.182408` kW.
- **Porous-tube capillary hydroponic loop**: `total_hydroponic_delivery_power_kw = 0.12111` kW (`120 W` control/degasser + `1.11 W` hydraulic loop).
- **Combined nominal `8 ACH` electrical overhead**: `1.70598 + 1.182408 + 0.12111 = 3.009499` kW (`72.23` kWh/day; adding this directly onto the thermal baseline pushes nominal `50 K` radiator demand from `45.95 m^2` to `54.79 m^2`).

### 5. Areal-density radiation shielding and illustrative dose budget (`radiation_shielding_and_dose_budget`)

Because `1 g/cm^2 = 10 kg/m^2`, thin-shell shielding mass scales linearly with areal density and total enclosed surface area ($m = 10 \cdot \sigma_{\text{areal}} \cdot A$). Comparing a full `habitable_cylinder` ($R = 4.0\ \text{m}, L = 24.0\ \text{m}, A = 2\pi R L + 2\pi R^2 = 703.716754\ \text{m}^2$) against a compact `spe_storm_shelter` ($R = 2.0\ \text{m}, L = 12.0\ \text{m}, A = 175.929189\ \text{m}^2$, exactly $1/4$ the surface area):

| Areal density (`g/cm^2` = `kg/m^2`) | `habitable_cylinder` mass (kg) | `spe_storm_shelter` mass (kg) | Mass saved by storm shelter (kg) | Illustrative annual dose w/ 1 SPE (`mSv/yr`) | Years to NASA `600 mSv` career limit |
| --- | ---: | ---: | ---: | ---: | ---: |
| `20.0 g/cm^2` (`200 kg/m^2`) | 140,743.350881 | 35,185.83772 | 105,557.513161 | 500.0 | 1.2 |
| `40.0 g/cm^2` (`400 kg/m^2`) | 281,486.701762 | 70,371.67544 | 211,115.026322 | 400.0 | 1.5 |
| `60.0 g/cm^2` (`600 kg/m^2`) | 422,230.052642 | 105,557.513161 | 316,672.539481 | 340.0 | 1.764706 |

Shielding the entire cylinder at `40 g/cm^2` (`281486.701762` kg) exceeds twice the ship's entire dry mass (`139860.0` kg) while still yielding only `1.5` years before the NASA-STD-3001 `600 mSv` reference career benchmark under the illustrative solar-minimum GCR + one sheltered SPE bookkeeping assumption (`600 / 400 = 1.5` yr). **Critical caveat:** this is thin-shell areal-density arithmetic only (`is_radiation_transport_simulation = false`)—NOT a Monte Carlo (Geant4/FLUKA/MCNP), HZETRN or OLTARIS particle-transport simulation, and it omits secondary neutron/fragment buildup, organ RBE and avionics upsets.

## Nine-site `settlement-004` baseline and counterfactual `CAP-INC` fleet-relief tradeoffs

With five new longevity repositories added in `settlement-004` and `deep-space-ship` activated as `comparative_transit_ledger`, portfolio weekly demand expands from `740.501` h/wk (`settlement-003`) to **`911.079854` h/wk** across 341 `(task, site)` units (`0` unallocated). The vendored [settlement-004-counterfactual-cap-inc.csv](../labs/settlement-004-counterfactual-cap-inc.csv) (`6279` bytes, SHA-256 `dda2488f7ee05d3e9878482934e469fc5c8245400f486cda65e166008ebf0776`) re-runs the exact deterministic allocator in memory across three **simulation-only `R0`** scenarios:

| Scenario (`PORTFOLIO_TOTAL`) | Demand (h/wk) | Automated (h/wk) | Crew (h/wk) | Auto % | Humanoid Alloc / Cap (h/wk) | Saturated Sites | Crew Freed vs Baseline (h/wk) | Unique Longevity Auto % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `baseline_r0` | 911.079854 | 401.392354 | 509.6875 | 44.06% | 117.5 / 300.38001 | 0 / 9 | 0 | 40.85% |
| `post_cap_inc_same_fleet` | 911.079854 | 635.272364 | 275.80749 | 69.73% | 283.88001 / 300.38001 | 6 / 9 | 233.88001 | 63.83% |
| `post_cap_inc_with_fleet_relief` | 911.079854 | 736.267354 | 174.8125 | 80.81% | 420.875 / 594.38001 | 1 / 9 | 334.875 | 72.80% |

Why does automation jump in two distinct steps—and stop well short of `100%`?

1. **Step 1 — Skill unlock hits fleet capacity saturation (`44.06% → 69.73%`).** In `post_cap_inc_same_fleet`, adding the five hardware gap skills (`instrument_operation`, `liquid_handling`, `planting_harvesting`, `irrigation_maintenance`, `sterile_technique`) plus the `CAP-INC-04` software QC triage split without adding robots immediately **saturates 6 of 9 sites** (`humanoid_saturated = true` with `humanoid_remaining_hours = 0`): `earth-subsurface` (`53.700003/53.700003`), `moon-subsurface` (`41.205003/41.205003`), `mars-subsurface` (`44.475004/44.475004`), `earth-underwater` (`42/42`), `orbital-station` (`21/21`, stalling at `50.72%` automation) and `sky-island` (`42/42`). Even with every `<= S2` skill unlocked, `275.80749` h/wk remains with crew because the existing humanoid pool is full (`283.88001 / 300.38001` h/wk).
2. **Step 2 — `+1` Pocket Pal fleet relief (`69.73% → 80.81%`).** In `post_cap_inc_with_fleet_relief`, adding `+1` Pocket Pal unit (`+42` h/wk on the six gravity/terrestrial sites, `+21` h/wk on microgravity `orbital-station` and `deep-space-ship`, `0` on `satellite-platform`) adds `294` h/wk of humanoid capacity (`300.38001 → 594.38001` h/wk) and lifts portfolio automation by **`11.09` percentage points** (`(0.808126 − 0.697274) × 100 = 11.0852` percentage points, freeing another `100.99499` crew h/wk for `334.875` total h/wk freed vs baseline). Five of the six saturated sites clear saturation, while **only `orbital-station` remains saturated (`42/42` h/wk, `69.95%` automation, `32.8125` crew h/wk)**. Notice `earth-subsurface` (`26.25` baseline humanoid h/wk) and `orbital-station` (`15.5`) still carry `exceeds_settlement_002_surplus` in `settlement-004-site-summary.csv` even before adding fleet relief.
3. **Irreducible `S3_crew_judgement_only` floor (`164.5` h/wk).** Across the 8 active crewed/field/transit sites, `S3` tasks (`earth-subsurface` `23.5`, `moon-subsurface` `22.5`, `mars-subsurface` `23.0`, `earth-underwater` `22.5`, `orbital-station` `22.5`, `sky-island` `23.5`, `earth-surface-rural-florida` `10.5`, `deep-space-ship` `16.5`) total exactly **`164.5` h/wk** (`18.06%` of total demand) and are strictly non-automatable. In `post_cap_inc_with_fleet_relief`, every non-saturated site lands *exactly* on its `S3` floor, so total crew time (`174.8125` h/wk) equals `164.5` h/wk irreducible `S3` plus **`10.3125` h/wk** of remaining `<= S2` overflow entirely on saturated `orbital-station` (`32.8125 − 22.5 = 10.3125`).

## Worked examples

1. **Radiator area sensitivity to warm sinks.** Raising `T_sink` from `50.0 K` (`45.953428 m^2`) to `240.0 K` (`86.478916 m^2`) increases required area by `(86.478916 − 45.953428) / 45.953428 × 100 = 88.188172%`; raising `T_sink` to `200.0 K` (`59.335634 m^2`) increases area by `(59.335634 − 45.953428) / 45.953428 × 100 = 29.121231%`.
2. **Propellant mass from wet and dry mass.** With `m_dry = 139860.0` kg, `storable_chemical_320s@4.5km/s` (`m_wet = 586761.155423` kg) requires `586761.155423 − 139860.0 = 446901.155423` kg of propellant, while `nuclear_thermal_ref_900s@4.5km/s` (`m_wet = 232874.580789` kg) requires `232874.580789 − 139860.0 = 93014.580789` kg.
3. **Storm-shelter shielding mass savings.** At `40.0 g/cm^2` (`400 kg/m^2`), shielding only `spe_storm_shelter` (`70371.67544` kg) instead of `habitable_cylinder` (`281486.701762` kg) saves `281486.701762 − 70371.67544 = 211115.026322` kg (three-quarters of full-hull shielding mass). At `20.0 g/cm^2`, the saving is `140743.350881 − 35185.83772 = 105557.513161` kg.
4. **Fleet-relief automation increment and remaining `<= S2` crew overflow.** Adding `+1` Pocket Pal unit raises `PORTFOLIO_TOTAL` automation from `0.697274` to `0.808126`, an increment of `(0.808126 − 0.697274) × 100 = 11.0852` percentage points. Total remaining crew time (`174.8125` h/wk) minus the `164.5` h/wk irreducible `S3` floor leaves `10.3125` h/wk of unautomated `<= S2` crew work on `orbital-station`.

## Reporting and boundaries

Report each of the five transit ledgers, nine sites and three counterfactual scenarios separately with its exact boundary flags. The 43 transit-ledger rows, 9 site summary rows and 30 counterfactual rows are synthetic bookkeeping outputs sharing declared scenario templates—they are **not independent replicates** and cannot be pooled into a mission qualification, staffing guarantee or readiness score. Completing `5/5` comparative transit ledgers (`comparative_ledger_ready=true`) leaves **`physical_flight_ready=false`** and **`habitability_assessed=false`**. All counterfactual `CAP-INC` rows remain **`counterfactual_simulation_only=true`**, **`readiness=R0`**, **`physical_operation_authorized=false`**, **`sterile_fluid_path=false`**, **`BG-001..015 UNRESOLVED`** and **`sustainability=not_assessed`**. All linked owner repositories (`habitat-resource-sandbox`, `rural-florida-agriculture`, `open-construction-equipment`, `humanoid-robotics`, `follow-me-drone-agent`, `aerial-workload-study`) remain personal hobby and learning prototypes; [MIT OCW 1.040](https://ocw.mit.edu/courses/1-040-project-management-spring-2004/pages/syllabus/), [MIT OCW 1.74](https://ocw.mit.edu/courses/1-74-land-water-food-and-climate-fall-2020/pages/syllabus) and [NASA ECLSS](https://www.nasa.gov/reference/environmental-control-and-life-support-systems-eclss) remain link-only comparators.

## Cross-checks

Compare the `settlement-003` baseline in [Lesson 18](#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-18) (where `deep-space-ship` was `exploratory_deferred`), the seven-site `settlement-002` surpluses in [Lesson 17](#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-17), the unresolved `BG-001..015` gate chain in [Lesson 15](#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-15), and the longevity-portfolio evidence-depth audit (`40.85% → 72.80%` counterfactual bio-lab automation) in [Geroscience Lesson 23](#/course/geroscience/lesson/geroscience-23).
