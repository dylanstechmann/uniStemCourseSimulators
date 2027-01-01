# Signal Integrity Measurements: Rise Time, Probing and TDR

**Course:** PCB Design, Fabrication and Hardware Bring-Up (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with teaching values.

Signal integrity is the part of hardware work where the instrument is part of the circuit. A probe adds capacitance, an oscilloscope front end adds bandwidth limiting and noise, and a ground lead adds inductance that turns a clean edge into a ringing artifact. Measurements that ignore these effects produce confident conclusions about a circuit that was never measured. This module develops the bandwidth, loading, and time-domain reflectometry relations that let a measurement be judged before it is believed.

## Bandwidth and rise time

An oscilloscope behaves, to first order, like a single-pole low-pass filter. For a Gaussian-like step, the displayed rise time $t_r$ and the instrument bandwidth $BW$ are related by

$$t_r \approx \frac{0.35}{BW}.$$

The relation is a convention, not a physical law; different definitions of rise time and different filter shapes change the constant. Its practical use is budgeting: if the true edge is 1.00 ns and the scope has a 350 MHz bandwidth, the displayed edge is broadened to roughly

$$t_{r,\text{disp}} \approx \sqrt{t_{r,\text{true}}^2 + t_{r,\text{scope}}^2},$$

which for these numbers gives 1.41 ns. A measurement that reports a 1.4 ns edge on a 1.0 ns signal is not showing the circuit; it is showing the instrument.

For a specified measurement error there is a rule of thumb that the instrument rise time should be no more than about one third of the signal rise time, which corresponds to roughly 0.5/tr of bandwidth. A 1.0 ns edge therefore wants at least 500 MHz for a low-distortion view, and 350 MHz is enough only when the conclusion is qualitative.

## Probe loading

A passive probe is a resistor and capacitor in parallel with the node. At low frequency the 10 MΩ resistance is negligible; at high frequency the capacitance dominates, and a probe with 10 pF on a node with 5 pF of source capacitance changes the waveform it measures. A resistive divider forms:

$$\frac{V_{\text{meas}}}{V_{\text{true}}} = \frac{Z_{\text{node}}}{Z_{\text{node}} + Z_{\text{probe}}},$$

which for a purely capacitive node reduces to the capacitance ratio $C_s/(C_s+C_p)$. The loading also changes the circuit's rise time and can damp or excite ringing. Active probes with 1 pF or less exist for exactly this reason, and a short ground return matters more than probe bandwidth in most bench measurements.

## Time-domain reflectometry

A TDR launches a fast step into a transmission line and records the reflection. The reflection coefficient is

$$\Gamma = \frac{Z_L - Z_0}{Z_L + Z_0},$$

so a measured $\Gamma$ gives the load impedance

$$Z_L = Z_0\,\frac{1+\Gamma}{1-\Gamma}.$$

A 50 Ω line terminated in 75 Ω gives $\Gamma = 0.20$, and a 40 Ω section gives a negative reflection. The same relation describes any discontinuity: a via, a connector, a stub, or a layer transition. TDR is therefore a way to audit the impedance profile that the stackup and routing were supposed to produce, and it is the measurement that makes controlled-impedance fabrication verifiable.

Time-to-distance conversion uses the same delay constant as layout. If a reflection appears 2.00 ns after the launch, the discontinuity is at a distance of $\tfrac{1}{2}\,v\,t$, where the factor of one half accounts for the round trip. For a stripline with $\varepsilon_r = 4.0$, $v = c/2 = 1.50\times10^8$ m/s, so 2.00 ns round trip corresponds to 0.150 m of line, or 150 mm.

## Derivation

The reflection coefficient comes from applying continuity of voltage and current at a junction between a line of impedance $Z_0$ and a load $Z_L$. The incident wave has voltage $V_i$ and current $V_i/Z_0$; the reflected wave has $V_r$ and current $-V_r/Z_0$; the load sees $V_i+V_r$ and $(V_i-V_r)/Z_0$. Setting $V_L = I_L Z_L$ and solving gives $\Gamma = V_r/V_i = (Z_L-Z_0)/(Z_L+Z_0)$, and inverting the relation gives the impedance extraction formula.

The scope rise-time relation follows from the step response of a single-pole system, $y(t) \propto 1-e^{-t/\tau}$, with bandwidth $BW = 1/(2\pi\tau)$. The 10% to 90% rise time is $\tau\ln 9$, and multiplying by $2\pi BW\tau = 1$ gives the conventional constant near 0.35. Combining independent rise times in quadrature assumes the system is well approximated by cascaded single poles, which is optimistic but adequate for budgeting.

## Fully worked example

A driver has a 1.00 ns rise time and the available scope has 350 MHz bandwidth, corresponding to an instrument rise time of 1.00 ns. The displayed edge is

$$t_{r,\text{disp}} \approx \sqrt{1.00^2 + 1.00^2} = 1.41\ \text{ns},$$

which is a 41% broadening. Any conclusion that depends on the edge shape, such as overshoot or crosstalk amplitude, is therefore suspect, and a 1 GHz probe with a short ground return should be used instead.

A TDR trace shows a reflection of $\Gamma = 0.20$ at 2.00 ns on a 50 Ω line. The impedance is $50 \times (1.20/0.80) = 75$ Ω, which is characteristic of a connector or an unterminated stub rather than a trace. With $\varepsilon_r = 4.00$ the round-trip distance is $1.50\times10^8 \times 2.00\times10^{-9} = 0.300$ m, so the discontinuity is 150 mm from the launch point, which is exactly where the front-panel connector sits.

A 2 pF passive probe on a node with 8 pF of source capacitance reads $8/(8+2) = 0.80$ of the true amplitude at high frequency, a 20% error that mimics a gain problem. Adding the probe also lowers the node's impedance, which can stop an oscillator or shift a filter corner, so the measurement must be compared against a low-capacitance probe or a simulation.

## Making a measurement defensible

A defensible measurement states the instrument, the probe, the bandwidth limit, the ground-return geometry, and the node's expected impedance. It includes a control measurement, such as a known-good reference board or a probe on a signal generator output, so the instrument is characterized. It records the timebase and vertical scale, because automatic measurements depend on both.

Where possible, measure the same quantity two ways: an oscilloscope for shape and a spectrum analyser or VNA for frequency content. Agreement between independent instruments is evidence; agreement between a measurement and a simulation is weaker evidence unless the simulation has been validated on a known structure.

## Limits

This module covers bench-level signal integrity for low-voltage digital and analog prototypes. It does not provide calibrated metrology, compliance measurements, de-embedding procedures, or fixture design for microwave work. The rise-time and reflection relations are first-order, and probe loading numbers are typical rather than guaranteed. No measurement described here certifies a product, and high-voltage or high-energy probing is out of scope.

## References

Link-only references; no source prose, figures, problems or data are imported:

- `pcbdf-nist-sematech-mpc` — NIST/SEMATECH e-Handbook of Statistical Methods, Measurement Process Characterization. https://www.itl.nist.gov/div898/handbook/mpc/mpc.htm
- `pcbdf-mit-ocw-6-071j` — MIT OCW 6.071J Introduction to Electronics, Signals and Measurement, Spring 2006. https://ocw.mit.edu/courses/6-071j-introduction-to-electronics-signals-and-measurement-spring-2006/
- `pcbdf-ipc-standards` — IPC, printed board design and test standards body. https://www.ipc.org/
