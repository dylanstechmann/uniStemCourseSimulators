# Proton-coupled complexation with finite ligand pools

A binding constant uses the free binding species, not the analytical total ligand. If that species can also be protonated, binding and acid dissociation compete for the same finite pool. If $\mathrm{pH}$ is not externally fixed, electroneutrality couples those equilibria to the hydrogen concentration. This reading develops the complete selected model rather than inserting a $\mathrm{pH}$-dependent constant without checking its boundary conditions. Review [acid/charge balance](09-coupled-acid-speciation-and-charge-balance.md) and [ligand balance](13-ligand-balance-and-coordination-models.md). All species labels, constants and totals are fictional teaching values.

## Species and conventions first

Use a neutral acid $\mathrm{HL}$, its singly negative binding form $\mathrm{L}^-$, free metal $\mathrm{M}^{2+}$, and complex $\mathrm{ML}^+$. Let $h = [\mathrm{H}^+]$, $l = [\mathrm{L}^-]$, $m = [\mathrm{M}^{2+}]$, and $x = [\mathrm{ML}^+]$. Under an ideal concentration convention, the coupled equilibria and analytical conservation totals are:

$$
\begin{aligned}
\mathrm{HL} \rightleftharpoons \mathrm{H}^+ + \mathrm{L}^-:\quad & K_a = \frac{h\,l}{[\mathrm{HL}]}\ (\mathrm{mol/L}), \\[4pt]
\mathrm{M}^{2+} + \mathrm{L}^- \rightleftharpoons \mathrm{ML}^+:\quad & K_f = \frac{x}{m\,l}\ (\mathrm{L/mol}), \qquad
K_{w,c} = h[\mathrm{OH}^-]\ (\mathrm{mol/L})^2, \\[6pt]
\text{Mass balances}:\quad & M_T = m + x, \qquad L_T = [\mathrm{HL}] + l + x.
\end{aligned}
$$

Both reactions conserve charge. These concentration parameters are declared model inputs; real thermodynamic equilibrium constants use dimensionless activities. A ligand entity appears once in each of its chemical forms; metal charge and ligand charge do not replace those amount counts.

Let $S$ be the concentration of fixed spectator-anion charge minus fixed spectator-cation charge, in equivalents per liter. Electroneutrality couples every charged species:

$$
h + 2m + x - l - \frac{K_{w,c}}{h} - S = 0.
$$

The factors $2$ and $1$ count free-metal ($\mathrm{M}^{2+}$) and complex ($\mathrm{ML}^+$) charge. The spectator difference $S$ can encode a declared background inventory but cannot be chosen independently after all other closed-solution conditions are fixed. No preparation or chemical-handling procedure is implied by these abstract inventories.

## Reduce the binding problem at a specified h

Acid dissociation implies $l / [\mathrm{HL}] = K_a / h$. Among unbound ligand ($L_T - x = [\mathrm{HL}] + l$), the deprotonated binding-form fraction is $\alpha = K_a / (K_a + h)$. Substituting $l = \alpha(L_T - x)$, $[\mathrm{HL}] = (1 - \alpha)(L_T - x)$, and $m = M_T - x$ into $x = K_f m l$ yields the single bounded binding equation:

$$
\begin{aligned}
\alpha &= \frac{l}{[\mathrm{HL}] + l} = \frac{K_a}{K_a + h}, \\[6pt]
l &= \alpha(L_T - x), \qquad [\mathrm{HL}] = (1 - \alpha)(L_T - x), \qquad m = M_T - x, \\[6pt]
x &= K_f \alpha\,(M_T - x)(L_T - x), \qquad 0 \le x \le \min(M_T, L_T).
\end{aligned}
$$

The conditional constant $K_f \alpha$ applies to the unbound ligand pool $L_T - x$ under the supplied $h$. It does not turn analytical $L_T$ into free $l$. Retain only roots satisfying $0 \le x \le \min(M_T, L_T)$, reconstruct all species, and check both totals and the original equilibrium quotient. An algebraic second root can violate the amount bounds. A numerical root search on the bounded $x$ interval avoids accepting such a root and can reduce subtractive cancellation from a quadratic formula.

Define the residual $f(x) = x - K_f \alpha\,(M_T - x)(L_T - x)$ on $[0,\, \min(M_T, L_T)]$:

$$
\begin{aligned}
f(0) &= -K_f \alpha M_T L_T \le 0, \qquad f\!\left(\min(M_T, L_T)\right) = \min(M_T, L_T) \ge 0, \\[6pt]
f'(x) &= 1 + K_f \alpha\,(M_T + L_T - 2x) > 0 \qquad \text{for all } x \in \left[0,\, \min(M_T, L_T)\right].
\end{aligned}
$$

Because $f$ increases strictly from a nonpositive value at $x = 0$ to a nonnegative value at the upper bound, the selected one-complex model has a unique admissible root for fixed positive $h$ and constants, apart from trivial zero-total boundary cases. That conclusion concerns this declared model, not every real metal/ligand system.

## Worked species and charge ledger

Stipulate $h = 1.0 \times 10^{-5}\ \mathrm{mol/L}$, $K_a = 5.0 \times 10^{-6}\ \mathrm{mol/L}$, $M_T = 0.0010\ \mathrm{mol/L}$, $L_T = 0.0015\ \mathrm{mol/L}$, $K_f = 5000\ \mathrm{L/mol}$, and $K_{w,c} = 10^{-14}\ (\mathrm{mol/L})^2$:

$$
\begin{aligned}
\alpha &= \frac{5.0 \times 10^{-6}}{5.0 \times 10^{-6} + 1.0 \times 10^{-5}} = \frac{1}{3}, \qquad
K_f \alpha = \frac{5000}{3}\ \mathrm{L/mol}, \\[6pt]
x &= 0.0006\ \mathrm{mol/L}, \quad
m = 0.0010 - 0.0006 = 0.0004\ \mathrm{mol/L}, \\[4pt]
l &= \frac{1}{3}(0.0015 - 0.0006) = 0.0003\ \mathrm{mol/L}, \quad
[\mathrm{HL}] = \frac{2}{3}(0.0009) = 0.0006\ \mathrm{mol/L}.
\end{aligned}
$$

Verify conservation and equilibrium directly: $L_T = 0.0006 + 0.0003 + 0.0006 = 0.0015\ \mathrm{mol/L}$, and $x / (m l) = 0.0006 / (0.0004 \times 0.0003) = 5000\ \mathrm{L/mol}$. With $[\mathrm{OH}^-] = K_{w,c}/h = 10^{-9}\ \mathrm{mol/L}$, the compatible spectator difference is:

$$
\begin{aligned}
S &= h + 2m + x - l - [\mathrm{OH}^-] \\[4pt]
  &= 1.0 \times 10^{-5} + 2(0.0004) + 0.0006 - 0.0003 - 1.0 \times 10^{-9}
   = 1.109999 \times 10^{-3}\ \mathrm{equivalents/L}.
\end{aligned}
$$

A claim that this same closed inventory also has an arbitrary $S = 0$ would violate charge balance. If $h$ is imposed by an external reservoir, the reservoir can provide charge/protons; if $S$ is fixed in a closed calculation, $h$ must be solved. Those are different boundary conditions.

## Solve the closed problem in positive variables

When $M_T$, $L_T$, $S$, and constants are specified, evaluate $\alpha(h)$ at a trial positive $h$, solve the bounded binding equation for $x(h)$, and then evaluate the electroneutrality residual:

$$
R(h) = h + 2\left(M_T - x(h)\right) + x(h) - \alpha(h)\left(L_T - x(h)\right) - \frac{K_{w,c}}{h} - S = 0.
$$

Search for the zero of $R(h)$ in $\log_{10} h$ (or a carefully justified positive bracket) so $h > 0$ holds throughout. Reconstruct every species at the final $h$ and test mass, charge and both equilibrium relations independently. A root-finder returning a small step is not a substitute for those residual checks. Report concentration scales and residual tolerances rather than adding unlike dimensional residuals without normalization.

For a distinct rehearsal, use $h = 2.0 \times 10^{-5}\ \mathrm{mol/L}$, $K_a = 1.0 \times 10^{-5}\ \mathrm{mol/L}$, $M_T = 0.0015\ \mathrm{mol/L}$, $L_T = 0.0021\ \mathrm{mol/L}$, and $K_f = 3750\ \mathrm{L/mol}$. The corresponding admissible state is $x = 0.0009$, $m = 0.0006$, $l = 0.0004$, and $[\mathrm{HL}] = 0.0008\ \mathrm{mol/L}$. Check $\alpha$, the metal bound fraction $x/M_T$, and the required spectator difference $S$ yourself. The tiny water contribution $K_{w,c}/h$ remains part of the declared charge equation even when it is numerically small.

## Approximation and interpretation checks

Treating all unbound ligand as $\mathrm{L}^-$ assumes $\alpha \approx 1$ ($h \ll K_a$). Treating $L_T$ as free ligand additionally assumes negligible binding depletion ($x \ll L_T$). Either approximation can fail independently. A large $K_f$ does not guarantee full binding when protonation or finite ligand supply limits availability. Changing $\mathrm{pH}$ can change the conditional constant $K_f \alpha$ without changing the stipulated intrinsic $K_f$.

This model omits other complexes, metal hydrolysis, precipitation, activity corrections and additional acid states. A mathematically consistent root does not show those species are absent in a real solution. The [closed-solution assignment](../assignments/coursework-01-closed-solution-ledger.md) uses different totals and asks for residual, limiting-case and boundary-condition comparisons.

The [MIT OCW 5.111SC Fall 2014 syllabus](https://ocw.mit.edu/courses/5-111sc-principles-of-chemical-science-fall-2014/pages/syllabus/) is the shared local Chemistry I/II scope comparator. This original AI-assisted explanation and all inputs import no source exercise, prose or dataset. The local pair divides one comparator and establishes no two-course equivalence. Qualified chemical review and measured workload remain open; the package is partial and unreviewed.
