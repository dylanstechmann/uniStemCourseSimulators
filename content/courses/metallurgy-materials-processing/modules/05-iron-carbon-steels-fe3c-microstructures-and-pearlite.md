
# Iron-Carbon Steels: Fe-Fe3C Microstructures & Pearlite

## Learning aims

The iron-carbon system is the backbone of structural metallurgy. This module reads the Fe-Fe3C portion of the
diagram, distinguishes the stable iron-graphite and metastable iron-cementite systems, computes proeutectoid and
eutectoid phase fractions with the lever rule, and connects the eutectoid spacing to cooling rate and to hardness.

Cementite is a metastable compound. Given long times at high temperature, carbon prefers to precipitate as graphite,
which is why malleable irons and graphitic cast irons exist. The treatment here follows the metastable
iron-cementite diagram because that is the diagram that governs ordinary steel processing. All compositions,
temperatures and spacings used in the worked examples are synthetic teaching values.

## The diagram and its invariant reactions

Three invariant reactions organise the low-carbon part of the diagram. The peritectic at about 1495 degrees Celsius
converts liquid and delta ferrite into austenite. The eutectic at about 1147 degrees Celsius converts liquid into
austenite and cementite, forming ledeburite in cast irons above roughly 2.1 wt% C. The eutectoid at about 727 degrees
Celsius converts austenite of 0.76 wt% C into ferrite and cementite, forming pearlite.

Solubility limits matter as much as the invariant points. Ferrite holds at most 0.022 wt% C at the
eutectoid temperature and far less at room temperature, while austenite can dissolve up to about 2.1 wt% C. That
large difference in solubility is the entire basis of hardening: austenite can be loaded with carbon, and rapid
cooling then traps it in a supersaturated martensite.

## Derivation: phase fractions either side of the eutectoid

### 1. Proeutectoid ferrite in hypoeutectoid steel

For an alloy of composition C_0 below the eutectoid composition, cooling through the austenite-plus-ferrite field
precipitates ferrite whose composition follows the alpha boundary. Applying the lever rule to the eutectoid tie line
immediately above the eutectoid temperature gives

$$
W_{\alpha,\mathrm{pro}} = \frac{C_{\mathrm{eut}} - C_0}{C_{\mathrm{eut}} - C_\alpha},
$$

with C_eut the eutectoid composition and C_alpha the ferrite solubility limit. The remaining austenite, of
composition C_eut, transforms to pearlite, so

$$
W_{\mathrm{pearlite}} = 1 - W_{\alpha,\mathrm{pro}}.
$$

### 2. Total cementite at room temperature

Cementite accounts for all carbon above the ferrite solubility limit, so the total cementite fraction across the full
eutectoid tie line is

$$
W_{\mathrm{Fe_3C}} = \frac{C_0 - C_\alpha}{C_{\mathrm{Fe_3C}} - C_\alpha},
$$

with C_Fe3C equal to 6.70 wt% C for the stoichiometric compound. Note that this is the sum of the proeutectoid
cementite in hypereutectoid steels and the eutectoid cementite inside pearlite.

### 3. Why the eutectoid spacing depends on undercooling

Pearlite grows by the coupled diffusion of carbon along the advancing interface. A finer spacing shortens the
diffusion distance and allows faster growth, but it also creates more interfacial area per unit volume. Balancing
the volume free-energy gain against the interfacial cost gives a spacing that scales inversely with undercooling:

$$
\lambda = \frac{2\gamma T_{\mathrm{eut}}}{\Delta H_v \Delta T}.
$$

Because the diffusion distance sets the growth rate, this relation couples cooling rate, spacing and hardness: a
faster cool produces a finer pearlite, and finer pearlite is harder because the cementite lamellae constrain
dislocation motion over shorter distances.

## Fully worked example

Take a synthetic 0.9 wt% C hypereutectoid steel cooled slowly. The total cementite fraction is

$$
W_{\mathrm{Fe_3C}} = \frac{0.9 - 0.022}{6.70 - 0.022} = 0.1315,
$$

which is 13.15 percent. The rest is ferrite, most of it inside pearlite.

Now take a 0.4 wt% C hypoeutectoid steel. The proeutectoid ferrite fraction is

$$
W_{\alpha,\mathrm{pro}} = \frac{0.76 - 0.4}{0.76 - 0.022} = 0.4878,
$$

so pearlite accounts for 51.22 percent of the microstructure. Because carbon is conserved, the same
alloy contains

$$
W_{\mathrm{Fe_3C}} = \frac{0.4 - 0.022}{6.70 - 0.022} = 0.0566,
$$

which is 5.66 percent cementite, almost all of it inside the pearlite colonies.

Finally, transform a eutectoid steel 50 K below the eutectoid temperature with interfacial energy 0.35
J/m^2, eutectoid temperature 1000 K and transformation enthalpy 6 × 10⁸ J/m^3. The predicted spacing is

$$
\lambda = \frac{2 \times 0.35 \times 1000}{6 \times 10^{8} \times 50} = 2.333 \times 10^{-8}\ \mathrm{m}
= 23.33\ \mathrm{nm}.
$$

A cooling-rate series on the same synthetic steel gives mean hardness of 235.3 HV at 1 degree Celsius per
second, 298.3 HV at 10 degrees Celsius per second and 401 HV at 100 degrees Celsius per second. The
trend follows from the spacing relation above: faster cooling refines the lamellae and, once the cooling rate is
high enough to suppress diffusion altogether, replaces pearlite with bainite and eventually martensite.

## Reading real microstructures

Metallographic interpretation requires more than the lever rule. Proeutectoid ferrite usually appears as grain-boundary
allotriomorphs or as Widmanstatten side plates, and its morphology depends on the austenite grain size and the
cooling rate. Pearlite colonies nucleate at austenite boundaries and grow inward, so the prior-austenite grain size
sets the colony size. Hypereutectoid steels form a proeutectoid cementite network on prior-austenite boundaries,
which is the microstructural origin of their brittleness and the reason they are spheroidised before machining.

Segregation adds a further complication: manganese and chromium partition to the dendrite centre and stabilise
austenite locally, so the measured fraction of pearlite can exceed the equilibrium prediction. The lever rule remains
the correct bookkeeping tool; it simply needs the local composition rather than the ladle analysis.

## Practice connections and scope

The practice set computes proeutectoid ferrite, total cementite and pearlite spacing, reads a hardness-versus-cooling-rate
graph, and audits a pearlite fraction calculation. Every composition, spacing and hardness in this reading is a
synthetic teaching value; the reading is unreviewed and formative-only.
