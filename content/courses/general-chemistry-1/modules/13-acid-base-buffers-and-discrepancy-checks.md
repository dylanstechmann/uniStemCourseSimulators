# Acid–base buffers and discrepancy checks

## Learning objectives

1. Calculate idealized pH from activities or a stated concentration approximation.
2. Account for acid neutralization before evaluating a buffer ratio and its validity.
3. Distinguish calibration, composition and nonideal explanations for a discrepancy.

## pH and the reference scale

The [IUPAC pH entry](https://goldbook.iupac.org/terms/view/P04524) defines $\mathrm{pH}$ through hydrogen-ion activity $a_{\mathrm{H}^+}$ rather than an unqualified dimensional concentration. In a stipulated concentration-based teaching approximation with standard concentration $c^\circ = 1\ \mathrm{mol/L}$ and activity coefficient $\gamma_{\mathrm{H}^+}$:

$$
\mathrm{pH} = -\log_{10} a_{\mathrm{H}^+}, \qquad a_{\mathrm{H}^+} = \gamma_{\mathrm{H}^+}\,\frac{[\mathrm{H}^+]}{c^\circ}.
$$

At $[\mathrm{H}^+] = 10^{-5}\ \mathrm{mol/L}$ and $\gamma_{\mathrm{H}^+} = 0.7$, the resulting value is $\mathrm{pH} = -\log_{10}(0.7 \times 10^{-5}) \approx 5.154902$, compared with $\mathrm{pH} = 5.0$ when $\gamma_{\mathrm{H}^+}$ is taken as $1$. The numerical coefficient is synthetic and is not an experimentally determined activity correction.

The logarithm argument must be dimensionless and positive. A $\mathrm{pH}$ difference of $1$ corresponds to a factor of $10$ in hydrogen-ion activity, not a one-unit concentration difference. Real $\mathrm{pH}$ reporting also requires measurement conventions and calibration; the formula alone does not establish that an instrument is accurately reporting an unknown sample. This lesson uses a declared ideal scale for its model calculations.

## A weak-acid pair

For $\mathrm{HA} \rightleftharpoons \mathrm{H}^+ + \mathrm{A}^-$, taking $-\log_{10}$ of the thermodynamic dissociation equilibrium constant $K_a = a_{\mathrm{H}^+} a_{\mathrm{A}^-} / a_{\mathrm{HA}}$ yields the exact activity relation and, under ideal-ratio approximation, the Henderson–Hasselbalch form:

$$
K_a = \frac{a_{\mathrm{H}^+}\,a_{\mathrm{A}^-}}{a_{\mathrm{HA}}} \implies \mathrm{pH} = \mathrm{p}K_a + \log_{10}\!\left(\frac{a_{\mathrm{A}^-}}{a_{\mathrm{HA}}}\right) \approx \mathrm{p}K_a + \log_{10}\!\left(\frac{[\mathrm{A}^-]}{[\mathrm{HA}]}\right) = \mathrm{p}K_a + \log_{10}\!\left(\frac{n_{\mathrm{A}^-}}{n_{\mathrm{HA}}}\right),
$$

where $\mathrm{p}K_a = -\log_{10} K_a$ and the common solution volume $V$ cancels between $[\mathrm{A}^-] = n_{\mathrm{A}^-}/V$ and $[\mathrm{HA}] = n_{\mathrm{HA}}/V$. The logarithm identity is not the main approximation; substituting nominal post-neutralization inventories for equilibrium concentrations is.

Use a synthetic acid with $\mathrm{p}K_a = 4.8$ in the ideal concentration model. The preserved course case begins with $n_{\mathrm{HA},0} = 0.050\ \mathrm{mol}$ and $n_{\mathrm{A}^-,0} = 0.030\ \mathrm{mol}$ in $V = 0.50\ \mathrm{L}$. Their common volume cancels in the ratio, giving:

$$
\mathrm{pH} \approx 4.8 + \log_{10}\!\left(\frac{0.030}{0.050}\right) \approx 4.578151.
$$

This does not identify a real acid or supply a preparation recipe. It is a paper accounting model with stipulated values.

## Neutralization before a logarithm

Adding a specified amount $q$ of strong-acid equivalents first converts $\mathrm{A}^-$ to $\mathrm{HA}$ in the stoichiometric approximation (assuming fixed final volume $V$ and no material loss):

$$
n_{\mathrm{A}^-} = n_{\mathrm{A}^-,0} - q = 0.030 - q, \qquad n_{\mathrm{HA}} = n_{\mathrm{HA},0} + q = 0.050 + q \qquad (0 \le q < 0.030\ \mathrm{mol}).
$$

At $q = 0.010\ \mathrm{mol}$, the ratio is $0.020 / 0.060$ and the predicted $\mathrm{pH}$ is $4.8 + \log_{10}(0.020/0.060) \approx 4.322879$. At $q = 0.020\ \mathrm{mol}$, the ratio is $0.010 / 0.070$ and the prediction is $4.8 + \log_{10}(0.010/0.070) \approx 3.954902$. The $\mathrm{pH}$ response becomes more sensitive as the base inventory approaches exhaustion.

At $q = 0.030\ \mathrm{mol}$, the nominal base inventory is zero ($n_{\mathrm{A}^-} = 0$). Substituting zero into $\log_{10}(n_{\mathrm{A}^-}/n_{\mathrm{HA}})$ does not provide a valid buffer prediction. Weak-acid dissociation creates some $\mathrm{A}^-$ and $\mathrm{H}^+$, so the real model concentration is not captured by the zero post-neutralization inventory. Beyond exhaustion, excess strong-acid charge must also be included. A negative formal base amount is a warning that the assumed buffer approximation has left its domain.

For the exhausted ideal model, total analytical acid concentration is $C_T = 0.080\ \mathrm{mol} / 0.50\ \mathrm{L} = 0.16\ \mathrm{mol/L}$. Define the concentration-form dissociation parameter $K_{a,c} = c^\circ \cdot 10^{-4.8} \approx 1.584893 \times 10^{-5}\ \mathrm{mol/L}$. Neglecting water autoionization for this acidic state, let $h = [\mathrm{H}^+] = [\mathrm{A}^-]$ and solve the exact dissociation quadratic:

$$
\frac{h^2}{C_T - h} = K_{a,c} \implies h^2 + K_{a,c} h - K_{a,c} C_T = 0 \implies h = \frac{-K_{a,c} + \sqrt{K_{a,c}^2 + 4 K_{a,c} C_T}}{2}.
$$

Substituting $C_T = 0.16\ \mathrm{mol/L}$ and $K_{a,c} \approx 1.584893 \times 10^{-5}\ \mathrm{mol/L}$ gives $h \approx 1.585 \times 10^{-3}\ \mathrm{mol/L}$ and a finite $\mathrm{pH} = -\log_{10}(h/c^\circ) \approx 2.80$, instead of the undefined inventory-ratio logarithm. Always verify $0 < h < C_T$.

## Full balance and small terms

A more complete idealized calculation combines total acid mass balance $C_T = [\mathrm{HA}] + [\mathrm{A}^-]$, weak-acid equilibrium, water autoionization, and electroneutrality. Define $S$ as the excess spectator-cation concentration over strong-acid-anion concentration; expressing every ion concentration in terms of $h = [\mathrm{H}^+]$ yields a single charge-balance equation (equivalent to a cubic polynomial in $h$):

$$
[\mathrm{A}^-] = \frac{C_T K_{a,c}}{K_{a,c} + h}, \qquad [\mathrm{OH}^-] = \frac{K_{w,c}}{h}, \qquad h + S - \frac{C_T K_{a,c}}{K_{a,c} + h} - \frac{K_{w,c}}{h} = 0.
$$

The virtual lab stipulates $K_{w,c} = 10^{-14}\ (\mathrm{mol/L})^2$ as a teaching parameter and solves this equation numerically.

Water contribution ($K_{w,c}/h$) can be negligible in an acidic example yet essential near neutral conditions. Retaining it in the lab avoids claiming a universal omission rule. The full balance remains an ideal model: it does not establish real activity coefficients, temperature dependence, ion pairing or electrode response. A more elaborate equation can be more internally consistent without being experimentally validated.

## Discrepancies need distinguishing evidence

A $\mathrm{pH}$ lower than a nominal buffer prediction could reflect less conjugate base, more acid equivalents, a different acid parameter, activity effects or measurement bias. These alternatives need discriminating information. A supplied reference sample can reveal a common offset; an independent composition measurement can test the assumed base inventory. Agreement with one fitted $\mathrm{pH}$ value is not enough to identify a unique cause.

The synthetic lab uses both a known reference and an independently supplied composition difference. Correcting its instrument offset does not remove the composition mismatch. The repeats deliberately balance around constructed readings, so they establish neither an independent noise distribution nor statistical evidence for a real acid parameter.

## Worked example

Compute nominal initial ratio $0.030/0.050$ for $\mathrm{pH} \approx 4.578151$. After $q = 0.010\ \mathrm{mol}$ acid, update both inventories ($n_{\mathrm{A}^-} = 0.020\ \mathrm{mol}$, $n_{\mathrm{HA}} = 0.060\ \mathrm{mol}$) before forming $0.020/0.060$, yielding $\mathrm{pH} \approx 4.322879$. At $q = 0.030\ \mathrm{mol}$, reject the zero-base logarithm and solve the weak-acid quadratic balance for $C_T = 0.16\ \mathrm{mol/L}$ instead ($\mathrm{pH} \approx 2.80$). For a discrepancy, keep calibration and composition questions separate: a reference constrains reporting bias, while an independently supplied inventory checks the stoichiometric model. Neither step alone establishes every nonideal effect.

## Common mistakes and checks

Do not subtract acid from $\mathrm{HA}$ when it neutralizes $\mathrm{A}^-$. Do not use negative or zero inventory ratios in the buffer logarithm. Do not call every mismatch an electrode error or every corrected reading a validated chemical model. Specify temperature, concentration/activity convention and volume assumptions before comparing predictions.

## Limits of this lesson

Acid parameters, inventories, activities and observations are synthetic. This is a data and calculation exercise with no chemical handling procedure, real reagent choice or biological recommendation. Detailed acid–base speciation continues in General Chemistry II. Original instruction has substantial AI assistance; the package remains partial, unreviewed and formative-only.
