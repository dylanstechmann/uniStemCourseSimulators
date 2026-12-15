# Coupled Bioprocess & Non-Pathogenic Containment Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Microbiology 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`microbiology:project-m1-kinetics` through `microbiology:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [bioprocess-containment-rehearsal.csv](/api/v1/courses/microbiology/resources/assignments/bioprocess-containment-rehearsal.csv) (`R_BIO_1`, `R_BIO_2`)
- Project candidate table: [bioprocess-containment-candidates.csv](/api/v1/courses/microbiology/resources/assessment-specs/bioprocess-containment-candidates.csv) (`P_M1`, `P_M2`, `P_M3`, `P_M4`)

## 1. Purpose and Model Equations

Preliminary microbial system screening evaluates coupled algebraic constraints across continuous chemostat substrate utilization, volumetric biomass productivity, thermal effluent inactivation, biofilm nutrient penetration, and trace bacteriophage infection probability. All configurations (`R_BIO_1`, `R_BIO_2`, `P_M1..P_M4`) are strictly synthetic mathematical surrogates governed by five equations:

1. **Chemostat steady-state effluent substrate:**
   $$S^* = \frac{K_s\,D}{\mu_{\max} - D} \quad [\text{g/L}].$$
2. **Volumetric biomass productivity:**
   $$P_X = D\,Y_{X/S}\,(S_{\text{in}} - S^*) \quad [\text{g/(L}\cdot\text{h)}].$$
3. **Thermal decontamination $\log_{10}$ reduction at holding temperature $T$:**
   $$D_T = D_{\text{ref}}\,10^{(121.1 - T)/Z} \quad [\text{min}], \qquad L_{\text{red}} = \frac{t_{\text{hold}}}{D_T}.$$
4. **Biofilm critical substrate penetration depth (in $\mu\text{m}$):**
   $$L_{\text{crit}} = 10^6\,\sqrt{\frac{2\,D_e\,S_0}{R_v}} \quad [\mu\text{m}].$$
5. **Single-hit trace phage infection probability:**
   $$P_{\text{inf}} = 1 - e^{-m_{\text{phage}}}.$$

## 2. Project Screening Thresholds and Tasks (`P_M1..P_M4`)

For the four fictional project candidates `P_M1`, `P_M2`, `P_M3`, and `P_M4` in `bioprocess-containment-candidates.csv`, test whether each candidate satisfies all five synthetic screening thresholds:
- Effluent substrate bound: $S^* \le 0.250\text{ g/L}$
- Productivity floor: $P_X \ge 1.50\text{ g/(L}\cdot\text{h)}$
- Thermal inactivation bound: $L_{\text{red}} \ge 12.0$ decades
- Biofilm penetration floor: $L_{\text{crit}} \ge 45.0\ \mu\text{m}$
- Phage contamination bound: $P_{\text{inf}} \le 0.050$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $S^*$ and washout ratio $D/\mu_{\max}$ for every candidate (`P_M1..P_M4`).
2. Compute volumetric productivity $P_X$ and steady-state biomass $X^* = Y_{X/S}(S_{\text{in}} - S^*)$ for every candidate.
3. Compute $D_T$ and thermal $\log_{10}$ reduction $L_{\text{red}}$ at each candidate's holding temperature $T$.
4. Compute biofilm penetration depth $L_{\text{crit}}$ and trace phage infection probability $P_{\text{inf}}$ for every candidate.
5. Apply all five thresholds jointly to `P_M1..P_M4`, identify every passing candidate (`P_M1` and `P_M4`), and document the single-channel thermal inactivation failure of `P_M2` ($L_{\text{red}} = 7.778 < 12.0$) and multi-channel failure of `P_M3`.
6. Identify at least two simplifying idealizations (e.g., maintenance-free $Y_{X/S}$, isothermal plug-flow holding, zero-order biofilm uptake, or random Poisson phage mixing) and propose an analytical sensitivity check for each.
7. Separate mathematical threshold screening from wet-lab culturing protocols, regulatory approval (FDA/EMA), human/patient dosing, or commercial facility certification.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 5 metrics on `R_BIO_1` and `R_BIO_2` | **Practice gradebook**: Coupled bioprocess containment rehearsal |
| M1 | 13 | Chemostat effluent $S^*$ & washout margins (Task 1) | Case studio: `microbiology:project-m1-kinetics` |
| M2 | 13 | Biomass yield & productivity $P_X$ (Task 2) | Case studio: `microbiology:project-m2-chemostat` |
| M3 | 13 | $Z$-value thermal inactivation $L_{\text{red}}$ (Task 3) | Case studio: `microbiology:project-m3-inactivation` |
| M4 | 14 | Biofilm $L_{\text{crit}}$, phage $P_{\text{inf}}$ & selection (Tasks 4–5) | Case studio: `microbiology:project-m4-antimicrobial-screening` |
| M5 | 14 | Idealizations, identifiability & scope limits (Tasks 6–7) | Case studio: `microbiology:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_BIO_1` and `R_BIO_2`)

Before analyzing `P_M1..P_M4`, verify your calculation pipeline on [bioprocess-containment-rehearsal.csv](/api/v1/courses/microbiology/resources/assignments/bioprocess-containment-rehearsal.csv) using the same five thresholds ($S^* \le 0.250\text{ g/L}$, $P_X \ge 1.50\text{ g/(L}\cdot\text{h)}$, $L_{\text{red}} \ge 12.0$, $L_{\text{crit}} \ge 45.0\ \mu\text{m}$, $P_{\text{inf}} \le 0.050$). In this rehearsal pair, `R_BIO_1` passes every check ($S^* = 0.1125\text{ g/L}$, $P_X = 2.5677\text{ g/(L}\cdot\text{h)}$, $L_{\text{red}} = 13.703$, $L_{\text{crit}} = 69.28\ \mu\text{m}$, $P_{\text{inf}} = 0.02955$), whereas `R_BIO_2` fails all five criteria. Confirm your numbers in the scheduled **Coupled bioprocess containment rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X_BIO`

Consider a distinct fictional candidate `X_BIO` with $S_{\text{in}} = 13.0\text{ g/L}$, $K_s = 0.100\text{ g/L}$, $\mu_{\max} = 0.860\text{ h}^{-1}$, $Y_{X/S} = 0.490\text{ g/g}$, $D = 0.460\text{ h}^{-1}$, $T = 126.1\,^\circ\text{C}$, $D_{\text{ref}} = 1.50\text{ min}$, $Z = 10.0\,^\circ\text{C}$, $t_{\text{hold}} = 6.40\text{ min}$, $D_e = 6.20 \times 10^{-10}\text{ m}^2/\text{s}$, $S_0 = 0.025\text{ kg/m}^3$, $R_v = 6.00 \times 10^{-3}\text{ kg/(m}^3\cdot\text{s)}$, and $m_{\text{phage}} = 0.035$:

1. **Chemostat substrate and productivity:** $S^* = \frac{0.100 \times 0.460}{0.860 - 0.460} = 0.1150\text{ g/L} \le 0.250\text{ g/L}$, and $P_X = 0.460 \times 0.490 \times (13.0 - 0.1150) = 2.9043\text{ g/(L}\cdot\text{h)} \ge 1.50\text{ g/(L}\cdot\text{h)}$.
2. **Thermal inactivation:** $D_{126.1} = 1.50 \times 10^{-0.50} = 0.4743\text{ min}$, so $L_{\text{red}} = 6.40 / 0.4743 = 13.492 \ge 12.0$.
3. **Biofilm depth and phage infection:** $L_{\text{crit}} = 10^6 \sqrt{2(6.20 \times 10^{-10})(0.025)/(6.00 \times 10^{-3})} = 71.88\ \mu\text{m} \ge 45.0\ \mu\text{m}$, and $P_{\text{inf}} = 1 - e^{-0.035} = 0.03439 \le 0.050$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Clearing five algebraic bounds does not establish bioprocess validation, regulatory sterility compliance, clinical trial eligibility, or physical biosafety readiness, and human dosing and wet-lab pathogen protocols are strictly excluded. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
