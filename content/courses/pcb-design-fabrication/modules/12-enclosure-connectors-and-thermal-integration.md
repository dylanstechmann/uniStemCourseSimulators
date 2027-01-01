# Enclosure, Connectors and Thermal Integration

**Course:** PCB Design, Fabrication and Hardware Bring-Up (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with teaching values.

A board becomes a product only when it survives its enclosure, its connectors, and its thermal environment. These three are usually designed by different people at different times, and the interfaces between them are where prototypes fail in the field. A connector rated for 3 A per contact at 25 °C may deliver much less inside a sealed box at 70 °C. A board that runs at 60 °C on the bench may run at 95 °C in a closed enclosure with no convection. This module quantifies connector derating, enclosure thermal resistance, and the airflow needed to remove heat, and it treats mechanical integration as an electrical constraint.

## Connector current derating

Connector datasheets quote a current per contact at a reference ambient, often 25 °C, with an additional rise limit. Derating to a higher ambient is usually linear between the rated ambient and the maximum operating temperature:

$$I(T) = I_{\text{rated}}\,\frac{T_{\text{max}} - T}{T_{\text{max}} - T_{\text{rated}}}.$$

This is a thermal statement, not a contact-resistance statement: the contact resistance is roughly constant, so the $I^2R$ heating falls as current falls, and the linear form approximates the temperature rise that keeps the hottest contact within its limit. It is conservative when several contacts carry current simultaneously and adjacent contacts heat each other, which is why connector ratings often drop further for fully loaded housings.

Connector selection also involves mating cycles, insertion force, strain relief, keying, and the possibility of a user plugging the wrong cable into the wrong jack. Those are not arithmetic, and they cause more field failures than contact resistance.

## Enclosure thermal resistance

Treat the enclosure as a thermal resistance between the internal air and the external ambient:

$$\Delta T = P\,\theta_{\text{enc}}, \qquad T_{\text{internal}} = T_{\text{ambient}} + P\,\theta_{\text{enc}}.$$

For a small sealed plastic enclosure, $\theta_{\text{enc}}$ of 3 K/W to 6 K/W is typical; for a metal enclosure with good external convection it can be much lower; for a sealed enclosure with no external airflow it can be worse than the datasheet suggests because internal air stratification defeats the assumption of a single well-mixed temperature.

The board's own thermal resistance adds in series, so the component junction temperature is $T_j = T_{\text{ambient}} + P(\theta_{\text{enc}} + \theta_{\text{board}} + \theta_{ja,\text{pkg}})$. Improving the enclosure helps every component; improving a single package's thermal path helps only that component. Both are worth doing, and the arithmetic says which dominates.

## Airflow and heat removal

If the enclosure is ventilated, the air mass flow needed to remove power $P$ with an allowed air temperature rise $\Delta T$ is

$$\dot m = \frac{P}{c_p \Delta T}, \qquad Q = \frac{P}{\rho\, c_p\, \Delta T},$$

with $Q$ the volumetric flow. For air near room temperature, $\rho \approx 1.2$ kg/m³ and $c_p \approx 1005$ J/(kg·K). A 4.0 W dissipation with an 8 K air rise needs $4.0/(1.2 \times 1005 \times 8) = 4.15\times10^{-4}$ m³/s, or about 24.9 L/min. That is achievable with a small fan and essentially impossible with a passive vent unless the vent area is generous.

Vent design is its own discipline: inlet and outlet areas, dust filtration, and the risk that a vent becomes an electromagnetic aperture. A vent that solves a thermal problem can create an EMC problem, which is why thermal and EMC engineers argue about the same perforated panel.

## Derivation

The derating relation is a linear interpolation between two thermal states. Write the contact temperature as $T_c = T_{\text{amb}} + \Delta T_{\text{rise}}$, and suppose the datasheet guarantees that at rated current the rise at the rated ambient is $\Delta T_0$ and the maximum contact temperature is $T_{\text{max}}$. Requiring $T_c \le T_{\text{max}}$ at any ambient gives a maximum rise $\Delta T_{\max} = T_{\text{max}} - T_{\text{amb}}$. Since the rise scales approximately with $I^2$, the exact derating would scale as the square root, $I \propto \sqrt{T_{\text{max}}-T_{\text{amb}}}$. The linear form quoted above is the industry convention and is conservative near the rated ambient, where the square-root form would allow slightly more current.

The enclosure relation is a one-dimensional steady conduction statement. The airflow relation is an energy balance: the enthalpy rise of the air equals the dissipated power, $\dot m c_p \Delta T = P$. Dividing by density converts mass flow to volumetric flow, and the numbers follow.

## Fully worked example

A connector is rated at 3.0 A per contact at 25 °C with a maximum operating temperature of 105 °C. Inside an enclosure at 85 °C, the linear derating gives

$$I(85) = 3.0 \times \frac{105 - 85}{105 - 25} = 0.75\ \text{A},$$

so a design that needs 1.2 A on one contact must parallel contacts or choose a different connector. The square-root form would allow $3.0\sqrt{20/80} = 1.50$ A, which is why connector datasheets must be read carefully about which derating curve they publish.

A board dissipating 4.0 W sits in a sealed enclosure with $\theta_{\text{enc}} = 3.5$ K/W at 25 °C ambient. The internal air reaches

$$T_{\text{internal}} = 25 + 4.0\times3.5 = 39\ ^{\circ}\text{C},$$

which is comfortable. If the same board is placed in a smaller sealed box with $\theta_{\text{enc}} = 12$ K/W, the internal air reaches 73 °C, and a component with a 40 K rise above internal air now runs at 113 °C, which may exceed its rating. Enclosure volume, wall material, and mounting orientation are therefore electrical parameters.

For a ventilated enclosure removing 4.0 W with an 8 K air rise, the required flow is $4.0/(1.2\times1005\times8) = 4.15\times10^{-4}$ m³/s, which is 24.9 L/min. A 40 mm fan rated at 8 m³/h delivers about 133 L/min at free air and far less against the impedance of a filtered vent, so the design must be checked against the fan curve rather than the free-air number.

## Mechanical integration as an electrical constraint

Board-to-enclosure interfaces change electrical behaviour. A metal standoff near a trace adds capacitance to chassis; a plastic boss under a crystal changes its load capacitance; a connector's shell tied to chassis at one point creates a ground loop if the cable shield is also tied at the other end. None of these appear in the schematic, and all of them are design decisions.

Fixings also determine board flex. A board supported only at two corners bends during connector insertion, which cracks solder joints on ceramic capacitors and large packages. Adding a third and fourth mounting point is cheap in layout and expensive to retrofit.

## Limits

This module provides first-order thermal and derating arithmetic for low-power prototypes. It does not replace a thermal simulation, a connector qualification test, an ingress-protection rating, or an enclosure safety assessment. Mains-powered, battery-pack, and outdoor-rated products have additional requirements that are out of scope. No design here is certified for a particular environment.

## References

Link-only references; no source prose, figures, problems or data are imported:

- `pcbdf-ipc-standards` — IPC, standards body for printed board design and assembly. https://www.ipc.org/
- `pcbdf-nist-sematech-mpc` — NIST/SEMATECH e-Handbook of Statistical Methods, Measurement Process Characterization. https://www.itl.nist.gov/div898/handbook/mpc/mpc.htm
- `pcbdf-kicad-docs` — KiCad EDA documentation (board outline and mechanical integration). https://docs.kicad.org/
