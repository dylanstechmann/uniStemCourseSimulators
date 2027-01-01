
# Casting & Solidification: Chvorinov, Risers & Shrinkage

## Learning aims

Casting is the shortest route from liquid metal to a shaped part, and almost every casting defect is a consequence
of how heat left the metal. This module applies Chvorinov's rule to predict solidification time from geometry,
sizes a feeding riser from the modulus ratio, computes the volumetric shrinkage a riser must supply, and interprets
the common defects: shrinkage porosity, gas porosity, hot tearing and macrosegregation.

Every constant here is a synthetic teaching value. Casting practice also involves mould materials, gating design,
pouring temperature and alloy-specific feeding distances that this module deliberately simplifies.

## Heat extraction and the modulus

The time to freeze a casting is controlled by how much heat must be removed and how much surface is available to
remove it. Chvorinov's rule packs both into a single geometric group:

$$
t_s = B\left(\frac{V}{A}\right)^{2},
$$

where B is a mould constant that absorbs the mould material, the metal superheat and the latent heat, V is the
casting volume and A is the area through which heat leaves. The ratio V/A is the casting modulus, with units of
length. Because the modulus is squared, geometry dominates: doubling a section size while keeping shape similar
increases the solidification time fourfold.

The rule is a similarity argument rather than an exact solution. It treats the mould as a semi-infinite medium with
constant properties, ignores convection in the liquid, and assumes that the metal and mould start at uniform
temperatures. Within those assumptions it is accurate enough to rank feeding behaviour, which is how foundries
actually use it.

## Derivation: riser sizing and feeding

### 1. The modulus requirement

A riser must remain liquid longer than the section it feeds, because feeding happens through the still-liquid
channel until the casting itself is rigid. Solidification time scales with modulus squared, so requiring the riser
to freeze later than the casting requires

$$
M_r \geq k\,M_c,
$$

with the safety factor k typically between 1.2 and 1.5 in practice and M_c the modulus of the casting section.

### 2. Riser geometry

For a cylindrical riser with height equal to diameter D, the volume is one quarter pi D cubed and the cooling area
is pi D squared plus the curved side, giving

$$
M_r = \frac{V_r}{A_r} = \frac{D}{6}.
$$

Rearranging gives the working design rule

$$
D = 6 M_r = 6 k M_c .
$$

A taller riser increases modulus more slowly than a wider one, which is why practical risers are usually short and
stubby, and why exothermic sleeves are used to keep the top of the riser hot.

### 3. Volumetric shrinkage

Most metals contract on solidification and again on cooling to room temperature. The solidification contraction
appears as either a shrinkage cavity in the last region to freeze or as dispersed porosity if feeding is
interrupted. For a casting of envelope volume V and volumetric contraction beta, the volume that must be fed is

$$
V_{\mathrm{shrink}} = \beta V .
$$

For steels beta is typically a few percent, which is enough to require risers on nearly every thick section. Grey
cast iron is the exception because graphite precipitation expands the metal and partly compensates the contraction.

### 4. Directional solidification

Feeding requires a path. A casting solidifies directionally when the thermal gradient points continuously toward the
riser, so that each region freezes after the region closer to the riser. Chills placed in thick sections raise the
local cooling rate and steepen the gradient, and they are the standard way to convert an unfeedable geometry into a
feedable one. Feeding distance, the length over which a riser can feed a plate, is an empirical function of section
thickness and alloy, and it is the reason long thin plates can be fed from one riser while compact blocks cannot.

## Fully worked example

A synthetic sand casting has mould constant B = 2.5 minutes per square centimetre, volume 500 cm
cubed and cooling area 350 cm squared. Its modulus is

$$
\frac{V}{A} = \frac{500}{350} = 1.429\ \mathrm{cm},
$$

and its solidification time is

$$
t_s = 2.5 \times (1.429)^{2} = 5.102\ \mathrm{min}.
$$

Suppose the governing section has modulus 1.2 cm and the riser modulus must be 1.2 times that of the casting.
For a cylindrical riser with height equal to diameter,

$$
D = 6 \times 1.2 \times 1.2 = 8.64\ \mathrm{cm} = 86.4\ \mathrm{mm}.
$$

The volumetric contraction for a synthetic grey iron with 3.5 percent contraction and an envelope volume of
1200 cm cubed is

$$
V_{\mathrm{shrink}} = 0.035 \times 1200 = 42\ \mathrm{cm^{3}}.
$$

A riser of the diameter computed above must therefore contain at least that much feedable volume, which is the
check that closes the design loop.

Finally, compare two castings poured in the same mould with B = 2 minutes per square centimetre. A plate of
20 by 20 by 2 cm has volume 800 cm cubed and cooling area 880 cm squared, giving a modulus of
0.9091 cm; a cube of 8 cm edge has volume 512 cm cubed and area 384 cm squared, giving a modulus
of 1.333 cm. Because the modulus enters squared, the cube takes 3.556 minutes against 1.653 minutes
for the plate, so the plate freezes first and the cube needs the riser.

## Defects and their thermal origins

Shrinkage porosity forms in the last region to freeze when no liquid remains to feed it, and it appears as
interdendritic voids with a rough internal surface. Gas porosity forms when dissolved gas is rejected into the last
liquid and the bubble cannot escape; it appears as smooth, rounded internal surfaces and is controlled by degassing
and by avoiding excessive superheat. Hot tearing occurs when a partially solidified section cannot accommodate
contraction strain and a liquid film separates; it concentrates at hot spots and is controlled by mould yielding,
grain refinement and alloy composition. Macrosegregation arises when solute-rich or solute-poor liquid is pushed by
feeding flow or by gravity over long distances, and it cannot be removed by a homogenisation anneal at a practical
scale.

## Practice connections and scope

The practice set computes a Chvorinov solidification time, a riser diameter, a shrinkage volume and a casting
modulus audit, and asks which casting freezes first and why. All mould constants and contraction values are
synthetic teaching numbers; the reading is unreviewed and formative-only and is not a substitute for foundry
process qualification.
