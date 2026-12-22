# Fabrication readiness levels (R0–R5), physical bounds and release-gate holds

**Status:** Original reading in partial Materials Engineering for Fabrication 0.4.0; unreviewed and formative-only. All parts, mass bounds, measurements, roles, and ladder records are fictional and synthetic. Fabrication readiness is the review objective, never an achieved claim. No machine instructions, feeds/speeds, slicer profiles, standard-specific compliance, or production release is supplied.

## Learning objectives

1. Classify digital and physical artifacts across the shared R0–R5 fabrication readiness ceilings without inflating illustrative meshes or automated slicer outputs into hardware validation.
2. Derive shell-plus-infill mass conservation bounds, catalog-vs-slicer gaps, measured-vs-slicer percentage errors, and first-order measurement uncertainty propagation from a synthetic readiness ledger.
3. Enforce role-only zero-PII attribution, positive balance/caliper uncertainty, and fail-closed `evidence_gaps_remain` holds whenever any rule or R5 boundary is violated.

## 1. Why a staged readiness ladder separates visuals from physical parts

Hardware reviews break down when an illustrative concept render or an automated slicer estimate is treated as a verified build. A staged **fabrication readiness ladder (R0–R5)** assigns every artifact class an explicit ceiling that software cannot override: **automated tools set at most R0–R2**, **R3–R4 require owner-measured physical hardware with positive uncertainty and zero-PII role attribution**, and **R5 (Manual Owner Release)** remains exclusively a named authorized human release decision outside all tools and measurement logs.

| Level | Artifact Class & Required Evidence | Quantitative Ceiling Rule & Hold Boundary |
| --- | --- | --- |
| **R0** | Concept envelope or illustrative scene-unit mesh | Arbitrary-unit GLBs cap strictly at **R0**; non-printable concept CAD caps at **R0/R1** with `slicing_applicable = false`. |
| **R1** | Geometry-screened CAD in physical millimeters | Manifold, thin-wall, or printability flags disable slicing and hold the artifact at **R1**. |
| **R2** | Automated tool-estimated printable geometry | Automated slicers and solid-volume bound checks establish at most **R2** ($m_{\text{slice}} \le \rho_s V_{\text{solid}}$). |
| **R3** | Owner-measured physical print | Requires physical balance/caliper data with $u(m_m) > 0$, $u(L_m) > 0$, and zero-PII role attribution. |
| **R4** | Owner-measured and functionally tested sample | Adds declared synthetic functional verification pass while keeping mandatory uncertainty and zero PII; still unreleased. |
| **R5** | Manual owner release | Strictly outside automated software and CSV logs. Any tool or file claiming **R5** fails closed immediately. |

This staged discipline aligns with `agriculture-construction-habitats`: in [Construction gates and staged build evidence](#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-15), fifteen synthetic gates (`BG-001` through `BG-015`) remain `UNRESOLVED` with `eligible_for_fabrication: false` even after predecessor math closes, while [Settlement resource balance and cross-zone dependencies](#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-16) and [Multi-site settlement bottlenecks](#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-17) keep unassessed metrics explicit and tag inapplicable contexts as `not_applicable`.

## 2. First-principles derivations: volumetric mass conservation and error uncertainty

### A. Solid-volume upper bound and shell-plus-infill mass model

Consider a watertight CAD solid of total volume $V_{\text{solid}}$ ($\text{cm}^3$) printed from feedstock of nominal solid density $\rho_s$ ($\text{g/cm}^3$) without unmodeled sacrificial supports. Partition the CAD volume into fully dense outer perimeters plus top/bottom skins ($V_{\text{shell}}$) and an interior core ($V_{\text{core}} = V_{\text{solid}} - V_{\text{shell}}$) filled at nominal volumetric infill fraction $\phi_{\text{infill}} \in [0, 1]$. Mass conservation yields the idealized part-only slicer mass prediction:

$$m_{\text{slice}} = \rho_s \left[V_{\text{shell}} + \phi_{\text{infill}}\left(V_{\text{solid}} - V_{\text{shell}}\right)\right].$$

Because $0 \le \phi_{\text{infill}} \le 1$ and $V_{\text{shell}} \le V_{\text{solid}}$, the effective solid fraction $f_{\text{eff}} = \frac{V_{\text{shell}} + \phi_{\text{infill}} V_{\text{core}}}{V_{\text{solid}}}$ obeys $f_{\text{eff}} \le 1$, proving the strict physical **solid-volume upper bound**:

$$m_{\text{slice}} \le m_{\text{solid,bound}} = \rho_s\, V_{\text{solid}}.$$

Any part-only slicer estimate exceeding $m_{\text{solid,bound}}$ immediately exposes a unit-scale error (such as inch-vs-millimeter or scene-unit export mismatch), corrupt mesh manifoldness, or unlogged support mass. Note also that applying $\phi_{\text{infill}}$ directly to total $V_{\text{solid}}$ ignores the solid outer shells and severely underpredicts mass on thin-walled parts where $V_{\text{shell}} / V_{\text{solid}}$ is large.

During R2 review, tracking the **catalog-vs-slicer mass gap** separates preliminary BOM estimates ($m_{\text{cat}}$) from geometry-based estimates ($m_{\text{slice}}$):

$$\Delta m_{\text{cat}} = m_{\text{cat}} - m_{\text{slice}}.$$

### B. Measured-vs-slicer discrepancy and first-order uncertainty propagation

At R3 and R4, an owner weighs the physical part on a calibrated balance, recording measured mass $m_m$ with positive standard uncertainty $u(m_m) > 0$ and caliper uncertainty $u(L_m) > 0$. Anchoring relative percentage discrepancy to the measured physical truth $m_m$ (never to the unverified slicer estimate $m_s$) gives:

$$e_{\%} = \frac{|m_m - m_s|}{m_m} \times 100\%.$$

Why is positive balance uncertainty $u(m_m)$ mathematically indispensable? Write the fractional discrepancy for $m_m > m_s$ as $e = 1 - m_s / m_m$ (with deterministic slicer output $m_s$). Differentiating with respect to measured mass $m_m$ gives the first-order sensitivity coefficient and propagated standard uncertainty $u(e)$:

$$\left|\frac{\partial e}{\partial m_m}\right| = \frac{m_s}{m_m^2} \implies u(e) = \frac{m_s}{m_m^2}\,u(m_m), \qquad u(e_{\%}) = \frac{m_s}{m_m^2}\,u(m_m) \times 100\%.$$

Simultaneously, the standardized discrepancy ratio $z = \frac{|m_m - m_s|}{u(m_m)}$ separates genuine systematic fabrication bias (for example, $z \gg 3$ indicating extrusion flow-rate error, absorbed moisture, or wrong nominal density) from routine balance noise ($z \lesssim 2$). Without $u(m_m) > 0$, $z$ is undefined and measurement evidence fails closed.

### C. Fail-closed hold predicate

Formalizing the readiness-ladder hold rule for every record $r$ with claimed level $L_{\text{claim}} \in \{0,\dots,5\}$ and maximum permitted level $L_{\max}$:

$$\text{hold}(r) = \mathbf{1}\!\left[L_{\text{claim}} > L_{\max}\right] \lor \mathbf{1}\!\left[L_{\text{claim}} = 5\right] \lor \mathbf{1}\!\left[\text{PII}(r)\right] \lor \mathbf{1}\!\left[L_{\text{claim}} \in \{3, 4\} \land \left(u(m_m) \le 0 \lor u(L_m) \le 0\right)\right].$$

Whenever $\text{hold}(r) = 1$, row validation enters `hold-rule-violation` and disposition locks to `evidence_gaps_remain`.

## 3. Worked examples from the synthetic readiness ladder

Download [readiness-ladder.csv](../labs/readiness-ladder.csv) (served at `/api/v1/courses/materials-engineering-fabrication/resources/labs/readiness-ladder.csv`). Every row is tagged `synthetic-original`:

1. **R0 and R1 non-printable rows (`RL01`–`RL03`):** `RL01` (`concept-bucket-frame-envelope`) is full-scale concept CAD (`slicing_applicable = false`), capped at `R0/R1`. `RL02` (`illustrative-stage-housing-glb`) uses `arbitrary-scene-units`, capping strictly at **R0**. `RL03` (`flagged-sensor-mount-cad`) carries `geometry_flagged = true`, capping at **R1** despite its $28.0 \times 1.25 = 35.0\text{ g}$ solid bound.
2. **R2 slicer bounds (`RL04`, `RL05`) and shell-plus-infill check:** In `RL04`, $V_{\text{solid}} = 40.0\text{ cm}^3$ and $\rho_s = 1.25\text{ g/cm}^3$ give $m_{\text{solid,bound}} = 50.0\text{ g}$ (bounding $m_s = 36.0\text{ g}$) and $\Delta m_{\text{cat}} = 45.0 - 36.0 = 9.0\text{ g}$. In `RL05`, $60.0 \times 1.20 = 72.0\text{ g}$ bounds $56.0\text{ g}$ with $\Delta m_{\text{cat}} = 68.0 - 56.0 = 12.0\text{ g}$. Separately, for a fictional R2 part with $V_{\text{solid}} = 50.0\text{ cm}^3$, $V_{\text{shell}} = 18.0\text{ cm}^3$, $\phi_{\text{infill}} = 0.25$, and $\rho_s = 1.25\text{ g/cm}^3$:
   $$m_{\text{slice}} = 1.25 \times [18.0 + 0.25(50.0 - 18.0)] = 1.25 \times 26.0 = 32.5\text{ g} \le 62.5\text{ g}.$$
   Applying $\phi_{\text{infill}} = 0.25$ to the entire $50.0\text{ cm}^3$ would wrongly predict $15.625\text{ g}$.
3. **R3 and R4 owner measurements (`RL06`, `RL07`):** `RL06` weighs $40.0 \pm 0.2\text{ g}$ ($\pm 0.05\text{ mm}$) under role `bench-metrology-operator`, giving $e_{\%} = |40.0 - 36.0| / 40.0 \times 100\% = 10.0\%$ with $u(e_{\%}) = (36.0 / 40.0^2)(0.2) \times 100\% = 0.45\%$ and $z = 4.0 / 0.2 = 20$ (clear systematic bias, not balance noise). `RL07` weighs $64.0 \pm 0.25\text{ g}$ against $56.0\text{ g}$, giving $e_{\%} = 12.5\%$; with `passed-synthetic` verification and zero PII, `RL07` alone reaches `synthetic_review_complete` (still leaving R5 outside all tools).
4. **Automatic holds (`RL08`–`RL10`):** `RL08` omits uncertainty, `RL09` embeds an email address in `operator_role` (PII violation), and `RL10` records a tool claiming **R5**; all three fail closed to `evidence_gaps_remain`.

## 4. Fabrication failure modes and model-boundary limits

1. **Unit and density-assumption drift:** Exporting STL meshes in centimeters or arbitrary scene units violates $m_{\text{slice}} \le \rho_s V_{\text{solid}}$ or distorts printed scale by orders of magnitude; absorbed filament moisture and filler loading shift true $\rho_s$ away from nominal datasheet values.
2. **PII leakage into permanent build ledgers:** Storing personal emails or phone numbers in machine logs violates privacy hygiene; strictly role-only identifiers (`bench-metrology-operator`) preserve auditability without PII.
3. **Confusing R4 synthetic pass with R5 release:** Even a valid R4 physical sample proves only single-sample dimensional and functional agreement; production authorization requires manual R5 human sign-off outside software.

## 5. Portfolio links and scope

The owner's [follow-me-drone-agent](https://github.com/dylanstechmann/follow-me-drone-agent), [open-construction-equipment](https://github.com/dylanstechmann/open-construction-equipment), and [bioprinting-workbench](https://github.com/dylanstechmann/bioprinting-workbench) repositories are personal hobby and learning projects linked solely for readiness-boundary context (the former draft `open-perfusion-rig` repository was retired by the owner). No code, CAD, mesh, measurement file, or validation claim is imported, and this package remains partial, unreviewed, and formative-only.
