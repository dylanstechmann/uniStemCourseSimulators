
# Work Hardening, Recovery & Recrystallisation

## Learning aims

Plastic deformation stores energy in the crystal as dislocations and point defects. That stored energy makes the
metal stronger and less ductile, and it is also the driving force for the softening that annealing produces. This
module develops the Hollomon flow law, the Taylor relation between dislocation density and strength, the recovery
and recrystallisation sequence, and the annealing kinetics that connect a furnace schedule to a grain size.

Alloy designers use this cycle deliberately: cold rolling to reach a temper, annealing to restore formability,
and partial recrystallisation to obtain a grain size that satisfies both strength and toughness. All constants and
strains in this module are synthetic teaching values.

## Strain hardening

Cold work multiplies dislocations. Because dislocations repel each other at short range and because their elastic
strain fields overlap, the resolved shear stress needed to move one through the forest rises with the square root of
the dislocation density:

$$
\tau = \tau_0 + \alpha G b \sqrt{\rho},
$$

with alpha a dimensionless interaction constant of order 0.3 for most metals, G the shear modulus, b the Burgers
vector magnitude and rho the dislocation density. A density increase from 1 × 10¹² to 1 × 10¹⁴ per square
metre raises the Taylor term by a factor of two, which is the microscopic origin of the macroscopic strain-hardening
curve.

## Derivation: the Hollomon law and the annealing sequence

### 1. From the flow curve to an engineering description

Over the uniform elongation regime, the true stress-true strain curve of many metals is well described by a simple
power law,

$$
\sigma = K \varepsilon^{n},
$$

where K is the strength coefficient and n the strain-hardening exponent. Differentiating and applying the
Considere instability condition, which states that necking begins when the rate of strain hardening equals the true
stress, gives the useful result that the true strain at necking equals n. The exponent therefore has a direct
physical meaning: it is the uniform elongation, and it explains why a high-strength cold-worked sheet has almost no
remaining forming capacity.

Because engineering stress uses the original area while true stress uses the instantaneous area, converting between
them is part of reading a test record:

$$
\varepsilon_{\mathrm{true}} = \ln\left(1 + e\right), \qquad
\sigma_{\mathrm{true}} = s\left(1 + e\right).
$$

### 2. Recovery

Annealing below the recrystallisation temperature produces recovery. Dislocations of opposite sign annihilate, and
the remainder rearrange into low-energy cell walls. Point defects disappear, and the residual stress falls sharply,
but the grain structure is unchanged. Recovery is why a stress-relief anneal can restore dimensional stability
without changing hardness much.

### 3. Recrystallisation

Above a critical temperature, new dislocation-free grains nucleate, usually at grain boundaries and deformation
bands, and grow by consuming the deformed matrix. The driving force is the stored dislocation energy, so the process
requires a critical degree of prior deformation; below roughly ten percent cold work, the stored energy is too
small to nucleate new grains and only recovery occurs.

The recrystallised fraction follows the familiar impingement-limited form

$$
X = 1 - \exp\!\left(-k t^{n}\right),
$$

and the time to a given fraction obeys an Arrhenius temperature dependence,

$$
t = A \exp\!\left(\frac{Q}{R T}\right).
$$

Because Q is large, recrystallisation is extremely temperature sensitive: a 50 K rise can halve the anneal time.

### 4. Grain growth after recrystallisation

Once the deformed matrix is consumed, the new grains continue to coarsen according to the parabolic growth law
introduced earlier. The final grain size therefore depends on both the annealing time and the initial
recrystallised size, which in turn depends on the amount of cold work and the annealing temperature. That chain is
what a thermomechanical schedule actually controls.

## Fully worked example

Take a synthetic cold-rolled steel with K = 620 MPa and n = 0.22. At a true strain of 0.2 the true
flow stress is

$$
\sigma = 620 \times (0.2)^{0.22} = 435.1\ \mathrm{MPa}.
$$

Pressing the same idea to the dislocation scale, a deformed copper specimen with tau_0 = 40 MPa, alpha =
0.3, G = 80 GPa, b = 0.25 nm and a forest density of 2 × 10¹⁴ per square metre
gives a Taylor increment of 84.85 MPa, because

$$
\alpha G b \sqrt{\rho} = 0.3 \times 80\ \mathrm{GPa} \times 0.25\
\mathrm{nm} \times 1.414 \times 10^{7}\ \mathrm{m^{-1}} = 84.85\ \mathrm{MPa},
$$

so the resolved shear stress is

$$
\tau = 40 + 84.85 = 124.9\ \mathrm{MPa}.
$$

The Taylor term dominates, which is why cold work, not the intrinsic lattice resistance, sets the strength of a
heavily deformed metal.

Now anneal the same material. Recrystallisation follows an Arrhenius time constant with A = 2 × 10⁻⁹ h and
Q = 180 kJ/mol at 650 degrees Celsius. The exponential factor is

$$
\exp\!\left(\frac{180000}{8.3145 \times 923}\right) = 1.536 \times 10^{10},
$$

so the time for a half-recrystallised fraction is

$$
t = 2 \times 10^{-9} \times 1.536 \times 10^{10} = 30.72\ \mathrm{h}.
$$ Hold that temperature for 300 s with k = 1 × 10⁻⁸ per second cubed and n = 3
to find

$$
X = 1 - \exp\!\left(-1 \times 10^{-8} \times 300^{3}\right) = 0.2366,
$$

and then let the new grains grow for 600 s from 8.0 micrometre with K = 0.9 micrometre squared per second:

$$
d = \sqrt{8.0^{2} + 0.9 \times 600} = 24.58\ \mu\mathrm{m}.
$$

## Practical implications

Three practical rules follow. First, a stress-relief anneal that stays below the recrystallisation temperature
removes residual stress without changing grain size or hardness, which is why it is used between machining steps.
Second, partial recrystallisation is unstable: a structure with some soft grains and some hard grains deforms
inhomogeneously, so production schedules aim either well below or well above the recrystallisation range. Third,
solute drag and second-phase pinning can stop recrystallisation and grain growth entirely, which is the mechanism
that keeps microalloyed steel plate fine-grained through a weld thermal cycle.

## Practice connections and scope

The practice set computes a Hollomon flow stress, a Taylor hardening stress, a recrystallisation time and an
annealing audit, and asks for the log-log interpretation of the flow curve. All strains, constants and times are
synthetic teaching values; the reading is unreviewed and formative-only.
