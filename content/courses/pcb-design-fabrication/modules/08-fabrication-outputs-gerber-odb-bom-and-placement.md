# Fabrication Outputs: Gerber, ODB++, Drill, BOM and Pick-and-Place

**Course:** PCB Design, Fabrication and Hardware Bring-Up (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with teaching values.

The fabrication release is the moment the design leaves the designer's control. What the fabricator and assembly house receive is not the schematic, not the layout database, and not the intent; it is a set of files that must be unambiguous without the designer present. Most first-run problems are not electrical: they are a missing layer, a wrong drill unit, a rotated part, a BOM line without a manufacturer part number, or a pick-and-place file whose origin does not match the assembly drawing. This module treats the release package as an information product with its own completeness and consistency arithmetic.

## What each output means

Gerber is a photoplot format: one file per layer describing apertures and flashes, plus draws for traces and regions. Modern practice uses the X2 extension, which attaches object attributes such as net names and component references, and it is worth insisting on because those attributes let the fabricator and the assembly house cross-check the design against the netlist. ODB++ is a single archive that carries the layer stackup, drill data, netlist, and component data in one container; some fabricators prefer it because it reduces ambiguity about layer order and drill mapping.

The drill file is separate and carries its own unit and format conventions. A drill file interpreted in the wrong units produces holes a factor of 25.4 too large or too small, which is a spectacular and common failure. The fabrication drawing carries the stackup, impedance targets, surface finish, mask and silkscreen colours, board thickness and tolerance, and any notes the files cannot express.

For assembly, the bill of materials pairs each reference designator with a manufacturer part number, a description, a quantity, and a preferred supplier. The pick-and-place or centroid file gives each component's position, rotation, and side. Both must reference the same design revision, and the centroid origin must match the assembly drawing's origin, or every part shifts by a constant offset.

## Release arithmetic: quantity, minimum order, and cost

Assembly cost arithmetic is unglamorous and decisive. For a build of $N$ boards, the required quantity of a part is the per-board usage times $N$; the ordered quantity is that requirement rounded up to the supplier's minimum order quantity or its order multiple:

$$Q_{\text{order}} = \left\lceil \frac{u\,N}{M} \right\rceil M, \qquad C_{\text{line}} = Q_{\text{order}}\,p,$$

where $u$ is per-board usage, $M$ is the order multiple, and $p$ is unit price. Extended line costs summed over the BOM give the purchased material cost, and dividing by $N$ gives the per-board material cost. That per-board number is not the board cost, because it ignores attrition, spares, setup, and labour, but it is the number that reveals whether a design is dominated by one expensive part.

Copper thickness conversions belong here too, because fabrication drawings mix units. One ounce of copper per square foot corresponds to about 34.8 µm of finished thickness, so 2 oz is about 69.6 µm. A drawing that specifies "2 oz" while the stackup table says 0.070 mm is consistent; one that says 35 µm is not.

## Derivation

The rounding relation follows from the supplier's constraint: orders must be an integer multiple of $M$ and at least $M$. The smallest multiple that covers the requirement is the ceiling of the requirement divided by $M$, multiplied by $M$. If the supplier instead imposes a hard minimum with no multiple, the order is $\max(M, uN)$. The distinction matters when a part has a 1000-piece minimum but sells in 100-piece increments.

Coordinate resolution follows the same logic. A Gerber file declares its format as integer and decimal digit counts, for example 4.6 in millimetres, meaning six decimal digits of a millimetre. Multiplying the resolution by the coordinate range gives the numeric range the format can represent; choosing too few decimal digits quantises the geometry and rounds pad edges, while too many wastes file size. The dual-unit risk is handled by declaring units explicitly in the file and repeating them in the fabrication drawing.

## Fully worked example

A build of 250 boards uses three critical lines. Line A is used twice per board at $0.0420 each with a 500-piece order multiple, so the requirement is 500 and the order is 500 pieces costing $21.00. Line B is used once per board at $0.3800 with a 100-piece multiple, so the requirement is 250 and the order rounds to 300 pieces costing $114.00. Line C is used four times per board at $0.0075 with a 1000-piece multiple, so the requirement is 1000 and the order is 1000 pieces costing $7.50.

The purchased material total is

$$C_{\text{total}} = 21.00 + 114.00 + 7.50 = 142.50,$$

and the per-board material cost is $142.50/250 = 0.57$ per board. Line B alone is 80% of the material cost, which is exactly the kind of fact a design review should see before a prototype order is placed.

The drill file declares 4.6 format in millimetres, so the least significant digit is one nanometre and the declared range comfortably covers a 300 mm board. If the same file were re-exported in inches without updating the drawing, every hole and pad would be misread by a factor of 25.4, and the board would be scrap.

## Consistency checks before release

A useful release checklist is short and mechanical: every copper layer has a matching mask and silkscreen layer where needed; the drill file unit matches the drawing; the board outline is a closed contour on exactly one layer; the BOM and centroid files reference the same revision; every BOM line has a manufacturer part number and a populated/unpopulated status; every reference designator appears exactly once across the two files; and the impedance table names the nets it governs.

The last item deserves emphasis. A stackup drawing that says "50 Ω ± 10%" without naming nets gives the fabricator nothing to test against, and a design whose critical nets are not named in the release cannot be verified after fabrication. Naming the nets is free and turns an aspiration into a specification.

## Limits

This module describes output formats and release arithmetic at a teaching level. It does not provide a complete fabrication or assembly specification, does not interpret a specific fabricator's requirements, and does not cover panelisation, impedance coupon design, or stencil fabrication. Format details evolve; the Gerber specification and the fabricator's own documentation are authoritative. Nothing here certifies a design for production.

## References

Link-only references; no source prose, figures, problems or data are imported:

- `pcbdf-ucamco-gerber` — Ucamco, Gerber layer format specification resources. https://www.ucamco.com/en/gerber
- `pcbdf-kicad-docs` — KiCad EDA documentation (plot, drill and BOM/centroid export). https://docs.kicad.org/
- `pcbdf-ipc-standards` — IPC, printed board fabrication and assembly standards body. https://www.ipc.org/
