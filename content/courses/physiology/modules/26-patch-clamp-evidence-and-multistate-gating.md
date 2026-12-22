# Patch clamp and channel-state models: configurations, series-resistance evidence, gating currents and multi-state gating

Earlier lessons supplied conductance, driving-force, and patch-charging foundations. This lesson turns those ideas into measurement: patch configurations, recording artifacts, one channel versus a population, and minimal gating models. A macroscopic current cannot choose a mechanism by itself. Inputs are invented.

The [MIT OCW 6.021J Quantitative Physiology: Cells and Tissues (Fall 2004) readings](https://ocw.mit.edu/courses/6-021j-quantitative-physiology-cells-and-tissues-fall-2004/pages/readings/) place voltage clamp and channel gating after membrane and cable foundations; its [assignments](https://ocw.mit.edu/courses/6-021j-quantitative-physiology-cells-and-tissues-fall-2004/pages/assignments/) and [tools](https://ocw.mit.edu/courses/6-021j-quantitative-physiology-cells-and-tissues-fall-2004/pages/tools/) are problem-set and calculation resources. Recording evidence comes from linked papers; these are link-only comparators. The [voltage-gated conductance lesson](16-voltage-gated-conductances-and-the-hodgkin-huxley-action-potential.md) is the prerequisite; the [excitable-cells](02-excitable-cells-and-electrophysiology.md), [membrane-potential](09-membrane-potential-nernst-and-ghk.md) and [passive-membrane](15-passive-membrane-and-cable-properties.md) lessons supply the conventions. Outward current is positive throughout; currents and the $I_m R_s$ drops they cause are signed consistently.

## Learning objectives

By the end of this lesson, you should be able to:

1. Distinguish cell-attached, whole-cell, inside-out, outside-out and perforated-patch configurations by which membrane face is exposed, whether cytosol is retained, and what measurement each supports.
2. Compute seal leak, signed series-resistance drop and clamp time constant, and explain artifact checks and the limits of compensation.
3. Compute steady occupancy, relaxation time and unitary or macroscopic current for two-state and small multi-state gating models, and relate them to the independent gates of the Hodgkin–Huxley model.
4. Explain gating currents and why macroscopic currents underdetermine channel topology, then select single-channel, gating-current or state-dependent evidence for a proposed mechanism.

## Configurations expose different faces

A patch pipette seals a small membrane area ([Neher & Sakmann 1976](https://doi.org/10.1038/260799a0)). Seal resistance $R_{\mathrm{seal}}$ separates pipette interior from bath; a high value confines current to the patch. Configurations differ in which face meets each side and whether cytosol remains. Configuration terms follow [Hamill et al. 1981](https://doi.org/10.1007/BF00656997).

| Configuration | Membrane face at bath | Membrane face at pipette | Cytosol retained? | Measurement supported |
| --- | --- | --- | --- | --- |
| Cell-attached | Extracellular | Extracellular | Yes; the cell stays intact | Unitary currents in native membrane, with cell potential added to the command |
| Whole-cell | Extracellular | Intracellular after rupture | No; pipette solution dialyzes the cell | Macroscopic currents, voltage clamp, rapid intracellular perfusion |
| Inside-out | Cytoplasmic | Extracellular | No; the bath becomes the cytoplasmic side | Unitary currents with cytosolic-side solutions and modulators |
| Outside-out | Extracellular | Cytoplasmic | No; the pipette interior is the cytoplasmic side | Unitary currents with extracellular-side drugs or ions |
| Perforated-patch | Extracellular | Cytoplasmic via pores | Yes, largely | Macroscopic currents while diffusible cytosolic factors are largely preserved |

No configuration is best: preservation, control, sided access, and dialysis trade off; a channel claim needs the configuration.

## Seal, leak and subtraction

A finite gigaseal lets ohmic leak current bypass the membrane patch:

$$
I_{\mathrm{leak}} = \frac{V}{R_{\mathrm{seal}}} = \frac{60 \times 10^{-3}\;\mathrm{V}}{2.0 \times 10^{9}\;\Omega} = 30.0 \times 10^{-12}\;\mathrm{A} = \mathbf{30.0\;\mathrm{pA}}.
$$

Leak can exceed a single channel's current and is measured with a step opening few channels, then subtracted using blank sweeps, opposite-polarity pulses, or $P/N$ protocols. Subtraction assumes a linear, stable leak; a drifting seal or a channel-opening control pulse leaves residual error. Report $R_{\mathrm{seal}}$ and show unsubtracted traces.

## Access resistance, voltage error and what to report

The pipette, access orifice, and cytosol form a lumped series resistance $R_{\mathrm{access}}$, written $R_s$. Patch current $I_m$ develops a signed voltage drop $I_m R_s$ across $R_s$, shifting the actual membrane voltage $V_m$ away from the command potential $V_{\mathrm{cmd}}$, while $R_s$ and cell capacitance $C_m$ form a low-pass RC filter:

$$
\begin{aligned}
V_m &= V_{\mathrm{cmd}} - I_m R_s, \qquad \tau = R_s C_m, \\
I_m = -800\;\mathrm{pA}:&\quad I_m R_s = (-800\;\mathrm{pA})(12\;\mathrm{M\Omega}) = -9.60\;\mathrm{mV} \implies V_m = -100 - (-9.60) = \mathbf{-90.4\;\mathrm{mV}}, \\
I_m = -160\;\mathrm{pA}:&\quad I_m R_s = (-160\;\mathrm{pA})(12\;\mathrm{M\Omega}) = -1.92\;\mathrm{mV} \implies V_m = -100 - (-1.92) = \mathbf{-98.1\;\mathrm{mV}}.
\end{aligned}
$$

At $-800\;\mathrm{pA}$ inward peak current, the $+9.60\;\mathrm{mV}$ depolarization relative to command shrinks to $+1.92\;\mathrm{mV}$ when current falls to $-160\;\mathrm{pA}$. Large $R_s$ slows clamp settling and enlarges voltage error. Electronic compensation subtracts part of the $I_m R_s$ drop, but over-compensation rings and residual $R_s$ always remains.

A minimal experimental record reports $R_{\mathrm{seal}}$ and leak handling; $R_{\mathrm{pipette}}$ and $R_s$ with compensation percentage and residual; $C_m$, analog filter cutoff, and sampling rate; liquid junction potential and correction; temperature, solutions, and blockers; and cell or patch count. Junction potentials offset true voltage, and excessive filtering distorts rapid transients.

## One channel and a population

A **unitary current** $i$ is one open channel's current, and a **macroscopic current** $I$ is the ensemble average over $N$ identical independent channels with open probability $P_{\mathrm{open}}$:

$$
\begin{aligned}
i &= \gamma(V_m - E_{\mathrm{rev}}) = (20\;\mathrm{pS})(70\;\mathrm{mV}) = \mathbf{1.40\;\mathrm{pA}}, \\
I &= N P_{\mathrm{open}}\gamma(V_m - E_{\mathrm{rev}}) = (2000)(0.050)(20\;\mathrm{pS})(-70\;\mathrm{mV}) = \mathbf{-1.40 \times 10^{2}\;\mathrm{pA}},
\end{aligned}
$$

where $\gamma$ is single-channel conductance, $E_{\mathrm{rev}}$ is reversal potential, and the macroscopic value is written in scientific notation to three significant figures. Population averaging smooths stochastic single-channel transitions. A unitary record resolves substates, bursts, and dwell times; a macroscopic record yields smooth averages and pharmacology while hiding individual transitions.

## A two-state gate

Lesson 16 introduced this gate as recall; here you extend it to three states and the Hodgkin–Huxley contrast. The minimal Markov scheme links closed $\mathrm{C}$ and open $\mathrm{O}$ with opening rate $\alpha$ and closing rate $\beta$:

$$
\begin{aligned}
\mathrm{C} \underset{\beta}{\stackrel{\alpha}{\rightleftharpoons}} \mathrm{O}, &\qquad \frac{dP}{dt} = \alpha(1 - P) - \beta P, \\
P_{\mathrm{open}} &= \frac{\alpha}{\alpha + \beta} = \frac{0.40}{0.40 + 0.60} = \mathbf{0.400}, \qquad \tau = \frac{1}{\alpha + \beta} = \frac{1}{1.00\;\mathrm{ms}^{-1}} = \mathbf{1.00\;\mathrm{ms}}.
\end{aligned}
$$

After a voltage step to rates $\alpha = 0.40\;\mathrm{ms}^{-1}$ and $\beta = 0.60\;\mathrm{ms}^{-1}$, open occupancy relaxes exponentially toward $0.400$ with time constant $1.00\;\mathrm{ms}$. Doubling both rates leaves steady $P_{\mathrm{open}}$ unchanged while halving $\tau$.

## Independent Hodgkin–Huxley gates versus small state models

The Hodgkin–Huxley model multiplies independent first-order gates ($g_{\mathrm{K}} = \bar{g}_{\mathrm{K}} n^4$, $g_{\mathrm{Na}} = \bar{g}_{\mathrm{Na}} m^3 h$), each lacking memory of the others. A small Markov chain instead enumerates discrete conformational states and allowed transitions. For the sequential three-state chain $\mathrm{C}_1 \rightleftharpoons \mathrm{C}_2 \rightleftharpoons \mathrm{O}$ with forward rates $k_1 = 2.0\;\mathrm{s}^{-1}$, $k_2 = 3.0\;\mathrm{s}^{-1}$ and reverse rates $k_{-1} = 1.0\;\mathrm{s}^{-1}$, $k_{-2} = 1.0\;\mathrm{s}^{-1}$, detailed balance at steady state gives

$$
\begin{aligned}
k_1 C_1 &= k_{-1} C_2 \implies C_2 = 2\,C_1, \qquad k_2 C_2 = k_{-2} O \implies O = 3\,C_2 = 6\,C_1, \\
C_1 : C_2 : O &= 1 : 2 : 6, \qquad P_{\mathrm{open}} = O = \frac{6}{1 + 2 + 6} = \mathbf{0.667},
\end{aligned}
$$

with $C_1 = 0.111$, $C_2 = 0.222$, and $C_1 + C_2 + O = 1$. Hodgkin–Huxley powers are a compact approximation rather than a literal four-subunit scheme. A Markov model captures sequential activation, state-specific inactivation, or open-channel block, and collapses to Hodgkin–Huxley behavior only when transitions are independent. Steady occupancy at one voltage is weak evidence because different connectivities and rate sets match the same $P_{\mathrm{open}}$.

## Gating currents

Charged voltage sensors translocating across the membrane field generate a tiny transient **gating current** $I_g(t)$ even when ion conduction through the pore is blocked ([Armstrong & Bezanilla 1974](https://doi.org/10.1085/jgp.63.5.533); [Bezanilla 2000](https://doi.org/10.1152/physrev.2000.80.2.555)). Blocking ionic current ($I_{\mathrm{ion}} = 0$, via tetrodotoxin, tetraethylammonium, or impermeant ions) and subtracting the linear capacitive transient ($I_{\mathrm{cap,lin}}$) isolates $I_g(t)$ and total displaced gating charge $Q_g$:

$$
I_{\mathrm{total}}(t) = I_{\mathrm{ion}}(t) + I_{\mathrm{cap,lin}}(t) + I_g(t) \implies Q_g = \int_0^\infty I_g(t)\,dt.
$$

Its time course tracks when voltage sensors move, and $Q_g$ measures total charge displaced. Both depend on subtraction accuracy, $R_s$, and $C_m$, requiring full artifact reporting. A gating current is non-ionic and does not by itself identify the conducting state.

## Evidence that can separate topologies

Because multiple schemes fit one activation curve, distinguishing channel topologies requires orthogonal evidence:

- **Single-channel dwell times.** Multi-exponential open or closed dwell-time distributions, separating bursts from inter-burst gaps, constrain connectivity and transition rates ([Colquhoun & Hawkes 1982](https://doi.org/10.1098/rstb.1982.0156)).
- **Gating-current time course and total charge.** Charge moving prior to pore opening, or returning without ionic flux, separates voltage-sensor movement from conduction.
- **State-dependent block.** An open-state blocker produces use-dependent current loss and characteristic recovery; a pure closed-state blocker exhibits weaker or absent classic use dependence during that step.
- **Ion substitution and permeation measurements.** Reversal shifts identify pore selectivity, though reversal potential alone cannot choose a gating topology.

A defensible inference invokes the sharpest discriminating evidence and states which alternatives remain unexcluded.

## Common mistakes

- Calling a patch "inside-out" without checking which membrane face contacts the bath.
- Treating $R_s$ as membrane resistance or reporting $V_{\mathrm{cmd}}$ as actual $V_m$.
- Forgetting that whole-cell dialysis washes out cytosolic factors, or that perforated patches trade higher $R_s$ for cytosol preservation.
- Mixing ohms with $\mathrm{pA}$ in $V / R_{\mathrm{seal}}$, or dropping the sign of $I_m$.
- Reporting macroscopic current as unitary, or multiplying by $N$ without stating $N$.
- Using $\alpha + \beta$ instead of $1/(\alpha + \beta)$ for $\tau$, treating occupancy as proof of topology, or claiming gating current without ionic block and linear capacitive subtraction.

## Worked example: clamp fidelity and settling

**Problem.** A whole-cell clamp steps to $V_{\mathrm{cmd}} = -100\;\mathrm{mV}$ with $R_s = 12\;\mathrm{M\Omega}$ and $C_m = 40\;\mathrm{pF}$. Peak inward current is $I_m = -800\;\mathrm{pA}$. Find $\tau$, the signed $I_m R_s$ drop, $V_m$ at peak, and the values once $I_m$ decays to $-160\;\mathrm{pA}$.

**Step 1–3: settling time constant, peak signed voltage drop, and late-current error.**

$$
\begin{aligned}
\tau &= R_s C_m = \left(12 \times 10^6\;\Omega\right)\!\left(40 \times 10^{-12}\;\mathrm{F}\right) = 4.80 \times 10^{-4}\;\mathrm{s} = \mathbf{0.480\;\mathrm{ms}}, \qquad 5\tau = 2.4\;\mathrm{ms}, \\
I_m R_s &= \left(-800 \times 10^{-12}\;\mathrm{A}\right)\!\left(12 \times 10^6\;\Omega\right) = -9.60 \times 10^{-3}\;\mathrm{V} = \mathbf{-9.60\;\mathrm{mV}}, \\
V_m &= V_{\mathrm{cmd}} - I_m R_s = -100 - (-9.60) = \mathbf{-90.4\;\mathrm{mV}}, \\
I_m = -160\;\mathrm{pA}:&\quad I_m R_s = -1.92\;\mathrm{mV}, \qquad V_m = \mathbf{-98.1\;\mathrm{mV}}.
\end{aligned}
$$

About five time constants ($2.4\;\mathrm{ms}$) are needed for clamp settling. At peak current, actual voltage deviates $+9.60\;\mathrm{mV}$ from command; the error shrinks as current declines yet never vanishes while $I_m \neq 0$. Compensation reduces apparent error, while residual $R_s$ and settling time must still be reported.

## Worked example: occupancy in a three-state chain

**Problem.** For $\mathrm{C}_1 \rightleftharpoons \mathrm{C}_2 \rightleftharpoons \mathrm{O}$ with forward rates $2.0$ and $3.0\;\mathrm{s}^{-1}$ and reverse rates $1.0$ and $1.0\;\mathrm{s}^{-1}$, find the steady occupancies and $P_{\mathrm{open}}$.

**Step 1–3: detailed-balance recursion and probability normalization.**

$$
\begin{aligned}
2.0\,C_1 &= 1.0\,C_2 \implies C_2 = 2\,C_1, \qquad 3.0\,C_2 = 1.0\,O \implies O = 3\,C_2 = 6\,C_1, \\
C_1 + C_2 + O &= 9\,C_1 = 1 \implies \mathbf{C_1 = 0.111,\;\; C_2 = 0.222,\;\; O = P_{\mathrm{open}} = 0.667}.
\end{aligned}
$$

These occupancies apply strictly to this chain; another connectivity can yield the same $P_{\mathrm{open}}$ at one voltage.

## Limits of this lesson

Inputs are invented. $R_s$ is lumped rather than a distributed cable, so the single-RC filter ignores spatial voltage gradients. Two- and three-state solutions assume fixed rates, no cooperativity, and instantaneous solution exchange. Gating currents require ionic block and capacitive subtraction, and residual linear leak can contaminate charge integrals. Occupancy alone does not identify a mechanism. Experimental recording demands seal, noise, and perfusion skill.

Recordings are synthetic: no clinical measurement, diagnostic threshold or treatment recommendation, with no value claimed for a person.
