# Separating a mixing limitation from cell-line instability: designing a scale-down experiment

The package's case describes a scaled-up perfusion culture with a normal bulk dissolved oxygen but a gradient of viability across the vessel. Two explanations come to mind at once. The vessel may be too poorly mixed, so that cells passing through some regions run out of oxygen, or the cell line may have become unstable, so that a part of the population loses viability whatever the environment. They predict different outcomes in a small, well-controlled experiment, and the work is to design it so that it separates them. This lesson estimates the oxygen excursion that the mixing time allows, builds a scale-down experiment around it, reads a two-by-two outcome with the factorial arithmetic of the previous lesson, and plans the replication and sampling. All values are synthetic and the plan is a way of reasoning, not a protocol.

## Learning objectives

By the end of this lesson, you should be able to:

1. Estimate the oxygen excursion a cell experiences in a poorly mixed zone and compare it with the critical level and with the mixing time.
2. Design a scale-down experiment as a two-by-two comparison of environment and passage, and compute its effects and interaction.
3. Plan the replication and sampling, including the independent unit, the number of cultures and the measurements.

## The excursion that mixing allows

In a poorly mixed region receiving negligible oxygen transfer ($\mathrm{OTR} \approx 0$), dissolved oxygen drops linearly at the cellular uptake rate $\mathrm{OUR}$ until the fluid packet returns to the aerated zone. Over a residence time equal to the mixing time $t_{\mathrm{mix}}$, this zero-order depletion model defines the concentration drop $\Delta C$, the time to reach the critical concentration $C_{\mathrm{crit}}$, the time to complete anoxia, and the dimensionless oxygen Damköhler number $\mathrm{Da}$:

$$
\begin{aligned}
\frac{\mathrm{d}C}{\mathrm{d}t} &= -\mathrm{OUR}
  \implies \Delta C(t_{\mathrm{mix}}) = \mathrm{OUR}\cdot t_{\mathrm{mix}}, \\[6pt]
t_{\mathrm{crit}} &= \frac{C_{\mathrm{bulk}} - C_{\mathrm{crit}}}{\mathrm{OUR}}, \qquad
t_{\mathrm{anox}} = \frac{C_{\mathrm{bulk}}}{\mathrm{OUR}}, \qquad
\mathrm{Da} = \frac{\mathrm{OUR}\cdot t_{\mathrm{mix}}}{C_{\mathrm{bulk}}} = \frac{t_{\mathrm{mix}}}{t_{\mathrm{anox}}}.
\end{aligned}
$$

**Synthetic observation:** a large vessel holds $X = 1.0 \times 10^7\ \mathrm{cells/mL}$ ($1.0 \times 10^{10}\ \mathrm{cells/L}$) with specific uptake $q = 2.0 \times 10^{-10}\ \mathrm{mmol/(cell\cdot h)}$, bulk dissolved oxygen $C_{\mathrm{bulk}} = 0.10\ \mathrm{mmol/L}$, critical level $C_{\mathrm{crit}} = 0.03\ \mathrm{mmol/L}$, and tracer mixing time $t_{\mathrm{mix}} = 120\ \mathrm{s}$ (against $15\ \mathrm{s}$ in the small vessel):

$$
\begin{aligned}
\mathrm{OUR} &= (2.0 \times 10^{-10})(1.0 \times 10^{10})
              = 2.0\ \mathrm{mmol/(L\cdot h)}
              = \frac{2.0}{3600}\ \mathrm{mmol/(L\cdot s)}
              \approx 5.56 \times 10^{-4}\ \mathrm{mmol/(L\cdot s)}, \\[6pt]
\Delta C(120\ \mathrm{s}) &= (5.56 \times 10^{-4})(120) \approx 0.0667\ \mathrm{mmol/L}
  \implies C(120\ \mathrm{s}) = 0.10 - 0.0667 = 0.0333\ \mathrm{mmol/L}, \\[4pt]
t_{\mathrm{crit}} &= \frac{0.10 - 0.03}{5.56 \times 10^{-4}} = 126\ \mathrm{s}, \qquad
t_{\mathrm{anox}} = \frac{0.10}{5.56 \times 10^{-4}} = 180\ \mathrm{s}, \\[6pt]
\Delta C(15\ \mathrm{s}) &= (5.56 \times 10^{-4})(15) \approx 0.0083\ \mathrm{mmol/L}, \\[4pt]
\mathrm{Da}_{\mathrm{large}} &= \frac{0.0667}{0.10} \approx 0.67, \qquad
\mathrm{Da}_{\mathrm{small}} = \frac{0.0083}{0.10} \approx 0.08.
\end{aligned}
$$

In the large vessel, a cell spending $120\ \mathrm{s}$ in an unsupplied zone falls to $0.0333\ \mathrm{mmol/L}$—just above $C_{\mathrm{crit}} = 0.03\ \mathrm{mmol/L}$—and any cell spending $50\%$ longer than average ($180\ \mathrm{s}$) becomes completely anoxic. In the small vessel the excursion is only $0.0083\ \mathrm{mmol/L}$ ($\mathrm{Da} = 0.08$). When $\mathrm{Da}$ approaches $1$, cells deplete oxygen before mixing restores it. The mixing mechanism is plausible, but plausibility is not evidence: the cell-line explanation is not yet excluded.

## A scale-down experiment

A two-compartment scale-down system couples a stirred tank, which is well mixed and controlled, to a plug-flow recirculation loop in which no oxygen is supplied, with a loop residence time $\tau_{\mathrm{loop}} = V_{\mathrm{loop}}/Q_{\mathrm{recirc}} = 120\ \mathrm{s}$ matched to the excursion computed above, at the same cell density, uptake, medium, and perfusion rate. The control arm is the same tank without the loop, or with the loop oxygenated. The two arms differ in one thing—the excursion—while seed bank, medium lot, controller settings, and sampling are matched.

## Two factors: environment and passage

A single comparison of loop against control cannot separate mixing from instability if the cells have changed with age. Crossing environment ($E$: control vs. loop) with passage ($P$: early vs. late from the same seed bank, where late matches the age of cells in the large vessel) produces a $2 \times 2$ factorial design. **Synthetic outcome** (viability, percent):

| Passage | Control (well mixed) | Loop (matched excursion) |
|---|---:|---:|
| Early | 95% | 88% |
| Late | 94% | 78% |

Computing the simple effects, main effects, and interaction from the four cell means ($y_{\mathrm{EC}} = 95$, $y_{\mathrm{EL}} = 88$, $y_{\mathrm{LC}} = 94$, $y_{\mathrm{LL}} = 78$):

$$
\begin{aligned}
\Delta_{\mathrm{loop}}(\text{early}) &= 88 - 95 = -7\ \text{points}, \qquad
\Delta_{\mathrm{loop}}(\text{late}) = 78 - 94 = -16\ \text{points}, \\[6pt]
E_{\mathrm{loop}} &= \frac{-7 + (-16)}{2} = -11.5\ \text{points}, \\[4pt]
E_{\mathrm{passage}} &= \frac{(94 - 95) + (78 - 88)}{2} = \frac{-1 + (-10)}{2} = -5.5\ \text{points}, \\[4pt]
E_{\mathrm{loop \times passage}} &= \frac{-16 - (-7)}{2} = -4.5\ \text{points}.
\end{aligned}
$$

Reading the decomposition: in the well-mixed control, late-passage cells retain their viability ($-1$ point), which argues against general instability of this cell line over the passages tested; the loop lowers viability at both passages, supporting the mixing explanation; and the larger drop at late passage ($-16$ vs. $-7$, interaction $-4.5$ points) suggests that sensitivity to oxygen excursions increases with passage, a distinct finding requiring its own follow-up test. Had the passage effect appeared in both arms while the loop effect remained small, the evidence would have pointed to cell-line instability instead.

## Replication, sampling and measurement

The independent unit of replication is a culture seeded separately from the bank, not repeated samples drawn from one vessel. For a two-sided $\alpha = 0.05$ test with $80\%$ power ($\beta = 0.20$), between-culture standard deviation $\sigma = 3.0$ points, and minimum difference of interest $\Delta = 6.0$ points, the normal-theory sample-size formula underestimates the required $n$ because degrees of freedom are small:

$$
\begin{aligned}
n_{\mathrm{normal}} &= \frac{2\,(z_{1-\alpha/2} + z_{1-\beta})^2\,\sigma^2}{\Delta^2}
                     = \frac{2\,(1.96 + 0.8416)^2 \times 3.0^2}{6.0^2}
                     \approx 3.92 \implies 4\ \text{per group}, \\[6pt]
\text{Exact two-sample } t\text{ power:}\quad
  \text{power}(n=4) &\approx 0.66, \quad
  \text{power}(n=5) \approx 0.79, \quad
  \text{power}(n=6) \approx 0.88 \implies n = 6\ \text{per group}.
\end{aligned}
$$

In the $2 \times 2$ factorial design, every culture contributes to both main effects. Placing $n_{\mathrm{cell}} = 3$ independent cultures in each of the $4$ cells ($12$ cultures total, $6$ at each factor level) achieves the same main-effect precision as a six-per-group two-arm comparison:

$$
\mathrm{SE}(\text{main effect})
  = \sigma\sqrt{\frac{1}{2 n_{\mathrm{cell}}} + \frac{1}{2 n_{\mathrm{cell}}}}
  = \frac{\sigma}{\sqrt{n_{\mathrm{cell}}}}
  = \frac{3.0}{\sqrt{3}}
  \approx 1.73\ \text{points},
$$

although the interaction contrast carries larger variance than a main effect when estimated from the same cells. Sampling should be spatial and temporal: dissolved-oxygen probes at multiple positions, samples from multiple ports at fixed times after feed with position and timestamp recorded, viability and metabolite assays calibrated against known mixtures, and cell counts performed blind to the experimental arm.

## Common mistakes

- Treating a plausible mechanism as an explanation without a matched control.
- Changing the environment and the cells at once.
- Counting samples from one culture as replicates.
- Taking the number of cultures from a normal approximation without checking the exact $t$ power.
- Sampling from a single port and assuming that it represents the vessel.
- Reporting viability without saying how the method was calibrated.

## Worked example

**Problem.** A synthetic perfusion culture holds $X = 6.0 \times 10^6\ \mathrm{cells/mL}$ ($q = 2.0 \times 10^{-10}\ \mathrm{mmol/(cell\cdot h)}$), with bulk dissolved oxygen $C_{\mathrm{bulk}} = 0.08\ \mathrm{mmol/L}$, critical level $C_{\mathrm{crit}} = 0.03\ \mathrm{mmol/L}$, and a mixing time $t_{\mathrm{mix}} = 90\ \mathrm{s}$. In a $2 \times 2$ scale-down, viabilities are early/control $92\%$, early/loop $90\%$, late/control $80\%$, and late/loop $78\%$. Find the oxygen fall in one mixing time, the time to the critical level, the loop and passage effects, and the interaction, and say which explanation the data favor.

$$
\begin{aligned}
\text{Step 1 (oxygen excursion):}\quad
  \mathrm{OUR} &= (2.0 \times 10^{-10})(6.0 \times 10^9) = 1.2\ \mathrm{mmol/(L\cdot h)}
                = 3.33 \times 10^{-4}\ \mathrm{mmol/(L\cdot s)}, \\[4pt]
  \Delta C(90\ \mathrm{s}) &= (3.33 \times 10^{-4})(90) = 0.030\ \mathrm{mmol/L}
    \implies C(90\ \mathrm{s}) = 0.050\ \mathrm{mmol/L}, \\[4pt]
  t_{\mathrm{crit}} &= \frac{0.08 - 0.03}{3.33 \times 10^{-4}} = 150\ \mathrm{s}, \qquad
  \mathrm{Da} = \frac{0.030}{0.08} \approx 0.38, \\[6pt]
\text{Step 2 (factorial effects):}\quad
  E_{\mathrm{loop}} &= \frac{(90 - 92) + (78 - 80)}{2} = -2.0\ \text{points}, \\[4pt]
  E_{\mathrm{passage}} &= \frac{(80 - 92) + (78 - 90)}{2} = -12.0\ \text{points}, \\[4pt]
  E_{\mathrm{loop \times passage}} &= \frac{(78 - 80) - (90 - 92)}{2} = 0.0\ \text{points}.
\end{aligned}
$$

**Step 3 (reading the evidence):** The passage effect ($-12.0$ points) is large in both arms while the loop effect ($-2.0$ points) is small and the interaction is zero, so the data favor cell-line instability over a mixing limitation, even though the mixing time permits a modest oxygen excursion ($\mathrm{Da} = 0.38$).

## Limits of this lesson

All numbers are synthetic. The zero-order fall of oxygen ignores the oxygen the zone does receive, the distribution of cell residence times, and the recovery of cells on returning; real scale-down models are validated against the large vessel before being trusted. The plan is an outline of how to reason, not a protocol, a validation plan or a statement about any real process. Qualified review would be needed before a plan like this was used.
