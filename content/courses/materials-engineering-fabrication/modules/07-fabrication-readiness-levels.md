# Fabrication readiness levels (R0–R5), physical bounds and release-gate holds

**Status:** Original reading in partial Materials Engineering for Fabrication 0.2.0; unreviewed and formative-only. All parts, mass bounds, measurements, roles and ladder records are fictional and synthetic. Fabrication readiness is the review objective, never an achieved claim. No machine instructions, slicer profiles, standard-specific compliance or production release is supplied.

## Learning objectives

1. Classify digital and physical artifacts across the shared R0–R5 fabrication readiness ceilings without inflating concept visuals or slicer estimates into physical validation.
2. Recompute solid-volume mass upper bounds, catalog-vs-slicer mass gaps and owner-measured vs slicer-estimated percentage errors from a synthetic readiness ledger.
3. Enforce role-only attribution, mandatory measurement uncertainty and fail-closed `evidence_gaps_remain` holds whenever uncertainty is missing, PII appears or an automated tool claims R5.

## Why a staged readiness ladder separates digital visuals from physical prints

Design reviews frequently fail when an illustrative mesh or an automated slicer preview is mistaken for a verified part. A staged fabrication readiness ladder prevents that confusion by assigning each artifact class a strict maximum level that automated software cannot bypass. Across this survey and its linked hobby projects, readiness spans six explicit tiers from **R0** through **R5**, where **tools set only R0–R2** and **R5 (Released)** remains exclusively a manual owner decision outside all automated tools and measurement logs.

| Level | Artifact class and required evidence | Ceiling rule and boundary |
| --- | --- | --- |
| **R0** | Concept envelope or illustrative scene-unit mesh | Arbitrary-unit visual GLBs cap strictly at **R0**; non-printable full-scale concept CAD caps at **R0/R1** with slicing disabled. |
| **R1** | Geometry-screened CAD in physical millimeters | Geometry or printability flags block slicing (`slicing_applicable = false`) and hold the part at **R1**. |
| **R2** | Automated tool-estimated printable geometry | Slicers and bound checks establish at most **R2**; tools verify solid-volume bounds and catalog gaps without touching hardware. |
| **R3** | Owner-measured physical print | Requires an owner measurement record with role-only attribution (zero PII) and explicit mass plus dimensional uncertainty. |
| **R4** | Owner-measured and functionally tested sample | Adds a declared synthetic verification pass while retaining mandatory uncertainty and role-only attribution; still not released. |
| **R5** | Manual owner release | Outside automated tooling and measurement files. Any tool or file claiming **R5** or `released: true` must fail closed immediately. |

This separation mirrors the staged construction and settlement gates in `agriculture-construction-habitats`. In [Construction gates and staged build evidence](#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-15), fifteen synthetic gates (`BG-001` through `BG-015`) stay `UNRESOLVED` with `eligible_for_fabrication: false` even when the predecessor arithmetic closes cleanly. Similarly, [Settlement resource balance and cross-zone dependencies](#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-16) and [Multi-site settlement bottlenecks](#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-17) keep unassessed metrics visible and classify inapplicable environments as `not_applicable` rather than inventing readiness. An arithmetic pass at R2 never substitutes for physical measurement at R3, functional testing at R4 or human authorization at R5.

## Physical sanity equations: solid bounds, catalog gaps and slicer errors

Before printing, automated R2 checks test two independent relationships using synthetic dimensions and nominal material density:

> Solid-volume upper bound (g): `m_solid_bound = solid_volume_cm3 × nominal_density_g_cm3`

> Catalog-vs-slicer mass gap (g): `catalog_slicer_gap_g = catalog_mass_g − slicer_estimated_mass_g`

A part-only slicer mass estimate below 100% infill cannot exceed the solid-volume upper bound unless unmodeled sacrificial supports are present; exceeding the solid bound flags a unit or scale error before filament is ever extruded. Meanwhile, tracking the catalog-vs-slicer gap separates early concept BOM target masses from actual geometry-based estimates.

Once a physical sample is printed and weighed at R3 or R4, the reviewer compares owner-measured mass against the slicer estimate relative to the measured ground truth:

> Measured-vs-slicer percentage error (%): `error_pct = |measured_mass_g − slicer_estimated_mass_g| / measured_mass_g × 100`

Dividing by `measured_mass_g` anchors the percentage discrepancy to the physical balance reading rather than the unverified tool prediction. Notice also that a physical scale reading without stated balance uncertainty (`grams_uncertainty_g`) and caliper uncertainty (`dimension_uncertainty_mm`) cannot establish R3 or R4 readiness: an uncalibrated single number hides repeatability and resolution limits.

## Worked examples from the synthetic readiness ladder

Download [readiness-ladder.csv](../labs/readiness-ladder.csv) (served at `/api/v1/courses/materials-engineering-fabrication/resources/labs/readiness-ladder.csv`). Every row is marked `synthetic-original` and demonstrates one readiness tier or fail-closed hold condition:

1. **R0 and R1 non-printable rows (`RL01`–`RL03`).** `RL01` (`concept-bucket-frame-envelope`) is a full-scale concept CAD envelope (`mm-full-scale`) marked `slicing_applicable = false`, capped within `R0/R1`. `RL02` (`illustrative-stage-housing-glb`) uses `arbitrary-scene-units`, so it caps strictly at **R0**. `RL03` (`flagged-sensor-mount-cad`) carries `geometry_flagged = true`, capping it at **R1** despite a `35.0 g` (`28.0 × 1.25`) solid-volume bound.
2. **R2 slicer-estimated parts (`RL04` and `RL05`).** For `RL04` (`synth-manifold-bracket-a`), solid volume `40.0 cm³` and nominal density `1.25 g/cm³` give `m_solid_bound = 40.0 × 1.25 = 50.0 g`, bounding the `36.0 g` slicer estimate. Subtracting `36.0 g` from the `45.0 g` catalog target gives `catalog_slicer_gap_g = 45.0 − 36.0 = 9.0 g`. For `RL05` (`synth-gimbal-collar-b`), `60.0 cm³ × 1.20 g/cm³ = 72.0 g` bounds the `56.0 g` slicer estimate, and `68.0 − 56.0 = 12.0 g` records the catalog gap. Both rows remain capped at **R2** with `evidence_gaps_remain` because no physical print has been measured.
3. **R3 and R4 owner-measured prints (`RL06` and `RL07`).** `RL06` weighs `40.0 g` with explicit uncertainties `±0.2 g` and `±0.05 mm` under role-only attribution `bench-metrology-operator`. Its error relative to measured mass is `|40.0 − 36.0| / 40.0 × 100 = 10.0%`. `RL07` weighs `64.0 g` (`±0.25 g`, `±0.04 mm`) against a `56.0 g` slicer estimate, giving `|64.0 − 56.0| / 64.0 × 100 = 12.5%`. Because `RL07` also passes its synthetic verification check (`passed-synthetic`) with role-only attribution and zero PII, it is the sole row assigned `synthetic_review_complete`—which confirms only the fictional R0–R4 checklist, leaving manual **R5** release outside the course.
4. **Automatic fail-closed hold rows (`RL08`–`RL10`).** `RL08` omits `grams_uncertainty_g` and `dimension_uncertainty_mm`, triggering `hold-rule-violation` (`missing_uncertainty`). `RL09` embeds a fictional email string in `operator_role` instead of a role-only identifier, triggering `pii_violation`. `RL10` records an automated slicer tool claiming `R5`, exceeding the `R2` automated ceiling and violating the manual-only `R5` boundary (`attempted_r5_tool_claim`). All three rows automatically resolve to `evidence_gaps_remain`.

## Common mistakes and link-only portfolio context

Do not divide solid volume by density when computing a mass upper bound, add catalog and slicer masses instead of subtracting, or divide slicer error by the slicer prediction instead of the measured mass. Do not allow an illustrative GLB mesh to pass R0, a full-scale non-printable CAD concept to claim printability, or a tool/measurement file to write `R5`. Keep operator records strictly role-only so personal emails or phone numbers never enter readiness metadata.

The owner’s [follow-me-drone-agent](https://github.com/dylanstechmann/follow-me-drone-agent), [open-perfusion-rig](https://github.com/dylanstechmann/open-perfusion-rig), [open-construction-equipment](https://github.com/dylanstechmann/open-construction-equipment) and [bioprinting-workbench](https://github.com/dylanstechmann/bioprinting-workbench) repositories are personal hobby and learning projects linked solely for readiness-boundary context—spanning automated CAD/slicer ceilings, mandatory measurement uncertainty without PII, full-scale concept envelopes and illustrative GLB caps. No code, CAD, mesh, measurement file or validation claim is imported, and no owner review or production release is implied.
