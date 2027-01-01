# Footprint and Library Management: Land Patterns That Survive Assembly

**Course:** PCB Design, Fabrication and Hardware Bring-Up (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with teaching values.

A footprint is a manufacturing contract disguised as a drawing. It asserts where copper, mask, paste, and silkscreen must be so that a specific package can be placed, soldered, inspected, and reworked. When a footprint is wrong, nothing downstream can compensate: the placement machine puts the part where the file says, the stencil deposits paste where the file says, and the reflow oven does not know that the pad is 0.15 mm short. Library management is therefore a quality system problem, and this module treats it with the arithmetic that makes land patterns defensible.

## What a land pattern contains

A complete land pattern has four layers of information. The copper pads define the solderable area and the thermal path. The solder mask openings define where mask must be removed; they are usually larger than the pads by a mask expansion chosen to prevent mask encroachment on the joint. The paste apertures define where the stencil deposits solder paste; they are usually smaller than the pads to control volume and reduce bridging. The silkscreen and assembly outlines define where the part sits and where a human or machine should look, and the courtyard defines the keep-out area that prevents parts from colliding.

Each of those four is a separate decision with its own tolerance, and each can be wrong independently. A common failure is a footprint copied from a vendor library with correct copper and an incorrect paste aperture, which produces either too little paste and an open joint or too much paste and bridging.

## Land pattern dimensions

For a gull-wing or leaded part, the pad length is built from the lead contact length plus toe and heel extensions:

$$L_{\text{pad}} = L_{\text{lead}} + e_{\text{toe}} + e_{\text{heel}}.$$

The extensions exist for three reasons: to allow solder fillet formation, to absorb placement tolerance, and to provide a heat path for the iron during hand rework. Too small an extension produces a weak fillet; too large an extension lets the part float and increases bridging risk between adjacent pads.

For a two-terminal chip component, the pad-to-pad spacing is set by the package terminal spacing plus a small inward or outward adjustment, and the pad width is set by the terminal width plus a small allowance. Density levels formalise this: a high-density level shrinks the extensions for compact boards, a nominal level is a general-purpose compromise, and a low-density level grows them for hand assembly and rework. Choosing a density level is a statement about the assembly process, not a cosmetic preference.

## Stencil apertures and area ratio

Solder paste release from a stencil aperture is governed by the area ratio

$$\text{AR} = \frac{L\,W}{2\left(L + W\right)t_s},$$

where $L$ and $W$ are aperture dimensions and $t_s$ is stencil thickness. The area ratio compares the aperture area to the area of the aperture walls, and it predicts how much paste stays on the board rather than in the stencil. Practical guidance is that the area ratio should exceed about 0.66 for reliable release, with 0.60 as a stretch limit that depends on aperture finish and paste type.

For a very small aperture the only ways to raise the area ratio are to thin the stencil or to reduce the wall area by making the aperture rounder. This is why fine-pitch packages drive stencil thickness down to 0.10 mm or 0.08 mm, and why paste apertures for thermal pads are often segmented into an array of smaller openings with a deliberate paste coverage fraction rather than one large opening.

## Derivation

The area ratio follows from a force balance during stencil separation. Paste adheres to the aperture walls and to the pad; the pad-side adhesion scales with aperture area, and the wall-side adhesion scales with wall area. Their ratio predicts which surface wins when the stencil lifts. The wall area is the perimeter times thickness, so

$$\frac{A_{\text{aperture}}}{A_{\text{wall}}} = \frac{L W}{2(L+W)t_s}.$$

For a square aperture of side $s$, the ratio reduces to $s/(4t_s)$, so halving the aperture side halves the area ratio, while halving the stencil thickness restores it. This explains the entire direction of fine-pitch stencil design in one line.

Paste volume is the aperture area times thickness times a release efficiency. A paste coverage fraction $c$ on a large thermal pad gives volume $V = c\,A_{\text{pad}}\,t_s$, and the coverage fraction is chosen so that the reflowed joint has enough voiding margin and enough thermal contact without floating the part.

## Fully worked example

A small outline package has a 0.45 mm by 0.25 mm paste aperture on a 0.120 mm stencil. The area ratio is

$$\text{AR} = \frac{0.45 \times 0.25}{2\left(0.45 + 0.25\right)\times 0.120} = \frac{0.1125}{0.168} = 0.670,$$

which just clears the 0.66 guideline. Halving the stencil thickness to 0.060 mm would raise the area ratio to 1.34 but would also halve the paste volume and risk insufficient joint volume on larger pads, so a mixed stencil with stepped thickness or a different aperture geometry is usually the better answer.

A leaded part with a 0.60 mm lead contact length, 0.25 mm toe extension, and 0.15 mm heel extension requires a pad length of 1.00 mm. If the assembly house asks for extra heel for rework access, the pad grows to 1.15 mm and the courtyard must grow with it; a courtyard that is not updated is a collision waiting for the next revision.

## Library governance

A library is a controlled document set. Each part needs a unique identifier, a datasheet revision reference, a footprint drawing with dimensions, a verification record, and a change history. Verification should include a printed-and-measured check, a comparison against the datasheet recommended land pattern, and a placement test on a real assembly if the part is critical. The cheap version, eyeballing a footprint on screen, catches almost nothing.

The most common library defects are mirrored pin numbering, incorrect pad numbering versus the schematic symbol, missing paste apertures, paste apertures on pads that should not have them, and courtyards that overlap. A naming convention that encodes package, pin count, and density level makes these defects visible in a directory listing, and a rule that forbids editing a library part in place, forcing a new revision, keeps old boards reproducible.

## Limits

This module gives teaching-level land pattern arithmetic, not qualified IPC land patterns. Actual dimensions must come from the component datasheet and the chosen density level, and the assembly house's process capability supersedes general guidance. It does not cover micro-BGA, press-fit, castellated, or flex assemblies, and it does not certify an assembly process.

## References

Link-only references; no source prose, figures, problems or data are imported:

- `pcbdf-kicad-docs` — KiCad EDA documentation (footprint libraries and the footprint editor). https://docs.kicad.org/
- `pcbdf-ipc-standards` — IPC, standards body for land patterns and assembly. https://www.ipc.org/
- `pcbdf-ucamco-gerber` — Ucamco, Gerber layer format resources. https://www.ucamco.com/en/gerber
