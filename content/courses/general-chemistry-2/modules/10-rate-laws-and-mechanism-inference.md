# Rate laws and mechanism inference

## Learning objectives

1. Infer empirical orders from controlled synthetic initial-rate comparisons.
2. Derive limiting rate laws from a stated elementary-step model.
3. Distinguish agreement with a rate law from identification of a unique mechanism.

## Compare one change at a time

An empirical rate law relates a specified reaction rate $r$ to current concentrations under specified conditions. It is not obtained by copying the coefficients of an arbitrary overall equation. For a synthetic conversion, suppose $r = k[\mathrm{A}]^m[\mathrm{B}]^n$. Keep temperature, volume convention and the definition of $r$ fixed while comparing initial mixtures. An initial-rate comparison aims to avoid later composition changes, but the experimental assumptions still need justification in a real application.

Construct three mixtures: $([\mathrm{A}], [\mathrm{B}]) = (0.10, 0.20)\ \mathrm{mol/L}$ gives $r_1 = 0.002\ \mathrm{mol/(L\cdot s)}$; doubling $[\mathrm{A}]$ while holding $[\mathrm{B}]$ fixed gives $r_2 = 0.008\ \mathrm{mol/(L\cdot s)}$; doubling $[\mathrm{B}]$ while holding $[\mathrm{A}]$ fixed gives $r_3 = 0.004\ \mathrm{mol/(L\cdot s)}$. Taking isolated rate ratios yields the partial orders $m$ and $n$:

$$
\begin{aligned}
\frac{r_2}{r_1} &= \left(\frac{0.20}{0.10}\right)^m = 2^m = \frac{0.008}{0.002} = 4 \implies m = 2, \\[6pt]
\frac{r_3}{r_1} &= \left(\frac{0.40}{0.20}\right)^n = 2^n = \frac{0.004}{0.002} = 2 \implies n = 1, \\[6pt]
\text{Overall order} &= m + n = 2 + 1 = 3.
\end{aligned}
$$

The fourfold $\mathrm{A}$ response implies $m = 2$, and the twofold $\mathrm{B}$ response implies $n = 1$. Their total order is three. These are deliberately exact synthetic comparisons, not noisy measured rates or a unique mechanistic fingerprint.

Solving for the third-order rate constant $k$ from the reference mixture and predicting the rate at $[\mathrm{A}] = 0.15\ \mathrm{mol/L}$, $[\mathrm{B}] = 0.30\ \mathrm{mol/L}$:

$$
\begin{aligned}
k &= \frac{0.002\ \mathrm{mol\ L^{-1}\ s^{-1}}}{(0.10\ \mathrm{mol\ L^{-1}})^2(0.20\ \mathrm{mol\ L^{-1}})}
   = 1.0\ \mathrm{L^2\ mol^{-2}\ s^{-1}}, \\[6pt]
r_{\mathrm{pred}} &= \left(1.0\ \mathrm{L^2\ mol^{-2}\ s^{-1}}\right)(0.15\ \mathrm{mol\ L^{-1}})^2(0.30\ \mathrm{mol\ L^{-1}})
                   = 0.00675\ \mathrm{mol\ L^{-1}\ s^{-1}}.
\end{aligned}
$$

Units follow from rate divided by the concentration powers. A first-order constant ($\mathrm{s^{-1}}$) and this third-order constant ($\mathrm{L^2/(mol^2\cdot s)}$) cannot be compared numerically as though they had the same dimensions.

## Rate definition and coefficients

For the balanced overall equation $2\,\mathrm{A} + \mathrm{B} \rightarrow \mathrm{C}$, a stoichiometrically normalized reaction rate connects every species' derivative:

$$
\begin{aligned}
r &= -\frac{1}{2}\frac{\mathrm{d}[\mathrm{A}]}{\mathrm{d}t}
   = -\frac{\mathrm{d}[\mathrm{B}]}{\mathrm{d}t}
   = +\frac{\mathrm{d}[\mathrm{C}]}{\mathrm{d}t}, \\[6pt]
\left|\frac{\mathrm{d}[\mathrm{A}]}{\mathrm{d}t}\right| &= 2r = 2\left(0.00675\ \mathrm{mol\ L^{-1}\ s^{-1}}\right)
                                                         = 0.01350\ \mathrm{mol\ L^{-1}\ s^{-1}}.
\end{aligned}
$$

If $r = 0.00675\ \mathrm{mol/(L\cdot s)}$, the $\mathrm{A}$ disappearance magnitude is $0.01350\ \mathrm{mol/(L\cdot s)}$. The empirical powers need not be $2$ and $1$ merely because those coefficients appear. In this constructed case they coincide, but the coincidence is not a derivation.

A rate reported as reactant disappearance must identify the species. Otherwise a factor of two can appear to be a discrepancy between experiments or constants when it is only a convention difference. Conservation checks apply to the derivatives just as they apply to integrated amounts: consuming two $\mathrm{A}$ per $\mathrm{B}$ requires matching derivative ratios under the one-reaction model.

## Elementary steps and intermediates

An elementary step represents a proposed molecular event in a mechanism. Under elementary mass-action assumptions, its molecularity constrains the concentration powers in its rate. A multistep overall equation can instead contain intermediates and limiting approximations. The [OpenStax mechanisms section](https://openstax.org/books/chemistry-2e/pages/12-6-reaction-mechanisms) supplies a link-only reference for that distinction; no mechanism or teaching problem is copied here.

Consider the hypothetical two-step sequence:

$$
\mathrm{A} + \mathrm{B} \underset{k_{-1}}{\overset{k_1}{\rightleftharpoons}} \mathrm{I} \overset{k_2}{\longrightarrow} \mathrm{P}.
$$

In an ideal **fast-pre-equilibrium limit** ($k_{-1} \gg k_2$), the first step remains near equilibrium with $K_c = k_1/k_{-1} = [\mathrm{I}]/([\mathrm{A}][\mathrm{B}])$ and product forms at rate $r = k_2[\mathrm{I}]$:

$$
\begin{aligned}
[\mathrm{I}] &= K_c[\mathrm{A}][\mathrm{B}]
              = (5\ \mathrm{L\ mol^{-1}})(0.1\ \mathrm{mol\ L^{-1}})(0.2\ \mathrm{mol\ L^{-1}})
              = 0.1\ \mathrm{mol\ L^{-1}}, \\[6pt]
r &= k_2[\mathrm{I}] = k_2 K_c[\mathrm{A}][\mathrm{B}]
   = (0.2\ \mathrm{s^{-1}})(0.1\ \mathrm{mol\ L^{-1}})
   = 0.02\ \mathrm{mol\ L^{-1}\ s^{-1}}.
\end{aligned}
$$

With stipulated $K_c = 5\ \mathrm{L/mol}$, $k_2 = 0.2\ \mathrm{s^{-1}}$, $[\mathrm{A}] = 0.1\ \mathrm{mol/L}$, and $[\mathrm{B}] = 0.2\ \mathrm{mol/L}$, the model intermediate is $0.1\ \mathrm{mol/L}$ and the rate is $0.02\ \mathrm{mol/(L\cdot s)}$. These stipulated free concentrations are not the same as analytical totals if much material occupies $\mathrm{I}$.

Pre-equilibrium requires reversible redistribution to be fast relative to the subsequent drain ($k_{-1} \gg k_2$). A **steady-state approximation** instead requires intermediate production and removal to nearly balance ($\mathrm{d}[\mathrm{I}]/\mathrm{d}t \approx 0$):

$$
\begin{aligned}
\frac{\mathrm{d}[\mathrm{I}]}{\mathrm{d}t} &= k_1[\mathrm{A}][\mathrm{B}] - (k_{-1} + k_2)[\mathrm{I}] \approx 0
  \implies [\mathrm{I}] \approx \frac{k_1}{k_{-1} + k_2}\,[\mathrm{A}][\mathrm{B}], \\[6pt]
r &= k_2[\mathrm{I}] \approx \frac{k_1 k_2}{k_{-1} + k_2}\,[\mathrm{A}][\mathrm{B}]
   \xrightarrow{\;k_2 \ll k_{-1}\;} k_2\frac{k_1}{k_{-1}}[\mathrm{A}][\mathrm{B}] = k_2 K_c[\mathrm{A}][\mathrm{B}].
\end{aligned}
$$

Steady state produces a different effective coefficient unless $k_2$ is negligible beside $k_{-1}$. Approximation names describe conditions, not interchangeable algebraic permissions.

## Pseudo-first-order behavior

If a bimolecular law $r = k[\mathrm{A}][\mathrm{B}]$ has $\mathrm{B}$ held nearly constant by a large excess ($[\mathrm{B}] \approx [\mathrm{B}]_0 \gg [\mathrm{A}]_0$), the observed $\mathrm{A}$ disappearance appears first-order with an apparent constant $k_{\mathrm{obs}}$:

$$
r = k[\mathrm{A}][\mathrm{B}] \approx k_{\mathrm{obs}}[\mathrm{A}], \qquad
k_{\mathrm{obs}} = k[\mathrm{B}]_0 = \left(0.5\ \mathrm{L\ mol^{-1}\ s^{-1}}\right)(0.20\ \mathrm{mol\ L^{-1}}) = 0.10\ \mathrm{s^{-1}}.
$$

With stipulated $k = 0.5\ \mathrm{L/(mol\cdot s)}$ and nearly constant $[\mathrm{B}] = 0.20\ \mathrm{mol/L}$, $k_{\mathrm{obs}} = 0.10\ \mathrm{s^{-1}}$. Changing the excess $[\mathrm{B}]$ changes the apparent first-order constant $k_{\mathrm{obs}}$. That observation helps test the hidden dependence rather than establishing a unimolecular elementary mechanism.

The approximation fails if $\mathrm{B}$ is depleted enough to change appreciably, if competing chemistry matters or if the reported signal is not proportional to $\mathrm{A}$. A straight line in a transformed plot cannot independently validate the concentration calibration, background subtraction or excess-reactant condition. The preserved integrated-rate lesson provides useful mathematical forms, while the new lab examines an additional plateau ambiguity.

## Identifiability and distinguishing evidence

Two mechanisms can predict the same empirical concentration powers over a restricted range. A valid proposed mechanism must conserve atoms and charge, sum to the overall equation and agree with observed behavior under its stated approximations. Meeting those requirements makes it compatible; it does not necessarily make it uniquely identified. Additional perturbations or intermediate-sensitive observations may separate alternatives.

For example, testing a wider $[\mathrm{B}]$ range can expose failure of pseudo-first-order behavior. Independently measuring an intermediate can test whether pre-equilibrium occupancy is plausible. Temperature dependence, isotope substitutions or catalyst concentration can also constrain a real mechanism, but those approaches need their own justified models. This lesson specifies no laboratory procedure or real reaction investigation.

## Worked example

Take initial-rate ratios $4$ for a twofold $[\mathrm{A}]$ increase and $2$ for a twofold $[\mathrm{B}]$ increase. Solve $2^m = 4$ and $2^n = 2$, giving $m = 2$, $n = 1$. Compute $k = 1.0\ \mathrm{L^2/(mol^2\cdot s)}$ from the reference mixture and predict the new rate $0.00675\ \mathrm{mol/(L\cdot s)}$. For the separate hypothetical pre-equilibrium mechanism, calculate $[\mathrm{I}] = K_c[\mathrm{A}][\mathrm{B}] = 0.1\ \mathrm{mol/L}$, then form $k_2[\mathrm{I}] = 0.02\ \mathrm{mol/(L\cdot s)}$. Keep the empirical example and proposed mechanism separate: they describe different synthetic models and do not claim to explain the same reaction.

## Common mistakes

Do not infer overall rate powers solely from balanced coefficients. Distinguish normalized reaction rate from species disappearance. Do not confuse free concentrations with analytical totals or pre-equilibrium with steady state.

## Limits of this lesson

All rates and species here are synthetic, and no actual mechanism is uniquely identified. Original instruction has substantial AI assistance. The course remains partial, unreviewed and formative-only.
