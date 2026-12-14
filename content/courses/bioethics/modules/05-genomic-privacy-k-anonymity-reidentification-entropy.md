# Genomic Data Privacy: $k$-Anonymity, $\ell$-Diversity, and Re-Identification Entropy

**Course:** Bioethics in Regenerative and Translational Science (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical EHR compliance certification, HIPAA legal counsel, or operational de-identification claims.

## 1. Why Removing Names Does Not Anonymize Genomic Records

Biomedical repositories often strip direct identifiers (names, medical record numbers, street addresses) and label records "de-identified." However, **quasi-identifiers**—combinations of attributes such as 5-digit ZIP code, birth year, biological sex, or rare clinical phenotypes—frequently match external voter or public registries. Worse still, DNA itself is a persistent, familial biometric: even small panels of unlinked single-nucleotide polymorphisms (SNPs) or short tandem repeats (STRs) uniquely distinguish individuals and expose biological relatives who never consented to data sharing.

Ethical governance therefore distinguishes **de-identification** (removing explicit labels) from **formal anonymization** (bounding re-identification probability against plausible auxiliary datasets). Controlled-access governance, data-use agreements, and technical privacy guarantees work together rather than relying on naive scrubbing.

## 2. $k$-Anonymity, $\ell$-Diversity, and Shannon Re-Identification Entropy

Let a dataset partition records into **equivalence classes** $E_1, \dots, E_m$ sharing identical quasi-identifier values (e.g., age decade $\times$ region $\times$ sex).

- **$k$-Anonymity:** A table satisfies $k$-anonymity if every equivalence class has size $|E_j| \ge k$. Consequently, matching an external quasi-identifier narrows an individual down to at least $k$ records, capping exact linkage probability at $1/k$.
- **$\ell$-Diversity:** $k$-anonymity fails against **homogeneity attacks** if all $k$ records in $E_j$ share the exact same sensitive attribute (e.g., pathogenic variant status). A dataset satisfies distinct $\ell$-diversity if every equivalence class contains at least $\ell$ well-represented values of the sensitive attribute (or entropy $\ell$-diversity $H(S \mid E_j) \ge \log_2 \ell$).

To quantify how much **information in bits** an adversary needs to uniquely identify one target among $N$ individuals in a population, **Shannon self-information** of an observed profile with population frequency $p$ is:

$$I(x) = -\log_2 p(x) \quad [\text{bits}].$$

To uniquely single out one person uniformly among $N$ people requires at least $\log_2 N$ bits of identifying entropy (e.g., $\log_2(10^8) \approx 26.575$ bits; $\log_2(3.3 \times 10^8) \approx 28.3$ bits).

For $M$ independent biallelic SNPs with genotype probabilities $p_j$ ($j = 1, \dots, M$) in Hardy-Weinberg equilibrium (major homozygote $q_j^2$, heterozygote $2 q_j (1-q_j)$, minor homozygote $(1-q_j)^2$), the match probability of a specific multi-locus genotype profile is:

$$P_{\text{match}} = \prod_{j=1}^{M} p_j, \qquad I_{\text{SNP}} = -\sum_{j=1}^{M} \log_2 p_j \quad [\text{bits}].$$

In a reference population of $N$ unrelated individuals, the probability that **at least one other person** shares that exact genotype profile is:

$$P_{\text{collision}} = 1 - (1 - P_{\text{match}})^{N-1} \approx (N - 1)\,P_{\text{match}} \quad (\text{when } N P_{\text{match}} \ll 1).$$

Thus $P_{\text{unique}} = (1 - P_{\text{match}})^{N-1}$. When $I_{\text{SNP}} > \log_2 N + 5$, uniqueness exceeds $96.9\%$, demonstrating why even $30\text{–}50$ common SNPs suffice for near-certain re-identification.

## 3. Worked Example: Quasi-Identifiers vs. SNP Entropy

Consider a synthetic biobank table with $N = 1{,}000{,}000$ reference individuals ($\log_2(10^6) = 19.932$ bits required for unique identification):

1. **$k$-Anonymity and $\ell$-Diversity audit:** Suppose quasi-identifier class $E_1$ (`Age 40-49, Sex F, Region North`) holds $12$ participants, of whom $12$ have variant status `BRCA_neg`, whereas class $E_2$ (`Age 50-59, Sex M, Region East`) holds $4$ participants with $2$ `Variant_A`, $1$ `Variant_B`, and $1$ `Variant_C`. Even though overall minimum class size is $k = 4$, class $E_1$ has distinct $\ell = 1$ diversity—an adversary who knows a woman in her 40s from North is in the cohort immediately learns her variant status with certainty ($100\%$ homogeneity leak).
2. **SNP panel entropy:** Suppose $25$ independent SNPs each happen to have heterozygous genotype probability $p_j = 0.40$:
   $$P_{\text{match}} = (0.40)^{25} = 1.1259 \times 10^{-10}, \qquad I_{\text{SNP}} = -25 \log_2(0.40) = 33.048\text{ bits}.$$
   Because $33.048\text{ bits} \gg 19.932\text{ bits}$, the collision probability among $N = 10^6$ individuals is:
   $$P_{\text{collision}} \approx 999{,}999 \times 1.1259 \times 10^{-10} = 1.126 \times 10^{-4},$$
   meaning the 25-SNP profile is unique with probability $99.989\%$.

## 4. Model Assumptions and Scope Boundaries

Multi-locus independence ignores linkage disequilibrium across nearby SNPs (which lowers effective entropy per correlated SNP) and ignores close relatives (who share far higher identity-by-descent probabilities). $k$-anonymity and $\ell$-diversity protect against static table linkage but remain vulnerable to composition across multiple releases or auxiliary background knowledge. All tables and allele counts are synthetic; legal HIPAA/GDPR compliance determinations are excluded from this course.
