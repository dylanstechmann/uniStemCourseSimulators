# Segregation, penetrance, and probability

This lesson uses a small, synthetic pedigree to show how Mendelian segregation produces probabilities rather than promises about an individual family. A genotype is an allele combination at a locus; a phenotype is an observed trait. Connecting them requires an inheritance model and a penetrance assumption.

## Learning objectives

By the end of this lesson, you should be able to:

1. Apply segregation rules to a pedigree and update a genotype probability when an unaffected relative provides evidence.
2. Distinguish genotype frequency from phenotype frequency in a population under stated Hardy–Weinberg assumptions.

## Segregation is a probability model

For a single autosomal locus with alleles $A$ and $a$, Mendel's law of segregation models an individual with genotype $Aa$ as transmitting an $A$ gamete with probability $P(A) = \frac{1}{2}$ and an $a$ gamete with probability $P(a) = \frac{1}{2}$. When two $Aa$ parents reproduce independently, the joint probability of an ordered parental gamete pair $(g_1, g_2) \in \{A, a\}^2$ factorizes as $P(g_1, g_2) = P(g_1)\,P(g_2)$. Summing the two indistinguishable heterozygote orderings $(A, a)$ and $(a, A)$ gives the Mendelian offspring genotype distribution:

$$
\begin{aligned}
P(AA \mid Aa \times Aa) &= \frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4}, \\
P(Aa \mid Aa \times Aa) &= P(A, a) + P(a, A) = \frac{1}{2} \cdot \frac{1}{2} + \frac{1}{2} \cdot \frac{1}{2} = \frac{1}{2}, \\
P(aa \mid Aa \times Aa) &= \frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4}.
\end{aligned}
$$

Those fractions describe the probability for each conception under the model, not a deterministic quota in a small family. Across $n$ independent conceptions with per-conception affected probability $p_0 = \frac{1}{4}$, the number $K$ of affected offspring follows a binomial distribution:

$$
P(K = k \mid n, p_0) = \binom{n}{k} p_0^k (1 - p_0)^{n-k}, \qquad k = 0, 1, \dots, n.
$$

For a four-child family ($n = 4$, $p_0 = \frac{1}{4}$), observing exactly one affected child has probability $\binom{4}{1}\!\left(\frac{1}{4}\right)^1\!\left(\frac{3}{4}\right)^3 = \frac{108}{256} \approx 0.422$, while observing zero affected children has probability $\left(\frac{3}{4}\right)^4 = \frac{81}{256} \approx 0.316$. Each conception is modeled as an independent draw; previous outcomes do not change the next child's probability when the parental genotypes and model remain fixed.

For a fully penetrant autosomal recessive trait in this simplified model, only $aa$ individuals express the trait ($P(\text{affected} \mid aa) = 1$, $P(\text{affected} \mid AA) = P(\text{affected} \mid Aa) = 0$). Two known carriers ($Aa \times Aa$) therefore have probability $\frac{1}{4}$ of an affected child at each conception. The remaining $\frac{3}{4}$ are unaffected: $\frac{1}{4}$ are $AA$ and $\frac{1}{2}$ are $Aa$. An unaffected child is not automatically a non-carrier. Among the unaffected genotypes, two of the three equally likely outcomes are $Aa$, so the conditional probability that such a child is a carrier is $\frac{2}{3}$.

The word “known” matters. If the parents are not known carriers, a pedigree may only assign prior probabilities to their genotype pairs $(G_1, G_2)$, and the offspring genotype distribution averages over those possibilities by the law of total probability:

$$
P(G_{\text{child}}) = \sum_{G_1, G_2} P(G_{\text{child}} \mid G_1, G_2)\,P(G_1, G_2).
$$

## Worked example: update through an unaffected sibling

Assume two synthetic parents are both known heterozygous carriers ($Aa \times Aa$), the condition is autosomal recessive, penetrance is complete, and there are no viability differences or other sources of the phenotype. One child is unaffected. Before seeing that child's phenotype, the prior genotype probabilities are $P(AA) = \frac{1}{4}$, $P(Aa) = \frac{1}{2}$, and $P(aa) = \frac{1}{4}$. Under complete penetrance, the likelihoods of being unaffected are $P(\text{unaffected} \mid AA) = 1$, $P(\text{unaffected} \mid Aa) = 1$, and $P(\text{unaffected} \mid aa) = 0$, so $P(\text{unaffected}) = \frac{1}{4}(1) + \frac{1}{2}(1) + \frac{1}{4}(0) = \frac{3}{4}$. By Bayes' theorem, the conditional carrier probability is:

$$
P(Aa \mid \text{unaffected}) = \frac{P(\text{unaffected} \mid Aa)\,P(Aa)}{P(\text{unaffected})} = \frac{1 \cdot (1/2)}{3/4} = \frac{2}{3}.
$$

If that unaffected child later has a child with a partner who is independently known to be $Aa$, an affected $aa$ child occurs only if the unaffected sibling is a carrier ($Aa$) and both parents transmit $a$:

$$
P(\text{affected child}) = P(Aa \mid \text{unaffected}) \cdot P(aa \mid Aa \times Aa) = \frac{2}{3} \times \frac{1}{4} = \frac{1}{6}.
$$

This is a conditional teaching calculation, not an estimate for a real person. A confirmed genotype, a different inheritance model, or additional family evidence would change the calculation.

## Genotype and phenotype frequencies in a population

Pedigree probabilities concern transmission within families. Population frequencies ask a different question. Under Hardy–Weinberg proportions, let $p$ and $q$ be the frequencies of alleles $A$ and $a$ in the gamete pool, with $p + q = 1$. Random union of alleles expands $(p + q)^2 = 1$ into genotype frequencies:

$$
P(AA) = p^2, \qquad P(Aa) = 2pq, \qquad P(aa) = q^2, \qquad p^2 + 2pq + q^2 = 1.
$$

If a phenotype is caused exclusively by $aa$ with complete penetrance, the population trait frequency estimates $q^2$. Solving for the recessive allele frequency gives $q = \sqrt{P(aa)}$, $p = 1 - q$, and the carrier frequency $2pq$.

For example, a synthetic population has a recessive phenotype frequency of $q^2 = 0.04$. Under the assumptions above:

$$
q = \sqrt{0.04} = 0.20, \qquad p = 1 - 0.20 = 0.80, \qquad 2pq = 2(0.80)(0.20) = 0.32.
$$

Thus $4\%$ with the phenotype corresponds to an estimated $32\%$ heterozygous carriers in this model, not $4\%$. The ratio of carriers to affected individuals is $\frac{2pq}{q^2} = \frac{2p}{q} = 8$, which grows even larger as $q$ becomes smaller. The estimate depends on the population model; it is not a way to infer any individual's genotype.

## Reading a pedigree carefully

Start by stating the candidate inheritance pattern and the observations that support it. Record which individuals are affected, unaffected, or unknown; mark obligate genotypes only when the stated model makes them necessary. Then write the candidate genotypes $G_i$ for the person of interest, their prior probabilities $P(G_i)$, and the likelihood $P(\text{data} \mid G_i)$ of the observed phenotypes under each genotype. Normalize the compatible joint probabilities to update the estimate:

$$
P(G_i \mid \text{data}) = \frac{P(\text{data} \mid G_i)\,P(G_i)}{\sum_j P(\text{data} \mid G_j)\,P(G_j)}.
$$

For simple complete-penetrance examples, a Punnett square supplies the required transmission probabilities. More complex pedigrees require propagating probabilities across each parent-to-child transmission.

Dominant and recessive labels describe how alleles relate to phenotype in a specified model; they do not, by themselves, state how common an allele is. Penetrance is the conditional probability $f_G = P(\text{phenotype} \mid G)$ of expressing the phenotype given genotype $G$, while expressivity describes variation in phenotype severity among individuals carrying a relevant genotype. When penetrance is incomplete ($f_{aa} < 1$), an unaffected individual retains nonzero likelihood $P(\text{unaffected} \mid aa) = 1 - f_{aa} > 0$, so “unaffected” no longer rules out $aa$ from the Bayes denominator. Age-dependent onset, phenocopies, genotyping error, and family ascertainment can also alter the likelihoods.

## Common reasoning errors

- Treating the $1/4$ recessive risk as a fixed number of affected children in a four-child family, rather than a per-conception probability governed by the binomial distribution.
- Calling every unaffected child of two carriers a non-carrier; under complete penetrance, the conditional carrier probability is $2/3$.
- Equating the recessive phenotype frequency $q^2$ with the heterozygote frequency $2pq$.
- Using $q = \sqrt{\text{affected frequency}}$ without checking that the phenotype is recessive, penetrance is complete, and Hardy–Weinberg assumptions are suitable.
- Treating an inheritance pattern in a small pedigree as proof of a causal genotype. Several models can fit sparse observations.

## Limits of this lesson

All families and population frequencies here are synthetic. The calculations assume a single autosomal locus, the stated parental genotypes, ordinary segregation, and the specified penetrance model; they omit real-world clinical complexity. Hardy–Weinberg calculations additionally assume a suitable population and random allele pairing. These examples teach probability and do not provide genetic counselling, medical advice, or information about any person's risk. The course is partial, unreviewed, formative-only, and not evidence of semester equivalence.
