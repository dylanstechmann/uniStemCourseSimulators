# Capstone Project Guide: Synthetic Organ-on-a-Chip Perfusion, Transport & Cost Integration Audit

## Project purpose

This optional, ungraded capstone project challenges you to integrate the hydraulic resistance, wall shear stress, laminar diffusive mixing, PDMS oxygen transport, reagent miniaturization, uncertainty propagation, and model-identifiability principles of the course into one end-to-end engineering audit. The scenario evaluates synthetic microfluidic perfusion chip candidates intended as a fictional preclinical teaching bench for endothelial-like monolayer culture. No real human tissue, clinical specimen, pharmaceutical formulation, GMP cleanroom process, or medical-device certification workflow is represented. Your deliverable is a quantitative screening table and a brief analytical memo documenting per-link pass/fail behavior, sensitivity margins, and explicit model limitations.

## Data and provenance

Two synthetic-original CSV tables support the capstone:

- `assignments/capstone-rehearsal.csv` contains two rehearsal candidates (`R_CHIP_1` and `R_CHIP_2`) so you can verify your arithmetic against the separate worked example in `assignments/capstone-worked-example.md`.
- `assignments/capstone-candidates.csv` contains four evaluation candidates (`P_CHIP_1` through `P_CHIP_4`) that exercise distinct coupled failure modes.

Both CSVs share identical columns: `candidate_id`, `data_status`, `width_um`, `height_um`, `length_mm`, `viscosity_mPa_s`, `flow_rate_uL_min`, `diffusivity_um2_s`, `lamellae_N`, `pdms_perm_umol_m_s_MPa`, `pdms_thickness_um`, `delta_pO2_MPa`, `inlet_O2_uM`, `cell_O2_demand_umol_m2_s`, `dead_volume_uL`, `ref_well_volume_uL`, and `notes`. Every row is explicitly labeled `synthetic-original`. Fluid density is $\rho = 1000\ \mathrm{kg/m^3}$ across all candidates.

## The five coupled screening links

Compute every link from raw SI inputs ($w, h, L, \mu, Q, D, \delta$) without collapsing distinct physical failures into a single composite grade:

1. **Hydraulic pressure drop and Stokes validity:** Using finite-aspect-ratio rectangular resistance ($h \le w$) with $Q = Q_{\mu\mathrm{L/min}} \times 10^{-9} / 60\ \mathrm{m^3/s}$,
   $$
   R_{h,\mathrm{rect}} = \frac{12\mu L}{w h^3\left(1 - 0.630\,\frac{h}{w}\right)}, \qquad \Delta P = R_{h,\mathrm{rect}} Q, \qquad Re = \frac{2\rho Q}{\mu(w + h)}.
   $$
   *Synthetic screen:* $\Delta P \le 5000\ \mathrm{Pa}$ and $Re < 10$.

2. **Wall shear stress on the cultured floor:** Using the parallel-plate shear relation,
   $$
   \tau_w = \frac{6\mu Q}{w h^2}.
   $$
   *Synthetic screen:* $0.50\ \mathrm{Pa} \le \tau_w \le 2.00\ \mathrm{Pa}$ ($5.0\text{–}20.0\ \mathrm{dyn/cm^2}$ teaching window). Note whether a failure is *under-sheared* ($< 0.50\ \mathrm{Pa}$) or *over-sheared* ($> 2.00\ \mathrm{Pa}$).

3. **Laminar multi-lamination diffusive mixing completeness:** With $N$ alternating lamella pairs across width $w$, the transverse diffusion half-distance is $w_{\mathrm{diff}} = w / (2N)$ and mean velocity is $U = Q / (wh)$:
   $$
   L_{\mathrm{mix}} = \frac{U w_{\mathrm{diff}}^2}{2D} = \frac{U w^2}{8 N^2 D}, \qquad \psi_{\mathrm{mix}} = \frac{L_{\mathrm{mix}}}{L}.
   $$
   *Synthetic screen:* $\psi_{\mathrm{mix}} = L_{\mathrm{mix}} / L \le 1.00$ (complete transverse diffusion within the channel length).

4. **Coupled PDMS and convective oxygen supply-to-demand ratio:** With floor area $A = wL$, transmembrane flux $J_{\mathrm{O}_2} = P_{\mathrm{PDMS}} \Delta p_{\mathrm{O}_2} / \delta$ (in $\mu\mathrm{mol/(m^2\cdot s)}$), PDMS supply $\dot{n}_{\mathrm{PDMS}} = J_{\mathrm{O}_2} A$, convective supply $\dot{n}_{\mathrm{conv}} = Q c_{\mathrm{in}}$, and cellular uptake $\dot{n}_{\mathrm{demand}} = q_{\mathrm{cell}} A$,
   $$
   \Phi_{\mathrm{O}_2} = \frac{\dot{n}_{\mathrm{PDMS}} + \dot{n}_{\mathrm{conv}}}{\dot{n}_{\mathrm{demand}}}.
   $$
   *Synthetic screen:* $\Phi_{\mathrm{O}_2} \ge 1.50$ (synthetic aerobic safety margin).

5. **Effective reagent-volume miniaturization factor:** Comparing reference 96-well volume $V_{\mathrm{ref}} = 200\ \mu\mathrm{L}$ against active channel volume $V_{\mathrm{active}} = w h L$ (in $\mu\mathrm{L}$) plus manifold dead volume $V_{\mathrm{dead}}$,
   $$
   F_{\mathrm{vol}} = \frac{V_{\mathrm{ref}}}{V_{\mathrm{active}} + V_{\mathrm{dead}}}.
   $$
   *Synthetic screen:* $F_{\mathrm{vol}} \ge 50.0\ \text{fold}$.

All five thresholds are instructional benchmarks chosen to expose real engineering trade-offs; they are not clinical criteria, GMP specifications, or regulatory acceptance standards.

## Self-assessment milestones (Case Studio M1–M5)

- **M1 (Pipeline setup):** Implement all five equations in a spreadsheet or script, verify SI unit conversions, and document formula assumptions and synthetic provenance.
- **M2 (Rehearsal reconciliation):** Compute all five links for `R_CHIP_1` and `R_CHIP_2`, verify agreement with `assignments/capstone-worked-example.md`, and explain why `R_CHIP_2` passes pressure and volume screens while failing shear, mixing, and oxygen.
- **M3 (Candidate evaluation & uncertainty propagation):** Complete the five-link table for `P_CHIP_1` through `P_CHIP_4`, propagate realistic height ($\pm 4\%$), viscosity ($\pm 2.2\%$), and flow ($\pm 2\%$) uncertainties into $\Delta P$ and $\tau_w$, and identify each candidate's limiting bottleneck.
- **M4 (Sensitivity & identifiability audit):** Perturb channel height $h$ ($\pm 10\%$), PDMS roof thickness $\delta$ ($\pm 20\%$), and dead volume $V_{\mathrm{dead}}$ to identify which pass/fail flags flip; explain why a single pressure-flow reading cannot separate height tolerance, viscosity drift, and PDMS wall bulging, and specify orthogonal probes.
- **M5 (Scope & non-clinical boundary statement):** State at least two idealizing assumptions (e.g., rigid walls, zero liquid-side oxygen boundary layer, negligible PDMS drug sorption, uniform zero-order cell uptake), propose an analytical check for each, and explicitly disclaim clinical diagnostics, GMP manufacturing, human toxicity prediction, and medical-device certification.

## Self-check verification protocol

Before finalizing your capstone memo, verify each quantitative link independently and cross-check unit consistency from end to end. First, confirm that volumetric flow rate in $\mu\mathrm{L/min}$ is converted to SI $\mathrm{m^3/s}$ by dividing by $6.0 \times 10^{10}$ before computing $R_{h,\mathrm{rect}}$, $\Delta P$, $Re$, $\tau_w$, $U$, and $\dot{n}_{\mathrm{conv}}$. Second, verify that the finite-aspect-ratio sidewall factor $1 - 0.630\,h/w$ uses the smaller dimension $h$ in the numerator ($h \le w$) and check that every candidate satisfies $Re < 10$ before interpreting $\Delta P = R_{h,\mathrm{rect}} Q$ as valid creeping flow. Third, verify that the multi-lamination half-width $w_{\mathrm{diff}} = w/(2N)$ matches the tabulated `lamellae_N` column rather than accidentally using the unsplit half-width $w/2$ for interdigitated inlets. Fourth, verify that both PDMS transmembrane oxygen delivery $\dot{n}_{\mathrm{PDMS}}$ and inlet convective oxygen delivery $\dot{n}_{\mathrm{conv}}$ are expressed in matching molar rates ($\mathrm{nmol/s}$ or $\mathrm{mol/s}$) before summing and dividing by total monolayer demand $\dot{n}_{\mathrm{demand}}$.

In your audit narrative, present the per-link pass/fail pattern explicitly for every rehearsal and evaluation candidate (`R_CHIP_1`, `R_CHIP_2`, `P_CHIP_1` through `P_CHIP_4`) rather than collapsing five distinct physical mechanisms into one composite score. Explain clearly why a candidate that passes pressure and miniaturization (`R_CHIP_2`) still fails shear, mixing, and oxygen, why an under-perfused chip (`P_CHIP_4`) passes pressure, mixing, and reagent volume while failing both wall shear and oxygen supply, and which single design variable change (for instance, thinning the PDMS roof, adding lamination pairs, or shortening external tubing) would repair each failure without breaking an already-passing screen.

## Out of scope

Do not represent any synthetic candidate as safe for human cells, ready for preclinical regulatory filing, or compliant with ISO 13485, FDA, or GMP standards. Do not treat the lumped PDMS oxygen ratio as a substitute for 3D oxygen-gradient sensing or biocompatibility testing. The capstone's purpose is disciplined dimensional bookkeeping, coupled sensitivity reasoning, and transparent reporting of model boundaries.
