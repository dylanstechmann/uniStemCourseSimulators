# Virtual Lab: Synthetic Strain-Rosette, Combined-Stress, and Column-Buckling Trace Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Mechanics of Materials (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every specimen geometry, axial load, torque, strain-gauge reading, principal stress, and critical buckling load in [strain-rosette-buckling-traces.csv](/api/v1/courses/mechanics-of-materials/resources/labs/strain-rosette-buckling-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents a laboratory material-certification test, ASTM coupon qualification, or code-compliant structural inspection.

## 1. Investigation Question and Learning Objectives

Experimental solid mechanics combines surface strain-gauge rosettes ($\varepsilon_0, \varepsilon_{45}, \varepsilon_{90}$) under combined axial-torsional loading with global stability measurements of slender struts ($P_{\text{cr}}$). When synthetic traces `MM01` through `MM06` are logged across two correlated parameter sweeps (`torque-sweep` and `slender-sweep`), how do we reconcile measured principal stress and Euler buckling predictions against recorded channels while preserving missing measurements and avoiding false statistical independence?

By completing this virtual lab, you will:
1. Recompute engineering shear strain $\gamma_{xy}$, principal strains $(\varepsilon_1, \varepsilon_2)$, and plane-stress principal stress $\sigma_1$ from rectangular $0^\circ/45^\circ/90^\circ$ rosette readings and cross-check against Mohr's circle from applied $(P, T)$.
2. Recompute elastic Euler buckling critical loads $P_{\text{cr}}$ from section second moment $I$, modulus $E$, and effective length $K L$, flagging stability anomalies such as `MM04`.
3. Preserve blank unrecorded strain channels (`MM05`) without zero-substitution and document correlated sweep provenance (`torque-sweep`, `slender-sweep`).

## 2. Dataset and Data Dictionary

Download [strain-rosette-buckling-traces.csv](/api/v1/courses/mechanics-of-materials/resources/labs/strain-rosette-buckling-traces.csv) and inspect **6** rows (`MM01` through `MM06`) and **18** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_specimen` | string | Synthetic trace and specimen IDs (`Synthetic-Shaft-A1..A3`, `Synthetic-Strut-B1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `torque-sweep` (`MM01..MM03`) and `slender-sweep` (`MM04..MM06`) are correlated sweeps, not independent replicates |
| `outer_radius_mm`, `inner_radius_mm`, `length_m`, `k_factor` | $\text{mm}, \text{mm}, \text{m}$, dimensionless | Outer radius $r_o$, inner radius $r_i$ ($0$ for solid strut), length $L$, effective length factor $K$ |
| `modulus_gpa`, `poisson_ratio` | $\text{GPa}$, dimensionless | Isotropic Young's modulus $E$ and Poisson's ratio $\nu$ |
| `axial_load_kn`, `torque_knm` | $\text{kN}, \text{kN}\cdot\text{m}$ | Axial force $P$ ($>0$ tension, $<0$ compression) and torque $T$ |
| `eps_0_ustrain`, `eps_45_ustrain`, `eps_90_ustrain` | $\mu\varepsilon$ ($10^{-6}$) | Rectangular rosette strains at $0^\circ$ (axial), $45^\circ$, and $90^\circ$ (hoop); blank in `MM05` means unrecorded (never zero!) |
| `measured_sigma1_mpa` | $\text{MPa}$ | Recorded maximum principal stress $\sigma_1$; blank in `MM05` when $\varepsilon_{45}$ is unrecorded |
| `measured_pcr_kn` | $\text{kN}$ | Recorded Euler buckling load magnitude $P_{\text{cr}}$ |
| `evidence_status` | string | `complete`, `buckling-load-mismatch`, or `rosette-45-channel-unrecorded` |

## 3. Governing Equations

1. **Section properties ($r_o, r_i$ in meters):**
   $$A = \pi(r_o^2 - r_i^2), \qquad I = \frac{\pi}{4}(r_o^4 - r_i^4), \qquad J = 2I.$$
2. **Rectangular $0^\circ/45^\circ/90^\circ$ rosette reduction and plane-stress Hooke's law:**
   $$\gamma_{xy} = 2\varepsilon_{45} - (\varepsilon_0 + \varepsilon_{90}), \qquad \varepsilon_{1,2} = \frac{\varepsilon_0 + \varepsilon_{90}}{2} \pm \sqrt{\left(\frac{\varepsilon_0 - \varepsilon_{90}}{2}\right)^2 + \left(\frac{\gamma_{xy}}{2}\right)^2},$$
   $$\sigma_1 = \frac{E}{1 - \nu^2}\left(\varepsilon_1 + \nu\varepsilon_2\right).$$
3. **Mohr's circle cross-check from $(P, T)$ ($\sigma_x = P/A$, $\sigma_y = 0$, $\tau_{xy} = T r_o / J$):**
   $$\sigma_{1,\text{Mohr}} = \frac{\sigma_x}{2} + \sqrt{\left(\frac{\sigma_x}{2}\right)^2 + \tau_{xy}^2}.$$
4. **Euler critical buckling load:**
   $$P_{\text{cr,pred}} = \frac{\pi^2 E I}{(K L)^2}.$$

## 4. Worked Reconciliation of Record `MM01`

For `MM01` (`Synthetic-Shaft-A1`, part of `torque-sweep`, $r_o = 25.0\text{ mm}$, $r_i = 15.0\text{ mm}$, $E = 200.0\text{ GPa}$, $\nu = 0.30$, $L = 1.60\text{ m}$, $K = 1.0$, $P = +80.0\text{ kN}$, $T = 1.20\text{ kN}\cdot\text{m}$):
- **Rosette reduction:** With $\varepsilon_0 = 318.31\;\mu\varepsilon$, $\varepsilon_{45} = 476.53\;\mu\varepsilon$, and $\varepsilon_{90} = -95.49\;\mu\varepsilon$:
  $$\gamma_{xy} = 2(476.53) - (318.31 - 95.49) = 730.24\;\mu\varepsilon,$$
  $$\varepsilon_1 = 111.41 + \sqrt{206.90^2 + 365.12^2} = 531.08\;\mu\varepsilon, \qquad \varepsilon_2 = -308.26\;\mu\varepsilon.$$
  Converting via plane-stress Hooke's law gives $\sigma_1 = \frac{200{,}000}{1 - 0.09}(531.08 - 0.30 \times 308.26) \times 10^{-6} = 96.40\text{ MPa}$, matching `measured_sigma1_mpa = 96.3952 MPa` and Mohr's circle directly.
- **Euler buckling:** $I = \frac{\pi}{4}(0.025^4 - 0.015^4) = 2.67035 \times 10^{-7}\text{ m}^4$, so:
  $$P_{\text{cr,pred}} = \frac{\pi^2 (2.00 \times 10^{11})(2.67035 \times 10^{-7})}{(1.0 \times 1.60)^2} = 205.90\text{ kN}.$$

## 5. Analysis Sequence and Self-Check

1. Recompute $\gamma_{xy}$, $\varepsilon_1$, $\varepsilon_2$, $\sigma_1$, and $P_{\text{cr,pred}}$ across `MM01`–`MM06`. Explain why `MM04` fails Euler reconciliation: its rosette stress $\sigma_1 = 38.36\text{ MPa}$ matches theory, yet its recorded buckling load ($24.50\text{ kN}$) is $38.1\%$ below $P_{\text{cr,pred}} = 39.56\text{ kN}$, reflecting unmodeled initial geometric imperfection or eccentric end loading.
2. In `MM05`, keep `eps_45_ustrain` and `measured_sigma1_mpa` strictly flagged as unrecorded rather than substituting $0\;\mu\varepsilon$, which would fabricate a spurious shear strain $\gamma_{xy} = -(\varepsilon_0 + \varepsilon_{90}) = +282.10\;\mu\varepsilon$.
3. Note that `MM01`–`MM03` (`torque-sweep`) share identical $(r_o, r_i, L, E, \nu, P)$ and cannot be treated as independent statistical samples of material stiffness or buckling capacity.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic strain-rosette, combined-stress, and column-buckling reconciliation`).

## 6. Limits and Provenance

All traces are synthetic mathematical outputs without experimental noise, adhesive creep, transverse-sensitivity gauge corrections, or real testing-machine compliance. This lab provides no structural qualification, ASME/AISC certification, or medical/implant testing protocol. Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
