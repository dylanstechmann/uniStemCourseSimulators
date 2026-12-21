# Enolate Equilibria, Aldol / Claisen Condensations & Robinson Annulation

**Module:** 9 (`organic-chemistry-2-9`) | **Scope:** Theoretical & synthetic enolate thermodynamics and stereoselection (`organic-chemistry-2`, v0.2.0). Link-only comparators: [MIT OCW 5.13](https://ocw.mit.edu/courses/5-13-organic-chemistry-ii-fall-2006/pages/calendar/), [UCI Chem 51B](https://open.uci.edu/courses/chem_51b_organic_chemistry.html), and [OpenStax 22.1](https://openstax.org/books/organic-chemistry/pages/22-1-keto-enol-tautomerism).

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

## 2. First-Principles Derivation: Regioselective Enolization, Zimmerman–Traxler Chair Sterics & Coupled Claisen Equilibria

### 2.1 Kinetic vs. Thermodynamic Enolate Partitioning and Regioisomer Inversion

For an unsymmetrical ketone bearing two chemically distinct $\alpha$-positions—the less-substituted site ($H_{\text{kin}}$, lower deprotonation barrier $\Delta G^\ddagger_{\text{kin}} < \Delta G^\ddagger_{\text{therm}}$) and the more-substituted site ($H_{\text{therm}}$, lower-energy internal alkene enolate $G^\circ_{\text{therm}} < G^\circ_{\text{kin}}$)—the rate of reverse protonation $k_{\text{rev}} = k_{\text{fwd}} / K_{\text{deprot}}$ sets the equilibration timescale:

- **Irreversible kinetic regime ($K_{\text{deprot}} \gg 1$, negligible conjugate acid $\text{BH}$):** Reverse protonation is frozen ($k_{\text{rev}}[\text{BH}] \approx 0$), so the enolate regioisomer ratio tracks activation barriers directly:
  $$\frac{[E_{\text{kin}}]}{[E_{\text{therm}}]} = \exp\!\left(\frac{\Delta G^\ddagger_{\text{therm}} - \Delta G^\ddagger_{\text{kin}}}{R T}\right).$$
  Because bulky $\text{LDA}$ encounters severe steric repulsion against the tertiary $\alpha$-carbon, $\Delta G^\ddagger_{\text{therm}} - \Delta G^\ddagger_{\text{kin}}$ commonly reaches $4\text{–}7\text{ kJ/mol}$ at $195\text{ K}$, driving $[E_{\text{kin}}]/[E_{\text{therm}}] > 20:1$.
- **Reversible thermodynamic regime ($K_{\text{deprot}} \ll 1$, protic solvent $\text{BH}$ or excess unreacted ketone):** Rapid proton shuttling establishes true chemical equilibrium between the two enolates:
  $$\frac{[E_{\text{therm}}]}{[E_{\text{kin}}]} = \exp\!\left(\frac{G^\circ_{\text{kin}} - G^\circ_{\text{therm}}}{R T}\right) = 10^{\text{p}K_{a,\text{kin}} - \text{p}K_{a,\text{therm}}}.$$
  Because alkyl substitution stabilizes the internal $\text{C=C}$ double bond of $E_{\text{therm}}$ by roughly $4\text{–}6\text{ kJ/mol}$, thermodynamic equilibration inverts the regioisomer distribution to favor the internal enolate.

### 2.2 Zimmerman–Traxler Chair Geometry and Diastereomeric Excess Scaling

In a chelated 6-membered **Zimmerman–Traxler chair transition state**, the metal center $M$ ($\text{Li}^+, \text{R}_2\text{B}^+$) bridges the enolate oxygen and the incoming aldehyde oxygen, locking the forming $\text{C–C}$ bond into an axial–equatorial chair geometry. The large aldehyde substituent $R'$ strongly prefers the **pseudo-equatorial** position to avoid a severe 1,3-diaxial clash against the axial ligand on $M$ and the enolate $R_2$ group. Consequently, enolate double-bond geometry maps deterministically onto product diastereochemistry:

- **$(Z)$-Enolate** ($\text{O–M}$ and $\alpha$-substituent $R_1$ on the same side) places $R_1$ pseudo-axial while $R'$ sits pseudo-equatorial, delivering the ***syn*-aldol** product.
- **$(E)$-Enolate** ($\text{O–M}$ and $R_1$ opposite) places both $R_1$ and $R'$ pseudo-equatorial, delivering the ***anti*-aldol** product.

The competing minor transition state must flip $R'$ into the pseudo-axial orientation, incurring a 1,3-diaxial steric penalty $\Delta\Delta G^\ddagger_{\text{chair}}$ that scales inversely with the metal–oxygen bond length $r_{\text{M–O}}$: shorter $\text{B–O}$ bonds ($1.45\text{ Å}$) compress the chair ring tightly relative to longer $\text{Li–O}$ bonds ($1.92\text{ Å}$), elevating $\Delta\Delta G^\ddagger_{\text{chair}}$ from $\sim 2.5\text{–}3.0\text{ kJ/mol}$ ($\text{Li}$) to $\sim 5.0\text{–}7.5\text{ kJ/mol}$ ($\text{R}_2\text{B}$). Converting the kinetic diastereomer ratio $r = [\text{major}]/[\text{minor}] = \exp(\Delta\Delta G^\ddagger / RT)$ into **diastereomeric excess ($\text{de}$)** gives the hyperbolic-tangent law:

$$\text{de} = \frac{[\text{major}] - [\text{minor}]}{[\text{major}] + [\text{minor}]} \times 100\% = \frac{r - 1}{r + 1} \times 100\% = \tanh\!\left(\frac{\Delta\Delta G^\ddagger}{2 R T}\right) \times 100\%.$$

### 2.3 Two-Step Coupled Equilibrium Proof of Stoichiometric Alkoxide Demand in Claisen Condensation

Why does the Claisen condensation of two ester equivalents ($2\,\text{RCH}_2\text{CO}_2\text{Et} \rightleftharpoons \beta\text{-ketoester} + \text{EtOH}$) fail under catalytic ethoxide yet succeed cleanly with $1.0\text{ equiv}$ of ethoxide? Express the mechanism as two coupled equilibria:

1. **Initial reversible acyl transfer ($K_1$):** Condensation of ester enolate with a second ester followed by $\text{EtO}^-$ expulsion is endergonic ($\Delta G^\circ_1 \approx +14.20\text{ kJ/mol}$ at $298.15\text{ K}$):
   $$K_1 = \exp\!\left(-\frac{\Delta G^\circ_1}{R T}\right) = \exp\!\left(-\frac{14.20}{2.47896}\right) = 3.253 \times 10^{-3}.$$
   Without a downstream thermodynamic sink, equilibrium stalls at $\sim 5\%$ conversion ($x/(1-x) \approx \sqrt{K_1}$).
2. **Irreversible $\beta$-ketoester deprotonation ($K_{\text{deprot}}$):** The neutral $\beta$-ketoester product contains a doubly activated $\alpha$-methylene proton ($\text{p}K_{a,\beta} \approx 10.80$). When a **full stoichiometric equivalent** of ethoxide ($\text{p}K_{a,\text{EtOH}} = 16.00$) is available, acid–base trapping multiplies $K_1$ by:
   $$K_{\text{deprot}} = 10^{\text{p}K_{a,\text{EtOH}} - \text{p}K_{a,\beta}} = 10^{16.00 - 10.80} = 10^{5.20} = 1.585 \times 10^{5}.$$

Multiplying the two coupled equilibrium constants gives the overall Claisen thermodynamic constant:

$$K_{\text{net}} = K_1 K_{\text{deprot}} = \exp\!\left(-\frac{\Delta G^\circ_1}{R T}\right)\cdot 10^{\text{p}K_{a,\text{EtOH}} - \text{p}K_{a,\beta}} = \left(3.253 \times 10^{-3}\right)\left(1.585 \times 10^{5}\right) = 515.5,$$

corresponding to $\Delta G^\circ_{\text{net}} = -RT\ln(515.5) = -15.48\text{ kJ/mol}$—driving condensation essentially to completion until final aqueous acidic workup reprotonates the stabilized enolate. Notice the immediate mechanistic corollary: an $\alpha,\alpha$-disubstituted ester (such as ethyl isobutyrate, bearing only **one** $\alpha$-proton) yields a $\beta$-ketoester lacking any $\alpha$-proton between the two carbonyls, so $K_{\text{deprot}}$ cannot operate and standard ethoxide Claisen condensation fails.

## 3. Dieckmann Cyclization & Robinson Annulation Topology

Intramolecular Claisen condensation of 1,6-diesters (forming 5-membered cyclic $\beta$-ketoesters) or 1,7-diesters (forming 6-membered cyclic $\beta$-ketoesters) is the **Dieckmann cyclization**, benefiting from favorable intramolecular cyclization entropy while retaining the same stoichiometric deprotonation driving force.

The **Robinson annulation** couples two consonant carbonyl reactions into a fused 6-membered cyclohexenone ring:
1. **1,4-Conjugate Michael Addition:** A ketone or $\beta$-dicarbonyl enolate attacks the electrophilic $\beta$-carbon of an $\alpha,\beta$-unsaturated ketone (methyl vinyl ketone or analog) to form a **1,5-diketone** (a consonant $1,5$-difunctional motif).
2. **Intramolecular Aldol Condensation + Dehydration:** Base-promoted enolization and cyclization close a strain-free **6-membered ring** (selectively favored over strained 4-membered or slower 8-membered closures), followed by $E1\text{cB}$ dehydration driven by extended $\pi$-conjugation to yield the $\alpha,\beta$-unsaturated cyclohexenone.

## 4. Quantitative Scaling and Regime Comparison

The table below compares enolate equilibration, Zimmerman–Traxler metal/temperature diastereoselection, and coupled Claisen thermodynamics:

| Enolate / condensation regime | Controlling parameter | Quantitative ratio / constant | Diastereomeric excess or $\Delta G^\circ_{\text{net}}$ | Mechanistic interpretation |
| --- | --- | ---: | ---: | --- |
| Ketone ($\text{p}K_a 19.5$) + $\text{EtO}^-$ ($\text{p}K_a 16.0$) | $\Delta\text{p}K_a = -3.5$ | $K_{\text{deprot}} = 3.162 \times 10^{-4}$ | $0.032\%$ enolate | Reversible thermodynamic equilibration |
| Ketone ($\text{p}K_a 19.5$) + $\text{LDA}$ ($\text{p}K_a 36.0$) | $\Delta\text{p}K_a = +16.5$ | $K_{\text{deprot}} = 3.16 \times 10^{16}$ | $100\%$ enolate | Irreversible kinetic deprotonation |
| Li enolate ZT chair ($298.15\text{ K}$) | $\Delta\Delta G^\ddagger = 2.80\text{ kJ/mol}$ | $[\text{major}]/[\text{minor}] = 3.09$ | $\text{de} = 51.2\%$ | Loose $\text{Li–O}$ bond, room $T$ |
| Li enolate ZT chair ($195.0\text{ K}$) | $\Delta\Delta G^\ddagger = 2.80\text{ kJ/mol}$ | $[\text{major}]/[\text{minor}] = 5.62$ | $\text{de} = 69.8\%$ | Lower $T$ sharpens selectivity |
| Boron enolate ZT chair ($195.0\text{ K}$) | $\Delta\Delta G^\ddagger = 5.40\text{ kJ/mol}$ | $[\text{syn}]/[\text{anti}] = 27.96$ | $\text{de} = 93.1\%$ | Tight $\text{B–O}$ bond maximizes 1,3-clash |
| Uncoupled Claisen acyl step ($298.15\text{ K}$) | $\Delta G^\circ_1 = +14.20\text{ kJ/mol}$ | $K_1 = 3.253 \times 10^{-3}$ | $\Delta G^\circ = +14.20\text{ kJ/mol}$ | Stalls without deprotonation sink |
| Coupled Claisen (+ $\beta$-deprot, $\Delta\text{p}K_a = 5.20$) | $K_{\text{net}} = K_1 \times 10^{5.20}$ | $K_{\text{net}} = 515.5$ | $\Delta G^\circ_{\text{net}} = -15.48\text{ kJ/mol}$ | Driven cleanly to $\beta$-ketoester enolate |

## 5. Worked Numerical Example

Evaluate synthetic enolate network **SynthEnol-9** at $T = 195.0\text{ K}$ ($RT = 1.6213\text{ kJ/mol}$) and $298.15\text{ K}$ ($RT = 2.47896\text{ kJ/mol}$):

1. **Enolate Equilibrium Constant:** Treating a synthetic ketone ($\text{p}K_{a,\text{CH}} = 19.5$) with ethoxide ($\text{p}K_{a,\text{BH}} = 16.0$) gives:
   $$K_{\text{deprot}} = 10^{16.0 - 19.5} = 10^{-3.5} = 3.162 \times 10^{-4}$$
   (only $0.032\%$ enolate at equilibrium, ideal for thermodynamic equilibration). By contrast, $\text{LDA}$ ($\text{p}K_{a,\text{BH}} = 36.0$) gives $K_{\text{deprot}} = 10^{16.5}$, quantitative deprotonation.
2. **Zimmerman–Traxler Diastereomeric Excess:** If a $(Z)$-boron enolate favors the *syn*-aldol transition state by $\Delta\Delta G^\ddagger = 5.40\text{ kJ/mol}$ at $195.0\text{ K}$:
   $$\frac{[\text{syn}]}{[\text{anti}]} = \exp\!\left(\frac{5.40}{8.31446 \times 10^{-3} \times 195.0}\right) = \exp(3.33062) = 27.956,$$
   yielding $\text{de} = \frac{27.956 - 1}{27.956 + 1} \times 100\% = 93.1\%$ *syn* diastereoselectivity.
3. **Claisen Driving Force:** If initial acyl transfer has $\Delta G^\circ_1 = +14.0\text{ kJ/mol}$ and subsequent $\beta$-ketoester deprotonation ($\Delta\text{p}K_a = 5.0$ at $298.15\text{ K}$) contributes $\Delta G^\circ_2 = -2.47896 \times \ln(10) \times 5.0 = -28.54\text{ kJ/mol}$, the net free-energy change is $\Delta G^\circ_{\text{net}} = +14.0 - 28.54 = -14.54\text{ kJ/mol}$.

## 6. Model Breakdown and Experimental Confounders

Simple $\text{p}K_a$ and monomeric Zimmerman–Traxler chair models break down in four mechanistic regimes:

- **Oligomeric aggregation of lithium enolates:** In ethereal solvents ($\text{THF}$, $\text{Et}_2\text{O}$), lithium enolates do not exist as isolated monomers; they self-assemble into cubic tetramers, dimers, and mixed aggregates with $\text{LiBr}$ or $\text{LDA}$. Aggregation alters both kinetic deprotonation rates and $(E)/(Z)$ enolate ratios (adding strongly coordinating co-solvents shifts the Ireland transition state from $(E)$- to $(Z)$-enolate preference).
- **Open (non-chelated) Mukaiyama aldol transition states:** When a silyl enol ether ($\text{C=C–OSiR}_3$) reacts with a Lewis-acid-activated aldehyde ($\text{TiCl}_4, \text{BF}_3$), silicon does not chelate both oxygens simultaneously. The reaction abandons the closed Zimmerman–Traxler chair for an **open extended** transition state governed by steric dipole minimization rather than simple $(Z)\to\text{syn}$ / $(E)\to\text{anti}$ correspondence.
- **Retro-aldol equilibration eroding kinetic diastereoselectivity:** Allowing a metal aldolate to warm enables reversible retro-aldol cleavage back to enolate + aldehyde; prolonged equilibration replaces kinetic *syn/anti* control with the thermodynamically less congested *anti* diastereomer (or triggers irreversible $E1\text{cB}$ dehydration to the $\alpha,\beta$-unsaturated enone).
- **Competing 1,2- vs. 1,4-addition and ester transesterification:** In Robinson annulations, hard lithium enolates often attack the enone carbonyl (1,2) rather than the $\beta$-carbon (1,4), and using mismatched alkoxide bases ($\text{MeO}^-$ on an ethyl ester) scrambles ester alkyl groups via transesterification during Claisen condensations.

## 7. Assumptions and Scope Boundaries

Tabulated $\text{p}K_a$ comparisons neglect ion-pairing aggregation and solvent-specific solvation shifts between $\text{DMSO}$, $\text{THF}$, and protic alcohols. All thermodynamic and stereochemical models are synthetic instructional benchmarks without experimental cooling/quench procedures.
