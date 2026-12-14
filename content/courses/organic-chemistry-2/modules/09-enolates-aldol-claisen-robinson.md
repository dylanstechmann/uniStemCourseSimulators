# Enolate Equilibria, Aldol / Claisen Condensations & Robinson Annulation

**Module:** 9 (`organic-chemistry-2-9`) | **Scope:** Theoretical & synthetic enolate thermodynamics and stereoselection (`organic-chemistry-2`, v0.1.0). Link-only comparators: [MIT OCW 5.13](https://ocw.mit.edu/courses/5-13-organic-chemistry-ii-fall-2006/pages/calendar/), [UCI Chem 51B](https://open.uci.edu/courses/chem_51b_organic_chemistry.html), and [OpenStax 22.1](https://openstax.org/books/organic-chemistry/pages/22-1-keto-enol-tautomerism).

## 1. $\alpha$-Carbon Acidity Ladder & Kinetic vs. Thermodynamic Enolate Control

Carbonyl $\alpha$-protons are weakly Brønsted acidic because deprotonation yields a resonance-delocalized **enolate** placing most negative charge onto electronegative oxygen ($\text{C=C–O}^-$). Acid–base equilibrium between a carbonyl substrate ($\text{p}K_{a,\text{CH}}$) and a base ($\text{B}^-$, conjugate acid $\text{p}K_{a,\text{BH}}$) follows:

$$K_{\text{deprot}} = 10^{\text{p}K_{a,\text{BH}} - \text{p}K_{a,\text{CH}}}.$$

| Substrate ($\alpha\text{-C–H}$) | Representative $\text{p}K_a$ (DMSO / $\text{H}_2\text{O}$ ref.) | Conjugate base of common base | Conjugate $\text{p}K_a$ |
| --- | --- | --- | --- |
| $\beta$-Diketone ($\text{CH}_2$ between two ketones) | $\sim 9$ | Alkoxide ($\text{RO}^-$) | $\sim 16\text{–}18$ |
| $\beta$-Ketoester ($\text{RCOCH}_2\text{CO}_2\text{R}'$) | $\sim 11$ | Amine ($\text{Et}_3\text{NH}^+$) | $\sim 10.7$ |
| Dialkyl malonate ($\text{CH}_2(\text{CO}_2\text{R})_2$) | $\sim 13$ | $\text{LDA}$ ($\text{iPr}_2\text{NH}$) | $\sim 36$ |
| Simple ketone ($\text{RCOCH}_3$) | $\sim 19\text{–}20$ | Hydride ($\text{H}_2$) | $\sim 35$ |
| Simple ester ($\text{RCH}_2\text{CO}_2\text{R}'$) | $\sim 25$ | Alkyllithium ($\text{R–H}$) | $\sim 50$ |

This $\text{p}K_a$ ladder separates **kinetic** from **thermodynamic** enolate generation for unsymmetrical ketones such as 2-methylcyclohexanone:
- **Kinetic enolate control:** A bulky, very strong base ($\text{LDA}$, $\text{p}K_{a,\text{BH}} \approx 36$) at low thermal energy ($195\text{ K}$) undergoes fast, irreversible proton transfer ($K_{\text{deprot}} \approx 10^{16}$) at the **less sterically hindered** $\alpha$-carbon, maximizing the less-substituted enolate.
- **Thermodynamic enolate control:** A weaker, reversible protic base ($\text{EtO}^-/\text{EtOH}$, $\text{p}K_{a,\text{BH}} \approx 16$) yields a tiny equilibrium enolate fraction ($K_{\text{deprot}} \approx 10^{-3}\text{ to }10^{-4}$), enabling rapid proton-shuttle equilibration toward the **more substituted, more stable** internal enolate (Zaitsev-like $\text{C=C}$ stabilization).

## 2. Aldol Diastereoselection & Zimmerman–Traxler Chair Transition States

When a metal enolate ($\text{M} = \text{Li}^+, \text{R}_2\text{B}^+$) adds to an aldehyde ($\text{R}'\text{CHO}$), the metal coordinates both the enolate oxygen and the aldehyde carbonyl oxygen, organizing a compact 6-membered **Zimmerman–Traxler chair transition state**. Placing the bulky aldehyde $\text{R}'$ substituent in the **pseudo-equatorial** orientation predicts *syn* vs. *anti* diastereoselectivity directly from $(E)/(Z)$ enolate geometry:
- **$(Z)$-Enolate** (where $\text{O–M}$ and the $\alpha$-substituent $R_1$ are *cis*/higher-priority *same side*) $\longrightarrow$ predominantly ***syn*-aldol** adduct.
- **$(E)$-Enolate** (where $\text{O–M}$ and $R_1$ are *trans*/opposite sides) $\longrightarrow$ predominantly ***anti*-aldol** adduct.

Because the Zimmerman–Traxler chair is tightest for short $\text{B–O}$ bonds ($1.4\text{–}1.5\text{ Å}$ vs. $\text{Li–O} \sim 1.9\text{ Å}$), boron enolates typically exhibit higher $\Delta\Delta G^\ddagger$ and larger diastereomeric excess ($\text{de} = \frac{[\text{major}] - [\text{minor}]}{[\text{major}] + [\text{minor}]} \times 100\%$) than lithium enolates.

## 3. Claisen / Dieckmann Condensations & Robinson Annulation

Unlike an aldol addition, the **Claisen condensation** of two ester molecules ($\text{RCH}_2\text{CO}_2\text{Et} \to \beta\text{-ketoester} + \text{EtO}^-$) has an unfavorable initial nucleophilic acyl-substitution equilibrium ($\Delta G^\circ_1 > 0$) because the ketone-bearing tetrahedral collapse leaves alkoxide. Why does the Claisen condensation succeed? Because the resulting $\beta$-ketoester ($\text{p}K_a \approx 11$) has an acidic $\alpha$-proton between *two* carbonyls! Using a **full stoichiometric equivalent** of alkoxide base ($\text{EtO}^-$, conjugate $\text{p}K_a \approx 16$) irreversibly deprotonates the $\beta$-ketoester ($\Delta\text{p}K_a \approx +5 \implies K_{\text{deprot}} \approx 10^5$, $\Delta G^\circ_{\text{deprot}} \approx -28.5\text{ kJ/mol}$), pulling the entire reaction network downhill until final acidic neutralization. (Esters with only one $\alpha$-proton cannot undergo irreversible final deprotonation and therefore fail under standard Claisen conditions.) Intramolecular Claisen condensation of 1,6- or 1,7-diesters forms 5- or 6-membered cyclic $\beta$-ketoesters (**Dieckmann cyclization**).

The **Robinson annulation** couples two classic carbonyl modes into a 6-membered cyclohexenone ring:
1. **1,4-Conjugate Michael Addition:** A ketone/$\beta$-dicarbonyl enolate attacks the $\beta$-carbon of an $\alpha,\beta$-unsaturated ketone (methyl vinyl ketone or analog) to form a **1,5-diketone** (a consonant $1,5$-difunctional motif!).
2. **Intramolecular Aldol Condensation + Dehydration:** Base-promoted enolization and cyclization close a stable **6-membered ring**, followed by $E1\text{cB}$ dehydration to the conjugated cyclohexenone.

## 4. Worked Numerical Example

Evaluate synthetic enolate network **SynthEnol-9** at $T = 195.0\text{ K}$ ($RT = 1.6213\text{ kJ/mol}$) and $298.15\text{ K}$ ($RT = 2.47896\text{ kJ/mol}$):

1. **Enolate Equilibrium Constant:** Treating a synthetic ketone ($\text{p}K_{a,\text{CH}} = 19.5$) with ethoxide ($\text{p}K_{a,\text{BH}} = 16.0$) gives:
   $$K_{\text{deprot}} = 10^{16.0 - 19.5} = 10^{-3.5} = 3.162 \times 10^{-4}$$
   (only $0.032\%$ enolate at equilibrium, ideal for thermodynamic equilibration). By contrast, $\text{LDA}$ ($\text{p}K_{a,\text{BH}} = 36.0$) gives $K_{\text{deprot}} = 10^{16.5}$, quantitative deprotonation.
2. **Zimmerman–Traxler Diastereomeric Excess:** If a $(Z)$-boron enolate favors the *syn*-aldol transition state by $\Delta\Delta G^\ddagger = 5.40\text{ kJ/mol}$ at $195.0\text{ K}$:
   $$\frac{[\text{syn}]}{[\text{anti}]} = \exp\!\left(\frac{5.40}{8.31446 \times 10^{-3} \times 195.0}\right) = \exp(3.3306) = 27.955,$$
   yielding $\text{de} = \frac{27.955 - 1}{27.955 + 1} \times 100\% = 93.1\%$ *syn* diastereoselectivity.
3. **Claisen Driving Force:** If initial acyl transfer has $\Delta G^\circ_1 = +14.0\text{ kJ/mol}$ and subsequent $\beta$-ketoester deprotonation ($\Delta\text{p}K_a = 5.0$ at $298.15\text{ K}$) contributes $\Delta G^\circ_2 = -2.47896 \times \ln(10) \times 5.0 = -28.54\text{ kJ/mol}$, the net free-energy change is $\Delta G^\circ_{\text{net}} = +14.0 - 28.54 = -14.54\text{ kJ/mol}$.

## 5. Assumptions and Scope Boundaries

Tabulated $\text{p}K_a$ comparisons neglect ion-pairing aggregation (dimeric/tetrameric lithium enolates) and solvent-specific solvation shifts between $\text{DMSO}$, $\text{THF}$, and protic alcohols. All thermodynamic and stereochemical models are synthetic instructional benchmarks without experimental cooling/quench procedures.
