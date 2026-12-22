# Sex-linked inheritance, pedigrees and Bayesian carrier risk

Genes on the X chromosome are inherited differently in males and females, and that difference leaves recognizable patterns in family trees. Those patterns let geneticists estimate the chance that a relative carries a variant before any test is done, and conditional probability lets the estimate improve as more of the family is observed. This lesson covers X-linked inheritance, reads pedigrees for it, and then uses Bayes' rule to update a carrier probability, which is the reasoning behind risk estimates in genetic counselling. All families and numbers here are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Recognize X-linked recessive and dominant inheritance in pedigrees and compute transmission probabilities to sons and daughters.
2. Update a carrier probability with Bayes' rule using the evidence of unaffected sons.
3. Evaluate how incomplete penetrance, new mutations and X-inactivation complicate pedigree inference.

## X-linked transmission

In mammals, females carry two X chromosomes ($XX$) and males carry one X and one Y ($XY$). A male passes his X to every daughter and his Y to every son, so **X-linked traits are never transmitted from father to son** (for genes outside the small pseudoautosomal regions shared by X and Y). A female passes one of her two X chromosomes, chosen at random with probability $\frac{1}{2}$ each, to every child.

For an **X-linked recessive** allele $X^a$ (with normal allele $X^A$), a hemizygous male $X^a Y$ is affected because he has no second X to compensate, whereas a heterozygous female $X^A X^a$ is usually an unaffected carrier. For a carrier mother ($X^A X^a$) and an unaffected father ($X^A Y$), the sex-conditional transmission probabilities for each pregnancy are:

$$
\begin{aligned}
P(\text{son is } X^a Y \mid X^A X^a \times X^A Y) &= \frac{1}{2}, \qquad P(\text{son is } X^A Y \mid X^A X^a \times X^A Y) = \frac{1}{2}, \\
P(\text{daughter is } X^A X^a \mid X^A X^a \times X^A Y) &= \frac{1}{2}, \qquad P(\text{daughter is } X^A X^A \mid X^A X^a \times X^A Y) = \frac{1}{2}.
\end{aligned}
$$

An affected father ($X^a Y$) and a non-carrier mother ($X^A X^A$) have no affected children, but every daughter receives $X^a$ and is an obligate carrier ($P(X^A X^a) = 1$). Typical X-linked recessive pedigrees show affected males in several generations, connected through unaffected females, with no male-to-male transmission.

For an **X-linked dominant** allele, an affected father passes the trait to all daughters and no sons, and an affected heterozygous mother passes it to half of her children of either sex. Y-linked traits pass from father to all sons. Mitochondrial DNA is transmitted through mothers.

## Prior probability from the pedigree

**Synthetic family:** a woman's brother has an X-linked recessive condition with complete penetrance, and their mother is known to be a carrier ($X^A X^a$). Before considering anything about her own children, the woman inherited either her mother's normal $X^A$ or the variant $X^a$, each with probability $\frac{1}{2}$. Letting $C$ denote the event that she is a carrier ($X^A X^a$) and $\bar{C}$ that she is not ($X^A X^A$), her **prior** probabilities are $P(C) = \frac{1}{2}$ and $P(\bar{C}) = \frac{1}{2}$.

## Updating with Bayes' rule

She has $k = 3$ sons, all unaffected (event $U_k$). Under complete penetrance, each son of a carrier independently has probability $\frac{1}{2}$ of inheriting $X^A$ and being unaffected, whereas every son of a non-carrier is unaffected with probability $1$:

$$
P(U_k \mid C) = \left(\frac{1}{2}\right)^k, \qquad P(U_k \mid \bar{C}) = 1.
$$

For $k = 3$, $P(U_3 \mid C) = \left(\frac{1}{2}\right)^3 = \frac{1}{8}$. Bayes' rule weights each hypothesis by $\text{prior} \times \text{likelihood}$ and normalizes by the marginal probability $P(U_k)$:

| Hypothesis | Prior | Likelihood of 3 unaffected sons | Joint |
|---|---|---|---|
| Carrier ($C$) | $1/2$ | $1/8$ | $1/16$ |
| Not a carrier ($\bar{C}$) | $1/2$ | $1$ | $1/2$ |

$$
P(C \mid U_k) = \frac{P(C)\,P(U_k \mid C)}{P(C)\,P(U_k \mid C) + P(\bar{C})\,P(U_k \mid \bar{C})}.
$$

Substituting $P(C) = P(\bar{C}) = \frac{1}{2}$ and $k = 3$:

$$
P(C \mid U_3) = \frac{(1/2)(1/8)}{(1/2)(1/8) + (1/2)(1)} = \frac{1/16}{1/16 + 1/2} = \frac{1}{9} \approx 0.111.
$$

The unaffected sons do not rule out carrier status, but they reduce its probability from $0.500$ to $0.111$. By the law of total probability, the conditional risk that her next son is affected is:

$$
P(\text{next son affected} \mid U_3) = P(C \mid U_3) \cdot \frac{1}{2} = \frac{1}{9} \times \frac{1}{2} = \frac{1}{18} \approx 0.056,
$$

far below the prior risk $\frac{1}{2} \times \frac{1}{2} = \frac{1}{4}$ before observing her sons.

## Complications

- **Incomplete penetrance.** If hemizygous males show the condition with penetrance $f < 1$, a carrier's son is unaffected either by inheriting $X^A$ (probability $\frac{1}{2}$) or by inheriting $X^a$ and remaining unaffected (probability $\frac{1}{2}(1 - f)$), so each unaffected son carries likelihood $1 - \frac{f}{2}$ rather than $\frac{1}{2}$.
- **New mutations.** For conditions that greatly reduce reproduction, a substantial fraction of affected males carry a *de novo* mutation, so the mother of an isolated case is not always a carrier (although germline mosaicism can still confer recurrence risk). Her prior must then come from population mutation-selection models rather than $P(C) = 1$.
- **X-inactivation.** In the early cells of a female embryo one X chromosome is silenced at random, and the choice is inherited by that cell's descendants. Carriers are therefore mosaics. If, by chance, the X carrying the normal allele is silenced in most cells of a tissue (skewed X-inactivation), a carrier can show symptoms. This is one reason "carrier" does not always mean "unaffected".
- **Uncertain diagnoses** in relatives change the prior itself.

Quantifying incomplete penetrance with $f = 0.80$ gives a per-son unaffected likelihood of $P(\text{unaffected son} \mid C) = \frac{1}{2} + \frac{1}{2}(1 - f) = 1 - \frac{f}{2} = 0.60$. Across three unaffected sons, the joint likelihood under $C$ is $(0.60)^3 = 0.216$, raising the posterior carrier probability above the complete-penetrance result ($\frac{1}{9} \approx 0.111$):

$$
P(C \mid U_3,\; f = 0.80) = \frac{(1/2)\,(1 - f/2)^3}{(1/2)\,(1 - f/2)^3 + (1/2)(1)} = \frac{0.216}{1.216} \approx 0.178.
$$

Because an unaffected son is weaker evidence against carrier status whenever $f < 1$, ignoring incomplete penetrance understates the posterior carrier probability.

## Common mistakes

- Expecting an X-linked recessive trait to pass from father to son.
- Treating unaffected sons as proof that a woman is not a carrier, instead of as evidence that lowers the probability.
- Multiplying the prior by the likelihood but forgetting to divide by the total marginal probability over both hypotheses.
- Using the prior risk ($\frac{1}{2} \times \frac{1}{2} = \frac{1}{4}$ per son) after the family has supplied conditional information.
- Ignoring penetrance $f$ when it is below $100\%$.

## Worked example

**Problem.** In a second synthetic family the woman's prior carrier probability is also $P(C) = \frac{1}{2}$ (her mother is a carrier), and she has $k = 2$ unaffected sons. What is her posterior probability of being a carrier, and what is the risk for her next son?

**Step 1: likelihoods.** Under complete penetrance, $P(U_2 \mid C) = \left(\frac{1}{2}\right)^2 = \frac{1}{4}$ and $P(U_2 \mid \bar{C}) = 1$.

**Step 2: joint probabilities.** $P(C \cap U_2) = \frac{1}{2} \times \frac{1}{4} = \frac{1}{8}$ and $P(\bar{C} \cap U_2) = \frac{1}{2} \times 1 = \frac{1}{2}$.

**Step 3: normalize.**

$$
P(C \mid U_2) = \frac{1/8}{1/8 + 1/2} = \frac{1}{5} = 0.20, \qquad P(\text{next son affected} \mid U_2) = \frac{1}{5} \times \frac{1}{2} = \frac{1}{10} = 0.10.
$$

**Step 4: state the assumptions.** Complete penetrance, a known carrier mother, accurate diagnoses and independent pregnancies. Any of these failing changes the numbers, which is why such estimates come with stated assumptions.

## Limits of this lesson

All families are synthetic, and the lesson is not genetic-counselling advice for any person. Real risk estimates use complete pedigrees, test results with known error rates and population data on new mutations, and they are made by qualified professionals.
