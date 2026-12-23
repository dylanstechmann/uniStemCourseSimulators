# Fed-batch culture: changing volume, dilution and feeding to hold a substrate

The batch culture in the [mass-balance lesson](06-cell-culture-mass-balance.md) runs out of glucose after about $71\ \mathrm{h}$. A chemostat avoids exhaustion by removing culture as fast as it feeds, but cells and product leave with the outflow. **Fed-batch** operation sits between the two: concentrated feed is added and nothing is removed until harvest, so the volume rises, nutrients are replaced, and cells and product stay in the vessel. Fed-batch operation is widely used for animal-cell production, which is why it belongs in this course. This lesson writes fed-batch balances with a changing volume, designs a feed that holds a substrate at a set point, and states what such a model leaves out. All numbers are synthetic.

The undergraduate [MIT OCW 10.442 Biochemical Engineering (Spring 2005) calendar](https://ocw.mit.edu/courses/10-442-biochemical-engineering-spring-2005/pages/calendar/) gives three sessions to bioreactor design after continuous culture, without itemizing operating modes on the calendar page. This lesson fills the operating-mode gap between this course's batch and continuous lessons within its animal-cell focus. It uses 10.442 as a scope comparator only and reproduces no MIT material.

## Learning objectives

By the end of this lesson, you should be able to:

1. Write fed-batch balances with a changing volume and explain why a dilution term $D = F/V$ appears in the concentration equations even though nothing leaves the vessel.
2. Calculate an exponential feed that holds a substrate at a set point, the cumulative feed volume, and the time at which the vessel reaches its working volume.
3. Compare batch, fed-batch and continuous operation for cell concentration, product titer and dilution, and state what a single-substrate feed model omits.

## Balances when the volume changes

Let cell-free feed enter at volumetric flow $F(t)$ with substrate concentration $S_F$, and let no culture leave until harvest ($F_{\mathrm{out}} = 0$). Writing total-amount balances directly from "accumulation $=$ in $-$ out $+$ generation $-$ consumption" for liquid volume $V(t)$, total cell number $N(t) = X V$, total substrate $S V$, and total product $P V$:

$$
\begin{aligned}
\frac{\mathrm{d}V}{\mathrm{d}t} &= F(t), \\[4pt]
\frac{\mathrm{d}(XV)}{\mathrm{d}t} &= \mu X V && \text{(no cells enter or leave)}, \\[4pt]
\frac{\mathrm{d}(SV)}{\mathrm{d}t} &= F S_F - q_S X V, \\[4pt]
\frac{\mathrm{d}(PV)}{\mathrm{d}t} &= q_P X V.
\end{aligned}
$$

The trap appears when converting from total amounts to concentrations. Expanding each left-hand derivative by the product rule, substituting $\mathrm{d}V/\mathrm{d}t = F$, and dividing by $V$ introduces the instantaneous volumetric dilution rate $D(t) = F(t)/V(t)$:

$$
\begin{aligned}
V\frac{\mathrm{d}X}{\mathrm{d}t} + X\frac{\mathrm{d}V}{\mathrm{d}t} = \mu X V
  &\implies \frac{\mathrm{d}X}{\mathrm{d}t} = (\mu - D)\,X, \qquad D(t) = \frac{F(t)}{V(t)}, \\[6pt]
V\frac{\mathrm{d}S}{\mathrm{d}t} + S F = F S_F - q_S X V
  &\implies \frac{\mathrm{d}S}{\mathrm{d}t} = D(S_F - S) - q_S X, \\[6pt]
V\frac{\mathrm{d}P}{\mathrm{d}t} + P F = q_P X V
  &\implies \frac{\mathrm{d}P}{\mathrm{d}t} = q_P X - D P.
\end{aligned}
$$

No cells leave, yet cell concentration $X$ grows more slowly than total cell number $N$: the added feed spreads the same cells through more liquid. Similarly, $D(S_F - S)$ looks like the chemostat term, but in fed-batch it arises from volume expansion rather than outflow. Work with total amounts when in doubt, and divide by $V(t)$ at the end.

## Feeding to hold the substrate at a set point

Holding the substrate at a constant set point $S$ requires $\mathrm{d}S/\mathrm{d}t = 0$. In amount form, the feed must supply both what cells consume and what is needed to bring the newly added liquid volume up to concentration $S$. With constant specific growth rate $\mu$, total cells grow exponentially as $N(t) = N_0 e^{\mu t}$, so both the required feed rate $F(t)$ and the cumulative feed volume $V_{\mathrm{feed}}(t) = \int_0^t F(\tau)\,\mathrm{d}\tau$ follow closed-form exponential expressions:

$$
\begin{aligned}
F(t)(S_F - S) &= q_S N(t) = q_S N_0 e^{\mu t}
  \implies F(t) = \frac{q_S N_0}{S_F - S}\,e^{\mu t}, \\[6pt]
V_{\mathrm{feed}}(t) &= \int_0^t F(\tau)\,\mathrm{d}\tau
                      = \frac{q_S N_0}{\mu\,(S_F - S)}\left(e^{\mu t} - 1\right), \qquad
V(t) = V_0 + V_{\mathrm{feed}}(t).
\end{aligned}
$$

**Synthetic culture.** Use the cells of the mass-balance lesson: $V_0 = 1.0\ \mathrm{L}$ at $X_0 = 5.0 \times 10^5\ \mathrm{cells/mL}$, so $N_0 = 5.0 \times 10^8\ \mathrm{cells}$; $\mu = 0.03\ \mathrm{h^{-1}}$; $q_G = 2.0 \times 10^{-10}\ \mathrm{mmol\ glucose/(cell\cdot h)}$. A concentrated feed has $S_F = 500\ \mathrm{mM}$, and the set point is $S = 5\ \mathrm{mM}$ ($S_F - S = 495\ \mathrm{mM}$). Evaluating at $t = 0$ and $t = 72\ \mathrm{h}$ ($e^{\mu t} = e^{2.16} \approx 8.671$):

$$
\begin{aligned}
q_G N_0 &= (2.0 \times 10^{-10})(5.0 \times 10^8) = 0.100\ \mathrm{mmol/h}, \\[4pt]
F(0) &= \frac{0.100\ \mathrm{mmol/h}}{495\ \mathrm{mmol/L}} = 2.02 \times 10^{-4}\ \mathrm{L/h} = 0.202\ \mathrm{mL/h}, \\[4pt]
N(72\ \mathrm{h}) &= (5.0 \times 10^8)\,e^{2.16} \approx 4.34 \times 10^9\ \mathrm{cells}, \qquad
F(72\ \mathrm{h}) = 0.202\,e^{2.16} \approx 1.75\ \mathrm{mL/h}, \\[4pt]
V_{\mathrm{feed}}(72\ \mathrm{h}) &= \frac{0.100\,(e^{2.16} - 1)}{0.03 \times 495}\ \mathrm{L}
                                   = 0.0517\ \mathrm{L} = 51.7\ \mathrm{mL}
  \implies V(72\ \mathrm{h}) = 1.052\ \mathrm{L}.
\end{aligned}
$$

The batch in the mass-balance lesson had run out of glucose by $71\ \mathrm{h}$. Here glucose is still held at $5\ \mathrm{mM}$.

**Concentration versus number, and product titer.** Computing cell concentration, instantaneous dilution rate, cumulative product mass (with stipulated $q_P = 1.0 \times 10^{-12}\ \mathrm{g/(cell\cdot h)}$), and harvest titer at $72\ \mathrm{h}$:

$$
\begin{aligned}
X(72\ \mathrm{h}) &= \frac{N(72\ \mathrm{h})}{V(72\ \mathrm{h})}
                   = \frac{4.34 \times 10^9\ \mathrm{cells}}{1052\ \mathrm{mL}}
                   \approx 4.12 \times 10^6\ \mathrm{cells/mL}
                   \quad (\text{vs. } 4.34 \times 10^6\ \text{at constant } 1.0\ \mathrm{L}), \\[4pt]
D(72\ \mathrm{h}) &= \frac{1.75\ \mathrm{mL/h}}{1052\ \mathrm{mL}}
                   \approx 1.67 \times 10^{-3}\ \mathrm{h^{-1}}
  \implies \mu - D \approx 0.0283\ \mathrm{h^{-1}}, \\[6pt]
\int_0^{72} N(\tau)\,\mathrm{d}\tau &= \frac{N_0}{\mu}\left(e^{2.16} - 1\right)
                                     \approx 1.279 \times 10^{11}\ \mathrm{cell\cdot h}, \\[4pt]
M_P(72\ \mathrm{h}) &= q_P \int_0^{72} N(\tau)\,\mathrm{d}\tau
                     = (1.0 \times 10^{-12})(1.279 \times 10^{11})
                     \approx 0.128\ \mathrm{g}, \\[4pt]
P(72\ \mathrm{h}) &= \frac{0.128\ \mathrm{g}}{1.052\ \mathrm{L}} \approx 0.122\ \mathrm{g/L}.
\end{aligned}
$$

Because nothing is removed, all $0.128\ \mathrm{g}$ of product remains in the vessel at harvest (titer $0.122\ \mathrm{g/L}$). A chemostat would have carried part of it out continuously with the outflow.

## The working volume ends the run

A vessel can hold only so much. If the working volume ceiling is $V_{\max} = 1.5\ \mathrm{L}$, the run must stop when cumulative feed reaches $\Delta V = V_{\max} - V_0 = 0.5\ \mathrm{L}$. Inverting $V_{\mathrm{feed}}(t_{\max}) = \Delta V$:

$$
\begin{aligned}
\frac{0.100\left(e^{\mu t_{\max}} - 1\right)}{0.03 \times 495} &= 0.5
  \implies e^{\mu t_{\max}} = 1 + \frac{0.5 \times 0.03 \times 495}{0.100} = 75.25, \\[6pt]
t_{\max} &= \frac{\ln(75.25)}{0.03} \approx 144\ \mathrm{h}, \qquad
N(144\ \mathrm{h}) = (5.0 \times 10^8)(75.25) \approx 3.76 \times 10^{10}\ \mathrm{cells}, \\[4pt]
X(144\ \mathrm{h}) &= \frac{3.76 \times 10^{10}}{1500\ \mathrm{mL}} \approx 25 \times 10^6\ \mathrm{cells/mL}.
\end{aligned}
$$

Long before $144\ \mathrm{h}$, the oxygen-transfer capacity from weeks 5–8 and accumulating by-products would need checking. The volume limit is a geometric ceiling, not a prediction that the culture reaches it. A more concentrated feed (larger $S_F$) adds less volume per $\mathrm{mmol}$ supplied and postpones the volume limit, but also raises the local concentration plume where the feed enters, which the well-mixed model cannot see.

## Batch, fed-batch and continuous compared

| | Batch | Fed-batch | Continuous (chemostat) |
| --- | --- | --- | --- |
| Inflow / outflow | none / none | feed / none until harvest | feed / equal outflow |
| Volume | constant | rises | constant |
| Concentration equation | dX/dt = μX | dX/dt = (μ − D)X | dX/dt = (μ − D)X |
| What D represents | — | volume growth | removal by outflow |
| Product at harvest | in vessel | in vessel, diluted by feed | partly removed continuously |
| Ends when | a nutrient runs out | volume, oxygen or by-products limit | washout or a planned stop |

The fed-batch and chemostat rows share a concentration equation $\mathrm{d}X/\mathrm{d}t = (\mu - D)X$, but the physical meaning of $D$ differs. Confusing them leads to errors such as expecting fed-batch "washout" when $D > \mu$. In fed-batch, cells are never removed, so total cell number $N = X V$ keeps rising ($\mathrm{d}N/\mathrm{d}t = \mu N > 0$) even if concentration $X$ temporarily falls.

## Common mistakes

- Writing $\mathrm{d}X/\mathrm{d}t = \mu X$ for a fed-batch culture and forgetting the dilution term $-DX$.
- Treating $D = F/V$ in fed-batch as cell removal and predicting washout.
- Setting a constant feed equal to the initial demand: exponential growth soon outstrips it, and the substrate falls.
- Reporting titer from the total amount of product without dividing by the final volume $V(t)$.
- Ignoring the working-volume limit when extending an exponential feed.
- Assuming that holding one substrate constant keeps the culture balanced, while other nutrients, by-products, and osmolality drift.

## Worked example

**Problem.** For the synthetic culture above, a constant feed of $F_{\mathrm{const}} = 0.202\ \mathrm{mL/h}$ is started instead of the exponential feed. Glucose is $5\ \mathrm{mM}$ at $t = 0$. Is the supply adequate after $24\ \mathrm{h}$, and what does the exponential schedule require then?

$$
\begin{aligned}
\text{Step 1 (demand at } 24\ \mathrm{h}\text{):}\quad
  N(24\ \mathrm{h}) &= (5.0 \times 10^8)\,e^{0.03 \times 24} = (5.0 \times 10^8)\,e^{0.72} \approx 1.03 \times 10^9\ \mathrm{cells}, \\[4pt]
  q_G N(24\ \mathrm{h}) &= (2.0 \times 10^{-10})(1.03 \times 10^9) \approx 0.205\ \mathrm{mmol/h}, \\[6pt]
\text{Step 2 (constant supply):}\quad
  F_{\mathrm{const}} S_F &= (0.202\ \mathrm{mL/h})(0.500\ \mathrm{mmol/mL}) = 0.101\ \mathrm{mmol/h}, \\[6pt]
\text{Step 3 (required exponential feed):}\quad
  F(24\ \mathrm{h}) &= \frac{0.205\ \mathrm{mmol/h}}{495\ \mathrm{mmol/L}}
                     = 4.15 \times 10^{-4}\ \mathrm{L/h} = 0.415\ \mathrm{mL/h}.
\end{aligned}
$$

At $24\ \mathrm{h}$ the cells consume about twice what the constant feed supplies ($0.205$ vs. $0.101\ \mathrm{mmol/h}$), so glucose is drawn down and the culture becomes glucose-limited once the in-vessel reservoir is depleted. The exponential schedule requires $F(24\ \mathrm{h}) = 0.415\ \mathrm{mL/h}$, and the deficit doubles again every $t_d = \ln 2 / \mu \approx 23\ \mathrm{h}$.

## Limits of this lesson

All values are synthetic, and the model is a teaching simplification. It assumes a well-mixed vessel, constant specific rates, exponential growth without death, a single limiting substrate and a feed free of cells. Real feeds supply many nutrients at once and may be added as boluses rather than continuously. By-products such as lactate and ammonium, rising osmolality, oxygen transfer and feed-point gradients can limit a run long before the volume does. Nothing here is a protocol, a feeding recipe or a statement about any real cell line or process.
