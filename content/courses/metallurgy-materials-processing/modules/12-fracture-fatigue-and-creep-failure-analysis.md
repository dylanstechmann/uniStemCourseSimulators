
# Fracture, Fatigue & Creep Failure Analysis

## Learning aims

Most engineering failures are not single overload events. They are the slow growth of a crack under cyclic load, the
accumulation of creep strain at temperature, or the brittle propagation of a defect that was always present. This
module applies linear elastic fracture mechanics to predict fast fracture, integrates the Paris law to estimate
fatigue life, and uses the Larson-Miller parameter to collapse creep rupture data onto a single curve.

Failure analysis is an evidence discipline before it is a calculation. The calculation tells you which mechanism is
consistent with the observed crack size, cycle count and service temperature; it never replaces the fractography.
All material properties and geometries used here are synthetic teaching values.

## Fracture mechanics

For a sharp crack of length a in a plate loaded at stress sigma, the stress field near the tip is characterised by a
single parameter:

$$
K_I = Y \sigma \sqrt{\pi a},
$$

with Y a geometry factor of order one. Fast fracture occurs when K_I reaches the plane-strain fracture toughness
K_IC, so the critical crack size at a given stress is

$$
a_c = \frac{1}{\pi}\left(\frac{K_{IC}}{Y\sigma}\right)^{2}.
$$

This is the calculation behind fitness-for-service assessment: measure the largest credible flaw, compute the
critical size, and compare. Note that the critical size scales with the square of the toughness divided by the
stress, so a modest stress reduction buys a disproportionate increase in tolerable flaw size.

For a perfectly brittle solid the Griffith energy balance gives an alternative, energy-based fracture criterion:

$$
\sigma_f = \sqrt{\frac{2 E \gamma}{\pi a}},
$$

with E the elastic modulus and gamma the surface energy. Comparing the Griffith and toughness approaches shows why
metals are tough: their fracture energy includes plastic work at the tip, which is orders of magnitude larger than
the true surface energy.

## Derivation: Paris law integration and the Larson-Miller parameter

### 1. Fatigue crack growth

Under cyclic loading the crack grows a small increment per cycle, and the growth rate depends on the stress
intensity range:

$$
\frac{da}{dN} = C\left(\Delta K\right)^{m}, \qquad \Delta K = Y \Delta\sigma \sqrt{\pi a}.
$$

For the common exponent m equal to three, substituting and integrating from an initial depth a_0 to a final depth a_c
gives a closed form:

$$
N = \frac{2\left(\sqrt{a_c} - \sqrt{a_0}\right)}{C\left(Y\Delta\sigma\sqrt{\pi}\right)^{3}}.
$$

Two consequences follow immediately. Life depends only weakly on the initial flaw size, because the square root
compresses differences, and it depends very strongly on the stress range, because the third power of the stress range
appears in the denominator.

### 2. Creep and the Larson-Miller parameter

At temperatures above roughly 0.4 of the melting temperature, metals deform progressively under constant load. The
steady-state creep rate follows

$$
\dot{\varepsilon}_{ss} = A\sigma^{n}\exp\!\left(-\frac{Q}{RT}\right),
$$

so both stress and temperature accelerate rupture dramatically. Because time and temperature trade off, rupture data
at different temperatures collapse onto a single master curve through the Larson-Miller parameter:

$$
P = T\left(C + \log_{10} t_r\right),
$$

with C usually near 20 for metals, T in kelvin and t_r the rupture time in hours. Rearranging gives the rupture life
at a service temperature:

$$
t_r = 10^{\,P/T - C}.
$$

The parameter is a correlation, not a mechanism. It works well for a given alloy and stress range and must not be
extrapolated across a change of rupture mechanism, such as a transition from transgranular to intergranular failure.

### 3. Creep life sensitivity

Because the steady-state rate depends on stress raised to a power of three to five, a small stress increase produces a
large life reduction:

$$
\frac{t_{r,2}}{t_{r,1}} = \left(\frac{\sigma_1}{\sigma_2}\right)^{n}.
$$

That exponent is the reason superheater tubes are designed with generous stress margins and the reason a small
over-temperature excursion is treated as a life-consuming event rather than a nuisance.

## Fully worked example

A synthetic glass plate has E = 210 GPa, surface energy 1.2 J per square metre and an internal crack of half length
1.0 mm. The Griffith stress is

$$
\sigma_f = \sqrt{\frac{2 \times 210\times10^{9} \times 1.2}{\pi \times 1.0\times10^{-3}}} = 12.67\ \mathrm{MPa},
$$

so a brittle material with that flaw fails at a modest stress, which is why glass strength is governed by flaw
population rather than by intrinsic bonding.

Now take a steel plate with K_IC = 55 MPa m to the power one half, Y = 1.12, a 2.0 mm edge crack and a 250 MPa
stress. The applied stress intensity is

$$
K_I = 1.12 \times 250 \times \sqrt{\pi \times 0.002} = 22.19\ \mathrm{MPa\,m^{0.5}},
$$

which is below K_IC, so the plate does not fail on the first load but will grow the crack cyclically. With
C = 2 × 10⁻¹³, a stress range of 120 MPa and depths from 0.5 mm to 6 mm, the Paris life is

$$
N = \frac{2\left(\sqrt{0.006} - \sqrt{5 \times 10^{-4}}\right)}
{2 \times 10^{-13}\left(1.12 \times 120 \times \sqrt{\pi}\right)^{3}} = 40759\ \mathrm{cycles}.
$$

For the same case, a critical crack calculation at 300 MPa with K_IC = 55 MPa m to the power one half gives

$$
a_c = \frac{1}{\pi}\left(\frac{55}{1.12 \times 300}\right)^{2} = 0.008529\ \mathrm{m}
= 8.529\ \mathrm{mm}.
$$

Any detected crack deeper than that value requires immediate removal from service.

Finally, a synthetic superalloy with a Larson-Miller parameter of 20,000 and C = 20 at 823 K has a rupture life of

$$
t_r = 10^{20000/823 - 20} = 20014\ \mathrm{h}.
$$

Doubling the service stress with a creep exponent of 4 would divide that life by sixteen, which is why design
margins in high-temperature plant are set on stress rather than on time.

## Reading a fracture surface

Ductile overload produces necking, shear lips and dimpled rupture. Cleavage produces flat facets and river markings.
Fatigue produces beach marks or striations, with the initiation site usually at a stress concentration or a
manufacturing defect. Creep produces intergranular cavitation and, in the final stage, a small dimpled region at the
centre of a largely intergranular surface. Each of these observations constrains the calculation: a beach-marked
surface with an origin at a corrosion pit points to corrosion-fatigue, and the calculation must then use the
corrosion-reduced section rather than the nominal one.

## Practice connections and scope

The practice set computes a Griffith stress, a stress intensity factor, a Paris-law life and a Larson-Miller rupture
time, and audits a pressure-vessel fitness-for-service decision. All toughness values, growth constants and
parameters are synthetic teaching values; the reading is unreviewed and formative-only and is not a fitness-for-service
assessment.
