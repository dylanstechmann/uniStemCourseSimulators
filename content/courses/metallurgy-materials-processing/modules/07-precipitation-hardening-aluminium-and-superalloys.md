
# Precipitation Hardening: Aluminium Alloys & Nickel Superalloys

## Learning aims

Precipitation hardening strengthens a metal by dispersing fine second-phase particles that obstruct dislocation
motion. This module develops the sequence from a supersaturated solid solution through coherent zones to incoherent
equilibrium precipitates, derives the Orowan bypass stress and the Lifshitz-Slyozov-Wagner coarsening law, and
applies both to age-hardenable aluminium alloys and to gamma-prime strengthened nickel superalloys.

The central engineering tension is that strength peaks at an intermediate ageing condition. Under-ageing leaves too
little precipitate to impede dislocations; over-ageing coarsens what is present until dislocations bypass it easily.
All kinetic constants and precipitate sizes used here are synthetic teaching values.

## The precipitation sequence

Age hardening requires three steps. Solution treatment dissolves the alloying elements at high temperature to form a
single-phase solid solution. Quenching suppresses the diffusional decomposition of that solution, leaving a
supersaturated matrix. Ageing at an intermediate temperature then precipitates the strengthening phase in a
controlled size and distribution.

In the classic Al-Cu system the sequence runs from solute-rich Guinier-Preston zones, to the coherent tetragonal
theta-double-prime phase, to the semi-coherent theta-prime phase, and finally to the incoherent equilibrium theta
phase. Peak hardness occurs near the theta-double-prime stage, where particles are coherent enough to be cut by
dislocations but present in sufficient density to resist that cutting.

Nickel superalloys follow the same logic with an ordered gamma-prime phase based on the compound Ni3Al. Because
gamma-prime is ordered, a dislocation that shears through it creates an antiphase boundary, which costs energy and
therefore raises the stress required to cut the particle. That mechanism, plus the excellent coarsening resistance
of gamma-prime, is why these alloys retain strength near 1000 degrees Celsius.

## Derivation: cutting, bypass and coarsening

### 1. Two competing resistance mechanisms

A dislocation meeting a precipitate either cuts through it or bypasses it, leaving a loop behind. Cutting is easier
when particles are small and coherent, and the resistance rises roughly with particle size. Bypass follows the Orowan
relation, in which the resistance falls as the spacing between particles increases:

$$
\Delta\tau_{\mathrm{Orowan}} = \frac{0.13\,G\,b}{L},
$$

with G the matrix shear modulus, b the Burgers vector magnitude and L the mean planar particle spacing. Because the
spacing grows as the particle radius divided by the square root of the volume fraction,

$$
L \approx r\sqrt{\frac{2\pi}{3f}},
$$

coarsening at constant volume fraction directly weakens the alloy.

### 2. Diffusion-controlled coarsening

Small particles dissolve and large ones grow because the solute concentration in equilibrium with a curved
interface is higher for small radii. The Lifshitz-Slyozov-Wagner analysis integrates that flux and gives

$$
r^{3}(t) = r_0^{3} + K t,
$$

where K depends on interfacial energy, solute diffusivity and solute concentration. The cubic law is the reason
superalloy design invests so heavily in low interfacial energy and slow diffusing refractory elements: both shrink
K and therefore shift the onset of over-ageing to longer times.

### 3. Precipitation kinetics

The fraction transformed as precipitates nucleate and grow follows the same impingement-limited form used for any
diffusional transformation:

$$
X(t) = 1 - \exp\!\left[-\left(\frac{t}{\tau}\right)^{n}\right],
$$

with a characteristic time tau that falls steeply with temperature. Combining the fraction curve with the
coarsening law captures the whole ageing response: fraction rises quickly, hardness peaks when the spacing is
optimal, and prolonged ageing then coarsens the particles and softens the alloy.

## Fully worked example

A synthetic aged aluminium alloy has a matrix shear modulus of 75 GPa, a Burgers vector of 0.255 nm and a mean
planar precipitate spacing of 40 nm. The Orowan bypass stress is

$$
\Delta\tau = \frac{0.13 \times 75 \times 1000 \times 0.255}{40} = 62.16\ \mathrm{MPa}.
$$

Now place spherical precipitates of radius 8 nm at a volume fraction of 0.1. The spacing estimate is

$$
L = 8\sqrt{\frac{2\pi}{3 \times 0.1}} = 36.61\ \mathrm{nm},
$$

so an alloy with a smaller volume fraction, even at the same radius, offers less resistance.

A synthetic nickel superalloy ages at high temperature with an initial gamma-prime radius of 5 nm and a
coarsening constant of 2 cubic nanometres per hour. After 100 h the mean radius is

$$
r = \left(5^{3} + 2 \times 100\right)^{1/3} = 6.875\ \mathrm{nm}.
$$

Inserting that radius into the spacing estimate would show the bypass stress falling even though no precipitate has
dissolved, which is precisely over-ageing.

Finally, an isothermal ageing treatment with tau = 10 h and n = 1.5 reaches a precipitated fraction at
t = 4.0 h of

$$
X = 1 - \exp\!\left[-\left(\frac{4.0}{10}\right)^{1.5}\right] = 0.2235,
$$

which is 22.35 percent. The alloy is well on its way to peak strength at 4 h, but the coarsening law shows
why a plant that leaves the alloy in the furnace overnight will deliver a softer part than the specification
expects.

## Processing consequences

Quench rate after solution treatment matters as much as the ageing schedule. A slow quench allows coarse
precipitates to form on grain boundaries and in the matrix, and those particles both consume solute and provide
nucleation sites for further coarse precipitation during ageing. That is the mechanism behind the quench sensitivity
of thick aluminium plate.

For superalloys, the same reasoning drives the multi-step ageing treatments used in practice: a first hold near
850 degrees Celsius precipitates fine gamma-prime in the matrix, and a second hold near 760 degrees Celsius grows a
coarser distribution at grain boundaries to improve creep resistance. Both steps are still, in essence, trading
fraction against spacing.

## Practice connections and scope

The practice set computes an Orowan bypass stress, a coarsened radius, a particle spacing and an ageing audit, and
asks you to sequence the precipitation reactions correctly. The precipitates, spacings, kinetic constants and alloy
compositions used here are synthetic teaching values; the reading is unreviewed and formative-only and makes no
claim about any commercial alloy specification.
