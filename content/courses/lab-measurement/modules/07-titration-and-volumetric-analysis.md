# Titration and volumetric analysis

Titration is the volume-based half of quantitative bench work: a solution of known concentration is delivered from a burette until it has reacted with a precisely known amount of analyte. This lesson covers the ideas that keep a titration honest — equivalence versus endpoint, primary standards, reading a burette, choosing an indicator and recognising the main error sources — and works through a synthetic standardization and weak-acid assay. It stays at general-chemistry and bench-learning level; it is not an operating procedure and makes no regulatory claim.

## Learning objectives

By the end of this lesson, you should be able to:

1. Distinguish the equivalence point from the endpoint, and choose an indicator whose transition range brackets the equivalence pH.
2. Standardize a solution against a primary standard, and calculate analyte concentration from burette readings and reaction stoichiometry.
3. Read a burette to the stated precision and explain the principal systematic and random error sources in a titration.

## Equivalence point and endpoint

The **equivalence point** is the point at which the amount of titrant added is stoichiometrically equivalent to the amount of analyte present. It is a property of the chemistry, not of an indicator. The **endpoint** is the observable event you actually stop at: the first permanent colour change of an indicator, a set pH on a meter, a conductivity minimum or an electrode potential. A good method makes the endpoint as close to the equivalence point as practical. When the endpoint is not the equivalence point, the difference is an **endpoint error**, a systematic bias in the recorded titrant volume.

For a strong acid with a strong base the equivalence point is near pH 7.00 at 25 °C because neither conjugate ion reacts appreciably with water. For a weak acid with a strong base the equivalence solution contains the conjugate base, which hydrolyses and makes the solution basic. Acetic acid titrated with NaOH gives an equivalence pH near 8.7, not 7.00, so an indicator chosen for a strong-acid titration may stop too early.

## Primary standards and standardization

A **primary standard** is a pure, stable, well-characterised substance whose known mass gives an accurately known amount of substance. Potassium hydrogen phthalate (KHP, M = 204.22 g/mol) is a common monoprotic acid standard: it is a crystalline solid of high molar mass, it is easily dried and weighed, and it reacts cleanly with hydroxide. Sodium hydroxide pellets are not a primary standard because they absorb water and carbon dioxide from the air, so their weighed mass and true hydroxide content are uncertain. A NaOH solution must therefore be **standardized**: titrate accurately weighed portions of KHP and calculate the NaOH concentration from the stoichiometry.

For a 1:1 reaction, n(KHP) = m/M and n(NaOH) = n(KHP), so

  C(NaOH) = (m(KHP)/M(KHP)) / V(NaOH).

The result is no better than the weakest input. A 50 mL burette is normally read to two decimal places (0.01 mL), recording the initial and final readings at the bottom of the meniscus, and the delivered volume is the difference; a typical result is reported to three or four significant figures rather than to every digit a calculator displays. KHP mass is recorded to the balance's precision, and any purity correction belongs in the calculation.

## Choosing an indicator

An acid–base indicator is itself a weak acid or base whose protonated and deprotonated forms have different colours. Its colour change spans roughly pKa(indicator) ± 1 pH unit, the range over which the ratio of the two coloured forms changes by a factor of about ten. Choose an indicator whose transition range contains the pH at the equivalence point, so that the visible endpoint falls on the steep part of the titration curve.

- **Strong acid–strong base:** equivalence near pH 7; bromothymol blue (6.0–7.6) or phenolphthalein (8.2–10.0) is commonly used because the pH jump is steep.
- **Weak acid–strong base:** equivalence basic; phenolphthalein fits acetic acid (equivalence about pH 8.7).
- **Weak base–strong acid:** equivalence acidic; methyl red (4.4–6.2) or methyl orange (3.1–4.4) fits ammonia (equivalence about pH 5.3).
- **Very weak acid or very dilute analyte:** the pH break shrinks and no indicator gives a sharp endpoint; the calculation also becomes sensitive to carbon dioxide and water autoionization.

Use the smallest practical number of indicator drops. The indicator itself consumes a small amount of titrant, so adding several drops shifts the endpoint and adds a blank that should be kept constant across trials.

## Synthetic data and worked example

The [synthetic titration data](../labs/titration-standardization.csv) contain three KHP standardization trials and three acetic acid sample trials. Readings are in millilitres; mass is in grams; the acetic acid aliquots are 25.00 mL.

| Trial | Analyte | Mass (g) | Aliquot (mL) | Initial reading (mL) | Final reading (mL) | Delivered (mL) |
| --- | --- | --- | --- | --- | --- | --- |
| KHP-1 | KHP | 0.5120 | — | 0.12 | 25.16 | 25.04 |
| KHP-2 | KHP | 0.5118 | — | 0.05 | 25.08 | 25.03 |
| KHP-3 | KHP | 0.5122 | — | 0.08 | 25.12 | 25.04 |
| Acetic-1 | acetic acid | — | 25.00 | 0.12 | 19.90 | 19.78 |
| Acetic-2 | acetic acid | — | 25.00 | 0.05 | 19.87 | 19.82 |
| Acetic-3 | acetic acid | — | 25.00 | 0.08 | 19.88 | 19.80 |

**Step 1: standardize NaOH with KHP.** For KHP-1, n(KHP) = 0.5120/204.22 = 2.5071 × 10⁻³ mol; dividing by 0.02504 L gives 0.10012 M. KHP-2 gives 0.10012 M and KHP-3 gives 0.10016 M. The mean is 0.10014 M, reported as **0.1001 M** to four significant figures.

**Step 2: titrate the weak acid.** The acetic acid trials deliver 19.78, 19.82 and 19.80 mL, mean **19.80 mL**. Carrying the unrounded NaOH molarity forward, C(acetic acid) = 0.10014 × 19.80/25.00 = **0.07931 M**. The reaction is 1:1, so no stoichiometric factor is needed here; a diprotic acid such as H₂SO₄ would require dividing by two.

**Step 3: check the equivalence pH and indicator.** At equivalence the acetate concentration is 0.07931 × 25.00/(25.00 + 19.80) = 0.04426 M. With Ka = 1.8 × 10⁻⁵, Kb = Kw/Ka = 5.56 × 10⁻¹⁰ and [OH⁻] ≈ √(Kb × 0.04426) = 4.96 × 10⁻⁶ M, giving pOH = 5.30 and **pH = 8.70**. Phenolphthalein (approximately pH 8.2–10.0) brackets this equivalence pH, so it is a sensible indicator; methyl orange would change much earlier in the buffer region and bias the result low.

**Step 4: report.** Report the acetic acid concentration as 0.07931 M from three trials, with the standardization mean and the indicator choice. The last digit is meaningful only because the burette readings, aliquot volume and KHP mass were recorded consistently.

## First-principles derivation

### 1. Stoichiometric equivalence

For a balanced reaction $a\,\mathrm{A} + b\,\mathrm{B} \rightarrow \text{products}$, the amounts at equivalence satisfy $n_{\mathrm{B}}/b = n_{\mathrm{A}}/a$. Substituting $n = CV$ for the titrant B and analyte A gives the working titration equation:

$$
\frac{C_{\mathrm{A}} V_{\mathrm{A}}}{a} = \frac{C_{\mathrm{B}} V_{\mathrm{B}}}{b}
\quad\Longrightarrow\quad
C_{\mathrm{A}} = \frac{a}{b}\,\frac{C_{\mathrm{B}} V_{\mathrm{B}}}{V_{\mathrm{A}}}
$$

For a monoprotic acid and NaOH, $a/b = 1$; for a diprotic acid titrated to the second equivalence point, $a/b = 1/2$. The stoichiometric coefficients come from the balanced equation, not from the number of acidic protons alone unless the reaction actually goes to complete neutralization.

### 2. Equivalence pH for a weak acid with a strong base

If a weak acid HA of initial concentration $C_{\mathrm{HA}}$ and volume $V_{\mathrm{A}}$ is titrated with strong base to equivalence, all HA has been converted to the conjugate base A⁻. Assuming equal stoichiometry and neglecting dilution volume from the titrant in the first approximation, the equivalence concentration is

$$
C_{\mathrm{A^-}} = \frac{C_{\mathrm{HA}} V_{\mathrm{A}}}{V_{\mathrm{A}} + V_{\mathrm{B,eq}}},
\qquad
K_{\mathrm{b}} = \frac{K_{\mathrm{w}}}{K_{\mathrm{a}}},
\qquad
[\mathrm{OH^-}] \approx \sqrt{K_{\mathrm{b}}\,C_{\mathrm{A^-}}}
$$

The approximation is valid when $C_{\mathrm{A^-}}K_{\mathrm{b}} \gg K_{\mathrm{w}}$; then $\mathrm{pOH} = -\log_{10}[\mathrm{OH^-}]$ and $\mathrm{pH} = \mathrm{p}K_{\mathrm{w}} - \mathrm{pOH}$, which at 25 °C is $14.00 - \mathrm{pOH}$. For the worked example this gives $C_{\mathrm{A^-}} = 0.04426\ \mathrm{M}$, $K_{\mathrm{b}} = 5.56 \times 10^{-10}$, $[\mathrm{OH^-}] = 4.96 \times 10^{-6}\ \mathrm{M}$ and pH 8.70.

### 3. Indicator transition and endpoint bias

For an indicator HIn with acid dissociation constant $K_{\mathrm{In}}$, the two coloured forms obey

$$
\mathrm{pH} = \mathrm{p}K_{\mathrm{In}} + \log_{10}\!\left(\frac{[\mathrm{In^-}]}{[\mathrm{HIn}]}\right)
$$

The human eye sees the mixed colour when the ratio lies roughly between 0.1 and 10, so the transition interval is about $\mathrm{p}K_{\mathrm{In}} \pm 1$. If the observed endpoint volume $V_{\mathrm{end}}$ differs from the true equivalence volume $V_{\mathrm{eq}}$, the relative bias in the reported analyte concentration is

$$
\frac{C_{\mathrm{reported}} - C_{\mathrm{true}}}{C_{\mathrm{true}}} = \frac{V_{\mathrm{end}} - V_{\mathrm{eq}}}{V_{\mathrm{eq}}}
$$

A late endpoint by even 0.05 mL on a 20 mL titration biases the result upward by about 0.25%.

### 4. Burette delivery and propagated uncertainty

A delivered volume is the difference of two readings, $V = V_{\mathrm{final}} - V_{\mathrm{initial}}$. When each reading has independent standard uncertainty $u_{\mathrm{read}}$, the variance of the difference is the sum of the two variances:

$$
u(V) = \sqrt{u_{\mathrm{read}}^2 + u_{\mathrm{read}}^2} = \sqrt{2}\,u_{\mathrm{read}}
$$

Carrying this through the 1:1 titration calculation with KHP mass $m$ gives the relative standard uncertainty of the titrant concentration:

$$
\frac{u(C_{\mathrm{B}})}{C_{\mathrm{B}}}
= \sqrt{\left(\frac{u_m}{m}\right)^2 + \left(\frac{u(V)}{V}\right)^2 + \left(\frac{u_M}{M}\right)^2}
$$

The molar-mass uncertainty and standard purity are usually small compared with the volume term; [Lesson 8](08-formal-uncertainty-at-the-bench.md) turns this propagation into a full uncertainty budget.

## Quantitative scaling and regime comparison

The table compares common titration types at roughly 0.1 M concentration and 25 °C. Equivalence pH values are calculated from the conjugate acid or base hydrolysis; indicator ranges are approximate visual transition intervals and should not be read as specifications.

| Titration type | Equivalence pH | Suitable indicator (approximate range) | Reason |
| --- | --- | --- | --- |
| Strong acid + strong base | 7.00 | Bromothymol blue (6.0–7.6) or phenolphthalein (8.2–10.0) | Steep pH jump through neutral |
| Acetic acid 0.079 M + NaOH | 8.70 | Phenolphthalein (8.2–10.0) | Acetate hydrolysis makes equivalence basic |
| Formic acid 0.100 M (Ka = 1.8 × 10⁻⁴) + NaOH | 8.22 | Phenolphthalein (lower edge, 8.2–10.0) | Conjugate base is weaker than acetate |
| Ammonia 0.100 M + HCl | 5.28 | Methyl red (4.4–6.2) | Ammonium hydrolysis makes equivalence acidic |
| Very weak acid (Ka = 1 × 10⁻⁸) + NaOH | 10.35 | Thymolphthalein (9.3–10.5) or no sharp visual endpoint | Equivalence strongly basic; break is shallow |

The endpoint volume also scales with the amount of analyte: titrating a 10.00 mL aliquot instead of 25.00 mL cuts the titrant volume by a factor of 2.5 and increases the relative effect of a fixed 0.05 mL reading or drop-volume error by the same factor. Working with a delivered volume near the middle of a 50 mL burette keeps both the relative reading uncertainty and the number of refills small.

## Model breakdown and bench confounders

- **Carbon dioxide absorption.** NaOH absorbs atmospheric CO₂, forming carbonate and lowering the effective hydroxide titer. A carbonated solution also changes the shape of the endpoint because carbonate neutralizes in two stages. Standardize periodically and keep the titrant protected.
- **Indicator amount and blank.** Each drop of indicator is a small amount of weak acid or base and consumes titrant. Use a consistent, minimal number of drops; a reagent blank can quantify the indicator contribution but does not remove a mismatch between endpoint pH and equivalence pH.
- **Burette technique.** Trapped air bubbles, a hanging drop at the tip, reading the top rather than the bottom of the meniscus, parallax, and a stopcock that leaks all shift the recorded volume. Rinse the burette with titrant rather than water, drain the tip before reading, and let the meniscus settle.
- **Glassware calibration class.** Volumetric pipettes and burettes are calibrated to deliver (TD) while volumetric flasks are calibrated to contain (TC); using a TC vessel to deliver an aliquot introduces a systematic volume error. Temperature differences from calibration also expand water slightly.
- **Reaction completeness and activity.** Approximations neglect activity coefficients at higher ionic strength, and very weak acids or highly dilute analytes give shallow titration curves with poorly defined endpoints. Polyprotic acids need the stoichiometric equivalent chosen from the curve, not assumed from the formula.
- **Standard condition.** KHP or another primary standard that has absorbed water, was not dried as directed by its label, or was weighed below the balance's minimum weight adds a systematic bias that no amount of careful burette reading removes.

## Common mistakes

- Treating equivalence and endpoint as synonyms.
- Using phenolphthalein for a weak base–strong acid titration, or methyl orange for a weak acid–strong base titration.
- Weighing NaOH pellets and assuming they are pure, dry NaOH.
- Forgetting the stoichiometric factor for a diprotic acid or a non-1:1 reaction.
- Reading a burette to one decimal place or recording the final reading before the meniscus settles.
- Rounding the standardized molarity too early and carrying the rounded value into the sample calculation.
- Leaving a bubble in the tip or a hanging drop on the tip at the endpoint.
- Ignoring the indicator blank or adding several drops because the colour is faint.

## Worked example

**Problem.** Using the synthetic data above, standardize an approximately 0.1 M NaOH solution with KHP and assay a 25.00 mL acetic acid sample.

**Step 1: delivered volumes.** Subtract initial from final readings: KHP trials deliver 25.04, 25.03 and 25.04 mL; acetic acid trials deliver 19.78, 19.82 and 19.80 mL.

**Step 2: NaOH standardization.** With M(KHP) = 204.22 g/mol, the three trial molarities are 0.10012, 0.10012 and 0.10016 M, mean 0.10014 M, reported as 0.1001 M to four significant figures.

**Step 3: sample concentration.** The mean acetic acid volume is 19.80 mL, so C = 0.10014 × 19.80/25.00 = 0.07931 M, using the 1:1 stoichiometry.

**Step 4: indicator check.** The equivalence solution is 0.04426 M acetate, with [OH⁻] ≈ 4.96 × 10⁻⁶ M and pH = 8.70; phenolphthalein (8.2–10.0) brackets that pH.

**Step 5: report.** 0.07931 M acetic acid from three trials, with NaOH standardized as 0.1001 M and phenolphthalein as indicator.

## Limits of this lesson

All data are synthetic and all indicator ranges and acceptance expectations are approximate teaching values. The lesson does not describe an operating procedure, does not address regulatory or pharmacopoeial methods, and does not cover non-aqueous, redox, complexometric or potentiometric titrations, automatic titrators, polyprotic endpoint selection, activity corrections or carbonate speciation. Hand skill at filling a burette, controlling a stopcock and reading a meniscus still requires supervised bench practice.
