# Schematics, Component Selection & Design Intent

**Course:** PCB Design, Fabrication and Hardware Bring-Up (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading. No manufacturing release, safety authorization, or regulatory approval is claimed.

A schematic is not a drawing of a circuit; it is a machine-checkable statement of intent. Every net carries a promise about voltage, current, tolerance, and timing, and every component instance carries a promise about ratings, derating, and availability. A board that "works on the bench" but violates those promises is a prototype, not a design. This module treats the schematic as the first place where physics is committed to numbers, and it shows how to keep those numbers auditable.

## From intent to netlist

Design intent begins with a short written contract: input range, output range, load, accuracy target, environment, and the failure modes that must be survivable. The contract is written before parts are chosen because component selection without a contract degenerates into picking familiar parts. A useful contract fits in a few lines, for example "accept 4.5 V to 5.5 V input, deliver 3.30 V at up to 0.60 A with 2% initial accuracy, survive a reversed input, and stay below 60 °C at 25 °C ambient in still air."

From the contract, each functional block gets a signal-flow sketch: sensor or connector, protection, conditioning, conversion, processing, and output. Only then are nets named. Net names are documentation: `VBUS_RAW`, `VBUS_PROT`, `+3V3`, `AGND`, `PGND`, and `SPI_SCK` tell a reviewer where a net sits in the chain and which return reference it belongs to. A net called `SIG1` tells nobody anything, and reviewers who cannot read intent cannot find mistakes.

## Component selection as constraint satisfaction

Selecting a part is constraint satisfaction over non-negotiable limits. The first limits are absolute maximum ratings, but absolute maxima are survival limits, not operating points. Good practice derates: ceramic capacitor voltage, resistor power, connector current, inductor saturation current, and semiconductor junction temperature all get margin against the worst credible operating condition, not the nominal one. Derating is not superstition; it accounts for temperature coefficients, tolerance stack-up, and the difference between a datasheet typical and a guaranteed limit.

The second family of limits is parametric drift. A resistor with a 100 ppm/K temperature coefficient changes by 0.10% over a 10 K rise, which is small beside a 1% tolerance but not beside a 0.1% requirement. A ceramic capacitor in a small case with a high dielectric constant can lose most of its capacitance at rated voltage, so its nominal value is a misleading input to a filter or regulator design. A part that is perfect electrically may still be unacceptable because it is end-of-life, single-sourced, unavailable in the package the assembly house can place, or not rated for the board's thermal cycle.

The third family is package and footprint reality. A 0201 resistor changes the stencil, the placement tolerance, and the inspection method. A leadless package changes the thermal path and the rework strategy. Part selection therefore couples back into layout, assembly, and test, and the schematic must record the coupling.

## Kirchhoff and Ohm in the schematic

The schematic-level arithmetic is ordinary circuit theory, but it must be done deliberately. For a two-resistor divider from a reference $V_{\text{ref}}$,

$$V_{\text{out}} = V_{\text{ref}}\,\frac{R_2}{R_1 + R_2}, \qquad I_{\text{div}} = \frac{V_{\text{ref}}}{R_1 + R_2}, \qquad P_{R_1} = I_{\text{div}}^2 R_1.$$

The current is a design variable, not an afterthought: a divider that draws 300 µA from a 5 V rail burns 1.5 mW continuously, which matters for a battery-powered board. The same equation set also exposes the tolerance question, because with resistor tolerances the output is not a single number but an interval.

## Derivation

Treat each resistor as an interval, $R_i \in [R_i(1-\tau), R_i(1+\tau)]$ for fractional tolerance $\tau$. The divider ratio $r = R_2/(R_1+R_2)$ is monotone increasing in $R_2$ and decreasing in $R_1$, so its extremes occur at the interval corners:

$$r_{\max} = \frac{R_2(1+\tau)}{R_2(1+\tau) + R_1(1-\tau)}, \qquad r_{\min} = \frac{R_2(1-\tau)}{R_2(1-\tau) + R_1(1+\tau)}.$$

This is a worst-case (interval) analysis. It assumes the two tolerances are independent and can oppose; correlated tolerances, such as two resistors from the same thin-film network, behave better and should be justified from the datasheet rather than assumed. The same corner logic applies to a sense resistor's power, where the upper current limit and the lower resistance together give the highest dissipation, or to an op-amp input bias current that flows through the divider Thevenin resistance:

$$R_{\text{th}} = \frac{R_1 R_2}{R_1 + R_2},$$

producing an offset $V_{\text{os,bias}} = I_b R_{\text{th}}$. A divider with a large Thevenin resistance looks numerically fine and still produces a large offset error.

Dimensional checking closes the loop: watts, volts, amperes, and kelvin per watt must survive every substitution. If a calculation mixes milliwatts and watts, the numeric answer changes by a factor of one thousand and the schematic becomes wrong in a way no simulator will flag.

## Fully worked example

A 5.00 V reference drives a divider with $R_1 = 12.0$ kΩ and $R_2 = 3.90$ kΩ, both 1% thick-film parts. The nominal output is

$$V_{\text{out}} = 5.00 \times \frac{3900}{15900} = 1.226\ \text{V},$$

with divider current $I_{\text{div}} = 5.00/15900 = 314.5$ µA and power in $R_1$ of $I_{\text{div}}^2 R_1 = 1.19$ mW. Both parts are 0.063 W types, so the dissipation uses about 2% of the rating and derating is comfortable.

Now take the corner where $R_1$ is 1% high and $R_2$ is 1% low, the direction that lowers the output: $R_1 = 12.12$ kΩ and $R_2 = 3.861$ kΩ. Then

$$V_{\text{out,corner}} = 5.00 \times \frac{3861}{15981} = 1.208\ \text{V},$$

which is 1.50% below nominal. A 2% accuracy budget is therefore satisfied by the divider alone but leaves only 0.5% for reference tolerance, amplifier offset, and loading. The Thevenin resistance is $R_{\text{th}} = 12.0\,\text{k}\Omega \parallel 3.90\,\text{k}\Omega = 2.95$ kΩ. An amplifier with 100 nA of input bias current adds $100\ \text{nA} \times 2.95\ \text{k}\Omega = 0.295$ mV, or 0.024% of 1.226 V, which is acceptable; a 10 µA bias current would add 29.5 mV and would dominate the error budget.

## Records a reviewer can check

The schematic deliverable is a small package, not a single file: the schematic source, a PDF for review, a netlist or BOM export, a derating table, and a list of unresolved assumptions. The derating table is where honesty lives. It names the worst-case voltage, current, and temperature for each critical part and the percentage of rating used. A reviewer who sees "capacitor at 92% of rated voltage" can ask a real question; a reviewer who sees only a schematic cannot.

## Limits

This reading uses teaching numbers, not vendor datasheets. It omits dynamic behaviour, loop stability, electromagnetic compatibility, and layout parasitics, which later modules supply. It does not authorize production, certify safety, or replace a design review with a qualified engineer. Every derating decision here is an illustration of method, and every part must be re-checked against its own datasheet before a board is ordered.

## References

Link-only references; no source prose, figures, problems or data are imported:

- `pcbdf-mit-ocw-6-002` — MIT OCW 6.002 Circuits and Electronics, Spring 2007, Massachusetts Institute of Technology OpenCourseWare. https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/
- `pcbdf-kicad-docs` — KiCad EDA documentation (schematic capture and netlist workflow). https://docs.kicad.org/
