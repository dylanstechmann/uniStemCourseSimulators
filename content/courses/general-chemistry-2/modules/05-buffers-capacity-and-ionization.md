# Buffers by design: Henderson–Hasselbalch, capacity and the ionization of weak acids and bases

Cells, culture media and nearly every biochemical assay depend on holding $\mathrm{pH}$ steady. A buffer does this with a weak acid and its conjugate base, which absorb added acid or base by shifting between the two forms. This lesson builds a buffer from its $\mathrm{p}K_a$, predicts its response to added acid, measures how much it can absorb, and applies the same equation to ask what fraction of a weak base is charged at physiological $\mathrm{pH}$, a question that controls whether molecules cross membranes.

## Learning objectives

By the end of this lesson, you should be able to:

1. Use the Henderson–Hasselbalch equation to compute the base-to-acid ratio and component concentrations for a buffer at a target $\mathrm{pH}$.
2. Predict the $\mathrm{pH}$ change of a buffer after adding strong acid and compare it with unbuffered water, using buffer capacity to explain the difference.
3. Calculate the ionized fraction of a weak acid or base at a given $\mathrm{pH}$ and evaluate its consequences for membrane permeation.

## The equation and its assumptions

For a weak acid $\mathrm{HA} \rightleftharpoons \mathrm{H}^+ + \mathrm{A}^-$ with acid dissociation constant $K_a = [\mathrm{H}^+][\mathrm{A}^-]/[\mathrm{HA}]$ under a concentration approximation, rearranging and taking $-\log_{10}$ gives the Henderson–Hasselbalch equation and its inverse ratio form:

$$
\begin{aligned}
\mathrm{pH} &= \mathrm{p}K_a + \log_{10}\!\left(\frac{[\mathrm{A}^-]}{[\mathrm{HA}]}\right), \\[6pt]
r \equiv \frac{[\mathrm{A}^-]}{[\mathrm{HA}]} &= 10^{\mathrm{pH} - \mathrm{p}K_a}.
\end{aligned}
$$

The equation assumes that the concentrations of $\mathrm{HA}$ and $\mathrm{A}^-$ are large compared with $[\mathrm{H}^+]$ and $[\mathrm{OH}^-]$, so that dissociation of the buffer itself does not change them appreciably. It uses concentrations in place of activities, which introduces errors at high ionic strength, and $\mathrm{p}K_a$ depends on temperature and ionic strength. Treat the result as a design estimate, then measure.

## Designing a buffer

Combining the target ratio $r = [\mathrm{A}^-]/[\mathrm{HA}]$ with total buffer concentration $C_T = [\mathrm{HA}] + [\mathrm{A}^-]$ gives both component concentrations directly:

$$
\begin{aligned}
r &= 10^{\mathrm{pH} - \mathrm{p}K_a} = 10^{7.4 - 6.86} = 10^{0.54} \approx 3.467, \\[6pt]
[\mathrm{A}^-] &= C_T\,\frac{r}{1 + r} = (0.100\ \mathrm{M})\,\frac{3.467}{1 + 3.467} \approx 0.0776\ \mathrm{M} = 77.6\ \mathrm{mM}, \\[6pt]
[\mathrm{HA}] &= C_T - [\mathrm{A}^-] = C_T\,\frac{1}{1 + r} \approx 0.0224\ \mathrm{M} = 22.4\ \mathrm{mM}.
\end{aligned}
$$

Here a phosphate-type buffer with a synthetic teaching $\mathrm{p}K_a = 6.86$, target $\mathrm{pH} = 7.4$, and total buffer $C_T = 100\ \mathrm{mM}$ requires $[\mathrm{A}^-] = 77.6\ \mathrm{mM}$ and $[\mathrm{HA}] = 22.4\ \mathrm{mM}$.

A buffer works best within about one unit of its $\mathrm{p}K_a$ ($\mathrm{p}K_a - 1 \le \mathrm{pH} \le \mathrm{p}K_a + 1$, where $0.1 \le r \le 10$), so both forms are present in comparable amounts. Choosing a buffer whose $\mathrm{p}K_a$ is close to the target $\mathrm{pH}$ is the first design decision.

## Responding to added acid

Add $10\ \mathrm{mmol}$ of strong acid ($\Delta c_{\mathrm{H}^+} = 10.0\ \mathrm{mM}$) to $1\ \mathrm{L}$ of this buffer. Stoichiometric neutralization converts $\mathrm{A}^-$ to $\mathrm{HA}$ before re-equilibration:

$$
\begin{aligned}
[\mathrm{A}^-]_{\mathrm{new}} &= 77.6 - 10.0 = 67.6\ \mathrm{mM}, \qquad [\mathrm{HA}]_{\mathrm{new}} = 22.4 + 10.0 = 32.4\ \mathrm{mM}, \\[6pt]
\mathrm{pH}_{\mathrm{buffer}} &= 6.86 + \log_{10}\!\left(\frac{67.6}{32.4}\right) \approx 7.18 \implies \Delta\mathrm{pH} = 7.18 - 7.40 = -0.22.
\end{aligned}
$$

The $\mathrm{pH}$ falls by $0.22$. Adding the same $10\ \mathrm{mmol}$ of strong acid to $1\ \mathrm{L}$ of pure water ($[\mathrm{H}^+] = 0.01\ \mathrm{M}$) gives $\mathrm{pH} = -\log_{10}(0.01) = 2.0$, a change of more than five units from $\mathrm{pH} = 7.0$.

## Buffer capacity

Buffer capacity $\beta$ is the amount of strong base (or acid) per liter needed to change $\mathrm{pH}$ by one unit, at the limit of small additions. Expressing the formula in terms of either $[\mathrm{H}^+]$ or the base-to-acid ratio $r = K_a / [\mathrm{H}^+]$ yields:

$$
\begin{aligned}
\beta &= (\ln 10)\,C_T\,\frac{K_a[\mathrm{H}^+]}{(K_a + [\mathrm{H}^+])^2}
       \approx 2.303\,C_T\,\frac{r}{(1 + r)^2}, \\[6pt]
\beta(\mathrm{pH} = 7.4) &= 2.303\,(100\ \mathrm{mM})\,\frac{3.467}{(1 + 3.467)^2} \approx 40.0\ \mathrm{mM\ per\ pH\ unit}, \\[6pt]
\beta_{\max} &= \left.\beta\right|_{\mathrm{pH}=\mathrm{p}K_a\ (r=1)} = \frac{2.303\,C_T}{4} \approx 0.576\,C_T.
\end{aligned}
$$

For this buffer at $\mathrm{pH} = 7.4$, $\beta = 40.0\ \mathrm{mM}$ per $\mathrm{pH}$ unit. Capacity is proportional to total buffer concentration $C_T$ and peaks when $\mathrm{pH} = \mathrm{p}K_a$, where it equals $2.303\,C_T / 4$. A buffer can therefore hold the right $\mathrm{pH}$ and still be easily overwhelmed if it is too dilute, which happens in cell culture when dense, metabolically active cells produce lactic acid.

## Ionization of weak bases and membrane crossing

The same equilibrium relation tells how much of a weak base $\mathrm{B}$ is protonated ($\mathrm{BH}^+ \rightleftharpoons \mathrm{H}^+ + \mathrm{B}$) at a given $\mathrm{pH}$. Writing $[\mathrm{BH}^+]/[\mathrm{B}] = 10^{\mathrm{p}K_a - \mathrm{pH}}$ yields the un-ionized fraction $f_{\mathrm{B}}$:

$$
\begin{aligned}
f_{\mathrm{B}} &= \frac{[\mathrm{B}]}{[\mathrm{B}] + [\mathrm{BH}^+]}
                = \frac{1}{1 + [\mathrm{BH}^+]/[\mathrm{B}]}
                = \frac{1}{1 + 10^{\mathrm{p}K_a - \mathrm{pH}}}, \\[6pt]
\mathrm{p}K_a = 9.0,\ \mathrm{pH} = 7.4
&\implies f_{\mathrm{B}} = \frac{1}{1 + 10^{9.0 - 7.4}} = \frac{1}{1 + 10^{1.6}} \approx 0.0245 \quad (2.5\%).
\end{aligned}
$$

For a base whose conjugate acid has $\mathrm{p}K_a = 9.0$, the fraction un-ionized at $\mathrm{pH} = 7.4$ is $0.0245$, about $2.5\%$. Charged forms cross lipid membranes poorly, so the un-ionized fraction controls passive permeation. Differences in $\mathrm{pH}$ between compartments, such as acidic lysosomes, can trap weak bases where $\mathrm{pH}$ is low, since they become more protonated there.

## Common mistakes

- Using the formula for an acid when the question is about a base (or the reverse): for a base, the un-ionized fraction $f_{\mathrm{B}} = 1/(1 + 10^{\mathrm{p}K_a - \mathrm{pH}})$ rises with $\mathrm{pH}$, whereas for a weak acid $f_{\mathrm{HA}} = 1/(1 + 10^{\mathrm{pH} - \mathrm{p}K_a})$ falls with $\mathrm{pH}$.
- Assuming that a buffer at the right $\mathrm{pH}$ will hold it under any load; capacity $\beta$, not $\mathrm{pH}$, sets how much acid it can absorb.

## Worked example

**Problem.** Culture medium is buffered at $\mathrm{pH} = 7.4$ by $C_T = 25\ \mathrm{mM}$ total of a buffer with $\mathrm{p}K_a = 6.1$, a bicarbonate-like value. What base-to-acid ratio does that require, and is the buffer near its best capacity?

$$
\begin{aligned}
\text{Step 1 (ratio):}\quad
r &= \frac{[\mathrm{A}^-]}{[\mathrm{HA}]} = 10^{\mathrm{pH} - \mathrm{p}K_a} = 10^{7.4 - 6.1} = 10^{1.3} \approx 20.0, \\[4pt]
f_{\mathrm{A}^-} &= \frac{r}{1 + r} \approx \frac{20.0}{21.0} \approx 0.952 \quad (95\%), \\[6pt]
\text{Step 2 (capacity):}\quad
\beta &= 2.303\,(25\ \mathrm{mM})\,\frac{20.0}{(21.0)^2} \approx 2.6\ \mathrm{mM\ per\ pH\ unit}
       \ll \beta_{\max} = \frac{2.303\,(25\ \mathrm{mM})}{4} \approx 14.4\ \mathrm{mM\ per\ pH\ unit}.
\end{aligned}
$$

**Step 1: ratio.** $10^{7.4 - 6.1} = 10^{1.3} \approx 20.0$, so about $95\%$ of the buffer is in the base form.

**Step 2: capacity.** At $\mathrm{pH} - \mathrm{p}K_a = 1.3$, capacity is far below its maximum: almost all buffer is on one side, and added acid can be absorbed but added base cannot.

**Step 3: interpretation.** A closed system with this buffer would be weak. Bicarbonate is effective in the body and in incubators because $\mathrm{CO_2}$ can be exchanged with the gas phase, which makes it an open system; that is why culture media need the correct $\mathrm{CO_2}$ atmosphere to hold their $\mathrm{pH}$.

## Limits of this lesson

$\mathrm{p}K_a$ values are illustrative and treated as constants; activities, temperature dependence and polyprotic coupling are ignored. Nothing here is a recipe for a specific buffer or a statement about any drug.
