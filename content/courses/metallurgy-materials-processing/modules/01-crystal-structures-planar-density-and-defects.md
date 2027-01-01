
# Crystal Structures, Planar Density & Point and Line Defects

## Learning aims

Every property a metallurgist manipulates starts with the arrangement of atoms. A turbine blade, a welded
pressure vessel and a drawn copper wire all obey the same geometric rules: atoms sit on a periodic lattice, the
lattice contains mistakes, and the mistakes move. This module establishes the crystallographic accounting that the
rest of the course depends on. You will compute theoretical density from the unit cell, convert between planar and
linear atomic densities, apply the Schmid law to resolve an applied stress onto a slip system, and describe the
point, line and planar defects that control both diffusion and yielding.

The treatment is deliberately quantitative but strictly instructional. All lattice parameters, moduli and defect
densities used here are synthetic teaching values chosen to keep the arithmetic transparent; no value is a
certified materials datasheet entry. The package is an unreviewed, formative-only educational resource, and nothing
in this reading authorises a structural calculation for a real component.

## The three common metallic lattices

Body-centred cubic (BCC), face-centred cubic (FCC) and hexagonal close-packed (HCP) structures account for the
crystal structures of most engineering metals. Their atomic packing factors, the fraction of the cell volume
occupied by hard spheres, are 0.6802 for BCC, 0.7405 for FCC and 0.7405 for ideal HCP. Copper,
aluminium, nickel and austenite are FCC; alpha iron, chromium, molybdenum and tungsten are BCC; magnesium, zinc,
titanium and cobalt at low temperature are HCP.

The packing factor alone does not decide ductility. FCC metals offer twelve slip systems of the type one half
of a family of close-packed directions on the four close-packed planes, and at least five of them are independent,
which satisfies the von Mises requirement for arbitrary plastic shape change in a polycrystal. HCP metals have
fewer easily activated independent systems at room temperature, so they deform by twinning as well as slip and
usually show far less uniform elongation. BCC metals sit between the two extremes: many slip systems, but a strong
temperature dependence of the Peierls stress, which is why ordinary carbon steel becomes brittle at low temperature.

## Derivation: cell mass, planar density and the Schmid law

### 1. Theoretical density from the unit cell

A unit cell of volume V_c contains n atoms of atomic mass A. Because one mole of atoms has mass A grams and
contains Avogadro's number N_A of atoms, the cell mass is n A / N_A and the density follows directly:

$$
\rho = \frac{n A}{V_c N_A}.
$$

For a cubic cell with lattice parameter a the volume is a cubed, and the only subtlety is that a must be
converted to centimetres if the density is wanted in grams per cubic centimetre.

$$
\rho_{\mathrm{FCC}} = \frac{4 A}{a^3 N_A}.
$$

### 2. Planar and linear density

Planar density counts atoms per unit area on a crystallographic plane. For the (100) plane of an FCC crystal the
primitive in-plane cell has area a squared and contains two atoms, four quarter corner atoms plus one face-centred
atom shared between two adjacent cells:

$$
\mathrm{PD}_{(100)} = \frac{2}{a^2}.
$$

Linear density follows the same logic along a direction. The close-packed direction of an FCC crystal is the face
diagonal, and the repeat distance along it is a times the square root of two, so a perfect dislocation in an FCC
metal has Burgers vector magnitude

$$
b = \frac{a}{\sqrt{2}} = \frac{a}{2}\sqrt{2}.
$$

### 3. Resolving stress onto a slip system

A uniaxial stress sigma resolved onto a slip plane with normal at angle phi to the load axis and a slip direction
at angle lambda gives a resolved shear stress

$$
\tau_{\mathrm{RSS}} = \sigma \cos\phi \cos\lambda .
$$

The product of cosines is the Schmid factor. It peaks at 0.5 when both angles are 45 degrees and falls to zero when
either the plane is perpendicular to the load or the slip direction is perpendicular to it. Yielding of a single
crystal begins when the most favourably oriented system reaches its critical resolved shear stress, so the measured
yield stress of a single crystal is the critical resolved shear stress divided by the largest Schmid factor.

### 4. Equilibrium vacancies

Point defects are thermodynamically required. Creating a vacancy costs an enthalpy Q_v but raises the configurational
entropy, so the equilibrium site fraction is

$$
\frac{n_v}{N} = \exp\!\left(-\frac{Q_v}{R T}\right).
$$

Because the exponential is steep, a change of a few hundred kelvin can change the vacancy concentration by orders
of magnitude, which is one reason diffusional processes accelerate so sharply with temperature.

## Fully worked example

Consider synthetic FCC copper with a = 0.3615 nm, A = 63.55 g/mol and four atoms per cell. Converting the lattice
parameter gives 3.615 × 10⁻⁸ cm, so the cell volume is 4.724 × 10⁻²³ cubic centimetres and

$$
\rho = \frac{4 \times 63.55}{4.724 \times 10^{-23} \times 6.02214076\times10^{23}} = 8.935\ \mathrm{g/cm^3}.
$$

The (100) planar density of the same crystal is 2 divided by a squared:

$$
\mathrm{PD}_{(100)} = \frac{2}{(0.3615)^2} = 15.3\ \mathrm{atoms/nm^2}.
$$

The Burgers vector magnitude is a divided by the square root of two, which is 0.2556 nm. Now load a synthetic BCC
micro-pillar to 150 MPa with the most favourably oriented slip system at phi = 55 degrees and
lambda = 35 degrees. The Schmid factor is the product of the two cosines, 0.4698, and the resolved shear
stress is

$$
\tau_{\mathrm{RSS}} = 150 \times 0.4698 = 70.48\ \mathrm{MPa}.
$$

Finally, take a solid solution of copper in nickel with radii 0.1278 nm and 0.1246 nm. The radius misfit is
2.568 percent, comfortably inside the fifteen percent Hume-Rothery guideline, which together with identical
crystal structures and similar electronegativity explains complete solid solubility. At 1200 K with an activation
enthalpy of 1.05 eV per vacancy, the equilibrium vacancy site fraction is

$$
\frac{n_v}{N} = \exp\!\left(-\frac{1.05 \times 96485.3}{8.3145 \times 1200}\right) = 3.892 \times 10^{-5},
$$

which is 38.92 vacancies per million sites. That is small in absolute terms but large enough that every
diffusion jump in the next module has a vacancy to exchange with.

## Defects and why they matter

Point defects include vacancies, self-interstitials and substitutional or interstitial solutes. Line defects are
dislocations: edge dislocations carry an extra half-plane, screw dislocations carry a shear displacement that winds
helically around the line, and the local strain field of either interacts with solutes and with other dislocations.
Planar defects include stacking faults, twin boundaries and grain boundaries. Volumetric defects include pores,
inclusions and cracks.

Defect density is the quantitative link between processing and properties. An annealed metal might contain
1 × 10¹⁰ per square metre of dislocation line, a cold-worked metal two or three orders of magnitude more, and
a heavily deformed surface layer more again, because plastic strain multiplies dislocations rather than consuming
them. Grain boundaries strengthen a metal at low temperature through the Hall-Petch relation developed in a later
module, and they also provide fast diffusion paths, which is why grain-boundary diffusion dominates at low
homologous temperature.

## Practice connections and scope

The practice set for this module computes density, planar density, dislocation density, a Schmid-resolved shear
stress and a point-defect audit, and asks you to identify which defect dimensionality controls which behaviour. The
retrieval cards isolate the definitions you should be able to reproduce from memory. Every number is a synthetic
teaching value; this reading is not a substitute for a certified crystallographic database, and it makes no claim
about any specific commercial alloy.
