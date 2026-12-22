# Three-point mapping: gene order, map distance, interference and why distances do not simply add

Two-point crosses give a recombination fraction for a pair of loci, but they leave gene order ambiguous and they undercount crossovers between distant loci. A three-point testcross solves both problems in one experiment. This lesson works through a synthetic three-point cross from raw progeny counts to an ordered map, measures crossover interference, and shows why observed recombination between the outer loci falls short of the sum of the two intervals.

## Learning objectives

By the end of this lesson, you should be able to:

1. Determine gene order and interval recombination fractions from three-point testcross progeny counts.
2. Calculate expected double crossovers, the coefficient of coincidence and interference.
3. Evaluate why observed recombination underestimates map distance for distant loci and apply a map function to correct it.
4. Estimate recombination from unordered tetrad classes and distinguish linkage evidence from gene-order evidence.

## The cross

A fly heterozygous at three linked loci, with one chromosome carrying the wild-type alleles ($+\;+\;+$) and the other carrying the mutant alleles ($a\;b\;c$), is crossed to a fly homozygous for all three recessive alleles ($a\;b\;c / a\;b\;c$). Because the tester contributes only recessive alleles, each progeny phenotype directly reveals the chromosome the heterozygous parent transmitted. That is the point of a testcross: phenotype classes are gamete classes.

**Synthetic progeny ($N = 1000$ flies):**

| Class | Count | Interpretation |
|---|---|---|
| + + + | 395 | parental |
| a b c | 387 | parental |
| a + + | 52 | single crossover, region I (a–b) |
| + b c | 54 | single crossover, region I (a–b) |
| + + c | 50 | single crossover, region II (b–c) |
| a b + | 54 | single crossover, region II (b–c) |
| + b + | 4 | double crossover |
| a + c | 4 | double crossover |

## Step 1: find the parental and double-crossover classes

The two most frequent classes are the parental (non-recombinant) chromosomes: $+ + +$ ($395$) and $a\;b\;c$ ($387$), totaling $782$ parental progeny. The two rarest classes are the double crossovers ($\mathrm{DCO}$), because a double crossover requires simultaneous exchanges in both intervals: $+ b +$ ($4$) and $a + c$ ($4$), totaling $N_{\text{DCO}} = 8$.

## Step 2: determine order

Compare a double-crossover class with the parental class it most resembles. $+ b +$ differs from $+ + +$ only at $b$; $a + c$ differs from $a\;b\;c$ only at $b$. A double crossover swaps the middle locus while leaving the outer two in their parental combination, so **$b$ is in the middle** and the order is $a\text{--}b\text{--}c$. If you had assumed a different order, the rarest classes would not match a double exchange.

## Step 3: interval distances

Recombination across interval I ($a\text{--}b$) includes every progeny with a crossover in that interval: the region I single crossovers ($N_{\text{SCO,I}} = 52 + 54 = 106$) plus the double crossovers ($N_{\text{DCO}} = 4 + 4 = 8$), which have one exchange in each interval. Likewise, region II ($b\text{--}c$) combines $N_{\text{SCO,II}} = 50 + 54 = 104$ with $N_{\text{DCO}} = 8$:

$$
\begin{aligned}
r_{ab} &= \frac{N_{\text{SCO,I}} + N_{\text{DCO}}}{N} = \frac{106 + 8}{1000} = 0.114 \quad (11.4\text{ cM}), \\
r_{bc} &= \frac{N_{\text{SCO,II}} + N_{\text{DCO}}}{N} = \frac{104 + 8}{1000} = 0.112 \quad (11.2\text{ cM}).
\end{aligned}
$$

Summing the two adjacent intervals gives the three-point map distance between $a$ and $c$: $d_{ac} = 11.4 + 11.2 = 22.6\text{ cM}$.

## Step 4: interference

If crossovers in regions I and II occurred independently, the expected number of double crossovers in $N$ progeny would be $E_{\text{DCO}} = r_{ab}\,r_{bc}\,N$. The **coefficient of coincidence** $c$ compares observed to expected double crossovers, and **crossover interference** is $I = 1 - c$:

$$
\begin{aligned}
E_{\text{DCO}} &= r_{ab}\,r_{bc}\,N = 0.114 \times 0.112 \times 1000 = 12.768 \approx 12.8, \\
c &= \frac{O_{\text{DCO}}}{E_{\text{DCO}}} = \frac{8}{12.768} \approx 0.627 \approx 0.63, \\
I &= 1 - c \approx 1 - 0.63 = 0.37.
\end{aligned}
$$

Only $8$ double crossovers were observed against $12.8$ expected: one crossover reduces the probability of a second crossover nearby. Positive interference ($I > 0$, $c < 1$) is typical in many organisms and is one reason observed recombination fractions are not simply additive.

## Why distances do not simply add

Looking only at the outer loci, $a$ and $c$ appear recombinant in the single-crossover classes but not in the double-crossover classes, where two exchanges restored the parental outer combination. Algebraically, the observed outer recombination fraction $r_{ac}$ falls below the sum of interval fractions by twice the double-crossover fraction $r_{\text{DCO}} = N_{\text{DCO}}/N$:

$$
r_{ac} = \frac{N_{\text{SCO,I}} + N_{\text{SCO,II}}}{N} = r_{ab} + r_{bc} - 2r_{\text{DCO}} = \frac{106 + 104}{1000} = 0.210 < 0.226.
$$

Over long distances this undercount grows because all even numbers of exchanges hide from a two-locus endpoint comparison, and $r$ can never exceed $0.5$, however far apart two loci lie.

**Map functions** convert an observed recombination fraction $r$ into an additive map distance $d$ (in Morgans, multiplied by $100$ for centimorgans) under a model of crossover placement:

$$
\begin{aligned}
\text{Haldane (no interference, } I = 0\text{):}\quad & r = \frac{1 - e^{-2d}}{2} \iff d_{\text{H}} = -\frac{1}{2}\ln(1 - 2r), \\
\text{Kosambi (moderate interference, } c = 2r\text{):}\quad & r = \frac{1}{2}\tanh(2d) \iff d_{\text{K}} = \frac{1}{4}\ln\!\left(\frac{1 + 2r}{1 - 2r}\right).
\end{aligned}
$$

For $r = 0.210$:

$$
\begin{aligned}
d_{\text{H}} &= -\frac{1}{2}\ln(1 - 0.420) \times 100 = -\frac{1}{2}\ln(0.580) \times 100 \approx 27.2\text{ cM}, \\
d_{\text{K}} &= \frac{1}{4}\ln\!\left(\frac{1.420}{0.580}\right) \times 100 \approx 22.4\text{ cM}.
\end{aligned}
$$

Haldane overcorrects here because it assumes no interference ($I = 0$) whereas this cross shows substantial positive interference ($I \approx 0.37$); Kosambi allows for interference and gives 22.4 cM, close to the 22.6 cM sum of the two intervals. The choice of map function is a modeling assumption that should always be stated with the map.

## Tetrad classes provide a second view of recombination

In a fungus that packages the four products of one meiosis together, an **unordered tetrad** records all four haploid spores from that meiosis. For two loci, classify each tetrad as a parental ditype ($\mathrm{PD}$), a nonparental ditype ($\mathrm{NPD}$), or a tetratype ($\mathrm{T}$). A $\mathrm{PD}$ contains only the two parental allele combinations. An $\mathrm{NPD}$ contains only the two nonparental combinations. A $\mathrm{T}$ contains all four combinations, two parental and two recombinant.

Because all four meiotic products are observed across $N = \mathrm{PD} + \mathrm{NPD} + \mathrm{T}$ tetrads, each $\mathrm{NPD}$ contributes $4$ recombinant spores, each $\mathrm{T}$ contributes $2$, and each $\mathrm{PD}$ contributes $0$. Dividing total recombinant spores by $4N$ yields the observed recombinant spore fraction $r$:

$$
r = \frac{4\,\mathrm{NPD} + 2\,\mathrm{T}}{4N} = \frac{\mathrm{NPD} + \frac{1}{2}\mathrm{T}}{N} = \frac{\mathrm{T} + 2\,\mathrm{NPD}}{2N}.
$$

If an experiment has $\mathrm{PD} = 60$, $\mathrm{NPD} = 4$, and $\mathrm{T} = 36$ ($N = 100$ tetrads), then:

$$
r = \frac{4 + 36/2}{100} = 0.22 \quad (22\%).
$$

When double crossovers occur without chromatid interference, $2$-strand, $3$-strand, and $4$-strand double exchanges arise in a $1:2:1$ ratio, producing $1\,\mathrm{PD}$, $2\,\mathrm{T}$, and $1\,\mathrm{NPD}$ respectively. Because each observed $\mathrm{NPD}$ signals four double-crossover tetrads ($8$ exchanges total, absorbing $2\,\mathrm{NPD}$ of the $\mathrm{T}$ tetrads), Perkins' formula estimates the double-crossover-corrected map distance (in Morgans) as:

$$
d_{\text{Perkins}} = \frac{\mathrm{T} + 6\,\mathrm{NPD}}{2N} \quad \left(\text{or } 50\frac{\mathrm{T} + 6\,\mathrm{NPD}}{N}\text{ cM}\right),
$$

which for $\mathrm{PD} = 60$, $\mathrm{NPD} = 4$, $\mathrm{T} = 36$ gives $d_{\text{Perkins}} = \frac{36 + 6(4)}{2(100)} = 0.30\text{ M} = 30.0\text{ cM}$ (exceeding the raw $22\%$ recombinant spore fraction because unseen $2$-strand and $3$-strand doubles are accounted for). Under standard assumptions for unordered tetrads, a clear excess of $\mathrm{PD}$ over $\mathrm{NPD}$ is evidence that the loci are linked; similar $\mathrm{PD}$ and $\mathrm{NPD}$ counts are expected for independently assorting loci. Tetrad classes can estimate recombination, but this two-locus comparison alone does not establish the order of three genes and does not identify a causal gene for a phenotype. Ordered tetrads can also locate a gene relative to its centromere; the companion ordered-tetrad reading for this week develops that estimate.

## Common mistakes

- Calling the two most frequent classes recombinant; they are the parental classes.
- Choosing the middle locus from the common classes instead of comparing the rarest (double-crossover) classes with the parental ones.
- Leaving the double crossovers out of an interval's recombination fraction.
- Adding observed recombination fractions over long distances as if they were additive.
- Using Haldane's map function without noting that it assumes no interference ($I = 0$).
- Treating tetrad spores from one meiosis as four independent meioses, or using $\mathrm{PD}$-versus-$\mathrm{NPD}$ counts to claim a three-gene order.

## Worked example

**Problem.** In a separate synthetic cross with order $x\text{--}y\text{--}z$, $r_{xy} = 0.20$ and $r_{yz} = 0.15$ in $N = 2000$ progeny, and $O_{\text{DCO}} = 36$ double crossovers are observed. What are the expected double crossovers, the coefficient of coincidence and the interference?

**Step 1.** Expected double crossovers under independence:

$$
E_{\text{DCO}} = r_{xy}\,r_{yz}\,N = 0.20 \times 0.15 \times 2000 = 60.
$$

**Step 2.** Coefficient of coincidence: $c = O_{\text{DCO}} / E_{\text{DCO}} = 36 / 60 = 0.60$.

**Step 3.** Interference: $I = 1 - c = 1 - 0.60 = 0.40$. Forty percent fewer double crossovers occurred than independence predicts. A map built from these data should report interval distances ($20\text{ cM}$ and $15\text{ cM}$), not the directly observed $x\text{--}z$ fraction ($0.20 + 0.15 - 2(36/2000) = 0.314$), as the additive measure.

## Limits of this lesson

All counts are synthetic. Real mapping uses many markers and likelihood methods, accounts for genotyping error and segregation distortion, and in humans relies on pedigrees or population data rather than designed testcrosses. The tetrad method here covers unordered two-locus classes; the companion reading treats centromere distance from ordered asci, and neither is a full fungal-genetics laboratory.
