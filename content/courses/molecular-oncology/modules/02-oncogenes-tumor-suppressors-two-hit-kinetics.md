# Oncogenes, Tumor Suppressors & Two-Hit Kinetics

## Learning aims

Cancer genes are conventionally divided into two functional classes. **Oncogenes** are activated by gain-of-function changes such as amplification, activating point mutation, or chromosomal translocation, and a single altered allele can be sufficient. **Tumor suppressors** are inactivated by loss-of-function changes, and the classic **two-hit hypothesis** proposes that both alleles must be compromised before the checkpoint fails. This module turns that qualitative contrast into probability arithmetic: the chance that a driver event has occurred, the mean waiting time for two sequential hits, and the probability that both hits are present by a given age. The goal is not to replace biology with Poisson formulas but to make the assumptions behind "rare event" and "sequential event" explicit.

## Activation, inactivation, and dosage

An activating oncogene mutation is typically dominant at the cellular level. A single mutant allele can produce a constitutively active protein, and the wild-type allele does not suppress it. Oncogene addiction describes the observation that some tumors remain dependent on the continued activity of the activated oncogene even after other alterations accumulate. That dependency is the rationale for targeted inhibitors, and its loss is one route to resistance.

Tumor-suppressor inactivation is usually recessive at the cellular level. A heterozygous germline alteration may be phenotypically silent until the second allele is lost through mutation, deletion, or copy-neutral loss of heterozygosity. **Haploinsufficiency** is the important exception: one functional copy is not always enough, so a heterozygous loss can produce a measurable phenotype. **Dominant-negative** alleles are a second exception, where a mutant protein interferes with the product of the remaining wild-type allele.

The distinction matters for interpretation. A truncating variant in a tumor suppressor is usually interpreted as a loss-of-function candidate, whereas a missense variant may be a passenger, a hypomorphic allele, or a dominant-negative allele depending on the protein. The same variant class does not carry the same meaning across genes.

## Derivation: Poisson hits and sequential waiting times

Suppose a gene accumulates driver events as a Poisson process with mean $\mu$ events per cell lifetime. The probability of no event is $e^{-\mu}$, so the probability of at least one event is

$$
P(\text{at least one}) = 1 - e^{-\mu}.
$$

For $\mu = 0.35$, this gives $1 - e^{-0.35} = 0.2953$, or 29.53 percent. The formula is only as good as the assumed mean; it says nothing about which event occurred or whether it was selected.

For two sequential hits with independent per-year rates $r_1$ and $r_2$, the waiting time to the first hit is exponential with mean $1/r_1$, and the waiting time from the first to the second is exponential with mean $1/r_2$. The mean total waiting time is therefore the sum of the reciprocals:

$$
\mathbb{E}[T] = \frac{1}{r_1} + \frac{1}{r_2}.
$$

With $r_1 = 0.0004$ and $r_2 = 0.001$ per year, the mean is $2500 + 1000 = 3500$ years. That number is a population mean, not a promise that any individual will wait that long; the exponential distribution has a long right tail and a substantial probability of much earlier completion.

If both hits must occur by age $t$ and the processes are independent, the cumulative probability is

$$
P(\text{both by } t) = \left(1 - e^{-r_1 t}\right)\left(1 - e^{-r_2 t}\right).
$$

At $r_1 = 0.004$ and $r_2 = 0.005$ per year with $t = 40$ years, the two factors are 0.1479 and 0.1813, and the product is 0.02680. Independence is a strong assumption: the first hit can change the local mutation rate, the cell's clonal expansion, or the selection pressure on the second hit, so the product is a baseline rather than a biological law.

## Fully worked example

A synthetic driver gene has $\mu = 0.35$ expected events per lifetime. The probability of at least one event is

$$
1 - e^{-0.35} = 0.2953,
$$

which is 29.53 percent. A second gene with $\mu = 0.20$ gives $1 - e^{-0.20} = 0.1813$, or 18.13 percent. Halving the expected count reduces the probability by more than a factor of two because the exponential is convex at small $\mu$.

For the sequential model, $r_1 = 0.0004$ and $r_2 = 0.001$ per year give a mean waiting time of 3500 years. If the rates are instead 0.004 and 0.005 per year, the mean falls to $250 + 200 = 450$ years, and the 40-year both-hit probability is the 2.680 percent calculated above. The enormous sensitivity to the assumed rate is the point: a tenfold rate change alters the waiting time by a factor of ten and the cumulative probability by much more.

A haploinsufficiency example closes the loop. If one allele's loss reduces protein to 60 percent of the two-copy level and the checkpoint requires at least 80 percent, the heterozygous cell is already below threshold. The arithmetic is a dosage comparison, not a Poisson calculation, but it changes the interpretation of a "single hit" from silent to potentially functional.

## Model limits and scope

The Poisson treatment assumes independent, memoryless events with a constant rate. Real mutation rates vary with replication, repair, chromatin state, and exposure, and selection acts on the consequences rather than on the event count. The two-hit product assumes independence that is often false. Haploinsufficiency and dominant-negative effects mean that "one hit" is not always equivalent to "no phenotype."

All values here are synthetic teaching inputs. This unreviewed, formative-only package is a personal learning resource developed with substantial AI assistance; it confers no university credit and provides no clinical, diagnostic, dosing, or treatment guidance. Genetic risk interpretation requires validated evidence and qualified review, which this module does not supply.
