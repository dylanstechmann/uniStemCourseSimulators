# Binding equilibria: dissociation constants, ligand depletion and cooperative binding

Almost everything a protein does begins with binding: a receptor binds a hormone, an antibody binds an antigen, hemoglobin binds oxygen. A single number, the dissociation constant, summarizes how tightly a ligand binds, and simple equations predict how much is bound at a given concentration. Two complications matter in practice: when the receptor is as concentrated as the ligand, the free ligand is depleted and the simple equation misleads; and when binding sites interact, the binding curve becomes sigmoidal, which is how hemoglobin delivers oxygen efficiently. This lesson computes each with synthetic and textbook-like values.

## Learning objectives

By the end of this lesson, you should be able to:

1. Use the dissociation constant to compute fractional occupancy at a given free ligand concentration and interpret $K_d$.
2. Account for ligand depletion with the exact quadratic solution and judge when the simple hyperbolic equation is adequate.
3. Use the Hill equation to describe cooperative binding and compare oxygen unloading by cooperative and non-cooperative carriers.

## The dissociation constant

For a reversible $1:1$ equilibrium $\mathrm{R} + \mathrm{L} \rightleftharpoons \mathrm{RL}$, the dissociation constant $K_d$ has units of concentration, and fractional occupancy $\theta$ (the fraction of receptors with ligand bound) is

$$
\begin{aligned}
K_d &= \frac{[\mathrm{R}][\mathrm{L}]_{\mathrm{free}}}{[\mathrm{RL}]}, \\
\theta &= \frac{[\mathrm{RL}]}{[\mathrm{R}] + [\mathrm{RL}]} = \frac{[\mathrm{L}]_{\mathrm{free}}}{K_d + [\mathrm{L}]_{\mathrm{free}}}.
\end{aligned}
$$

$K_d$ is the free ligand concentration at which half the receptors are occupied ($\theta = 0.5$). With synthetic $K_d = 10\;\mathrm{nM}$ and free ligand $[\mathrm{L}]_{\mathrm{free}} = 30\;\mathrm{nM}$,

$$
\theta = \frac{30\;\mathrm{nM}}{10\;\mathrm{nM} + 30\;\mathrm{nM}} = 0.75.
$$

Lower $K_d$ means tighter binding. The equation has the same hyperbolic form as Michaelis–Menten kinetics, but $K_d$ is a true equilibrium constant, whereas $K_m$ generally is not.

## Ligand depletion

The hyperbolic equation uses free ligand $[\mathrm{L}]_{\mathrm{free}}$. In many experiments only the total amounts added ($R_T$ and $L_T$) are known. Near the midpoint of a titration, a receptor concentration much smaller than $K_d$ ($R_T \ll K_d$) usually makes depletion modest. The more direct check is whether the predicted bound amount is small relative to $L_T$; if not, substitute mass balance ($[\mathrm{R}]_{\mathrm{free}} = R_T - x$ and $[\mathrm{L}]_{\mathrm{free}} = L_T - x$, where $x = [\mathrm{RL}]$) into $K_d = [\mathrm{R}]_{\mathrm{free}}[\mathrm{L}]_{\mathrm{free}}/x$ to obtain the exact quadratic equation and its unique physically admissible root ($0 \le x \le \min(R_T, L_T)$):

$$
\begin{aligned}
K_d &= \frac{(R_T - x)(L_T - x)}{x} \implies x^2 - (R_T + L_T + K_d)\,x + R_T L_T = 0, \\
[\mathrm{RL}] = x &= \frac{(R_T + L_T + K_d) - \sqrt{(R_T + L_T + K_d)^2 - 4 R_T L_T}}{2}.
\end{aligned}
$$

With $R_T = L_T = 50\;\mathrm{nM}$ and $K_d = 10\;\mathrm{nM}$ ($R_T + L_T + K_d = 110\;\mathrm{nM}$):

$$
\begin{aligned}
[\mathrm{RL}]_{\mathrm{exact}} &= \frac{110 - \sqrt{110^2 - 4(50)(50)}}{2} = \frac{110 - \sqrt{12{,}100 - 10{,}000}}{2} = \frac{110 - 45.83}{2} \approx 32.1\;\mathrm{nM}, \\
[\mathrm{RL}]_{\mathrm{no\ depletion}} &= R_T\,\frac{L_T}{K_d + L_T} = 50 \times \frac{50}{10 + 50} \approx 41.7\;\mathrm{nM} \qquad (+30\%\text{ overestimate}).
\end{aligned}
$$

Ligand depletion also distorts apparent $K_d$ values measured by titration. A practical rule: keep the receptor concentration well below $K_d$ (by tenfold or more) or use the exact quadratic solution.

**Check the model against the amounts.** Let $R_T = 20\;\mathrm{nM}$, $L_T = 60\;\mathrm{nM}$, and $K_d = 15\;\mathrm{nM}$, so $R_T + L_T + K_d = 95\;\mathrm{nM}$. Taking $x = [\mathrm{RL}]$, the smaller physical root and mass-balance check are

$$
\begin{aligned}
x &= \frac{95 - \sqrt{95^2 - 4 \cdot 20 \cdot 60}}{2} = \frac{95 - \sqrt{9025 - 4800}}{2} = \frac{95 - 65}{2} = 15\;\mathrm{nM}, \\
[\mathrm{R}]_{\mathrm{free}} &= 20 - 15 = 5\;\mathrm{nM}, \qquad [\mathrm{L}]_{\mathrm{free}} = 60 - 15 = 45\;\mathrm{nM}, \\
K_{d,\mathrm{check}} &= \frac{[\mathrm{R}]_{\mathrm{free}}[\mathrm{L}]_{\mathrm{free}}}{[\mathrm{RL}]} = \frac{5 \times 45}{15} = 15\;\mathrm{nM}, \qquad \theta = \frac{15}{20} = 0.75.
\end{aligned}
$$

The mass-balance check gives $5\;\mathrm{nM}$ free receptor and $45\;\mathrm{nM}$ free ligand, and $(5 \times 45)/15 = 15\;\mathrm{nM}$ recovers the stated $K_d$. Occupancy is $15/20 = 0.75$, while replacing free ligand with the $60\;\mathrm{nM}$ total would predict $20 \times 60/(15 + 60) = 16\;\mathrm{nM}$ bound. That is a 1 nM, or 6.7%, overestimate relative to the exact $15\;\mathrm{nM}$. The result also passes a quick bound check: complex cannot exceed the smaller total, $20\;\mathrm{nM}$. This quadratic assumes a single $1:1$ equilibrium, known active totals, negligible competing or nonspecific binding, and an equilibrated sample; violating those assumptions calls for a different model, not just a different root.

## Cooperative binding and the Hill equation

When a protein has several sites that influence each other, binding at one site can raise affinity at the others. The binding curve then becomes sigmoidal and is often summarized by the Hill equation and its log-odds form:

$$
\begin{aligned}
Y &= \frac{P^n}{P_{50}^n + P^n}, \\
\log_{10}\!\left(\frac{Y}{1 - Y}\right) &= n\log_{10} P - n\log_{10} P_{50},
\end{aligned}
$$

with $n$ the Hill coefficient ($n = 1$ for independent sites; $n > 1$ for positive cooperativity) and $P_{50}$ the concentration or partial pressure at half saturation. $n$ is an empirical steepness parameter, not the number of sites; it is at most the number of sites.

**Oxygen delivery.** Comparing a hemoglobin-like cooperative carrier ($n = 2.8$, $P_{50} = 26\;\mathrm{mmHg}$) against a non-cooperative, myoglobin-like carrier ($n = 1$, $P_{50} = 2.8\;\mathrm{mmHg}$) between lung ($P = 100\;\mathrm{mmHg}$) and resting tissue ($P = 40\;\mathrm{mmHg}$):

$$
\begin{aligned}
\text{Hemoglobin-like }(n = 2.8,\; P_{50} = 26\;\mathrm{mmHg}): &\quad Y_{\mathrm{lung}} = \frac{100^{2.8}}{26^{2.8} + 100^{2.8}} = 0.978\;(97.8\%), \\
&\quad Y_{\mathrm{tissue}} = \frac{40^{2.8}}{26^{2.8} + 40^{2.8}} = 0.770\;(77.0\%), \\
&\quad \Delta Y_{\mathrm{Hb}} = 97.8\% - 77.0\% = 20.8\%, \\
\text{Myoglobin-like }(n = 1,\; P_{50} = 2.8\;\mathrm{mmHg}): &\quad Y_{\mathrm{lung}} = \frac{100}{2.8 + 100} = 0.973\;(97.3\%), \\
&\quad Y_{\mathrm{tissue}} = \frac{40}{2.8 + 40} = 0.935\;(93.5\%), \\
&\quad \Delta Y_{\mathrm{Mb}} = 97.3\% - 93.5\% = 3.8\%.
\end{aligned}
$$

The sigmoid curve is steep in exactly the range between lung and tissue pressures, which is what makes cooperative binding effective for transport. Factors such as lower $\mathrm{pH}$, higher $\mathrm{CO}_2$ and $2,3$-bisphosphoglycerate shift hemoglobin's $P_{50}$ to the right, increasing unloading in active tissue.

## Measuring binding in practice

$K_d$ is measured by titrating one partner and recording a signal that reports the bound fraction: fluorescence, radioactivity, a change in heat (isothermal titration calorimetry) or a change in mass on a sensor surface. Each method has its own assumptions. A signal may not be strictly proportional to occupancy, nonspecific binding has to be measured separately and subtracted, and equilibrium must actually be reached: tight binders can take hours to equilibrate at low concentrations. Reporting the receptor concentration, the incubation time and how nonspecific binding was handled lets a reader judge whether a reported $K_d$ is an affinity or an artifact of the assay.

## Common mistakes

- Using total ligand in $\theta = [\mathrm{L}]/(K_d + [\mathrm{L}])$ when the receptor concentration is comparable to $K_d$.
- Reading the Hill coefficient $n$ as the number of binding sites.
- Equating $K_m$ with $K_d$.
- Comparing saturations at a single pressure instead of the difference $\Delta Y = Y_{\mathrm{load}} - Y_{\mathrm{unload}}$ between loading and unloading pressures.

## Worked example

**Problem.** If $P_{50}$ shifts from $26$ to $30\;\mathrm{mmHg}$ (more acidic tissue) with $n = 2.8$ unchanged, how much more oxygen is unloaded between $100$ and $40\;\mathrm{mmHg}$?

**Step 1 & 2: evaluate saturations at $100$ and $40\;\mathrm{mmHg}$.**

$$
\begin{aligned}
Y(100\;\mathrm{mmHg}) &= \frac{100^{2.8}}{30^{2.8} + 100^{2.8}} = 0.967 \;(96.7\%), \\
Y(40\;\mathrm{mmHg}) &= \frac{40^{2.8}}{30^{2.8} + 40^{2.8}} = 0.691 \;(69.1\%), \\
\Delta Y &= Y(100\;\mathrm{mmHg}) - Y(40\;\mathrm{mmHg}) = 96.7\% - 69.1\% = 27.6\%.
\end{aligned}
$$

**Step 3: interpret.** Unloading is now $27.6\%$, up from $20.8\%$ (a gain of $+6.8$ percentage points): a rightward shift barely affects loading in the lungs ($97.8\% \to 96.7\%$) while markedly increasing delivery to tissue.

## Limits of this lesson

Values are synthetic or rounded textbook-like numbers, and concentrations are treated as activities. Real oxygen binding depends on temperature, $\mathrm{pH}$ and allosteric effectors that this summary treats only qualitatively.
