# Allosteric enzyme models and hemoglobin T/R cooperativity

The [binding equilibria lesson](07-binding-equilibria-and-cooperativity.md) introduced the empirical Hill equation, $Y = P^n/(P_{50}^n + P^n)$, to summarize a sigmoidal saturation curve, while the [enzyme mechanisms lesson](02-enzyme-mechanisms-and-inhibition.md) analyzed single-site hyperbolic kinetics. Neither reading explains the physical mechanism by which binding at one site changes the affinity or catalytic rate of a distant site on the same protein. This lesson builds the two classical structural-thermodynamic frameworks for cooperativity and allosteric control—the **concerted Monod–Wyman–Changeux (MWC)** model and the **sequential Koshland–Némethy–Filmer (KNF)** / Adair model—then connects them to the quaternary **T-to-R transition** of hemoglobin and to heterotropic K-type and V-type enzyme regulation. Every parameter, protein system and concentration below is synthetic or textbook-level.

Both public curriculum comparators in the scope crosswalk include allosteric protein models alongside hemoglobin cooperativity: the [MIT OCW 7.05 General Biochemistry (Spring 2020) readings](https://ocw.mit.edu/courses/7-05-general-biochemistry-spring-2020/pages/readings/) (session 6 on protein–ligand cooperativity and allostery) and the [University of Guelph BIOC*3560 outline (Winter 2023)](https://www.uoguelph.ca/mcb/system/files/BIOC3560_W23_SG_Final_0.pdf) (Parts A and B on oxygen-binding proteins and enzyme regulation), complemented by the link-only [RCSB PDB-101 Hemoglobin overview](https://pdb101.rcsb.org/motm/41). Both courses are link-only scope comparators; no text, figure or problem is reproduced.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute MWC fractional saturation Y_bar and active R-state fraction R_bar from L, c and alpha, and contrast concerted allostery with sequential KNF Adair coupling.
2. Relate the structural T-to-R transition of hemoglobin—iron spin and heme planarity, proximal His F8 shift, and intersubunit salt bridges—to cooperative oxygen binding.
3. Distinguish homotropic and heterotropic allosteric effectors and predict how K-type and V-type effectors shift apparent L, K_0.5 and Vmax.

## The concerted MWC two-state model

In 1965, Monod, Wyman, and Changeux proposed a symmetry-preserving two-state model for an oligomeric protein of $n$ identical subunits. Rather than allowing mixed subunit conformations within the same oligomer, the **concerted MWC model** postulates a pre-existing equilibrium between two global quaternary states: a low-affinity **tense ($T$) state** and a high-affinity **relaxed ($R$) state**. All $n$ subunits switch conformation together, so hybrid oligomers such as $T_3 R_1$ or $T_2 R_2$ are excluded by symmetry.

Three dimensionless or thermodynamic quantities govern the unperturbed oligomer:

1. The **allosteric constant** in the absence of ligand,
   \[
   L = \frac{[T_0]}{[R_0]},
   \]
   which is typically much greater than $1$ (e.g., $L = 1000$) when the unliganded protein rests predominantly in the $T$ state.
2. The **non-exclusive binding ratio**,
   \[
   c = \frac{K_R}{K_T},
   \]
   where $K_R$ and $K_T$ are the intrinsic microscopic dissociation constants for a single site in the $R$ and $T$ conformations, respectively. Because $R$ binds tighter than $T$, $K_R < K_T$ and $0 \le c < 1$. The limiting case $c = 0$ represents **exclusive binding** to $R$ ($T$ has zero affinity).
3. The **normalized ligand concentration**,
   \[
   \alpha = \frac{[L]}{K_R},
   \]
   so that ligand binding to one $R$ site carries statistical weight $\alpha$ and binding to one $T$ site carries weight $c\alpha$.

Because all $n$ sites within a given quaternary state bind ligand independently with the same microscopic constant, summing the binding polynomial over all $T_i$ ($i = 0, \dots, n$) and $R_i$ ($i = 0, \dots, n$) species yields the partition denominator $Z = L(1 + c\alpha)^n + (1 + \alpha)^n$. Two distinct observables follow immediately:

- **Active ($R$-state) fraction**, the fraction of oligomers in the $R$ conformation regardless of how many sites are occupied:
  \[
  \bar{R} = \frac{(1 + \alpha)^n}{L(1 + c\alpha)^n + (1 + \alpha)^n}.
  \]
- **Fractional saturation**, the fraction of all $n$ binding sites occupied by ligand across both states:
  \[
  \bar{Y} = \frac{L c \alpha (1 + c\alpha)^{n-1} + \alpha (1 + \alpha)^{n-1}}{L(1 + c\alpha)^n + (1 + \alpha)^n}.
  \]

Notice two critical features of these equations. First, when $c = 0$ (exclusive $R$ binding), $\bar{R} = (1+\alpha)^n / [L + (1+\alpha)^n]$ and $\bar{Y} = \alpha(1+\alpha)^{n-1} / [L + (1+\alpha)^n]$, so $\bar{R} = \bar{Y} (1 + \alpha)/\alpha > \bar{Y}$ whenever $\alpha$ is finite. Even when only one or two ligands have bound to an $R$ tetramer, all four subunits are already in the $R$ conformation, meaning $\bar{R}$ rises ahead of $\bar{Y}$! Second, cooperativity in the MWC model arises solely from **population shifting** ($T \to R$) weighted by $(1 + \alpha)^n$ versus $L(1 + c\alpha)^n$; each individual binding event within $T$ or within $R$ is non-cooperative. Consequently, a single-equilibrium MWC protein can exhibit positive cooperativity ($n_H > 1$) or hyperbolic binding ($L = 0$ or $c = 1$), but it **cannot produce negative homotropic cooperativity** ($n_H < 1$).

## Sequential KNF and Adair models

The **sequential Koshland–Némethy–Filmer (KNF)** model starts from induced fit ([Lesson 1](01-protein-structure-and-molecular-recognition.md)): ligand binding to one subunit alters that subunit's tertiary structure ($T \to R$), and mechanical contacts across subunit interfaces propagate to neighboring empty subunits. Unlike MWC, KNF allows **hybrid conformational intermediates** ($T_3 R_1$, $T_2 R_2$, $T_1 R_3$ in a tetramer) and does not require a pre-existing $R_0$ state in the absence of ligand.

Mathematically, any $n$-site equilibrium binding isotherm can be written as a general **Adair binding polynomial** using macroscopic stepwise association constants $K_1, K_2, \dots, K_n$:

\[
\bar{Y} = \frac{K_1 [L] + 2 K_1 K_2 [L]^2 + \dots + n (K_1 \cdots K_n)[L]^n}{n\bigl(1 + K_1[L] + K_1 K_2[L]^2 + \dots + (K_1 \cdots K_n)[L]^n\bigr)}.
\]

For a symmetric two-site KNF dimer with intrinsic microscopic association constant $K_a$ (for the $T \to R\text{-}L$ step) and a pairwise subunit-interaction factor $\sigma$ modifying the second binding step ($T\text{-}R \to R\text{-}R$ interface penalty or stabilization), the statistical weights of $0$, $1$, and $2$ bound ligands are $1$, $2 K_a [L]$, and $\sigma (K_a [L])^2$. Thus:

\[
\bar{Y}_{\text{KNF, dimer}} = \frac{K_a[L] + \sigma (K_a[L])^2}{1 + 2 K_a[L] + \sigma (K_a[L])^2}.
\]

Inspecting $\sigma$ reveals why KNF is strictly more general in sign than MWC:
- When $\sigma = 1$, $\bar{Y} = K_a[L]/(1 + K_a[L])$ (independent, non-cooperative hyperbolic sites).
- When $\sigma > 1$, the second ligand binds more favorably than the first (positive cooperativity, Hill $n_H > 1$).
- When $0 < \sigma < 1$, binding the first ligand makes the second subunit interface *less* favorable, producing **negative cooperativity** ($n_H < 1$), where the curve rises steeply at low $[L]$ and flattens slowly toward saturation. Observing $n_H < 1$ in a homogeneous oligomer therefore rules out a pure single-equilibrium MWC model and points toward sequential negative coupling (or nonequivalent binding sites).

## Structural basis of the hemoglobin T-to-R transition

Hemoglobin is an $\alpha_2\beta_2$ tetramer (a dimer of $\alpha\beta$ protomers: $\alpha_1\beta_1$ and $\alpha_2\beta_2$) whose cooperativity exemplifies a structural switch between the deoxy **$T$ state** and the oxy **$R$ state**:

1. **Spin-state and iron-doming trigger**: In deoxyhemoglobin ($T$), each heme $\text{Fe}^{2+}$ is five-coordinate and **high-spin**, with a large ionic radius that forces the iron atom roughly $0.04\text{ nm}$ out of the mean porphyrin plane toward the **proximal histidine** ($\text{His F8}$: $\text{His87}\alpha$, $\text{His92}\beta$). When $\text{O}_2$ binds as the sixth axial ligand, the ligand field strengthens, $\text{Fe}^{2+}$ transitions to **low-spin**, its ionic radius shrinks, and $\text{Fe}^{2+}$ snaps into the porphyrin plane.
2. **Helix F lever**: Moving $\text{Fe}^{2+}$ into the plane pulls the covalently coordinated $\text{His F8}$ side chain by ~$0.04\text{ nm}$ and drags the entire **F-helix** across the subunit.
3. **Salt-bridge rupture and quaternary rotation**: The shift of the F-helix perturbs the FG corner at the $\alpha_1\beta_2$ (and $\alpha_2\beta_1$) sliding interface, breaking a network of intersubunit **salt bridges** (ion pairs, including C-terminal electrostatic contacts) that stabilize the $T$ conformation. Once enough bridges break, one $\alpha\beta$ dimer rotates by roughly $15^\circ$ and translates slightly relative to the other, snapping the entire tetramer into the high-affinity $R$ state.

Isolated myoglobin is a monomer with no quaternary interface; although its heme iron also moves slightly upon oxygenation, there are no intersubunit salt bridges to break and no second dimer to rotate, so myoglobin's binding remains hyperbolic ($n_H = 1$). Real hemoglobin actually shows mixed concerted-plus-sequential nuances (often modeled as tertiary-quaternary or TTS extensions), yet the Perutz $T/R$ salt-bridge mechanism provides the foundational link between local heme geometry and global cooperativity.

## Homotropic versus heterotropic effectors: K-type and V-type control

A ligand that modulates its own binding affinity at other sites on the same protein is a **homotropic effector** (such as $\text{O}_2$ on hemoglobin, or substrate fructose 6-phosphate on phosphofructokinase-1 in [Lesson 10](10-glycolysis-energy-charge-and-amp-signal.md)). A regulatory molecule chemically distinct from the substrate or primary ligand is a **heterotropic effector** (such as ATP, AMP, citrate, $\text{H}^+$, or 2,3-bisphosphoglycerate).

In the MWC framework, heterotropic effectors bind to regulatory sites that differ in affinity between $T$ and $R$, rescaling the **effective allosteric constant** $L_{\text{eff}}$ without changing the intrinsic substrate constants $K_R$ and $K_T$:
- An **allosteric inhibitor** $I$ that binds exclusively to $m$ identical independent sites on the $T$ state with dissociation constant $K_I$ stabilizes $T$ and raises the apparent allosteric constant:
  \[
  L_{\text{eff}} = L_0 \left(1 + \frac{[I]}{K_I}\right)^m.
  \]
- An **allosteric activator** $A$ that binds exclusively to $m$ sites on the $R$ state with constant $K_A$ stabilizes $R$ and lowers the apparent allosteric constant:
  \[
  L_{\text{eff}} = \frac{L_0}{(1 + [A]/K_A)^m}.
  \]

Comparing how effectors reshape enzyme velocity curves separates two idealized regulatory classes:
- **K-type allosteric enzymes**: $T$ and $R$ share the same catalytic turnover ($k_{\text{cat},T} = k_{\text{cat},R}$), so $V_{\max}$ stays fixed while $R$ and $T$ differ in substrate affinity ($c = K_R/K_T < 1$). Raising $L_{\text{eff}}$ via a $T$-stabilizing inhibitor increases the substrate concentration needed for half-maximal velocity (**raises $K_{0.5}$**) and makes the curve more sigmoidal; lowering $L_{\text{eff}}$ via an $R$-stabilizing activator decreases $K_{0.5}$ and shifts the curve toward a hyperbola.
- **V-type allosteric enzymes**: $T$ and $R$ bind substrate with identical affinity ($K_R = K_T$, so $c = 1$ and substrate alone does not shift $T \rightleftharpoons R$), but $R$ has a much higher catalytic rate constant than $T$ ($k_{\text{cat},R} \gg k_{\text{cat},T}$). Consequently, substrate saturation curves remain hyperbolic, and heterotropic effectors modulate **apparent $V_{\max}$** by shifting $\bar{R}$ without altering $K_{0.5}$.

## Worked example

**Problem.** A synthetic MWC tetramer ($n = 4$) has intrinsic allosteric constant $L = 1000$, non-exclusive binding ratio $c = K_R/K_T = 0.020$, and $R$-state dissociation constant $K_R = 2.0\text{ mmHg}$. (a) Calculate the active $R$-state fraction $\bar{R}$ and fractional saturation $\bar{Y}$ at $P = 10.0\text{ mmHg}$. (b) Separately, a synthetic 2-site KNF dimer has $K_a = 1.0\text{ }\mu\text{M}^{-1}$ and subunit interaction factor $\sigma = 0.25$; find $\bar{Y}$ at $[L] = 1.0\text{ }\mu\text{M}$.

**Step 1: dimensionless ligand terms for the MWC tetramer.** $\alpha = P/K_R = 10.0/2.0 = 5.0$, and $c\alpha = 0.020 \times 5.0 = 0.10$.

**Step 2: partition terms.** $(1 + \alpha)^4 = 6^4 = 1296.0$, and $L(1 + c\alpha)^4 = 1000 \times 1.1^4 = 1000 \times 1.4641 = 1464.1$. Their sum is $Z = 1464.1 + 1296.0 = 2760.1$.

**Step 3: $\bar{R}$ and $\bar{Y}$.**
\[
\bar{R} = \frac{1296.0}{2760.1} = 0.4695 \approx 0.470.
\]
For $\bar{Y}$, $(1 + \alpha)^3 = 6^3 = 216$ and $(1 + c\alpha)^3 = 1.1^3 = 1.331$, so
\[
\bar{Y} = \frac{1000(0.020)(5.0)(1.331) + 5.0(216)}{2760.1} = \frac{133.1 + 1080.0}{2760.1} = \frac{1213.1}{2760.1} = 0.4395 \approx 0.440.
\]
Notice $\bar{R} > \bar{Y}$ because switching one tetramer to $R$ converts all four sites to the $R$ conformation before all four sites are occupied.

**Step 4: KNF dimer with negative cooperativity.** With $x = K_a[L] = 1.0 \times 1.0 = 1.0$ and $\sigma = 0.25$,
\[
\bar{Y}_{\text{KNF}} = \frac{1.0 + 0.25(1.0)^2}{1 + 2(1.0) + 0.25(1.0)^2} = \frac{1.25}{3.25} = 0.3846 \approx 0.385,
\]
below the $0.500$ saturation an independent ($\sigma = 1$) dimer would reach at $[L] = 1/K_a$.

## Common mistakes and checks

- Confusing $\bar{R}$ (fraction of oligomers in the $R$ state) with $\bar{Y}$ (fraction of all binding sites occupied); they are generally unequal.
- Dropping the subunit exponent $n$ in $(1 + \alpha)^n$, $(1 + c\alpha)^n$, or $(1 + [I]/K_I)^m$ when evaluating MWC partition sums or $L_{\text{eff}}$.
- Treating $c = K_R/K_T$ as larger than $1$; because $R$ is the high-affinity (lower $K_d$) state, $c < 1$ when $R$ binds tighter than $T$.
- Claiming that an MWC enzyme can generate negative homotropic cooperativity ($n_H < 1$) from a single two-state equilibrium; negative cooperativity requires sequential coupling ($\sigma < 1$) or nonequivalent sites.
- Describing a K-type inhibitor as lowering $V_{\max}$ at saturating substrate; in a pure K-type MWC enzyme, high substrate pushes $\bar{R} \to 1$ and restores full $V_{\max}$ (raising $K_{0.5}$ instead).

A quick check: at $\alpha \gg 1$ with $c \ll 1$, $(1 + \alpha)^n$ dominates $L(1 + c\alpha)^n$, so both $\bar{R}$ and $\bar{Y}$ approach $1$ regardless of $L$.

## Limits of this lesson

All allosteric constants, dissociation constants, interaction factors, and concentrations are synthetic teaching values. Pure two-state MWC and pairwise KNF dimer models omit tertiary-quaternary coupling, multiple conformational sub-states, ligand depletion, and explicit kinetic rate constants for conformational isomerization. The structural summary of hemoglobin omits isoform differences, post-translational modifications, and physiological gas-exchange transport details developed in the next lesson. This package gives no laboratory protocol or medical advice, and no clinical or therapeutic claim is made. Original instruction has substantial AI assistance and uses link-only scope comparators and references without copied source text. The course remains partial, unreviewed and formative-only.
