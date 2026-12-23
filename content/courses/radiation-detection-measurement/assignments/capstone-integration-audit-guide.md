# Capstone Project Guide: Synthetic Ex-Core Detector, Shield & Decay-Heat Integration Audit

## Project purpose

This optional, ungraded project asks learners to integrate the course's detection, shielding, statistics and decay-heat concepts in a synthetic ex-core audit. The scenario is a fictional radiation-detection station outside a fictional reactor-like heat source. The station has a gamma detector, a shield of stated thickness and material, a cooling-loop temperature proxy and a set of synthetic measurements. No real facility, source, detector or operating procedure is represented. The deliverable is an analysis memo and a completed screening table, not a design for a real installation.

## Data and provenance

Two capstone CSVs are provided. `assignments/capstone-rehearsal.csv` contains rehearsal candidates R_DET_1 and R_DET_2, and `assessment-specs/detector-audit-candidates.csv` contains candidates P_DET_1 through P_DET_4. Both use the same columns: `candidate_id`, `data_status`, `gross_counts`, `gross_time_s`, `background_counts`, `background_time_s`, `dead_time_us`, `efficiency`, `emission_probability`, `shield_thickness_cm`, `mu_per_cm`, `buildup_factor`, `gamma_energy_keV`, `gamma_multiplicity`, `station_scale_S` and `notes`. There is no detector-distance column and no separate decay-heat column; the heat proxy is derived from the listed gamma energy, multiplicity and arbitrary scale, as shown below. Both files are labeled `synthetic-original` in `data_status`. The separate worked example in `assignments/capstone-worked-example.md` works through the rehearsal candidates and documents each arithmetic step so learners can check their pipeline.

## The five coupled links

1. **Source and count rate.** From gross and background counts and counting times, form the observed rates $m_g=N_g/t_g$ and $m_b=N_b/t_b$, correct each separately with $r_i=m_i/(1-m_i\tau)$, then subtract: $n=r_g-r_b$. Verify $m_g\tau<1$ and $m_b\tau<1$; note the sensitivity to the assumed $\tau$. Do not apply the dead-time factor to the already-subtracted net rate.
2. **Efficiency and activity.** Using the stated full-energy-peak efficiency and emission probability, compute the efficiency-corrected activity and propagate the counting, efficiency and emission-probability uncertainties. Compare the result with the synthetic activity screen.
3. **Shield transmission.** Compute narrow-beam transmission $T = \exp(-\mu x)$ and the broad-beam estimate $T_B = B \exp(-\mu x)$ with the stated buildup factor. Compare with the synthetic transmission screen and explain why a single thickness does not identify $\mu$ and $B$ separately.
4. **Detection limit.** Compute the paired-time Currie variance $V=\mu_b(1+t_g/t_b)$ with $\mu_b=r_b t_g$, then $L_c=1.645\sqrt{V}$, $L_d=2.71+3.29\sqrt{V}$ and $\mathrm{MDA}=L_d/(t_g\varepsilon P_\gamma)$. State whether the efficiency-corrected activity exceeds the MDA; if it does not, report an upper bound rather than a detection.
5. **Decay-heat proxy.** Compute $P_{\mathrm{proxy}}=S A E_\gamma N_\gamma \times 1.602\times10^{-13}$ W from the tabulated `station_scale_S`, `gamma_energy_keV` and `gamma_multiplicity`, and compare with the synthetic heat screen. This is a bookkeeping proxy, not a decay-heat library or thermal-hydraulic calculation.

## Screening thresholds and candidate table

The synthetic screens are: net dead-time-corrected rate at least 0.50 cps; efficiency-corrected activity at most 8.0 Bq; broad-beam shield transmission at most 0.25; MDA at most 3.0 Bq; decay-heat proxy at most 4.0 W. These numbers are teaching thresholds chosen to make candidates pass or fail for instructive reasons. They are not regulatory limits, license conditions, waste-classification criteria, dose constraints or safety acceptance criteria.

For each rehearsal and candidate row, complete a table with the five computed outputs, pass/fail flags, the dominant uncertainty, and the limiting link. Then write a short memo that identifies which candidate is most robust to plausible parameter changes, which fails more than one screen, and which conclusions would change if the dead-time model, buildup factor or efficiency calibration were wrong. A candidate can pass all five synthetic screens and still be unusable in practice because of calibration traceability, unmodeled background, temperature drift, or an incorrect decay scheme.

## Milestones (self-assessment)

M1 sets up the calculation pipeline and checks units and missing-value handling. M2 reconciles the rehearsal candidates and verifies the worked example. M3 computes the full candidate table with uncertainty propagation. M4 performs sensitivity and identifiability analysis: vary dead time, efficiency, buildup and attenuation within stated uncertainties and determine which pass/fail decisions flip. M5 writes the scope and limitations section, explicitly separating synthetic threshold screening from radiation safety, detector calibration traceability, licensing, waste classification and human-dose compliance.

## Out of scope

Do not propose real source acquisition, handling or shielding construction. Do not claim that a synthetic candidate is safe, licensed, compliant or ready for operation. Do not present calibration constants or efficiency curves as traceable to a national metrology institute. The project is a quantitative reasoning exercise using synthetic data; its value is in disciplined bookkeeping, uncertainty propagation and honest identification of what the data cannot establish.

## Self-check rubric

Before submitting, verify each link independently. For the counting table, confirm that the gross and blank times are used in the correct order, that both dead-time products are below one, that gross and blank rates are corrected separately, and that the paired-time variance uses the corrected blank expectation scaled to the gross counting time. For the channel table, confirm that the two calibration peaks are the ones identified as known, that the slope and intercept have units consistent with keV per channel and keV, and that the unknown energy follows from the fitted line rather than from a visual estimate. Check that missing channels are skipped or explicitly interpolated, never treated as zero.

For the audit narrative, state which candidate passes each screen and which fails, and separate a numerical failure from a model limitation. A candidate can pass the rate screen and fail the MDA screen; that pattern should be reported explicitly rather than collapsed into a single score. If an activity is below the MDA, report an upper bound and do not present it as a detected quantity. If a transmission is consistent with more than one $(\mu,B)$ pair, say so and propose a second thickness. If the heat proxy is used, remind the reader that its station scale is arbitrary and that it is not a thermal-hydraulic calculation.

Finally, check the boundary statement. The report should say that all inputs are synthetic, that the exercise is formative, and that it does not establish radiation safety, licensing, waste classification, calibration traceability or human-dose compliance. A report that gets every number right but presents the model as an operational decision aid is not defensible. A report that states the limits clearly and still shows the arithmetic is meeting the assignment.
