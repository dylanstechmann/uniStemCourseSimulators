# Patch clamp and channel-state models: configurations, series-resistance evidence, gating currents and multi-state gating

Earlier lessons supplied conductance, driving-force and patch-charging foundations. This lesson turns those ideas into measurement: patch configurations, recording artifacts, one channel versus a population, and minimal gating models. A macroscopic current cannot choose a mechanism by itself. Inputs are invented.

The [MIT OCW 6.021J Quantitative Physiology: Cells and Tissues (Fall 2004) readings](https://ocw.mit.edu/courses/6-021j-quantitative-physiology-cells-and-tissues-fall-2004/pages/readings/) place voltage clamp and channel gating after membrane and cable foundations; its [assignments](https://ocw.mit.edu/courses/6-021j-quantitative-physiology-cells-and-tissues-fall-2004/pages/assignments/) and [tools](https://ocw.mit.edu/courses/6-021j-quantitative-physiology-cells-and-tissues-fall-2004/pages/tools/) are problem-set and calculation resources. Recording evidence comes from linked papers; these are link-only comparators. The [voltage-gated conductance lesson](16-voltage-gated-conductances-and-the-hodgkin-huxley-action-potential.md) is the prerequisite; the [excitable-cells](02-excitable-cells-and-electrophysiology.md), [membrane-potential](09-membrane-potential-nernst-and-ghk.md) and [passive-membrane](15-passive-membrane-and-cable-properties.md) lessons supply the conventions. Outward current is positive throughout; currents and the I_m R_s drops they cause are signed consistently.

## Learning objectives

By the end of this lesson, you should be able to:

1. Distinguish cell-attached, whole-cell, inside-out, outside-out and perforated-patch configurations by which membrane face is exposed, whether cytosol is retained, and what measurement each supports.
2. Compute seal leak, signed series-resistance drop and clamp time constant, and explain artifact checks and the limits of compensation.
3. Compute steady occupancy, relaxation time and unitary or macroscopic current for two-state and small multi-state gating models, and relate them to the independent gates of the Hodgkin–Huxley model.
4. Explain gating currents and why macroscopic currents underdetermine channel topology, then select single-channel, gating-current or state-dependent evidence for a proposed mechanism.

## Configurations expose different faces

A patch pipette seals a small membrane area ([Neher & Sakmann 1976](https://doi.org/10.1038/260799a0)). Seal resistance R_seal separates pipette interior from bath; a high value confines current to the patch. Configurations differ in which face meets each side and whether cytosol remains. Configuration terms follow [Hamill et al. 1981](https://doi.org/10.1007/BF00656997).

| Configuration | Membrane face at bath | Membrane face at pipette | Cytosol retained? | Measurement supported |
| --- | --- | --- | --- | --- |
| Cell-attached | Extracellular | Extracellular | Yes; the cell stays intact | Unitary currents in native membrane, with cell potential added to the command |
| Whole-cell | Extracellular | Intracellular after rupture | No; pipette solution dialyzes the cell | Macroscopic currents, voltage clamp, rapid intracellular perfusion |
| Inside-out | Cytoplasmic | Extracellular | No; the bath becomes the cytoplasmic side | Unitary currents with cytosolic-side solutions and modulators |
| Outside-out | Extracellular | Cytoplasmic | No; the pipette interior is the cytoplasmic side | Unitary currents with extracellular-side drugs or ions |
| Perforated-patch | Extracellular | Cytoplasmic via pores | Yes, largely | Macroscopic currents while diffusible cytosolic factors are largely preserved |

No configuration is best: preservation, control, sided access and dialysis trade off; a channel claim needs the configuration.

## Seal, leak and subtraction

A finite seal lets current bypass the membrane: 60 mV across 2.0 GΩ drives 60 mV / 2.0 GΩ = **30.0 pA** of leak. Leak can exceed a single channel's current and is measured with a step opening few channels, then subtracted using blank sweeps, opposite-polarity pulses or P/N. Subtraction assumes a linear, stable leak; a changing seal or a channel-opening pulse leaves residual. Report seal resistance and show unsubtracted traces.

## Access resistance, voltage error and what to report

The pipette, access path and cytosol form a series resistance R_access, often written R_s; patch current develops a signed voltage drop I_m R_s, so V_m = V_cmd − I_m R_s. At a −100 mV command with an inward peak I_m = −800 pA through R_s = 12 MΩ, the drop is I_m R_s = −9.60 mV and the actual potential is V_m = −100 − (−9.60) = **−90.4 mV**, a +9.60 mV deviation from command. At 160 pA inward, I_m = −160 pA, the drop is −1.92 mV, and V_m is **−98.1 mV**.

R_s and C_m form an RC filter with τ = R_s C_m. Large R_s slows the clamp and enlarges the error. Compensation subtracts part of the I_m R_s error, but too much rings and residual R_s remains.

A minimal record reports R_seal and leak handling; R_pipette and R_s, with compensation and residual; C_m, filter and sampling; junction potential and correction; temperature, solutions and block; and cell or patch number. Junction potentials shift voltage; filtering must preserve the transient.

## One channel and a population

A unitary current is one open channel's current:

**i = γ (V_m − E_rev),**

where γ is conductance and E_rev reversal. At 20 pS and 70 mV from reversal, the current is 20 pS × 70 mV = **1.40 pA**; sign follows driving force. A macroscopic current is the population average:

**I = N P_open γ (V_m − E_rev),**

where N is channel number and P_open the open fraction. With 2,000 channels, 5.0% open, 20 pS and 70 mV inward, I = 2,000 × 0.050 × 20 pS × (−70 mV) = **−1.40 × 10² pA**, in scientific notation with three significant figures. Population current smooths openings by averaging many channels. A unitary record shows substates, bursts and dwell times; a macroscopic record gives averages and pharmacology but hides individual channels.

## A two-state gate

Lesson 16 introduced this gate as recall; here you extend it to three states and the HH contrast. The simplest scheme is closed C and open O:

**C ⇌ O, with opening rate α and closing rate β.**

If P is the open fraction, dP/dt = α(1 − P) − βP. At steady state the fluxes balance, so

**P_open = α/(α + β), and τ = 1/(α + β).**

With α = 0.40 ms⁻¹ and β = 0.60 ms⁻¹, P_open = 0.40/1.00 = **0.400** and τ = 1/1.00 = **1.00 ms**. After a step, occupancy approaches 0.400 with a 1.00 ms time constant. Doubling both rates leaves occupancy unchanged but halves τ.

## Independent Hodgkin–Huxley gates versus small state models

The Hodgkin–Huxley model multiplies independent gates: g_K = ḡ_K n⁴ and g_Na = ḡ_Na m³h. Each gate obeys its own first-order equation and has no memory of the others. A small Markov chain instead names states and allowed transitions. For C1 ⇌ C2 ⇌ O with rates 2.0 and 1.0 s⁻¹ on the first step and 3.0 and 1.0 s⁻¹ on the second, steady state gives C2 = 2 C1 and O = 3 C2 = 6 C1. The normalized occupancies are **1:2:6**, so C1 = 0.111, C2 = 0.222 and O = 0.667; **P_open = 0.667**. Occupancies sum to one.

The HH powers are a compact approximation, not a literal four-subunit mechanism. A Markov model can represent sequential activation, inactivation from a state, or a blocked state. It can collapse to HH-like behaviour when transitions are fast and independent. Occupancy at one voltage is therefore weak evidence: different connectivities and rates can match that fraction.

## Gating currents

Voltage sensors carry charge as they move, producing a small transient **gating current** even when no ion passes the pore ([Armstrong & Bezanilla 1974](https://doi.org/10.1085/jgp.63.5.533); [Bezanilla 2000](https://doi.org/10.1152/physrev.2000.80.2.555)). Block ionic current with tetrodotoxin and tetraethylammonium or impermeant ions, and subtract the linear capacitive transient with control pulses. The remainder's integral is gating charge Q = ∫I_g dt: its time course reports when charge moves and its integral how much. Both depend on subtraction, R_s and C_m, so gating-current work needs the same reporting. A gating current is not ionic and does not identify the conducting state.

## Evidence that can separate topologies

Many schemes fit one activation curve, so distinguishing mechanisms needs structured evidence:

- **Single-channel dwell times.** Multi-component open or closed dwell distributions, with bursts separated from gaps, constrain connectivity and rates ([Colquhoun & Hawkes 1982](https://doi.org/10.1098/rstb.1982.0156)).
- **Gating-current time course and total charge.** Charge moved before opening, or returned without ionic current, separates sensor movement from conduction.
- **State-dependent block.** An open-state blocker produces use-dependent loss of current and characteristic recovery; a pure closed-state blocker gives weaker or no classic use dependence at that step.
- **Ion substitution and permeation measurements.** These identify the conducting pathway, but a reversal potential alone does not choose a gating topology.

A defensible claim uses the weakest discriminating evidence and says which alternatives remain.

## Common mistakes

- Calling a patch "inside-out" without checking which face the bath touches.
- Treating R_s as membrane resistance or reporting command voltage as membrane voltage.
- Forgetting that whole-cell dialysis removes cytosolic factors, or that perforated patches trade access for preservation.
- Dividing by R_seal in ohms while using pA, or dropping an I_m sign.
- Reporting a macroscopic current as unitary, or multiplying by N without stating N.
- Using α + β instead of 1/(α + β) for τ, treating occupancy as proof of connectivity, or measuring gating current without block and subtraction.

## Worked example: clamp fidelity and settling

**Problem.** A whole-cell clamp steps from rest to −100 mV with R_s = 12 MΩ and C_m = 40 pF. The peak inward current is I_m = −800 pA. Find τ, the signed I_m R_s drop, V_m at the peak, and the values when I_m has fallen to −160 pA.

**Step 1.** τ = R_s C_m = 12 × 10⁶ Ω × 40 × 10⁻¹² F = 4.80 × 10⁻⁴ s = **0.480 ms**. About five time constants, 2.4 ms, are needed to settle.

**Step 2.** I_m R_s = −800 × 10⁻¹² A × 12 × 10⁶ Ω = −9.60 × 10⁻³ V = **−9.60 mV**. Then V_m = V_cmd − I_m R_s = −100 − (−9.60) = **−90.4 mV**, a +9.60 mV deviation from command.

**Step 3.** At I_m = −160 pA the drop is −1.92 mV and V_m = **−98.1 mV**. The deviation shrinks with current but never vanishes while current flows. Compensation reduces the apparent error; residual R_s and settling time must still be reported.

## Worked example: occupancy in a three-state chain

**Problem.** For C1 ⇌ C2 ⇌ O with forward rates 2.0 and 3.0 s⁻¹ and reverse rates 1.0 and 1.0 s⁻¹, find the steady occupancies and P_open.

**Step 1.** At steady state on the first step, 2.0 C1 = 1.0 C2, so C2 = 2 C1.

**Step 2.** On the second step, 3.0 C2 = 1.0 O, so O = 3 C2 = 6 C1.

**Step 3.** The total is C1 + 2 C1 + 6 C1 = 9 C1, giving **C1 = 0.111, C2 = 0.222, O = 0.667**, and **P_open = 0.667**. These occupancies describe this chain only; another topology can match P_open at one voltage.

## Limits of this lesson

Inputs are invented. R_s is lumped, not a distributed cable, so RC ignores spatial gradients. Two- and three-state solutions assume fixed rates, no cooperativity and instantaneous solution changes. Gating currents need block and subtraction, and residual linear current can contaminate integrals. Occupancy alone does not identify a mechanism. Recording needs seal, noise and perfusion skill.

Recordings are synthetic: no clinical measurement, diagnostic threshold or treatment recommendation, with no value claimed for a person.
