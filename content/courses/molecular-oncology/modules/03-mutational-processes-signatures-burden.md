# Mutational Processes, Signatures & Tumor Mutational Burden

## Learning aims

Every cancer genome is a record of the mutational processes that acted on its lineage. Ultraviolet light, tobacco carcinogens, defective DNA repair, APOBEC cytidine deaminases, and normal replication each leave a characteristic pattern of base substitutions, insertions, deletions, and rearrangements. **Mutational signatures** are statistical decompositions of those patterns into components associated with processes. **Tumor mutational burden** (TMB) is a simpler summary: the number of somatic mutations per megabase. This module develops the arithmetic of burden, signature shares, and clock-like accumulation, and it stresses the difference between a pattern, a process, and a cause.

## From mutations to patterns

A substitution can be classified by the pyrimidine reference base and the alternate base, giving six substitution classes, and further by the immediate sequence context. The common 96-channel representation uses the six classes, the $5'$ and $3'$ flanking bases, and transcriptional strand information. A signature is a probability distribution over those channels. A tumor's observed spectrum is modeled as a non-negative mixture of signature distributions, and the fitted weights estimate how much each process contributed.

Attribution is a mixture problem, not a causal experiment. Two processes can produce similar spectra, and a single exposure can produce more than one signature. A high APOBEC share is consistent with APOBEC activity, but it does not prove that a particular enzyme caused a particular mutation. Similarly, a clock-like signature that accumulates with age is a useful correlate of mitotic history, not a molecular clock that can be read without calibration.

TMB is a coarser quantity. It counts somatic coding mutations, often nonsynonymous, and divides by the callable panel size. Because panels differ in size, gene content, and variant calling, TMB values are not directly comparable across assays without harmonization. A high TMB can reflect an exogenous exposure, mismatch-repair deficiency, or a high background rate, and it does not by itself predict response to any therapy.

## Derivation: burden, signature share, and clock rate

Let $m$ be the mutation rate per megabase and $G$ the genome or panel length in megabases. The expected burden is

$$
B = mG.
$$

For $m = 1.2$ per megabase and $G = 3000$ megabases, $B = 1.2 \times 3000 = 3600$ mutations. If a panel captures only 30 megabases and 240 nonsynonymous mutations are called, the panel TMB is $240/30 = 8.0$ mutations per megabase. The two numbers describe different denominators and must not be compared directly.

A signature share is the ratio of mutations assigned to that signature to the total classified count:

$$
s_k = \frac{n_k}{\sum_j n_j}.
$$

With 420 SBS1 mutations out of 1400 classified substitutions, $s_{\mathrm{SBS1}} = 420/1400 = 0.30$, or 30.0 percent. The residual is not "noise"; it is the portion not attributed to the fitted signatures and may require additional components.

A clock-like accumulation rate is the total divided by elapsed time. If a lineage accumulates 1500 clock-like substitutions over 60 years, the average rate is $1500/60 = 25.0$ mutations per year. The word "average" hides changes in division rate, repair capacity, and exposure across the lifespan. A single rate is a summary, not a measurement of any one year.

## Fully worked example

A synthetic exome accumulates substitutions at 1.2 per megabase over 3000 megabases, giving 3600 total mutations. Of 1400 classified substitutions, 420 are assigned to SBS1, 180 to SBS2, and 120 to SBS13. The SBS1 share is 35.0 percent; the combined APOBEC-associated share is $(180 + 120)/1400 = 21.43$ percent. The remaining 680 substitutions are unattributed by this three-component fit and should be reported as such rather than forced into SBS1.

A second decomposition assigns 300 of 1200 classified substitutions to SBS1, a share of 25.0 percent. The different share reflects a different mixture, not a different clock rate. To compare clock behavior across samples, the module uses the absolute accumulation rate instead: 1500 clock-like substitutions over 60 years is 25.0 per year, whereas 1500 over 30 years is 50.0 per year. The rate, not the share, is the comparable quantity when total burden differs.

A panel TMB example completes the picture. A 30-megabase panel with 240 nonsynonymous calls gives 8.0 mutations per megabase. The same tumor's whole-exome burden could be much larger because the exome contains more callable sequence and more passenger opportunities. Reporting the panel, the callable size, and the variant classes is necessary for any TMB comparison.

## Model limits and scope

Signature decomposition is non-identifiable when components overlap, and the fitted weights depend on the reference signature set, the channel definition, and the sample size. TMB depends on the assay, the callable region, the variant caller, and whether synonymous variants are included. Clock-like signatures correlate with age but are not calibrated clocks, and an exposure signature does not establish causation of any individual mutation.

All mutations, signatures, and rates in this module are synthetic teaching values. The package is unreviewed, formative-only, and developed with substantial AI assistance. It confers no university credit and provides no clinical, diagnostic, dosing, or treatment guidance. No real patient or cell-line dataset is included or required.
