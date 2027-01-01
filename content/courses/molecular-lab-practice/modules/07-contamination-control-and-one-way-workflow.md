# Contamination Control and One-Way Workflow

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish competency or authorize a clinical result. No physical wet-lab execution is claimed.

Amplification is its own contamination source. A single PCR can produce on the order of a billion copies of a target, and a microscopic aerosol can carry many thousands of them into a reagent, a pipette or a tube. Once amplicon contamination is established, it can persist in the laboratory environment and produce false positives for months. Contamination control is therefore a design property of the laboratory workflow, not a cleanup step performed after a suspicious result.

## Learning objectives

By the end of this lesson you should be able to:

1. Explain pre- and post-amplification contamination routes and the purpose of a unidirectional workflow.
2. Describe how dUTP/UNG, physical separation, dedicated equipment and decontamination reduce carry-over.
3. Interpret no-template controls and environmental monitoring results.
4. Calculate the dilution of a carry-over event and the working concentration of a disinfectant.
5. Trace a synthetic contamination event to a likely source and specify the containment action.

## Routes and barriers

Contamination can enter through the sample, the reagents, the environment, the equipment or the operator. The highest-risk route in a PCR laboratory is previously amplified product. Aerosols form when tubes are opened, when pipettes are ejected, when caps are snapped and when liquid is vortexed. The amplicon does not need to be visible; a few molecules are enough to seed the next reaction.

A unidirectional workflow separates pre-amplification activities (reagent preparation, sample processing, master-mix assembly) from post-amplification activities (product analysis, gel loading, sequencing cleanup). Movement should be from clean to dirty, never back. Dedicated pipettes, tips, tube racks and lab coats reduce transfer. A physically separate room is stronger than a separated bench, and a closed real-time system is stronger than opening tubes after amplification.

## Chemical and enzymatic controls

dUTP/UNG systems replace thymine with uracil in amplified products and treat subsequent reactions with uracil-DNA glycosylase. UNG removes uracil from carry-over product, and the resulting abasic sites are degraded or blocked before the next amplification. The enzyme must be inactivated before the new target is amplified, and the system must be validated for the assay's cycling conditions. UNG is not a universal steriliser and can be less effective on GC-rich or uracil-poor products.

Hypochlorite, ultraviolet light and surface decontamination can reduce environmental amplicon load, but they are not substitutes for workflow design. Bleach is used at a defined working concentration and contact time; it corrodes some equipment and must be prepared fresh. UV is surface-dependent and can be blocked by dirt or shadowing. No single decontamination method reaches every surface.

## Controls and monitoring

A no-template control (NTC) is the primary sentinel. It should be processed through the same extraction and amplification steps as a sample, preferably with a synthetic template or carrier that mimics the sample matrix. A positive NTC invalidates the run until the source is found. Environmental swabs, reagent lots and equipment can be monitored, but a negative swab does not prove the absence of contamination.

A positive sample result is not evidence that the NTC is adequate. The controls must be interpreted before the sample result, and the laboratory must have a predefined rule for rejecting a run when a control fails.

## Dilution arithmetic

For an initial concentration $C_0$, a transfer volume $V_t$ into a buffer volume $V_b$, and an aliquot volume $V_a$, the first dilution and the aliquot amount are

$$
C_1 = C_0 \frac{V_t}{V_b}, \qquad n_{\text{aliquot}} = C_1 V_a,
$$

with consistent volume units. The equation shows why a small droplet can still deliver thousands of copies: the concentration falls with the transfer volume, but the aliquot multiplies it back by the volume transferred into the next reaction.

## Fully worked example

A tube contains **$10^{9}$ copies/mL** of amplicon. A **1 µL** droplet is transferred into **1 mL** of buffer, then a **10 µL** aliquot of that buffer is added to a reaction. The first transfer gives $10^{9} \times (1/1000) = 10^{6}$ copies/mL, and the 10 µL aliquot adds $10^{6} \times (10/1000) = 10^{4}$ copies. A tenfold dilution series would need four steps to bring that aliquot below 1 copy. This is why a contamination event is treated as a workflow failure, not as a minor spill.

To prepare **500 mL** of **0.5%** hypochlorite from a **5%** stock, use $C_1V_1 = C_2V_2$: $V_1 = (0.5 \times 500)/5 = 50$ mL of stock, plus 450 mL of water. The numbers are teaching values; the actual disinfectant, concentration and contact time must follow the product label and the institutional procedure.

## Common mistakes

- Moving a pipette or rack from the post-amplification area back into the clean area.
- Opening amplified tubes near the master-mix bench.
- Treating a positive NTC as a minor anomaly because the samples looked plausible.
- Using UNG without validating its inactivation and compatibility with the assay.
- Relying on UV or bleach instead of separating workflows.
- Assuming a negative environmental swab proves the laboratory is clean.

## Limits

All copy numbers, volumes, concentrations and decontamination values are synthetic teaching examples. This lesson does not authorize a real decontamination, specify a validated UNG protocol or establish a clinical containment procedure. Real work follows the laboratory's biosafety manual, the assay instructions and the applicable regulations. Lesson 9 develops biosafety and sample handling, and Lesson 11 develops failure analysis when contamination is suspected but not proven.

## Sources

Aslanzadeh's review of PCR carry-over contamination is a link-only reference for amplicon sources and preventive measures. The MIQE guidelines are a link-only reference for no-template and no-reverse-transcriptase control reporting. MIT OpenCourseWare 7.002, Spring 2025 edition, is a link-only comparator for laboratory workflow. No source text, table or figure is reproduced.
