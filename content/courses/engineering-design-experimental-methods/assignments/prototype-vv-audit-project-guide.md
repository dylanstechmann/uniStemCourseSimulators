# Prototype Verification & Validation (V&V) Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Engineering Design and Experimental Methods 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`engineering-design-experimental-methods:project-m1-utility` through `engineering-design-experimental-methods:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [prototype-vv-rehearsal.csv](/api/v1/courses/engineering-design-experimental-methods/resources/assignments/prototype-vv-rehearsal.csv) (`R_DES_1`, `R_DES_2`)
- Project candidate table: [prototype-vv-candidates.csv](/api/v1/courses/engineering-design-experimental-methods/resources/assessment-specs/prototype-vv-candidates.csv) (`P_D1`, `P_D2`, `P_D3`, `P_D4`)

## 1. Purpose and Model Equations

Preliminary engineering verification and validation (V&V) requires screening candidate prototypes jointly across design utility, measurement uncertainty, gage capability, statistical process capability, and Weibull life. All candidates (`R_DES_1`, `R_DES_2`, `P_D1..P_D4`) are strictly synthetic mathematical models evaluated using the following five equations and shared weights ($w_1 = 0.40$, $w_2 = 0.35$, $w_3 = 0.25$, coverage factor $k = 2.00$):

1. **Weighted design utility score:**
   $$U_{\text{des}} = 0.40\,s_1 + 0.35\,s_2 + 0.25\,s_3.$$
2. **GUM expanded uncertainty ratio relative to half-tolerance $\Delta_{\text{allow}}$:**
   $$u_c = \sqrt{u_{\text{typeA}}^2 + u_{\text{typeB}}^2}, \qquad U_{95} = 2.00\,u_c, \qquad r_U = \frac{U_{95}}{\Delta_{\text{allow}}}.$$
3. **Gage R&R %Tolerance (two-sided $2\Delta_{\text{allow}}$ width):**
   $$\sigma_{\text{GRR}} = \sqrt{\sigma_{\text{repeat}}^2 + \sigma_{\text{reprod}}^2}, \qquad \% \text{Tol}_{GRR} = 100\,\frac{3\,\sigma_{\text{GRR}}}{\Delta_{\text{allow}}}.$$
4. **Two-sided process capability index:**
   $$C_{pk} = \frac{\Delta_{\text{allow}} - |\mu_{\text{shift}}|}{3\,\sigma_{\text{proc}}}.$$
5. **Weibull $B_{10}$ life quantile ($10\%$ failure probability):**
   $$B_{10} = \eta\,\left[-\ln(0.90)\right]^{1/\beta} \quad [\text{h}].$$

## 2. Project Screening Thresholds and Tasks (`P_D1..P_D4`)

For the four fictional project candidates `P_D1`, `P_D2`, `P_D3`, and `P_D4` in `prototype-vv-candidates.csv`, test whether each candidate satisfies all five synthetic screening thresholds:
- Weighted design utility bound: $U_{\text{des}} \ge 0.750$
- GUM expanded uncertainty ratio bound: $r_U \le 0.250$
- Gage R&R %Tolerance bound: $\% \text{Tol}_{GRR} \le 15.0\%$
- Process capability bound: $C_{pk} \ge 1.33$
- Weibull $B_{10}$ life bound: $B_{10} \ge 1000\text{ h}$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $U_{\text{des}}$ for every candidate (`P_D1..P_D4`) and check against $0.750$.
2. Compute $u_c$, $U_{95}$, and $r_U$ for each candidate and check against $0.250$.
3. Compute $\sigma_{\text{GRR}}$ and $\% \text{Tol}_{GRR}$ for each candidate and verify the $15.0\%$ Gage R&R limit.
4. Compute $C_{pk}$ and Weibull $B_{10}$ life for each candidate.
5. Apply all five thresholds jointly to `P_D1..P_D4`, identify every passing candidate (`P_D1` and `P_D4`), and document the single-channel Gage R&R failure of `P_D2` ($\% \text{Tol}_{GRR} = 18.00\% > 15.0\%$) and multi-channel failure of `P_D3`.
6. Identify at least two simplifying model idealizations (e.g., linear additive utility weights, uncorrelated GUM inputs, zero operator-part Gage interaction, normal centered $C_{pk}$, or single-mode Weibull scaling) and propose an orthogonal analytical check for each.
7. Separate mathematical threshold screening from clinical trial authorization, FDA/EMA regulatory clearance, human dosing, or commercial release claims.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 5 metrics on `R_DES_1` and `R_DES_2` | **Practice gradebook**: Prototype V&V audit project rehearsal |
| M1 | 13 | Weighted design utility $U_{\text{des}}$ (Task 1) | Case studio: `engineering-design-experimental-methods:project-m1-utility` |
| M2 | 13 | GUM combined & expanded uncertainty ratio $r_U$ (Task 2) | Case studio: `engineering-design-experimental-methods:project-m2-gum` |
| M3 | 13 | Crossed Gage R&R $\% \text{Tol}_{GRR}$ screening (Task 3) | Case studio: `engineering-design-experimental-methods:project-m3-grr` |
| M4 | 14 | Capability $C_{pk}$, Weibull $B_{10}$ & candidate selection (Tasks 4–5) | Case studio: `engineering-design-experimental-methods:project-m4-capability-life` |
| M5 | 14 | Idealizations, identifiability & scope limits (Tasks 6–7) | Case studio: `engineering-design-experimental-methods:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_DES_1` and `R_DES_2`)

Before analyzing `P_D1..P_D4`, verify your calculation workflow on [prototype-vv-rehearsal.csv](/api/v1/courses/engineering-design-experimental-methods/resources/assignments/prototype-vv-rehearsal.csv) using the same five thresholds. In this rehearsal pair, `R_DES_1` passes every check ($U_{\text{des}} = 0.830$, $r_U = 0.200$, $\% \text{Tol}_{GRR} = 12.00\%$, $C_{pk} = 1.500$, $B_{10} = 1150.6\text{ h}$), whereas `R_DES_2` fails all five criteria ($U_{\text{des}} = 0.6425$, $r_U = 0.375$, $\% \text{Tol}_{GRR} = 22.50\%$, $C_{pk} = 0.848$, $B_{10} = 686.0\text{ h}$). Confirm your numbers in the scheduled **Prototype V&V audit project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X_DES`

Consider a distinct fictional candidate `X_DES` with $s = (0.86, 0.84, 0.80)$, $\Delta_{\text{allow}} = 0.550\text{ mm}$, $u_A = 0.030\text{ mm}$, $u_B = 0.040\text{ mm}$, $\sigma_{\text{repeat}} = 0.015\text{ mm}$, $\sigma_{\text{reprod}} = 0.020\text{ mm}$, $\mu_{\text{shift}} = 0.055\text{ mm}$, $\sigma_{\text{proc}} = 0.110\text{ mm}$, $\beta = 2.30$, and $\eta = 3400\text{ h}$:

1. **Utility:** $U_{\text{des}} = 0.40(0.86) + 0.35(0.84) + 0.25(0.80) = 0.8380 \ge 0.750$.
2. **GUM ratio:** $u_c = 0.0500\text{ mm}$, $U_{95} = 0.1000\text{ mm}$, $r_U = 0.1000 / 0.550 = 0.1818 \le 0.250$.
3. **Gage R&R:** $\sigma_{\text{GRR}} = 0.0250\text{ mm}$, $\% \text{Tol}_{GRR} = 100 \times (3 \times 0.0250 / 0.550) = 13.64\% \le 15.0\%$.
4. **Capability & $B_{10}$:** $C_{pk} = (0.550 - 0.055) / (3 \times 0.110) = 1.500 \ge 1.33$, and $B_{10} = 3400\,[-\ln(0.90)]^{1/2.30} = 1278.1\text{ h} \ge 1000\text{ h}$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Clearing five algebraic thresholds does not establish product safety certification, FDA/EMA regulatory approval, clinical trial readiness, or commercial release. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
