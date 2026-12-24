# Structural Design & Site Civil Systems

**Maturity: partial. Version: 0.3.0.**

Upper-division quantitative structural design and site civil engineering connecting ASD/LRFD load combinations and seismic Equivalent Lateral Force (ELF) distributions, Muller-Breslau influence lines and indeterminate beam/frame analysis, reinforced concrete flexural and shear design (Whitney stress block and $V_c + V_s$), structural steel compression buckling (Euler–Johnson $KL/r$) and connections, lateral force-resisting braced and moment frames, Terzaghi shallow-foundation bearing capacity and 1D consolidation settlement, Rankine/Coulomb retaining walls and slope stability, site grading earthwork balancing, Rational and SCS Curve Number stormwater runoff, Modified Puls detention routing and Manning open-channel hydraulics, 2D seepage flow nets and trenching, serviceability monitoring, and coupled facility structural–site trade-offs across synthetic models.

## Prerequisites

Engineering Statics (`statics`), Mechanics of Materials (`mechanics-of-materials`), Construction Engineering, Structural Systems & Site Infrastructure (`construction-engineering`), and Fluid Mechanics (`fluid-mechanics`) are required planned prerequisites; Materials Science (`materials-science`) and Agriculture, Construction and Closed-Loop Habitats (`agriculture-construction-habitats`) are recommended. These planned dependencies establish no university equivalency, academic credit, or Professional Engineer (PE) authority.

## Authored outcomes

- Formulate ASD/LRFD load combinations, seismic Equivalent Lateral Force (ELF) distributions, Muller-Breslau influence lines, virtual-work deflections, and indeterminate beam/frame solutions.
- Design and check reinforced concrete beams in flexure and shear (Whitney stress block, $V_c + V_s$), steel compression/tension members and connections (Euler–Johnson $KL/r$, welds), and lateral braced/moment frames.
- Evaluate shallow foundation Terzaghi bearing capacity, 1D consolidation settlement, Rankine/Coulomb retaining wall stability, slope safety factors, hydrostatic mat uplift, and strap-footing equilibrium.
- Compute site grading cut-fill balances, Rational/SCS stormwater runoff, Modified Puls detention routing, Manning open-channel flow, 2D seepage piping margins, braced trench loads, and serviceability deflections.
- Reconcile synthetic structural-geotechnical monitoring and runoff traces (`SG01`–`SG06`) while flagging pore-pressure dissipation lags and preserving blank unrecorded channels and correlated campaign provenance.
- Synthesize coupled structural, geotechnical, and hydrologic constraints across integrated facility concepts and separate mathematical parameter identifiability from PE stamping or building-permit authority.

## Proposed 14-week schedule

This is a proposed unreviewed scope, not a measured semester. Every week lists its readings and activities, public formative item counts, and retrieval card counts.

| Week | Readings and activities | Items | Cards |
| --- | --- | ---: | ---: |
| 1 | [Structural Load Paths, ASD/LRFD Load Combinations & Equivalent Lateral Force](modules/01-load-combinations-seismic-elf.md) | 7 | 5 |
| 2 | [Influence Lines & Indeterminate Beam/Frame Analysis](modules/02-influence-lines-indeterminate-analysis.md) | 9 | 5 |
| 3 | [Reinforced Concrete Flexural & Shear Design](modules/03-reinforced-concrete-flexure-shear.md) | 7 | 5 |
| 4 | [Steel Tension, Compression Buckling & Bolted/Welded Connections](modules/04-steel-buckling-connections.md) | 7 | 5 |
| 5 | [Lateral Force-Resisting Braced & Moment Frames](modules/05-lateral-braced-moment-frames.md) | 7 | 5 |
| 6 | [Shallow Foundation Bearing Capacity & 1D Consolidation Settlement](modules/06-shallow-footing-bearing-consolidation.md) | 7 | 5 |
| 7 | [Retaining Wall Lateral Earth Pressures & Slope Stability](modules/07-retaining-walls-slope-stability.md) | 7 | 5 |
| 8 | [Site Grading, Cut-Fill Earthwork Balancing & Stormwater Runoff](modules/08-site-grading-stormwater-runoff.md) | 9 | 5 |
| 9 | [Stormwater Detention Routing & Open-Channel / Culvert Hydraulics](modules/09-detention-routing-channel-hydraulics.md) | 7 | 5 |
| 10 | [Foundation Seepage, Underdrainage & Utility Trenching](modules/10-seepage-underdrainage-trenching.md) | 7 | 5 |
| 11 | [Serviceability, Time-Dependent Deflections & Geotechnical Monitoring](modules/11-serviceability-creep-monitoring.md) | 7 | 5 |
| 12 | [Foundation Uplift, Seismic Hydrodynamic Coupling & Strap/Tie-Beam Transfer](modules/12-uplift-hydrodynamic-tiebeam.md); [Virtual Lab: Structural-Geotechnical Monitoring & Drainage Trace Reconciliation](labs/structural-geotech-monitoring-lab.md) | 13 | 9 |
| 13 | [Coupled Structural-Geotechnical-Hydrologic Facility Trade-Offs](modules/13-coupled-facility-tradeoffs.md); [Integrated Facility Structural-Site Design Audit Project Guide (Optional, Ungraded)](assignments/facility-structural-site-project-guide.md) | 12 | 8 |
| 14 | [Cumulative Quantitative Synthesis: Multi-System Structural-Geotechnical-Hydrologic Limits](modules/14-cumulative-quantitative-synthesis.md); [Case Analysis: Parameter Identifiability & Model Discrimination in Structural-Geotechnical Systems](modules/15-model-identifiability-case-analysis.md) | 12 | 8 |

## Assessment and study policy

Current formative inventory (version 0.3.0, formative-only): 17 modules/lessons (modules 01–12 deepened to university first-principles KaTeX derivation rigor with quantitative scaling tables and model-breakdown confounders), 118 public practice items (numeric, symbolic, interactive graph, data interpretation, multiple-select, and single-choice, with 17 seeded `authored-variants-v1` variants across numeric items), 80 retrieval cards, 1 synthetic CSV structural-geotechnical monitoring virtual lab (`labs/structural-geotech-monitoring-lab.md`), 1 optional integrated facility structural-site project guide (`assignments/facility-structural-site-project-guide.md`) with rehearsal and candidate CSVs, and 6 self-assessment Case studio entries. All checks are ungraded formative-only practice with unlimited retries and no academic credit.

## Scope exclusions and limitations

All structural sections, soil profiles, piezometer traces, storm intensities, and facility candidates are original synthetic teaching models. Professional Engineer (PE) stamping, municipal building-permit or code-compliance approval, structural design authorization, OSHA excavation/shoring sign-off, FEMA floodplain certification, contractor bidding, and human clinical dosing are explicitly excluded. Workload is unmeasured (`null`) and qualified subject-matter review has not yet been performed.

## Sources and licensing

Original content is licensed under CC-BY-4.0 and developed with substantial AI assistance. Link-only curriculum comparators (MIT OCW 1.050, 1.051, 1.054/1.541, 1.361, 1.364, 1.72) and public technical references (Engineering LibreTexts Structural Analysis, USGS Water Science School, NIST Materials and Structural Systems Division) are recorded in `source-map.json` and `content/sources/registry.json` with zero imported prose, figures, problems, or datasets.
