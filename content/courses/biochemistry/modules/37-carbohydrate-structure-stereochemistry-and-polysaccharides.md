# Carbohydrate structure, stereochemistry and polysaccharides

The metabolic lessons in weeks 10–13—[glycolysis](10-glycolysis-energy-charge-and-amp-signal.md), [gluconeogenesis](16-gluconeogenesis-bypass-and-reciprocal-control.md), [glycogen storage and mobilization](17-glycogen-storage-and-mobilization.md), and the [pentose phosphate pathway](18-pentose-phosphate-pathway.md)—assume familiarity with monosaccharide stereochemistry, cyclic anomers, glycosidic bonds, and polysaccharide architecture. Previously, this package introduced only glycogen's $\alpha(1\to 4)$ and $\alpha(1\to 6)$ links inside a metabolic regulation lesson. This reading supplies the structural chemistry before glycolysis begins: **monosaccharide classification and D/L stereochemistry**, **hemiacetal cyclization, chair conformations and mutarotation thermodynamics**, **glycosidic bond regio-/stereochemistry and reducing versus non-reducing ends**, and **structural, storage and polyanionic extracellular polysaccharides**. Every specific rotation, equilibrium constant, chain length and charge density below is synthetic or textbook-level.

The [MIT OCW 7.05 General Biochemistry (Spring 2020) readings](https://ocw.mit.edu/courses/7-05-general-biochemistry-spring-2020/pages/readings/) introduce carbohydrate structure in session 12 and carbohydrate metabolism in session 19, and the link-only [OpenStax Biology 2e Section 3.2 Carbohydrates](https://openstax.org/books/biology-2e/pages/3-2-carbohydrates) provides a standard conceptual reference on monosaccharides, disaccharides, and polysaccharides. Both sources are link-only comparators or references in the scope crosswalk; no text, figure or problem is reproduced.

## Learning objectives

By the end of this lesson, you should be able to:

1. Classify monosaccharides by carbonyl group, carbon count, D/L configuration and epimer relationships, and compute alpha/beta-anomer equilibrium fractions and free-energy differences from mutarotation data.
2. Interpret glycosidic-bond stereochemistry and regioselectivity in disaccharides (maltose, lactose, sucrose) and distinguish reducing from non-reducing sugars.
3. Relate polysaccharide linkage geometry and branching frequency (cellulose, chitin, amylose, amylopectin, glycogen) to hydrogen-bonding networks and non-reducing-end density, and compute glycosaminoglycan fixed-charge density.

## Monosaccharides: D/L stereochemistry and epimers

Simple monosaccharides have the empirical formula $(\text{CH}_2\text{O})_n$ and are classified by two structural axes:
- **Carbonyl group**: **aldoses** bear a terminal aldehyde at C1 (such as glyceraldehyde, ribose, glucose, mannose, galactose), whereas **ketoses** bear an internal ketone, most commonly at C2 (such as dihydroxyacetone, ribulose, fructose).
- **Carbon count**: trioses ($C_3$), tetroses ($C_4$), pentoses ($C_5$), and hexoses ($C_6$).

In open-chain Fischer projections, each internal secondary-alcohol carbon ($\text{-CHOH-}$) is a chiral center. An open-chain **aldohexose** ($C_6$, carbonyl at C1, primary alcohol at C6) has $n_{\text{chiral}} = 4$ chiral carbons (C2, C3, C4, C5) and therefore $2^4 = 16$ open-chain stereoisomers ($8$ D and $8$ L). An open-chain **2-ketohexose** (carbonyl at C2, primary alcohols at C1 and C6) has $n_{\text{chiral}} = 3$ chiral carbons (C3, C4, C5) and $2^3 = 8$ stereoisomers ($4$ D and $4$ L).

By the Fischer–Rosanoff convention, **D versus L** is assigned exclusively from the configuration of the **highest-numbered chiral carbon** (the chiral center farthest from the carbonyl: C5 in hexoses, C4 in pentoses) relative to D-glyceraldehyde (in a standard Fischer projection with C1 at the top, the D-sugar's OH at that reference carbon points right). Crucially, D/L denotes absolute stereochemical configuration, **not** the sign of optical rotation ($+$ or $-$): D-glucose is dextrorotatory ($+$), whereas D-fructose is strongly levorotatory ($-$).

Two diastereomers that differ in configuration at **only one** chiral carbon are **epimers**:
- **D-glucose and D-mannose** are **C2 epimers**.
- **D-glucose and D-galactose** are **C4 epimers**.

## Cyclization, chair conformations and mutarotation

In aqueous solution, pentoses and hexoses exist overwhelmingly as five-membered (**furanose**) or six-membered (**pyranose**) rings formed by reversible intramolecular nucleophilic attack of a hydroxyl oxygen on the carbonyl carbon. For D-glucose, attack by the C5 hydroxyl on the C1 aldehyde creates a cyclic **hemiacetal** with a new chiral center at **C1**, the **anomeric carbon** (in D-fructose, C5-OH or C6-OH attacks the C2 ketone to form a cyclic **hemiketal**).

The two diastereomers formed at the anomeric carbon are **anomers**:
- In the **$\alpha$-anomer**, the anomeric $\text{-OH}$ (at C1 of an aldose) sits *trans* to the exocyclic C6 $-\text{CH}_2\text{OH}$ group in a Haworth projection (pointing down in a standard D-pyranose drawing, and **axial** in the low-energy $^4C_1$ chair of $\alpha$-D-glucopyranose).
- In the **$\beta$-anomer**, the anomeric $\text{-OH}$ sits *cis* to the C6 $-\text{CH}_2\text{OH}$ group (pointing up in a D-pyranose Haworth drawing, and **equatorial** in the $^4C_1$ chair of $\beta$-D-glucopyranose).

In the $^4C_1$ chair conformation of **$\beta$-D-glucopyranose**, every single non-hydrogen ring substituent—C1-OH, C2-OH, C3-OH, C4-OH, and C5-$\text{CH}_2\text{OH}$—occupies an **equatorial** position, minimizing 1,3-diaxial steric clashes. In water, steric preference outweighs the electronic anomeric effect that slightly favors an axial electronegative group, so $\beta$-D-glucopyranose accounts for roughly $64\%$ of glucose at equilibrium and $\alpha$-D-glucopyranose roughly $36\%$ (with $< 1\%$ open-chain aldehyde).

Because ring opening and re-closing via the open-chain form are reversible in water, dissolving pure crystalline $\alpha$-anomer or pure $\beta$-anomer leads to **mutarotation**, a spontaneous drift in specific optical rotation $[\alpha]_D$ to the same equilibrium value $[\alpha]_{\text{eq}}$. Neglecting the trace open-chain species, the equilibrium mole fraction of $\alpha$ satisfies $[\alpha]_{\text{eq}} = f_\alpha [\alpha]_\alpha + (1 - f_\alpha)[\alpha]_\beta$, giving:

\[
f_\alpha = \frac{[\alpha]_{\text{eq}} - [\alpha]_\beta}{[\alpha]_\alpha - [\alpha]_\beta}, \qquad f_\beta = 1 - f_\alpha.
\]

From the equilibrium constant $K_{\text{eq}} = [\beta]/[\alpha] = f_\beta / f_\alpha$, the standard free-energy difference for $\alpha \to \beta$ is $\Delta G^\circ = -RT \ln K_{\text{eq}}$ ($RT = 2.479\text{ kJ/mol}$ at $25\text{ }^\circ\text{C}$, [Lesson 6](06-free-energy-coupling-and-redox.md)).

## Glycosidic bonds, disaccharides and reducing ends

When an anomeric hemiacetal (or hemiketal) reacts with an alcohol—such as a hydroxyl group on a second monosaccharide—with loss of water, it forms an **acetal** (or **ketal**) called a **glycosidic bond**. Locking the anomeric carbon into an acetal prevents spontaneous ring opening to a free aldehyde or ketone, freezing that residue in its $\alpha$ or $\beta$ configuration.

Three classic disaccharides illustrate how linkage regio- and stereochemistry control chemical reactivity:
- **Maltose**: $\alpha$-D-glucopyranosyl-$(1\to 4)$-D-glucopyranose. Only the first glucose uses its anomeric C1 in the glycosidic bond; the second retains a free C1 hemiacetal, so maltose undergoes mutarotation and is a **reducing sugar** (its open-chain aldehyde can reduce $\text{Cu}^{2+}$ or $\text{Ag}^+$ under alkaline test conditions).
- **Lactose**: $\beta$-D-galactopyranosyl-$(1\to 4)$-D-glucopyranose. Because the galactose anomeric carbon (C1, locked $\beta$) connects to C4 of glucose, the glucose unit retains a free hemiacetal at C1, making lactose a **reducing sugar**.
- **Sucrose**: $\alpha$-D-glucopyranosyl-$(1\leftrightarrow 2\beta)$-D-fructofuranoside. Both anomeric carbons (C1 of glucose in the $\alpha$ configuration and C2 of fructose in the $\beta$ configuration) are joined head-to-head in an acetal–ketal bond. Neither ring can open spontaneously, so sucrose cannot mutarotate and is a **non-reducing sugar**.

## Polysaccharides: linkage geometry, branching and fixed charge

Polysaccharide physical properties depend directly on whether their glycosidic linkages are $\alpha$ or $\beta$ and how often they branch:

1. **Structural polymers ($\beta(1\to 4)$ ribbons)**:
   - **Cellulose** is an unbranched homopolymer of D-glucose in $\beta(1\to 4)$ linkage. Because the C1-O-C4 linkage puts each equatorial C1-O bond *trans* to the C4-O bond across the ring, every successive glucopyranose residue is flipped $180^\circ$ relative to its neighbor. The chain adopts a flat, rigid ribbon stabilized by intrachain $\text{O3-H}\cdots\text{O5}'$ hydrogen bonds and packs laterally via extensive interchain hydrogen bonds into crystalline, water-insoluble microfibrils.
   - **Chitin** replaces the C2-OH of cellulose with an *N*-acetylamino group ($\beta(1\to 4)$-linked *N*-acetyl-D-glucosamine, GlcNAc), preserving the $180^\circ$-alternating extended sheet geometry while adding amide hydrogen bonding.

2. **Storage polymers ($\alpha(1\to 4)$ helices and $\alpha(1\to 6)$ branches)**:
   - **Amylose** ($\alpha(1\to 4)$ D-glucose), **amylopectin** ($\alpha(1\to 4)$ with occasional $\alpha(1\to 6)$ branches roughly every $24$–$30$ residues), and **glycogen** ($\alpha(1\to 4)$ with frequent $\alpha(1\to 6)$ branches roughly every $8$–$12$ residues) adopt a natural helical curvature because the axial $\alpha(1\to 4)$ linkage introduces a consistent bend at every bond rather than a $180^\circ$ flip. This open, hydrated geometry exposes hydroxyls to solvent and enzymes.
   - **Branching and non-reducing ends**: An unbranched linear chain of $N$ residues has exactly **1 reducing end** and **1 non-reducing end**. Each $\alpha(1\to 6)$ branch attaches a new chain's reducing end onto a C6 hydroxyl inside the polymer, creating **1 new non-reducing end** without adding a free reducing end. Therefore, a polymer with $B$ branch points and $1$ reducing end has exactly **$B + 1$ non-reducing ends**. Because glycogen phosphorylase ([Lesson 17](17-glycogen-storage-and-mobilization.md)) cleaves only from non-reducing ends, high branch density multiplies the number of parallel enzymatic attack sites by more than a hundredfold.

3. **Glycosaminoglycans (GAGs) and proteoglycans**:
   - Extracellular matrix glycosaminoglycans (such as hyaluronate, chondroitin sulfate, keratan sulfate, and heparan sulfate) are linear polymers of repeating **disaccharide units** typically pairing an amino sugar (GlcNAc or GalNAc) with a uronic acid (glucuronate or iduronate) or galactose, often bearing **sulfate esters** ($\text{-OSO}_3^-$ or $\text{-NHSO}_3^-$).
   - At physiological pH $7.4$, every carboxylate ($\text{p}K_a \approx 3$–$4$) and sulfate group ($\text{p}K_a < 2$) is fully deprotonated, creating a high **fixed negative charge density**: a chain of $m$ repeating disaccharides each carrying $z_{\text{di}}$ anionic groups bears total magnitude $m \cdot z_{\text{di}}$ elementary negative charges, attracting counter-ions and osmotic water that give proteoglycan matrices compressive resilience.

## Worked example

**Problem.** (a) In a synthetic mutarotation experiment at $25\text{ }^\circ\text{C}$ ($RT = 2.479\text{ kJ/mol}$), pure $\alpha$-D-glucopyranose has specific rotation $+112.2^\circ$, pure $\beta$-D-glucopyranose has $+18.7^\circ$, and the equilibrated solution reads $+52.7^\circ$. Calculate the equilibrium fractions $f_\alpha$ and $f_\beta$, $K_{\text{eq}} = [\beta]/[\alpha]$, and $\Delta G^\circ$ for $\alpha \to \beta$. (b) A synthetic glycogen-like particle contains $1{,}200$ glucosyl residues with $1$ reducing end and $1$ branch point per $12$ residues ($100$ branches). How many non-reducing ends does it expose? (c) A synthetic chondroitin-sulfate-like chain has $30$ repeating disaccharides, each bearing $1$ carboxylate and $1$ sulfate ester at pH $7.4$. What is its total fixed negative charge magnitude?

**Step 1: mutarotation fractions.**
\[
f_\alpha = \frac{52.7 - 18.7}{112.2 - 18.7} = \frac{34.0}{93.5} = 0.3636 \approx 36.4\%, \qquad f_\beta = 1 - 0.3636 = 0.6364 \approx 63.6\%.
\]

**Step 2: equilibrium constant and free energy.**
\[
K_{\text{eq}} = \frac{f_\beta}{f_\alpha} = \frac{0.6364}{0.3636} = 1.750, \qquad \Delta G^\circ_{\alpha\to\beta} = -2.479 \ln(1.750) = -1.387\text{ kJ/mol}.
\]
The negative $\Delta G^\circ$ reflects the greater thermodynamic stability of the all-equatorial $\beta$ chair in water.

**Step 3: glycogen non-reducing ends.** With $B = 100$ branch points and $1$ reducing end, the number of non-reducing ends is $B + 1 = 100 + 1 = 101$ (compared with $1$ for an unbranched $1{,}200$-residue amylose chain).

**Step 4: GAG fixed negative charge.** Each disaccharide carries $z_{\text{di}} = 1 + 1 = 2$ negative charges, so $30$ disaccharides carry $30 \times 2 = 60$ elementary negative charges.

## Common mistakes and checks

- Confusing **D/L configuration** (set by the highest-numbered chiral carbon) with optical rotation sign ($+$/$-$); D-fructose rotates polarized light to the left ($-$).
- Counting the carbonyl carbon or terminal $-\text{CH}_2\text{OH}$ as chiral centers when computing $2^{n_{\text{chiral}}}$ in open-chain aldoses or ketoses (an open-chain aldohexose has $4$ chiral carbons, not $5$ or $6$; an open-chain 2-ketohexose has $3$).
- Calling sucrose a reducing sugar because both glucose and fructose are reducing monosaccharides alone; forming the $\alpha(1\leftrightarrow 2\beta)$ bond locks *both* anomeric carbons.
- Confusing reducing ends with non-reducing ends in branched glycogen: branching multiplies non-reducing ends ($B + 1$), while leaving only **1** reducing end.
- Assigning $\beta(1\to 4)$ cellulose-like chains a helical structure; the $180^\circ$ alternating flip produces extended flat ribbons, whereas $\alpha(1\to 4)$ linkages curve into helices.

A check: every glycosidic branch adds one non-reducing end and zero reducing ends, and every equatorial hydroxyl on $\beta$-D-glucopyranose helps stabilize it over $\alpha$-D-glucopyranose in water.

## Limits of this lesson

All specific rotations, equilibrium fractions, branch counts, and GAG chain lengths are synthetic or rounded textbook-level values. Real monosaccharide solutions contain small furanose and trace open-chain populations alongside pyranoses, and real proteoglycans display heterogeneous sulfation patterns and counter-ion condensation omitted from ideal charge counts. Nothing here describes a drug, a dose or a treatment, and no laboratory protocol or medical advice is provided. Original instruction has substantial AI assistance and uses link-only scope comparators and references without copied source text. The course remains partial, unreviewed and formative-only.
