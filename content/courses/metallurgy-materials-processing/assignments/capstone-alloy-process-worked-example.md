
# Capstone Worked Example: Rehearsal Candidates R_ALLOY_1 and R_ALLOY_2

## Purpose

This worked example evaluates both rehearsal rows in
`assignments/capstone-alloy-process-dossier-candidates.csv` exactly as the project guide specifies. Recompute each
number yourself before comparing; the point of the rehearsal is to catch a units error before it propagates into the
production candidates.

Everything below is synthetic-original teaching data. The worked example is part of an unreviewed, formative-only
package and establishes nothing about any real alloy or process.

## R_ALLOY_1, screen 1: composition and hardenability

R_ALLOY_1 contains 0.32 wt% C, 0.6 wt% Mn, 0.4 wt% Cr and 0.08 wt% Mo. The carbon equivalent is

$$
CE = 0.32 + \frac{0.6}{6} + \frac{0.4 + 0.08}{5} = 0.516 ,
$$

and the martensite start temperature is

$$
M_s = 539 - 423(0.32) - 30.4(0.6) - 12.1(0.4) - 7.5(0.08) = 380\ ^{\circ}\mathrm{C}.
$$

The synthetic ideal critical diameter is

$$
D_I = 40 + 400\left(0.516 - 0.20\right) = 166.4\ \mathrm{mm},
$$

against a required value of 66.67 mm for a 40 mm section at quench severity 0.6.
R_ALLOY_1 passes screen 1: CE sits inside the 0.30 to 0.55 window, M_s is above 250 degrees Celsius and D_I exceeds
the requirement.

## R_ALLOY_1, screen 2: tempering response

Tempering at 620 degrees Celsius for 2 h gives

$$
P = (620 + 273.15)\left(20 + \log_{10} 2\right) = 18132 ,
$$

so the synthetic hardness is

$$
HV = 1250 - 0.05(18132) = 343.4 ,
$$

which corresponds to 327.1 HB and an estimated tensile strength of

$$
\sigma_{uts} = 3.45 \times 327.1 = 1128\ \mathrm{MPa}.
$$

That value lies inside the 900 to 1250 MPa window, so screen 2 passes.

## R_ALLOY_1, screen 3: fatigue crack growth

With a service stress of 300 MPa and a stress range of 110 MPa, the maximum stress is
355 MPa. The critical crack depth for K_IC = 49.83 MPa m to the power one half and Y = 1.12 is

$$
a_c = \frac{1}{\pi}\left(\frac{49.83}{1.12 \times 355}\right)^{2} = 5\ \mathrm{mm}.
$$

The integrated Paris life from 0.6 mm to 5 mm with C = 8 × 10⁻¹⁴ is

$$
N = \frac{2\left(\sqrt{0.005} - \sqrt{6 \times 10^{-4}}\right)}
{8 \times 10^{-14}\left(1.12 \times 110 \times \sqrt{\pi}\right)^{3}} = 110956\ \mathrm{cycles},
$$

which exceeds the 100,000-cycle requirement, so screen 3 passes.

## R_ALLOY_1, screen 4: creep and oxidation

The synthetic Larson-Miller parameter at 150 MPa is

$$
P_{LM} = 21000 - 5.0(150) = 20250 ,
$$

and at 810 K the rupture life is

$$
t_r = 10^{\,20250/810 - 20} = 100000\ \mathrm{h}.
$$

The parabolic oxide thickness over 20,000 h with k_p = 0.3 micrometre squared per hour is

$$
x = \sqrt{0.3 \times 20000} = 77.46\ \mu\mathrm{m},
$$

which is below the 120 micrometre allowance. Screen 4 passes.

## R_ALLOY_1, screen 5: unit cost

The 850 cm cubed forging has a mass of 6.673 kg, so the material cost is

$$
m\,p_{kg} = 6.673 \times 6 = 40.04\ \mathrm{CU},
$$

and the amortised heat-treatment cost is

$$
\frac{2500}{20} = 125\ \mathrm{CU}.
$$

The unit cost is 165 CU against a budget of 200 CU, so screen 5 passes. All five screens pass,
and R_ALLOY_1 is the rehearsal case that must be reproduced exactly.

## R_ALLOY_2: a candidate that fails three screens

R_ALLOY_2 has 0.36 wt% C, 0.7 wt% Mn, 0.2 wt% Cr and 0.05 wt% Mo, giving CE = 0.5267 and
M_s = 362.6 degrees Celsius. The synthetic ideal critical diameter of 170.7 mm exceeds the 120 mm
requirement for its 60 mm section at severity 0.5, so screen 1 passes.

Tempering at 720 degrees Celsius for 4 h gives P = 20461, HV = 227, 216.1 HB and an
estimated strength of 745.7 MPa. That is below the 900 MPa floor, so screen 2 fails: the temper is far too
severe for the strength target.

Screen 3 also fails. The maximum stress is 430 MPa, the critical depth is 3.162 mm and the Paris life
is 8722 cycles, well below 100,000.

Screen 4 passes, with P_LM = 20300, a rupture life of 115273 h and an oxide thickness of 77.46
micrometre against an allowance of 120. Screen 5 fails, with a material cost of 42.39 CU, an
amortised process cost of 125 CU and a unit cost of 167.4 CU against a 100 CU
budget.

R_ALLOY_2 therefore fails three of five screens. The engineering reading is that its tempering schedule and its
section economics are incompatible with the declared targets, not that the grade is unusable: a shorter or cooler
temper would recover screen 2 at the cost of toughness, and a larger batch would amortise the heat treatment enough
to recover screen 5. Screen 3 would need a lower stress range or a larger initial-flaw allowance.

## Reproducing the production candidates

Run the same five screens on `P_ALLOY_1` through `P_ALLOY_4` and record the five computed quantities, the five flags
and one verdict per candidate. Do not average the screens, do not delete a screen that fails and do not adjust an
input to make a candidate pass. State explicitly that all data are synthetic and that no candidate is approved for
manufacture.
