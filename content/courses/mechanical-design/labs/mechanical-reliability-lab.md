# Virtual Lab: Synthetic Fatigue S–N, Bolted Joint Stiffness, and Bearing Life Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Mechanical Design (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every fatigue cycle count, bolt load, and bearing life trace in [mechanical-reliability-traces.csv](/api/v1/courses/mechanical-design/resources/labs/mechanical-reliability-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents physical laboratory test coupons, certified Weibull lot testing, or PE sign-off.

## 1. Investigation Question and Learning Objectives

Multi-channel mechanical reliability traces combine notch fatigue life (Goodman equivalent stress and Basquin $S$–$N$ scaling), preloaded bolted-joint tension tracking ($F_b = F_i + C P$), and rolling-bearing $L_{10}$ endurance records. When synthetic records `MD01` through `MD06` are logged across two correlated parameter sweeps (`load-sweep` and `preload-sweep`), how do we audit model consistency while preserving missing channels and avoiding false independence pooling?

By completing this virtual lab, you will:
1. Recompute Modified Goodman safety factors $n_f$, equivalent reversed stresses $\sigma_{\text{rev}}$, and Basquin cycle predictions $N_{\text{pred}}$, flagging `MD04`'s life mismatch.
2. Reconcile bolted-joint stiffness partitioning $C = k_b/(k_b + k_m)$, bolt tension $F_b$, and separation factor $n_0$.
3. Recompute ball-bearing $L_{10}$ hours while preserving the blank unrecorded `MD05` bearing channel and correlated sweep provenance.

## 2. Dataset and Data Dictionary

Download [mechanical-reliability-traces.csv](/api/v1/courses/mechanical-design/resources/labs/mechanical-reliability-traces.csv) and work on a preserved copy. Confirm **6** rows (`MD01`–`MD06`) and **22** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_assembly` | string | Synthetic trace and assembly IDs (`Synthetic-Drive-A1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `load-sweep` (`MD01..MD03`) and `preload-sweep` (`MD04..MD06`) are correlated sweeps |
| `s_ut_mpa`, `s_e_corr_mpa`, `sigma_a_nom_mpa`, `sigma_m_nom_mpa`, `k_f`, `basquin_b` | MPa, dimensionless | Fatigue parameters; scale nominal stresses by $K_f$ |
| `measured_cycles_n` | cycles | Recorded fatigue cycles; `MD04` is an intentional `fatigue-life-mismatch` |
| `bolt_stiffness_kn_mm`, `member_stiffness_kn_mm`, `preload_kn`, `external_load_kn`, `measured_bolt_force_kn` | kN/mm, kN | Joint stiffnesses, preload $F_i$, pull load $P$, and recorded bolt force $F_b$ |
| `bearing_c10_kn`, `bearing_eq_load_kn`, `bearing_exp_a`, `speed_rpm`, `measured_l10_hr` | kN, rpm, h | Bearing parameters and recorded $L_{10}$; blank in `MD05` means unrecorded (never zero!) |
| `evidence_status` | string | `complete`, `fatigue-life-mismatch`, or `bearing-channel-unrecorded` |

## 3. Governing Equations

1. **Notch-scaled Modified Goodman & Basquin finite life ($\sigma_a = K_f \sigma_{a,\text{nom}}$, $\sigma_m = K_f \sigma_{m,\text{nom}}$):**
   $$n_f = \left(\frac{\sigma_a}{S_e} + \frac{\sigma_m}{S_{ut}}\right)^{-1}, \qquad \sigma_{\text{rev}} = \frac{\sigma_a}{1 - \sigma_m / S_{ut}}, \qquad N_{\text{pred}} = 10^6 \left(\frac{\sigma_{\text{rev}}}{S_e}\right)^{1/b}.$$
2. **Bolted joint partitioning and separation margin:**
   $$C = \frac{k_b}{k_b + k_m}, \qquad F_{b,\text{pred}} = F_i + C\,P, \qquad n_0 = \frac{F_i}{(1 - C)\,P}.$$
3. **Rolling-bearing $L_{10}$ life:**
   $$L_{10,\text{hr}} = \frac{10^6}{60\,n}\left(\frac{C_{10}}{P_{\text{eq}}}\right)^a.$$

## 4. Worked Reconciliation of Record `MD01`

For `MD01` (`Synthetic-Drive-A1`, part of `load-sweep`):
- **Fatigue:** $\sigma_a = 1.60(190.0) = 304.0\text{ MPa}$, $\sigma_m = 1.60(95.0) = 152.0\text{ MPa}$, giving $n_f = (304/250 + 152/700)^{-1} = 0.6978$, $\sigma_{\text{rev}} = 304 / (1 - 152/700) = 388.32\text{ MPa}$, and $N_{\text{pred}} = 10^6 (388.32/250)^{-1/0.090} = 7499$ cycles (matching `7499`).
- **Bolted joint:** $C = 420/(420 + 1260) = 0.250$, $F_{b,\text{pred}} = 45.0 + 0.250(24.0) = 51.00\text{ kN}$ (matching `51.000`), and $n_0 = 45.0 / (0.750 \times 24.0) = 2.50$.
- **Bearing:** $L_{10,\text{hr}} = \frac{10^6}{60 \times 1200}(32.0/3.20)^3 = 13888.9\text{ h}$ (matching `13888.9`).

## 5. Analysis Sequence and Self-Check

1. Recompute $n_f$, $N_{\text{pred}}$, $F_b$, $n_0$, and $L_{10,\text{hr}}$ across all six traces (`MD01`–`MD06`). Confirm why `MD04` is flagged `fatigue-life-mismatch`: $N_{\text{pred}} = 13550$ cycles, whereas `measured_cycles_n` is only `1626` cycles ($0.12\times$ predicted), pointing to unmodeled fretting or surface-decarburization knockdown.
2. Keep `MD05` `measured_l10_hr` flagged as unrecorded rather than substituting `0` h.
3. Recognize that `MD01`–`MD03` share identical $(S_{ut}, S_e, K_f, b, k_b, k_m, F_i, C_{10}, \text{rpm})$ and are correlated sweep steps, not independent statistical samples.

## 6. Limits and Provenance

All traces are synthetic mathematical outputs with zero instrumentation noise or physical lot testing. This lab confers no PE stamp, ISO 281 qualification, or structural durability certification. Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
