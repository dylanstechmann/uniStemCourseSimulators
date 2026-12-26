# Capstone Project Guide: Synthetic Multi-Scale Biopreservation Protocol Audit

## Project purpose, context, and non-clinical scope

Biopreservation protocols rarely collapse because one isolated textbook equation was miscalculated; they collapse when **five coupled physical scales fight one another** simultaneously! Stepping a cell suspension abruptly into $1.20\ \mathrm{M}$ hypertonic solute saves loading time yet shrinks cell volume right past the $0.50\,V_0$ osmotic damage floor. Warming the CPA loading bath from $4^\circ\mathrm{C}$ to $18^\circ\mathrm{C}$ speeds diffusion yet accelerates Arrhenius chemical toxicity more than fourfold, slashing survival from $94.2\%$ down to $76.4\%$. Trimming cryoprotectant mass fraction $w_1$ from $0.55$ to $0.35$ cuts chemical toxicity yet pulls Gordon–Taylor glass transition $T_g$ below $145\ \mathrm{K}$ and erodes cooling margin against CCR. Skimping on magnetic nanoparticle concentration drops volumetric nanowarming rate right below CWR (devitrification!), while letting glassy thermal gradients climb from $6\ \mathrm{K}$ to $11\ \mathrm{K}$ drives biaxial stress above the $3.20\ \mathrm{MPa}$ glass fracture ceiling! Even when cryostorage hardware clears an $18{,}000\ \mathrm{CU}$ capital BOM cap, low annual batch volume pushes amortized cost above a shared-core benchmark!

This optional, ungraded Week 13 capstone project integrates the entire fourteen-week cryobiology curriculum—Boyle–van 't Hoff osmotic equilibrium and Kedem–Katchalsky CPA equilibration, Arrhenius CPA chemical toxicity integrals, Gordon–Taylor $T_g$ and TTT critical cooling rate vitrification, volumetric nanoparticle nanowarming versus CWR and thermo-mechanical glass fracture stress, plus open-hardware cryostorage BOM economics—into one five-link multi-scale synthetic biopreservation protocol audit.

Every dataset row, biophysical constant, kinetic rate, and synthetic unitless currency (`CU`) figure in this capstone is strictly `synthetic-original` and belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance. It is unreviewed, formative-only, strictly **computational and synthetic**, and strictly **non-clinical**. Clearing all five algebraic screens confers **zero** clinical preservation validity, zero human organ transplant or surgical perfusion approval, zero clinical gamete, embryo, stem-cell, or blood-banking authorization, zero FDA or AATB tissue-bank certification, zero university academic credit, and zero HR credentialing. Your deliverable is a reproducible five-link screening spreadsheet or Python script paired with a concise engineering memo recorded privately in Case Studio milestones M1 through M5.

## Dataset map and synthetic provenance

Two `synthetic-original` CSV files in `assignments/` drive the capstone workflow:

- `assignments/capstone-rehearsal.csv` supplies two rehearsal protocol benches (`R_CRYO_1` and `R_CRYO_2`) whose exact step-by-step arithmetic appears in the separate worked reference `assignments/capstone-worked-example.md`. Reconcile your script against both rehearsal rows before evaluating candidates so every unit conversion ($\mathrm{kJ/mol}$ to $\mathrm{J/mol}$, $\mathrm{K/s}$ to $\mathrm{K/min}$, $\mathrm{ppm/K}$ to $\mathrm{K}^{-1}$) is verified completely.
- `assignments/capstone-candidates.csv` supplies four evaluation protocol candidates (`P_CRYO_1` through `P_CRYO_4`) designed to exercise distinct single- and multi-link biophysical and economic bottlenecks across all five scales.

Both CSV files share thirty-six columns: `candidate_id`, `data_status`, `osm_Vb`, `osm_C0_M`, `osm_Ce_step_M`, `osm_Vmin_frac`, `osm_Ps_um_min`, `osm_r_um`, `osm_tmax_load_min`, `tox_k_ref_M2_min_inv`, `tox_Ea_kJ_mol`, `tox_T_ref_K`, `tox_T_load_K`, `tox_C_M`, `tox_t_exp_min`, `vit_w1`, `vit_Tg1_K`, `vit_Tg2_K`, `vit_kg`, `vit_CCR_K_min`, `vit_B_cool_K_min`, `nw_cNP_kg_m3`, `nw_SAR_W_kg`, `nw_rho_kg_m3`, `nw_cp_J_kgK`, `nw_CWR_K_min`, `fr_E_MPa`, `fr_alphaT_ppm_K_inv`, `fr_nu`, `fr_dT_K`, `fr_sigma_lim_MPa`, `cap_BOM_CU`, `var_CU_per_batch`, `annual_batches`, `core_benchmark_CU`, and `notes`. Every row is explicitly tagged `data_status = synthetic-original`.

## Derivation: the five coupled synthetic biopreservation screening equations

Evaluate all five links independently from raw CSV columns and output **separate pass/fail flags per link**. Never collapse independent failure mechanisms into a single weighted average: sparkling vitrification glass margins cannot rescue cells lysed osmotically during loading or cracked apart during rewarming!

### Link 1: Osmotic tolerance & CPA equilibration timescale (`osmotic`)

Given osmotically inactive fraction $V_b$, isotonic osmolarity $C_0$, single-step hypertonic non-permeating osmotic challenge $C_{e,\mathrm{step}}$, cell radius $r$ ($\mu\mathrm{m}$), and CPA permeability $P_s$ ($\mu\mathrm{m/min}$):

$$
\frac{V_{\mathrm{eq}}}{V_0} = V_b + (1 - V_b)\,\frac{C_0}{C_{e,\mathrm{step}}}, \qquad \tau_s = \frac{(1 - V_b)\,r}{3\,P_s}.
$$

*Synthetic teaching screen 1:* $V_{\mathrm{eq}} / V_0 \ge V_{\min}$ **and** $\tau_s \le t_{\max,\mathrm{load}}$. Both mechanical shrinkage clearance and kinetic CPA equilibration speed must pass.

### Link 2: Arrhenius CPA chemical toxicity integral (`toxicity`)

Using $R = 8.31446\ \mathrm{J/(mol\cdot K)}$, activation energy $E_a$ ($\mathrm{kJ/mol}$ converted via $\times 1000$), reference rate $k_{\mathrm{ref}}$ at $T_{\mathrm{ref}}$, loading temperature $T_{\mathrm{load}}$, molarity $C$, and exposure duration $t_{\mathrm{exp}}$:

$$
k_{\mathrm{tox}}(T_{\mathrm{load}}) = k_{\mathrm{ref}}\,\exp\!\left[-\frac{1000\,E_a}{R}\left(\frac{1}{T_{\mathrm{load}}} - \frac{1}{T_{\mathrm{ref}}}\right)\right], \qquad J_{\mathrm{tox}} = k_{\mathrm{tox}}(T_{\mathrm{load}})\,C^2\,t_{\mathrm{exp}}, \qquad S_{\mathrm{tox},\%} = 100\,\exp(-J_{\mathrm{tox}}).
$$

*Synthetic teaching screen 2:* $S_{\mathrm{tox},\%} \ge 90.0\%$.

### Link 3: Vitrification glass transition & cooling margin (`vitrification`)

For CPA mass fraction $w_1$, pure glass transitions $T_{g1}$ and $T_{g2}$, Gordon–Taylor constant $k_g$, critical cooling rate $\mathrm{CCR}$, and achieved cooling rate $B_{\mathrm{cool}}$:

$$
T_g = \frac{w_1\,T_{g1} + k_g\,(1 - w_1)\,T_{g2}}{w_1 + k_g\,(1 - w_1)}, \qquad M_{\mathrm{cool}} = \frac{B_{\mathrm{cool}}}{\mathrm{CCR}}.
$$

*Synthetic teaching screen 3:* $T_g \ge 145.0\ \mathrm{K}$ **and** $M_{\mathrm{cool}} \ge 1.25$ (at least $25\%$ cooling safety margin above CCR).

### Link 4: Volumetric nanowarming vs. CWR & glass fracture stress (`warming_fracture`)

For nanoparticle loading $c_{\mathrm{NP}}$ ($\mathrm{kg/m^3}$), $\mathrm{SAR}$ ($\mathrm{W/kg}$), glass density $\rho$, heat capacity $c_p$, modulus $E$ ($\mathrm{MPa}$), linear thermal expansion $\alpha_T = (\text{fr\_alphaT\_ppm\_K\_inv}) \times 10^{-6}\ \mathrm{K}^{-1}$, Poisson ratio $\nu$, and thermal gradient $\Delta T$:

$$
B_w\,(\mathrm{K/min}) = 60\,\frac{c_{\mathrm{NP}}\,\mathrm{SAR}}{\rho\,c_p}, \qquad \sigma_{\mathrm{th}}\,(\mathrm{MPa}) = \frac{E\,\alpha_T\,\Delta T}{1 - \nu}.
$$

*Synthetic teaching screen 4:* $B_w \ge \mathrm{CWR}$ **and** $\sigma_{\mathrm{th}} \le \sigma_{\mathrm{lim}}$.

### Link 5: Open-hardware cryostorage BOM & per-batch amortization (`economics`)

For capital BOM $C_{\mathrm{cap}}$ ($\mathrm{CU}$), variable consumables $c_{\mathrm{var}}$ ($\mathrm{CU/batch}$), annual volume $N_{\mathrm{batches}}$, and shared-core benchmark $C_{\mathrm{bench}}$:

$$
C_{\mathrm{batch}} = \frac{C_{\mathrm{cap}}}{N_{\mathrm{batches}}} + c_{\mathrm{var}}.
$$

*Synthetic teaching screen 5:* $C_{\mathrm{cap}} \le 18{,}000\ \mathrm{CU}$ **and** $C_{\mathrm{batch}} \le C_{\mathrm{bench}}$. Evaluate both sub-conditions separately so an under-utilized bench passing capital budget yet failing per-batch amortization is flagged immediately!

## Fully worked example

Verify every link end-to-end on rehearsal protocol `R_CRYO_1` from `assignments/capstone-rehearsal.csv` before auditing `P_CRYO_1` through `P_CRYO_4`:

1. **Link 1 (Osmotic):** $V_{\mathrm{eq}}/V_0 = 0.25 + 0.75(0.30/0.75) = 0.5500 \ge 0.50$, and $\tau_s = (0.75)(12.0)/(3 \times 1.50) = 2.00\ \mathrm{min} \le 3.0\ \mathrm{min}$ (**pass**).
2. **Link 2 (Toxicity):** At $T_{\mathrm{load}} = T_{\mathrm{ref}} = 277.15\ \mathrm{K}$, $J_{\mathrm{tox}} = (0.00150)(4.0)^2(2.50) = 0.06000$, giving $S_{\mathrm{tox},\%} = 100\,e^{-0.06000} = 94.18\% \ge 90.0\%$ (**pass**).
3. **Link 3 (Vitrification):** $T_g = (0.55(168.0) + 2.0(0.45)(136.0)) / (0.55 + 0.90) = 214.80 / 1.45 = 148.14\ \mathrm{K} \ge 145.0\ \mathrm{K}$, and $M_{\mathrm{cool}} = 32.0 / 20.0 = 1.60 \ge 1.25$ (**pass**).
4. **Link 4 (Nanowarming & Fracture):** $B_w = 60(12.0 \times 400{,}000)/(1080 \times 2500) = 106.67\ \mathrm{K/min} \ge 85.0\ \mathrm{K/min}$, and $\sigma_{\mathrm{th}} = 3000(1.00 \times 10^{-4})(6.0)/0.75 = 2.40\ \mathrm{MPa} \le 3.20\ \mathrm{MPa}$ (**pass**).
5. **Link 5 (Economics):** $C_{\mathrm{cap}} = 12{,}000 \le 18{,}000\ \mathrm{CU}$, and $C_{\mathrm{batch}} = 12{,}000/250 + 15.0 = 63.00 \le 75.0\ \mathrm{CU/batch}$ (**pass**).

Contrast `R_CRYO_1` against rehearsal protocol `R_CRYO_2`: it passes Link 1 ($0.5500$, $2.00\ \mathrm{min}$) and Link 3 ($148.14\ \mathrm{K}$, $1.60$), yet warming CPA loading to $291.15\ \mathrm{K}$ collapses toxicity survival to $76.37\%$ (**fails** Link 2), cutting $c_{\mathrm{NP}}$ to $7.0\ \mathrm{kg/m^3}$ drops $B_w$ to $62.22\ \mathrm{K/min}$ while $\Delta T = 10.0\ \mathrm{K}$ drives stress to $4.00\ \mathrm{MPa}$ (**fails** Link 4), and $22{,}000\ \mathrm{CU}$ CapEx / $108.00\ \mathrm{CU/batch}$ **fails** Link 5!

## Self-assessment milestones (Case Studio M1–M5) and common pitfalls

Complete the five private self-assessment milestones in `rubrics/case-studio.json`:
- **Milestone M1 (Pipeline build):** Implement all five links with explicit SI conversions and `synthetic-original` provenance tags.
- **Milestone M2 (Rehearsal reconciliation):** Reproduce `R_CRYO_1` and `R_CRYO_2` against `assignments/capstone-worked-example.md` with independent per-link pass/fail flags.
- **Milestone M3 (Candidate audit):** Screen `P_CRYO_1` through `P_CRYO_4`, confirm `P_CRYO_2` as the unique all-pass protocol, and diagnose every bottleneck.
- **Milestone M4 (Coupled sensitivity & identifiability):** Perturb `R_CRYO_1` ($+12.0\ \mathrm{K}$ load temperature, $1.5\times$ slab thickness raising $\Delta T$ $2.25\times$, and $-35\%$ nanoparticle concentration) as analyzed in Module 16, and diagnose rank-1 single-concentration toxicity degeneracy.
- **Milestone M5 (Scope & non-clinical limitations memo):** Document at least two biophysical idealizations with computational analytical bounds and explicitly disclaim clinical preservation, human organ transplant, clinical tissue/blood/gamete banking, FDA/AATB certification, academic credit, and HR credentialing.

Watch out for four common arithmetic traps: (1) forgetting to multiply `tox_Ea_kJ_mol` by $1000$ before dividing by $R = 8.31446$; (2) forgetting the factor of $60$ converting $B_w$ from $\mathrm{K/s}$ to $\mathrm{K/min}$; (3) forgetting $\times 10^{-6}$ converting `fr_alphaT_ppm_K_inv` into $\mathrm{K}^{-1}$; and (4) skipping the dual-sided economics check so `P_CRYO_4` (passing $15{,}000 \le 18{,}000\ \mathrm{CU}$ capital yet failing $100.00 > 75.0\ \mathrm{CU/batch}$) slips through Link 5!

## Out of scope

Never represent any passing synthetic capstone configuration as suitable for clinical biopreservation, human organ transplantation, clinical tissue banking, or FDA/AATB regulatory submission. This capstone serves strictly computational mastery of multi-scale cryobiology physics, unit discipline, coupled trade-offs, and honest model boundaries.
