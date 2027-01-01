# PCB Bring-Up Audit Project Guide (Optional, Ungraded)

**Course:** PCB Design, Fabrication and Hardware Bring-Up (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic project guide. The board, candidates and measurements are teaching values, not hardware data.

This guide supports the optional, ungraded project for the course: a **multi-constraint bring-up audit** of a synthetic four-layer controller board. The project asks you to reconcile one board revision against five independent screens — power-distribution impedance, annular ring, length-matching skew, junction temperature, and connector current margin — and to write a short decision memo that reports each screen separately rather than collapsing them into one score. Nothing is graded, and the milestones are self-assessments.

## Why the audit is structured this way

A single "pass" or "fail" hides which constraint is binding. When a board fails one screen by a wide margin and passes four by a hair, the engineering decision is very different from a board that fails four and passes one. Worse, averaging screens of different physical meaning produces a number with no units and no interpretation. The audit therefore keeps five separate quantities, each with its own units, threshold, and evidence trail.

The five screens are deliberately chosen to span the course. PDN impedance tests module 5 and depends on stackup and decoupling. Annular ring tests module 6 and depends on fabrication capability. Skew tests modules 2 and 3 and depends on dielectric and routing. Junction temperature tests modules 9 and 12 and depends on packaging and enclosure. Connector margin tests module 12 and depends on derating arithmetic. A board that passes all five is not "good"; it is merely not disqualified by these five first-order checks.

## Screen definitions

For each candidate board with rail voltage $V$, allowed fractional ripple $\delta_V$, and worst transient current $I_t$,

$$Z_{\text{target}} = \frac{V\,\delta_V}{I_t},$$

and the screen passes when $Z_{\text{target}} \le 25$ mΩ, the value the course treats as the widest target a small capacitor bank can plausibly hold across the band of interest. A tighter target is harder, not easier, so a candidate that computes 36 mΩ is flagged because its transient is large relative to its ripple budget and the PDN would have to be extremely low impedance.

The annular ring screen subtracts drill and registration tolerances:

$$r_{\text{guaranteed}} = \frac{D_{\text{pad}} - D_{\text{hole}}}{2} - \delta_{\text{drill}} - \delta_{\text{reg}},$$

and passes when $r_{\text{guaranteed}} \ge 0.075$ mm. The skew screen converts length mismatch to time with $t_{pd} = 3.3356\sqrt{\varepsilon_{r,\text{eff}}}$ ns/m and passes when the skew is at most 25 ps. The thermal screen computes $T_j = T_{\text{ambient}} + P\theta_{ja}$ and passes when $T_j \le 100\ ^{\circ}\text{C}$. The connector screen derates linearly between the rated ambient and the maximum operating temperature, then requires at least 1.25 times the required current.

## Derivation

Each screen is a ratio between a computed capability and a required limit, and each has a short derivation worth writing out because the units are where candidates fail.

The PDN screen normalizes an allowed ripple voltage by the transient current. Allowing a fractional ripple $\delta_V$ on a rail $V$ gives an allowed voltage excursion $V\delta_V$; dividing by the transient current converts that excursion into a maximum source impedance. A candidate with a large transient relative to its ripple budget therefore demands a lower impedance, which is why the screen flags large $Z_{\text{target}}$ rather than small.

The ring screen is geometry with tolerances: the pad and hole are circles, so half their diameter difference is the radial copper width, and the drill and registration tolerances subtract directly because both can move the hole outward in the same direction.

The skew screen multiplies a physical length difference by the delay per unit length of the layer. Delay per unit length follows from the effective dielectric constant, so the same physical mismatch on a microstrip and a stripline layer produces different skew.

The thermal screen is a one-dimensional steady conduction result: junction temperature equals ambient plus the product of dissipated power and the series thermal resistance from junction to ambient.

The connector screen interpolates between the rated ambient and the maximum operating temperature, then divides the derated current by the required current. The margin ratio is the quantity that matters, because a derated current above the requirement can still be marginal at 1.05 and comfortable at 1.31.

## Milestones

**M1 — Pipeline and units.** Load the rehearsal CSV, compute all five quantities for each row, and record units and formula choices. Preserve blank cells rather than filling them with zeros, and state the skip rule for any missing input.

**M2 — Rehearsal reconciliation.** Reproduce the two rehearsal candidates and compare your arithmetic with the worked example below. Explain each failure in physical terms rather than restating the threshold.

**M3 — Candidate screening.** Screen the four project candidates, report each screen separately, and identify which constraint binds each candidate. Do not average.

**M4 — Sensitivity.** Perturb the two inputs you consider least certain by ±20% and report which conclusions change. If a conclusion flips, say so and explain which measurement would resolve it.

**M5 — Scope and claims.** Write a decision memo that states what the audit does and does not establish, names the excluded verification steps, and avoids claiming production readiness, compliance, or safety.

## Fully worked example

Candidate R1 has a 1.20 V rail, 3.0% allowed ripple, and a 1.50 A transient, so $Z_{\text{target}} = 1.20\times0.030/1.50 = 24.0$ mΩ, which passes the 25 mΩ feasibility screen with only 1 mΩ of room. Its 0.65 mm pad on a 0.30 mm hole with 0.050 mm drill tolerance and 0.025 mm registration gives a guaranteed ring of $0.175 - 0.075 = 0.100$ mm, passing. A 2.50 mm length mismatch at $\varepsilon_{r,\text{eff}} = 4.00$ gives $t_{pd} = 6.671$ ns/m and skew $= 16.7$ ps, passing. A 1.10 W dissipation with $\theta_{ja} = 45$ K/W at 25 °C gives $T_j = 74.5\ ^{\circ}\text{C}$, passing. A connector rated 3.0 A at 25 °C to 105 °C maximum, used at 70 °C for 1.00 A, derates to 1.31 A for a margin of 1.31, passing. R1 therefore clears all five screens, which means only that no first-order screen disqualifies it.

Candidate R2 keeps the same structure but a 4.00 mm mismatch at $\varepsilon_{r,\text{eff}} = 4.20$ produces 41.0 ps of skew, and 1.80 W at 55 K/W in 30 °C air produces 129 °C. Both screens fail; the PDN, ring and connector screens pass. The correct statement is "R2 fails skew and thermal", not "R2 scores 60%".

## Data and worked records

The rehearsal table is served at `/api/v1/courses/pcb-design-fabrication/resources/assignments/bring-up-audit-rehearsal.csv` and the candidate table at `/api/v1/courses/pcb-design-fabrication/resources/assignments/bring-up-audit-candidates.csv`. Every row is synthetic-original and every threshold is a teaching value chosen for the exercise; none is a fabrication or compliance specification.

## Limits

This project does not fabricate, assemble, power, or measure hardware. It does not qualify a design for production, certify electromagnetic compatibility, or establish electrical safety. The screens are first-order and deliberately incomplete; passing them is necessary for the exercise and not sufficient for any real release. Workload remains unmeasured, review is absent, and the project awards no points or credit.

## References

Link-only references; no source prose, figures, problems or data are imported:

- `pcbdf-ipc-standards` — IPC, printed board design, fabrication and assembly standards body. https://www.ipc.org/
- `pcbdf-kicad-docs` — KiCad EDA documentation. https://docs.kicad.org/
- `pcbdf-ucamco-gerber` — Ucamco, Gerber layer format resources. https://www.ucamco.com/en/gerber
