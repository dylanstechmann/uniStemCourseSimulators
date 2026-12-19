# STR Authentication Scoring, Karyotype Mosaic Sensitivity, and Bayesian Mycoplasma PPV/NPV

**Course:** Cell-Culture and Stem-Cell Laboratory Concepts (partial version 0.1.0; unreviewed and formative-only). **Status:** original quantitative instructional reading; provides no diagnostic accreditation or cell-bank release certification.

## 1. Tanabe/Masters STR Allele-Sharing Metrics

Short tandem repeat (STR) profiling authenticates human cell lines against reference genotypes by comparing observed repeat allele designations across core autosomal loci plus Amelogenin. Under the ANSI/ATCC ASN-0002 conceptual framework, the widely used **Tanabe** similarity score normalizes twice the number of shared distinct allele calls $N_{\text{shared}}$ by the sum of query and reference allele counts:

$$S_{\text{Tanabe}} = \frac{2\,N_{\text{shared}}}{N_{\text{query}} + N_{\text{ref}}}.$$

Unlike simple locus-overlap counts, $S_{\text{Tanabe}}$ penalizes both missing alleles (allelic dropout or loss of heterozygosity) and extra peaks ($N_{\text{query}} > N_{\text{ref}}$ caused by cross-contamination mixtures). Note that matching a reference profile confirms only genetic identity relative to that record; it cannot detect mycoplasma infection, genomic copy-number gains, or a mislabeled historical reference.

## 2. Binomial Sensitivity for Mosaic Karyotype Screening

G-banded metaphase karyotyping inspects a small sample of $n$ mitotic spreads from a culture containing an abnormal subclone at true mosaic fraction $p$. Assuming independent random sampling without replacement from a large population, the probability of missing the abnormal clone in every single spread is $(1 - p)^n$, giving detection probability

$$P_{\text{detect}} = 1 - (1 - p)^n.$$

Solving for the minimum number of spreads $n$ required to reach target confidence $\alpha$ (e.g., $95\%$) at mosaic prevalence $p$ yields

$$n \ge \left\lceil \frac{\ln(1 - \alpha)}{\ln(1 - p)} \right\rceil.$$

Routine $20$-spread counts therefore achieve $95\%$ sensitivity only for mosaic fractions above roughly $14\%$; low-level emerging aneuploidies ($p = 0.05$) frequently pass a $20$-spread check undetected ($P_{\text{detect}} = 64.2\%$).

## 3. Bayesian Mycoplasma Predictive Values (PPV and NPV)

Mollicutes (mycoplasma) lack rigid cell walls, pass standard $0.45\text{ }\mu\text{m}$ filters, and often grow to $10^6\text{–}10^8\text{ CFU/mL}$ without visible turbidity. Suppose a nucleic-acid amplification assay has analytical sensitivity $\text{Se} = P(+ \mid D^+)$ and specificity $\text{Sp} = P(- \mid D^-)$ in a laboratory cohort with prior contamination prevalence $\pi$. By Bayes' theorem, the positive predictive value ($\text{PPV}$) and negative predictive value ($\text{NPV}$) depend nonlinearly on $\pi$:

$$\text{PPV} = \frac{\text{Se}\,\pi}{\text{Se}\,\pi + (1 - \text{Sp})(1 - \pi)}, \qquad \text{NPV} = \frac{\text{Sp}\,(1 - \pi)}{\text{Sp}\,(1 - \pi) + (1 - \text{Se})\pi}.$$

Thus, even with $\text{Sp} = 99.0\%$, testing a clean routine bank at $\pi = 0.020$ produces $\text{PPV} = 66.2\%$—meaning roughly one-third of unconfirmed positive screens can be false positives (requiring quarantine plus orthogonal confirmation), whereas residual false-negative risk $1 - \text{NPV}$ escalates sharply when $\pi$ is high or PCR inhibitors suppress amplification.

## 4. Worked Example: Multi-Assay Stem-Cell QC Metrics

1. **Mycoplasma Bayes PPV:** At $\text{Se} = 0.960$, $\text{Sp} = 0.990$, and $\pi = 0.020$, $\text{PPV} = \frac{0.960(0.020)}{0.960(0.020) + 0.010(0.980)} = 0.6621$. At $\pi = 0.150$, $\text{PPV}$ climbs to $0.9443$.
2. **Tanabe STR score:** Sharing $22$ alleles between a $25$-allele query and $27$-allele reference gives $S_{\text{Tanabe}} = \frac{44}{52} = 0.8462$.
3. **Karyotype sample size:** Detecting $p = 0.10$ mosaicism with $\alpha = 0.95$ confidence requires $n = \lceil\ln(0.05)/\ln(0.90)\rceil = \lceil 28.43\rceil = 29$ spreads.

## 5. Model Assumptions and Scope Boundaries

Binomial karyotype bounds assume equal mitotic arrest efficiency for diploid and aneuploid cells; if aneuploid clones divide faster, apparent mosaicism can diverge from interphase prevalence. Bayesian PPV assumes valid positive, negative, and internal amplification controls. All numbers are synthetic educational benchmarks.
