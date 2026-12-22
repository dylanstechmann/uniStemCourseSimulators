# Acid–base titration curves: equivalence, buffer regions and indicators

The buffer lessons predicted $\mathrm{pH}$ for a chosen mixture of a weak acid and its conjugate base, and the [charge-balance lesson](09-coupled-acid-speciation-and-charge-balance.md) solved $\mathrm{pH}$ from analytical totals. A **titration** sweeps through every such mixture. Base is added in measured portions to an acid, or the reverse, and the $\mathrm{pH}$ is recorded against the added volume. The resulting curve finds an unknown concentration from the equivalence volume, reads a $\mathrm{p}K_a$ from the half-equivalence point, and shows why some indicators work and others mislead. This lesson computes the four regions of a titration curve, compares strong and weak acids, and checks the shortcuts against an exact charge-balance solution. All solutions are synthetic teaching systems at $25\ ^\circ\mathrm{C}$.

The undergraduate [MIT OCW 5.111SC Principles of Chemical Science (Fall 2014) Unit III](https://ocw.mit.edu/courses/5-111sc-principles-of-chemical-science-fall-2014/pages/unit-iii-thermodynamics-chemical-equilibrium/) closes its equilibrium sequence with salt solutions and buffers (Lecture 22) followed by two lectures on acid–base titrations (Lectures 23–24). This lesson follows that placement within the local acid–base block. It uses 5.111SC as a scope comparator only and reproduces no MIT material.

## Learning objectives

By the end of this lesson, you should be able to:

1. Use the equivalence volume to find an unknown concentration, and identify the stoichiometric regions of a titration curve.
2. Calculate $\mathrm{pH}$ at the start, in the buffer region, at equivalence and beyond equivalence for strong-acid and weak-acid titrations with a strong base, and check the shortcuts against an exact charge balance.
3. Explain why the equivalence $\mathrm{pH}$ of a weak-acid titration lies above $7$, read $\mathrm{p}K_a$ from the half-equivalence point, choose an indicator whose transition brackets the equivalence $\mathrm{pH}$, and locate the equivalence points of a diprotic acid.

## Conventions

Concentrations are in $\mathrm{mol/L}$ ($\mathrm{M}$) and volumes in $\mathrm{mL}$; millimoles are $\mathrm{mL} \times \mathrm{mol/L}$. As in the speciation lesson, $K_a$ is a concentration-form teaching parameter under an ideal-solution convention, and $K_w = 1.0 \times 10^{-14}$ at $25\ ^\circ\mathrm{C}$. The strong base is fully dissociated $\mathrm{NaOH}$, and $\mathrm{Na}^+$ is a spectator ion. Volumes are taken as additive.

## Equivalence and stoichiometry

The **equivalence point** is reached when the added base exactly matches the acid in stoichiometric amount: $n_{\mathrm{base}} = n_{\mathrm{acid}}$ for a monoprotic acid. This is a stoichiometric statement, independent of the $\mathrm{pH}$ there:

$$
n_{\mathrm{acid}} = C_a V_a = C_b V_{\mathrm{eq}} = n_{\mathrm{base}}
  \implies C_a = \frac{C_b V_{\mathrm{eq}}}{V_a}
               = \frac{(0.1000\ \mathrm{M})(16.40\ \mathrm{mL})}{20.00\ \mathrm{mL}}
               = 0.0820\ \mathrm{M}.
$$

If $20.00\ \mathrm{mL}$ of an unknown monoprotic acid requires $16.40\ \mathrm{mL}$ of $0.1000\ \mathrm{M}$ $\mathrm{NaOH}$, the acid amount is $1.640\ \mathrm{mmol}$ and its concentration is **0.0820 M**. The acid's strength changes the shape of the curve, not the equivalence volume.

The **endpoint** is what an experiment observes, such as an indicator colour change or the steepest point of a measured curve. A good method makes the endpoint fall close to the equivalence point.

## A weak acid titrated with a strong base

Take $V_a = 25.00\ \mathrm{mL}$ of $C_a = 0.100\ \mathrm{M}$ weak acid $\mathrm{HA}$ with $\mathrm{p}K_a = 4.76$ ($K_a = 10^{-4.76} = 1.74 \times 10^{-5}$), titrated with $C_b = 0.100\ \mathrm{M}$ $\mathrm{NaOH}$. The equivalence volume is $V_{\mathrm{eq}} = 25.00\ \mathrm{mL}$. Neutralize first, then re-equilibrate, as in the first buffer lesson:

$$
\begin{aligned}
\text{Start } (0\ \mathrm{mL}):\quad &
  K_a = \frac{x^2}{0.100 - x} \implies [\mathrm{H}^+] = x = 1.31 \times 10^{-3}\ \mathrm{M} \implies \mathrm{pH} = 2.88, \\[6pt]
\text{Buffer } (20.00\ \mathrm{mL}):\quad &
  \mathrm{pH} = 4.76 + \log_{10}\!\left(\frac{2.00\ \mathrm{mmol}}{0.50\ \mathrm{mmol}}\right) = 4.76 + \log_{10}(4) = 5.36, \\[6pt]
\text{Half-eq. } (12.50\ \mathrm{mL}):\quad &
  [\mathrm{A}^-] = [\mathrm{HA}] \implies \mathrm{pH} = \mathrm{p}K_a = 4.76, \\[6pt]
\text{Equivalence } (25.00\ \mathrm{mL}):\quad &
  C_{\mathrm{A}^-} = \frac{2.50\ \mathrm{mmol}}{50.00\ \mathrm{mL}} = 0.0500\ \mathrm{M}, \quad
  K_b = \frac{K_w}{K_a} = 5.75 \times 10^{-10}, \\
  & [\mathrm{OH}^-] = \sqrt{K_b\,C_{\mathrm{A}^-}} = 5.36 \times 10^{-6}\ \mathrm{M}, \quad
  \mathrm{pOH} = 5.27 \implies \mathrm{pH} = 8.73, \\[6pt]
\text{Past eq. } (26.00\ \mathrm{mL}):\quad &
  [\mathrm{OH}^-] = \frac{0.10\ \mathrm{mmol}}{51.00\ \mathrm{mL}} = 1.96 \times 10^{-3}\ \mathrm{M} \implies \mathrm{pH} = 11.29.
\end{aligned}
$$

- **Start ($0\ \mathrm{mL}$).** Only the weak acid is present. Solving $K_a = x^2/(C - x)$ gives $[\mathrm{H}^+] = 1.31 \times 10^{-3}\ \mathrm{M}$ and **pH 2.88**.
- **Buffer region ($0$ to $25\ \mathrm{mL}$).** Each $\mathrm{mmol}$ of $\mathrm{OH}^-$ converts one $\mathrm{mmol}$ of $\mathrm{HA}$ to $\mathrm{A}^-$. At $20.00\ \mathrm{mL}$, $2.00\ \mathrm{mmol}$ of $\mathrm{A}^-$ and $0.50\ \mathrm{mmol}$ of $\mathrm{HA}$ remain, and Henderson–Hasselbalch gives $\mathrm{pH} = 4.76 + \log_{10}(2.00/0.50) =$ **5.36**. The total volume cancels in the ratio.
- **Half-equivalence ($12.50\ \mathrm{mL}$).** Half the acid is converted, so $[\mathrm{A}^-] = [\mathrm{HA}]$ and **$\mathrm{pH} = \mathrm{p}K_a = 4.76$**. This is how a titration curve measures $\mathrm{p}K_a$.
- **Equivalence ($25.00\ \mathrm{mL}$).** All of the acid is now $\mathrm{A}^-$: $2.50\ \mathrm{mmol}$ in $50.00\ \mathrm{mL}$, or $0.0500\ \mathrm{M}$. $\mathrm{A}^-$ is a weak base with $K_b = K_w/K_a = 5.75 \times 10^{-10}$. Then $[\mathrm{OH}^-] = \sqrt{K_b \times 0.0500} = 5.36 \times 10^{-6}\ \mathrm{M}$, $\mathrm{pOH} = 5.27$, and **pH 8.73**. The solution is basic because the conjugate base takes protons from water.
- **Beyond equivalence ($26.00\ \mathrm{mL}$).** The excess $0.10\ \mathrm{mmol}$ $\mathrm{OH}^-$ in $51.00\ \mathrm{mL}$ gives $[\mathrm{OH}^-] = 1.96 \times 10^{-3}\ \mathrm{M}$ and **pH 11.29**. Excess strong base dominates; the weak base $\mathrm{A}^-$ adds negligibly.

## A strong acid titrated with a strong base

Repeat with $25.00\ \mathrm{mL}$ of $0.100\ \mathrm{M}$ $\mathrm{HCl}$ titrated with $0.100\ \mathrm{M}$ $\mathrm{NaOH}$:

$$
\begin{aligned}
\text{Before equivalence } (24.00\ \mathrm{mL}):\quad &
  [\mathrm{H}^+] = \frac{C_a V_a - C_b V_b}{V_a + V_b}
                 = \frac{0.10\ \mathrm{mmol}}{49.00\ \mathrm{mL}}
                 = 2.04 \times 10^{-3}\ \mathrm{M} \implies \mathrm{pH} = 2.69, \\[6pt]
\text{Equivalence } (25.00\ \mathrm{mL}):\quad &
  [\mathrm{H}^+] = [\mathrm{OH}^-] = \sqrt{K_w} = 1.0 \times 10^{-7}\ \mathrm{M} \implies \mathrm{pH} = 7.00, \\[6pt]
\text{Past equivalence } (26.00\ \mathrm{mL}):\quad &
  [\mathrm{OH}^-] = \frac{0.10\ \mathrm{mmol}}{51.00\ \mathrm{mL}}
                  = 1.96 \times 10^{-3}\ \mathrm{M} \implies \mathrm{pH} = 11.29.
\end{aligned}
$$

Before equivalence, excess $\mathrm{H}^+$ sets the $\mathrm{pH}$ directly: at $24.00\ \mathrm{mL}$, $0.10\ \mathrm{mmol}$ $\mathrm{H}^+$ remains in $49.00\ \mathrm{mL}$, so **pH 2.69**. At equivalence, only $\mathrm{Na}^+$, $\mathrm{Cl}^-$, and water remain, so **pH 7.00**. Beyond it, the curve matches the weak-acid curve: **pH 11.29** at $26.00\ \mathrm{mL}$.

The two curves differ most before equivalence. The strong acid starts lower, has no buffer plateau and rises more steeply at equivalence. The weak acid starts higher, rises gently through its buffer region and has a shorter, higher jump centred near $\mathrm{pH}\ 8.7$. Weaker or more dilute acids give still smaller jumps, which makes the endpoint harder to locate.

## Checking against an exact charge balance

The shortcuts treat each region separately. The exact curve comes from a single electroneutrality equation with diluted analytical concentrations $C_A = \frac{C_a V_a}{V_a + V_b}$ and $C_{\mathrm{Na}} = \frac{C_b V_b}{V_a + V_b}$:

$$
\begin{aligned}
C_{\mathrm{Na}} + [\mathrm{H}^+] &= [\mathrm{A}^-] + [\mathrm{OH}^-]
                                    = C_A\,\frac{K_a}{K_a + [\mathrm{H}^+]} + \frac{K_w}{[\mathrm{H}^+]}, \\[6pt]
C_A &= \frac{C_a V_a}{V_a + V_b}, \qquad C_{\mathrm{Na}} = \frac{C_b V_b}{V_a + V_b}.
\end{aligned}
$$

This is the electroneutrality relation from the speciation lesson with one acid–base pair. Solving it for $[\mathrm{H}^+]$ at each volume gives pH 2.883, 4.761, 5.362, 8.730 and 11.292 at 0, 12.50, 20.00, 25.00 and 26.00 mL. Every shortcut above agrees to within $0.001$ $\mathrm{pH}$. The exact half-equivalence $\mathrm{pH}$ differs slightly from $\mathrm{p}K_a$ because a little extra $\mathrm{HA}$ has dissociated. The shortcuts fail mainly for very dilute or very weak acids, or within a few drops of equivalence, where several terms are comparable.

## Indicators

An indicator is itself a weak acid ($\mathrm{HIn} \rightleftharpoons \mathrm{H}^+ + \mathrm{In}^-$) whose two forms have different colours. When the ratio $[\mathrm{In}^-]/[\mathrm{HIn}]$ crosses from roughly $0.1$ to $10$, the colour switches across the transition window:

$$
\mathrm{pH} = \mathrm{p}K_{\mathrm{In}} + \log_{10}\!\left(\frac{[\mathrm{In}^-]}{[\mathrm{HIn}]}\right)
  \implies \text{transition range} \approx \mathrm{p}K_{\mathrm{In}} \pm 1.
$$

The transition range should bracket the equivalence $\mathrm{pH}$. For the weak-acid titration above (equivalence $\mathrm{pH}\ 8.73$), an indicator changing over about $8.2\text{--}10.0$ is suitable. One changing over about $3.8\text{--}5.4$ would change colour in the buffer region, long before equivalence. For the strong-acid titration, the jump is steep enough that indicators changing anywhere from about $\mathrm{pH}\ 4$ to $10$ give nearly the same endpoint volume. These ranges are illustrative teaching values, not specifications for any particular dye.

## Diprotic acids

A diprotic acid $\mathrm{H_2A}$ has two equivalence points, at one and two moles of base per mole of acid:

$$
V_{\mathrm{eq},1} = \frac{C_a V_a}{C_b} = \frac{(0.0500\ \mathrm{M})(20.00\ \mathrm{mL})}{0.100\ \mathrm{M}} = 10.00\ \mathrm{mL}, \qquad
V_{\mathrm{eq},2} = 2\,V_{\mathrm{eq},1} = 20.00\ \mathrm{mL}.
$$

For $20.00\ \mathrm{mL}$ of $0.0500\ \mathrm{M}$ $\mathrm{H_2A}$ titrated with $0.100\ \mathrm{M}$ $\mathrm{NaOH}$, they fall at **10.00 mL** and **20.00 mL**. When the two $\mathrm{p}K_a$ values are well separated, the curve shows two buffer regions. Their midpoints, at $5.00\ \mathrm{mL}$ and $15.00\ \mathrm{mL}$, have $\mathrm{pH} \approx \mathrm{p}K_{a1}$ and $\mathrm{pH} \approx \mathrm{p}K_{a2}$. At the first equivalence point the solution is mostly $\mathrm{HA}^-$, the species the speciation lesson found prevailing between the two $\mathrm{p}K_a$ values. When the $\mathrm{p}K_a$ values are close, the first jump blurs.

## Common mistakes

- Assuming the equivalence point is always at $\mathrm{pH}\ 7$; that holds only for a strong acid with a strong base.
- Using Henderson–Hasselbalch at the very start or at equivalence, where one partner is absent.
- Forgetting the dilution from added titrant when computing concentrations at equivalence or beyond.
- Treating the endpoint as identical to the equivalence point.
- Choosing an indicator by its colour rather than by its transition range relative to the equivalence $\mathrm{pH}$.
- Expecting a stronger acid to need more base; at the same concentration and volume, both need the same equivalence volume.

## Worked example

**Problem.** $20.00\ \mathrm{mL}$ of $0.0800\ \mathrm{M}$ weak acid ($\mathrm{p}K_a = 4.20$) is titrated with $0.100\ \mathrm{M}$ $\mathrm{NaOH}$. Find the equivalence volume, the $\mathrm{pH}$ at equivalence, and the $\mathrm{pH}$ after $8.00\ \mathrm{mL}$ of base, and choose a suitable indicator range.

$$
\begin{aligned}
\text{Step 1 (equivalence):}\quad &
  n_{\mathrm{HA}} = (20.00\ \mathrm{mL})(0.0800\ \mathrm{M}) = 1.600\ \mathrm{mmol}
  \implies V_{\mathrm{eq}} = \frac{1.600\ \mathrm{mmol}}{0.100\ \mathrm{M}} = 16.00\ \mathrm{mL}, \\[6pt]
\text{Step 2 (equivalence pH):}\quad &
  C_{\mathrm{A}^-} = \frac{1.600\ \mathrm{mmol}}{20.00 + 16.00\ \mathrm{mL}} = 0.0444\ \mathrm{M}, \qquad
  K_b = \frac{10^{-14}}{10^{-4.20}} = 1.58 \times 10^{-10}, \\
  & [\mathrm{OH}^-] = \sqrt{\left(1.58 \times 10^{-10}\right)(0.0444)} = 2.65 \times 10^{-6}\ \mathrm{M}
  \implies \mathrm{pH} = 14.00 - 5.58 = 8.42, \\[6pt]
\text{Step 3 (halfway):}\quad &
  V_b = 8.00\ \mathrm{mL} = \frac{V_{\mathrm{eq}}}{2} \implies \mathrm{pH} \approx \mathrm{p}K_a = 4.20.
\end{aligned}
$$

**Step 1: equivalence volume.** The acid amount is $1.600\ \mathrm{mmol}$, so $V_{\mathrm{eq}} = 1.600/0.100 = 16.00\ \mathrm{mL}$.

**Step 2: equivalence pH.** $1.600\ \mathrm{mmol}$ of $\mathrm{A}^-$ in $36.00\ \mathrm{mL}$ is $0.0444\ \mathrm{M}$. $K_b = 10^{-14}/10^{-4.20} = 1.58 \times 10^{-10}$, so $[\mathrm{OH}^-] = \sqrt{1.58 \times 10^{-10} \times 0.0444} = 2.65 \times 10^{-6}\ \mathrm{M}$ and pH = **8.42**.

**Step 3: halfway.** $8.00\ \mathrm{mL}$ is half of $V_{\mathrm{eq}}$, so $\mathrm{pH} \approx \mathrm{p}K_a =$ **4.20**.

**Step 4: indicator.** The transition should bracket $\mathrm{pH}\ 8.4$, so a range near $8\text{--}10$ fits. A range near $4\text{--}5$ would change colour at the half-equivalence point and report about half the true acid amount.

## Limits of this lesson

All solutions, constants and indicator ranges are synthetic or illustrative. The analysis uses concentration-form equilibrium constants under an ideal-solution convention, additive volumes, $25\ ^\circ\mathrm{C}$ and fully dissociated titrant. Activity corrections, carbon dioxide absorption, temperature effects, electrode calibration and indicator error are not modelled. Polyprotic titrations are treated qualitatively beyond their equivalence volumes. Nothing here is a laboratory procedure or handling instruction. Original instruction has substantial AI assistance, and the course stays partial, unreviewed and formative-only.
