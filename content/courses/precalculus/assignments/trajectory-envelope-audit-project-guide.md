# Multi-Constraint Trajectory and Signal Envelope Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Precalculus and Quantitative Foundations 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`precalculus:project-m1-functions-scaling` through `precalculus:project-m5-identifiability-limits`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [trajectory-envelope-rehearsal.csv](/api/v1/courses/precalculus/resources/assignments/trajectory-envelope-rehearsal.csv) (`R_PATH_1`, `R_PATH_2`)
- Project candidate table: [trajectory-envelope-candidates.csv](/api/v1/courses/precalculus/resources/assessment-specs/trajectory-envelope-candidates.csv) (`P_T1`, `P_T2`, `P_T3`, `P_T4`)

## 1. Purpose and Governing Equations

Preliminary quantitative screening tests whether candidate configurations satisfy simultaneous precalculus bounds across quadratic optimization, exponential decay, vector dot-product projection, conic eccentricity, and infinite geometric series. All configurations (`R_PATH_1`, `R_PATH_2`, `P_T1..P_T4`) are strictly synthetic mathematical models governed by five equations:

1. **Quadratic parabolic apex height:**
   $$h_{\max} = c + \frac{b^2}{4a} \quad [\text{m}] \quad (a > 0).$$
2. **Exponential decay envelope at checkpoint $t_{\text{chk}}$:**
   $$E(t_{\text{chk}}) = A_0\,e^{-k\,t_{\text{chk}}}.$$
3. **2D Vector scalar projection along $\mathbf{v} = \langle v_x, v_y \rangle$:**
   $$p_v = \frac{u_x v_x + u_y v_y}{\sqrt{v_x^2 + v_y^2}} \quad [\text{m}].$$
4. **Conic ellipse eccentricity ($a_{\text{ell}} \ge b_{\text{ell}} > 0$):**
   $$\varepsilon = \frac{\sqrt{a_{\text{ell}}^2 - b_{\text{ell}}^2}}{a_{\text{ell}}}.$$
5. **Infinite geometric series sum ($|r| < 1$):**
   $$S_\infty = \frac{s_1}{1 - r}.$$

## 2. Project Screening Thresholds and Tasks (`P_T1..P_T4`)

For the four fictional candidates `P_T1`, `P_T2`, `P_T3`, and `P_T4` in `trajectory-envelope-candidates.csv`, verify all five synthetic bounds simultaneously:
- Quadratic apex clearance: $h_{\max} \ge 25.0\text{ m}$
- Exponential settling bound: $E(t_{\text{chk}}) \le 1.50$
- Vector alignment projection: $p_v \ge 12.0\text{ m}$
- Ellipse eccentricity bound: $\varepsilon \le 0.800$
- Infinite geometric series budget: $S_\infty \le 100.0$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $h_{\max}$ and $E(t_{\text{chk}})$ for every candidate (`P_T1..P_T4`) and check each against $25.0\text{ m}$ and $1.50$.
2. Compute scalar projection $p_v$ and interior vector angle $\arccos(p_v / \|\mathbf{u}\|)$ for each candidate.
3. Compute conic eccentricity $\varepsilon$ and infinite geometric sum $S_\infty$ for each candidate.
4. Apply all five bounds jointly to `P_T1..P_T4`, identify every passing candidate (`P_T1` and `P_T4`), and document the single-channel eccentricity failure of `P_T2` ($\varepsilon = 0.8660 > 0.800$) and the five-channel failure of `P_T3`.
5. Identify at least two simplifying model assumptions across the five equations (e.g., constant quadratic coefficients without drag, pure exponential decay without additive floor, planar 2D projection, unrotated axes-aligned conic, constant geometric ratio $|r| < 1$) and state an orthogonal check for each.
6. Separate algebraic screening on synthetic tables from calculus derivative optimization, physical flight certification, or academic equivalency claims.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 5 metrics on `R_PATH_1` and `R_PATH_2` | **Practice gradebook**: Trajectory-envelope project rehearsal |
| M1 | 13 | Quadratic apex & exponential decay bounds | Case studio: `precalculus:project-m1-functions-scaling` |
| M2 | 13 | Vector scalar projection & angle alignment | Case studio: `precalculus:project-m2-trig-vectors` |
| M3 | 13 | Conic eccentricity & infinite geometric series | Case studio: `precalculus:project-m3-conics-series` |
| M4 | 14 | Joint five-threshold screening of `P_T1..P_T4` | Case studio: `precalculus:project-m4-screening-synthesis` |
| M5 | 14 | Assumptions, identifiability & scope limits | Case studio: `precalculus:project-m5-identifiability-limits` |

## 4. Rehearsal Candidates (`R_PATH_1` and `R_PATH_2`)

Verify your workflow first on [trajectory-envelope-rehearsal.csv](/api/v1/courses/precalculus/resources/assignments/trajectory-envelope-rehearsal.csv). In that rehearsal pair, `R_PATH_1` satisfies all five thresholds ($h_{\max} = 54.0\text{ m}$, $E = 1.3134$, $p_v = 20.4\text{ m}$, $\varepsilon = 0.600$, $S_\infty = 80.0$), while `R_PATH_2` fails all five ($h_{\max} = 12.0\text{ m}$, $E = 4.4626$, $p_v = 7.8\text{ m}$, $\varepsilon = 0.9231$, $S_\infty = 120.0$). Confirm your numbers in the scheduled **Trajectory-envelope project rehearsal** practice check.

## 5. Worked Example: Separate Synthetic Candidate `X_PATH`

Consider a distinct fictional candidate `X_PATH` with $a = 2.0, b = 14.0, c = 5.5$, $A_0 = 12.0, k = 0.25, t_{\text{chk}} = 9.0$, $\mathbf{u} = \langle 15, 5 \rangle\text{ m}, \mathbf{v} = \langle 4, 3 \rangle$, $a_{\text{ell}} = 10, b_{\text{ell}} = 6.5$, and $s_1 = 27, r = 0.70$:

1. **Quadratic apex:** $h_{\max} = 5.5 + \frac{196}{8} = 30.0\text{ m} \ge 25.0\text{ m}$.
2. **Exponential decay:** $E = 12.0\,e^{-2.25} = 1.2648 \le 1.50$.
3. **Vector projection:** $p_v = \frac{60 + 15}{5} = 15.0\text{ m} \ge 12.0\text{ m}$.
4. **Conic eccentricity and series:** $\varepsilon = \frac{\sqrt{100 - 42.25}}{10} = 0.7599 \le 0.800$, and $S_\infty = \frac{27}{1 - 0.70} = 90.0 \le 100.0$.

## 6. Limitations and Provenance

All candidates and thresholds are original synthetic teaching models. Passing five simplified algebraic inequalities establishes no physical certification, flight readiness, or academic credit. Original guide and CSVs: CC BY 4.0, AI-assisted authoring.
