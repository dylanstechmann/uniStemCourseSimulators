# Differential Privacy and Biobank Utility-Privacy Trade-Offs

**Course:** Bioethics in Regenerative and Translational Science (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no production cryptographic certification, EHR deployment claims, or regulatory compliance guarantees.

## 1. Summary Statistics Are Not Automatically Private

Biomedical consortia frequently publish aggregate minor allele frequencies (MAFs) or summary GWAS $z$-scores without releasing individual genotypes. Yet **membership inference and reconstruction attacks** demonstrate that comparing an individual's genotype against thousands of published allele frequencies reveals whether that individual belongs to a case cohort versus a reference cohort—a serious privacy breach when cohort membership itself discloses a sensitive phenotype.

**Differential privacy (DP)** provides a rigorous, adversarial-knowledge-independent mathematical guarantee. A randomized query mechanism $\mathcal{M}$ satisfies **$\varepsilon$-differential privacy** if for any two neighboring cohorts $D$ and $D'$ differing in at most one individual's record, and any measurable output set $S$:

$$P[\mathcal{M}(D) \in S] \le e^{\varepsilon}\,P[\mathcal{M}(D') \in S].$$

Here $\varepsilon > 0$ is the **privacy loss budget**: smaller $\varepsilon$ forces the output distributions with and without any single individual to overlap closely, limiting what any adversary—even one knowing every other person in the dataset—can infer about that single individual.

## 2. Laplace Mechanism, Sensitivity, and Sequential Composition

For a deterministic real-valued statistic $f(D)$ (such as a cohort allele frequency or proportion), its **global $\ell_1$-sensitivity** $\Delta f$ is the maximum change caused by adding, removing, or replacing one individual:

$$\Delta f = \max_{D \sim D'} |f(D) - f(D')|.$$

For an allele frequency computed over $n$ diploid individuals ($2n$ chromosomes) under bounded-replace neighborhood (changing one individual alters at most $2$ allele copies out of $2n$), $\Delta f = \frac{2}{2n} = \frac{1}{n}$ (or $\frac{1}{2n}$ for haploid counts; under add/remove of a binary indicator proportion over fixed denominator $n$, $\Delta f = \frac{1}{n}$).

The **Laplace mechanism** adds zero-mean Laplace noise $\text{Lap}(b)$ with scale parameter $b = \Delta f / \varepsilon$:

$$\mathcal{M}(D) = f(D) + \text{Lap}\!\left(\frac{\Delta f}{\varepsilon}\right).$$

Because a $\text{Lap}(b)$ random variable has variance $\text{Var} = 2 b^2$, its **noise standard deviation** is:

$$\sigma_{\text{DP}} = \sqrt{2}\,b = \frac{\sqrt{2}\,\Delta f}{\varepsilon}.$$

When $\Delta f = 1/n$, $\sigma_{\text{DP}} = \frac{\sqrt{2}}{n\,\varepsilon}$. Consequently, **scientific utility**—measured by the Signal-to-Noise Ratio $\text{SNR} = f(D) / \sigma_{\text{DP}}$—scales linearly with both cohort size $n$ and privacy budget $\varepsilon$:

$$\text{SNR} = \frac{f(D)\,n\,\varepsilon}{\sqrt{2}}.$$

Under **sequential composition**, answering $k$ independent $\varepsilon_j$-DP queries on the same cohort yields cumulative privacy loss at most:

$$\varepsilon_{\text{tot}} = \sum_{j=1}^{k} \varepsilon_j.$$

This composition law creates a fundamental governance constraint: finite privacy budgets deplete across repeated exploratory queries, requiring pre-planned query allocation rather than unlimited ad-hoc querying.

## 3. Worked Example: Allele-Frequency Noise and Budget Composition

Consider a synthetic biobank cohort of $n = 2{,}000$ participants releasing a minor allele frequency $p_{\text{MAF}} = 0.080$ with sensitivity $\Delta f = 1/n = 5.00 \times 10^{-4}$ per query:

1. **Single-query Laplace noise at $\varepsilon_q = 0.50$:**
   $$b = \frac{5.00 \times 10^{-4}}{0.50} = 1.00 \times 10^{-3}, \qquad \sigma_{\text{DP}} = \sqrt{2}(1.00 \times 10^{-3}) = 1.414 \times 10^{-3}.$$
   Signal-to-noise ratio is $\text{SNR} = 0.080 / (1.414 \times 10^{-3}) = 56.57$, so noisy release preserves scientific accuracy for common variants while obscuring single-donor contribution.
2. **Small-cohort breakdown ($n = 80$, same $\varepsilon_q = 0.50$):**
   $\sigma_{\text{DP}} = \frac{\sqrt{2}}{80 \times 0.50} = 0.03536$, slashing SNR to $0.080 / 0.03536 = 2.26$—demonstrating why small rare-disease or underrepresented cohorts suffer disproportionately from privacy-preserving noise unless cohort sizes expand or $\varepsilon$ budgets are carefully managed.
3. **Sequential composition:** Running $k = 6$ queries at $\varepsilon_q = 0.25$ consumes $\varepsilon_{\text{tot}} = 6 \times 0.25 = 1.50$.

## 4. Model Assumptions and Scope Boundaries

Pure $\varepsilon$-DP composition sums linearly; advanced $(\varepsilon, \delta)$-DP or Rényi DP composition tightens multi-query bounds at the cost of a small failure probability $\delta > 0$. Sensitivity $\Delta f = 1/n$ assumes unrelated participants; familial relatedness in pedigree cohorts increases effective group sensitivity. All calculations are synthetic analytical illustrations; formal cryptographic implementation audits and clinical data-governance approvals are excluded.
