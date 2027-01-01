# Design Rules, DFM/DRC and Fabricator Capability

**Course:** PCB Design, Fabrication and Hardware Bring-Up (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with teaching values.

Design rule checking is often treated as a software chore: run the checker, clear the errors, send the files. The errors it clears are only the ones the rules describe, and the rules describe what the fabricator promised, not what physics requires. A board can pass every DRC and still be unmanufacturable at the chosen shop, or manufacturable at low yield, or reliable only until the first thermal cycle. This module treats manufacturability as a set of capability questions with numbers attached, and it develops the calculations that dominate real fabrication quotes: annular ring, minimum width and spacing, solder mask web, and the difference between nominal and guaranteed geometry.

## Capability is a process, not a number

A fabricator's capability sheet lists minimum trace width, minimum spacing, minimum drilled hole, minimum annular ring, aspect ratio, and registration tolerance. Each is a distribution, not a guarantee, and each interacts with the others. A shop that can drill a 0.20 mm hole may only guarantee a 0.10 mm annular ring on a 1.6 mm-thick board because of drill wander and layer-to-layer registration. A shop that can etch 0.10 mm traces may only do so on 0.5 oz copper, because thicker copper undercuts more.

The designer's obligation is to translate the design into the fabricator's vocabulary and to keep margin on the parameters that decide yield. Two boards with identical minimum feature sizes can have very different yield if one puts those features in a dense field and the other isolates them.

## Annular ring

For a plated through hole, the annular ring is the copper width between the drilled hole wall and the pad edge:

$$r_{\text{ann}} = \frac{D_{\text{pad}} - D_{\text{hole}}}{2}.$$

The nominal value is not the guaranteed value. Drill diameter varies within a tolerance, and layer-to-layer registration shifts the hole relative to the pad. A conservative guarantee subtracts both:

$$r_{\text{guaranteed}} = \frac{D_{\text{pad}} - D_{\text{hole}}}{2} - \delta_{\text{drill}} - \delta_{\text{reg}}.$$

If the guaranteed ring falls below the fabricator's minimum, the pad must grow, the hole must shrink, or the design must accept a lower yield. There is no third option, and the arithmetic is the whole argument.

## Solder mask and spacing

Solder mask is a photo-defined polymer. Its openings are larger than the pads by a mask expansion, and the remaining mask between two adjacent openings is the web:

$$w_{\text{web}} = p - w_{\text{pad}} - 2\,\delta_{\text{mask}},$$

for pad pitch $p$, pad width $w_{\text{pad}}$, and mask expansion $\delta_{\text{mask}}$. A web thinner than the fabricator's minimum will lift, flake, or scum, creating solder bridges. The calculation also explains why fine-pitch packages force a choice between thinner mask, a tighter expansion, or a different pad geometry.

Copper spacing is similarly a process number, and it interacts with voltage. A 0.10 mm gap may be manufacturable and still inadequate for a 60 V differential pair on a contaminated assembly. Creepage and clearance requirements for safety-critical isolation are set by standards and by pollution degree, and they are outside the scope of this module.

## Derivation

The annular ring result is pure geometry: the pad is a circle of diameter $D_{\text{pad}}$, the finished hole is a circle of diameter $D_{\text{hole}}$, and the ring is the annulus between them. Halving the difference converts diameter to radial width. The tolerance terms are worst-case additions because the drill can be at its maximum and the registration at its worst offset in the same direction; this is a conservative bound, not a statistical one.

The mask web is also geometry, but it is a one-dimensional cross-section between two openings. The mask expansion appears twice because it grows both openings toward each other. The formula assumes circular or rectangular pads on a regular pitch and ignores mask registration error, which should be added for a full worst-case treatment.

Manufacturability also has a yield dimension. If a design has $N$ independent features each with probability $p$ of being acceptable, and a board fails when any feature fails, the board yield is approximately $p^{N}$ for independent failures. Reducing one marginal feature type from 99.9% to 99.99% acceptance can matter more than adding a redundant via. This model is illustrative: real yield is correlated, and the fabricator's process data supersedes it.

## Fully worked example

A via has a 0.60 mm pad and a 0.30 mm finished hole. The nominal annular ring is

$$r_{\text{ann}} = \frac{0.60 - 0.30}{2} = 0.150\ \text{mm}.$$

The fabricator guarantees a drill tolerance of ±0.050 mm and a registration tolerance of 0.025 mm. Subtracting both gives a guaranteed ring of

$$r_{\text{guaranteed}} = 0.150 - 0.050 - 0.025 = 0.075\ \text{mm}.$$

If the shop's minimum is 0.075 mm, the design has zero margin and should be widened: a 0.65 mm pad gives 0.100 mm guaranteed, which survives normal process drift.

For a 0.50 mm pitch land pattern with 0.25 mm pads and a 0.05 mm mask expansion, the web is $0.50 - 0.25 - 0.10 = 0.15$ mm. That is comfortable for most shops. With a 0.40 mm pitch at the same pad width the web falls to 0.05 mm, which many shops cannot hold consistently, and the design should reduce the mask expansion or the pad width instead of asking for an exception.

## Working with a fabricator

A fabrication package communicates intent through more than Gerber files. It includes a stackup drawing with material and thickness, an impedance table for controlled nets, a drill table with tolerances, a solder mask and surface finish specification, a board outline with tolerances, and a note naming the standard the design follows. A fabricator who receives only copper layers will build what the files literally describe and may not tell the designer that the intended stackup is impossible.

Design reviews should also include the "what if" question: if a fabricator substitutes a laminate, what changes? Dielectric constant shifts impedance and delay; thickness shifts both and can change the mechanical fit. A design that cannot tolerate a documented substitution should say so on the drawing, and a design that can tolerate it should not demand a premium process.

## Limits

This module does not substitute for a fabricator's capability sheet, a design-for-manufacture review, or an assembly house's process qualification. The yield model is illustrative and ignores correlations. Creepage, clearance, and isolation standards are mentioned only as boundary conditions, not evaluated. No board described here is qualified for production, safety-critical use, or regulated applications.

## References

Link-only references; no source prose, figures, problems or data are imported:

- `pcbdf-ipc-standards` — IPC, standards body for printed board design, fabrication and assembly. https://www.ipc.org/
- `pcbdf-kicad-docs` — KiCad EDA documentation (design rules and DRC configuration). https://docs.kicad.org/
- `pcbdf-ucamco-gerber` — Ucamco, Gerber layer format resources. https://www.ucamco.com/en/gerber
