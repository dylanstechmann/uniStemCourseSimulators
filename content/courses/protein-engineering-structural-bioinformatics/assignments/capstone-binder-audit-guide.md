# Capstone Project Guide: Five-Link Synthetic Binder & Enzyme Engineering Audit

## Project purpose

This optional, ungraded self-assessment capstone asks learners to integrate five core quantitative pillars of protein engineering and structural bioinformatics—two-state thermal stability ($\Delta G_u(310\ \mathrm{K})$ and $T_m$), SPR binding affinity and kinetic residence time ($K_D$ and $t_{1/2}$), structure-prediction confidence auditing (core pLDDT versus interface PAE hinge traps), soluble expression and reagent yield ($Y_{\mathrm{sol}}$ and $f_{\mathrm{sol}}$), and property-matched virtual-screening enrichment ($\mathrm{EF}_{1\%}$)—into one deterministic, reproducible engineering audit memo. Every candidate record represents a strictly benign, abstract synthetic model scaffold binder/enzyme evaluated purely against authored pedagogical screening inequalities. No living biological construct, wet-lab DNA sequence, clinical drug candidate, or GMP bioprocess strain is designed, synthesized, or qualified.

## Data provenance and file layout

Two `synthetic-original` CSV tables in `assignments/` drive this capstone, paired with a separate step-by-step worked verification memo:
1. `assignments/capstone-rehearsal.csv` contains two rehearsal designs (`R_ENG_1` and `R_ENG_2`) whose exact intermediate metrics and pass/fail flags are verified line by line in `assignments/capstone-worked-example.md`, allowing learners to unit-test their audit script before screening the candidate table.
2. `assignments/capstone-candidates.csv` contains four evaluation designs (`P_ENG_1`, `P_ENG_2`, `P_ENG_3`, and `P_ENG_4`) specifically engineered to test distinct multi-layer failure modes: a robust all-pass reference design, a fast-off-rate kinetic failure paired with an inter-domain PAE hinge trap despite strong $K_D$ and high pLDDT, a sub-threshold thermal-stability failure paired with a property-mismatched decoy enrichment artifact, and an aggregation-collapsed expression variant carrying blank structure-PAE and blank enrichment benchmark splits.

Both CSV tables share identical columns: `candidate_id`, `data_status`, `tm_K`, `dhm_kJ_mol`, `dcp_kJ_mol_K`, `kon_1_Ms`, `koff_1_s`, `plddt_core`, `pae_interface_A`, `ytot_mg_L`, `f_sol`, `n_total`, `n_actives`, `top1_selected`, `top1_actives`, `decoy_status`, and `notes`. Every row carries `data_status = synthetic-original`.

## Derivation: The five coupled synthetic binder and enzyme audit links

For every candidate row, evaluate all five links independently using the exact biophysical equations derived in Modules 2, 5, 10, 11, and 12, and output an explicit set of per-link pass/fail flags without collapsing heterogeneous biophysical failures into a single weighted composite score:

### Link 1 — Thermal folding stability at working temperature $T = 310.0\ \mathrm{K}$ (Module 2)

From each candidate's melting temperature $T_m$ ($\mathrm{K}$), unfolding enthalpy $\Delta H_m$ ($\mathrm{kJ/mol}$), and heat-capacity change $\Delta C_p$ ($\mathrm{kJ/(mol \cdot K)}$), compute the exact Gibbs-Helmholtz unfolding free energy at $T = 310.0\ \mathrm{K}$:

$$\begin{aligned}
\Delta G_u(310.0\ \mathrm{K}) &= \Delta H_m\!\left(1 - \frac{310.0}{T_m}\right) - \Delta C_p\!\left[(T_m - 310.0) - 310.0 \ln\!\left(\frac{T_m}{310.0}\right)\right].
\end{aligned}$$

*Synthetic teaching screen:* first check the severe unfolding floor $T_m \ge 320.0\ \mathrm{K}$ (if $T_m < 320.0\ \mathrm{K}$, flag `stability-unfolded`); next verify both $T_m \ge 335.0\ \mathrm{K}$ AND $\Delta G_u(310.0\ \mathrm{K}) \ge 15.0\ \mathrm{kJ/mol}$ (otherwise flag `stability`). A design with shallow stability margin risks rapid thermal unfolding and aggregation during room-temperature handling or mild heating.

### Link 2 — SPR binding affinity $K_D$ and kinetic residence half-life $t_{1/2}$ (Module 5)

From the 1:1 Langmuir association rate $k_{\mathrm{on}}$ ($\mathrm{M^{-1}s^{-1}}$) and dissociation rate $k_{\mathrm{off}}$ ($\mathrm{s}^{-1}$), compute both the equilibrium dissociation constant $K_D$ (converted to $\mathrm{nM}$) and complex dissociation half-life $t_{1/2}$ (in $\mathrm{s}$):

$$\begin{aligned}
K_D &= \frac{k_{\mathrm{off}}}{k_{\mathrm{on}}} \times 10^{9}\ \mathrm{nM}, \\
\tau_{\mathrm{res}} &= \frac{1}{k_{\mathrm{off}}}, \qquad t_{1/2} = \frac{\ln 2}{k_{\mathrm{off}}}.
\end{aligned}$$

*Synthetic teaching screen:* require BOTH $K_D \le 25.0\ \mathrm{nM}$ AND $t_{1/2} \ge 100.0\ \mathrm{s}$ (otherwise flag `affinity-kinetics`). Checking both criteria prevents a fast-on/fast-off binder from slipping past an affinity-only gate when assay washouts require sustained complex persistence!

### Link 3 — Structure-prediction confidence audit: pLDDT versus interface PAE (Module 11)

Inspect both local backbone confidence (`plddt_core`, $0$–$100$ scale) and pairwise interface alignment error (`pae_interface_A`, in $\text{\AA}$):

$$\begin{aligned}
\mathrm{pLDDT}_{\mathrm{core}} &\ge 80.0 \qquad \text{AND} \qquad \mathrm{PAE}_{\mathrm{interface}} \le 8.0\ \text{\AA}.
\end{aligned}$$

*Synthetic teaching screen:* if EITHER `plddt_core` OR `pae_interface_A` is blank, preserve the missing value explicitly and flag `missing-structure-audit` without zero-filling or substituting a default! If both are present, flag `hinge-pae-trap` whenever `plddt_core >= 80.0` yet `pae_interface_A > 8.0` (diagnosing high local confidence paired with an uncertain relative interface orientation!), and flag `low-plddt` whenever `plddt_core < 80.0`.

### Link 4 — Soluble expression yield and aggregation collapse screen (Module 12)

From total expression titer $Y_{\mathrm{tot}}$ ($\mathrm{mg/L}$) and soluble recovered fraction $f_{\mathrm{sol}} \in (0, 1]$, compute soluble active protein yield $Y_{\mathrm{sol}}$:

$$\begin{aligned}
Y_{\mathrm{sol}} &= Y_{\mathrm{tot}}\,f_{\mathrm{sol}}.
\end{aligned}$$

*Synthetic teaching screen:* first check the aggregation collapse floor $f_{\mathrm{sol}} \ge 0.25$ (whenever $f_{\mathrm{sol}} < 0.25$, flag `aggregation-collapsed` explicitly so severe inclusion-body precipitation is distinguished from modest solubility shortfall!); next require BOTH $f_{\mathrm{sol}} \ge 0.50$ AND $Y_{\mathrm{sol}} \ge 80.0\ \mathrm{mg/L}$ (otherwise flag `solubility`).

### Link 5 — Virtual-screening top-$1\%$ enrichment & decoy-bias audit (Module 10)

From total library count $N_{\mathrm{tot}}$, true actives $N_{\mathrm{act}}$, top-$1\%$ selected count $N_{\mathrm{sel}}$, captured actives $n_{\mathrm{act},1\%}$ (`top1_actives`), and benchmark label `decoy_status`:

$$\begin{aligned}
\mathrm{EF}_{1\%} &= \frac{n_{\mathrm{act},1\%} / N_{\mathrm{sel}}}{N_{\mathrm{act}} / N_{\mathrm{tot}}}.
\end{aligned}$$

*Synthetic teaching screen:* if `top1_actives` is blank, preserve the blank explicitly and flag `missing-enrichment` without imputing zero! Otherwise verify `decoy_status == "property-matched"` (if property-mismatched or analog-biased, flag `decoy-biased` regardless of how high the nominal $\mathrm{EF}_{1\%}$ appears!) AND require $\mathrm{EF}_{1\%} \ge 20.0$-fold (otherwise flag `low-enrichment`).

## Fully worked example summary and milestones (M1–M5)

As verified step by step in `assignments/capstone-worked-example.md`:
- Rehearsal design **`R_ENG_1`** achieves $\Delta G_u(310\ \mathrm{K}) = 22.16\ \mathrm{kJ/mol}$ ($T_m = 345.0\ \mathrm{K}$), $K_D = 16.00\ \mathrm{nM}$ with $t_{1/2} = 173.29\ \mathrm{s}$, $\mathrm{pLDDT} = 91.5$ with $\mathrm{PAE} = 4.2\ \text{\AA}$, $Y_{\mathrm{sol}} = 150.0\ \mathrm{mg/L}$ ($f_{\mathrm{sol}} = 0.75$), and property-matched $\mathrm{EF}_{1\%} = 30.00$-fold—passing all five synthetic screens (`0` failed links).
- Rehearsal design **`R_ENG_2`** passes stability ($\Delta G_u(310) = 20.18\ \mathrm{kJ/mol}$) and SPR affinity/kinetics ($K_D = 12.50\ \mathrm{nM}$, $t_{1/2} = 138.63\ \mathrm{s}$), yet fails Link 3 as `hinge-pae-trap` ($\mathrm{pLDDT} = 92.0$ paired with $\mathrm{PAE} = 19.5\ \text{\AA}$), fails Link 4 as `solubility` ($f_{\mathrm{sol}} = 0.40$, $Y_{\mathrm{sol}} = 72.0\ \mathrm{mg/L}$), and fails Link 5 as `decoy-biased` (nominal $\mathrm{EF}_{1\%} = 58.0$ on `property-mismatched` decoys!).

Learners self-assess their capstone audit across five ungraded milestones in Case Studio (`rubrics/case-studio.json`):
- **M1 (`project-m1-pipeline`):** Implement the deterministic five-link calculation pipeline for `assignments/capstone-rehearsal.csv` and `assignments/capstone-candidates.csv` with exact Gibbs-Helmholtz integration, kinetic residence-time calculation, blank-cell preservation, aggregation-collapse separation, and decoy-bias quarantine.
- **M2 (`project-m2-rehearsal`):** Reconcile `R_ENG_1` and `R_ENG_2` against all five screens and verify exact agreement with `assignments/capstone-worked-example.md`.
- **M3 (`project-m3-candidates`):** Complete the five-link audit table for `P_ENG_1` through `P_ENG_4`, demonstrating why `P_ENG_1` is the sole all-pass candidate, why `P_ENG_2` fails Link 2 on residence time ($46.21\ \mathrm{s} < 100\ \mathrm{s}$) despite $K_D = 15.0\ \mathrm{nM}$ plus Link 3 (`hinge-pae-trap`), why `P_ENG_3` fails thermal stability and decoy bias, and why `P_ENG_4` triggers `aggregation-collapsed`, `missing-structure-audit`, and `missing-enrichment`.
- **M4 (`project-m4-sensitivity`):** Perturb $T_m$, $\Delta C_p$, $k_{\mathrm{off}}$, $\mathrm{PAE}$, and $f_{\mathrm{sol}}$ around screening thresholds, propagate RSS uncertainty into $K_D$ and $\Delta G^\circ_{\mathrm{bind}}$, and identify which candidates flip pass/fail status under $k = 2$ guard bands.
- **M5 (`project-m5-scope`):** Document at least two biophysical modeling idealizations per link, propose non-operational computational checks, and write an explicit non-clinical, non-GMP, non-wet-lab biosafety boundary statement.

## Self-check audit checklist

Before closing your self-assessment memo, confirm every checkpoint independently:
1. Verify `P_ENG_2` passes the $K_D \le 25.0\ \mathrm{nM}$ clause ($15.00\ \mathrm{nM}$) yet fails Link 2 exclusively because $t_{1/2} = \ln 2 / 0.0150 = 46.21\ \mathrm{s} < 100.0\ \mathrm{s}$, while simultaneously failing Link 3 as `hinge-pae-trap` ($\mathrm{PAE} = 16.4\ \text{\AA}$ despite $\mathrm{pLDDT} = 89.5$).
2. Verify `P_ENG_3` fails Link 1 on both $T_m = 330.0 < 335.0\ \mathrm{K}$ and $\Delta G_u(310) = 12.37 < 15.0\ \mathrm{kJ/mol}$, and fails Link 5 as `decoy-biased` despite nominal $\mathrm{EF}_{1\%} = 62.0$.
3. Verify `P_ENG_4` triggers `aggregation-collapsed` ($f_{\mathrm{sol}} = 0.15 < 0.25$) rather than generic `solubility`, and preserves blank `pae_interface_A` and `top1_actives` as `missing-structure-audit` and `missing-enrichment` without silent zero-filling.
4. Verify that every numerical figure agrees with `assignments/capstone-worked-example.md` within rounding tolerances.

## Regimes, model breakdown and biosafety/non-clinical scope

The five algebraic screening inequalities ($\Delta G_u(310) \ge 15.0\ \mathrm{kJ/mol}$ and $T_m \ge 335.0\ \mathrm{K}$; $K_D \le 25.0\ \mathrm{nM}$ and $t_{1/2} \ge 100.0\ \mathrm{s}$; $\mathrm{pLDDT} \ge 80.0$ and $\mathrm{PAE} \le 8.0\ \text{\AA}$; $f_{\mathrm{sol}} \ge 0.50$ and $Y_{\mathrm{sol}} \ge 80.0\ \mathrm{mg/L}$; property-matched $\mathrm{EF}_{1\%} \ge 20.0$) are strictly authored pedagogical thresholds created to practice constraint-first multi-objective auditing and failure-mode separation. Passing all five synthetic screens does **not** validate real protein folding, wet-lab expressibility, clinical safety, therapeutic efficacy, human dosing, or GMP qualification. This capstone is ungraded, unreviewed, formative-only, strictly benign, non-clinical, and non-GMP, with zero wet-lab synthesis or pathogen/toxin/gain-of-function design scope.
