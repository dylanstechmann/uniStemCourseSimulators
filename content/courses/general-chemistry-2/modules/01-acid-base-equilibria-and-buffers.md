# Acid-base equilibria and buffers

A weak acid does not dissociate completely. Its equilibrium links the acid form $\mathrm{HA}$, the conjugate-base form $\mathrm{A}^-$, and hydrogen ion $\mathrm{H}^+$. A buffer contains appreciable amounts of both $\mathrm{HA}$ and $\mathrm{A}^-$, so it can consume added strong base or strong acid while shifting their ratio. The ratio helps estimate $\mathrm{pH}$; the total amount of buffer helps determine how much addition it can absorb.

## Relate Ka to acid dissociation

For the monoprotic acid dissociation equilibrium

$$
\mathrm{HA} \rightleftharpoons \mathrm{H}^+ + \mathrm{A}^-,
$$

the thermodynamic equilibrium constant is expressed in terms of dimensionless activities $a_i = \gamma_i c_i / c^\circ$ (with standard concentration $c^\circ = 1\ \mathrm{mol/L}$):

$$
\begin{aligned}
K_a &= \frac{a_{\mathrm{H}^+}\, a_{\mathrm{A}^-}}{a_{\mathrm{HA}}}
     = \left(\frac{\gamma_{\mathrm{H}^+}\,\gamma_{\mathrm{A}^-}}{\gamma_{\mathrm{HA}}}\right)
       \frac{[\mathrm{H}^+][\mathrm{A}^-]}{[\mathrm{HA}]\, c^\circ}, \\[6pt]
\mathrm{p}K_a &= -\log_{10} K_a.
\end{aligned}
$$

Activities account for nonideal interactions. In a sufficiently dilute solution with modest activity effects ($\gamma_i \approx 1$), activities can be approximated by concentrations relative to the standard concentration. In that approximation, $K_a \approx [\mathrm{H}^+][\mathrm{A}^-] / [\mathrm{HA}]$ (omitting the numerical factor $c^\circ = 1\ \mathrm{M}$). Smaller $\mathrm{p}K_a$ means a larger $K_a$ and a stronger acid under the stated conditions.

For a solution made from a formal concentration $C$ of a weak monoprotic acid, neglect water autoionization and let $x$ dissociate so that $[\mathrm{H}^+] = [\mathrm{A}^-] = x$ and $[\mathrm{HA}] = C - x$. Substituting into the concentration-form equilibrium constant yields an exact quadratic equation for $x$:

$$
\begin{aligned}
K_a &= \frac{x^2}{C - x} \implies x^2 + K_a x - K_a C = 0, \\[6pt]
x &= \frac{-K_a + \sqrt{K_a^2 + 4 K_a C}}{2}
   \approx \sqrt{K_a C} \qquad \text{when } x \ll C.
\end{aligned}
$$

When dissociation is small relative to $C$, the approximation $C - x \approx C$ gives $x \approx \sqrt{K_a C}$. For example, at $K_a = 1.0 \times 10^{-5}$ and $C = 0.10\ \mathrm{M}$, the exact quadratic root is $x = 9.950 \times 10^{-4}\ \mathrm{M}$ while $\sqrt{K_a C} = 1.00 \times 10^{-3}\ \mathrm{M}$ (a relative difference under $1\%$). This estimate needs to be checked against the small-dissociation assumption; if $x$ is not small or if water contributes appreciably, solve the full mass and charge balances instead:

$$
\begin{aligned}
C_T &= [\mathrm{HA}] + [\mathrm{A}^-], \qquad K_w = [\mathrm{H}^+][\mathrm{OH}^-], \\[4pt]
[\mathrm{H}^+] + [\mathrm{M}^+]_{\mathrm{spectator}} &= [\mathrm{A}^-] + [\mathrm{OH}^-]
= C_T\,\frac{K_a}{K_a + [\mathrm{H}^+]} + \frac{K_w}{[\mathrm{H}^+]}.
\end{aligned}
$$

The equilibrium model also assumes temperature and other conditions are specified, because $K_a$ depends on conditions.

## Derive the buffer pH relation

Starting from the concentration form of the equilibrium expression, isolate $[\mathrm{H}^+]$ and take negative base-$10$ logarithms on both sides:

$$
\begin{aligned}
[\mathrm{H}^+] &\approx K_a\,\frac{[\mathrm{HA}]}{[\mathrm{A}^-]} \\[6pt]
-\log_{10}[\mathrm{H}^+] &\approx -\log_{10} K_a - \log_{10}\!\left(\frac{[\mathrm{HA}]}{[\mathrm{A}^-]}\right) \\[6pt]
\mathrm{pH} &\approx \mathrm{p}K_a + \log_{10}\!\left(\frac{[\mathrm{A}^-]}{[\mathrm{HA}]}\right)
             = \mathrm{p}K_a + \log_{10}\!\left(\frac{n_{\mathrm{A}^-}}{n_{\mathrm{HA}}}\right).
\end{aligned}
$$

This is the Henderson–Hasselbalch approximation. The ratio is dimensionless, so the logarithm is defined, and the common solution volume $V$ cancels between $[\mathrm{A}^-] = n_{\mathrm{A}^-}/V$ and $[\mathrm{HA}] = n_{\mathrm{HA}}/V$. A tenfold excess of $\mathrm{A}^-$ over $\mathrm{HA}$ puts the approximate $\mathrm{pH}$ one unit above $\mathrm{p}K_a$; equal amounts give $\mathrm{pH} \approx \mathrm{p}K_a$. The equation is most useful when both forms are present in appreciable amounts, the ratio is not extreme (often roughly $0.1$ to $10$ for introductory estimates), water autoionization is small, and activity effects are modest. It is not an exact identity for arbitrary concentrations or conditions.

**Worked estimate.** For two illustrative concentration-approximation cases:

$$
\begin{aligned}
\mathrm{p}K_a = 7.2,\ \frac{[\mathrm{A}^-]}{[\mathrm{HA}]} = 10
&\implies \mathrm{pH} \approx 7.2 + \log_{10}(10) = 8.2, \\[6pt]
\mathrm{p}K_a = 4.76,\ [\mathrm{A}^-] = 0.20\ \mathrm{M},\ [\mathrm{HA}] = 0.10\ \mathrm{M}
&\implies \mathrm{pH} \approx 4.76 + \log_{10}\!\left(\frac{0.20}{0.10}\right) = 4.76 + \log_{10}(2) \approx 5.06.
\end{aligned}
$$

These are estimates under the stated concentration approximation, not a calibration or prediction for a real sample.

## Neutralize first, then re-equilibrate

When strong acid or base is added, first account for the fast stoichiometric reaction with the buffer forms. Added $\mathrm{H}^+$ converts $\mathrm{A}^-$ to $\mathrm{HA}$; added $\mathrm{OH}^-$ converts $\mathrm{HA}$ to $\mathrm{A}^-$. Update the amounts, check that neither buffer form has been exhausted, and only then use the new ratio in the equilibrium approximation. Applying Henderson–Hasselbalch to the starting ratio after a substantial addition gives the wrong state.

**Synthetic addition.** Begin with $n_{\mathrm{A}^-,0} = 10\ \mathrm{mmol}$ of $\mathrm{A}^-$ and $n_{\mathrm{HA},0} = 10\ \mathrm{mmol}$ of $\mathrm{HA}$, so the initial ratio is $1$ and the approximate $\mathrm{pH}$ is $\mathrm{p}K_a$. Adding $\Delta n_{\mathrm{H}^+} = 1\ \mathrm{mmol}$ of strong acid consumes about $1\ \mathrm{mmol}$ $\mathrm{A}^-$ and forms $1\ \mathrm{mmol}$ $\mathrm{HA}$:

$$
\begin{aligned}
n_{\mathrm{A}^-} &= n_{\mathrm{A}^-,0} - \Delta n_{\mathrm{H}^+} = 10 - 1 = 9\ \mathrm{mmol}, \\[4pt]
n_{\mathrm{HA}} &= n_{\mathrm{HA},0} + \Delta n_{\mathrm{H}^+} = 10 + 1 = 11\ \mathrm{mmol}, \\[4pt]
\Delta\mathrm{pH} &= \mathrm{pH}_{\mathrm{final}} - \mathrm{pH}_{\mathrm{initial}}
                  \approx \log_{10}\!\left(\frac{9}{11}\right) \approx -0.087.
\end{aligned}
$$

Before the small re-equilibration adjustment, the amounts are $9$ and $11\ \mathrm{mmol}$, so the estimated shift is $-0.087$ $\mathrm{pH}$ units. The ratio changed even though the total buffer amount stayed $20\ \mathrm{mmol}$. This mole-accounting example is idealized and gives no laboratory preparation or handling instructions.

For a strong-base addition, the same accounting runs in the opposite direction: consume $\mathrm{HA}$ and form $\mathrm{A}^-$. If the added amount exceeds the available component, the buffer model no longer applies in that form; determine the remaining strong acid/base and then solve the appropriate equilibrium. Near low concentrations or extreme $\mathrm{pH}$, include water ionization and use charge balance as well as mass balance.

## Distinguish pH from buffer capacity

At fixed conditions, total buffer concentration $C_T = [\mathrm{HA}] + [\mathrm{A}^-]$ and the ratio play different roles. The ratio sets the approximate $\mathrm{pH}$, while $C_T$ helps determine how much strong acid or base is needed to change that ratio. Diluting a buffer without changing the ratio leaves the Henderson–Hasselbalch $\mathrm{pH}$ estimate unchanged, but reduces the amount of added acid or base it can absorb.

For an ideal monoprotic buffer, neglecting water autoionization and activity corrections, strong-base addition per unit volume equals the increase in conjugate base, $\mathrm{d}c_{\mathrm{base}} = \mathrm{d}[\mathrm{A}^-] = C_T\,\mathrm{d}\!\left(\frac{K_a}{K_a + [\mathrm{H}^+]}\right)$. Using $\frac{\mathrm{d}[\mathrm{H}^+]}{\mathrm{d}(\mathrm{pH})} = -(\ln 10)\,[\mathrm{H}^+]$, the buffer capacity $\beta$ per unit volume is:

$$
\begin{aligned}
\beta &= \frac{1}{V}\frac{\mathrm{d}n_{\mathrm{base}}}{\mathrm{d}(\mathrm{pH})}
       = \frac{\mathrm{d}[\mathrm{A}^-]}{\mathrm{d}[\mathrm{H}^+]}\,\frac{\mathrm{d}[\mathrm{H}^+]}{\mathrm{d}(\mathrm{pH})}
       = \left(-\frac{C_T K_a}{(K_a + [\mathrm{H}^+])^2}\right)\left(-(\ln 10)\,[\mathrm{H}^+]\right) \\[6pt]
      &= (\ln 10)\, C_T\,\frac{K_a[\mathrm{H}^+]}{(K_a + [\mathrm{H}^+])^2}
       \approx 2.303\, C_T\,\frac{K_a[\mathrm{H}^+]}{(K_a + [\mathrm{H}^+])^2}.
\end{aligned}
$$

Setting $\mathrm{d}\beta / \mathrm{d}[\mathrm{H}^+] = 0$ shows that $\beta$ is largest when $[\mathrm{H}^+] = K_a$, equivalent to $\mathrm{pH} = \mathrm{p}K_a$:

$$
\beta_{\max} = (\ln 10)\, C_T\,\frac{K_a^2}{(2 K_a)^2} = \frac{\ln 10}{4}\,C_T \approx 0.576\,C_T.
$$

For a synthetic $C_T = 0.10\ \mathrm{M}$ buffer, the ideal maximum is about $0.0576\ \mathrm{mol/(L\cdot pH\ unit)}$. This is a local slope near equilibrium, not an amount that can be added while keeping the $\mathrm{pH}$ exactly fixed; the buffer ratio and $\mathrm{pH}$ change as material is added.

## Common mistakes and model limits

- Using the initial buffer ratio after strong acid or base has reacted; update the mole balance first.
- Treating $\mathrm{pH} = \mathrm{p}K_a$ as a universal rule; it holds in the approximation when acid and conjugate base activities are equal.
- Inferring high buffer capacity from $\mathrm{pH}$ alone; total concentration matters as well as the ratio.
- Taking a logarithm of a dimensional quantity instead of a ratio.
- Using concentration ratios when activity effects, water autoionization, depletion, or extreme $\mathrm{pH}$ make those approximations inadequate.

The equations here are equilibrium and amount-accounting models for formative calculations. They do not specify any real buffer recipe, chemical handling procedure, biological compatibility, or $\mathrm{pH}$-control protocol.
