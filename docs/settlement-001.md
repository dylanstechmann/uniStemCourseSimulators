# Settlement-001 Contribution (`training-center`)

> **AI-assisted personal hobby and learning prototype.** All quantities, zone mappings,
> and service links in this document and its JSON artifacts are synthetic and illustrative.
> Every course package in `uniStemCourseSimulators` remains **partial, unreviewed, and
> formative-only**; no academic credit, accreditation, university equivalency, course
> completion, or operational competency is claimed. `BG-001..015` remain **UNRESOLVED**
> and `sustainability` remains **`not_assessed`**. No physical, habitation, life-support,
> clinical, biological, agronomic, or construction readiness is claimed.

## Provenance & Pinned Digests

- **Repository / Zone:** `uniStemCourseSimulators` → `training-center` (*STEM Training & Simulation Center*)
- **Default site:** `earth-subsurface` (`horizon_days = 30`, `population.residents = 24`)
- **Contract schema:** `settlement-contribution/1` against `settlement-scenario/1` (`settlement-001`)
- **Upstream scenario contract & validator credit:** `habitat-resource-sandbox` (`settlement.py`, link-only reference; `scenario.json` vendored byte-exact)
- **Vendored scenario file:** [`examples/settlement-001/scenario.json`](../examples/settlement-001/scenario.json)
  - Size: `6432` bytes
  - SHA-256: `7f0afd3e4553a3ba2560fba8256aba6ba68c4c8fb0c75b495e51cb2317f73e00`
- **Emitted contribution file (frozen Phase 2 snapshot):** [`examples/settlement-001/contribution.json`](../examples/settlement-001/contribution.json)
  - Size: `7931` bytes
  - SHA-256: `1bdfdeba1080934a0c42df7090ee28809a0f5496128a38c64aadd08d0cec53f3`
  - Pinned by `habitat-resource-sandbox` hub balance commit `ea23ff22`
- **Vendored hub balance CSV (for Lesson 16):** [`content/courses/agriculture-construction-habitats/labs/settlement-001-balance.csv`](../content/courses/agriculture-construction-habitats/labs/settlement-001-balance.csv)
  - Size: `690` bytes
  - SHA-256: `1f316d2cb7da83cb782042406801cd2b065cad6a9f2cc16baf88fc4cb5bbc594`
- **Development disclosure:** Authored and verified by coding agents; owner review and approval of the synthetic curriculum-to-zone mapping and workstation energy assumptions remain pending.

## Frozen snapshot vs live catalog

`examples/settlement-001/contribution.json` is intentionally kept byte-identical to the **Phase 2 frozen snapshot** consumed by the `settlement-001` hub balance (`habitat-resource-sandbox` commit `ea23ff22`), while `tools/settlement_contribution.py` continues reading the true live `content/courses/*/course.json` catalog without any lesson exclusion filter:

| State | Authored lessons | `crew_hours_per_day` (30 d) | `electricity_kwh_per_day` (`× 0.15 kW`) | Status |
| --- | ---: | ---: | ---: | --- |
| Phase 2 frozen snapshot (`examples/settlement-001/contribution.json`) | `738` | `24.6` | `3.69` | Frozen & pinned (`1bdfdeba...`, `7931` bytes) |
| Live catalog after Lesson 16 (`agriculture-construction-habitats` 0.9.0) | `739` (`+1`) | `24.633333` | `3.695` | Live deterministic emission |

Re-emission of `contribution.json` to pick up Lesson 16 (and any subsequent curriculum updates) is deferred to a future `settlement-002` wave so cross-repository `settlement-001` pins remain consistent.

## CLI Commands

All commands use Python 3 standard library only and operate deterministically from `content/courses/*/course.json` and the vendored scenario file:

```sh
# Verify scenario pin, frozen Phase 2 snapshot pin/schema, and deterministic live emission
python3 tools/settlement_contribution.py check

# Emit canonical settlement-contribution/1 JSON from the live catalog (for a future settlement-002 wave)
python3 tools/settlement_contribution.py emit --out /tmp/live-contribution.json

# Print the live per-zone curriculum-hours & zone-coverage report (markdown or json)
python3 tools/settlement_contribution.py map --format markdown
python3 tools/settlement_contribution.py map --format json
```

## Curriculum-Hours & Zone-Coverage Summary

`tools/settlement_contribution.py` reads all **33** partial course manifests under `content/courses/*/course.json` (**738** authored lessons across **409** declared instructional weeks) and partitions them across all **10** `settlement-001` zones so every course is counted in exactly one primary zone (secondary cross-links are reported separately and never double-counted).

Every current `course.json` manifest explicitly declares `workload.estimated_total_hours = null` and `workload.estimated_hours_per_week = null` (*Not measured*). Rather than imputing measured workload or calling a synthetic planning allowance `derived`, the emitter applies an explicitly declared synthetic planning allowance (**1 h/lesson × 1 cohort pass / 30 days**) and records `crew_hours_per_day` with `status: "declared_assumption"`:

- **Total synthetic training hours (30-day horizon):** `738 lessons × 1 h/lesson = 738 crew-hours`
- **Daily settlement training demand (`crew_hours_per_day`):** `738 / 30 = 24.6 crew-hours/day` (`1.025 h/resident/day` across 24 residents)
- **Workstation & local reader electricity (`electricity_kwh_per_day`):** `24.6 crew-hours/day × 0.15 kW/active learner-hour = 3.69 kWh/day` (`declared_assumption`; facility HVAC and ambient lighting excluded)

| Zone | Primary courses | Lessons | Horizon hours (30 d) | Daily crew-hours | Secondary cross-links |
| --- | --- | ---: | ---: | ---: | --- |
| `life-support` | `chemical-engineering-foundations`, `chemical-process-design-scale-up`, `transport` | 41 | 41 | 1.366667 | `agriculture-construction-habitats`, `bioreactors`, `circuits`, `differential-equations`, `general-chemistry-1`, `general-chemistry-2`, `physics-em`, `signals-control`, `statics-materials` |
| `farm` | `agriculture-construction-habitats` | 15 | 15 | 0.5 | `general-chemistry-1`, `genetics`, `lab-measurement`, `statistics` |
| `fabrication-yard` | `materials-engineering-fabrication`, `materials-science`, `statics-materials` | 40 | 40 | 1.333333 | `agriculture-construction-habitats`, `chemical-process-design-scale-up`, `physics-mechanics`, `robotics` |
| `robotics-bay` | `circuits`, `robotics` | 54 | 54 | 1.8 | `agriculture-construction-habitats`, `calculus-3`, `linear-algebra`, `materials-engineering-fabrication`, `physics-em`, `physics-mechanics`, `programming`, `signals-control` |
| `drone-ops` | `programming`, `signals-control` | 54 | 54 | 1.8 | `agriculture-construction-habitats`, `calculus-3`, `circuits`, `differential-equations`, `linear-algebra`, `robotics`, `statistics` |
| `bio-lab` | `biomaterials`, `bioreactors`, `cell-culture-practice`, `cellular-biomechanics`, `lab-biosafety`, `lab-measurement` | 92 | 92 | 3.066667 | `biochemistry`, `cell-biology`, `chemical-engineering-foundations`, `differential-equations`, `general-chemistry-2`, `geroscience`, `materials-science`, `organic-chemistry`, `transport` |
| `gene-editing-evidence` | `biochemistry`, `genetics` | 76 | 76 | 2.533333 | `agriculture-construction-habitats`, `cell-biology`, `lab-biosafety`, `statistics` |
| `medical-research` | `cell-biology`, `geroscience`, `statistics` | 99 | 99 | 3.3 | `biochemistry`, `biomaterials`, `cell-culture-practice`, `cellular-biomechanics`, `genetics`, `lab-biosafety`, `lab-measurement`, `organic-chemistry`, `physiology`, `programming` |
| `neonatal-support-research` | `physiology` | 27 | 27 | 0.9 | `transport` |
| `training-center` | `calculus-1`, `calculus-2`, `calculus-3`, `differential-equations`, `general-chemistry-1`, `general-chemistry-2`, `linear-algebra`, `organic-chemistry`, `physics-em`, `physics-mechanics` | 240 | 240 | 8 | _none_ |

## Resource & Service Declarations

All 9 canonical `settlement-001` resources are accounted for explicitly without imputing unmodeled physical flows:

| Resource | Direction | Value | Status | Basis |
| --- | --- | ---: | --- | --- |
| `electricity_kwh_per_day` | `demand` | `3.69` | `declared_assumption` | `24.6 crew-hours/day × 0.15 kW` workstation/display/local reader share (HVAC/lighting excluded) |
| `crew_hours_per_day` | `demand` | `24.6` | `declared_assumption` | `738` authored lessons across 33 partial courses × declared `1 h/lesson` planning allowance / `30 d` (`workload.estimated_total_hours = null` in all manifests) |
| `water_l_per_day` | `demand` | `null` | `not_assessed` | Digital courseware only; facility water not modeled |
| `floor_area_m2` | `demand` | `null` | `not_assessed` | No architectural training-center floor sizing |
| `robot_hours_per_day` | `demand` | `null` | `not_assessed` | Educational robotics lessons only; no physical robot allocation |
| `drone_flight_minutes_per_day` | `demand` | `null` | `not_assessed` | Synthetic teaching worksheets only; no physical drone flight scheduling |
| `oxygen_kg_per_day` | `demand` | `null` | `not_assessed` | Metabolic oxygen modeled by `life-support` |
| `consumables_kg_per_day` | `demand` | `null` | `not_assessed` | Digital courseware and virtual bench simulations only |
| `food_kcal_per_day` | `demand` | `null` | `not_assessed` | Resident caloric demand modeled outside courseware repo |

Declared cross-zone services:

- **Provides `crew_training`** (`counterpart_zone: null`, `status: "derived"`): 33 partial, unreviewed, formative-only interactive STEM/habitat/agriculture/construction/bioengineering/robotics courses (738 lessons), local study calculators, and virtual bench-practice protocols.
- **Needs `power_and_water_utilities`** (`counterpart_zone: "life-support"`, `status: "declared_assumption"`): electrical bus power for training-center workstations and the local reader (`3.69 kWh/day`).
- **Needs `evidence_desk`** (`counterpart_zone: "medical-research"`, `status: "planned"`): planned link-only cross-study citation and availability-status provenance coordination.
