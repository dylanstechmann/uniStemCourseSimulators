# Capstone Project Guide: Synthetic Nuclear-System Integration Audit

## Project purpose

This ungraded project asks learners to integrate the course's neutronics, thermal, material, shielding, detection, and fuel-cycle screens into one audit of a fictional nuclear system. The system is a synthetic heat source with a defined fuel-pin geometry, a two-layer shield, a detector, and a discharged-fuel ledger. No real facility, source, detector, fuel, or operating procedure is represented. The deliverable is a design-review memo and a completed screening table, not a design for a real installation.

The project is the scheduled route through the capstone. It is formative, self-assessed, and explicitly outside licensing, safety, waste-classification, and calibration-traceability claims. A candidate can pass every algebraic screen and still be unsuitable for real use because of an unevaluated failure mode, an uncalibrated detector, or an unknown material history.

## Data and provenance

Two CSV files support the project. `assignments/capstone-rehearsal.csv` contains rehearsal candidates R1 and R2. `assessment-specs/integration-audit-candidates.csv` contains candidates P1 through P4. Both use the same columns: `candidate_id`, `data_status`, `gross_counts`, `gross_time_s`, `background_counts`, `background_time_s`, `efficiency`, `emission_probability`, `layer1_thickness_cm`, `layer1_mu_per_cm`, `layer1_buildup`, `layer2_thickness_cm`, `layer2_mu_per_cm`, `layer2_buildup`, `gamma_energy_MeV`, `gamma_multiplicity`, `heat_scale_S`, `linear_heat_kW_m`, `coolant_temp_C`, `clad_outer_radius_mm`, `clad_inner_radius_mm`, `clad_k_W_mK`, `gap_conductance_kW_m2K`, `fuel_radius_mm`, `fuel_k_W_mK`, `film_h_kW_m2K`, and `notes`. Every row is labeled `synthetic-original`. Missing values are preserved as blanks and are never treated as zero.

A separate `labs/fuel-cycle-mass-balance-synthetic.csv` file provides feed, product, and tails assays, burnup, heavy-metal mass, specific activity, cooling time, half-life, and decay energy. The guide's fifth link uses that file. The separate worked example in `assignments/capstone-worked-example.md` redoes the rehearsal arithmetic so learners can check their pipeline.

## The five coupled links

1. **Count rate and activity.** Form the gross and background rates $m_g=N_g/t_g$ and $m_b=N_b/t_b$, subtract to obtain the net rate $n=m_g-m_b$, and infer the activity $A=n/(\varepsilon P_\gamma T)$, where $T$ is the two-layer transmission. Record the counting uncertainty and the efficiency and emission-probability uncertainties separately. Do not apply a shield correction twice.
2. **Two-layer transmission.** Compute $T=B_1e^{-\mu_1x_1}B_2e^{-\mu_2x_2}$. Report each layer and the product. Explain why a single thickness does not identify $\mu$ and $B$ separately, and why multiplying buildup factors is an approximation when the spectrum changes between layers.
3. **Decay-heat proxy.** Compute $P_{\text{proxy}}=S A E_\gamma N_\gamma\times1.602\times10^{-13}$ W from the tabulated scale, activity, gamma energy, and multiplicity. This is a bookkeeping proxy, not a decay-heat library or a thermal-hydraulic calculation.
4. **Fuel-pin thermal screen.** Compute the centerline temperature from the series resistances: coolant film, cladding conduction, gap conductance, and solid-fuel conduction. Report each rise and the total. State whether the result is an average or a peak estimate.
5. **Fuel-cycle mass balance.** From the fuel-cycle CSV, compute product and tails mass, closure, burnup energy, activity after cooling, and a decay-heat proxy. State whether the assays are mass or atom fractions and keep the heavy-metal denominator consistent with the burnup.

## Screening thresholds

The synthetic screens are: net count rate at least 0.80 cps; inferred activity at most 10.0 Bq; two-layer transmission at most 0.60; centerline temperature at most 900 °C; decay-heat proxy at most 4.0 W; and fuel-cycle mass-balance closure within $10^{-9}$ kg. These thresholds are teaching values chosen to make candidates pass or fail for instructive reasons. They are not regulatory limits, license conditions, waste-classification criteria, dose constraints, or safety acceptance criteria.

For each rehearsal and candidate row, complete a table with the computed values, pass/fail flags, the dominant uncertainty, and the limiting link. A candidate can fail one link and pass another; report the pattern rather than a single aggregate score. A candidate can pass all five and still be unsuitable because the model omits a failure mode or because a calibration is not traceable.

## Uncertainty and identifiability

The audit must distinguish three kinds of uncertainty. Input uncertainty comes from counting statistics and declared parameter ranges. Model uncertainty comes from the choice of transmission, conduction, and decay-heat models. Structural uncertainty comes from what the model omits, such as axial peaking, two-phase flow, or a different cladding alloy. The memo should name at least one example of each.

Identifiability is the question of whether the data can separate the parameters. A single count rate constrains the product of activity, efficiency, emission probability, and transmission. A single transmission constrains a combination of attenuation and buildup. A single centerline temperature constrains a combination of gap conductance, fuel conductivity, and linear heat rate. The project asks learners to demonstrate at least two degeneracies and to propose an orthogonal probe that would break each one.

Sensitivity analysis is not the same as uncertainty analysis. A sensitivity study varies one input and observes the output. An uncertainty analysis propagates a distribution. The project asks for a one-at-a-time sensitivity table and a simple quadrature estimate for the activity chain. It does not require a Monte Carlo simulation, although a learner may use one if the assumptions are documented.

## Milestones (self-assessment)

M1 sets up the calculation pipeline, checks units, and preserves missing values. M2 reconciles R1 and R2 with the separate worked example. M3 computes the full P1–P4 table, including the thermal and fuel-cycle links. M4 performs sensitivity and identifiability analysis: vary efficiency, attenuation, gap conductance, and cooling time within stated ranges, and determine which pass/fail decisions flip. M5 writes the scope and limitations section, separating synthetic threshold screening from radiation safety, licensing, waste classification, calibration traceability, and human-dose compliance.

The five milestones are recorded as zero-point Case studio entries. They are self-assessment prompts, not graded assignments. A learner may complete them in any order, but the memo should show the final integrated table and the reasoning that connects the links.

## Out of scope

Do not propose real source acquisition, fuel fabrication, shielding construction, or reactor operation. Do not claim that a synthetic candidate is safe, licensed, compliant, or ready for operation. Do not present calibration constants or efficiency curves as traceable to a national metrology institute. Do not design an enrichment cascade, provide a reprocessing recipe, evaluate safeguards, or classify waste. The project is a quantitative reasoning exercise using synthetic data; its value is in disciplined bookkeeping, uncertainty propagation, and honest identification of what the data cannot establish.

## Self-check rubric

Before submitting, verify each link independently. For the count-rate link, confirm that gross and background times are used in the correct order, that the net rate is positive before inversion, and that the activity uncertainty includes counting, efficiency, and emission probability. For the transmission link, confirm that the exponents add and that the buildup factors are applied once per layer. For the thermal link, confirm that each radius is used in the correct resistance and that the coolant temperature is the bulk, not the film, temperature. For the fuel-cycle link, confirm that the product and tails masses sum to the feed and that the burnup denominator is heavy metal.

For the narrative, state which candidate passes each screen and which fails, and separate a numerical failure from a model limitation. If an activity is below a detection limit, report an upper bound. If a transmission is consistent with more than one $(\mu,B)$ pair, say so and propose a second thickness. If the heat proxy is used, remind the reader that its scale is arbitrary. If the centerline temperature is close to the screen, show the contribution that dominates and the parameter that could flip the result.

Finally, check the boundary statement. The report should say that all inputs are synthetic, that the exercise is formative, and that it does not establish radiation safety, licensing, waste classification, calibration traceability, or human-dose compliance. A report that gets every number right but presents the model as an operational decision aid is not defensible. A report that states the limits clearly and still shows the arithmetic is meeting the assignment.

## Derivation

The five links are compositions of simple balances. The count-rate chain starts with the definition of a rate and inverts the product of efficiency, emission probability, and transmission. The transmission link applies the exponential attenuation law twice and multiplies the two layer results. The decay-heat proxy multiplies activity by energy per decay and a declared scale. The thermal link integrates Fourier's law through each cylindrical layer, producing one temperature drop per resistance. The fuel-cycle link solves two linear conservation equations for product and tails mass. Each derivation is deliberately local; the integration difficulty is in the interfaces, not in the algebra.

## Fully worked example

Rehearsal R1 has gross 1200 counts in 600 s and background 600 counts in 600 s, so the net rate is $2.0-1.0=1.0$ cps. With efficiency 0.35, emission probability 0.85, and two-layer transmission $T=1.05e^{-0.20\times2}\times1.02e^{-0.25\times1}=0.5591$, the inferred activity is $1.0/(0.35\times0.85\times0.5591)=6.01$ Bq. The decay-heat proxy with $S=1.0\times10^{12}$, 1.25 MeV, and unit multiplicity is $6.01\times1.25\times1.602\times10^{-13}\times10^{12}=1.204$ W. The thermal screen uses $q'=16$ kW/m and the radii and conductivities in the CSV; it gives a centerline temperature of about 794.8 °C, below 900 °C. R1 passes the declared screens under the stated model.

Rehearsal R2 has gross 900 counts in 600 s, a thinner shield, and a higher linear heat rate. Its net rate is 0.5 cps, its transmission is 0.6829, its activity is 2.46 Bq, and its centerline temperature is about 984.0 °C. It fails the rate, transmission, and thermal screens while passing activity and decay heat. The fuel-cycle row for the same campaign has feed 1000 kg at 0.0071, product 0.045, and tails 0.0025, giving 108.235 kg product, 891.765 kg tails, and zero closure. The memo reports the per-link pattern and identifies the transmission and gap-conductance assumptions as the dominant review items.

## References

Link-only references and comparators; no source prose, figures, problems or data are imported:

- `nsic-mit-ocw-22-02` — MIT OCW 22.02 — Introduction to Applied Nuclear Physics, Massachusetts Institute of Technology OpenCourseWare. https://ocw.mit.edu/courses/22-02-introduction-to-applied-nuclear-physics-spring-2012/
- `nsic-iaea-nuclear-energy` — IAEA — What is Nuclear Energy? The Fundamentals of Nuclear Power, International Atomic Energy Agency. https://www.iaea.org/newscenter/news/what-is-nuclear-energy-the-fundamentals-of-nuclear-power
- `nsic-nrc-reactor-concepts` — NRC Students — Nuclear Reactor Concepts, U.S. Nuclear Regulatory Commission. https://www.nrc.gov/reading-rm/basic-ref/students.html
