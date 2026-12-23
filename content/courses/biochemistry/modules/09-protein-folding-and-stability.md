# Protein folding and stability: two-state thermodynamics, denaturant m-values and marginal stability

A protein is useful only in its folded form, and the folded form is held together by a free-energy margin that is surprisingly small: a few tens of kilojoules per mole, about the energy of a handful of hydrogen bonds, separates the functional structure from the unfolded chain. That small margin explains why single mutations can disable a protein, why cells invest heavily in chaperones and degradation machinery, and why the proteostasis theme of the geroscience course matters. This lesson develops the thermodynamics of a two-state protein, shows how a chemical denaturant is used to measure stability, and quantifies what a destabilizing mutation does. All stabilities are synthetic and round.

## Learning objectives

By the end of this lesson, you should be able to:

1. Convert between the free energy of unfolding, the equilibrium constant and the fraction of protein that is folded for a two-state protein.
2. Use the linear dependence of unfolding free energy on denaturant concentration to find a stability in water and a denaturation midpoint.
3. Evaluate how a mutation, temperature or aggregation changes stability, and explain why marginal stability matters for proteostasis.

## A two-state model

In the simplest description, a protein exists as folded (native, $\mathrm{N}$) or unfolded ($\mathrm{U}$) with no populated intermediates: $\mathrm{N} \rightleftharpoons \mathrm{U}$. The unfolding equilibrium constant $K_u$, unfolding free energy $\Delta G_{\mathrm{unfold}}$, and equilibrium fractions $f_N$ and $f_U$ are

$$
\begin{aligned}
K_u &= \frac{[\mathrm{U}]}{[\mathrm{N}]}, \qquad \Delta G_{\mathrm{unfold}} = -R T \ln K_u \iff K_u = \exp\!\left(-\frac{\Delta G_{\mathrm{unfold}}}{R T}\right), \\
f_N &= \frac{[\mathrm{N}]}{[\mathrm{N}] + [\mathrm{U}]} = \frac{1}{1 + K_u}, \qquad f_U = 1 - f_N = \frac{K_u}{1 + K_u}.
\end{aligned}
$$

Under this sign convention, a stable protein has a positive $\Delta G_{\mathrm{unfold}}$ (and a small $K_u$). At $25\;^\circ\mathrm{C}$ ($298.15\;\mathrm{K}$), $R T = 2.479\;\mathrm{kJ/mol}$. Evaluating two illustrative stabilities shows how strongly populations respond to $\Delta G_{\mathrm{unfold}}$:

$$
\begin{aligned}
\Delta G_{\mathrm{unfold}} = 10\;\mathrm{kJ/mol}: &\quad K_u = \exp\!\left(-\frac{10}{2.479}\right) = 0.0177, \qquad f_N = \frac{1}{1.0177} = 0.983 \;(f_U = 1.7\%), \\
\Delta G_{\mathrm{unfold}} = 25\;\mathrm{kJ/mol}: &\quad K_u = \exp\!\left(-\frac{25}{2.479}\right) = 4.2 \times 10^{-5}, \qquad f_N = 0.99996.
\end{aligned}
$$

At $\Delta G_{\mathrm{unfold}} = 10\;\mathrm{kJ/mol}$, about $1.7\%$ of the molecules are unfolded at any moment. At $\Delta G_{\mathrm{unfold}} = 25\;\mathrm{kJ/mol}$, essentially all molecules are folded, yet the unfolded molecules never vanish ($f_U \approx 4.2 \times 10^{-5}$): they are the ones that can aggregate or be degraded. Typical globular proteins have $\Delta G_{\mathrm{unfold}}$ of a few tens of $\mathrm{kJ/mol}$, small compared with the sum of the favorable and unfavorable contributions that produce it. This is called **marginal stability**.

## Measuring stability with a denaturant

Urea and guanidinium chloride unfold proteins in a concentration-dependent way. Over the transition region, the linear extrapolation model (LEM) expresses unfolding free energy as a linear function of denaturant concentration $D = [\mathrm{D}]$:

$$
\begin{aligned}
\Delta G_{\mathrm{unfold}}(D) &= \Delta G_{\mathrm{H_2O}} - m\,D, \\
\Delta G_{\mathrm{unfold}}(C_m) = 0 &\implies C_m = \frac{\Delta G_{\mathrm{H_2O}}}{m}, \\
f_N(D) &= \frac{1}{1 + \exp\!\bigl[-m(C_m - D)/(RT)\bigr]},
\end{aligned}
$$

where $\Delta G_{\mathrm{H_2O}}$ is the stability extrapolated to zero denaturant and the **$m$-value** is the slope, which tends to increase with the solvent-accessible surface area exposed on unfolding ($\Delta\mathrm{ASA}$). The **midpoint** $C_m$ is the denaturant concentration at which half the protein is unfolded ($K_u = 1$, $f_N = 0.5$).

**Synthetic protein:** with $\Delta G_{\mathrm{H_2O}} = 25\;\mathrm{kJ/mol}$ and $m = 10\;\mathrm{kJ\cdot mol^{-1}\cdot M^{-1}}$, the midpoint and bracketing states at $2.0\;\mathrm{M}$ and $3.0\;\mathrm{M}$ are

$$
\begin{aligned}
C_m &= \frac{25\;\mathrm{kJ/mol}}{10\;\mathrm{kJ\cdot mol^{-1}\cdot M^{-1}}} = 2.5\;\mathrm{M}, \qquad \frac{m}{RT} = \frac{10}{2.479} \approx 4.0\;\mathrm{M}^{-1}, \\
D = 2.0\;\mathrm{M}: &\quad \Delta G_{\mathrm{unfold}} = 25 - 10(2.0) = +5.0\;\mathrm{kJ/mol}, \quad K_u = e^{-5.0/2.479} = 0.133, \quad f_N = 0.883, \\
D = 3.0\;\mathrm{M}: &\quad \Delta G_{\mathrm{unfold}} = 25 - 10(3.0) = -5.0\;\mathrm{kJ/mol}, \quad K_u = e^{+5.0/2.479} = 7.52, \quad f_N = 0.117.
\end{aligned}
$$

The folded fraction falls from nearly $1$ to nearly $0$ over about a $1.5\;\mathrm{M}$ range, a sharp transition because each $1\;\mathrm{M}$ change in $[\mathrm{D}]$ shifts the exponent in $K_u$ by $m/(RT) = 4.0\;\mathrm{M}^{-1}$.

The two-state model is an assumption. A protein with a populated intermediate does not give a single, symmetric transition, and different probes (fluorescence, circular dichroism) then report different midpoints. Agreement among probes supports the two-state model.

## What a mutation does

A single amino-acid change shifts the unfolding free energy by $\Delta\Delta G = \Delta G_{\mathrm{unfold}}^{\mathrm{mut}} - \Delta G_{\mathrm{unfold}}^{\mathrm{wt}}$. For a destabilizing mutation with $\Delta\Delta G = -8\;\mathrm{kJ/mol}$ applied to the $\Delta G_{\mathrm{unfold}}^{\mathrm{wt}} = 25\;\mathrm{kJ/mol}$ protein:

$$
\begin{aligned}
\Delta G_{\mathrm{unfold}}^{\mathrm{mut}} &= 25 + (-8) = 17\;\mathrm{kJ/mol}, \\
\frac{K_u^{\mathrm{mut}}}{K_u^{\mathrm{wt}}} &= \exp\!\left(-\frac{\Delta\Delta G}{RT}\right) = \exp\!\left(\frac{8}{2.479}\right) = 25.2, \\
f_U^{\mathrm{mut}} &\approx K_u^{\mathrm{mut}} = 25.2 \times (4.2 \times 10^{-5}) = 1.1 \times 10^{-3}, \qquad f_N^{\mathrm{mut}} = 0.9990 \;(99.90\%).
\end{aligned}
$$

The unfolded population rises about $25$-fold, from $4.2 \times 10^{-5}$ to $1.1 \times 10^{-3}$, yet the protein is still $99.90\%$ folded. That contrast matters: small equilibrium populations can change by orders of magnitude, so a mutation can leave a protein looking fine in a test tube while greatly raising the supply of unfolded molecules that a cell has to handle, and the effect is larger if the protein started with a lower margin.

## Temperature, aggregation and the cell

Temperature dependence of two-state stability follows the Gibbs–Helmholtz relation with unfolding heat-capacity change $\Delta C_p > 0$ referenced to the melting temperature $T_m$ (where $\Delta G_{\mathrm{unfold}}(T_m) = 0$):

$$
\Delta G_{\mathrm{unfold}}(T) = \Delta H_m\!\left(1 - \frac{T}{T_m}\right) - \Delta C_p\!\left[(T_m - T) + T\ln\!\left(\frac{T}{T_m}\right)\right].
$$

- **Temperature.** Heating increases the unfolded population and eventually unfolds the protein at the melting temperature $T_m$. A protein with lower stability has a lower $T_m$.
- **Aggregation.** Unfolded or partly unfolded molecules expose hydrophobic surfaces and can form aggregates. This makes the unfolded population dangerous even when $f_U$ is small.
- **The cell.** Chaperones help folding and refolding, and proteins that cannot fold are tagged for degradation. A larger load of unfolded protein, from mutation, stress or a declining quality-control system, can overwhelm these systems. The geroscience lesson on proteostasis describes the quality-control systems and the evidence about their decline with age.

## Common mistakes

- Mixing up the sign: $\Delta G_{\mathrm{unfold}}$ is positive for a stable protein, whereas $\Delta G_{\mathrm{fold}} = -\Delta G_{\mathrm{unfold}}$ is negative.
- Using $RT$ at $37\;^\circ\mathrm{C}$ ($2.577\;\mathrm{kJ/mol}$, or $2.579\;\mathrm{kJ/mol}$ at $310.15\;\mathrm{K}$) for an in-vitro experiment at $25\;^\circ\mathrm{C}$ ($2.479\;\mathrm{kJ/mol}$).
- Reading the denaturant midpoint $C_m$ as the stability in water; the stability is $\Delta G_{\mathrm{H_2O}} = m \times C_m$.
- Assuming that an equally stable protein has an equal midpoint, when the $m$-value differs between proteins.
- Treating a $99.9\%$ folded protein as unaffected by a mutation that raises its unfolded fraction $25$-fold.
- Applying the two-state formulas to a protein with a stable intermediate.

## Worked example

**Problem.** A second synthetic protein has $\Delta G_{\mathrm{H_2O}} = 18\;\mathrm{kJ/mol}$ and $m = 12\;\mathrm{kJ\cdot mol^{-1}\cdot M^{-1}}$. Find its midpoint $C_m$, and the fraction unfolded at $1.0\;\mathrm{M}$ denaturant.

**Step 1–3: midpoint, stability at $1.0\;\mathrm{M}$, and equilibrium populations ($RT = 2.479\;\mathrm{kJ/mol}$).**

$$
\begin{aligned}
C_m &= \frac{\Delta G_{\mathrm{H_2O}}}{m} = \frac{18}{12} = 1.5\;\mathrm{M}, \\
\Delta G_{\mathrm{unfold}}(1.0\;\mathrm{M}) &= 18 - 12 \times 1.0 = 6.0\;\mathrm{kJ/mol}, \\
K_u &= \exp\!\left(-\frac{6.0}{2.479}\right) = 0.089, \qquad f_N = \frac{1}{1 + 0.089} = 0.918, \qquad f_U = 1 - 0.918 = 0.082.
\end{aligned}
$$

**Step 4: comparison.** At the same $1.0\;\mathrm{M}$ denaturant, the first protein has $\Delta G_{\mathrm{unfold}} = 25 - 10(1.0) = 15\;\mathrm{kJ/mol}$ and $f_U \approx e^{-15/2.479} = 0.0023$, so the second protein, with the lower stability in water, shows far more unfolding at the same concentration.

## Limits of this lesson

All stabilities and $m$-values are synthetic. The linear extrapolation can fail far from the transition region, real unfolding often has intermediates, and in a cell chaperones, crowding and binding partners change the stability. The lesson gives no laboratory protocol.
