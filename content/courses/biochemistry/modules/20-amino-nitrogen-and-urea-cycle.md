# Amino-acid nitrogen and the urea cycle

Amino-acid catabolism separates nitrogen handling from carbon-skeleton use. Transamination moves amino groups among amino acids and $\alpha$-keto acids, often collecting nitrogen on glutamate. Oxidative deamination can release ammonium, while aspartate carries a second nitrogen into the hepatic urea cycle. The cycle converts these two nitrogen atoms and a bicarbonate-derived carbon into urea, regenerating ornithine for another turn. This lesson focuses on the atom and energy ledgers, not clinical diagnosis or dietary advice.

## Learning objectives

By the end of this lesson, you should be able to:

1. Trace the two nitrogen atoms and the carbon atom of urea to their immediate donors, and calculate $\mathrm{ATP}$ molecules and high-energy phosphate equivalents consumed.
2. Relate transamination, glutamate, aspartate, urea-cycle compartmentation, $\text{CPS1}$ regulation and fumarate return to central metabolism.
3. Convert a stated nitrogen-disposal load into a stoichiometric urea amount and the associated $\mathrm{ATP}$-equivalent demand under an explicit closed-balance assumption.

## Collect amino nitrogen and deliver it safely

Many aminotransferases transfer an amino group to $\alpha$-ketoglutarate ($\alpha\text{-KG}$), producing glutamate and the corresponding $\alpha$-keto acid. Glutamate can release $\mathrm{NH}_4^+$ through oxidative deamination (glutamate dehydrogenase), or transfer nitrogen to oxaloacetate ($\mathrm{OAA}$) to form aspartate:

$$
\begin{aligned}
\text{Transamination:} &\quad \text{Amino acid} + \alpha\text{-KG} \rightleftharpoons \alpha\text{-Keto acid} + \mathrm{Glutamate}, \\
\text{Deamination (GDH):} &\quad \mathrm{Glutamate} + \mathrm{NAD(P)}^+ + \mathrm{H_2O} \rightleftharpoons \alpha\text{-KG} + \mathrm{NH}_4^+ + \mathrm{NAD(P)H} + \mathrm{H}^+, \\
\text{Aspartate formation (AST):} &\quad \mathrm{Glutamate} + \mathrm{OAA} \rightleftharpoons \alpha\text{-KG} + \mathrm{Aspartate}.
\end{aligned}
$$

In a hepatic bookkeeping model, ammonium supplies one urea nitrogen and aspartate supplies the other. The carbon skeleton of the original amino acid follows a separate route into intermediates such as pyruvate, acetyl-$\mathrm{CoA}$ or citric-acid-cycle compounds.

## Follow the atoms through mitochondrial and cytosolic reactions

The cycle spans two compartments—two reactions in the mitochondrial matrix and three in the cytosol:

$$
\begin{aligned}
\text{1. CPS1 (mito, }+N\text{-acetylglutamate):} &\quad \mathrm{NH}_4^+ + \mathrm{HCO}_3^- + 2\,\mathrm{ATP} \longrightarrow \text{Carbamoyl-P} + 2\,\mathrm{ADP} + \mathrm{P_i}, \\
\text{2. OTC (mito):} &\quad \text{Carbamoyl-P} + \mathrm{Ornithine} \longrightarrow \mathrm{Citrulline} + \mathrm{P_i}, \\
\text{3. ASS (cytosol):} &\quad \mathrm{Citrulline} + \mathrm{Aspartate} + \mathrm{ATP} \longrightarrow \mathrm{Argininosuccinate} + \mathrm{AMP} + \mathrm{PP_i}, \\
\text{4. ASL (cytosol):} &\quad \mathrm{Argininosuccinate} \longrightarrow \mathrm{Arginine} + \mathrm{Fumarate}, \\
\text{5. Arginase (cytosol):} &\quad \mathrm{Arginine} + \mathrm{H_2O} \longrightarrow \mathrm{Urea} + \mathrm{Ornithine}.
\end{aligned}
$$

Carbamoyl-phosphate synthetase I ($\text{CPS1}$) requires $N$-acetylglutamate as an essential allosteric activator. Citrulline is exported to the cytosol and ornithine returns to the matrix to sustain the cycle.

Summing the five reactions gives the net atom and energy ledger per urea molecule ($\mathrm{CO(NH_2)_2}$):

$$
\begin{aligned}
\mathrm{NH}_4^+ + \mathrm{HCO}_3^- + \mathrm{Aspartate} + 3\,\mathrm{ATP} + \mathrm{H_2O} &\longrightarrow \mathrm{Urea} + \mathrm{Fumarate} + 2\,\mathrm{ADP} + 2\,\mathrm{P_i} + \mathrm{AMP} + \mathrm{PP_i}, \\
\text{ATP molecules consumed} &= 2_{\mathrm{CPS1}} + 1_{\mathrm{ASS}} = 3\;\mathrm{ATP}, \\
\text{High-energy }\sim\mathrm{P}\text{ equivalents} &= 2(1)_{\mathrm{ATP\to ADP}} + 1(2)_{\mathrm{ATP\to AMP + PP_i}} = 4\;\sim\mathrm{P}.
\end{aligned}
$$

The urea carbon comes from bicarbonate. Its two nitrogens come from ammonium (through carbamoyl phosphate) and aspartate. Per urea, the cycle uses **3 ATP molecules but 4 high-energy phosphate equivalents**: two $\mathrm{ATP}$ are hydrolyzed to $\mathrm{ADP}$ at $\text{CPS1}$, and one $\mathrm{ATP}$ is cleaved to $\mathrm{AMP}$ at argininosuccinate synthesis. Counting only the number of $\mathrm{ATP}$ molecules hides the two-bond cost of the $\mathrm{ATP}$-to-$\mathrm{AMP}$ reaction.

## Connect nitrogen disposal to the citric acid cycle

Fumarate produced by argininosuccinate lyase ($\mathrm{ASL}$) connects back to aspartate via the aspartate–argininosuccinate shunt:

$$
\mathrm{Fumarate} \xrightarrow{+\mathrm{H_2O}} \mathrm{Malate} \xrightarrow{+\mathrm{NAD}^+,\;-\mathrm{NADH}} \mathrm{OAA} \xrightarrow{+\mathrm{Glu},\;-\alpha\text{-KG}} \mathrm{Aspartate}.
$$

This shunt links the urea cycle with central carbon metabolism, but it does not mean that the urea cycle is simply a branch of the citric acid cycle. The carbon and nitrogen balances should be followed separately.

## Worked example

**Problem.** A synthetic liver-cell model has $5\;\mathrm{mol}$ of nitrogen atoms available for urea formation. Assuming complete disposal through this cycle, with the two nitrogen donors paired as described here, how many $\mathrm{mol}$ urea, $\mathrm{ATP}$ molecules and high-energy phosphate equivalents are required?

**Step 1 & 2: pair nitrogen atoms ($2\;\mathrm{N}$ per urea) and scale the energy ledger.**

$$
\begin{aligned}
n_{\mathrm{urea}} &= \frac{5\;\mathrm{mol\ N}}{2\;\mathrm{mol\ N / mol\ urea}} = 2.5\;\mathrm{mol\ urea}, \\
n_{\mathrm{ATP\ molecules}} &= 2.5\;\mathrm{mol\ urea} \times \frac{3\;\mathrm{mol\ ATP}}{1\;\mathrm{mol\ urea}} = 7.5\;\mathrm{mol\ ATP\ molecules}, \\
n_{\sim\mathrm{P}} &= 2.5\;\mathrm{mol\ urea} \times \frac{4\;\mathrm{mol}\;\sim\mathrm{P}}{1\;\mathrm{mol\ urea}} = 10\;\mathrm{mol\ high\text{-}energy\ phosphate\ equivalents}.
\end{aligned}
$$

The example ignores transport, nitrogen recovery in other products and changes in intermediate pools. Its purpose is to distinguish moles of $\mathrm{ATP}$ from the number of high-energy phosphate bonds spent. It gives a stoichiometric demand under the stated closed-balance assumption, not a pathway rate or a prediction of the cell's net $\mathrm{ATP}$ pool change; actual output can be limited by substrate delivery, enzyme activity and other nitrogen fates.

## Common mistakes

- Assigning both urea nitrogens to free ammonia; one comes from aspartate.
- Assigning the urea carbon to an amino acid instead of bicarbonate.
- Saying the cycle consumes four $\mathrm{ATP}$ molecules; it consumes three $\mathrm{ATP}$ molecules equal to four high-energy phosphate equivalents.
- Treating a nitrogen load as an observed urea-production rate rather than a closed stoichiometric input.
- Putting all five reactions in one compartment; $\text{CPS1}$ and ornithine transcarbamylase are mitochondrial, while the later reactions are cytosolic.
- Omitting fumarate release or treating fumarate as a nitrogen donor.
- Treating amino-acid nitrogen transfer as if the carbon skeleton must enter the same pathway.

## Practice and references

The accompanying questions are open formative checks with unlimited retries; responses are not collected or graded. See the link-only [KEGG arginine and proline metabolism map](https://www.kegg.jp/entry/map00330), [Reactome human urea cycle](https://reactome.org/content/detail/R-HSA-70635), and the [NCBI Bookshelf urea-cycle overview](https://www.ncbi.nlm.nih.gov/books/NBK513323/). No pathway image, source text or figure is reproduced here.
