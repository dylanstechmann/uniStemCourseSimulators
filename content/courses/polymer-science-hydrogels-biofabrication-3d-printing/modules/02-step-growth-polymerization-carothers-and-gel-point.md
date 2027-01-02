# Step-Growth Polymerization: Carothers Equation, Stoichiometric Imbalance & Gel Point

## Learning aims

Step-growth polymerization builds macromolecules through successive condensation or addition reactions between complementary functional groups (for example, hydroxyl plus carboxylic acid forming polyesters such as PLGA, diamine plus diacid forming polyamides, or 4-arm PEG-thiol plus PEG-vinyl sulfone forming bioorthogonal click hydrogels). Because any two molecules bearing reactive end groups—monomer with monomer, dimer with trimer, or oligomer with oligomer—can react at any moment, step-growth kinetics behave fundamentally differently from chain-growth vinyl addition: monomer disappears rapidly while high molar mass emerges **only at extreme functional-group conversion** ($p > 0.98$) under strict stoichiometric balance ($r \approx 1$). Even a $2\%$ weighing error in monomer stoichiometry permanently caps chain length below $100$ repeat units regardless of how long the reactor runs!

When multifunctional monomers ($f \ge 3$, such as glycerol, pentaerythritol, or 4-arm/8-arm PEG macromers) enter a step-growth mixture, branching accelerates until a sample-spanning covalent network abruptly forms at the **gel point** $p_c$, transforming a pourable liquid precursor into an insoluble viscoelastic hydrogel. This module derives the linear Carothers equation, extends it to stoichiometric imbalance $r$ and monofunctional end-cappers, derives the Flory–Schulz most probable distribution ($Đ = 1 + p$), contrasts Carothers' average-functionality gelation estimate ($p_c = 2 / f_{\mathrm{avg}}$) against the statistical **Flory–Stockmayer** branching theory ($p_c = 1 / \sqrt{r(f - 1)}$), and diagnoses how primary intramolecular cyclization shifts real biofabrication gelation away from ring-free theory. All reaction conversions and hydrogel formulations are `synthetic-original` computational teaching models from an AI-assisted hobby/learning STEM project; they remain unreviewed, formative-only, strictly non-clinical, and non-GMP.

## Equal reactivity and molecular-weight buildup in linear step-growth reactions

Flory's **principle of equal reactivity** posits that the intrinsic rate constant $k$ for reaction between functional groups A and B is independent of the length of the chains attached to them once chains exceed a few bonds (provided the mixture stays well-mixed and viscosity has not entered the diffusion-controlled glassy regime). Under equal reactivity, every unreacted functional group carries the identical probability $p$ of having reacted at time $t$, where **extent of reaction** (conversion) is defined relative to initial limiting group count $N_{A,0}$:

$$
p = \frac{N_{A,0} - N_A}{N_{A,0}} \in [0, 1].
$$

Because every bond formed consumes one A group and one B group while merging two separate molecules into one larger molecule, each linkage decreases total molecule count $N$ by exactly $1$. Thus in an equimolar A–A + B–B (or self-condensing A–B) linear system starting with $N_0$ monomer units, the number of molecules remaining at conversion $p$ equals $N = N_0 (1 - p)$, immediately yielding the classic **Carothers equation**:

$$
\bar{X}_n = \frac{N_0}{N} = \frac{1}{1 - p}.
$$

At $p = 0.50$, half the functional groups are gone yet the average chain is merely a dimer ($\bar{X}_n = 2$)! Reaching $\bar{X}_n = 50$ requires $p = 0.980$, and reaching $\bar{X}_n = 125$ demands $p = 0.992$. Consequently, industrial polycondensations remove condensation byproducts (water, methanol) under vacuum aggressively to push equilibrium conversion past $99\%$.

## Derivation: Stoichiometric imbalance, Flory–Schulz distribution & Flory–Stockmayer gelation

### 1. Stoichiometric imbalance ratio $r$ and complete-conversion ceiling

Consider a linear A–A + B–B mixture with excess B groups so $N_{A,0} \le N_{B,0}$. Define the **stoichiometric ratio**:

$$
r = \frac{N_{A,0}}{N_{B,0}} \le 1.
$$

Initially there are $N_0 = \frac{1}{2}(N_{A,0} + N_{B,0}) = \frac{N_{A,0}}{2}\left(1 + \frac{1}{r}\right)$ total monomer molecules. When fraction $p$ of the limiting A groups has reacted, the number of covalent bonds formed equals $p N_{A,0}$, leaving total molecule count $N = N_0 - p N_{A,0}$. Taking the ratio $N_0 / N$ gives the **generalized Carothers equation**:

$$
\bar{X}_n = \frac{\frac{1}{2}(N_{A,0} + N_{B,0})}{\frac{1}{2}(N_{A,0} + N_{B,0}) - p N_{A,0}} = \frac{1 + r}{1 + r - 2 r p}.
$$

Check both limiting boundaries cleanly: when $r = 1$, $\bar{X}_n = 2 / (2 - 2p) = 1 / (1 - p)$; when conversion runs to total exhaustion of limiting A groups ($p = 1$), every remaining chain is capped on both ends by unreactive excess B groups, imposing an insurmountable molar-mass ceiling:

$$
\bar{X}_{n,\max} = \lim_{p \to 1} \bar{X}_n = \frac{1 + r}{1 - r}.
$$

Adding a monofunctional end-capper B' (count $N_{B'}$) acts identically to excess B2 with effective ratio $r_{\mathrm{eff}} = N_{A,0} / (N_{B,0} + 2 N_{B'})$, intentionally controlling chain length and sealing end groups against further thermal degradation.

### 2. Flory–Schulz most probable chain-length distribution

What is the full probability distribution of $x$-mers in an ideal equimolar linear step-growth polymer? Starting at one end of a randomly chosen chain, stepping along $x - 1$ internal reacted linkages (each with independent probability $p$) and terminating at an unreacted end group (probability $1 - p$) occurs with mole fraction $x_k = p^{k - 1}(1 - p)$. Evaluating the first and second moments over $k = 1, 2, \dots, \infty$ gives:

$$
\bar{X}_n = \frac{1}{1 - p}, \qquad \bar{X}_w = \frac{1 + p}{1 - p}, \qquad Đ = \frac{\bar{X}_w}{\bar{X}_n} = 1 + p.
$$

Thus every ideal linear step-growth polymer converges smoothly toward dispersity $Đ \to 2.0$ as conversion approaches unity!

### 3. Carothers vs. Flory–Stockmayer network gelation

When multifunctional monomers of functionality $f_i$ (number of reactive groups per molecule) are mixed, define the average functionality per monomer molecule:

$$
f_{\mathrm{avg}} = \frac{\sum_i N_i f_i}{\sum_i N_i}.
$$

Each bond formed consumes two functional groups, so at conversion $p$ the number of linkages formed equals $p N_0 f_{\mathrm{avg}} / 2$, leaving $N = N_0 (1 - p f_{\mathrm{avg}} / 2)$ molecules and number-average degree of polymerization $\bar{X}_n = \frac{2}{2 - p f_{\mathrm{avg}}}$. Setting the denominator to zero ($\bar{X}_n \to \infty$) produces the **Carothers gel point**:

$$
p_{c,\mathrm{Carothers}} = \frac{2}{f_{\mathrm{avg}}}.
$$

However, setting $\bar{X}_n \to \infty$ systematically **overestimates** the experimental gel conversion! Why? Because macroscopic gelation occurs the instant an infinite spanning cluster first appears ($\bar{X}_w \to \infty$), even while abundant finite oligomers (the soluble **sol fraction**) remain dispersed inside the pores and keep $\bar{X}_n$ small and finite! Flory and Stockmayer resolved this via Cayley-tree branching statistics: define the **branching coefficient** $\alpha$ as the probability that a functional group leaving one $f$-functional branch unit leads along a chain to another $f$-functional branch unit. Starting from one branch unit, each of the remaining $(f - 1)$ outgoing arms spawns $\alpha(f - 1)$ new branch units in the next generation; a percolation-spanning infinite cluster emerges whenever $\alpha(f - 1) \ge 1$, giving $\alpha_c = \frac{1}{f - 1}$. For a canonical step-growth hydrogel pairing an $f$-arm macromer $A_f$ (such as 4-arm PEG-thiol) with a linear crosslinker $B_2$ (such as PEG-diacrylate) at stoichiometric ratio $r = N_{A,0} / N_{B,0}$, stepping from A to B (probability $p_A$) and from the other B end to a new A branch unit (probability $p_B = r p_A$) yields $\alpha = p_A p_B = r p_A^2$, so the **Flory–Stockmayer critical gel conversion** is:

$$
\alpha_c = r p_c^2 = \frac{1}{f - 1} \implies p_c = \frac{1}{\sqrt{r(f - 1)}}.
$$

## Fully worked example

Evaluate five step-growth and click-hydrogel gelation benchmarks:

1. **Equimolar linear Carothers conversion at $p = 0.980$ vs. $p = 0.992$:**
   $$
   \bar{X}_n(0.980) = \frac{1}{1 - 0.980} = \frac{1}{0.020} = 50.00, \qquad \bar{X}_n(0.992) = \frac{1}{1 - 0.992} = \frac{1}{0.0080} = 125.0.
   $$
   Pushing conversion by just $1.2$ percentage points more than doubles chain length!

2. **Stoichiometric imbalance $r = 0.960$ at $p = 0.980$:**
   $$
   \bar{X}_n = \frac{1 + 0.960}{1 + 0.960 - 2(0.960)(0.980)} = \frac{1.960}{1.960 - 1.8816} = \frac{1.960}{0.0784} = 25.00.
   $$
   A $4\%$ stoichiometric mismatch cuts degree of polymerization cleanly in half ($50.00 \to 25.00$).

3. **Absolute stoichiometric ceiling for $r = 0.980$ at complete conversion $p = 1.000$:**
   $$
   \bar{X}_{n,\max} = \frac{1 + 0.980}{1 - 0.980} = \frac{1.980}{0.020} = 99.00.
   $$

4. **Carothers gel point for $2.00\ \mathrm{mol}$ glycerol ($f = 3$) + $3.00\ \mathrm{mol}$ adipic acid ($f = 2$):**
   Total reactive groups $= 2.00(3) + 3.00(2) = 12.00\ \mathrm{mol}$ (stoichiometrically balanced $6.00\ \mathrm{OH}$ and $6.00\ \mathrm{COOH}$) across $5.00\ \mathrm{mol}$ monomers, so $f_{\mathrm{avg}} = 12.00 / 5.00 = 2.400$:
   $$
   p_{c,\mathrm{Carothers}} = \frac{2}{2.400} = 0.8333 = 83.33\%.
   $$

5. **Flory–Stockmayer statistical gel point for stoichiometric ($r = 1.00$) 4-arm PEG-thiol ($f = 4$) + linear PEG-diacrylate ($B_2$):**
   $$
   p_c = \frac{1}{\sqrt{(1.00)(4 - 1)}} = \frac{1}{\sqrt{3}} = 0.5774 = 57.74\%.
   $$
   Notice that if instead we applied Carothers ($1\ \mathrm{mol}\ A_4 + 2\ \mathrm{mol}\ B_2 \implies f_{\mathrm{avg}} = 8/3 = 2.667$), Carothers would overestimate $p_c = 2 / 2.667 = 75.0\%$, missing actual gel onset by more than $17$ percentage points!

## Regimes and model breakdown

Real biofabrication prepolymer mixtures depart from ideal ring-free Flory–Stockmayer gelation through four concrete mechanisms:

- **Intramolecular cyclization (primary and secondary loops):** Flory–Stockmayer assumes a loop-free Cayley tree where every bond bridges two distinct molecules. In dilute aqueous hydrogel precursors ($c \lesssim c^*$, typical of soft $2\text{–}5\ \mathrm{wt\%}$ cell-encapsulating click gels), two arms on the same $A_4$ star frequently react with opposite ends of the same $B_2$ crosslinker, wasting two functional groups on an elastically inactive **primary loop** and pushing observed $p_c$ substantially above $1/\sqrt{r(f - 1)}$!
- **Unequal reactivity and substitution effects:** Once the first hydroxyl on glycerol reacts, steric crowding or electronic shifts alter the rate constant of the remaining secondary hydroxyl, skewing branch densities relative to the equal-reactivity assumption.
- **Diffusion-controlled vitrification before gelation:** In solvent-free thermosets or rapidly cooling melt step-growth systems, rising $T_g(p)$ can overtake reactor temperature $T_{\mathrm{rxn}}$ before $p$ reaches $p_c$, freezing the mixture into an ungelled glass rather than a crosslinked elastomer (the time–temperature–transformation or TTT diagram).
- **Side reactions and monomer volatility:** Oxidative disulfide formation between thiols, Michael-addition hydrolysis of maleimides, or evaporation of volatile diamines drift effective $r$ away from nominal batch stoichiometry mid-reaction.

All conversions, stoichiometric ratios, and gelation benchmarks above are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero ISO 10993 or cGMP manufacturing claims.
