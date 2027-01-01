# Reference Planes, Grounding and EMI/EMC Fundamentals

**Course:** PCB Design, Fabrication and Hardware Bring-Up (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with teaching values.

Electromagnetic compatibility is usually taught as a regulatory topic. It is better understood as a consequence of geometry. Every current loop radiates in proportion to its area and the rate of change of current, and every conductor picks up voltage in proportion to the area it encloses and the rate of change of magnetic flux through it. A board that keeps loops small and returns continuous is quiet almost by construction; a board that does not will need shielding, filtering, and luck. This module develops the field relations that make those statements quantitative, and it separates what a designer can compute from what only a laboratory can measure.

## Two coupling mechanisms

Radiated emissions and immunity come in two families. Electric-field coupling is capacitive and dominates at high impedance and low current; it is controlled by distance, shielding, and guard conductors. Magnetic-field coupling is inductive and dominates at low impedance and high current; it is controlled by loop area, twisting, and orientation. A switching converter with a hot loop of a few square millimetres is a magnetic emitter. A floating cable shield driven by a common-mode voltage is an electric-field problem.

The practical distinction matters because the fixes differ. Adding a ground plane helps both, but a plane does little for a hot loop that is entirely on one side of it, and a plane cannot help a cable that leaves the enclosure without a common-mode return. Good design therefore begins by drawing the current loops: input capacitor loop, switch node loop, gate-drive loop, and high-speed signal loops. Each loop gets an area estimate and, where relevant, a measured or calculated di/dt.

## Faraday and the loop antenna

For a loop of area $A$ in a sinusoidal magnetic flux density of amplitude $B$ at frequency $f$, the induced open-circuit voltage amplitude is

$$V_{\text{ind}} = 2\pi f B A N,$$

for $N$ turns. This is the reciprocity partner of the emission formula for a small loop, which scales the same way. A 15 cm² loop in a 3.0 µT field at 50 Hz therefore produces about 1.4 µV, which is negligible until it meets a high-gain amplifier; the same 15 cm² loop at 30 MHz with a 1.0 µT field produces $0.28$ V, which is very much not negligible. Frequency, not just field strength, decides whether a loop matters.

Ground bounce is the same physics inside the board. A current pulse through a shared return inductance produces a voltage

$$V_{\text{bounce}} = L_{\text{ret}}\,\frac{di}{dt},$$

so a 1.5 nH return path carrying 0.30 A/ns develops 0.45 V between two "ground" points. This is why a mixed-signal board with a single continuous plane is usually quieter than one with split analog and digital grounds: the split forces return current to detour, increasing both inductance and loop area.

## Shielding and skin depth

A conductive enclosure attenuates fields by reflection and absorption. Absorption alone follows

$$\text{SE}_{\text{abs}} = 8.686\,\frac{t}{\delta}, \quad \delta = \sqrt{\frac{1}{\pi f \mu \sigma}},$$

with thickness $t$ and skin depth $\delta$. For copper at 100 MHz, $\delta \approx 6.6$ µm, so 35 µm of copper provides about 46 dB of absorption. That number is encouraging and often irrelevant, because apertures, seams, and cable penetrations set the real shielding effectiveness. A shield with a 30 mm slot behaves, above the slot's first resonance, much like no shield at all in the direction of the slot.

## Grounding architectures

Three architectures appear repeatedly. A single continuous ground plane with partitioned placement keeps return paths continuous and is the default for most mixed-signal boards. A split plane with a single-point connection is used when a low-level analog section must be protected from a high-current return, but it must be analysed as a deliberate, frequency-dependent connection rather than a superstition. A chassis-ground network with capacitive bonding is used when safety ground and signal return must be separated at DC and joined at high frequency.

Choosing among them is a claim about where return current flows. If the claim cannot be drawn as a picture with arrows, it is not yet a design decision. Each architecture has a failure mode: the continuous plane couples noise unless placement separates aggressors, the split plane creates a slot antenna, and the chassis network can turn a cable into a radiator unless the common-mode path is controlled.

## Derivation

Take a rectangular loop of area $A$ in a uniform field $B(t) = B_0\sin(2\pi f t)$ normal to the loop. Faraday's law gives $\varepsilon = -d\Phi/dt = -A\,dB/dt$, so the amplitude is $2\pi f B_0 A$ per turn. This is the open-circuit voltage; the actual voltage across a load depends on source and load impedance, which is why a high-impedance input is far more vulnerable than a low-impedance one.

For ground bounce, model the return path as an inductance $L$ shared by two circuits. A current step with slope $di/dt$ produces $V = L\,di/dt$ along the shared segment, so the two circuits see different reference potentials. Reducing the shared inductance means widening or paralleling the return, moving it closer to the signal, or removing the sharing altogether by giving each circuit its own return region that connects at a single point.

Skin depth follows from the diffusion equation in a conductor, $\nabla^2 H = \mu\sigma\,\partial H/\partial t$, whose solution decays as $e^{-z/\delta}$ with $\delta = \sqrt{2/(\omega\mu\sigma)}$. The factor $8.686$ converts nepers to decibels.

## Fully worked example

A sensor cable forms a 15 cm² loop in a 50 Hz magnetic field of 3.0 µT, a value typical of a nearby transformer at close range. The induced amplitude is

$$V_{\text{ind}} = 2\pi \times 50 \times 3.0\times10^{-6} \times 1.5\times10^{-3} = 1.41\times10^{-6}\ \text{V},$$

or 1.41 µV. Across a 10 kΩ instrumentation amplifier input this is a 141 pA current, small but not always negligible beside a 1 nA bias current. Twisting the pair reduces the effective loop area by roughly the twist pitch ratio, and routing the pair against a chassis plane reduces it further.

At 100 MHz the same copper thickness gives a skin depth of 6.61 µm and an absorption loss of 46.0 dB for 35 µm foil. If a seam leaves an unshielded 25 mm opening, the enclosure's effective shielding at 1 GHz is limited by the aperture, not by the copper, and the 46 dB figure should not be quoted as the enclosure's performance.

## Measurement and compliance

Emission limits come from regulators, not from first principles. In the United States, unintentional radiators fall under FCC Part 15; in the European Union, the EMC Directive and its harmonised standards apply. Pre-compliance testing with a near-field probe and a spectrum analyser finds hot spots cheaply; formal compliance requires an accredited laboratory and a test plan. A designer who has not measured anything should describe emissions results as predictions, not compliance.

## Limits

This module gives first-order coupling estimates and architectural guidance. It does not provide compliance test procedures, legal interpretation of regulations, shielding design for a specific enclosure, or filter component selection. Near-field probes are qualitative. No result here certifies a product for sale, and regulatory compliance remains outside the scope of this package.

## References

Link-only references; no source prose, figures, problems or data are imported:

- `pcbdf-ecfr-fcc-part-15` — Code of Federal Regulations, Title 47 Part 15 (radio frequency devices). https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15
- `pcbdf-ipc-standards` — IPC, standards body for printed board design and assembly. https://www.ipc.org/
- `pcbdf-mit-ocw-6-071j` — MIT OCW 6.071J Introduction to Electronics, Signals and Measurement, Spring 2006. https://ocw.mit.edu/courses/6-071j-introduction-to-electronics-signals-and-measurement-spring-2006/
