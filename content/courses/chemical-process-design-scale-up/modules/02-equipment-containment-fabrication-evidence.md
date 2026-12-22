**Status:** Original, explicitly partial advanced university/industry survey material; unreviewed and formative-only. All species, equipment, records, values and organizations are synthetic and fictional. This is a paper design-review exercise, not an operating, fabrication, safety, validation or release instruction.

# Equipment datasheets, containment and fabrication evidence

## Learning objectives

- Structure an equipment datasheet and derive conceptual pressure-containment load-path stress invariants without producing wall design, duty ratings or code-compliance claims.
- Audit every wetted component and coupled degradation mechanism—including seals, gaskets, linings, welds and instrument diaphragms—using explicit coverage accounting and unresolved states.
- Interpret synthetic fabrication traveler, joint traceability, inspection/NDE, nonconformance and repair/rerating/MOC records under strict fail-closed **HOLD** boundaries.

## 1. Datasheets are cross-disciplinary evidence contracts

A fictional equipment datasheet begins with service function, connected stream IDs, design-basis revision and process-model references. It classifies the asset generically—vessel, heat exchanger, pump, agitator or separator—and states the exact engineering questions each specialist discipline must resolve. Process entries record declared operating envelope categories and variability bounds; mechanical entries catalog internal, external, thermal and structural load cases; materials entries enumerate every exposed wetted and non-wetted surface; instrumentation entries map sensing points and failure-relevant signals; inspection entries name required verification artifacts and authorized reviewers.

A populated datasheet is never an equipment rating merely because every cell holds a number. Review discipline separates calculated process demands from allowable limits established by qualified mechanical and materials engineers. Vendor proposals require revision control, applicability scope and test provenance. Conceptual interface lists cover nozzles, supports, connected piping loads, insulation or lining boundaries, drainage and venting paths without specifying detailed mechanical dimensions, fabrication tolerances or acceptance criteria. Any blank compatibility, inspection, safety or acceptance entry remains **unresolved** and forces a **HOLD** on G3.

## 2. First-principles conceptual load paths and degradation bookkeeping

### 2.1 Biaxial thin-shell membrane equilibrium and von Mises stress amplification

Conceptual pressure-containment review traces force flow from the pressurized interior through shells, heads, nozzle reinforcements, structural attachments, supports and foundations before any mechanical code calculation occurs. For a closed thin-walled cylindrical shell of internal radius $R$ and uniform conceptual thickness $t$ ($R/t \gg 10$) carrying internal gauge pressure load $\Delta P$ far from geometric discontinuities, static equilibrium across a longitudinal axial slice of length $L$ balances the pressure force $2 R L \Delta P$ against two wall sections carrying circumferential (hoop) stress $\sigma_\theta$:

$$2 t L\,\sigma_\theta = 2 R L\,\Delta P \implies \frac{\sigma_\theta}{\Delta P} = \frac{R}{t}.$$

Equilibrium across a transverse circular cross-section balances the end-cap pressure thrust $\pi R^2 \Delta P$ against the annular wall area $2 \pi R t$ carrying axial (longitudinal) stress $\sigma_z$:

$$2 \pi R t\,\sigma_z = \pi R^2 \Delta P \implies \frac{\sigma_z}{\Delta P} = \frac{R}{2t} = \frac{1}{2}\frac{\sigma_\theta}{\Delta P}.$$

Because radial stress $\sigma_r \approx -\Delta P$ is smaller than $\sigma_\theta$ by a factor $t/R \ll 1$, the principal membrane stress triad is approximately $(\sigma_1, \sigma_2, \sigma_3) = (\sigma_\theta,\, \sigma_\theta/2,\, 0)$. Under distortion-energy (von Mises) continuum mechanics, the equivalent uniaxial stress is:

$$\sigma_{\text{vM}} = \sqrt{\frac{1}{2}\left[(\sigma_1 - \sigma_2)^2 + (\sigma_2 - \sigma_3)^2 + (\sigma_3 - \sigma_1)^2\right]} = \sqrt{\sigma_\theta^2 - \sigma_\theta \sigma_z + \sigma_z^2}.$$

Substituting $\sigma_z = \sigma_\theta / 2$ yields the dimensionless thin-shell von Mises stress-amplification ratio:

$$\frac{\sigma_{\text{vM}}}{\Delta P} = \sqrt{\left(\frac{R}{t}\right)^2 - \frac{1}{2}\left(\frac{R}{t}\right)^2 + \frac{1}{4}\left(\frac{R}{t}\right)^2} = \frac{\sqrt{3}}{2}\frac{R}{t} \approx 0.866025\,\frac{R}{t}.$$

For a conceptual geometric slenderness ratio $R/t = 20$, $\sigma_{\text{vM}}/\Delta P = 10\sqrt{3} \approx 17.3205$ (versus $20.0$ for uniaxial hoop stress alone, reflecting the biaxial hydrostatic constraint). **Critical boundary:** this elementary membrane identity omits nozzle stress concentration factors ($K_t \sim 2\text{--}4$), head-to-shell bending discontinuities, weld joint efficiencies, corrosion allowances, thermal-expansion gradients, external-pressure elastic buckling ($P_{\text{cr}} \propto E (t/R)^3$ for long cylinders, which depends on modulus $E$ rather than yield strength!) and thick-wall Lamé radial gradients. No allowable stress, mechanical sizing, flange rating or pressure-test instruction is derived in this course. ASME BPVC Section VIII Division 1 is linked solely to its official public catalog record; real containment work requires the current authoritative edition, jurisdictional rules and qualified mechanical engineering review.

### 2.2 All-wetted coverage, joint traceability and Miner cumulative damage bookkeeping

Compatibility claims fail most frequently at minor wetted components rather than the primary shell. Every surface contacting process fluid, vapor, condensate or cleaning medium requires its own provenance row: shell and head base metal, internal fasteners, nozzle inserts, impeller and shaft sleeves, valve trim, instrument diaphragms, mechanical seals, gaskets, linings, weld heat-affected zones, coating edges and repair patches. A single pinhole holiday in a fluoropolymer or glass lining exposes the substrate to localized crevice attack; elastomer swelling or compression set often governs containment integrity long before bulk alloy corrosion appears.

Descriptive completeness metrics reveal missing work without converting gaps into passes. If $n_{\text{rec}}$ of $N_{\text{req}}$ required wetted components carry verified evidence, descriptive coverage is:

$$C_{\text{wetted}} = \frac{n_{\text{rec}}}{N_{\text{req}}} \times 100\%.$$

With $9$ documented records out of $12$ required wetted components, $C_{\text{wetted}} = (9/12) \times 100\% = 75\%$, yet the $3$ missing records (for instance seals and gaskets) force **HOLD**. Likewise, if $18$ of $24$ joint packages carry full traceability (unique joint ID, location, material heat link, qualified procedure reference, performer qualification, inspection report and accepted disposition), coverage is $75\%$ while the $6$ open joints prohibit release. Repeated citations of a single joint record never create independent traceability evidence.

For cyclic thermal or pressure loading, linear Palmgren–Miner cumulative damage bookkeeping sums cycle ratios $n_k / N_{f,k}$ across load blocks $k$:

$$D_{\text{Miner}} = \sum_{k=1}^{m} \frac{n_k}{N_{f,k}},$$

where $n_k$ is the applied cycle count and $N_{f,k}$ is an idealized reference cycle life at stress range $\Delta \sigma_k$. With two synthetic blocks ($n_1 = 2000$, $N_{f,1} = 10000$; $n_2 = 500$, $N_{f,2} = 2500$), $D_{\text{Miner}} = 0.20 + 0.20 = 0.40$. Because linear summation ignores load-sequence interaction, mean-stress shifts, weld toe residual stresses, corrosion-fatigue crack acceleration and multiaxial phasing, $D_{\text{Miner}} < 1$ is strictly bookkeeping—never remaining useful life or fitness-for-service approval.

## 3. Quantitative comparison: containment mechanisms, NDE limits and evidence gates

| Domain / Mechanism | Governing Conceptual Scaling | Primary Failure or Blind-Spot Mode | Descriptive Metric & Boundary | Mandatory G3 Gate Behavior |
| --- | --- | --- | --- | --- |
| Internal-pressure membrane | $\sigma_{\text{vM}}/\Delta P = \frac{\sqrt{3}}{2}(R/t)$ | Local nozzle bending ($K_t$), weld mismatch, thick-wall Lamé gradient | Dimensionless stress ratio only; no code sizing | Unreviewed loads or discontinuities $\to$ **HOLD** |
| External pressure / vacuum | Elastic buckling $P_{\text{cr}} \propto E(t/R)^3$ | Imperfection-sensitive collapse far below yield stress | Modulus-governed stability, not membrane tension | Unverified vacuum upset case $\to$ **HOLD** |
| All-wetted compatibility | $C_{\text{wetted}} = (n_{\text{rec}}/N_{\text{req}})\times 100\%$ | Missing elastomer seals, gaskets, instrument diaphragms, lining edges | $75\%$ ($9/12$) is descriptive only, never a pass | Any unverified wetted part $\to$ **HOLD** |
| Cyclic & thermal degradation | $D_{\text{Miner}} = \sum n_k / N_{f,k}$; creep-fatigue coupling | Sequence effects, weld residual stress, corrosion-assisted cracking | $D_{\text{Miner}} = 0.40$ is not remaining life or acceptance | Unknown load spectrum or environment $\to$ **HOLD** |
| Inspection / NDE & closure | $C_{\text{closure}} = (n_{\text{verified}}/N_{\text{open}})\times 100\%$ | Inaccessible regions ("no indication" $\neq$ defect-free); uncalibrated probe | $60\%$ ($6/10$) closure leaves $4$ unresolved items | Missing coverage or equipment ID $\to$ **HOLD** |

## 4. Inspection/NDE interpretation, nonconformance, repair/rerating and MOC

A fabrication traveler serves as the sequential evidence itinerary tying controlled datasheet and drawing revisions to material certificates, forming and joining steps, qualification references, hold/witness inspection points, nonconformance reports and final dossier handover. This survey provides no welding parameters, WPS/PQR instructions or NDE scan procedures. Instead, reviewers audit each synthetic inspection record across nine mandatory elements: method, volumetric or surface coverage, calibration reference block traceability, procedure and personnel qualification status, declared acceptance basis, recorded indications, technical evaluation, asset serial identity and authorized reviewer signature.

Detection is distinct from flaw sizing and fitness-for-service characterization: an indication is neither automatically a rejectable flaw nor a harmless artifact. Critically, **missing coverage is never zero indication**. An insulated saddle or unaccessible nozzle root remains uninspected until qualified examination occurs, and an inspection certificate lacking unique equipment identity cannot be borrowed from a nominally similar vessel. When $6$ of $10$ inspection or nonconformance findings have verified closure, the $60\%$ ratio merely summarizes administrative progress while the remaining $4$ open actions keep G3 on **HOLD**.

A nonconformance record must capture the violated requirement, observed condition, physical or record quarantine, root technical evaluation and authorized disposition. Repair and rerating are never clerical synonyms for accepting a departure: weld repairs alter residual stress and heat-affected microstructure, while rerating alters containment margins, relief assumptions and inspection intervals. Management of change (MOC) therefore binds any material, seal, geometry or operating-envelope revision back to design basis, PFDs, compatibility tables, safety analyses, procedures, operator training and named qualified sign-offs.

## 5. Engineering failure modes and model limits

Four recurring failure modes erode containment governance: (1) auditing bulk shell metallurgy while ignoring elastomer seals, flange gaskets, instrument diaphragms and repair coatings; (2) mistaking a Miner damage sum ($D < 1$) or $75\%$ traceability coverage for engineering acceptance; (3) equating "no indication recorded" across partial NDE coverage with confirmed mechanical integrity; and (4) closing nonconformances administratively without formal repair/rerating and MOC re-review. No repair instruction, rerating calculation or return-to-service authorization is supplied here. Every missing compatibility, inspection, safety or acceptance record enforces **HOLD**, and real readiness requires named qualified mechanical, materials, inspection, process-safety, quality and regulatory reviewers working against current authoritative standards.

## Scope and sources

MIT 3.032 and the existing mechanics record are link-only mechanical-behavior prerequisites. The official ASME BPVC.VIII.1 2025 catalog page is proprietary and link-only; no clause, formula, table or acceptance criterion is imported. MIT 10.491 supplies a broad design-review comparator only. All synthetic records are original, and arithmetic or document completeness does not establish physical integrity, inspection competence, code compliance or equipment approval.
