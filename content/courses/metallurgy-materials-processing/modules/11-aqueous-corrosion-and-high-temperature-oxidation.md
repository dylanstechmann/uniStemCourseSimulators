
# Aqueous Corrosion & High-Temperature Oxidation

## Learning aims

Corrosion is an electrochemical process, and oxidation is its solid-state cousin. This module applies Faraday's law
to convert current into metal loss, computes uniform penetration rates from a corrosion current density, applies the
Pilling-Bedworth ratio as a first test of scale protectiveness, and derives the parabolic rate law that governs the
growth of a protective oxide.

The engineering question is never whether a metal corrodes, only how fast and where. Uniform attack is easy to
design around because it is predictable; localised attack is dangerous because it concentrates on a small area and
penetrates far faster than the average rate suggests. All potentials, rate constants and densities in this module are
synthetic teaching values.

## The electrochemical cell

Four ingredients are required for aqueous corrosion: an anode where metal dissolves, a cathode where a reduction
reaction consumes electrons, an electrolyte that carries ions between them, and an electrical path through the metal.
Removing any one ingredient stops the process, which is why coating, cathodic protection and inhibition all work.

At the anode the metal is oxidised:

$$
\mathrm{Fe} \rightarrow \mathrm{Fe}^{2+} + 2e^{-}.
$$

At the cathode, in an aerated neutral electrolyte, dissolved oxygen is reduced:

$$
\mathrm{O}_2 + 2\mathrm{H}_2\mathrm{O} + 4e^{-} \rightarrow 4\mathrm{OH}^{-}.
$$

The electrode potential of a half reaction shifts with concentration according to the Nernst equation,

$$
E = E^{0} - \frac{0.05916}{n}\log_{10} Q ,
$$

at 298 K, with n the number of electrons transferred and Q the reaction quotient. The Nernst equation is what makes a
concentration cell possible: identical metal in two electrolytes of different composition develops a potential
difference and therefore a corrosion current.

## Derivation: Faraday's law and the parabolic rate law

### 1. Current into mass loss

Charge passed is current times time, and each mole of electrons carries the Faraday constant. For a metal of molar
mass M dissolving with n electrons per atom, the mass lost is

$$
m = \frac{I t M}{n F}.
$$

Dividing by density and area converts mass loss into a penetration depth, and dividing by exposure time gives the
penetration rate. Because the corrosion current density i is the quantity an electrochemical measurement actually
yields, the practical form is

$$
\frac{dx}{dt} = \frac{i M}{n F \rho}.
$$

For a one-year exposure this is the standard route from a measured current density to a millimetre-per-year rate.
The same equation run in reverse is how a corrosion rate is converted into an equivalent current density for
polarisation measurements.

### 2. The Pilling-Bedworth ratio

An oxide scale protects only if it covers the metal coherently. The Pilling-Bedworth ratio compares the volume of
oxide formed to the volume of metal consumed:

$$
\mathrm{PBR} = \frac{V_{\mathrm{oxide}}}{V_{\mathrm{metal}}}
= \frac{M_{\mathrm{ox}}\,\rho_{\mathrm{metal}}}{n\,M_{\mathrm{metal}}\,\rho_{\mathrm{ox}}}.
$$

A ratio below about one means the oxide occupies less volume than the metal it replaced, so the scale is porous and
non-protective. A ratio above roughly two means the oxide is so bulky that it spalls off under compressive stress.
Aluminium and chromium sit comfortably in the protective window and form the thin, adherent films that make those
metals corrosion resistant.

### 3. Parabolic oxidation

Once a coherent scale forms, further oxidation requires transport of ions or electrons through it. If the scale
thickness is x and the flux is inversely proportional to x, integration gives

$$
x^{2} = k_p t ,
$$

with k_p the parabolic rate constant. Thickening therefore slows with time, and the mass gain per unit area also
follows a square-root law. Deviations from parabolic behaviour are diagnostic: linear kinetics mean the scale is
cracking or volatile, logarithmic kinetics mean the scale is extremely thin and self-limiting, and breakaway
oxidation means the scale has failed and the rate has accelerated.

## Fully worked example

A synthetic galvanic couple drives 0.50 A through a steel specimen for 30 days. With molar mass 55.85 g/mol and two
electrons per atom, the mass dissolved is

$$
m = \frac{0.50 \times 2.592\times 10^{6} \times 55.85}{2 \times 96485.3} = 375.1\ \mathrm{g}.
$$

That is a large amount of metal for a laboratory specimen, which is why real corrosion currents are measured in
microamperes and why a 0.5 A galvanic current is a serious stray-current problem rather than a laboratory curiosity.

Now take a coupon corroding uniformly at 0.10 A per square metre. The penetration in one year is

$$
x = \frac{0.10 \times 55.85}{2 \times 96485.3 \times 7.87}\ \mathrm{m/s} \times 3.15576\times 10^{7}\ \mathrm{s}
= 0.1161\ \mathrm{mm}.
$$

For wustite on iron, with molar mass 71.85 g/mol and density 5.70 g/cm cubed against iron at 55.85 g/mol and
7.87 g/cm cubed, the Pilling-Bedworth ratio is

$$
\mathrm{PBR} = \frac{71.85 \times 7.87}{1 \times 55.85 \times 5.70} = 1.776,
$$

close to two, so the scale is marginal: protective while thin and prone to spalling when thick or when thermally
cycled.

Finally, a synthetic oxidation test at 900 degrees Celsius with k_p = 0.45 micrometre squared per hour gives a
scale thickness after 100 h of

$$
x = \sqrt{0.45 \times 100} = 6.708\ \mu\mathrm{m},
$$

and the measured mass gains of 1, 2.187 and 4.91 milligrams per square centimetre at 2, 10 and 50 h show the
expected square-root trend.

## Localised attack and protection

Pitting begins when the passive film breaks down locally, usually at an inclusion or a scratch, and repassivation is
prevented. Chloride is the classic offender because it both raises the local current density and interferes with
repassivation. Crevice corrosion follows the same logic in a geometry that restricts oxygen access: the crevice
depletes in oxygen, becomes the anode, and acidifies as metal ions hydrolyse. Galvanic corrosion concentrates at the
junction of two dissimilar metals in contact, with the less noble metal acting as the anode; the severity depends on
the potential difference and on the cathode-to-anode area ratio, which is why a small anode coupled to a large
cathode is the worst possible geometry.

Cathodic protection works by supplying electrons so that the structure becomes the cathode of the cell. It is
implemented either with a sacrificial anode, such as zinc or aluminium, or with an impressed-current system. Both
approaches are electrochemical versions of the same idea: shift the potential below the equilibrium potential for
metal dissolution.

## Practice connections and scope

The practice set computes a Faraday mass loss, a uniform penetration rate, a Pilling-Bedworth ratio and a
corrosion-plus-oxidation audit, and reads an oxidation mass-gain graph. All potentials, densities and rate constants
are synthetic teaching values; the reading is unreviewed and formative-only and is not a corrosion assessment for a
specific service environment.
