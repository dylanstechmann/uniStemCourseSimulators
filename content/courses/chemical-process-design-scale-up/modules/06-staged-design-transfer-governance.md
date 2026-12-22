**Status:** Original, explicitly partial advanced university/industry survey material; unreviewed and formative-only. All species, equipment, records, values and organizations are synthetic and fictional. This is a paper design-review exercise, not an operating, fabrication, safety, validation or release instruction.

# G0–G7 design-transfer and evidence governance

## Learning objectives

- Map G0–G7 evidence contracts across design basis, model verification, scale evidence, equipment integrity, safety/MOC, measurement/control, pilot readiness and transfer/continued verification.
- Derive and recompute numerical verification metrics—RMS residuals, observed order of grid convergence ($p$) and Richardson extrapolation—while maintaining strict separation between mathematical verification and physical validation.
- Enforce responsible human review roles, descriptive closure accounting and fail-closed **HOLD** decisions for every missing, open, stale or unauthorized gate or CAPA requirement.

## 1. Gates are auditable evidence contracts, not calendar milestones

The fictional G0–G7 ladder organizes technical evidence across a chemical process design-transfer lifecycle. It neither reproduces a proprietary corporate standard nor authorizes industrial release. Each gate pairs an explicit evidence contract with named responsible technical roles, deterministic unresolved-state behavior and documented downstream impact. Every artifact must reference the current controlled design-basis and model revision: a meeting sign-in sheet is never technical acceptance, and a visually complete template cannot substitute for verified data.

- **G0 — Design basis:** controlled requirements, named disciplinary roles, BFD/PFD, stream table, lifecycle boundaries and revision trace. Process engineering, operations and leadership coordinate, while safety and quality preserve independent challenge.
- **G1 — Model verification:** governing equations, dimensional consistency, solver convergence tolerances, independent conservation balances, domain-boundary tests and discretization residual audits. Verification confirms that code solves the *declared equations* accurately; validation assesses whether those equations represent *physical reality* adequately.
- **G2 — Scale evidence:** governing dimensionless groups, declared non-similarity distortions, scale-down hypotheses, DOE experimental-unit definitions, measurement-uncertainty budgets and pilot-comparison criteria owned by reaction, transport and scale specialists.
- **G3 — Equipment evidence:** datasheets, conceptual load paths, all-wetted-component compatibility (including seals, gaskets and linings), fabrication travelers, joint traceability, NDE/inspection records, nonconformances and repair/rerating/MOC dossiers owned by mechanical, materials and authorized inspection reviewers.
- **G4 — Safety and MOC:** inherently safer design comparisons, provenance-linked hazard studies (what-if, FMEA, HAZOP, bow-tie), common-cause barrier audits, relief/containment/isolation role boundaries, MOC and PSSR readiness owned by qualified process-safety and operations reviewers.
- **G5 — Measurement and control:** sensor/actuator limits, local FOPDT validity bounds, saturation and anti-windup, strict alarm/control/interlock separation, PAT calibration transfer, autocorrelation-aware SPC and monitoring plans owned by instrumentation, control, operations and quality roles.
- **G6 — Pilot readiness:** integrated authorization package, closed pre-pilot actions, instrument calibration status, personnel training evidence and external regulatory/safe-work approvals. No pilot run sheet or readiness declaration is issued here.
- **G7 — Transfer and continued verification:** receiving-site equivalence review, transferred models and batch records, deviation/OOS/OOT handling, CAPA effectiveness verification, change control and continued process verification owned jointly by receiving operations, engineering, quality and regulatory roles.

## 2. Fail-closed state logic and descriptive coverage ratios

Every gate in this teaching framework accepts strictly three synthetic learning states: `complete-synthetic` (all fictional record fields populated with named synthetic role labels), `open` (an action, residual check or review remains unresolved), and `missing` (required evidence is absent), alongside `unauthorized` when an appropriate named discipline role is absent. None of these labels signifies operational readiness or regulatory clearance. Because safety, compatibility, inspection and acceptance obligations are non-compensatory, **any single open, missing, stale or unauthorized item enforces HOLD** and disposition `evidence_gaps_remain`. No weighted average can excuse a missing gate.

Descriptive coverage ratios help prioritize remaining engineering effort without implying partial approval:

$$C_{\text{gate}} = \frac{N_{\text{complete}}}{N_{\text{total}}} \times 100\%, \qquad C_{\text{CAPA}} = \frac{N_{\text{verified}}}{N_{\text{actions}}} \times 100\%.$$

Six complete gate packages out of eight yield $C_{\text{gate}} = (6/8)\times 100\% = 75\%$, yet the two unresolved gates prevent even `synthetic_review_complete`. Similarly, if $8$ of $10$ CAPA actions have verified effectiveness evidence, $C_{\text{CAPA}} = 80\%$, while the $2$ unverified actions hold G7 open; overdue or reopened items can never be counted as verified.

## 3. First-principles G1 verification: RMS residuals, grid convergence and Richardson extrapolation

### 3.1 Residual norms and mass-closure diagnostics

Numerical verification quantifies how accurately an algorithm solves its stated algebraic or differential system. For a vector of $m$ component or stream residuals $\mathbf{e} = (e_1, e_2, \dots, e_m)$ measured against an independent balance or reference benchmark, the Root-Mean-Square (RMS) residual is:

$$\text{RMS}(\mathbf{e}) = \sqrt{\frac{1}{m}\sum_{k=1}^{m} e_k^2}.$$

Evaluating the synthetic residual vector $[0.2, -0.1, 0.1]$ gives:

$$\text{RMS} = \sqrt{\frac{(0.2)^2 + (-0.1)^2 + (0.1)^2}{3}} = \sqrt{\frac{0.06}{3}} = \sqrt{0.02} \approx 0.14142136\text{ model units}.$$

Note the population divisor $m = 3$ (not $m - 1$, which belongs to sample-variance estimation around an estimated mean). RMS residuals must always be examined alongside signed stream-by-stream errors and physical domain limits: a tiny global RMS can hide an unphysical negative concentration or an energy-conservation violation in one minor purge stream.

### 3.2 Discretization error, observed order of convergence and Richardson extrapolation

When a continuous reactor or transport PDE (such as an axial-dispersion tubular model) is solved numerically on a spatial or temporal grid of spacing $h$, Taylor truncation analysis expands the numerical output $f(h)$ around the exact continuum solution $f_{\text{exact}}$ in powers of $h$:

$$f(h) = f_{\text{exact}} + C\, h^p + \mathcal{O}(h^{p+1}),$$

where $p$ is the asymptotic order of accuracy and $C$ is a solution-dependent error coefficient independent of $h$ inside the asymptotic range. Evaluating the solver on three successively refined uniform grids with constant refinement ratio $r = h_3/h_2 = h_2/h_1 > 1$ ($h_1 < h_2 < h_3$) yields successive differences:

$$f_3 - f_2 \approx C\, h_2^p (r^p - 1), \qquad f_2 - f_1 \approx C\, h_1^p (r^p - 1) = C\left(\frac{h_2}{r}\right)^p (r^p - 1).$$

Dividing the two equations cancels both $C$ and $(r^p - 1)$, yielding:

$$\frac{|f_3 - f_2|}{|f_2 - f_1|} = r^p \implies p = \frac{\ln\!\left(\dfrac{|f_3 - f_2|}{|f_2 - f_1|}\right)}{\ln r}.$$

Once observed order $p$ is confirmed to match the discretization's theoretical order (for instance $p \approx 2$ for centered finite differences), eliminating $C\, h_1^p$ between $f_1$ and $f_2$ produces the **Richardson extrapolated continuum estimate** and an approximate fine-grid discretization error bound:

$$f_{\text{ext}} = f_1 + \frac{f_1 - f_2}{r^p - 1}, \qquad \varepsilon_{h_1} \approx \left|\frac{f_1 - f_2}{r^p - 1}\right|.$$

For a synthetic plug-flow reactor verification test at $r = 2$ with coarse $f_3 = 0.7200$, medium $f_2 = 0.7520$ and fine $f_1 = 0.7600$, $|f_3 - f_2| = 0.0320$ and $|f_2 - f_1| = 0.0080$, so $p = \ln(0.0320/0.0080)/\ln(2) = \ln(4)/\ln(2) = 2.0$, and $f_{\text{ext}} = 0.7600 + 0.0080/(2^2 - 1) = 0.762667$. If observed $p$ drops sharply below the theoretical order (or differences oscillate in sign), coding bugs, flux-limiter clipping, coarse-grid non-asymptotic behavior or singular boundary layers are flagged—keeping G1 open until resolved. Crucially, converging cleanly at $p = 2.0$ verifies only numerical discretization; it provides **zero** evidence that the assumed kinetic rate law matches real chemistry.

## 4. Quantitative G0–G7 gate contract and verification-validation matrix

| Gate | Primary Evidence Contract | Key Quantitative / Audit Check | Responsible Human Roles | Fail-Closed HOLD Trigger |
| --- | --- | --- | --- | --- |
| G0 | Design basis, BFD/PFD, stream table, lifecycle scope | Bidirectional stream ID & revision match | Process, operations, leadership | Missing requirement, boundary or owner |
| G1 | Equations, solver convergence, hand balances, domain checks | $\text{RMS}(\mathbf{e})$, observed order $p = \ln(\Delta_{32}/\Delta_{21})/\ln r$ | Process modeling, independent verifier | Unverified order drop, domain violation or missing digest |
| G2 | Similarity choices, non-similarity bounds, DOE & uncertainty | Matched vs drifting $\Pi$-groups; true $n_{\text{eff}}$ | Reaction, transport, scale specialists | Unmatched governing regime or pooled repeated runs |
| G3 | Datasheets, load paths, all-wetted, traveler, NDE, MOC | $C_{\text{wetted}}$, joint trace, verified NDE closure | Mechanical, materials, authorized inspector | Any missing seal/gasket, partial NDE or open NCR |
| G4 | ISD, HAZOP/FMEA/bow-tie, $\beta$-factor checks, MOC, PSSR | Common-cause audit; relief/containment role check | Process safety, operations | Shared-cause IPL claim or open PSSR/PHA action |
| G5 | Sensor/actuator bounds, FOPDT, control separation, PAT/SPC | Dead-time ratio $L/\tau$; lag-one $r_1$ & $n_{\text{eff}}$ | Controls, instrumentation, quality | Alarm credited as interlock; unverified PAT drift |
| G6 | Integrated pre-pilot package, training, external approvals | Zero open G0–G5 blockers; verified calibration | Pilot lead, safety, operations, quality | Any open G0–G5 item or missing external authority |
| G7 | Receiving-site equivalence, deviation/OOS/OOT, CAPA, CPV | $C_{\text{CAPA}} = 100\%$ verified effective | Receiving ops, engineering, quality, regulatory | Any unverified CAPA or site-transfer gap |

## 5. Worked dossier walkthrough, failure modes and governance limits

In Week 14 rehearsal dossiers, `R06` holds complete synthetic G0–G5 records and reproducible arithmetic, yet an open G6 review locks it at **HOLD**. `R07` lists named reviewers but cites a superseded G3 equipment datasheet revision, keeping G3 unresolved until MOC impact review closes. `R08` carries complete transfer prose but $2$ unverified CAPA items, holding G7 open. Only `R09` populates every synthetic field and named synthetic role label, earning `synthetic_review_complete` / `REVIEW_COMPLETE_SYNTHETIC_ONLY`—explicitly denying real readiness or commercial release.

Review order is directional from G0 basis through G1–G5 verification, scale, equipment, safety and control to G6–G7 pilot and transfer. Downstream artifacts cannot retroactively satisfy upstream gates, and changes propagate both backward and forward. Four failure modes recur: (1) equating G1 numerical convergence ($p = 2$, small RMS) with physical validation; (2) waiving a missing G3/G4 item because coverage reaches $75\%$; (3) equating CAPA task closure with verified effectiveness; and (4) omitting receiving-site, quality or regulatory owners at transfer. Missing evidence is unresolved, never zero or pass.

## Scope and sources

The G0–G7 ladder and all dossiers are original synthetic teaching constructions. FDA 2011 supplies link-only lifecycle context; OSHA and NIST supply official public scope references; ASME remains proprietary link-only. No process validation, regulated release, operating qualification or professional sign-off is supplied. Every case remains zero-point self-assessment.
