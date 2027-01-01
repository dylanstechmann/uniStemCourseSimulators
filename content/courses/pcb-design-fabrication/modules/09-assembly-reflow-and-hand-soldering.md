# Assembly, Reflow and Hand Soldering

**Course:** PCB Design, Fabrication and Hardware Bring-Up (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with teaching values. No process qualification or workmanship certification is claimed.

Assembly is a thermal process, and soldering is metallurgy under a time-temperature constraint. A reflow profile that is too cool leaves unmelted paste and cold joints; one that is too hot damages components and intermetallics; one that ramps too fast produces tombstoning, wicking, and solder spatter. Hand soldering has the same physics with worse control. This module quantifies the profile, the thermal path from junction to ambient, and the paste-volume decisions that assembly houses actually argue about.

## The reflow profile as four numbers

A convection reflow profile has four regions. Pre-heat ramps from ambient to roughly 150 °C, driving off solvent at a controlled rate. Soak holds near 150 °C to 190 °C so that the paste and the board reach thermal equilibrium and the flux activates. Reflow rises above the alloy liquidus, for SAC305 about 217 °C to 220 °C, and holds above liquidus long enough to form a joint without growing excessive intermetallic. Cooling then solidifies the joint with a controlled rate that governs grain structure and, in brittle assemblies, warpage.

Each region has a rate:

$$R = \frac{\Delta T}{\Delta t}.$$

Common constraints are a pre-heat rate below about 3 K/s, a soak within a defined window, a time above liquidus of roughly 45 s to 90 s, a peak within 20 °C to 30 °C above liquidus, and cooling below about 6 K/s. These are process guidelines, not universal law; the paste datasheet and the component's moisture sensitivity level govern the specific limits, and a large thermal mass shifts the whole profile.

## Thermal path and junction temperature

The electrical consequence of assembly is the thermal path from a component junction to the environment. In steady state,

$$T_j = T_a + P\,\theta_{ja},$$

where $\theta_{ja}$ is the junction-to-ambient thermal resistance, a number that depends on package, copper area, airflow, and neighbouring components. A 1.20 W part with $\theta_{ja} = 45$ K/W in 25 °C air sits at 79 °C, which is comfortable; the same part with a poor layout and $\theta_{ja} = 120$ K/W sits at 169 °C, which is a lifetime problem even though it may still function.

Copper is the designer's thermal tool. A thermal pad connected to a plane through a via array spreads heat, and the via count matters more than the pad area beyond a point. Conversely, a component connected only by thin traces has a poor thermal path no matter how large the package.

## Paste volume and stencil thickness

Paste volume is the product of aperture area, stencil thickness, and release efficiency. For a fixed aperture, thinner stencil means less paste; for a fixed stencil, smaller aperture means less paste. The joint needs enough alloy to fill the fillet and not so much that it floats the part or bridges. A useful first-order check is the area ratio from the footprint module, and a useful second check is the paste coverage fraction on large thermal pads:

$$V_{\text{paste}} = c\,A_{\text{pad}}\,t_s,$$

with $c$ the coverage fraction. A large thermal pad at full coverage will typically float the component and void badly, which is why segmentation is standard.

## Derivation

The reflow rate relation is the definition of an average slope; the interesting content is which window each rate belongs to and why. Pre-heat rate is bounded by solvent outgassing and by component thermal shock. Time above liquidus is bounded below by wetting and intermetallic formation and above by intermetallic growth and component exposure. Cooling rate is bounded by grain structure and by differential contraction, which can crack brittle joints and sensitive packages.

The junction temperature relation is a one-dimensional steady conduction result: heat flows from junction to case to board to air, and each step is a thermal resistance in series. For series resistances $\theta_1 + \theta_2 + \ldots$, the total is their sum, so improving one dominant term is worth more than improving several small ones. That is the quantitative version of "fix the biggest thermal resistance first".

## Fully worked example

A profile ramps from 25 °C to 150 °C in 60 s, then holds 150 °C for 90 s, then ramps to a 245 °C peak in 30 s. The pre-heat average rate is

$$R_{\text{preheat}} = \frac{150 - 25}{60} = 2.08\ \text{K/s},$$

which is inside the usual 3 K/s guidance. The reflow ramp is $(245-150)/30 = 3.17$ K/s, above the pre-heat guidance but within many paste datasheets for the reflow region; the paste data, not the pre-heat rule, decides.

A regulator dissipating 1.20 W with a measured $\theta_{ja}$ of 45 K/W in 25 °C still air runs at

$$T_j = 25 + 1.20 \times 45 = 79\ ^{\circ}\text{C},$$

which leaves comfortable margin to a 125 °C limit. If the layout is revised so that the ground pad connects to only two thin traces and $\theta_{ja}$ rises to 120 K/W, the same part runs at 169 °C and the design must change: more vias, more copper, or a different package.

For a 2.00 mm by 2.00 mm thermal pad with a 0.120 mm stencil and 60% coverage, the paste volume is $0.60 \times 4.00 \times 0.120 = 0.288$ mm³, or 0.288 µL. At full coverage the volume would be 0.480 µL, which is a common cause of floating and voiding on power packages.

## Hand soldering and rework

Hand soldering is a controlled thermal event with a human in the loop. The iron tip must contact both the pad and the lead so that both reach soldering temperature, the flux must be appropriate to the alloy, and the joint must be inspected. A common failure is a "cold" joint produced by heating the solder rather than the work; it looks like a joint and behaves like a resistor in series with a switch.

Rework of leadless packages requires preheat, controlled hot air, and often a stencil for paste re-deposit. Reflowing a package without preheat warps the board locally and can lift adjacent parts. Every rework is a thermal cycle for the whole assembly, and the number of rework cycles a board can tolerate is finite; a board that has been reworked five times is not the same board that was tested the first time.

## Limits

This module provides teaching-level process arithmetic. It does not qualify a reflow profile, certify workmanship, or substitute for the paste and component datasheets, a moisture-sensitivity handling plan, or an assembly house's process engineering. Hand soldering described here is bench practice for prototypes, not production workmanship, and no assembled board in this package is qualified for safety-critical or regulated use.

## References

Link-only references; no source prose, figures, problems or data are imported:

- `pcbdf-ipc-standards` — IPC, assembly and workmanship standards body. https://www.ipc.org/
- `pcbdf-kicad-docs` — KiCad EDA documentation (footprint paste layers and assembly outputs). https://docs.kicad.org/
- `pcbdf-mit-ocw-6-111` — MIT OCW 6.111 Introductory Digital Systems Laboratory, Spring 2006. https://ocw.mit.edu/courses/6-111-introductory-digital-systems-laboratory-spring-2006/
