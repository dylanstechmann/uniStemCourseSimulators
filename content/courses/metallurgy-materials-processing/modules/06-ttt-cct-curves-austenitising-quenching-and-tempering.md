
# TTT/CCT Curves, Austenitising, Quenching & Tempering

## Learning aims

Heat treatment is the deliberate control of cooling and reheating to select a microstructure. This module reads
isothermal transformation (TTT) and continuous cooling transformation (CCT) diagrams, computes cooling rates from a
lumped-capacitance model, estimates the martensite start temperature and the martensite fraction obtained at a given
quench temperature, and quantifies the tempering response through the Hollomon-Jaffe parameter.

The engineering problem is always the same: austenitise to dissolve carbon, cool fast enough to avoid the diffusional
transformations you do not want, then reheat just enough to trade hardness for toughness. All constants in this
module are synthetic teaching values, and none of the schedules is an approved procedure for a real part.

## Reading TTT and CCT diagrams

A TTT diagram plots the time required for a diffusional transformation to start and finish at each isothermal hold
temperature. Two C-shaped curves usually appear. The upper curve describes ferrite and pearlite formation between
the eutectoid temperature and roughly 550 degrees Celsius. The lower curve describes bainite formation between about
550 and the martensite start temperature. Between the curves lies a bay in which transformation is slow because
nucleation is difficult and diffusion is sluggish.

A CCT diagram is the diagram a heat treater actually uses, because real parts cool continuously rather than
isothermally. Continuous cooling shifts every start curve to longer times and lower temperatures, so a cooling path
that would have produced pearlite under isothermal holding can miss the transformation entirely and produce
martensite. Hardening therefore means choosing a cooling rate that passes to the right of the pearlite nose and
reaches the martensite start temperature before any diffusional product forms.

Below the martensite start temperature, austenite transforms without diffusion. The fraction transformed depends only
on how far the temperature has fallen below M_s, which is the content of the Koistinen-Marburger relation.

## Derivation: cooling rate, martensite and the tempering parameter

### 1. Newton cooling and the instantaneous rate

A small part with high thermal conductivity and modest Biot number cools almost uniformly. Its temperature follows

$$
T(t) = T_\infty + \left(T_0 - T_\infty\right)\exp\!\left(-\frac{t}{\tau}\right),
$$

with time constant tau proportional to heat capacity times volume divided by heat-transfer coefficient times area.
Differentiating gives the instantaneous cooling rate

$$
\left|\frac{dT}{dt}\right| = \frac{T(t) - T_\infty}{\tau},
$$

so the rate at any temperature is the current excess temperature divided by the time constant. This is why the
cooling rate in the pearlite-nose region, not the rate at the start of the quench, decides the microstructure: the
same part cools slowly at high temperature and quickly once it is close to the bath temperature.

### 2. Martensite start temperature and martensite fraction

The empirical relation

$$
M_s = 539 - 423\,C - 30.4\,Mn - 17.7\,Ni - 12.1\,Cr - 7.5\,Mo
$$

takes alloying elements in weight percent and returns degrees Celsius. Every austenite stabiliser lowers M_s, which
is why highly alloyed steels retain austenite even after a severe quench. The fraction of austenite that has
transformed to martensite at temperature T below M_s follows

$$
f = 1 - \exp\!\left[-0.011\left(M_s - T\right)\right].
$$

Reaching 99 percent transformation therefore requires cooling roughly 420 K below M_s, which is impossible for many
alloy steels; retained austenite is a consequence of thermodynamics rather than a process mistake.

### 3. The Hollomon-Jaffe tempering parameter

Tempering is a thermally activated diffusion process, so time and temperature trade off. Hollomon and Jaffe
captured that trade-off in a single parameter,

$$
P = T\left(20 + \log_{10} t\right),
$$

with T in kelvin and t in hours. Two treatments with the same P produce approximately the same hardness, so a short
high-temperature temper can replace a long low-temperature temper within limits. The parameter is empirical and
breaks down when the tempering temperature approaches the austenitising range or when secondary hardening from alloy
carbides intervenes.

## Fully worked example

A synthetic part quenches into a 25 degree Celsius bath with time constant 45 s. At 700 degrees Celsius the
instantaneous cooling rate is

$$
\left|\frac{dT}{dt}\right| = \frac{700 - 25}{45} = 15\ \mathrm{K/s},
$$

which is far above the critical rate of 300 K/s computed below, so the part misses the pearlite nose.

The steel contains 0.40 wt% C, 0.80 wt% Mn and 0.20 wt% Cr, so

$$
M_s = 539 - 423(0.40) - 30.4(0.80) - 12.1(0.20) = 343.1\ ^{\circ}\mathrm{C}.
$$

Quenching to 25 degrees Celsius gives a martensite fraction of

$$
f = 1 - \exp\!\left[-0.011\left(343.1 - 25\right)\right] = 0.9698,
$$

that is 96.98 percent martensite with 3.022 percent retained austenite.

The CCT nose sits at 550 degrees Celsius and is reached 1.0 s after leaving an 850 degrees Celsius austenitising
temperature, so the critical cooling rate is

$$
\left|\frac{dT}{dt}\right|_{\mathrm{crit}} = \frac{850 - 550}{1.0} = 300\ \mathrm{K/s}.
$$

Sub-zero cooling or a double temper is then used to reduce the retained austenite. For the temper, a 2.0 h hold at
600 degrees Celsius gives

$$
P = (600 + 273.15)\left(20 + \log_{10} 2.0\right) = 17726.
$$

A hold at 550 degrees Celsius for the same two hours would give a parameter near 16711, which corresponds to a
harder, less tough temper. Reading the parameter as a hardness prescription requires a calibration curve for the
specific steel; the linear synthetic response used in the practice set, HV = 1250 - 0.05 P, is a teaching stand-in
and not a design correlation.

## Austenitising, annealing and normalising

Full annealing austenitises the steel and then cools it slowly in the furnace, producing coarse pearlite and a soft,
machinable structure with minimal residual stress. Normalising austenitises and cools in still air, producing a finer
pearlite and higher strength than annealing. Stress-relief annealing stays below the transformation range and only
relaxes residual stress. Spheroidising holds just below the eutectoid temperature long enough for cementite to
agglomerate into spheres, which is the softest and most formable condition and the preferred feedstock for cold
forming and machining.

Austenitising temperature is a compromise. Too low and undissolved carbides remain, so the matrix never reaches its
full carbon content and hardenability suffers. Too high and the prior-austenite grain coarsens, which lowers
toughness and increases quench distortion. The practical window for plain carbon steels is roughly 30 to 50 K above
the upper critical temperature.

## Practice connections and scope

The practice set computes an instantaneous cooling rate, an M_s temperature, a martensite fraction, a Hollomon-Jaffe
parameter and a CCT audit, and asks you to complete a four-criterion heat-treatment schedule review. All values are
synthetic teaching numbers; the reading is unreviewed and formative-only and does not constitute a qualified heat
treatment specification.
