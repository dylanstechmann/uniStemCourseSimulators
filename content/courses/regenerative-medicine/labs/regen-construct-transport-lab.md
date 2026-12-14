# Virtual Lab: Synthetic Construct Oxygen, Modulus-Retention & Angiogenesis Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Regenerative Medicine (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every construct identifier, diffusivity, oxygen demand, degradation constant, modulus, and VEGF parameter in [regen-construct-traces.csv](/api/v1/courses/regenerative-medicine/resources/labs/regen-construct-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here is an experimental measurement, laboratory protocol, or clinical claim.

## 1. Experimental Question and Learning Objectives

Thick engineered tissue constructs fail through three tightly coupled physical bottlenecks: (i) central hypoxia when half-thickness exceeds the diffusion penetration ceiling $L_{\text{max}}$, (ii) transient mechanical collapse when scaffold degradation outpaces neotissue deposition ($E_{\text{net}}(t)$ dips below target stiffness), and (iii) insufficient angiogenic gradient range when VEGF decays too rapidly. Given six synthetic construct records `RC01` through `RC06` in `regen-construct-traces.csv`, how do we audit each physical channel quantitatively, detect correlated time-point rows, and preserve unrecorded measurements without fabricating zeros?

By completing this virtual lab, you will:
1. Recompute planar oxygen penetration ceilings $L_{\text{max}}$ and dimensionless hypoxia numbers $\Gamma_{\text{slab}} = (L / L_{\text{max}})^2$, flagging hypoxic cores ($\Gamma_{\text{slab}} > 1$).
2. Evaluate decaying scaffold modulus $E_{\text{scaf}}(t)$, accumulating neotissue modulus $E_{\text{neo}}(t)$, and net composite stiffness $E_{\text{net}}(t)$, identifying transient modulus gaps.
3. Compute VEGF diffusion–decay lengths $\lambda_{\text{VEGF}}$ while preserving missing-channel records (`RC05`) as unrecorded rather than substituting zero, and recognizing that `RC01` and `RC02` are correlated longitudinal time-points of one scaffold chemistry rather than independent replicates.

## 2. Dataset and Data Dictionary

Download [regen-construct-traces.csv](/api/v1/courses/regenerative-medicine/resources/labs/regen-construct-traces.csv) and work on a preserved copy. Confirm there are **6** rows (`RC01` through `RC06`) and **17** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_construct`, `cohort_group` | string | Synthetic record ID, construct name, and correlation group (`chemistry-alpha-trajectory` for `RC01`/`RC02`) |
| `data_status` | string | Must remain `synthetic-original` |
| `diffusivity_um2_s` | $\mu\text{m}^2/\text{s}$ | Effective oxygen diffusivity $D_{O_2}$ in hydrated construct |
| `c_surface_mol_m3`, `c_crit_mol_m3` | $\text{mol/m}^3$ | Surface oxygen $C_0$ and hypoxia viability threshold $C_{\text{crit}}$ |
| `q_cell_mol_m3_s` | $\text{mol}/(\text{m}^3\cdot\text{s})$ | Volumetric cellular oxygen consumption rate $Q$ |
| `slab_half_thickness_um` | $\mu\text{m}$ | Planar construct half-thickness $L$ |
| `e_scaffold_initial_kpa`, `k_deg_per_day`, `time_days` | $\text{kPa}$, $\text{d}^{-1}$, $\text{d}$ | Initial scaffold modulus $E_{\text{scaf},0}$, hydrolytic decay constant $k_{\text{deg}}$, and elapsed time $t$ |
| `e_neotissue_max_kpa`, `k_neo_per_day` | $\text{kPa}$, $\text{d}^{-1}$ | Asymptotic neotissue modulus $E_{\text{neo,max}}$ and deposition rate $k_{\text{neo}}$ |
| `vegf_diff_um2_s`, `vegf_decay_per_s` | $\mu\text{m}^2/\text{s}$, $\text{s}^{-1}$ | Effective VEGF diffusivity and decay rate; blank in `RC05` means unrecorded |
| `evidence_status` | string | `complete`, `hypoxia-core-exceeded`, `modulus-gap-transient`, or `vegf-channel-unrecorded` |

## 3. Governing Equations

1. **Planar oxygen penetration ceiling and dimensionless hypoxia number:**
   $$L_{\text{max}} = \sqrt{\frac{2 D_{O_2} (C_0 - C_{\text{crit}})}{Q}} \quad [\mu\text{m}], \qquad \Gamma_{\text{slab}} = \left(\frac{L}{L_{\text{max}}}\right)^2.$$
   Full oxygenation holds iff $\Gamma_{\text{slab}} \le 1.00$ ($L \le L_{\text{max}}$).
2. **Remodeling composite modulus trajectory:**
   $$E_{\text{scaf}}(t) = E_{\text{scaf},0} e^{-k_{\text{deg}} t}, \qquad E_{\text{neo}}(t) = E_{\text{neo,max}} \left(1 - e^{-k_{\text{neo}} t}\right), \qquad E_{\text{net}}(t) = E_{\text{scaf}}(t) + E_{\text{neo}}(t).$$
3. **VEGF reaction–diffusion decay length (only when both VEGF columns are recorded):**
   $$\lambda_{\text{VEGF}} = \sqrt{\frac{D_{\text{VEGF}}}{k_{\text{VEGF}}}} \quad [\mu\text{m}].$$

## 4. Worked Reconciliation of Record `RC01`

For `RC01` (`Fictional-Construct-A1`, day $7.0$ of `chemistry-alpha-trajectory`):
- **Oxygen ceiling:**
  $$L_{\text{max}} = \sqrt{\frac{2 \times 2000 \times (0.20 - 0.02)}{0.015}} = \sqrt{48000} = 219.09\ \mu\text{m}, \qquad \Gamma_{\text{slab}} = \left(\frac{180}{219.09}\right)^2 = 0.6750 \le 1.$$
- **Composite modulus at $t = 7.0\text{ d}$:**
  $$E_{\text{scaf}}(7) = 80.0 e^{-0.050 \times 7.0} = 56.375\text{ kPa}, \qquad E_{\text{neo}}(7) = 60.0 (1 - e^{-0.040 \times 7.0}) = 14.653\text{ kPa},$$
  giving $E_{\text{net}}(7) = 56.375 + 14.653 = 71.03\text{ kPa}$.
- **VEGF decay length:**
  $$\lambda_{\text{VEGF}} = \sqrt{\frac{64.0}{0.0016}} = \sqrt{40000} = 200.0\ \mu\text{m}.$$

## 5. Analysis Sequence and Self-Check

1. Recompute $L_{\text{max}}$ and $\Gamma_{\text{slab}}$ for all six records. Verify that `RC03` fails oxygenation ($L_{\text{max}} = 154.92\ \mu\text{m} < L = 250.0\ \mu\text{m}$, $\Gamma_{\text{slab}} = 2.604$).
2. Recompute $E_{\text{scaf}}(t)$, $E_{\text{neo}}(t)$, and $E_{\text{net}}(t)$ for all six records. Identify why `RC04` drops to $E_{\text{net}}(14) = 21.55\text{ kPa}$ despite starting at $75.0\text{ kPa}$ (excessive $k_{\text{deg}} = 0.140\text{ d}^{-1}$ paired with sluggish $k_{\text{neo}} = 0.020\text{ d}^{-1}$).
3. Compute $\lambda_{\text{VEGF}}$ for `RC01`–`RC04` and `RC06`, and explicitly preserve `RC05` as unrecorded (`vegf-channel-unrecorded`) without zero-imputation.
4. Note that `RC01` ($t = 7\text{ d}$) and `RC02` ($t = 28\text{ d}$) share `cohort_group = chemistry-alpha-trajectory`, representing longitudinal observations of one synthetic formulation rather than independent samples ($n_{\text{independent}} < 6$).
5. Complete the public formative checks in **Practice gradebook**.

## 6. Limits and Provenance

All construct traces are synthetic mathematical outputs lacking stochastic biological noise, local oxygen-gradient feedback, and spatial heterogeneity. This virtual lab provides no laboratory assay recipe, bioreactor controller tuning, or clinical graft assessment. Original text and dataset: CC BY 4.0, AI-assisted synthetic authoring.
