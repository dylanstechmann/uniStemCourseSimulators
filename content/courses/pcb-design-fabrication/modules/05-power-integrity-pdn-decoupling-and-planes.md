# Power Integrity: PDN Impedance, Decoupling & Plane Capacitance

**Course:** PCB Design, Fabrication and Hardware Bring-Up (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with teaching values.

Every integrated circuit draws current in bursts that a voltage regulator cannot supply at the speed of the burst. The gap is filled by charge stored on the board, and the quality of that fill decides whether the device sees a stable supply. Power integrity is the study of that charge delivery: the impedance of the power distribution network (PDN) across frequency, the placement of capacitors, and the unavoidable resonances formed by the capacitance and the inductance between it and the load. This module quantifies the target impedance method, derives capacitor self-resonance, and shows why a PDN that looks generous at low frequency can fail at tens of megahertz.

## The target impedance

Allocate a fraction of the supply voltage to transient ripple, then divide by the worst transient current:

$$Z_{\text{target}} = \frac{V_{\text{rail}}\,\delta_V}{I_{\text{transient}}},$$

where $\delta_V$ is the allowed fractional ripple. A 1.20 V core rail with 3% allowed ripple and a 1.50 A transient needs $1.20\times0.030/1.50 = 24$ mΩ across the relevant frequency band. The band matters: capacitor impedance is capacitive below self-resonance and inductive above it, so a capacitor that provides 24 mΩ at 1 MHz may provide far more at 200 MHz.

The target impedance method is a specification, not a calculation of reality. It says that the PDN impedance seen at the load terminals must stay below $Z_{\text{target}}$ from DC to the highest frequency where the load draws significant current. Every element in series with the load counts: capacitor ESR and ESL, via inductance, plane spreading inductance, and the regulator's own output impedance.

## Capacitor self-resonance

A real capacitor is a series RLC circuit. Its impedance magnitude is

$$|Z_C(f)| = \sqrt{\text{ESR}^2 + \left(2\pi f L - \frac{1}{2\pi f C}\right)^2},$$

and it reaches a minimum at the self-resonant frequency

$$f_{\text{SRF}} = \frac{1}{2\pi\sqrt{L C}}.$$

Above resonance the capacitor is an inductor in disguise, and its impedance rises at 20 dB per decade. This is why a bank of identical capacitors is not a broadband solution: it behaves like one large capacitor up to resonance and like one small inductor above it. Mixing decades of capacitance moves the resonances around, and the anti-resonance between two capacitor groups can create an impedance peak higher than either capacitor alone.

The charge argument is equally useful. A capacitor supplying current $I$ for a duration $\Delta t$ with allowed droop $\Delta V$ must satisfy

$$C_{\min} = \frac{I\,\Delta t}{\Delta V}.$$

This ignores ESR and inductance and therefore gives a lower bound that is only valid at frequencies where the capacitor is still capacitive. For fast transients, the inductance limits the current that can be delivered at all, and additional capacitance does not help.

## Placement and the spreading inductance

Placement converts a capacitor's datasheet impedance into a board impedance. A capacitor 20 mm from a load pin sits behind roughly 20 mm of plane spreading inductance and two vias. Plane spreading inductance of a wide pair is small per square, but a narrow neck, a plane slot, or a via array with few return vias can dominate the total.

Current practice is therefore: place the smallest, highest-frequency capacitors closest to the pins, use multiple vias per pad, keep the loop from capacitor to load as small as possible, and provide a continuous return plane under the whole path. A large bulk capacitor placed anywhere reasonable handles low-frequency charge; the small capacitors handle the edge.

## Derivation

Start from the definition of impedance, $Z = \Delta V/\Delta I$, applied to the load terminals over the frequency band where the load draws transient current. Setting $Z \le Z_{\text{target}}$ gives the specification. For a single capacitor, the series RLC voltage balance around the loop is $v = L\,di/dt + R i + (1/C)\int i\,dt$, and in phasor form the impedance is the expression above. Setting the imaginary part to zero gives the resonant frequency and shows that the minimum impedance at resonance is exactly the ESR.

For a current step into a capacitor, $i = C\,dv/dt$, integrate over $\Delta t$ to obtain $\Delta V = I\Delta t/C$, which rearranges to the capacitance lower bound. Combining the two results exposes the design tension: increasing $C$ lowers the low-frequency impedance but adds physical size and therefore inductance, pushing resonance down; decreasing $L$ by shortening the connection raises resonance but may require smaller packages with less capacitance.

A parallel combination of $n$ identical capacitors divides ESR and ESL by $n$ and multiplies $C$ by $n$, so both the resonance and the impedance at resonance improve linearly. That is the only regime in which "add more capacitors" is a principled answer.

## Fully worked example

A 1.20 V core rail allows 3.0% ripple and must supply a 1.50 A transient. The target impedance is

$$Z_{\text{target}} = \frac{1.20 \times 0.030}{1.50} = 0.024\ \Omega = 24\ \text{m}\Omega.$$

A 100 nF capacitor with 0.90 nH of mounted inductance self-resonates at

$$f_{\text{SRF}} = \frac{1}{2\pi\sqrt{0.90\times10^{-9} \times 100\times10^{-9}}} = 16.8\ \text{MHz},$$

so a single such capacitor stops being a capacitor above about 17 MHz. Its impedance at resonance is the ESR, perhaps 4 mΩ, comfortably below target; the problem is that above resonance the impedance rises at 20 dB per decade and crosses 24 mΩ at a much higher frequency.

For a 1.50 A transient lasting 80 ns with 30 mV allowed droop, the charge requirement is

$$C_{\min} = \frac{1.50 \times 80\times10^{-9}}{0.030} = 4.00\ \mu\text{F}.$$

That is the low-frequency requirement, satisfied by a handful of 1 µF capacitors. The same transient through a 4 mΩ ESR adds only 6 mV of resistive droop, so the remaining budget belongs to inductance. Twenty identical 100 nF capacitors reduce the mounted inductance to roughly 45 pH and push the effective resonance well above 50 MHz, which is why capacitor count and via count matter more than nominal capacitance at high frequency.

## Limits

The target impedance method is a screening specification, not a measured result. It ignores package-level decoupling, die capacitance, regulator loop dynamics, and temperature dependence of ceramic dielectrics. Capacitor values change with DC bias, and ESR and ESL vary with frequency and mounting. This module does not replace a PDN simulation, a VNA measurement on a real board, or a regulator vendor's stability analysis, and it does not authorize production release.

## References

Link-only references; no source prose, figures, problems or data are imported:

- `pcbdf-ipc-standards` — IPC, printed board design and assembly standards body. https://www.ipc.org/
- `pcbdf-kicad-docs` — KiCad EDA documentation (power plane and decoupling workflow). https://docs.kicad.org/
- `pcbdf-mit-ocw-6-002` — MIT OCW 6.002 Circuits and Electronics, Spring 2007. https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/
