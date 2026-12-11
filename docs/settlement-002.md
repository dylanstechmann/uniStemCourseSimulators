# Settlement-002 Multi-Site Contribution (`training-center`)

> **AI-assisted personal hobby and learning prototype.** All quantities, site applicability
> profiles, zone mappings, and service links in this document and its JSON artifacts are
> synthetic and illustrative. Every course package in `uniStemCourseSimulators` remains
> **partial, unreviewed, and formative-only**; no academic credit, accreditation, university
> equivalency, course completion, or operational competency is claimed. `BG-001..015` remain
> **UNRESOLVED**, integrated `deep-space-ship` remains **deferred**, and `sustainability`
> remains **`not_assessed`**. No physical, habitation, life-support, clinical, biological,
> agronomic, or construction readiness is claimed.

## Provenance & Pinned Digests

- **Repository / Zone:** `uniStemCourseSimulators` → `training-center` (*STEM Training & Simulation Center*)
- **Contract schema:** `settlement-contribution/2` against `settlement-scenario/2` (`settlement-002`)
- **Horizon / Reference cohort:** `30` synthetic days (`24` residents on each of the 6 crewed sites; `0` permanent onsite residents on uncrewed `satellite-platform`)
- **Upstream scenario contract & validator credit:** `habitat-resource-sandbox` (`settlement_multisite.py`, link-only reference; `scenario.json` vendored byte-exact)
- **Vendored scenario file:** [`examples/settlement-002/scenario.json`](../examples/settlement-002/scenario.json)
  - Size: `9129` bytes
  - SHA-256: `6ea84242c01b3dfdb44ce62723e6de99651c0ccab531f7f120cfd0ea1b35e9ea`
- **Emitted contribution file (frozen Phase 2 snapshot):** [`examples/settlement-002/contribution.json`](../examples/settlement-002/contribution.json)
  - Size: `37712` bytes
  - SHA-256: `b125d5c57b0f894b36237814be26483bff644e7755e4e29de0aeb0ccdb84ba8b`
  - Pinned by `habitat-resource-sandbox` Phase 3 hub 7-site balance commit `2feab69d06a23e8ac1e15c232879393cad516d17`
  - Validated with `python3 -B /workspace/habitat-resource-sandbox/settlement_multisite.py validate-contribution examples/settlement-002/contribution.json` (exit 0)
- **Vendored hub balance CSVs (for Lesson 17):**
  - [`content/courses/agriculture-construction-habitats/labs/settlement-002-site-summary.csv`](../content/courses/agriculture-construction-habitats/labs/settlement-002-site-summary.csv) (`945` bytes, SHA-256 `69d83fcdc2fd104a902ecb43b885813c4e6a98acb0128f0215e8840536a3f9e5`)
  - [`content/courses/agriculture-construction-habitats/labs/settlement-002-multisite-balance.csv`](../content/courses/agriculture-construction-habitats/labs/settlement-002-multisite-balance.csv) (`6556` bytes, SHA-256 `69cc79ec72242a33ae59ce1be3ca4ec757ac9fb83f8facecf94d3d624debc133`)
- **Prior single-site artifact (untouched):** [`examples/settlement-001/`](../examples/settlement-001/) remains frozen at the `738`-lesson `settlement-001` snapshot documented in [`docs/settlement-001.md`](settlement-001.md).
- **Development disclosure:** Authored and verified by coding agents; owner review and approval of the synthetic 7-site curriculum mapping and workstation energy assumptions remain pending.

## Reconciliation from `settlement-001` & Frozen Snapshot vs Live Catalog (Option A1)

`examples/settlement-002/contribution.json` cleanly reconciles the `738 -> 739` authored lesson delta introduced by `agriculture-construction-habitats` Lesson 16 (`0.9.0`) and is intentionally kept byte-identical to the **Phase 2 frozen snapshot** consumed by the `settlement-002` hub balance (`habitat-resource-sandbox` commit `2feab69d06a23e8ac1e15c232879393cad516d17`), while `tools/settlement_multisite.py` continues reading the true live `content/courses/*/course.json` catalog (`740` lessons after Phase 4 Lesson 17, `0.10.0`) without any lesson exclusion filter:

| Artifact / State | Authored lessons | Crewed `crew_hours_per_day` (30 d) | Crewed `electricity_kwh_per_day` (`× 0.15 kW`) | Uncrewed `satellite-platform` | Status |
| --- | ---: | ---: | ---: | --- | --- |
| `settlement-001` frozen snapshot (`examples/settlement-001/contribution.json`) | `738` | `24.6` | `3.69` | _n/a (single-site)_ | Frozen & pinned (`1bdfdeba...`, `7931` bytes) |
| `settlement-002` Phase 2 snapshot (`examples/settlement-002/contribution.json`) | `739` (`+1` vs v1) | `24.633333` | `3.695` | `0.0` crew-h/d, `0.0` kWh/d (`not_applicable`) | Frozen & pinned (`b125d5c5...`, `37712` bytes) |
| Live catalog after Lesson 17 (`agriculture-construction-habitats` `0.10.0`) | `740` (`+1` vs Phase 2) | `24.666667` | `3.7` | `0.0` crew-h/d, `0.0` kWh/d (`not_applicable`) | Live deterministic emission |

Following the Option A1 snapshot-plus-live-delta design from `tools/settlement_contribution.py`, `tools/settlement_multisite.py check` verifies both (a) the pinned Phase 2 snapshot's schema and SHA-256 digest and (b) deterministic live emission from `content/courses/*/course.json` with an explicit lesson delta (`+1`, `739 -> 740`) against the `739`-lesson Phase 2 baseline. Re-emission of `contribution.json` to pick up Lesson 17 is deferred to a future `settlement-003` wave so cross-repository `settlement-002` pins remain consistent.

## CLI Commands

All commands use Python 3 standard library only and operate deterministically from `content/courses/*/course.json` and the vendored `settlement-002` scenario file:

```sh
# Verify scenario pin, frozen Phase 2 snapshot pin/schema, and deterministic live emission
python3 tools/settlement_multisite.py check

# Emit canonical settlement-contribution/2 JSON from the live catalog
python3 tools/settlement_multisite.py emit --out /tmp/live-settlement-002-contribution.json

# Print the live 7-site training demand and 10-zone coverage report (markdown or json)
python3 tools/settlement_multisite.py map --format markdown
python3 tools/settlement_multisite.py map --format json
```

## 7-Site Training Demand Profile

Every current `course.json` manifest declares `workload.estimated_total_hours = null` and `workload.estimated_hours_per_week = null` (*Not measured*). Rather than imputing measured workload or labeling a synthetic planning allowance `derived`, the 7-site mapper applies an explicitly declared synthetic planning allowance (**1 h/lesson × 1 cohort pass / 30 days**) for the 6 crewed sites and explicitly sets onsite training demand and workstation power to `0.0` (`declared_assumption`) on the uncrewed `satellite-platform`:

- **Total synthetic training hours per crewed site (30-day horizon):** `739 lessons × 1 h/lesson = 739 crew-hours`
- **Crewed daily training demand (`crew_hours_per_day`):** `739 / 30 = 24.633333 crew-hours/day` (`1.026389 h/resident/day` across 24 residents)
- **Crewed workstation & local reader electricity (`electricity_kwh_per_day`):** `24.633333 crew-hours/day × 0.15 kW/active learner-hour = 3.695 kWh/day` (`declared_assumption`; facility HVAC and ambient lighting excluded)

| Site (`site_id`, sorted) | Tier | Gravity (g) | Applicability | `crew_hours_per_day` | `electricity_kwh_per_day` | `not_assessed` resources | Scope boundary |
| --- | --- | ---: | --- | ---: | ---: | ---: | --- |
| `earth-subsurface` | `priority_integrated` | `1.0` | `applicable` | `24.633333` | `3.695` | `7` | Earth terrestrial baseline matching current 1.0 g courseware and local workstation model |
| `earth-underwater` | `comparative_exploration` | `1.0` | `limited_envelope` | `24.633333` | `3.695` | `7` | Offline STEM courseware applies; hyperbaric hull, marine corrosion, and umbilical interruption procedures unauthored |
| `mars-subsurface` | `priority_integrated` | `0.38` | `limited_envelope` | `24.633333` | `3.695` | `7` | Offline STEM courseware + Earth/Moon/Mars water audit exercise apply; Martian 0.38 g, thin-CO2/dust, and transfer-window operations unauthored |
| `moon-subsurface` | `priority_integrated` | `0.165` | `limited_envelope` | `24.633333` | `3.695` | `7` | Offline STEM courseware + Earth/Moon/Mars water audit exercise apply; lunar 0.165 g, vacuum/regolith, radiation, and orbital-resupply operations unauthored |
| `orbital-station` | `comparative_exploration` | `0.0` | `limited_envelope` | `24.633333` | `3.695` | `7` | Offline STEM courseware applies; virtual bench-practice simulations assume 1.0 g fluid handling rather than microgravity |
| `satellite-platform` | `comparative_exploration` | `0.0` | `not_applicable` | `0.0` | `0.0` | `7` | Uncrewed / periodically tended platform (0 permanent resident cohort); ground-operator training excluded from onsite ledger |
| `sky-island` | `comparative_exploration` | `1.0` | `limited_envelope` | `24.633333` | `3.695` | `7` | Offline STEM courseware applies; wind-intermittency and atmospheric-condensation-specific operations unauthored |

**Deferred site:** `deep-space-ship` remains explicitly `deferred` pending the five physical ledgers recorded in `examples/spaceship-concept-boundary.json` (upstream `habitat-resource-sandbox`).

## 10-Zone Curriculum Partition (Zero Double-Counting)

All **33** partial course packages (**739** authored lessons across **410** declared instructional weeks) map to a single primary `settlement-002` zone:

| Zone | Primary courses | Lessons | Horizon hours (30 d) | Daily crew-hours |
| --- | --- | ---: | ---: | ---: |
| `life-support` | `chemical-engineering-foundations`, `chemical-process-design-scale-up`, `transport` | 41 | 41 | 1.366667 |
| `farm` | `agriculture-construction-habitats` | 16 | 16 | 0.533333 |
| `fabrication-yard` | `materials-engineering-fabrication`, `materials-science`, `statics-materials` | 40 | 40 | 1.333333 |
| `robotics-bay` | `circuits`, `robotics` | 54 | 54 | 1.8 |
| `drone-ops` | `programming`, `signals-control` | 54 | 54 | 1.8 |
| `bio-lab` | `biomaterials`, `bioreactors`, `cell-culture-practice`, `cellular-biomechanics`, `lab-biosafety`, `lab-measurement` | 92 | 92 | 3.066667 |
| `gene-editing-evidence` | `biochemistry`, `genetics` | 76 | 76 | 2.533333 |
| `medical-research` | `cell-biology`, `geroscience`, `statistics` | 99 | 99 | 3.3 |
| `neonatal-support-research` | `physiology` | 27 | 27 | 0.9 |
| `training-center` | `calculus-1`, `calculus-2`, `calculus-3`, `differential-equations`, `general-chemistry-1`, `general-chemistry-2`, `linear-algebra`, `organic-chemistry`, `physics-em`, `physics-mechanics` | 240 | 240 | 8 |

## Per-Site Resource & Cross-Zone Service Declarations

All 9 canonical `settlement-002` resources are accounted for explicitly on every site without imputing unmodeled physical flows:

| Resource | Direction | Crewed sites (6) | Uncrewed `satellite-platform` | Status | Basis |
| --- | --- | ---: | ---: | --- | --- |
| `electricity_kwh_per_day` | `demand` | `3.695` | `0.0` | `declared_assumption` | `24.633333 crew-h/d × 0.15 kW` workstation/local reader share on crewed sites (HVAC/lighting excluded); `0.0` onsite on uncrewed platform |
| `crew_hours_per_day` | `demand` | `24.633333` | `0.0` | `declared_assumption` | `739` authored lessons across 33 partial courses × `1 h/lesson` planning allowance / `30 d` on crewed sites (`workload.estimated_total_hours = null`); `0.0` onsite on uncrewed platform |
| `water_l_per_day` | `demand` | `null` | `null` | `not_assessed` | Digital courseware only; facility water not modeled |
| `floor_area_m2` | `demand` | `null` | `null` | `not_assessed` | No architectural training-center floor sizing |
| `robot_hours_per_day` | `demand` | `null` | `null` | `not_assessed` | Educational robotics lessons only; no physical robot allocation |
| `drone_flight_minutes_per_day` | `demand` | `null` | `null` | `not_assessed` | Synthetic teaching worksheets only; no physical drone flight scheduling |
| `oxygen_kg_per_day` | `demand` | `null` | `null` | `not_assessed` | Metabolic oxygen modeled by `life-support` |
| `consumables_kg_per_day` | `demand` | `null` | `null` | `not_assessed` | Digital courseware and virtual bench simulations only |
| `food_kcal_per_day` | `demand` | `null` | `null` | `not_assessed` | Resident caloric demand modeled outside courseware repo |

Declared cross-zone services:

- **Provides `crew_training`** (`counterpart_zone: null`, `status: "derived"`): 33 partial, unreviewed, formative-only interactive STEM/habitat/agriculture/construction/bioengineering/robotics courses (`739` authored lessons mapped across all 10 zones and 6 crewed sites; `satellite-platform` marked `not_applicable`), local study calculators, and virtual bench-practice protocols.
- **Needs `power_and_water_utilities`** (`counterpart_zone: "life-support"`, `status: "declared_assumption"`): electrical bus power for training-center workstations and the local reader (`3.695 kWh/day` on each of the 6 crewed sites; `0.0 kWh/day` on uncrewed `satellite-platform`).
- **Needs `evidence_desk`** (`counterpart_zone: "medical-research"`, `status: "planned"`): planned link-only cross-study citation and availability-status provenance coordination.
