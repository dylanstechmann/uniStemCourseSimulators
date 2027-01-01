# Automation and Plate-Based Practice

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish competency, validate a liquid handler or authorize an automated clinical workflow. No physical wet-lab execution is claimed.

Automation makes molecular work more reproducible only when the method is understood well enough to be specified. A liquid handler executes volumes, positions and timings; it does not know which sample is which, whether a tip is contaminated or whether a reagent has expired. Plate-based practice therefore combines mechanical precision with plate maps, reagent tracking, verification and recovery plans.

## Learning objectives

By the end of this lesson you should be able to:

1. Calculate master-mix volumes with overage and dead volume for a multi-well plate.
2. Calculate the volumes needed to normalise libraries or samples to a target concentration.
3. Design a plate map that keeps controls, samples and blanks traceable.
4. Identify carry-over, tip-reuse, evaporation and edge-effect risks in an automated workflow.
5. Evaluate a synthetic plate run and specify a verification or repeat action.

## Master mixes and dead volume

A master mix is prepared for the number of reactions plus an overage for pipetting loss. The overage is not optional on a robot: dead volume, priming volume and tip-to-tip variation all consume reagent. If a plate has **96** wells, each reaction uses **20 µL** of master mix, the overage is **10%** and the dead volume is **150 µL**, the total is

$$
96 \times 20 \times 1.10 + 150 = 2112 + 150 = 2262\ \mu\text{L}.
$$

The formula generalises to $n v (1+o) + v_{\text{dead}}$, where $n$ is the number of reactions, $v$ is the volume per reaction, $o$ is the fractional overage and $v_{\text{dead}}$ is the instrument's dead volume. The overage and dead volume are method-specific; they must be measured or taken from the instrument's validated specification.

## Normalisation

Normalisation adjusts the concentration of each sample to a common target. For a target concentration $C_t$, target volume $V_t$ and stock concentration $C_s$, the stock volume is $V_s = C_t V_t / C_s$, and the diluent volume is $V_t - V_s$. If the stock is more dilute than the target, the sample cannot be normalised by dilution alone; it must be concentrated or the target must be lowered.

Plate normalisation is a common source of error because the calculation is simple and the execution is repetitive. A single transposed well or a skipped sample can shift every downstream comparison. Barcodes, plate maps and a pre-run check reduce the risk.

## Plate maps and controls

A plate map assigns every well a role: sample, calibrator, positive control, negative control, no-template control, blank or empty. The map should be generated before the run, stored with the run file and checked against the physical plate. Controls should be placed so that a positional artefact does not mimic a control failure.

Carry-over is a particular risk when a robot reuses tips or when a wash step is incomplete. A wash that is adequate for one reagent may be inadequate for another. Tip reuse, if allowed at all, must be validated for the specific method and must not cross a high-concentration sample into a low-concentration one.

## Evaporation and edge effects

Small volumes in outer wells can evaporate more than inner wells, changing concentration and assay kinetics. Plate seals, lid temperature, humidity and the time between dispensing and reading all matter. An edge effect can appear as a position-dependent bias; randomising samples across the plate can help distinguish a biological effect from a positional artefact.

## Fully worked example

A **96-well** plate uses **20 µL** of master mix per well, a **10%** overage and a **150 µL** dead volume. The total is $96 \times 20 \times 1.10 + 150 = 2262\ \mu\text{L}$. If a library stock is **20 nM** and the target is **4 nM** in a final volume of **50 µL**, the stock volume is $V_s = (4 \times 50)/20 = 10\ \mu\text{L}$ and the diluent is $50 - 10 = 40\ \mu\text{L}$. If the stock were **2 nM**, the same target would require 100 µL of stock, which exceeds the 50 µL final volume; the target must be lowered or the library concentrated.

## Common mistakes

- Preparing exactly the required volume and ignoring dead volume.
- Normalising a sample whose stock concentration is below the target.
- Reusing tips across high- and low-concentration samples without validation.
- Placing controls only in edge wells and mistaking evaporation for a control failure.
- Changing the plate map after the run without documenting it.
- Treating a robot's volume setting as a validated dispense volume.

## Limits

The plate sizes, volumes, overages and concentrations are synthetic teaching values. This lesson does not validate a liquid handler, a plate reader or an automated method, and it does not provide a real plate map or dispense verification. Real automation follows the instrument's instructions, the method validation and the laboratory's quality system. Lesson 13 integrates automation with the full workflow audit.

## Sources

Illumina's NGS library-preparation overview and Thermo Fisher's DNA sequencing library-preparation page are link-only references for library normalisation and automation. NIST/SEMATECH's e-Handbook is a link-only reference for measurement variation and control concepts. No source text, table, figure or protocol is reproduced.
