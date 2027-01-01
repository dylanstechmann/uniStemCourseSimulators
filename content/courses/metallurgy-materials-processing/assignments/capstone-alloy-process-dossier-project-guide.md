
# Capstone Project Guide: Alloy and Process Selection with a Failure-Analysis Dossier

## Purpose and scope

The capstone asks you to take a synthetic alloy and process candidate list, run five independent engineering screens
on every row, and defend which candidates survive. The screens are deliberately simplified so that every number can
be recomputed by hand, and they are deliberately independent so that a candidate cannot hide a failing mechanism
behind a good average.

This is a formative, ungraded exercise in a hobby and learning open-source project developed with substantial AI
assistance. The candidate table is entirely synthetic and every row carries the status `synthetic-original`. Passing
all five screens is not a production release approval, not a welding or heat-treatment procedure qualification, and
not a substitute for a metallurgical failure-analysis laboratory report.

## Input data

The candidate table is `assignments/capstone-alloy-process-dossier-candidates.csv`. Each row supplies a composition
in weight percent, a section size and quench severity, a tempering schedule, a cyclic load description and an initial flaw
size, a service temperature and stress with an oxidation constant, and a cost block. Two rehearsal rows
(`R_ALLOY_1` and `R_ALLOY_2`) are worked in full in `assignments/capstone-alloy-process-worked-example.md` so that you
can validate your implementation before attempting the four production candidates.

## Derivation: the five screening equations

Each screen is a closed-form chain that converts measured or declared inputs into one decision quantity. The
derivations below are the complete mathematical content of the dossier: no finite-element solver, thermodynamic
database or statistical model sits behind them. Read them as bookkeeping that a reviewer can recompute by hand,
because that is exactly what makes the exercise auditable.

## Screen 1: composition and hardenability

Compute the carbon equivalent and the martensite start temperature:

$$
CE = C + \frac{Mn}{6} + \frac{Cr + Mo + V}{5} + \frac{Ni + Cu}{15},
$$

$$
M_s = 539 - 423\,C - 30.4\,Mn - 17.7\,Ni - 12.1\,Cr - 7.5\,Mo .
$$

Estimate an ideal critical diameter with the synthetic teaching correlation

$$
D_I = 40 + 400\left(CE - 0.20\right)\ \mathrm{mm},
$$

and compare it with the required diameter for the section and quench severity:

$$
D_{I,\mathrm{req}} = \frac{d_{\mathrm{section}}}{H_{\mathrm{quench}}} ,
$$

with H equal to 1.0 for water, 0.6 for oil, 0.5 for polymer and 0.2 for air. Screen 1 passes when
0.30 is at most CE and CE is at most 0.55, when M_s is at least 250 degrees Celsius, and when D_I is at least
D_I,req. The correlation is a teaching device, not a Grossmann hardenability calculation.

## Screen 2: tempering response

Compute the Hollomon-Jaffe parameter and the synthetic hardness response:

$$
P = \left(T_{\mathrm{temper}} + 273.15\right)\left(20 + \log_{10} t_{\mathrm{temper}}\right),
\qquad
HV = 1250 - 0.05\,P .
$$

Convert hardness to an estimated tensile strength with HB equal to HV divided by 1.05 and the steel conversion
sigma_uts equal to 3.45 HB. Screen 2 passes when the estimated strength lies between 900 and 1250 MPa, which is the
declared window that balances strength against toughness for this synthetic grade family.

## Screen 3: fatigue crack growth

Compute the maximum stress, the critical crack depth and the Paris-law life:

$$
\sigma_{max} = \sigma_{\mathrm{service}} + \frac{\Delta\sigma}{2},
\qquad
a_c = \frac{1}{\pi}\left(\frac{K_{IC}}{Y\sigma_{max}}\right)^{2},
$$

$$
N = \frac{2\left(\sqrt{a_c} - \sqrt{a_0}\right)}{C\left(Y\Delta\sigma\sqrt{\pi}\right)^{3}} .
$$

Screen 3 passes when a_c exceeds a_0 and N is at least 100,000 cycles. The exponent is fixed at three so that the
integrated form stays closed and checkable.

## Screen 4: creep and oxidation

Compute the Larson-Miller parameter from the service stress with the synthetic correlation

$$
P_{LM} = 21000 - 5.0\,\sigma_{\mathrm{service}},
$$

then the rupture life and the parabolic oxide thickness over the 20,000 h design exposure:

$$
t_r = 10^{\,P_{LM}/T_{\mathrm{service}} - 20},
\qquad
x_{\mathrm{ox}} = \sqrt{k_p \times 20000}.
$$

Screen 4 passes when t_r is at least 20,000 h and x_ox does not exceed the declared oxidation allowance.

## Screen 5: unit cost

Compute the part mass from the envelope volume and density, the material cost from the price per kilogram, and the
amortised process cost from the heat-treatment batch cost divided by the batch size:

$$
m = \frac{V \rho}{1000},
\qquad
C_{\mathrm{unit}} = m\,p_{\mathrm{kg}} + \frac{C_{\mathrm{batch}}}{n_{\mathrm{batch}}} .
$$

Screen 5 passes when the unit cost does not exceed the declared budget.

## Fully worked example

Rehearsal candidate R_ALLOY_1 carries 0.32 wt% C, 0.6 wt% Mn, 0.4 wt% Cr and 0.08 wt% Mo, so
CE = 0.516 and M_s = 380 degrees Celsius against a 66.67 mm diameter requirement and an ideal
critical diameter of 166.4 mm. A 2 h temper at 620 degrees Celsius gives P = 18132,
HV = 343.4, 327.1 HB and 1128 MPa. The fatigue screen returns a critical depth of 5 mm and
a life of 110956 cycles, the high-temperature screen returns a rupture life of 100000 h with a 77.46
micrometre scale, and the cost screen returns 165 CU against a 200 CU budget. R_ALLOY_1
passes all five gates.

Rehearsal candidate R_ALLOY_2 returns a tempered strength of 745.7 MPa, a fatigue life of 8722 cycles and
a unit cost of 167.4 CU, so it fails the tempering, fatigue and cost screens while passing composition and
creep-oxidation. The same five computations applied to `P_ALLOY_1` through `P_ALLOY_4` are the deliverable of the
project, and the full arithmetic for both rehearsal rows is in
`assignments/capstone-alloy-process-worked-example.md`.

## Milestones

Work through the five milestones in order. Each milestone is a self-assessment item in the Case studio; each asks
you to certify that you implemented one link, verified its units, kept the pass and fail flags separate, and labelled
every output as synthetic.

1. **M1 microstructure and hardenability spec.** Implement screen 1 and reproduce the two rehearsal rows exactly.
2. **M2 tempering and strength screen.** Implement screen 2, including the hardness-to-strength conversion.
3. **M3 fatigue screen.** Implement screen 3, including the critical depth and the integrated Paris life.
4. **M4 creep and oxidation screen.** Implement screen 4, including the Larson-Miller inversion.
5. **M5 cost, scope and dossier assembly.** Implement screen 5, assemble the five-link dossier, and write the scope
   statement that lists what the dossier does not establish.

## Reporting requirements

Report each candidate as a row with the five computed quantities, the five flags and a one-sentence engineering
verdict. State explicitly that all inputs are synthetic, that the screens use teaching correlations rather than
qualified design data, and that no candidate is approved for manufacture, welding, heat treatment or service. Where a
candidate fails, name the mechanism and the single change that would most likely bring it inside the screen, then
state the trade-off that change would introduce elsewhere.

## What this exercise does not do

The dossier does not perform a Grossmann hardenability calculation, a thermo-mechanical finite-element simulation, a
Jominy end-quench correlation, a defect-tolerance assessment under a recognised fitness-for-service standard, or a
welding procedure qualification. It does not model residual stress, distortion, hydrogen diffusion or embrittlement
kinetics. It does not use any measured property from a real heat of steel. Those are all deferred, and the honest
description of the dossier is a structured formative exercise in coupled screening.
