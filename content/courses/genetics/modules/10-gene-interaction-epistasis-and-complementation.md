# Gene interaction: epistasis, complementation and modified dihybrid ratios

Mendel's dihybrid crosses gave $9:3:3:1$ because each of two genes controlled its own visible trait. Many traits are built by several genes acting in one pathway, and then the familiar ratio changes shape: two genes can produce $9:7$, $9:3:4$ or $15:1$. Those altered ratios are not failures of Mendel's laws; they are evidence about how gene products work together. This lesson shows how to predict them, how to test which one a cross fits, and how geneticists use gene interactions to order genes in a pathway, including a classic case from the genetics of lifespan.

## Learning objectives

By the end of this lesson, you should be able to:

1. Predict phenotype ratios for two independently assorting genes, including the modified ratios produced by epistasis (9:3:4, 9:7, 12:3:1 and 15:1).
2. Test an observed ratio against competing genetic hypotheses with a chi-square goodness-of-fit test.
3. Use complementation tests and epistasis analysis to decide whether mutations affect the same gene and to order genes in a pathway.

## From $9:3:3:1$ to modified ratios

In a cross between two double heterozygotes ($AaBb \times AaBb$) with independent assortment and complete dominance at each locus, the marginal phenotypic distributions $\left(\frac{3}{4}\,A\_,\; \frac{1}{4}\,aa\right)$ and $\left(\frac{3}{4}\,B\_,\; \frac{1}{4}\,bb\right)$ multiply independently:

$$
\left(\frac{3}{4} A\_ + \frac{1}{4} aa\right)\!\left(\frac{3}{4} B\_ + \frac{1}{4} bb\right)
= \frac{9}{16} A\_B\_ + \frac{3}{16} A\_bb + \frac{3}{16} aaB\_ + \frac{1}{16} aabb.
$$

When each gene controls a separate trait, those four fractions yield the $9:3:3:1$ phenotype ratio. When both genes act in a shared pathway, two or more of the four genotype classes map to the same phenotype and their probabilities add:

| Interaction | Example logic | Ratio |
|---|---|---|
| Complementary genes | Both enzymes of a two-step pigment pathway are needed; losing either gives white | $9 : 7$ |
| Recessive epistasis | Gene $B$ sets pigment type, but the recessive genotype $ee$ at gene $E$ prevents any pigment from being deposited | $9 : 3 : 4$ |
| Dominant epistasis | A dominant allele of one gene blocks the colour set by the other | $12 : 3 : 1$ |
| Duplicate genes | Either gene alone is enough for the trait | $15 : 1$ |

For example, complementary gene action collapses $\frac{3}{16} + \frac{3}{16} + \frac{1}{16} = \frac{7}{16}$ into the single mutant phenotype ($9:7$), whereas recessive epistasis collapses $\frac{3}{16} + \frac{1}{16} = \frac{4}{16}$ ($9:3:4$) and duplicate genes collapse $\frac{9}{16} + \frac{3}{16} + \frac{3}{16} = \frac{15}{16}$ ($15:1$).

A gene whose genotype masks the effect of another is **epistatic** to it; the masked gene is **hypostatic**. In transmission genetics this term describes a pattern of phenotypes in crosses. It is related to, but distinct from, statistical epistasis in quantitative genetics, where it denotes a non-additive interaction term in a regression model.

## Testing which ratio fits

Given observed phenotype counts $O_1, \dots, O_k$ summing to $N = \sum_{i=1}^k O_i$ and hypothesized class probabilities $\pi_1, \dots, \pi_k$ (expected counts $E_i = N\pi_i$), Pearson's goodness-of-fit statistic is:

$$
\chi^2 = \sum_{i=1}^{k} \frac{(O_i - E_i)^2}{E_i}, \qquad \mathrm{df} = k - 1 - m,
$$

where $m$ is the number of parameters estimated from the data ($m = 0$ for fixed Mendelian ratios).

**Synthetic data:** two true-breeding white-flowered lines are crossed, the $F_1$ is purple, and the $F_1$ is self-fertilized. The $F_2$ has $N = 160$ plants: $O_1 = 96$ purple and $O_2 = 64$ white ($k = 2$, $\mathrm{df} = 1$).

A one-gene hypothesis predicts $3:1$ ($\pi_1 = \frac{3}{4}$, $\pi_2 = \frac{1}{4}$), so $E_1 = 120$ purple and $E_2 = 40$ white:

$$
\chi^2_{3:1} = \frac{(96 - 120)^2}{120} + \frac{(64 - 40)^2}{40} = \frac{576}{120} + \frac{576}{40} = 4.8 + 14.4 = 19.2.
$$

With $\mathrm{df} = 1$, the $5\%$ critical value is $\chi^2_{0.05,\,1} = 3.84$, so $3:1$ is strongly rejected ($19.2 \gg 3.84$).

The complementary-gene hypothesis predicts $9:7$ ($\pi_1 = \frac{9}{16}$, $\pi_2 = \frac{7}{16}$), so $E_1 = 90$ purple and $E_2 = 70$ white:

$$
\chi^2_{9:7} = \frac{(96 - 90)^2}{90} + \frac{(64 - 70)^2}{70} = \frac{36}{90} + \frac{36}{70} = 0.400 + 0.514 = 0.914.
$$

Since $0.914 < 3.84$, the data fit two genes acting in one pathway. Fitting a hypothesis is not proof of it; it means this hypothesis is not contradicted, while the one-gene model is.

Chi-square tests must use **counts**, not percentages, because the statistic scales linearly with total sample size $N$: scaling all $O_i$ and $E_i$ by a factor $c$ multiplies $\chi^2$ by $c$. With $k = 3$ phenotype classes and no estimated parameters, $\mathrm{df} = 2$ and the $5\%$ critical value is $\chi^2_{0.05,\,2} = 5.99$.

## Complementation: same gene or different genes?

When two independently isolated recessive mutants share a phenotype, a **complementation test** asks whether they carry mutations in the same gene. Cross them to form a trans-heterozygote:

$$
\begin{aligned}
\text{Different genes:}\quad & a_1^+ a_1^+ b_1 b_1 \times a_1 a_1 b_1^+ b_1^+ \longrightarrow a_1^+ a_1\, b_1^+ b_1 \quad (\text{wild type: complements}), \\
\text{Same gene:}\quad & a_1 a_1 \times a_2 a_2 \longrightarrow a_1 a_2 \quad (\text{mutant: fails to complement}).
\end{aligned}
$$

If the $F_1$ is wild type, each parent supplied a working copy of the gene the other lacked: the mutations **complement**, so they are in different genes. If the $F_1$ is mutant, neither parent supplied a working copy of the shared gene: the mutations fail to complement and are alleles of one gene. The white-flowered lines above complemented (their $F_1$ was purple), which is consistent with the $9:7$ dihybrid ratio.

## Ordering genes: epistasis analysis

If two mutations with opposite phenotypes affect one switch-like pathway, the double mutant usually resembles the mutant of the gene acting later (downstream), because the downstream step determines the output. Genetic analysis of lifespan in the nematode worm used exactly this logic. Mutations in the gene *daf-2* let adult worms live more than twice as long as wild type, and that extension required the activity of a second gene, *daf-16* (Kenyon and colleagues, 1993). Because the longevity needed *daf-16*, *daf-16* is epistatic to *daf-2* for this trait, which is consistent with *daf-16* acting downstream in the same pathway. Later biochemical work, not part of the cited paper, showed that *daf-2* encodes a receptor in an insulin/IGF-1-like signalling pathway. The genetic result is from one species and says nothing directly about people, and epistasis alone does not show how the gene products interact physically.

## Common mistakes

- Running a $\chi^2$ test on percentages instead of counts.
- Using the wrong degrees of freedom: $\mathrm{df} = k - 1 - m$ (classes minus one, minus any parameters estimated from the data).
- Reading "fits $9:7$" as proof of a mechanism rather than as a hypothesis that survived a test.
- Concluding that two mutations are in the same gene when their $F_1$ is wild type; that is complementation, the opposite conclusion.
- Assuming epistasis analysis reveals direct physical contact between proteins; it orders genetic steps only.

## Worked example

**Problem.** In a synthetic cross of black mice heterozygous at two pigment genes, $N = 192$ $F_2$ pups are $105$ black, $39$ brown and $48$ white. Test the recessive-epistasis hypothesis ($9:3:4$).

**Step 1: expected counts.** With gene $E$ (deposition) and gene $B$ (pigment type), the expected shares $\frac{9}{16}$ black, $\frac{3}{16}$ brown, and $\frac{4}{16}$ white of $192$ are $E_1 = 108$, $E_2 = 36$, and $E_3 = 48$.

**Step 2: statistic.**

$$
\chi^2 = \frac{(105 - 108)^2}{108} + \frac{(39 - 36)^2}{36} + \frac{(48 - 48)^2}{48} = \frac{9}{108} + \frac{9}{36} + 0 = 0.0833 + 0.2500 = 0.333.
$$

**Step 3: decide.** With $\mathrm{df} = 3 - 1 = 2$ degrees of freedom the $5\%$ critical value is $\chi^2_{0.05,\,2} = 5.99$, so $0.333 < 5.99$ and the data are consistent with $9:3:4$. The white class ($\frac{4}{16}$) combines the $\frac{3}{16}$ of pups that are $B\_ee$ with the $\frac{1}{16}$ that are $bbee$: without deposition ($ee$), pigment type cannot show.

## Limits of this lesson

All counts are synthetic. The lesson assumes independent assortment, full penetrance and equal viability of all genotype classes; linkage, lethal classes or incomplete penetrance distort the ratios. The worm example is summarized from a link-only reference that was checked for its record and abstract, not reproduced.
