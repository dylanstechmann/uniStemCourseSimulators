# Carbohydrate structure, stereochemistry and polysaccharides

The metabolic lessons in weeks 10–13—[glycolysis](10-glycolysis-energy-charge-and-amp-signal.md), [gluconeogenesis](16-gluconeogenesis-bypass-and-reciprocal-control.md), [glycogen storage and mobilization](17-glycogen-storage-and-mobilization.md), and the [pentose phosphate pathway](18-pentose-phosphate-pathway.md)—assume familiarity with monosaccharide stereochemistry, cyclic anomers, glycosidic bonds, and polysaccharide architecture. Previously, this package introduced only glycogen's $\alpha(1\to 4)$ and $\alpha(1\to 6)$ links inside a metabolic regulation lesson. This reading supplies the structural chemistry before glycolysis begins: **monosaccharide classification and D/L stereochemistry**, **hemiacetal cyclization, chair conformations and mutarotation thermodynamics**, **glycosidic bond regio-/stereochemistry and reducing versus non-reducing ends**, and **structural, storage and polyanionic extracellular polysaccharides**. Every specific rotation, equilibrium constant, chain length and charge density below is synthetic or textbook-level.

The [MIT OCW 7.05 General Biochemistry (Spring 2020) readings](https://ocw.mit.edu/courses/7-05-general-biochemistry-spring-2020/pages/readings/) introduce carbohydrate structure in session 12 and carbohydrate metabolism in session 19, and the link-only [OpenStax Biology 2e Section 3.2 Carbohydrates](https://openstax.org/books/biology-2e/pages/3-2-carbohydrates) provides a standard conceptual reference on monosaccharides, disaccharides, and polysaccharides. Both sources are link-only comparators or references in the scope crosswalk; no text, figure or problem is reproduced.

## Learning objectives

By the end of this lesson, you should be able to:

1. Classify monosaccharides by carbonyl group, carbon count, D/L configuration and epimer relationships, and compute alpha/beta-anomer equilibrium fractions and free-energy differences from mutarotation data.
2. Interpret glycosidic-bond stereochemistry and regioselectivity in disaccharides (maltose, lactose, sucrose) and distinguish reducing from non-reducing sugars.
3. Relate polysaccharide linkage geometry and branching frequency (cellulose, chitin, amylose, amylopectin, glycogen) to hydrogen-bonding networks and non-reducing-end density, and compute glycosaminoglycan fixed-charge density.

## Monosaccharides: D/L stereochemistry and epimers

Simple monosaccharides have the empirical formula $(\mathrm{CH_2O})_n$ and are classified by two structural axes:

- **Carbonyl group**: **aldoses** bear a terminal aldehyde at $\mathrm{C1}$ (such as glyceraldehyde, ribose, glucose, mannose, galactose), whereas **ketoses** bear an internal ketone, most commonly at $\mathrm{C2}$ (such as dihydroxyacetone, ribulose, fructose).
- **Carbon count**: trioses ($\mathrm{C}_3$), tetroses ($\mathrm{C}_4$), pentoses ($\mathrm{C}_5$), and hexoses ($\mathrm{C}_6$).

In open-chain Fischer projections, each internal secondary-alcohol carbon ($-\mathrm{CHOH}-$) is a chiral center, giving $2^{n_{\mathrm{chiral}}}$ open-chain stereoisomers split evenly into $\mathrm{D}$ and $\mathrm{L}$ enantiomeric pairs:

$$
\begin{aligned}
\text{Aldose }(\mathrm{C}_n,\; n \ge 3): &\quad n_{\mathrm{chiral}} = n - 2 \implies N_{\mathrm{iso}} = 2^{n-2}, & \text{Aldohexose }(n = 6): &\quad 2^4 = 16 \;(8\;\mathrm{D},\; 8\;\mathrm{L}), \\
\text{2-Ketose }(\mathrm{C}_n,\; n \ge 4): &\quad n_{\mathrm{chiral}} = n - 3 \implies N_{\mathrm{iso}} = 2^{n-3}, & \text{2-Ketohexose }(n = 6): &\quad 2^3 = 8 \;(4\;\mathrm{D},\; 4\;\mathrm{L}).
\end{aligned}
$$

By the Fischer–Rosanoff convention, **$\mathrm{D}$ versus $\mathrm{L}$** is assigned exclusively from the configuration of the **highest-numbered chiral carbon** (the chiral center farthest from the carbonyl: $\mathrm{C5}$ in hexoses, $\mathrm{C4}$ in pentoses) relative to $\mathrm{D}$-glyceraldehyde (in a standard Fischer projection with $\mathrm{C1}$ at the top, the $\mathrm{D}$-sugar's $\mathrm{OH}$ at that reference carbon points right). Crucially, $\mathrm{D}/\mathrm{L}$ denotes absolute stereochemical configuration, **not** the sign of optical rotation ($+$ or $-$): $\mathrm{D}$-glucose is dextrorotatory ($+$), whereas $\mathrm{D}$-fructose is strongly levorotatory ($-$).

Two diastereomers that differ in configuration at **only one** chiral carbon are **epimers**:

- **$\mathrm{D}$-glucose and $\mathrm{D}$-mannose** are **$\mathrm{C2}$ epimers**.
- **$\mathrm{D}$-glucose and $\mathrm{D}$-galactose** are **$\mathrm{C4}$ epimers**.

## Cyclization, chair conformations and mutarotation

In aqueous solution, pentoses and hexoses exist overwhelmingly as five-membered (**furanose**) or six-membered (**pyranose**) rings formed by reversible intramolecular nucleophilic attack of a hydroxyl oxygen on the carbonyl carbon. For $\mathrm{D}$-glucose, attack by the $\mathrm{C5}$ hydroxyl on the $\mathrm{C1}$ aldehyde creates a cyclic **hemiacetal** with a new chiral center at **$\mathrm{C1}$**, the **anomeric carbon** (in $\mathrm{D}$-fructose, $\mathrm{C5\text{-}OH}$ or $\mathrm{C6\text{-}OH}$ attacks the $\mathrm{C2}$ ketone to form a cyclic **hemiketal**).

The two diastereomers formed at the anomeric carbon are **anomers**:

- In the **$\alpha$-anomer**, the anomeric $-\mathrm{OH}$ (at $\mathrm{C1}$ of an aldose) sits *trans* to the exocyclic $\mathrm{C6}$ $-\mathrm{CH_2OH}$ group in a Haworth projection (pointing down in a standard $\mathrm{D}$-pyranose drawing, and **axial** in the low-energy $^4C_1$ chair of $\alpha$-$\mathrm{D}$-glucopyranose).
- In the **$\beta$-anomer**, the anomeric $-\mathrm{OH}$ sits *cis* to the $\mathrm{C6}$ $-\mathrm{CH_2OH}$ group (pointing up in a $\mathrm{D}$-pyranose Haworth drawing, and **equatorial** in the $^4C_1$ chair of $\beta$-$\mathrm{D}$-glucopyranose).

In the $^4C_1$ chair conformation of **$\beta$-$\mathrm{D}$-glucopyranose**, every single non-hydrogen ring substituent—$\mathrm{C1\text{-}OH}$, $\mathrm{C2\text{-}OH}$, $\mathrm{C3\text{-}OH}$, $\mathrm{C4\text{-}OH}$, and $\mathrm{C5\text{-}CH_2OH}$—occupies an **equatorial** position, minimizing $1,3$-diaxial steric clashes. In water, steric preference outweighs the electronic anomeric effect that slightly favors an axial electronegative group, so $\beta$-$\mathrm{D}$-glucopyranose accounts for roughly $64\%$ of glucose at equilibrium and $\alpha$-$\mathrm{D}$-glucopyranose roughly $36\%$ (with $< 1\%$ open-chain aldehyde).

Because ring opening and re-closing via the open-chain form are reversible in water, dissolving pure crystalline $\alpha$-anomer or pure $\beta$-anomer leads to **mutarotation**, a spontaneous drift in specific optical rotation $[\alpha]_D$ to the same equilibrium value $[\alpha]_{\mathrm{eq}}$. Neglecting the trace open-chain species, mass balance ($f_\alpha + f_\beta = 1$) and optical-rotation linearity give the equilibrium fractions and standard anomerization free energy (with $R T = 2.479\;\mathrm{kJ/mol}$ at $25\;^\circ\mathrm{C}$, [Lesson 6](06-free-energy-coupling-and-redox.md)):

$$
\begin{aligned}
[\alpha]_{\mathrm{eq}} &= f_\alpha\,[\alpha]_\alpha + (1 - f_\alpha)\,[\alpha]_\beta \implies f_\alpha = \frac{[\alpha]_{\mathrm{eq}} - [\alpha]_\beta}{[\alpha]_\alpha - [\alpha]_\beta}, \qquad f_\beta = 1 - f_\alpha, \\
K_{\mathrm{eq}} &= \frac{[\beta]}{[\alpha]} = \frac{f_\beta}{f_\alpha}, \qquad \Delta G^\circ_{\alpha \to \beta} = -R T \ln K_{\mathrm{eq}}.
\end{aligned}
$$

## Glycosidic bonds, disaccharides and reducing ends

When an anomeric hemiacetal (or hemiketal) reacts with an alcohol—such as a hydroxyl group on a second monosaccharide—with loss of water, it forms an **acetal** (or **ketal**) called a **glycosidic bond**. Locking the anomeric carbon into an acetal prevents spontaneous ring opening to a free aldehyde or ketone, freezing that residue in its $\alpha$ or $\beta$ configuration:

$$
\begin{aligned}
\text{Maltose (reducing):} &\quad \alpha\text{-D-Glcp}\text{-}(1 \to 4)\text{-D-Glcp} \qquad (\text{free C1 hemiacetal on second Glc}), \\
\text{Lactose (reducing):} &\quad \beta\text{-D-Galp}\text{-}(1 \to 4)\text{-D-Glcp} \qquad (\text{free C1 hemiacetal on Glc}), \\
\text{Sucrose (non-reducing):} &\quad \alpha\text{-D-Glcp}\text{-}(1 \leftrightarrow 2\beta)\text{-D-Fruf} \qquad (\text{both C1 and C2 locked}).
\end{aligned}
$$

- **Maltose**: Only the first glucose uses its anomeric $\mathrm{C1}$ in the glycosidic bond; the second retains a free $\mathrm{C1}$ hemiacetal, so maltose undergoes mutarotation and is a **reducing sugar** (its open-chain aldehyde can reduce $\mathrm{Cu}^{2+}$ or $\mathrm{Ag}^+$ under alkaline test conditions).
- **Lactose**: Because the galactose anomeric carbon ($\mathrm{C1}$, locked $\beta$) connects to $\mathrm{C4}$ of glucose, the glucose unit retains a free hemiacetal at $\mathrm{C1}$, making lactose a **reducing sugar**.
- **Sucrose**: Both anomeric carbons ($\mathrm{C1}$ of glucose in the $\alpha$ configuration and $\mathrm{C2}$ of fructose in the $\beta$ configuration) are joined head-to-head in an acetal–ketal bond. Neither ring can open spontaneously, so sucrose cannot mutarotate and is a **non-reducing sugar**.

## Polysaccharides: linkage geometry, branching and fixed charge

Polysaccharide physical properties depend directly on whether their glycosidic linkages are $\alpha$ or $\beta$ and how often they branch:

1. **Structural polymers ($\beta(1\to 4)$ ribbons)**:
   - **Cellulose** is an unbranched homopolymer of $\mathrm{D}$-glucose in $\beta(1\to 4)$ linkage. Because the $\mathrm{C1\text{-}O\text{-}C4}$ linkage puts each equatorial $\mathrm{C1\text{-}O}$ bond *trans* to the $\mathrm{C4\text{-}O}$ bond across the ring, every successive glucopyranose residue is flipped $180^\circ$ relative to its neighbor. The chain adopts a flat, rigid ribbon stabilized by intrachain $\mathrm{O3\text{-}H}\cdots\mathrm{O5}'$ hydrogen bonds and packs laterally via extensive interchain hydrogen bonds into crystalline, water-insoluble microfibrils.
   - **Chitin** replaces the $\mathrm{C2\text{-}OH}$ of cellulose with an *N*-acetylamino group ($\beta(1\to 4)$-linked *N*-acetyl-$\mathrm{D}$-glucosamine, $\mathrm{GlcNAc}$), preserving the $180^\circ$-alternating extended sheet geometry while adding amide hydrogen bonding.

2. **Storage polymers ($\alpha(1\to 4)$ helices and $\alpha(1\to 6)$ branches)**:
   - **Amylose** ($\alpha(1\to 4)$ $\mathrm{D}$-glucose), **amylopectin** ($\alpha(1\to 4)$ with occasional $\alpha(1\to 6)$ branches roughly every $24\text{--}30$ residues), and **glycogen** ($\alpha(1\to 4)$ with frequent $\alpha(1\to 6)$ branches roughly every $8\text{--}12$ residues) adopt a natural helical curvature because the axial $\alpha(1\to 4)$ linkage introduces a consistent bend at every bond rather than a $180^\circ$ flip. This open, hydrated geometry exposes hydroxyls to solvent and enzymes.
   - **Branching and non-reducing ends**: An unbranched linear chain of $N$ residues has exactly $1$ reducing end and $1$ non-reducing end. Each $\alpha(1\to 6)$ branch attaches a new chain's reducing end onto a $\mathrm{C6}$ hydroxyl inside the polymer, creating $1$ new non-reducing end without adding a free reducing end. Because glycogen phosphorylase ([Lesson 17](17-glycogen-storage-and-mobilization.md)) cleaves only from non-reducing ends, high branch density multiplies parallel enzymatic attack sites by more than a hundredfold.

3. **Glycosaminoglycans ($\mathrm{GAGs}$) and proteoglycans**:
   - Extracellular matrix glycosaminoglycans (such as hyaluronate, chondroitin sulfate, keratan sulfate, and heparan sulfate) are linear polymers of repeating **disaccharide units** typically pairing an amino sugar ($\mathrm{GlcNAc}$ or $\mathrm{GalNAc}$) with a uronic acid (glucuronate or iduronate) or galactose, often bearing **sulfate esters** ($-\mathrm{OSO}_3^-$ or $-\mathrm{NHSO}_3^-$).
   - At physiological $\mathrm{pH}\;7.4$, every carboxylate ($\mathrm{p}K_a \approx 3\text{--}4$) and sulfate group ($\mathrm{p}K_a < 2$) is fully deprotonated, creating a high **fixed negative charge density** that attracts counter-ions and osmotic water, giving proteoglycan matrices compressive resilience.

Summarizing the polymer-topology and fixed-charge counting laws:

$$
\begin{aligned}
\text{Branched glycogen }(B\text{ branch points, } 1\text{ reducing end}): &\quad N_{\mathrm{red}} = 1, \qquad N_{\mathrm{nonred}} = B + 1, \\
\text{GAG chain }(m\text{ disaccharides, } z_{\mathrm{di}}\text{ anions/disaccharide}): &\quad |Q_{\mathrm{GAG}}| = m \cdot z_{\mathrm{di}}.
\end{aligned}
$$

## Worked example

**Problem.** (a) In a synthetic mutarotation experiment at $25\;^\circ\mathrm{C}$ ($R T = 2.479\;\mathrm{kJ/mol}$), pure $\alpha$-$\mathrm{D}$-glucopyranose has specific rotation $+112.2^\circ$, pure $\beta$-$\mathrm{D}$-glucopyranose has $+18.7^\circ$, and the equilibrated solution reads $+52.7^\circ$. Calculate the equilibrium fractions $f_\alpha$ and $f_\beta$, $K_{\mathrm{eq}} = [\beta]/[\alpha]$, and $\Delta G^\circ$ for $\alpha \to \beta$. (b) A synthetic glycogen-like particle contains $1{,}200$ glucosyl residues with $1$ reducing end and $1$ branch point per $12$ residues ($100$ branches). How many non-reducing ends does it expose? (c) A synthetic chondroitin-sulfate-like chain has $30$ repeating disaccharides, each bearing $1$ carboxylate and $1$ sulfate ester at $\mathrm{pH}\;7.4$. What is its total fixed negative charge magnitude?

**Step 1 & 2: mutarotation equilibrium fractions, $K_{\mathrm{eq}}$, and $\Delta G^\circ_{\alpha \to \beta}$.**

$$
\begin{aligned}
f_\alpha &= \frac{52.7 - 18.7}{112.2 - 18.7} = \frac{34.0}{93.5} = 0.3636 \;(36.4\%), \qquad f_\beta = 1 - 0.3636 = 0.6364 \;(63.6\%), \\
K_{\mathrm{eq}} &= \frac{f_\beta}{f_\alpha} = \frac{0.6364}{0.3636} = 1.750, \\
\Delta G^\circ_{\alpha \to \beta} &= -2.479 \ln(1.750) = -1.387\;\mathrm{kJ/mol}.
\end{aligned}
$$

The negative $\Delta G^\circ$ ($-1.387\;\mathrm{kJ/mol}$) reflects the greater thermodynamic stability of the all-equatorial $\beta$ chair in water.

**Step 3 & 4: glycogen non-reducing ends and GAG fixed negative charge.**

$$
\begin{aligned}
\text{Glycogen }(N = 1{,}200,\; B = 1{,}200/12 = 100): &\quad N_{\mathrm{nonred}} = B + 1 = 100 + 1 = 101 \quad (\text{vs. } 1\text{ for unbranched amylose}), \\
\text{GAG }(m = 30,\; z_{\mathrm{di}} = 1_{\mathrm{COO}^-} + 1_{\mathrm{OSO}_3^-} = 2): &\quad |Q_{\mathrm{GAG}}| = 30 \times 2 = 60\;\text{elementary negative charges}.
\end{aligned}
$$

## Common mistakes and checks

- Confusing **$\mathrm{D}/\mathrm{L}$ configuration** (set by the highest-numbered chiral carbon) with optical rotation sign ($+$/$-$); $\mathrm{D}$-fructose rotates polarized light to the left ($-$).
- Counting the carbonyl carbon or terminal $-\mathrm{CH_2OH}$ as chiral centers when computing $2^{n_{\mathrm{chiral}}}$ in open-chain aldoses or ketoses (an open-chain aldohexose has $4$ chiral carbons, not $5$ or $6$; an open-chain $2$-ketohexose has $3$).
- Calling sucrose a reducing sugar because both glucose and fructose are reducing monosaccharides alone; forming the $\alpha(1\leftrightarrow 2\beta)$ bond locks *both* anomeric carbons.
- Confusing reducing ends with non-reducing ends in branched glycogen: branching multiplies non-reducing ends ($B + 1$), while leaving only **$1$** reducing end.
- Assigning $\beta(1\to 4)$ cellulose-like chains a helical structure; the $180^\circ$ alternating flip produces extended flat ribbons, whereas $\alpha(1\to 4)$ linkages curve into helices.

A check: every glycosidic branch adds one non-reducing end and zero reducing ends, and every equatorial hydroxyl on $\beta$-$\mathrm{D}$-glucopyranose helps stabilize it over $\alpha$-$\mathrm{D}$-glucopyranose in water.

## Limits of this lesson

All specific rotations, equilibrium fractions, branch counts, and $\mathrm{GAG}$ chain lengths are synthetic or rounded textbook-level values. Real monosaccharide solutions contain small furanose and trace open-chain populations alongside pyranoses, and real proteoglycans display heterogeneous sulfation patterns and counter-ion condensation omitted from ideal charge counts. Nothing here describes a drug, a dose or a treatment, and no laboratory protocol or medical advice is provided. Original instruction has substantial AI assistance and uses link-only scope comparators and references without copied source text. The course remains partial, unreviewed and formative-only.
