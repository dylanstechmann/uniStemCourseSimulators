
# Diffusion: Fick's Laws, Arrhenius Dependence & Carburising Profiles

## Learning aims

Diffusion is the transport of atoms through a lattice, along a grain boundary or over a free surface. It sets the
time scale of almost every thermal process in this course: homogenising a casting, carburising a gear, ageing an
aluminium alloy, growing an oxide scale, and healing a weld. This module derives Fick's first and second laws in
one dimension, connects the diffusion coefficient to temperature through an Arrhenius relation, and solves the
semi-infinite carburising problem with the error function.

The treatment assumes a single diffusing species in a homogeneous matrix with a composition-independent diffusion
coefficient. Real systems have concentration-dependent diffusivity, multicomponent coupling, short-circuit paths and
trapping, and those effects are deferred rather than denied. All diffusion coefficients and activation energies used
here are synthetic teaching values.

## Fick's first law

The flux of atoms across a plane is proportional to the negative concentration gradient. For one dimension,

$$
J = -D \frac{\partial C}{\partial x},
$$

where J has units of moles per square metre per second, D has units of square metres per second and C is a
concentration in moles per cubic metre. The minus sign records that atoms move down the gradient. The diffusion
coefficient is not a constant of nature: it depends strongly on temperature and on which species is moving.

For a finite slab with a linear concentration profile the flux is simply

$$
J = D \frac{C_1 - C_2}{L},
$$

which is the form used whenever a membrane separates two reservoirs.

## Derivation: Fick's second law and the Arrhenius relation

### 1. Conservation with a flux

Consider a thin slice between x and x + dx. The rate of accumulation inside the slice equals the flux in minus the
flux out:

$$
\frac{\partial C}{\partial t} = -\frac{\partial J}{\partial x}.
$$

Substituting Fick's first law with a constant D gives the one-dimensional diffusion equation

$$
\frac{\partial C}{\partial t} = D \frac{\partial^2 C}{\partial x^2}.
$$

The dimensional content of this equation is the useful part: the combination D t has units of area, so a
characteristic diffusion distance scales as the square root of D t. Doubling the time increases the penetration
depth by only about forty percent.

### 2. Temperature dependence

Atomic jumps require a vacancy (for substitutional solutes) or an interstitial site (for small atoms) and enough
thermal energy to overcome the migration barrier. The resulting diffusivity follows an Arrhenius form

$$
D = D_0 \exp\!\left(-\frac{Q}{R T}\right),
$$

with a pre-exponential factor D_0, an activation energy Q in joules per mole and the gas constant R. Because Q
sits in an exponential, a hundred-kelvin change can move D by an order of magnitude. Taking the ratio of
diffusivities at two temperatures removes D_0 entirely:

$$
\frac{D(T_1)}{D(T_2)} = \exp\!\left[-\frac{Q}{R}\left(\frac{1}{T_1} - \frac{1}{T_2}\right)\right].
$$

### 3. The semi-infinite carburising solution

A thick steel part held in a carbon-rich atmosphere behaves as a semi-infinite solid with a fixed surface
concentration C_s and a uniform initial concentration C_0. The solution of Fick's second law is

$$
C(x,t) = C_s - \left(C_s - C_0\right)\operatorname{erf}\!\left(\frac{x}{2\sqrt{D t}}\right),
$$

where the error function runs from zero at the surface argument to one at large depth. The group x divided by two
root D t is the single dimensionless variable that controls the profile, which is why a diffusion treatment can be
specified as a depth requirement at a temperature and time rather than as a full curve.

## Fully worked example

Carbon diffuses in FCC iron with D_0 = 2.3 × 10⁻⁵ square metres per second and Q = 148 kJ/mol. At 1223 K the
diffusion coefficient is

$$
D = 2.3 \times 10^{-5} \exp\!\left(-\frac{148000}{8.3145 \times 1223}\right) = 1.098 \times 10^{-11}\ \mathrm{m^2/s},
$$

so log10 of D is -10.96. Raising the temperature to 1323 K multiplies D by 3.005, which is why
carburising is carried out near 1200 to 1250 K rather than at 1100 K: the same case depth needs a fraction of the
time.

Now carburise a 0.2 wt% C steel at 1223 K in a 1.2 wt% C atmosphere for 10 h with
D = 1 × 10⁻¹¹ square metres per second. At a depth of 2 mm the error-function argument is

$$
\frac{x}{2\sqrt{D t}} = \frac{0.002}{2\sqrt{1 \times 10^{-11} \times 36000}} = 1.667,
$$

and erf of that argument is 0.9816. The carbon content at depth is therefore

$$
C = 1.2 - \left(1.2 - 0.2\right)(0.9816) = 0.2184\ \mathrm{wt\%\ C}.
$$

Finally, consider homogenising a dendritic segregation with a characteristic spacing of 0.5 mm at a
temperature where D = 4 × 10⁻¹³ square metres per second. Using t equals x squared over D gives

$$
t = \frac{(5 \times 10^{-4})^2}{4 \times 10^{-13}} = 625000\ \mathrm{s} = 173.6\ \mathrm{h}.
$$

The sensitivity here is the practical message: a factor-of-two reduction in spacing cuts the required soak time by
four, which is why casting processes that refine the dendrite arm spacing also make downstream homogenisation cheap.

## Short circuits and limits of the model

Real diffusion in a polycrystal has three parallel paths: lattice, grain boundary and free surface. Grain-boundary
diffusivity is typically several orders of magnitude higher than lattice diffusivity but acts over a very small
area fraction, so it dominates at low homologous temperature and fine grain size. Dislocations provide a similar,
weaker short circuit. The practical consequence is that an apparent activation energy measured over a wide
temperature range can bend, and interpreting that bend as a change of mechanism is only valid when the grain size
and dislocation density are controlled.

The model above also assumes no trapping, no concentration dependence of D and no moving boundary. Carburising a
strong carbide former, for example, immobilises carbon as a precipitate and flattens the profile relative to the
error-function prediction. Those effects are deferred to later study.

## Practice connections and scope

The practice set evaluates an Arrhenius diffusivity through its base-ten logarithm, computes a steady-state flux,
solves a carburising profile, sizes a homogenisation soak, and audits a two-temperature diffusion-bonding pair. All
diffusion coefficients and activation energies are synthetic teaching numbers chosen for arithmetic transparency;
the reading is unreviewed and formative-only.
