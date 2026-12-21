# STR Authentication Scoring, Karyotype Mosaic Sensitivity, and Bayesian Mycoplasma PPV/NPV

**Course:** Cell-Culture and Stem-Cell Laboratory Concepts (partial version 0.2.0; unreviewed and formative-only). **Status:** original quantitative instructional reading using synthetic pedagogical models; provides no wet-lab assay recipe, bench SOP, clinical diagnostic accreditation, GMP cell-bank release certification, or therapeutic-product safety standard.

## 1. Conceptual Overview: Identity, Genomic Stability, and Sterility as Statistical Inference

Three foundational quality-control domains protect experimental interpretability in human cell and stem-cell work: genetic identity (Short Tandem Repeat [STR] authentication), chromosomal stability (G-banded metaphase karyotyping and complementary copy-number assays), and microbial/mycoplasma surveillance. Each assay is fundamentally probabilistic rather than binary: STR profiles can drift or mix, finite metaphase counts can miss emerging aneuploid subclones, and even highly specific mycoplasma PCR assays generate false alarms when screening low-prevalence banks.

This reading derives from first principles (1) symmetric Tanabe versus asymmetric Masters STR allele-sharing scores under dropout and cross-contamination mixtures, (2) exact binomial mosaicism detection probabilities and the Poisson "rule of $3/p$" sample-size bound, (3) exponential microbial detection lag below an assay limit of detection (LOD), and (4) Bayes' theorem predictive values ($\text{PPV}$, $\text{NPV}$, residual risk $P_{\text{res}}$) alongside likelihood-ratio odds updating across sequential orthogonal confirmation assays.

## 2. First-Principles Derivation: STR Similarity Metrics Under Dropout and Mixture

An autosomal STR profile records the set of distinct repeat-number allele calls $Q$ (cardinality $N_{\text{query}} = |Q|$) observed in a query sample across core loci and compares it against a verified reference profile $R$ ($N_{\text{ref}} = |R|$), sharing $N_{\text{shared}} = |Q \cap R|$ identical allele calls.

Under the ANSI/ATCC ASN-0002 conceptual standard, the symmetric **Tanabe** (Dice–Sørensen) similarity score normalizes shared alleles against the arithmetic mean of query and reference allele counts:

$$S_{\text{Tanabe}} = \frac{N_{\text{shared}}}{\frac{1}{2}(N_{\text{query}} + N_{\text{ref}})} = \frac{2\,N_{\text{shared}}}{N_{\text{query}} + N_{\text{ref}}}.$$

Compare $S_{\text{Tanabe}}$ against the two asymmetric **Masters** ratios, $M_{\text{query}} = N_{\text{shared}} / N_{\text{query}}$ and $M_{\text{ref}} = N_{\text{shared}} / N_{\text{ref}}$, in two common laboratory failure modes:
1. **Allelic dropout or loss of heterozygosity (LOH):** Suppose $Q \subset R$ loses $k$ reference alleles ($N_{\text{shared}} = N_{\text{query}} = N_{\text{ref}} - k$). Here $M_{\text{query}} = 1.00$ masks the loss, whereas $S_{\text{Tanabe}} = \frac{2(N_{\text{ref}} - k)}{2 N_{\text{ref}} - k} < 1$ penalizes the missing alleles.
2. **Cross-contamination mixture ($Q = R \cup R_{\text{contam}}$):** Suppose a contaminating cell line injects $k$ extra peaks while all reference alleles remain visible ($N_{\text{shared}} = N_{\text{ref}}$ and $N_{\text{query}} = N_{\text{ref}} + k$). Now $M_{\text{ref}} = 1.00$ masks the mixture completely, whereas $S_{\text{Tanabe}} = \frac{2 N_{\text{ref}}}{2 N_{\text{ref}} + k}$ declines monotonically as extra peaks accumulate (and three- or four-allele peaks at single autosomal loci immediately flag mixtures).

## 3. First-Principles Derivation: Binomial Karyotype Mosaicism Ceiling

Suppose a stem-cell culture contains an abnormal aneuploid subclone at true mitotic mosaic fraction $p \in (0, 1)$, and a cytogeneticist scores $n$ independent metaphase spreads drawn randomly from a large population ($N_{\text{cells}} \gg n$). The number of abnormal spreads $X$ follows $\text{Binomial}(n, p)$.

The probability of missing the abnormal clone in **all** $n$ spreads ($X = 0$) is $(1 - p)^n$, so the probability of detecting at least one abnormal metaphase ($X \ge 1$) is

$$P_{\text{detect}}(n, p) = 1 - P(X = 0) = 1 - (1 - p)^n.$$

To guarantee detection confidence at least $\alpha$ (equivalently, maximum tolerated false-negative miss probability $\alpha_{\text{miss}} = 1 - \alpha$), set $(1 - p)^n \le 1 - \alpha$. Taking natural logarithms—noting carefully that $\ln(1 - p) < 0$ reverses the inequality direction when dividing—gives the exact minimum spread count:

$$n \ln(1 - p) \le \ln(1 - \alpha) \implies n \ge \left\lceil \frac{\ln(1 - \alpha)}{\ln(1 - p)} \right\rceil.$$

For small mosaic fractions ($p \ll 1$), applying the first-order Mercator expansion $\ln(1 - p) \approx -p$ gives the useful mental benchmark

$$n \approx \frac{-\ln(1 - \alpha)}{p}.$$

At $95\%$ confidence ($\alpha = 0.95$, $-\ln(0.05) = 2.996 \approx 3$), this produces the classic **rule of $3/p$**: detecting $10\%$ mosaicism requires roughly $3 / 0.10 = 30$ spreads (exact: $29$), detecting $5\%$ mosaicism requires $\approx 60$ spreads (exact: $59$), and a standard $20$-spread screen achieves $95\%$ sensitivity only once mosaicism reaches $p_{\min} = 1 - 0.05^{1/20} = 13.9\%$.

## 4. First-Principles Derivation: Microbial Detection Lag and Bayesian Predictive Values

### 4.1 Exponential Contamination Detection Lag

Mollicutes (mycoplasma) lack cell walls, traverse $0.45\text{ }\mu\text{m}$ sterilizing membranes, and often proliferate silently to $10^6\text{–}10^8\text{ CFU/mL}$ without visible medium turbidity. If a newly introduced contaminant starts at low inoculum $C_0$ and grows exponentially with doubling time $t_d$, the lag time before its concentration crosses an analytical assay's limit of detection $C_{\text{LOD}}$ is

$$C(t_{\text{det}}) = C_0 \, 2^{t_{\text{det}} / t_d} = C_{\text{LOD}} \implies t_{\text{det}} = t_d \log_2\!\left(\frac{C_{\text{LOD}}}{C_0}\right).$$

For a slow-growing mycoplasma strain with $t_d = 6.0\text{ h}$ entering at $C_0 = 10\text{ CFU/mL}$ relative to an assay $C_{\text{LOD}} = 1.0 \times 10^4\text{ CFU/mL}$ ($10^3$-fold gap, $\log_2(1000) = 9.97$ doublings), the culture tests falsely negative for $t_{\text{det}} \approx 60\text{ h}$ ($2.5\text{ days}$) even with a sensitive assay.

### 4.2 Exact Bayes Predictive Values and Sequential Orthogonal Odds Updating

Let event $D^+$ denote true contamination (prior cohort prevalence $\pi = P(D^+)$), $D^-$ denote a clean culture ($P(D^-) = 1 - \pi$), and $+ / -$ denote assay results with analytical sensitivity $\text{Se} = P(+ \mid D^+)$ and specificity $\text{Sp} = P(- \mid D^-)$. By the law of total probability, $P(+) = \text{Se}\,\pi + (1 - \text{Sp})(1 - \pi)$ and $P(-) = (1 - \text{Se})\pi + \text{Sp}(1 - \pi)$. Applying Bayes' theorem yields the **Positive Predictive Value** ($\text{PPV}$), **Negative Predictive Value** ($\text{NPV}$), and post-negative **residual contamination risk** $P_{\text{res}} = 1 - \text{NPV}$:

$$\text{PPV} = P(D^+ \mid +) = \frac{\text{Se}\,\pi}{\text{Se}\,\pi + (1 - \text{Sp})(1 - \pi)}, \qquad P_{\text{res}} = P(D^+ \mid -) = \frac{(1 - \text{Se})\pi}{(1 - \text{Se})\pi + \text{Sp}(1 - \pi)}.$$

Dividing $P(D^+ \mid +)$ by $P(D^- \mid +)$ converts Bayes' theorem into compact **likelihood-ratio odds form**:

$$\text{Odds}_{\text{post}} = \frac{P(D^+ \mid +)}{P(D^- \mid +)} = \left(\frac{\text{Se}}{1 - \text{Sp}}\right) \frac{\pi}{1 - \pi} = \text{LR}_+ \cdot \text{Odds}_{\text{prior}}, \qquad \text{LR}_+ = \frac{\text{Se}}{1 - \text{Sp}}, \quad \text{LR}_- = \frac{1 - \text{Se}}{\text{Sp}}.$$

When a low-prevalence positive screen triggers quarantine plus an **independent orthogonal confirmation assay** (for example, pairing PCR against an enzymatic luminescence or culture assay with conditionally independent errors), the posterior odds after two positive screens multiply directly:

$$\text{Odds}_2 = \text{LR}_{+,1} \cdot \text{LR}_{+,2} \cdot \frac{\pi_0}{1 - \pi_0}, \qquad \text{PPV}_2 = \frac{\text{Odds}_2}{1 + \text{Odds}_2}.$$

Thus, while one unconfirmed positive at $\pi_0 = 1\%$ may be more likely a false alarm than true infection, a second independent orthogonal positive pushes posterior certainty above $98.9\%$.

## 5. Quantitative Scaling and Regime Comparison

The table below pairs mosaic karyotype sensitivity across $n = 20$ spreads with single-test Bayesian mycoplasma predictive values ($\text{Se} = 0.960$, $\text{Sp} = 0.990$, $\text{LR}_+ = 96.0$).

| Mosaic fraction $p$ | $P_{\text{detect}}$ ($n = 20$) | $n_{\text{req}}$ ($95\%$ conf.) | Mycoplasma prior $\pi$ | Single-test $\text{PPV}$ | Residual risk $P_{\text{res}} = 1 - \text{NPV}$ |
| --- | --- | --- | --- | --- | --- |
| $1.0\%$ | $18.2\%$ | $299$ | $0.2\%$ | $16.1\%$ | $8.10 \times 10^{-5}$ |
| $5.0\%$ | $64.2\%$ | $59$ | $1.0\%$ | $49.2\%$ | $4.08 \times 10^{-4}$ |
| $10.0\%$ | $87.8\%$ | $29$ | $2.0\%$ | $66.2\%$ | $8.24 \times 10^{-4}$ |
| $12.0\%$ | $92.2\%$ | $24$ | $5.0\%$ | $83.5\%$ | $2.12 \times 10^{-3}$ |
| $13.9\%$ | $95.0\%$ | $20$ | $15.0\%$ | $94.4\%$ | $7.08 \times 10^{-3}$ |
| $25.0\%$ | $99.7\%$ | $11$ | $40.0\%$ | $98.5\%$ | $2.62 \times 10^{-2}$ |

Notice both statistical traps side by side: routine $20$-spread karyotyping misses $5\%$ mosaicism over one-third of the time, while routine mycoplasma screening at $1\%$ prevalence yields more false positives than true positives ($\text{PPV} = 49.2\%$) until confirmed orthogonally.

## 6. Worked Example: Multi-Assay Stem-Cell QC Audit

1. **Single-test vs. serial orthogonal mycoplasma $\text{PPV}$:** With $\text{Se} = 0.960$ and $\text{Sp} = 0.990$, at $\pi = 0.020$, $\text{PPV} = \frac{0.960(0.020)}{0.960(0.020) + 0.010(0.980)} = 0.6621$ (and $0.9443$ at $\pi = 0.150$). Starting from $\pi_0 = 0.010$ ($\text{Odds}_0 = 1/99$), a first positive yields $\text{PPV}_1 = 0.4923$; adding an independent orthogonal second positive ($\text{LR}_+ = 96.0$) gives $\text{Odds}_2 = 96^2 / 99 = 93.09$ and $\text{PPV}_2 = 93.09 / 94.09 = 0.9894$.
2. **Tanabe STR score:** Sharing $N_{\text{shared}} = 22$ alleles between $N_{\text{query}} = 25$ and $N_{\text{ref}} = 27$ gives $S_{\text{Tanabe}} = 44 / 52 = 0.8462$.
3. **Karyotype sample size:** Detecting $p = 0.10$ mosaicism at $95\%$ confidence requires $n = \lceil \ln(0.05) / \ln(0.90) \rceil = \lceil 28.43 \rceil = 29$ spreads, while $20$ spreads detect $p = 0.12$ with probability $1 - 0.88^{20} = 92.24\%$.

## 7. Model Breakdown and Experimental Confounders

Probabilistic QC models fail when biological or analytical dependencies break their assumptions:
- **Sub-microscopic genomic variants:** G-banded metaphase karyotyping resolves large numerical aneuploidies and structural rearrangements ($\gtrsim 5\text{–}10\text{ Mb}$) but cannot detect recurrent sub-karyotypic hPSC copy-number gains (such as chr20q11.21 *BCL2L1* amplifications) or point mutations (*TP53*), which require SNP microarrays, digital PCR, or sequencing.
- **Mitotic selection bias:** Karyotyping samples only dividing cells arrested in metaphase; if an aneuploid clone cycles faster (or slower) than diploid cells, metaphase prevalence diverges from true interphase mosaicism.
- **PCR inhibition and antibiotic masking:** Sample carryover inhibitors depress analytical sensitivity $\text{Se}$ silently unless spiked internal amplification controls verify amplification, while prophylactic antibiotics can suppress mycoplasma below $C_{\text{LOD}}$ without eradicating infection.
- **Correlated repeat errors:** Repeating the exact same PCR kit on the same contaminated DNA extract violates conditional independence—multiplying $\text{LR}_+^2$ overestimates $\text{PPV}_2$ dramatically when systematic amplicon carryover drives both positives.
- **Scope boundary:** All STR profiles, mosaic fractions, and Bayesian priors are synthetic pedagogical models. Nothing in this reading constitutes a wet-lab testing recipe, bench SOP, clinical diagnostic guideline, GMP cell-bank release certification, or regulatory biologics submission standard.
