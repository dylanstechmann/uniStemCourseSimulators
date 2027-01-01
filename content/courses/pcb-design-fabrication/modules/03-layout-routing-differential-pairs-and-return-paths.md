# Layout and Routing: Differential Pairs, Length Matching & Return Paths

**Course:** PCB Design, Fabrication and Hardware Bring-Up (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with teaching values.

Routing is where a schematic becomes a physical object, and it is the stage where most electrically invisible mistakes are made. A netlist does not say that a signal's return current must stay under the trace, that a differential pair must not split around an obstacle, or that a clock line crossing a plane split creates a radiating loop. This module treats routing as the discipline of preserving the assumptions that impedance, timing, and emissions depend on, and it develops the three arithmetic budgets a layout must satisfy: impedance, skew, and current density.

## The return current is part of the signal

At low frequency, current returns through the path of least resistance. At high frequency, return current follows the path of least inductance, which lies directly beneath the trace on the adjacent reference plane. The transition between these regimes occurs where the trace's inductive reactance becomes comparable to the plane's resistance, practically within a few hundred kilohertz for ordinary boards. Above that, the return current is a mirror image concentrated within roughly one dielectric height of the trace.

This single fact explains most layout rules. A signal that crosses a split in its reference plane forces return current to detour, which enlarges the loop area, raises inductance, and creates a slot antenna. A connector whose pinout places a fast signal far from its ground return has the same problem. A trace routed over a plane that belongs to a different net has no defined reference at all.

The design consequence is that the return path must be routed with the same care as the signal. When a net changes reference planes, a stitching via or a decoupling capacitor must be placed adjacent to the transition so the return current can move between planes without a detour. This is why connector pinouts, layer changes, and plane splits dominate real signal-integrity problems.

## Differential pairs

A differential pair carries one logical signal as the difference between two conductors. Its advantages are common-mode rejection and lower radiated field when the pair is tightly coupled and balanced. The differential impedance is not simply twice the single-ended impedance; coupling reduces it:

$$Z_{\text{diff}} = 2Z_0\left(1 - k\right),$$

where $k$ is the coupling coefficient between the two lines. Tight coupling increases $k$ and lowers $Z_{\text{diff}}$, so widening the gap to reach a target differential impedance is a normal part of routing, not a defect. Coupling also changes the odd-mode and even-mode velocities, which is why mixed-mode S-parameters exist.

The rules that matter in practice are: keep the intra-pair gap constant, keep the pair symmetric, keep both traces over continuous reference, and compensate any unavoidable asymmetry with a matched meander. Asymmetry converts differential signal into common-mode signal, and common-mode signal radiates.

## Length matching

Skew reduces the eye opening of a synchronous interface. For a bit period $T_b$ and a source-synchronous bus, a practical budget is a small fraction of the unit interval, commonly 5% to 10% for a first estimate and tighter when the receiver has little margin. Converting a time budget into a length budget uses the delay per unit length derived from the stackup:

$$\Delta t = t_{pd}\,\Delta L, \qquad \Delta L_{\text{allowed}} = \frac{\Delta t_{\text{allowed}}}{t_{pd}}.$$

Two cautions follow. First, the delay constant differs between microstrip and stripline layers, so matching must be done within a layer family or converted explicitly. Second, matching the physical length does not guarantee matched delay if the two traces have different effective dielectric constants or different numbers of vias. Vias add inductance and capacitance and therefore delay, so a length-matched pair with an unmatched via count is not matched.

## Current density and voltage drop

Power nets are routed by current, not by impedance aesthetics. The IPC-2221 empirical relation for the allowable current in a trace of cross-section area $A$ (in square mils) at temperature rise $\Delta T$ is

$$I = k\,\Delta T^{0.44} A^{0.725},$$

with $k = 0.048$ for external layers and $k = 0.024$ for internal layers. Solving for area,

$$A = \left(\frac{I}{k\,\Delta T^{0.44}}\right)^{1/0.725}.$$

The relation is empirical and conservative, not a substitute for a thermal simulation, and it says nothing about the voltage drop along the trace. A trace can be thermally acceptable and still drop too much voltage for a remote load, so the resistive drop $V = I R = I \rho L/(w t)$ must be checked separately. Copper resistivity near room temperature is $1.72\times10^{-8}$ Ω·m, and it rises with temperature, which couples the two checks.

## Derivation

Begin with the telegrapher's relation for a lossless line and the definition of characteristic impedance, $Z_0 = \sqrt{L'/C'}$ and $v = 1/\sqrt{L'C'}$. For two identical coupled lines, the odd-mode impedance seen by a differential signal is lower than the single-ended impedance because the coupling capacitance increases the effective capacitance to the return. The differential impedance is the series combination of the two odd-mode impedances:

$$Z_{\text{diff}} = 2Z_{\text{odd}} = 2Z_0(1-k).$$

The coupling coefficient $k = C_m/(C_g + C_m)$ in a capacitive model, so $k$ rises as the gap shrinks. The formula is a teaching approximation; a field solver reports the frequency-dependent value, and the fabricator's coupon is the manufacturing ground truth.

For the thermal relation, treat a trace as a fin that loses heat by convection and radiation from both faces. The temperature rise depends on the dissipated power per unit length, which scales with $I^2 R$, and $R$ scales inversely with area. Empirically the dependence on area is close to the $-0.725$ power because the heat-transfer coefficient itself grows with temperature. The constants absorb the geometry and the board environment, which is why the same trace behaves differently on an inner layer surrounded by laminate.

## Fully worked example

A 2.5 Gb/s source-synchronous link has a 400 ps unit interval. Allocate 6% of the unit interval to skew, so $\Delta t_{\text{allowed}} = 24$ ps. The pair is routed in stripline with $\varepsilon_r = 3.60$, giving $t_{pd} = 3.3356\sqrt{3.60} = 6.33$ ns/m. The length budget is

$$\Delta L_{\text{allowed}} = \frac{0.024\ \text{ns}}{6.33\ \text{ns/m}} = 3.79\ \text{mm}.$$

A measured 4.00 mm mismatch therefore costs $4.00/1000 \times 6.33 = 25.3$ ps, which is 6.3% of the unit interval and slightly over budget. The fix is either to shorten the longer trace or to relax the allocation with a receiver-tolerance argument that cites the actual setup and hold window.

For a 3.00 A power trace on an external layer with a 10 K rise and 1 oz copper (1.378 mil), the required area is

$$A = \left(\frac{3.00}{0.048 \times 10^{0.44}}\right)^{1/0.725} = 74.2\ \text{mil}^2,$$

so the minimum width is $74.2/1.378 = 53.8$ mil, or 1.37 mm. A 1.00 mm trace would run hotter than 10 K and should be widened or moved to an inner layer with parallel copper.

## Limits

Routing rules in this module are first-order design aids. They do not replace a field solver, a fabricator's process capability, or a measured coupon. The coupling-coefficient model is quasi-static and ignores frequency dispersion. The current-density relation is empirical, assumes still air and a single isolated trace, and does not cover fusing, electromigration, or connector interfaces. Nothing here authorizes a production release.

## References

Link-only references; no source prose, figures, problems or data are imported:

- `pcbdf-ipc-standards` — IPC, printed board design and assembly standards body. https://www.ipc.org/
- `pcbdf-mit-ocw-6-071j` — MIT OCW 6.071J Introduction to Electronics, Signals and Measurement, Spring 2006. https://ocw.mit.edu/courses/6-071j-introduction-to-electronics-signals-and-measurement-spring-2006/
- `pcbdf-kicad-docs` — KiCad EDA documentation (interactive router and length-tuning tools). https://docs.kicad.org/
