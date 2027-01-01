# Bring-Up and Debug: Test Points, Power Sequencing and Evidence

**Course:** PCB Design, Fabrication and Hardware Bring-Up (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with teaching values.

Bring-up is the transition from a manufactured object to an instrumented experiment. The goal is not to make the board work; the goal is to learn what the board does, in a sequence that cannot destroy the evidence or the hardware. This module develops a power-up protocol with calculated expectations, the arithmetic of test-point coverage and current limiting, and the discipline of recording observations so that a later failure can be diagnosed rather than guessed at.

## Before power is applied

A board that has never been powered should be inspected and measured unpowered. Check for shorts between each rail and ground with a multimeter, expecting tens of kilohms to megohms depending on the design and never a few ohms. Check that no rail is shorted to another rail. Verify that polarized components are oriented correctly, that the connector pinout matches the cable, and that no solder bridge exists on the finest pitch parts. This takes ten minutes and prevents most destructive first-power events.

Then compute the expectations. For each rail, the expected no-load current, the expected loaded current, and the acceptable window. For each regulator, the expected output voltage and its tolerance. For each interface, the expected idle levels. Writing these numbers before measurement converts debugging from intuition into comparison.

## Current limiting and inrush

A bench supply with a current limit set just above the expected draw turns a short circuit into a warm resistor instead of a fire. The limit should be set from the expected current with margin:

$$I_{\text{limit}} \approx 2\,I_{\text{expected}},$$

for a first power-up, with the understanding that a board with large bulk capacitance will charge through that limit and may never reach its operating voltage if the limit is too low. Inrush energy into a capacitor bank is

$$E = \tfrac{1}{2}C V^2,$$

which for 1000 µF at 12 V is 0.072 J. That is small for a bench supply but not for a small connector, and connector inrush ratings are a real constraint.

Series resistance and cable resistance also matter. A 0.50 A load through 2 m of cable with 0.0875 Ω per metre in each conductor sees a loop resistance of $2 \times 2 \times 0.0875 = 0.35$ Ω and a drop of 0.175 V, enough to move a 3.3 V rail outside a tight tolerance at the far end. Measuring at the board, not at the supply, is the difference between a correct measurement and a misleading one.

## Test points and observability

A test point is a promise that a node can be probed without shorting two pins. Good test points are large enough for a probe tip or a clip, have a ground return nearby, and are labelled on the silkscreen and in the schematic. Coverage should be planned, not accidental: every rail, every reset and enable, every clock, and every interface that has caused trouble in the past deserves a test point.

The observability argument is quantitative in a limited sense. If a board has $K$ critical nodes and $T$ of them are probeable, the fraction $T/K$ is a rough measure of how much of the board can be interrogated without rework. A board with 40% coverage forces the debugger to solder wires, which changes the circuit being measured.

## Derivation

The current-limit rule is a margin argument. If the expected current is $I_0$ and the limit is $I_{\text{lim}}$, then a fault that draws between $I_0$ and $I_{\text{lim}}$ is not caught, and a legitimate transient above $I_{\text{lim}}$ causes a brownout. Setting the limit to roughly twice the expected steady current catches gross faults while tolerating normal transients; the factor is a heuristic, and boards with large inrush need a limit-versus-ramp trade studied explicitly.

Inrush energy follows from the capacitor energy $E = \frac{1}{2}CV^2$, which is the work done charging the capacitor from zero to $V$. If the supply limits current to $I_{\text{lim}}$, the charging time is approximately $t = CV/I_{\text{lim}}$ and the supply must sustain that current for that duration; a supply that folds back too early will oscillate.

Test-point loading is the measurement counterpart. A probe with input capacitance $C_p$ forms a divider with the source capacitance $C_s$ at the node, giving a measured-to-true ratio

$$\frac{V_{\text{meas}}}{V_{\text{true}}} \approx \frac{C_s}{C_s + C_p},$$

for a high-impedance source. A 2 pF probe on an 8 pF node reads 80% of the true value at frequencies where the capacitive divider dominates, which is a 20% error that looks like a real circuit problem.

## Fully worked example

A 5.00 V board is expected to draw 0.75 W, so the expected current is $0.75/5.00 = 0.150$ A. The first power-up current limit is set to 0.300 A. If the board draws 0.030 A, the digital section is probably not running; if it sits at the limit with the rail collapsed, there is a short or a reversed component.

The board is powered through a 2 m cable with 0.0875 Ω per metre per conductor, so the loop resistance is $2\times2\times0.0875 = 0.35$ Ω. At 0.50 A the drop is

$$V_{\text{drop}} = 0.50 \times 0.35 = 0.175\ \text{V},$$

and the board sees 4.83 V rather than 5.00 V. A rail tolerance of ±2% is violated, and the fix is a shorter cable, a heavier conductor, or remote sensing.

A 1000 µF bulk capacitor charged to 12 V stores $0.5\times1000\times10^{-6}\times144 = 0.072$ J. The bench supply must deliver the charging current for roughly $CV/I_{\text{lim}}$, which at a 1.0 A limit is 12 ms. If the supply's current limit is set to 0.2 A, charging takes 60 ms and the supply may thermally fold back, producing a slow ramp that looks like a soft-start fault.

## Recording evidence

A bring-up log records the date, board serial number, instrument settings, ambient temperature, and the measured value at each test point, alongside the expected value. It also records what was changed between measurements. Without that last column, a log is a list of numbers with no causal structure, and the next person cannot reproduce the experiment. Photographs of the board with probe positions are cheap and valuable.

The log should distinguish observation from interpretation. "Rail measured 3.28 V" is an observation; "regulator is oscillating" is an interpretation that needs a scope screenshot. Mixing them is how a wrong hypothesis becomes a team belief.

## Limits

This module describes bench practice for low-voltage prototype hardware. It does not authorize work on mains-connected, battery-pack, high-energy, or safety-critical equipment, and it does not replace an electrical safety program, lockout procedures, or qualified supervision. Probe loading and droop estimates are first-order. No bring-up result here certifies a product.

## References

Link-only references; no source prose, figures, problems or data are imported:

- `pcbdf-mit-ocw-6-111` — MIT OCW 6.111 Introductory Digital Systems Laboratory, Spring 2006. https://ocw.mit.edu/courses/6-111-introductory-digital-systems-laboratory-spring-2006/
- `pcbdf-mit-ocw-6-071j` — MIT OCW 6.071J Introduction to Electronics, Signals and Measurement, Spring 2006. https://ocw.mit.edu/courses/6-071j-introduction-to-electronics-signals-and-measurement-spring-2006/
- `pcbdf-nist-sematech-mpc` — NIST/SEMATECH e-Handbook of Statistical Methods, Measurement Process Characterization. https://www.itl.nist.gov/div898/handbook/mpc/mpc.htm
