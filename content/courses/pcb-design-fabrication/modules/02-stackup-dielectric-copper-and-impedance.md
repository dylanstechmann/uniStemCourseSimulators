# Stackup, Dielectrics, Copper Weight & Controlled Impedance

**Course:** PCB Design, Fabrication and Hardware Bring-Up (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with teaching values, not process-qualified data.

A printed circuit board is a manufactured transmission-line system. Its electrical behaviour is fixed by choices made before any trace is routed: how many copper layers exist, how thick the dielectric is, what dielectric constant the laminate has, and how much copper remains after etching. A stackup is therefore a design artifact with tolerances, not a mechanical default. This module develops the impedance, delay, and loss relationships a designer needs to choose a stackup deliberately and to state the assumptions that later routing must respect.

## What a stackup decides

A stackup decides three coupled quantities. The first is the characteristic impedance of each routing layer, which sets reflections and crosstalk. The second is propagation delay, which sets length-matching budgets. The third is the thermal and mechanical behaviour of the finished board, which sets assembly yield. These three pull in different directions: thin dielectrics give convenient impedances and tight coupling but raise crosstalk and reduce mechanical stiffness; thick copper carries current and spreads heat but etches with more undercut and needs larger minimum widths.

A symmetric stackup with copper balanced about the centre reduces warp during reflow. Reference planes are placed adjacent to every signal layer, because a signal layer without a nearby return plane has an uncontrolled impedance and a large loop area. Power planes count as references at high frequency only when they are adequately bypassed to ground, which is a power-integrity question treated later.

## Controlled impedance geometry

For a microstrip on an outer layer, the widely used IPC-2141 closed-form estimate is

$$Z_0 \approx \frac{87}{\sqrt{\varepsilon_r + 1.41}}\,\ln\!\left(\frac{5.98\,h}{0.8\,w + t}\right),$$

with dielectric height $h$, trace width $w$, copper thickness $t$, and laminate dielectric constant $\varepsilon_r$. For a symmetric stripline of total plane spacing $b$,

$$Z_0 \approx \frac{60}{\sqrt{\varepsilon_r}}\,\ln\!\left(\frac{4b}{0.67\pi w}\right).$$

Both expressions are estimates, accurate to roughly a few percent for geometries in their stated range, and a fabricator's field solver supersedes them. Their value in a design review is that they make the trade explicit: impedance falls as width grows, as dielectric thins, and as dielectric constant rises.

The effective dielectric constant of a microstrip is lower than the bulk laminate value because part of the field travels in air:

$$\varepsilon_{r,\text{eff}} \approx \frac{\varepsilon_r+1}{2} + \frac{\varepsilon_r-1}{2}\,\frac{1}{\sqrt{1+12h/w}}.$$

Delay follows directly from the effective constant, because the wave speed in the dielectric is $c/\sqrt{\varepsilon_{r,\text{eff}}}$. In practical units,

$$t_{pd}\,[\text{ns/m}] = 3.3356\sqrt{\varepsilon_{r,\text{eff}}}, \qquad \Delta t = t_{pd}\,L.$$

A stripline is fully embedded, so its effective constant equals the laminate value and its delay is larger for the same physical length.

## Derivation

The delay relation comes from the telegrapher's equations. For a line with per-unit-length inductance $L'$ and capacitance $C'$, the wave travels at $v = 1/\sqrt{L'C'}$ and the characteristic impedance is $Z_0 = \sqrt{L'/C'}$. Eliminating the product gives $L' = Z_0/v$ and $C' = 1/(Z_0 v)$. In a homogeneous dielectric the speed is fixed by material properties, $v = c/\sqrt{\varepsilon_r}$, so delay per unit length is $\sqrt{\varepsilon_r}/c$. Converting metres to millimetres and seconds to nanoseconds produces the constant 3.3356.

For a microstrip the field is partly in air, so the effective constant is a weighted mixture, and the empirical expression above approximates that weighting. The important consequence is that a microstrip and a stripline of the same physical length do not have the same delay, and a differential pair that changes layer mid-route accumulates skew unless the change is compensated.

Copper loss adds a second frequency dependence. Skin depth is

$$\delta = \sqrt{\frac{1}{\pi f \mu \sigma}},$$

which for copper at 100 MHz is about 6.6 µm. At 35 µm copper thickness the conductor is several skin depths deep, so roughness and surface treatment start to matter. Dielectric loss is described by the loss tangent, and it grows with frequency; both effects are captured by an insertion-loss specification per unit length rather than by the impedance formula.

## Fully worked example

Consider a four-layer stackup with 0.200 mm dielectric to the reference plane, 0.350 mm traces, 0.035 mm (1 oz) copper, and $\varepsilon_r = 4.20$. The microstrip impedance estimate is

$$Z_0 \approx \frac{87}{\sqrt{5.61}}\,\ln\!\left(\frac{1.196}{0.315}\right) = 36.73 \times 1.334 = 49.0\ \Omega.$$

The effective dielectric constant is $3.17$, giving a delay of $5.94$ ns/m and, for a 120 mm route, $0.713$ ns. A length mismatch of 4.00 mm on the same layer therefore costs $23.8$ ps of skew, which is small at 100 MHz and large at 3 Gb/s.

The same geometry in a symmetric stripline with total plane spacing 0.400 mm and 0.200 mm traces gives

$$Z_0 \approx \frac{60}{\sqrt{4.20}}\,\ln\!\left(\frac{1.600}{0.421}\right) = 29.28 \times 1.335 = 39.1\ \Omega,$$

so the stripline layer needs a wider trace, a thinner core, or a lower dielectric constant to reach 50 Ω. That is the design loop: choose a target impedance, choose a layer, and solve for the width the fabricator can actually hold.

## Tolerance and fabrication reality

Etch factor, plating thickness, and laminate thickness tolerances push impedance away from the nominal value. A fabricator asked for 50 Ω ± 10% will typically test a coupon and adjust width; a fabricator asked for 50 Ω ± 5% may require a specific laminate and a controlled-etch process. The designer's job is to state the target and the acceptable window, and to know which nets actually need the window. Marking every net as controlled impedance raises cost and concentrates attention where it is not needed.

Copper weight is quoted in ounces per square foot, where 1 oz corresponds to about 34.8 µm of finished copper. Inner layers are usually thinner than outer layers after plating, and a plane's current capacity depends on the copper that remains after antipads and clearances are subtracted.

## Limits

The closed-form expressions are approximations, valid over limited geometry ranges and not authoritative for a production release. They ignore solder mask, surface finish, glass-weave anisotropy, and the difference between modelled and as-built dielectric thickness. This module does not certify an impedance target, does not replace a fabricator stackup drawing, and does not cover high-frequency laminates, flexible substrates, or metal-core boards.

## References

Link-only references; no source prose, figures, problems or data are imported:

- `pcbdf-ucamco-gerber` — Ucamco, Gerber layer format resources (fabrication data conventions). https://www.ucamco.com/en/gerber
- `pcbdf-ipc-standards` — IPC, standards body for printed board design, fabrication and assembly. https://www.ipc.org/
- `pcbdf-kicad-docs` — KiCad EDA documentation (stackup and impedance-controlled routing workflow). https://docs.kicad.org/
