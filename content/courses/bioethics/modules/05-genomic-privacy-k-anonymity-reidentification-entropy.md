# Genomic Data Privacy: $k$-Anonymity, $\ell$-Diversity, and Re-Identification Entropy

**Course:** Bioethics in Regenerative and Translational Science (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical EHR compliance certification, HIPAA legal counsel, or operational de-identification claims.

## 1. Why Removing Names Does Not Anonymize Genomic Records

Biomedical repositories often strip direct identifiers (names, medical record numbers, street addresses) and label records "de-identified." However, **quasi-identifiers**—combinations of attributes such as 5-digit ZIP code, birth year, biological sex, or rare clinical phenotypes—frequently match external voter or public registries. Worse still, DNA itself is a persistent, familial biometric: even small panels of unlinked single-nucleotide polymorphisms (SNPs) or short tandem repeats (STRs) uniquely distinguish individuals and expose biological relatives who never consented to data sharing.

Ethical governance therefore distinguishes **de-identification** (removing explicit labels) from **formal anonymization** (bounding re-identification probability against plausible auxiliary datasets). Controlled-access governance, data-use agreements, and technical privacy guarantees work together rather than relying on naive scrubbing.

## 2. First-Principles Formal Derivation: Equivalence-Class Privacy, Hardy–Weinberg SNP Entropy, and Familial Linkage

### 2.1 $k$-Anonymity, Entropy $\ell$-Diversity, and $t$-Closeness Against Skewness Attacks

Let a released biomedical table partition $n$ records into disjoint **equivalence classes** $E_1, \dots, E_m$ whose members share identical generalized quasi-identifier tuples (such as age decade $\times$ geographic region $\times$ biological sex), while retaining a sensitive attribute $S$ (such as pathogenic variant carrier status):

- **$k$-Anonymity:** The release satisfies $k$-anonymity if every equivalence class obeys $|E_j| \ge k$. Matching an adversary's external quasi-identifier record narrows identity to at least $k$ candidates, bounding exact single-record linkage probability by $P_{\text{link}} \le 1 / k$.
- **Distinct and Entropy $\ell$-Diversity:** $k$-anonymity collapses under **homogeneity attacks** whenever all $|E_j|$ records share the same sensitive value (disclosing $S$ with $100\%$ certainty even for $k = 50$). A release satisfies **distinct $\ell$-diversity** if every class contains at least $\ell$ distinct values of $S$, and satisfies stricter **entropy $\ell$-diversity** if the conditional Shannon entropy of $S$ inside every class obeys:
  $$H(S \mid E_j) = -\sum_{s} p(s \mid E_j)\,\log_2 p(s \mid E_j) \ge \log_2 \ell.$$
  For instance, a class of $10$ records containing $9$ pathogenic positives and $1$ negative passes distinct $2$-diversity yet has conditional entropy $H_2(0.90) = 0.469\text{ bits} < \log_2(2) = 1.000\text{ bit}$, failing entropy $2$-diversity immediately.
- **$t$-Closeness:** Even entropy $\ell$-diversity leaks risk under **skewness attacks** when the overall population prevalence of a pathogenic variant is $1\%$ ($P_S(\text{pos}) = 0.01$), yet a specific equivalence class shows $50\%$ positives ($p(\text{pos} \mid E_j) = 0.50$, $H = 1.0\text{ bit}$), multiplying an adversary's posterior risk $50$-fold. **$t$-closeness** bounds the distributional divergence between each class and the whole cohort, e.g., via total variation distance:
  $$D_{\text{TV}}(P_{S \mid E_j},\, P_S) = \frac{1}{2}\sum_{s} \left|p(s \mid E_j) - P_S(s)\right| \le t.$$

### 2.2 Shannon Self-Information, Hardy–Weinberg Locus Entropy, and Collision Probability

To quantify how many **bits of identifying information** single out one person uniformly among $N$ individuals in a reference population, recall that **Shannon self-information** of observing an event with population frequency $p(x)$ is:

$$I(x) = -\log_2 p(x) \quad [\text{bits}].$$

Uniformly indexing $N$ individuals requires $\log_2 N$ bits (e.g., $\log_2(10^6) \approx 19.932\text{ bits}$; $\log_2(10^8) \approx 26.575\text{ bits}$; $\log_2(3.3 \times 10^8) \approx 28.30\text{ bits}$; global population $\log_2(8 \times 10^9) \approx 32.90\text{ bits}$).

Now derive the exact identifying entropy of a biallelic SNP with minor allele frequency $q \in (0, 0.5]$ in **Hardy–Weinberg equilibrium (HWE)**. Its three diploid genotypes occur with probabilities:

$$p_{AA} = (1 - q)^2, \qquad p_{Aa} = 2\,q(1 - q), \qquad p_{aa} = q^2.$$

The expected identifying information (**Shannon entropy**) contributed by one independent SNP is:

$$H_{\text{SNP}}(q) = -\left[(1 - q)^2\log_2(1 - q)^2 + 2q(1 - q)\log_2\!\left(2q(1 - q)\right) + q^2\log_2(q^2)\right].$$

Expanding the logarithms separates the allele-level binary entropy $H_2(q) = -q\log_2 q - (1 - q)\log_2(1 - q)$ from the heterozygote degeneracy term:

$$H_{\text{SNP}}(q) = 2\,H_2(q) - 2\,q(1 - q).$$

Check this elegant exact identity at the symmetric maximum $q = 0.50$ (where $p_{AA} = 0.25$, $p_{Aa} = 0.50$, $p_{aa} = 0.25$ and $H_2(0.50) = 1.00\text{ bit}$):

$$H_{\text{SNP}}(0.50) = 2(1.00) - 2(0.25) = 1.50\text{ bits/SNP}.$$

Why is a diploid SNP capped at $1.50\text{ bits}$ instead of $2.00\text{ bits}$? Because unordered diploid genotypes cannot distinguish maternal-$A$/paternal-$a$ from maternal-$a$/paternal-$A$, merging two equiprobable phased states into one heterozygote class of probability $0.50$ and losing $2q(1 - q) = 0.50\text{ bits}$! For $M$ independent SNPs with profile match probability $P_{\text{match}} = \prod_{j=1}^M p_j$, total self-information sums additively:

$$I_{\text{SNP}} = -\sum_{j=1}^{M} \log_2 p_j \quad [\text{bits}], \qquad E[I_{\text{SNP}}] = \sum_{j=1}^{M} H_{\text{SNP}}(q_j).$$

To distinguish an individual from $N - 1$ unrelated people in a population of size $N$, the probability that **at least one other person** matches that exact profile is:

$$P_{\text{collision}} = 1 - (1 - P_{\text{match}})^{N-1} = 1 - \exp\!\left((N - 1)\ln(1 - P_{\text{match}})\right) \approx 1 - e^{-(N - 1)\,P_{\text{match}}}.$$

When $(N - 1)P_{\text{match}} \ll 1$, this linearizes to $P_{\text{collision}} \approx (N - 1)P_{\text{match}}$, and individual uniqueness is $P_{\text{unique}} = (1 - P_{\text{match}})^{N-1}$. Setting $I_{\text{SNP}} = \log_2 N + \Delta b$ gives $N\,P_{\text{match}} = 2^{-\Delta b}$, so an excess buffer of just $\Delta b = 5\text{ bits}$ drives uniqueness to $P_{\text{unique}} \approx e^{-1/32} = 0.9692$ ($96.9\%$), and $\Delta b = 10\text{ bits}$ drives uniqueness to $99.90\%$. At $H_{\text{SNP}}(0.50) = 1.50\text{ bits/SNP}$, just $M = \lceil (32.90 + 5) / 1.50 \rceil = 26$ common SNPs suffice to uniquely identify a person globally!

Even worse, **familial Identity-by-Descent (IBD)** breaches consent boundaries for non-participating relatives. A parent and offspring share exactly $k_1 = 1$ allele IBD at every autosomal locus, while full siblings share $(k_0, k_1, k_2) = (1/4, 1/2, 1/4)$ alleles IBD—raising single-locus match probabilities dramatically and enabling long-range pedigree triangulation through public genealogy databases.

## 3. Quantitative Scaling and Regime Comparison

The table compares privacy strength across five synthetic demographic and genomic release regimes inside a reference population of $N = 1{,}000{,}000$ individuals ($\log_2 N = 19.932\text{ bits}$):

| Synthetic Release Regime | Information Content $I$ (bits) | Unrelated Match Prob. $P_{\text{match}}$ | Population Collision Prob. $P_{\text{collision}}$ | Uniqueness $P_{\text{unique}}$ | Dominant Privacy Vulnerability |
| --- | ---: | ---: | ---: | ---: | --- |
| Generalized demographics ($k = 10$, $\ell = 1$) | $16.61$ (class freq $10^{-5}$) | $1.00 \times 10^{-5}$ | $0.99995$ | $4.54 \times 10^{-5}$ | $100\%$ homogeneity leak of sensitive value $S$ |
| $k = 10$ + entropy $\ell = 3$ (skewed vs. $1\%$ base) | $16.61$ | $1.00 \times 10^{-5}$ | $0.99995$ | $4.54 \times 10^{-5}$ | Skewness attack ($t$-closeness violation) |
| $15$ independent SNPs ($q = 0.50$, expected) | $22.50$ | $1.69 \times 10^{-7}$ | $0.1551$ | $0.8449$ | Majority unique; vulnerable to auxiliary linkage |
| $25$ independent SNPs ($p_j = 0.40$ each) | $33.05$ | $1.13 \times 10^{-10}$ | $1.13 \times 10^{-4}$ | $0.99989$ | Near-certain re-identification across $10^6$ cohort |
| $50$ independent SNPs ($q = 0.30$, expected) | $67.13$ | $6.20 \times 10^{-21}$ | $6.20 \times 10^{-15}$ | $> 0.999999$ | Unique globally + long-range familial triangulation |

Crossing from $15$ to $25$ common SNPs pushes uniqueness from $84.6\%$ to $99.989\%$, illustrating why individual-level genomic arrays can never be treated as anonymous merely because names are removed.

## 4. Worked Example: Quasi-Identifiers, HWE Locus Entropy, and SNP Collisions

Consider a synthetic biobank table with $N = 1{,}000{,}000$ reference individuals ($\log_2(10^6) = 19.932\text{ bits}$ required for unique identification):

1. **$k$-Anonymity and $\ell$-Diversity audit:** Suppose quasi-identifier class $E_1$ (`Age 40-49, Sex F, Region North`) holds $12$ participants, of whom $12$ have variant status `BRCA_neg`, whereas class $E_2$ (`Age 50-59, Sex M, Region East`) holds $4$ participants with $2$ `Variant_A`, $1$ `Variant_B`, and $1$ `Variant_C`. Even though overall minimum class size is $k = 4$, class $E_1$ has distinct $\ell = 1$ diversity ($H(S \mid E_1) = 0\text{ bits}$)—an adversary knowing a woman in her 40s from North is in the cohort immediately learns her variant status with $100\%$ certainty. Meanwhile class $E_2$ attains conditional entropy $H(S \mid E_2) = -(0.50\log_2 0.50 + 2 \times 0.25\log_2 0.25) = 1.50\text{ bits} < \log_2 3 = 1.585\text{ bits}$, passing distinct $3$-diversity while falling just short of entropy $3$-diversity!
2. **SNP panel self-information and collision probability:** Suppose $25$ independent SNPs each have heterozygous genotype probability $p_j = 0.40$:
   $$P_{\text{match}} = (0.40)^{25} = 1.1259 \times 10^{-10}, \qquad I_{\text{SNP}} = -25 \log_2(0.40) = 33.048\text{ bits}.$$
   Because $33.048\text{ bits}$ exceeds $\log_2(10^6) = 19.932\text{ bits}$ by $+13.12\text{ bits}$, the collision probability among $N = 10^6$ individuals is:
   $$P_{\text{collision}} = 1 - (1 - 1.1259 \times 10^{-10})^{999{,}999} = 1.126 \times 10^{-4},$$
   meaning the $25$-SNP profile is unique with probability $99.989\%$.
3. **Hardy–Weinberg expected entropy check:** For a panel of $25$ independent SNPs at minor allele frequency $q = 0.40$, $H_2(0.40) = 0.9710\text{ bits}$ and $2q(1 - q) = 0.480$, giving $H_{\text{SNP}}(0.40) = 2(0.9710) - 0.480 = 1.4619\text{ bits/SNP}$ and expected panel entropy $25 \times 1.4619 = 36.55\text{ bits}$—sufficient for global uniqueness.

## 5. Model Breakdown and Governance Confounders

Static equivalence-class and independent-SNP calculations underestimate or mischaracterize real-world re-identification risk under five confounders:

- **Linkage disequilibrium (LD) and population stratification:** Adjacent SNPs on the same chromosome correlate via LD ($r^2 > 0$), shrinking effective independent locus count $M_{\text{eff}} < M$, whereas population substructure alters local allele frequencies $q_{j,g}$ across ancestries so global HWE assumptions can misestimate within-ancestry match probabilities.
- **Auxiliary background knowledge and cross-release composition:** $k$-anonymity and $\ell$-diversity assume the adversary only knows declared quasi-identifiers; intersecting two independently $k$-anonymous releases from overlapping hospitals often shrinks equivalence classes down to $k = 1$.
- **High-dimensional curse of dimensionality:** Generalizing enough quasi-identifiers (ZIP, birth date, rare phenotype codes, temporal timestamps) to maintain $k \ge 5$ across dozens of attributes forces coarse suppression that destroys downstream biomedical utility.
- **Multi-omic and phenotypic re-identification:** Even without DNA genotypes, longitudinal expression profiles (eQTL inference), methylation signatures, and rare disease trajectories leak underlying SNP states indirectly.
- **Consent asymmetry for biological relatives:** Because genomes are shared across families, one participant's decision to deposit identifiable genotypes into an open repository reveals probabilistic variant information about siblings, parents, and children who never consented.

## 6. Scope Boundaries

All demographic tables, SNP panels, Hardy–Weinberg entropies, and collision probabilities are synthetic pedagogical models. Institutional data-use agreements, legal HIPAA Safe Harbor or GDPR anonymization rulings, forensic genealogy protocols, and clinical EHR security certifications are strictly excluded from this course.
