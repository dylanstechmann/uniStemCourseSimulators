# Solubility, complexation and competing equilibria

## Learning objectives

1. Calculate stipulated ideal solubility and saturation quotients with correct stoichiometric powers.
2. Combine a solubility relation with a free-ligand complexation balance.
3. Distinguish a conditional threshold calculation from experimentally established selectivity.

## The solid phase matters

A solubility equilibrium relates dissolved activities while the specified solid phase is available. For hypothetical $1:1$ salt $\mathrm{MX(s)} \rightleftharpoons \mathrm{M^+} + \mathrm{X^-}$, define the concentration-form teaching parameter $K_{\mathrm{sp},c} = [\mathrm{M^+}][\mathrm{X^-}]$. If pure water initially contains neither ion and all ideal assumptions apply, molar solubility $s$ sets $[\mathrm{M^+}] = [\mathrm{X^-}] = s$:

$$
\begin{aligned}
K_{\mathrm{sp},c} &= [\mathrm{M^+}][\mathrm{X^-}] = s^2 \implies s = \sqrt{K_{\mathrm{sp},c}}, \\[6pt]
K_{\mathrm{sp},c} &= 10^{-8}\ (\mathrm{mol/L})^2 \implies s = \sqrt{10^{-8}} = 10^{-4}\ \mathrm{mol/L}.
\end{aligned}
$$

A thermodynamic constant would instead use dimensionless activities and the relevant standard states. This amount is not a measured solubility for an actual salt. The solid phase must remain present to impose the equality; if the total added solid is less than the amount required for saturation, it can dissolve fully and leave an undersaturated solution instead.

## Common-ion accounting

With a preexisting free $\mathrm{X^-}$ concentration of $c_0 = 0.0100\ \mathrm{mol/L}$ and no other process, dissolution adds $s$ to both $[\mathrm{M^+}]$ and $[\mathrm{X^-}]$, giving an exact quadratic with a well-justified small-$s$ approximation:

$$
\begin{aligned}
K_{\mathrm{sp},c} &= s(c_0 + s) = s(0.0100 + s) = 10^{-8}\ (\mathrm{mol/L})^2, \\[6pt]
s &= \frac{-0.0100 + \sqrt{(0.0100)^2 + 4 \times 10^{-8}}}{2}
   \approx 9.999 \times 10^{-7}\ \mathrm{mol/L}
   \approx \frac{K_{\mathrm{sp},c}}{0.0100} = 1.0 \times 10^{-6}\ \mathrm{mol/L}.
\end{aligned}
$$

The positive root is approximately $0.000001\ \mathrm{mol/L}$, with the exact correction slightly below that approximation. Using $K_{\mathrm{sp},c}/0.0100$ is justified because $s \ll 0.0100\ \mathrm{mol/L}$; the quadratic equation makes that check explicit.

For a separate hypothetical $1:2$ salt $\mathrm{MX_2(s)} \rightleftharpoons \mathrm{M^{2+}} + 2\mathrm{X^-}$, stipulate $K_{\mathrm{sp},c} = 4 \times 10^{-12}\ (\mathrm{mol/L})^3$ with no preexisting ions. Stoichiometry gives $[\mathrm{M^{2+}}] = s$ and $[\mathrm{X^-}] = 2s$:

$$
K_{\mathrm{sp},c} = [\mathrm{M^{2+}}][\mathrm{X^-}]^2 = s(2s)^2 = 4s^3
  \implies s = \left(\frac{K_{\mathrm{sp},c}}{4}\right)^{1/3}
             = \left(\frac{4 \times 10^{-12}}{4}\right)^{1/3}
             = 10^{-4}\ \mathrm{mol/L}.
$$

Taking a square root here would ignore both stoichiometric powers and the factor of four. Ionic strength and activity corrections are deliberately omitted.

## Quotient and onset

The current ion product $Q_{\mathrm{sp},c}$ can be compared with $K_{\mathrm{sp},c}$ under the same convention. If hypothetical $\mathrm{MX}$ has $[\mathrm{M^+}] = 0.0010\ \mathrm{mol/L}$ and $[\mathrm{X^-}] = 0.000020\ \mathrm{mol/L}$:

$$
\begin{aligned}
Q_{\mathrm{sp},c} &= [\mathrm{M^+}][\mathrm{X^-}]
                   = (0.0010)(0.000020) = 2.0 \times 10^{-8}\ (\mathrm{mol/L})^2, \\[6pt]
\frac{Q_{\mathrm{sp},c}}{K_{\mathrm{sp},c}} &= \frac{2.0 \times 10^{-8}}{1.0 \times 10^{-8}} = 2 > 1.
\end{aligned}
$$

The model is supersaturated with respect to that solid, so precipitation is thermodynamically favored. This does not determine nucleation speed or guarantee instantaneous visible precipitation.

At fixed free $[\mathrm{X^-}] = 0.0100\ \mathrm{mol/L}$, a metal with the stipulated $\mathrm{MX}$ constant reaches saturation at free $[\mathrm{M^+}] = K_{\mathrm{sp},c}/[\mathrm{X^-}] = 10^{-6}\ \mathrm{mol/L}$. A second invented salt with $K_{\mathrm{sp},c} = 10^{-6}\ (\mathrm{mol/L})^2$ under the same $1:1$ convention reaches saturation at free metal $10^{-4}\ \mathrm{mol/L}$. The hundredfold difference creates a conditional threshold interval. It does not yet establish complete separation, purity or practical recovery.

## Complexation changes free metal

Now suppose dissolved $\mathrm{M^+}$ also binds neutral ligand $\mathrm{L}$ to form $\mathrm{ML^+}$, with $K_f = [\mathrm{ML^+}]/([\mathrm{M^+}][\mathrm{L}])$ in the ideal concentration model. If free ligand $l \equiv [\mathrm{L}]$ is externally held fixed, total dissolved metal is $S = [\mathrm{M^+}] + [\mathrm{ML^+}] = [\mathrm{M^+}]\,(1 + K_f l)$. At solid saturation in pure-water $\mathrm{MX}$ with no initial $\mathrm{X^-}$, free $[\mathrm{X^-}]$ equals total dissolved metal $S$ because each dissolved formula unit releases one $\mathrm{X^-}$:

$$
\begin{aligned}
S &= [\mathrm{M^+}] + [\mathrm{ML^+}] = [\mathrm{M^+}]\,(1 + K_f l), \qquad [\mathrm{X^-}] = S, \\[6pt]
K_{\mathrm{sp},c} &= [\mathrm{M^+}][\mathrm{X^-}] = \frac{S}{1 + K_f l}\,S = \frac{S^2}{1 + K_f l}
  \implies S = \sqrt{K_{\mathrm{sp},c}\,(1 + K_f l)}.
\end{aligned}
$$

Take the same $\mathrm{MX}$ constant $K_{\mathrm{sp},c} = 10^{-8}\ (\mathrm{mol/L})^2$, $K_f = 10^4\ \mathrm{L/mol}$, and stipulated free ligand $l = 0.0100\ \mathrm{mol/L}$, so $K_f l = 100$ and $1 + K_f l = 101$:

$$
\begin{aligned}
S &= \sqrt{101 \times 10^{-8}}\ \mathrm{mol/L} \approx 1.00499 \times 10^{-3}\ \mathrm{mol/L}, \\[6pt]
[\mathrm{M^+}] &= \frac{S}{1 + K_f l} = \frac{S}{101} \approx 9.95037 \times 10^{-6}\ \mathrm{mol/L}, \\[6pt]
[\mathrm{ML^+}] &= S - [\mathrm{M^+}] \approx 9.95037 \times 10^{-4}\ \mathrm{mol/L}.
\end{aligned}
$$

Increased total solubility ($S \approx 1.005\ \mathrm{mM} > 0.100\ \mathrm{mM}$) coexists with a roughly tenfold *lower* free metal concentration ($[\mathrm{M^+}] \approx 9.95\ \mu\mathrm{M} < 100\ \mu\mathrm{M}$) because most dissolved metal is complexed.

The fixed-free-ligand condition is essential. If ligand is supplied as a closed analytical total $L_T$, binding consumes it and $l = L_T - [\mathrm{ML^+}]$. Then the simple fixed-$l$ expression no longer applies without solving ligand balance. A real system may also contain several complexes, ligand protonation and competing solids. The current construction deliberately restricts the species and specifies free ligand rather than pretending ligand depletion is absent by default.

## Charge and amount checks

In this hypothetical case, $\mathrm{M^+}$ and $\mathrm{ML^+}$ each carry one positive charge. Their summed concentration $S$ matches free $\mathrm{X^-}$ concentration $S$, preserving electroneutrality while neutral $\mathrm{L}$ supplies no additional charge:

$$
[\mathrm{M^+}] + [\mathrm{ML^+}] = S = [\mathrm{X^-}].
$$

Each complex contains one metal, so total dissolved metal is $[\mathrm{M^+}] + [\mathrm{ML^+}]$. Ligand molecules do not create additional metal when they change how that total is partitioned.

Charge balance would look different for a divalent metal or a charged ligand. A net equilibrium equation can hide spectator ions but cannot remove them from full solution accounting. Changing species charges requires revisiting charge and ligand balances, rather than reusing the same equations because the variable names look similar. Conservation checks help expose a mathematically solvable but chemically incompatible setup.

## Selectivity needs more evidence

A threshold window at specified free-ion conditions provides a model hypothesis for selectivity. As one metal precipitates, free concentrations and ligand occupancy can change, potentially altering the second threshold. A target purity also depends on the amount remaining in solution, competing phases and recovery. Equilibrium onset is not a complete separation calculation.

Observed solid formation can be delayed, and a measured dissolved concentration can include complexes rather than only the free ion used in $K_{\mathrm{sp}}$. Distinguish analytical measurement from species activity. Applying a solubility product directly to total metal in a complexing solution generally answers the wrong question. This lesson provides synthetic balances and no actual separation or handling procedure.

## Worked example

For $\mathrm{MX}$ in pure water, use $s^2 = 10^{-8}$ to get $s = 10^{-4}\ \mathrm{mol/L}$. For common-ion conditions, retain $s$ in $s(0.0100 + s) = 10^{-8}$ and verify the small-change approximation $s \approx 1.0 \times 10^{-6}\ \mathrm{mol/L}$. For $\mathrm{MX_2}$, use $4s^3 = 4 \times 10^{-12}$ rather than $s^2$. In the fixed-free-ligand example, form $1 + K_f l = 101$, solve for total $S \approx 1.00499 \times 10^{-3}\ \mathrm{mol/L}$, then divide by $101$ for free metal $[\mathrm{M^+}] \approx 9.95037 \times 10^{-6}\ \mathrm{mol/L}$. Check the metal and charge totals before interpreting the larger dissolved amount.

## Common mistakes

Do not apply saturation equality after all solid has dissolved. Do not confuse free ions with total analytical concentrations. Match powers to stoichiometry and distinguish onset from complete selectivity.

## Limits of this lesson

All species, constants and observations are synthetic, with no reagent, purification or biological recommendation. Original instruction has substantial AI assistance. The package remains partial, unreviewed and formative-only.
