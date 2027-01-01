
# Materials Selection & Mechanical Testing

## Learning aims

Selection is the process of translating a functional requirement into a material index that can be compared across
material classes. Testing is the process of verifying that a delivered material meets the numbers the index assumed.
This module builds both: hardness-to-strength conversions, tensile quantities, specific strength and stiffness
indices, resilience, and the safety-factor logic that connects a measured property to a design allow.

All properties used here are synthetic teaching values. Hardness conversions in particular are empirical and
scale-dependent, and they should never be treated as exact identities.

## Tensile quantities

An engineering stress-strain curve reports stress on the original cross-section and strain on the original gauge
length. The engineering ultimate tensile strength is the maximum force divided by the original area:

$$
\sigma_{uts} = \frac{F_{max}}{A_0}.
$$

The percent elongation at fracture is the change in gauge length divided by the original length:

$$
\mathrm{EL} = 100\,\frac{L_f - L_0}{L_0}.
$$

The reduction of area is the equivalent ductility measure on the cross-section, and it is generally the more
sensitive indicator of necking behaviour. Converting to true stress and true strain uses the instantaneous area and
length, which is why true stress continues to rise after the engineering curve turns over.

Modulus of resilience is the elastic energy stored per unit volume at yield:

$$
U_r = \frac{\sigma_y^{2}}{2E},
$$

and it measures the material's ability to absorb energy without permanent deformation. Toughness, by contrast,
integrates the whole stress-strain curve to fracture and therefore rewards ductility rather than strength alone.

## Derivation: hardness conversion and material indices

### 1. Hardness as a strength proxy

Hardness is a cheap, local, essentially non-destructive measurement, so it is used as a strength proxy on finished
parts. The empirical relation for steels,

$$
\sigma_{uts} \approx 3.45\,\mathrm{HB},
$$

with hardness in Brinell units and strength in megapascals, holds over a useful range of carbon and low-alloy
steels. It works because both hardness and tensile strength reflect the same resistance to plastic flow, and it fails
where the microstructure is strongly anisotropic, at very high hardness where cracking dominates the indentation, and
in austenitic stainless steels whose work-hardening behaviour differs sharply from carbon steel.

Vickers and Rockwell scales are related by empirical tables rather than by a physical law. That matters for
specification writing: a hardness requirement should always name the scale, the load and the conversion standard used,
because a conversion table is a convention rather than a measurement.

### 2. Material indices

Performance indices come from eliminating geometry from a governing equation. For a tie rod of length L carrying a
load F at a stress below yield, the mass is

$$
m = \rho L \frac{F}{\sigma_y},
$$

so minimising mass at fixed load and length means maximising sigma_y divided by rho. That ratio is the specific
strength, and dividing by gravitational acceleration expresses it as a length, the head that a material can carry
in its own weight:

$$
\frac{\sigma_y}{\rho g}.
$$

For a stiff tie rod the index is E divided by rho instead. For a bending-limited beam the relevant index is the
square root of E divided by rho, and for a column it differs again. The index always follows from the constraint,
which is why there is no single best material.

### 3. Safety factors and allowables

A design allowable is a measured property reduced by a factor that covers scatter, degradation, consequence of
failure and model error:

$$
\sigma_{\mathrm{allow}} = \frac{\sigma_{\mathrm{characteristic}}}{F_S}.
$$

A safety factor is not a substitute for understanding the failure mode. It is a numerical admission of uncertainty,
and it should be justified by the scatter in the test data, by the expected in-service degradation and by the
consequence of failure rather than chosen by habit.

## Fully worked example

A synthetic steel coupon shows 250 HBW, so the estimated tensile strength is

$$
\sigma_{uts} = 3.45 \times 250 = 862.5\ \mathrm{MPa}.
$$

A tensile specimen of 12.0 mm original diameter taken from the same heat reaches 120 kN, giving a measured strength of

$$
\sigma_{uts} = \frac{120000}{\frac{\pi}{4}\left(12.0\right)^{2}} = 1061\ \mathrm{MPa}.
$$

The two estimates agree to within the scatter expected from a hardness conversion, which is the usual justification
for using hardness as a production screen and tensile testing as the arbitration method.

Now compare a synthetic Ti-6Al-4V forging at 1100 MPa and 4.43 g/cm cubed with the steel above. The specific strength
of the titanium alloy is

$$
\frac{\sigma_y}{\rho g} = \frac{1100}{4.43 \times 9.81} = 25.31\ \mathrm{km},
$$

and the same calculation for a 350 MPa steel at 7.87 g/cm cubed gives 4.533 km. The titanium alloy wins on
specific strength, which is why it is used where mass matters more than cost.

For the 350 MPa steel with E = 210 GPa, the modulus of resilience is

$$
U_r = \frac{350^{2}}{2 \times 210\times10^{3}} = 0.2917\ \mathrm{MJ/m^{3}},
$$

and a 50.0 mm gauge length that extends to 56.0 mm at fracture gives an elongation of

$$
\mathrm{EL} = 100\,\frac{56.0 - 50.0}{50.0} = 12\%.
$$

## Choosing a test

The test must match the failure mode and the geometry. Hardness screening is appropriate for heat-treatment
verification on finished surfaces but not for measuring toughness. Charpy impact testing measures the ductile-to-brittle
transition and notch sensitivity, which hardness cannot. Fatigue testing requires servo-hydraulic or resonant
equipment and enough specimens to characterise scatter, which is why design allowables are usually derived from
published data and confirmed by a limited qualification programme. Creep testing is slow by construction: a rupture
test at service stress may run for tens of thousands of hours, so accelerated tests at higher stress or temperature
are used and interpreted with a life-fraction rule.

## Practice connections and scope

The practice set computes a hardness-derived strength, a force-derived strength, a specific strength index and a
tensile-test audit, and asks which measurement best detects a specific defect. All properties, hardnesses and
conversions are synthetic teaching values; the reading is unreviewed and formative-only and is not a design
allowable.
