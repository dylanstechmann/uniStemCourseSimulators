# Coupled acid speciation and charge balance

## Learning objectives

1. Calculate diprotic species fractions at a stipulated hydrogen concentration.
2. Combine analytical mass balance with spectator charge and water equilibrium.
3. Check approximation domains and distinguish imposed $\mathrm{pH}$ from solved $\mathrm{pH}$.

## One family, several forms

A diprotic acid family has three protonation states: $\mathrm{H_2A}$, $\mathrm{HA}^-$, and $\mathrm{A}^{2-}$. Its analytical concentration $C_T$ is their sum, not the concentration of any one form. Two successive dissociation steps define concentration-form teaching parameters $K_1$ and $K_2$ under a declared ideal concentration convention:

$$
\begin{aligned}
C_T &= [\mathrm{H_2A}] + [\mathrm{HA}^-] + [\mathrm{A}^{2-}], \\[6pt]
K_1 &= \frac{[\mathrm{H}^+][\mathrm{HA}^-]}{[\mathrm{H_2A}]}, \qquad
K_2 = \frac{[\mathrm{H}^+][\mathrm{A}^{2-}]}{[\mathrm{HA}^-]}.
\end{aligned}
$$

These dimensional parameters assume a declared ideal concentration convention; they are not silently identical to thermodynamic activity constants in every unit system.

For a synthetic family, stipulate $K_1 = 10^{-5}\ \mathrm{mol/L}$ and $K_2 = 10^{-8}\ \mathrm{mol/L}$. At hydrogen concentration $h \equiv [\mathrm{H}^+] = 10^{-6}\ \mathrm{mol/L}$, the stepwise ratios are $[\mathrm{HA}^-]/[\mathrm{H_2A}] = K_1/h = 10$ and $[\mathrm{A}^{2-}]/[\mathrm{HA}^-] = K_2/h = 0.01$. The second deprotonation is small here but not zero. Treating the family as two independent full-strength monoprotic acids would violate the common total amount $C_T$.

## Fractions derived from ratios

Express both charged species in terms of $[\mathrm{H_2A}]$ using $[\mathrm{HA}^-] = (K_1/h)[\mathrm{H_2A}]$ and $[\mathrm{A}^{2-}] = (K_1 K_2/h^2)[\mathrm{H_2A}]$, then normalize by the family total $C_T$. Multiplying numerator and denominator by $h^2$ yields the common denominator $D$ and the three species fractions $\alpha_0, \alpha_1, \alpha_2$:

$$
\begin{aligned}
D &= h^2 + K_1 h + K_1 K_2, \\[6pt]
\alpha_0 &= \frac{[\mathrm{H_2A}]}{C_T} = \frac{h^2}{D}, \qquad
\alpha_1 = \frac{[\mathrm{HA}^-]}{C_T} = \frac{K_1 h}{D}, \qquad
\alpha_2 = \frac{[\mathrm{A}^{2-}]}{C_T} = \frac{K_1 K_2}{D}, \\[6pt]
\alpha_0 + \alpha_1 + \alpha_2 &= 1.
\end{aligned}
$$

Each fraction is strictly positive for positive parameters and their sum is one. This normalization provides a useful check before multiplying by an analytical concentration.

At the stipulated $h = 10^{-6}\ \mathrm{mol/L}$, dividing each denominator term by $h^2$ gives the dimensionless weights $1$, $K_1/h = 10$, and $K_1 K_2/h^2 = 0.1$, whose sum is $11.1$:

$$
\begin{aligned}
\alpha_0 &= \frac{1}{11.1} \approx 0.090090, \qquad
\alpha_1 = \frac{10}{11.1} \approx 0.900901, \qquad
\alpha_2 = \frac{0.1}{11.1} \approx 0.009009, \\[6pt]
\text{For } C_T = 0.0100\ \mathrm{mol/L}:\quad
[\mathrm{H_2A}] &\approx 0.000901, \quad
[\mathrm{HA}^-] \approx 0.009009, \quad
[\mathrm{A}^{2-}] \approx 0.0000901\ \mathrm{mol/L}.
\end{aligned}
$$

Their sum returns $0.0100\ \mathrm{mol/L}$. Rounding each prematurely can spoil that conservation check.

The mean negative charge per acid-family entity weights the dianion twice:

$$
\bar{z}_- = \alpha_1 + 2\alpha_2 = \frac{10 + 2(0.1)}{11.1} = \frac{10.2}{11.1} \approx 0.918919.
$$

The doubly charged species $\mathrm{A}^{2-}$ contributes twice to electroneutrality, even though it contributes once to family mass balance. A fraction table and a charge table therefore answer different questions. Confusing the two can produce a formally normalized composition that is impossible for the stated spectator inventory.

## Imposed pH is not a solved pH

The fraction calculation assumes $h$ is given. That might describe a mathematical comparison at an imposed $\mathrm{pH}$, not a closed solution prepared with arbitrary amounts. To predict $\mathrm{pH}$ from analytical totals, add electroneutrality and water autoionization. In this teaching model, let $S$ be spectator-cation concentration minus spectator-anion concentration, measured as charge equivalents per litre, with stipulated water parameter $K_{w,c} = 10^{-14}\ (\mathrm{mol/L})^2$:

$$
\begin{aligned}
h + S &= [\mathrm{HA}^-] + 2[\mathrm{A}^{2-}] + [\mathrm{OH}^-]
       = C_T(\alpha_1 + 2\alpha_2) + \frac{K_{w,c}}{h}, \\[6pt]
S &= C_T(\alpha_1 + 2\alpha_2) + \frac{K_{w,c}}{h} - h.
\end{aligned}
$$

For the supplied $C_T = 0.0100\ \mathrm{mol/L}$ and $h = 10^{-6}\ \mathrm{mol/L}$ ($[\mathrm{OH}^-] = K_{w,c}/h = 10^{-8}\ \mathrm{mol/L}$), the spectator difference required for charge balance is:

$$
S = (0.0100)(0.918919) + 1.0 \times 10^{-8} - 1.0 \times 10^{-6}
  \approx 9.18820 \times 10^{-3}\ \mathrm{mol/L}\ \text{of charge equivalents}.
$$

It is neither exactly $C_T$ nor zero. A prescribed $\mathrm{pH}$, analytical concentration and arbitrary spectator amount cannot all be imposed independently without checking their compatibility.

If $S$ is given instead, solve the electroneutrality residual for positive $h$:

$$
R(h) = h + S - C_T\!\left(\frac{K_1 h + 2 K_1 K_2}{h^2 + K_1 h + K_1 K_2}\right) - \frac{K_{w,c}}{h} = 0.
$$

Reject roots that imply negative species or violate the same total. A convenient numerical search can use $\log_{10} h$ to preserve positivity ($h > 0$). The method still assumes the stipulated ideal chemistry and must be checked against both mass and charge balances after solving.

## Limits and dominant forms

When $h \gg K_1$, the $h^2$ term dominates $D$ and the neutral form $\mathrm{H_2A}$ dominates. Between well-separated $K_1$ and $K_2$ ($K_2 \ll h \ll K_1$), the middle term $K_1 h$ dominates and $\mathrm{HA}^-$ can dominate. When $h \ll K_2$, $\mathrm{A}^{2-}$ dominates. These statements follow from comparing denominator terms, not from treating a transition boundary as a sudden all-or-none switch. Near either dissociation scale, multiple forms matter.

In the common amphiprotic approximation for a solution dominated by $\mathrm{HA}^-$ ($S = C_T$):

$$
h \approx \sqrt{K_1 K_2} = \sqrt{\left(10^{-5}\right)\left(10^{-8}\right)} = 10^{-6.5}\ \mathrm{mol/L}
  \implies \mathrm{pH} \approx \frac{\mathrm{p}K_1 + \mathrm{p}K_2}{2} = \frac{5 + 8}{2} = 6.5.
$$

That shortcut requires suitable concentration, well-separated dissociation scales, and negligible interfering contributions. It is not a universal $\mathrm{pH}$ for every mixture containing $\mathrm{HA}^-$. A full residual $R(h)$ can test whether water or other charge contributions invalidate the approximation.

## Perturbation and interpretation

Changing analytical concentration $C_T$ while holding an externally imposed $\mathrm{pH}$ fixed scales every species concentration proportionally ($[\mathrm{H_2A}] = C_T \alpha_0$, etc.) but leaves these ideal fractions unchanged. Changing $C_T$ in a closed solution can instead shift $\mathrm{pH}$ because charge balance changes. The experiment or mathematical constraint determines which comparison is meaningful. The words “dilution changes ionization” need those conditions to be precise.

Activity coefficients, additional complexes, precipitation and temperature-dependent constants can alter actual speciation. The current fraction formulas do not calculate those effects. They remain useful as a transparent bookkeeping model whose assumptions can be examined. A disagreement with a measured $\mathrm{pH}$ would call for calibration and composition evidence, continuing the distinction developed in General Chemistry I.

## Worked example

At $h = 10^{-6}\ \mathrm{mol/L}$, divide the denominator terms by $h^2$ to obtain $1$, $10$, and $0.1$. Normalize by $11.1$ and multiply each fraction by $C_T = 0.0100\ \mathrm{mol/L}$. Compute family negative charge with weight $1$ for $\mathrm{HA}^-$ and weight $2$ for $\mathrm{A}^{2-}$. Add hydroxide $10^{-8}\ \mathrm{mol/L}$ and subtract $h = 10^{-6}\ \mathrm{mol/L}$ to find the required spectator difference $S \approx 9.18820 \times 10^{-3}\ \mathrm{mol/L}$. This calculation gives both a normalized species table and the spectator inventory compatible with the imposed $\mathrm{pH}$.

## Common mistakes

Do not count the doubly charged species twice in mass balance or once in charge balance. Do not use a prescribed $\mathrm{pH}$ as proof that arbitrary analytical amounts are consistent. State the concentration convention and check approximation assumptions.

## Limits of this lesson

Acid identities, constants and totals are synthetic; no reagent preparation or chemical handling procedure is supplied. Original instruction has substantial AI assistance, and the package remains partial, unreviewed and formative-only.
