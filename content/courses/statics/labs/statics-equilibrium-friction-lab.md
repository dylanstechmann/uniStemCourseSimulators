# Virtual Lab: Synthetic Truss Force, Beam Reaction, and Capstan-Friction Trace Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Engineering Statics (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every truss span, diagonal load, beam moment, and capstan tension trace in [equilibrium-friction-traces.csv](/api/v1/courses/statics/resources/labs/equilibrium-friction-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents a physical load-cell test, rigging qualification, PE certification, or construction approval.

## 1. Investigation Question and Learning Objectives

Multi-channel mechanical rigging diagnostics link static support reactions ($R_A$) and truss end-diagonal forces ($F_{\text{diag}}$) with Euler–Eytelwein capstan belt friction ($T_2$) and simply supported beam peak bending moments ($M_{\max}$). When synthetic traces `ST01` through `ST06` are recorded across two correlated parameter sweeps (`truss-sweep` and `friction-sweep`), how do we audit predicted equilibrium models against logged measurements while preserving unrecorded channels and avoiding false statistical independence?

By completing this virtual lab, you will:
1. Recompute symmetric support reactions $R_A$, truss end-diagonal forces $F_{\text{diag}}$, and simply supported bending moments $M_{\max}$ from first-principles equilibrium.
2. Verify capstan tight-side impending slip tension $T_2 = T_1 e^{\mu_s \beta}$ and diagnose interface slip discrepancies where measured tension falls below the dry Coulomb prediction.
3. Preserve blank unrecorded instrumentation channels and recognize non-independent correlated sweep provenance across `truss-sweep` and `friction-sweep`.

## 2. Dataset and Data Dictionary

Download [equilibrium-friction-traces.csv](/api/v1/courses/statics/resources/labs/equilibrium-friction-traces.csv) and inspect **6** rows (`ST01` through `ST06`) and **17** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_rig` | string | Synthetic trace and rig identifiers (`Synthetic-Rig-A1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `truss-sweep` (`ST01..ST03`) and `friction-sweep` (`ST04..ST06`) are correlated sweeps, not independent replicates |
| `truss_span_m`, `truss_height_m`, `applied_midspan_load_kn` | $\text{m}$, $\text{m}$, $\text{kN}$ | Symmetric truss span $L$, height $h$, and downward midspan load $P$ |
| `measured_support_reaction_kn`, `measured_diagonal_force_kn` | $\text{kN}$, $\text{kN}$ | Logged reaction $R_A$ and end-diagonal axial force $F_{\text{diag}}$ |
| `capstan_t1_kn`, `capstan_mu_s`, `capstan_wrap_rad` | $\text{kN}$, dimensionless, $\text{rad}$ | Slack-side tension $T_1$, static friction $\mu_s$, and wrap angle $\beta$ |
| `measured_t2_kn` | $\text{kN}$ | Recorded tight-side tension $T_2$; blank in `ST05` means unrecorded (never zero!) |
| `beam_length_m`, `uniform_load_kn_m`, `measured_max_moment_kn_m` | $\text{m}$, $\text{kN/m}$, $\text{kN}\cdot\text{m}$ | Simply supported span $L_b$, uniform load $w_0$, and peak moment $M_{\max}$ |
| `evidence_status` | string | `complete`, `capstan-slip-mismatch`, or `capstan-channel-unrecorded` |

## 3. Governing Equations

1. **Symmetric truss reaction and end-diagonal force ($\sin\theta = h / \sqrt{(L/2)^2 + h^2}$):**
   $$R_A = \frac{P}{2}, \qquad F_{\text{diag}} = \frac{P}{2\sin\theta} \quad [\text{kN}].$$
2. **Capstan belt impending slip:**
   $$T_{2,\text{pred}} = T_1\,e^{\mu_s \beta} \quad [\text{kN}].$$
3. **Simply supported uniform-load peak bending moment:**
   $$M_{\max,\text{pred}} = \frac{w_0 L_b^2}{8} \quad [\text{kN}\cdot\text{m}].$$

## 4. Worked Reconciliation of Record `ST01`

For `ST01` (`Synthetic-Rig-A1`, part of `truss-sweep`):
- **Truss equilibrium:** With $L = 8.00\text{ m}$, $h = 3.00\text{ m}$, and $P = 48.00\text{ kN}$, half-span is $4.00\text{ m}$, giving a $3\text{–}4\text{–}5$ diagonal triangle ($\sin\theta = 3.00/5.00 = 0.600$). Thus $R_A = 48.00 / 2 = 24.00\text{ kN}$ and $F_{\text{diag}} = 24.00 / 0.600 = 40.00\text{ kN}$.
- **Capstan friction:** With $T_1 = 2.50\text{ kN}$, $\mu_s = 0.300$, and $\beta = \pi\text{ rad}$:
  $$T_{2,\text{pred}} = 2.50\,e^{0.300 \times \pi} = 2.50 \times 2.56633 = 6.4158\text{ kN}.$$
- **Beam moment:** With $L_b = 6.00\text{ m}$ and $w_0 = 4.00\text{ kN/m}$, $M_{\max,\text{pred}} = 4.00 \times 36.00 / 8 = 18.00\text{ kN}\cdot\text{m}$. All four predictions match the logged `ST01` channels.

## 5. Analysis Sequence and Self-Check

1. Recompute $R_A$, $F_{\text{diag}}$, $T_{2,\text{pred}}$, and $M_{\max,\text{pred}}$ across all six traces (`ST01`–`ST06`). Explain why `ST04` (`capstan-slip-mismatch`) fails friction reconciliation: its predicted tight-side tension is $T_{2,\text{pred}} = 3.00\,e^{0.250 \pi} = 6.5799\text{ kN}$, whereas `measured_t2_kn` is only $3.9479\text{ kN}$ ($60\%$ of prediction), pointing to surface contamination or a lower effective friction coefficient.
2. Preserve the blank `measured_t2_kn` field in `ST05` as unrecorded telemetry rather than substituting $0.0\text{ kN}$ (since even frictionless wrapping gives $T_2 = T_1 = 3.00\text{ kN}$, never zero).
3. Note that `ST01`–`ST03` share identical capstan settings ($T_1, \mu_s, \beta$) and `ST04`–`ST06` share identical truss and beam geometry, so rows within each sweep cannot be treated as independent statistical samples.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic truss force, beam reaction, and capstan-friction`).

## 6. Limits and Provenance

All traces are synthetic rigid-body outputs with zero material deformation or dynamic shock loading. This lab provides no structural inspection certification, rigging load-chart rating, or building-code approval. Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
