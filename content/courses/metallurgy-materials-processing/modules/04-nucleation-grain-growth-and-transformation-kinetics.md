
# Nucleation, Grain Growth & Transformation Kinetics

## Learning aims

A phase transformation needs somewhere to start and some way to grow. This module develops classical nucleation
theory for a spherical nucleus, introduces the heterogeneous wetting factor that explains why real melts solidify at
a fraction of the theoretical undercooling, and treats growth and impingement with the Johnson-Mehl-Avrami-Kolmogorov
framework. It closes with normal grain growth and the Hall-Petch relation that links grain size to strength.

The goal is to connect a thermal schedule to a microstructure and then to a property. All interfacial energies,
driving forces and rate constants used here are synthetic teaching values, and the package is an unreviewed,
formative-only resource.

## Nucleation

Solidification begins when a small solid cluster becomes stable. Forming a cluster of radius r changes the free
energy by two competing terms: a volume gain proportional to r cubed and an interfacial penalty proportional to
r squared,

$$
\Delta G(r) = -\frac{4}{3}\pi r^3 \Delta G_v + 4\pi r^2 \gamma .
$$

Differentiating with respect to r and setting the result to zero locates the maximum of this expression, which is
the critical nucleus:

$$
r^{*} = \frac{2\gamma}{\Delta G_v}, \qquad
\Delta G^{*} = \frac{16\pi \gamma^3}{3 \Delta G_v^2}.
$$

Clusters smaller than r-star dissolve because adding an atom raises the free energy; clusters larger than r-star grow
because adding an atom lowers it. Since the driving force grows roughly linearly with undercooling, both r-star and
the barrier fall steeply as the melt is cooled below its equilibrium freezing point, and the nucleation rate
therefore rises extremely fast once a critical undercooling is exceeded.

## Derivation: heterogeneous nucleation and transformation kinetics

### 1. The wetting factor

A nucleus that forms on a mould wall or on an inoculant particle replaces part of its solid-liquid interface with a
lower-energy solid-substrate interface. Geometry gives the volume and interfacial areas of a spherical cap, and the
barrier reduces to the homogeneous value multiplied by a shape factor that depends only on the contact angle theta:

$$
S(\theta) = \frac{(2 + \cos\theta)(1 - \cos\theta)^2}{4}.
$$

A contact angle of 180 degrees means no wetting and S equals one, recovering homogeneous nucleation. At 90 degrees
S equals 0.5, at 30 degrees S is 0.01286, and as theta tends to zero the barrier collapses and nucleation becomes
effectively athermal. This single factor explains why grain refiners work: they are not catalysts in the chemical
sense but low-contact-angle substrates that multiply the number of viable nuclei at a small undercooling.

### 2. Growth, impingement and the JMAK exponent

Once nuclei are present, growth converts the parent phase. If nucleation and growth rates are constant and growing
regions impinge randomly, the transformed fraction follows

$$
X(t) = 1 - \exp\!\left(-k t^{n}\right),
$$

where k collects the nucleation and growth rates and the exponent n records the dimensionality of growth and the
nucleation mode. A value near 3 describes three-dimensional growth from a fixed number of nuclei, a value near 4
describes continuous nucleation with three-dimensional growth, and a value near 1 describes one-dimensional growth
such as a thickening reaction layer. The logarithm of the untransformed fraction is linear in log time with slope n,
which is how the exponent is extracted from dilatometry or calorimetry data.

### 3. Grain growth

After a transformation completes, the microstructure still coarsens because total grain-boundary area, and
therefore interfacial energy, can fall. In the normal-growth regime the mean grain size obeys

$$
d^{2} - d_0^{2} = k t,
$$

so grain size grows as the square root of time. Solute drag and second-phase particles pin boundaries and can stop
growth entirely; that pinning is the practical reason microalloyed steels retain a fine grain size through welding.

### 4. Grain size to strength

Grain boundaries block dislocation motion, and the resulting strengthening follows the Hall-Petch relation

$$
\sigma_y = \sigma_0 + \frac{k_y}{\sqrt{d}},
$$

with d in consistent length units and k_y an empirical slope. The relation fails when grains become so small that
boundary sliding and diffusion-assisted processes take over, typically below a few tens of nanometres, so it must
not be extrapolated without limit.

## Fully worked example

Take a synthetic melt with interfacial energy 0.2 J/m^2 and a driving free energy of 2 × 10⁷ J/m^3 at the
chosen undercooling. The critical radius is

$$
r^{*} = \frac{2 \times 0.2}{2 \times 10^{7}} = 2 \times 10^{-8}\ \mathrm{m} = 20\ \mathrm{nm},
$$

and the homogeneous barrier is

$$
\Delta G^{*} = \frac{16\pi (0.2)^3}{3(2 \times 10^{7})^2} = 3.351 \times 10^{-16}\ \mathrm{J}.
$$

Placing the same nucleus on a substrate with a 30 degree contact angle multiplies the barrier by 0.01286, which is
why heterogeneous nucleation dominates every practical casting.

Now treat isothermal recrystallisation with k = 1 × 10⁻⁶ per second cubed, n = 3 and t = 100 s. The
exponent term is 1, so

$$
X = 1 - \exp(-1) = 0.6321,
$$

meaning 63.21 percent of the volume has transformed. Annealing the same microstructure for 100 s from an
initial grain size of 12 micrometre with k = 1.6 micrometre squared per second gives

$$
d = \sqrt{12^2 + 1.6 \times 100} = 17.44\ \mu\mathrm{m}.
$$

Feeding that grain size into Hall-Petch with sigma_0 = 120 MPa and k_y = 25 MPa micrometre to the power one
half gives

$$
\sigma_y = 120 + \frac{25}{\sqrt{17.44}} = 126\ \mathrm{MPa}.
$$

## Reading the model honestly

Classical nucleation theory is a continuum model with a sharp interface and a bulk free-energy difference applied to
a cluster of a few dozen atoms. It predicts the qualitative behaviour correctly, including the steep dependence of
nucleation rate on undercooling, but it overestimates barriers for small clusters and cannot capture the structural
fluctuations that actually create a nucleus. Volume-based JMAK analysis assumes random nucleation, isotropic growth
and homogeneous impingement, all of which fail in real ingots and welds where nucleation is site-saturated at
boundaries and growth is anisotropic.

## Practice connections and scope

The practice set computes a critical radius, a nucleation barrier, a wetting factor and a transformed fraction, and
audits a grain-growth plus Hall-Petch sequence. Every constant is a synthetic teaching value; this reading is
unreviewed and formative-only, and it does not authorise a heat-treatment specification for a real component.
