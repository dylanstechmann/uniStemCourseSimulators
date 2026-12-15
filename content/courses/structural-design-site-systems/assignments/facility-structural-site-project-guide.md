# Integrated Facility Structural-Site Design Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Structural Design & Site Civil Systems 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`structural-design-site-systems:project-m1-loads-framing` through `structural-design-site-systems:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [facility-structural-site-rehearsal.csv](/api/v1/courses/structural-design-site-systems/resources/assignments/facility-structural-site-rehearsal.csv) (`R_FAC_1`, `R_FAC_2`)
- Project candidate table: [facility-structural-site-candidates.csv](/api/v1/courses/structural-design-site-systems/resources/assessment-specs/facility-structural-site-candidates.csv) (`P_S1`, `P_S2`, `P_S3`, `P_S4`)

## 1. Purpose and Coupled Screening Equations

Preliminary facility structural-site scoping couples superstructure member capacities, shallow-foundation bearing and consolidation limits, and post-development stormwater detention bounds. All configurations (`R_FAC_1`, `R_FAC_2`, `P_S1`–`P_S4`) are strictly synthetic teaching models evaluated with shared modulus $E_s = 200{,}000\text{ MPa}$ using five deterministic equations:

1. **RC girder LRFD flexural demand-to-capacity ratio** ($A_s, b, d$ in $\text{mm}^2, \text{mm}$; $f_y, f'_c$ in $\text{MPa}$; $M_u$ in $\text{kN}\cdot\text{m}$):
   $$a = \frac{A_s f_y}{0.85 f'_c b}, \qquad \phi M_n = 0.90\,A_s f_y\left(d - \frac{a}{2}\right)\times 10^{-6}, \qquad \text{DCR}_{\text{RC}} = \frac{M_u}{\phi M_n}.$$
2. **Steel exterior column AISC buckling demand-to-capacity ratio** ($F_{ys}$ in $\text{MPa}$, $A_g$ in $\text{mm}^2$, $P_u$ in $\text{kN}$):
   $$F_e = \frac{\pi^2 E_s}{(KL/r)^2}, \qquad F_{cr} = \begin{cases}\left(0.658^{F_{ys}/F_e}\right)F_{ys}, & KL/r \le 4.71\sqrt{E_s/F_{ys}},\\ 0.877\,F_e, & KL/r > 4.71\sqrt{E_s/F_{ys}},\end{cases} \qquad \text{DCR}_{\text{st}} = \frac{P_u}{0.90\,F_{cr}\,A_g \times 10^{-3}}.$$
3. **Shallow square-footing Terzaghi bearing factor of safety:**
   $$q_u = 1.3\,c'\,N_c + (\gamma_s D_f)\,N_q + 0.4\,\gamma_s\,B\,N_\gamma\quad [\text{kPa}], \qquad FS_b = \frac{q_u}{P_{\text{serv}}/B^2}.$$
4. **1D normally consolidated primary consolidation settlement:**
   $$\Delta H = \frac{H_0 \times 1000}{1 + e_0}\,C_c\,\log_{10}\left(\frac{\sigma'_0 + \Delta\sigma'}{\sigma'_0}\right)\quad [\text{mm}].$$
5. **Post-development stormwater detention outflow ratio:**
   $$Q_{\text{post}} = \frac{C_{\text{post}}\,i\,A_{\text{site}}}{360}\quad [\text{m}^3/\text{s}], \qquad Q_{\text{out}} = Q_{\text{post}}\,(1 - \eta_{\text{det}}), \qquad R_{\text{out}} = \frac{Q_{\text{out}}}{Q_{\text{allow}}}.$$

## 2. Project Screening Thresholds and Tasks (`P_S1`–`P_S4`)

For project candidates `P_S1`, `P_S2`, `P_S3`, and `P_S4` in `facility-structural-site-candidates.csv`, test whether each candidate satisfies all five synthetic screening thresholds:
- RC girder flexural ratio: $\text{DCR}_{\text{RC}} \le 1.000$
- Steel column buckling ratio: $\text{DCR}_{\text{st}} \le 1.000$
- Footing bearing factor of safety: $FS_b \ge 3.00$
- Consolidation settlement limit: $\Delta H \le 25.0\text{ mm}$
- Stormwater detention outflow ratio: $R_{\text{out}} \le 1.000$

Complete the seven tasks across Milestones M1–M5:
1. Evaluate $\phi M_n$ and $\text{DCR}_{\text{RC}}$ for `P_S1`–`P_S4`.
2. Check $KL/r$ relative to $4.71\sqrt{E_s/F_{ys}} = 113.4$ and compute $\phi_c P_n$ and $\text{DCR}_{\text{st}}$ for `P_S1`–`P_S4`.
3. Compute Terzaghi bearing $FS_b$ and consolidation settlement $\Delta H$ for `P_S1`–`P_S4`.
4. Compute post-detention discharge $Q_{\text{out}}$ and ratio $R_{\text{out}}$ for `P_S1`–`P_S4`.
5. Apply all five bounds jointly: identify `P_S1` and `P_S4` as passing all five criteria, isolate `P_S2`'s single-channel stormwater outflow violation ($Q_{\text{out}} = 0.2411\text{ m}^3/\text{s}$, $R_{\text{out}} = 1.418 > 1.000$), and document `P_S3`'s failure across all five channels.
6. State at least two model idealizations across the five equations (e.g., uniaxial concentric column check without $P$-$\Delta$, uniform clay layer without 3D stress overlap, scalar detention efficiency $\eta_{\text{det}}$) and propose an orthogonal check for each.
7. Maintain clear separation between synthetic algebraic screening and PE structural stamping, building permits, OSHA shoring authorization, or FEMA floodplain certification.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 5 metrics on `R_FAC_1` and `R_FAC_2` | **Practice gradebook**: Integrated facility structural-site project rehearsal |
| M1 | 13 | RC girder flexure & rehearsal verification (Task 1) | Case studio: `structural-design-site-systems:project-m1-loads-framing` |
| M2 | 13 | Steel column Euler–Johnson buckling (Task 2) | Case studio: `structural-design-site-systems:project-m2-rc-steel` |
| M3 | 13 | Shallow footing bearing & consolidation (Task 3) | Case studio: `structural-design-site-systems:project-m3-foundations` |
| M4 | 14 | Stormwater outflow & candidate selection (Tasks 4–5) | Case studio: `structural-design-site-systems:project-m4-hydrology-selection` |
| M5 | 14 | Idealizations, checks & non-PE scope limits (Tasks 6–7) | Case studio: `structural-design-site-systems:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_FAC_1` and `R_FAC_2`)

Before evaluating `P_S1`–`P_S4`, verify your calculator or script on [facility-structural-site-rehearsal.csv](/api/v1/courses/structural-design-site-systems/resources/assignments/facility-structural-site-rehearsal.csv). Candidate `R_FAC_1` clears every synthetic threshold ($\text{DCR}_{\text{RC}} = 0.8600$, $\text{DCR}_{\text{st}} = 0.8585$, $FS_b = 4.716$, $\Delta H = 21.94\text{ mm}$, $R_{\text{out}} = 0.8533$), whereas `R_FAC_2` violates all five ($\text{DCR}_{\text{RC}} = 1.2813$, $\text{DCR}_{\text{st}} = 1.5299$, $FS_b = 2.051$, $\Delta H = 58.00\text{ mm}$, $R_{\text{out}} = 1.5006$). Confirm your numbers in the scheduled **Integrated facility structural-site project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X_FAC`

Consider a distinct fictional candidate `X_FAC` with $A_s = 2300\text{ mm}^2$, $f_y = 420\text{ MPa}$, $f'_c = 32\text{ MPa}$, $b = 350\text{ mm}$, $d = 540\text{ mm}$, $M_u = 370\text{ kN}\cdot\text{m}$; $F_{ys} = 345\text{ MPa}$, $A_g = 8500\text{ mm}^2$, $KL/r = 60.0$, $P_u = 1700\text{ kN}$; $B = 3.30\text{ m}$, $D_f = 1.50\text{ m}$, $c' = 16\text{ kPa}$, $N_c = 25.13$, $N_q = 12.72$, $N_\gamma = 9.70$, $\gamma_s = 18.5\text{ kN/m}^3$, $P_{\text{serv}} = 2420\text{ kN}$; $H_0 = 2.60\text{ m}$, $e_0 = 0.88$, $C_c = 0.22$, $\sigma'_0 = 120\text{ kPa}$, $\Delta\sigma' = 20\text{ kPa}$; and $C_{\text{post}} = 0.70$, $i = 80.0\text{ mm/h}$, $A_{\text{site}} = 2.00\text{ ha}$, $\eta_{\text{det}} = 0.55$, $Q_{\text{allow}} = 0.175\text{ m}^3/\text{s}$:

1. **RC flexure:** $a = \frac{2300 \times 420}{0.85 \times 32 \times 350} = 101.47\text{ mm}$, $\phi M_n = 425.37\text{ kN}\cdot\text{m}$, giving $\text{DCR}_{\text{RC}} = 370 / 425.37 = 0.8698 \le 1.000$.
2. **Steel buckling:** $F_e = 548.31\text{ MPa}$, $F_{cr} = (0.658^{345/548.31})(345) = 265.12\text{ MPa}$, $\phi_c P_n = 2028.2\text{ kN}$, giving $\text{DCR}_{\text{st}} = 1700 / 2028.2 = 0.8382 \le 1.000$.
3. **Bearing and settlement:** $q_u = 1112.56\text{ kPa}$, $q_{\text{app}} = 222.22\text{ kPa}$, $FS_b = 5.007 \ge 3.00$; $\Delta H = 20.37\text{ mm} \le 25.0\text{ mm}$.
4. **Stormwater outflow:** $Q_{\text{post}} = 0.3111\text{ m}^3/\text{s}$, $Q_{\text{out}} = 0.1400\text{ m}^3/\text{s}$, $R_{\text{out}} = 0.8000 \le 1.000$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Clearing five algebraic inequalities provides zero PE structural stamp, municipal building permit, contractor bid qualification, OSHA trench authorization, or FEMA floodplain compliance. Original guide and synthetic CSVs: CC BY 4.0, AI-assisted authoring.
