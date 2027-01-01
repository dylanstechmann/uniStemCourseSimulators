
# Welding, Joining & Heat-Affected Zones

## Learning aims

A weld is a small casting embedded in a heat treatment. This module computes heat input from the arc parameters,
estimates the 800 to 500 degrees Celsius cooling time with a Rosenthal-type relation, evaluates carbon equivalent
as a hardenability and cracking index, and reasons about dilution, heat-affected-zone microstructure and residual
stress.

The metallurgical questions in welding are always the same three: what microstructure forms in the heat-affected
zone, how hard and crack-susceptible is it, and what residual stress does the thermal cycle leave behind. All values
in this module are synthetic teaching numbers and no weld procedure is qualified here.

## Heat input

The heat delivered per unit length of weld is

$$
H = \frac{\eta U I}{v},
$$

with eta the arc efficiency, U the arc voltage, I the current and v the travel speed. Heat input is expressed in
joules per millimetre or kilojoules per millimetre. Everything about the resulting microstructure follows from this
single number plus the plate thickness, the preheat and the material properties.

Increasing current or voltage raises heat input; increasing travel speed lowers it. That trade-off is the main lever
a welder has, and it is why the same joint made at double the travel speed has a very different heat-affected zone
even though the arc looks identical.

## Derivation: cooling time, carbon equivalent and dilution

### 1. The 800 to 500 degrees Celsius cooling time

The austenite decomposition in a weld heat-affected zone is controlled by how long the material spends in the
transformation range. A widely used two-dimensional Rosenthal approximation integrates the cooling curve between
800 and 500 degrees Celsius to give

$$
t_{8/5} = \frac{H}{2\pi\lambda}\left(\frac{1}{500 - T_0} - \frac{1}{800 - T_0}\right),
$$

with H in joules per millimetre, lambda the thermal conductivity parameter in joules per millimetre per second per
kelvin and T_0 the preheat temperature in degrees Celsius. Thick plates need a three-dimensional form and thin
plates a different correction, so the relation above is a teaching approximation valid in a bounded regime.

The practical content is that t_8/5 rises with heat input and with preheat. A long cooling time gives softer, more
ductile heat-affected zones but more distortion and a wider zone; a short cooling time gives harder, more
crack-susceptible zones.

### 2. Carbon equivalent

Weldability is largely a question of how much martensite can form in the heat-affected zone. The IIW carbon
equivalent folds the alloying elements into a single number:

$$
CE = C + \frac{Mn}{6} + \frac{Cr + Mo + V}{5} + \frac{Ni + Cu}{15},
$$

with all elements in weight percent. Values below about 0.40 are generally weldable without preheat for moderate
sections, values between 0.40 and 0.50 usually call for preheat and controlled heat input, and values above 0.50
require qualified procedures, hydrogen control and often post-weld heat treatment. The formula is empirical, was
developed for carbon-manganese structural steels and does not transfer unchanged to stainless or duplex grades.

### 3. Dilution and the fusion zone

Dilution is the fraction of the weld metal that came from the base metal rather than from the filler:

$$
D = \frac{A_w}{A_w + A_b},
$$

where A_w is the cross-sectional area of weld metal deposited from the filler and A_b is the area of base metal
melted into the pool. High dilution pulls the weld composition toward the base metal, which matters when a
low-carbon filler is used to weld a high-carbon or highly alloyed base metal. Low dilution gives a weld that
resembles the filler but risks lack of fusion.

### 4. Heat-affected-zone width

The heat-affected zone is the material that did not melt but was changed by the thermal cycle. Its width scales with
the square root of thermal diffusivity times the time spent above the relevant temperature:

$$
w_{\mathrm{HAZ}} \approx \sqrt{4 \alpha t}.
$$

That scaling explains why a high-heat-input pass produces a wide, soft zone and why a fast pass produces a narrow,
hard zone.

## Fully worked example

A synthetic gas-metal-arc weld runs at 24.0 V and 220 A with an efficiency of 0.80 and a travel speed of
5.0 mm/s. The heat input is

$$
H = \frac{0.80 \times 24.0 \times 220}{5.0} = 844.8\ \mathrm{J/mm} = 0.8448\ \mathrm{kJ/mm}.
$$

With a thermal conductivity parameter of 0.04 joules per millimetre per second per kelvin and a 20 degree Celsius
preheat, the cooling time is

$$
t_{8/5} = \frac{844.8}{2\pi \times 0.04}\left(\frac{1}{480} - \frac{1}{780}\right) = 2.693\ \mathrm{s}.
$$

That is a short cooling time, which favours a hard heat-affected zone in a hardenable steel.

Now compute the carbon equivalent of a structural steel with 0.18 wt% C, 1.20 wt% Mn, 0.05 wt% Cr, 0.02 wt% Mo,
0.01 wt% V, 0.10 wt% Ni and 0.10 wt% Cu:

$$
CE = 0.18 + \frac{1.20}{6} + \frac{0.05 + 0.02 + 0.01}{5} + \frac{0.10 + 0.10}{15} = 0.4093.
$$

At 0.4093 the steel sits in the preheat-required band, so a procedure would specify a modest preheat and a
controlled heat input to lengthen t_8/5 and soften the heat-affected zone.

For the same joint, a weld bead cross-section of 12 mm squared on an 80 mm squared base-metal preparation gives a
dilution of

$$
D = \frac{12}{12 + 80} = 0.1304,
$$

which is 13.04 percent, and a heat-affected zone of

$$
w_{\mathrm{HAZ}} = \sqrt{4 \times 4.0 \times 2.7} = 6.573\ \mathrm{mm}
$$

for a thermal diffusivity of 4.0 mm squared per second and 2.7 s above 500 degrees Celsius.

## Residual stress, distortion and cracking

Every weld shrinks as it solidifies and cools, and the surrounding cold metal restrains that contraction. The result
is a tensile residual stress field along the weld line balanced by compression elsewhere. Distortion is the visible
consequence; cracking is the dangerous one. Hydrogen-assisted cold cracking requires three conditions simultaneously:
a susceptible microstructure, diffusible hydrogen and a tensile stress. Removing any one prevents it, which is why
low-hydrogen consumables, preheat and post-weld heat treatment are used together rather than as alternatives.

Solidification cracking occurs in the mushy zone when the remaining liquid film cannot accommodate contraction
strain, and it is controlled by reducing sulphur and phosphorus, by refining the solidification structure and by
avoiding deep, narrow weld profiles. Reheat cracking occurs during post-weld heat treatment in coarse-grained
heat-affected zones of certain low-alloy steels.

## Practice connections and scope

The practice set computes a heat input, a t_8/5 cooling time, a carbon equivalent and a dilution plus heat-affected-zone
audit, and asks for the correct action when a heat-affected zone is both hard and cracked. All values are synthetic
teaching numbers; the reading is unreviewed and formative-only and is not a welding procedure specification.
