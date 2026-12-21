# Differential Privacy and Biobank Utility-Privacy Trade-Offs

**Course:** Bioethics in Regenerative and Translational Science (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no production cryptographic certification, EHR deployment claims, or regulatory compliance guarantees.

## 1. Summary Statistics Are Not Automatically Private

Biomedical consortia frequently publish aggregate minor allele frequencies (MAFs) or summary GWAS $z$-scores without releasing individual genotypes. Yet **membership inference and reconstruction attacks** (including Homer-style likelihood-ratio tests) demonstrate that comparing an individual's genotype against thousands of published allele frequencies reveals whether that individual belongs to a case cohort versus a reference cohort—a serious privacy breach when cohort membership itself discloses a sensitive phenotype.

**Differential privacy (DP)** provides a rigorous, adversarial-knowledge-independent mathematical guarantee. A randomized query mechanism $\mathcal{M}$ satisfies **$\varepsilon$-differential privacy** if for any two neighboring cohorts $D$ and $D'$ differing in at most one individual's record, and any measurable output set $S$:

$$P[\mathcal{M}(D) \in S] \le e^{\varepsilon}\,P[\mathcal{M}(D') \in S].$$

Here $\varepsilon > 0$ is the **privacy loss budget**: smaller $\varepsilon$ forces the output distributions with and without any single individual to overlap closely, limiting what any adversary—even one knowing every other person in the dataset—can infer about that single individual.

## 2. First-Principles Formal Derivation: Laplace Mechanism Proof, Posterior Odds Bound, and Composition Laws

### 2.1 First-Principles Proof of the Laplace Mechanism and Bayesian Membership Bounds

For a deterministic real-valued statistic $f(D)$ (such as a cohort allele frequency or proportion), its **global $\ell_1$-sensitivity** $\Delta f$ is the maximum change caused by replacing one individual's record (bounded-neighborhood convention):

$$\Delta f = \max_{D \sim D'} |f(D) - f(D')|.$$

For a minor allele frequency computed over $n$ diploid individuals ($2n$ chromosomes), replacing one individual alters at most $2$ allele copies out of $2n$, giving $\Delta f = \frac{2}{2n} = \frac{1}{n}$ (likewise for a binary phenotype proportion over fixed cohort size $n$, replacing one participant shifts the proportion by at most $1/n$).

The **Laplace mechanism** perturbs $f(D)$ with zero-mean noise $\eta \sim \text{Lap}(b)$ having probability density $p_\eta(z) = \frac{1}{2b}\exp\!\left(-\frac{|z|}{b}\right)$ and scale parameter $b = \Delta f / \varepsilon$:

$$\mathcal{M}(D) = f(D) + \text{Lap}\!\left(\frac{\Delta f}{\varepsilon}\right).$$

To prove $\mathcal{M}$ satisfies $\varepsilon$-DP from first principles, form the density ratio at any realized output $y \in \mathbb{R}$ for neighboring cohorts $D \sim D'$:

$$\frac{p_Y(y \mid D)}{p_Y(y \mid D')} = \frac{\frac{1}{2b}\exp\!\left(-|y - f(D)| / b\right)}{\frac{1}{2b}\exp\!\left(-|y - f(D')| / b\right)} = \exp\!\left(\frac{|y - f(D')| - |y - f(D)|}{b}\right).$$

Applying the reverse triangle inequality $|y - f(D')| - |y - f(D)| \le |f(D) - f(D')| \le \Delta f$ and substituting $b = \Delta f / \varepsilon$ yields:

$$\frac{p_Y(y \mid D)}{p_Y(y \mid D')} \le \exp\!\left(\frac{\Delta f}{b}\right) = e^{\varepsilon}.$$

Integrating over any measurable set $S$ proves $P[\mathcal{M}(D) \in S] \le e^{\varepsilon} P[\mathcal{M}(D') \in S]$ identically. Moreover, **post-processing immunity** holds automatically: for any data-independent transformation $g$ (such as clipping a noisy frequency to $[0, 1]$), $P[g(\mathcal{M}(D)) \in T] = P[\mathcal{M}(D) \in g^{-1}(T)] \le e^\varepsilon P[g(\mathcal{M}(D')) \in T]$, so downstream analysis cannot weaken $\varepsilon$.

What does $\varepsilon$ mean operationally for an adversary trying to infer whether a target individual belongs to a sensitive case cohort? Suppose the adversary holds prior probability $\pi \in (0, 1)$ that the target is in $D$ versus absent ($D'$). Applying Bayes' rule to any observed release $y$:

$$\frac{P(\text{in} \mid y)}{P(\text{out} \mid y)} = \frac{p_Y(y \mid D)}{p_Y(y \mid D')}\,\frac{\pi}{1 - \pi} \le e^{\varepsilon}\,\frac{\pi}{1 - \pi}.$$

Solving for the posterior membership probability yields the exact **$\varepsilon$-DP Bayesian risk ceiling**:

$$P(\text{in} \mid y) \le \frac{e^{\varepsilon}\,\pi}{e^{\varepsilon}\,\pi + (1 - \pi)}.$$

At neutral prior $\pi = 0.50$, this simplifies to the logistic bound $P_{\max}(\text{in} \mid y) = \frac{1}{1 + e^{-\varepsilon}}$. Thus $\varepsilon = 0.50$ caps adversarial membership confidence at $62.25\%$, $\varepsilon = 1.00$ caps it at $73.11\%$, and an undisciplined $\varepsilon = 5.00$ lets posterior confidence climb to $99.33\%$—effectively voiding practical protection!

Because $\text{Var}(\text{Lap}(b)) = \int_{-\infty}^{\infty} z^2 \frac{1}{2b} e^{-|z|/b}\,dz = 2b^2$, the **noise standard deviation** is:

$$\sigma_{\text{DP}} = \sqrt{2}\,b = \frac{\sqrt{2}\,\Delta f}{\varepsilon} = \frac{\sqrt{2}}{n\,\varepsilon} \qquad (\Delta f = 1/n).$$

Scientific utility measured by Signal-to-Noise Ratio $\text{SNR} = f(D) / \sigma_{\text{DP}}$ scales jointly with allele frequency, cohort size, and privacy budget:

$$\text{SNR} = \frac{p_{\text{MAF}}\,n\,\varepsilon}{\sqrt{2}} \quad \Longrightarrow \quad n_{\min} = \frac{\sqrt{2}\,\text{SNR}_{\min}}{p_{\text{MAF}}\,\varepsilon}.$$

This inverse scaling exposes a sharp **privacy-equity coupling**: measuring a rare variant ($p_{\text{MAF}} = 0.01$) at $\text{SNR} \ge 10$ and $\varepsilon = 0.50$ demands $n_{\min} \ge 2{,}829$ participants, whereas a common variant ($p_{\text{MAF}} = 0.10$) needs only $n_{\min} \ge 283$.

### 2.2 Approximate $(\varepsilon, \delta)$-DP, Sequential Composition, and Advanced $\sqrt{k}$ Scaling

Repeatedly querying the same biobank leaks cumulative information. Under **basic sequential composition**, executing $k$ independent mechanisms $\mathcal{M}_1, \dots, \mathcal{M}_k$ satisfying $\varepsilon_1, \dots, \varepsilon_k$-DP yields joint output densities whose likelihood ratios multiply across queries:

$$\prod_{j=1}^{k} \frac{p_j(y_j \mid D)}{p_j(y_j \mid D')} \le \prod_{j=1}^{k} e^{\varepsilon_j} = \exp\!\left(\sum_{j=1}^{k} \varepsilon_j\right) \quad \Longrightarrow \quad \varepsilon_{\text{tot}} = \sum_{j=1}^{k} \varepsilon_j.$$

For $k$ equal queries at $\varepsilon_q$, pure privacy loss grows linearly ($\varepsilon_{\text{tot}} = k\,\varepsilon_q$), so holding fixed total budget $\varepsilon_{\text{tot}}$ forces per-query $\varepsilon_q = \varepsilon_{\text{tot}} / k$, inflating Laplace noise linearly with query count ($\sigma_{\text{DP}} \propto k / (n\,\varepsilon_{\text{tot}})$).

To soften multi-query utility collapse across large genomic panels, biobanks often adopt **approximate $(\varepsilon, \delta)$-differential privacy**:

$$P[\mathcal{M}(D) \in S] \le e^{\varepsilon}\,P[\mathcal{M}(D') \in S] + \delta,$$

where failure slack $\delta$ must remain cryptographically negligible ($\delta \ll 1/n$, preventing blatant release of a single record). Under **Dwork–Rothblum–Vadhan advanced composition**, $k$ independent $\varepsilon_q$-DP queries satisfy $(\varepsilon_{\text{adv}}, \delta')$-DP for any $\delta' \in (0, 1)$ with:

$$\varepsilon_{\text{adv}} = \sqrt{2\,k\,\ln(1 / \delta')}\,\varepsilon_q + k\,\varepsilon_q\,(e^{\varepsilon_q} - 1).$$

When $k$ is large and $\varepsilon_q$ is small ($\varepsilon_q \ll 1$), $e^{\varepsilon_q} - 1 \approx \varepsilon_q$, so $\varepsilon_{\text{adv}}$ scales as $\mathcal{O}(\sqrt{k}\,\varepsilon_q)$ rather than $\mathcal{O}(k\,\varepsilon_q)$—enabling tighter noise scaling $\sigma_{\text{DP}} \propto \sqrt{k} / n$ at the cost of non-zero tail failure slack $\delta'$.

## 3. Quantitative Scaling and Regime Comparison

The table compares privacy-utility trade-offs for releasing an allele frequency $p_{\text{MAF}} = 0.080$ across varying cohort sizes $n$, per-query budgets $\varepsilon_q$, and query counts $k$ (advanced composition evaluated at $\delta' = 10^{-5}$, where $\sqrt{2\ln(1/\delta')} = 4.7985$):

| Synthetic Biobank Regime | Cohort $n$ & Queries $k$ | Per-Query $\varepsilon_q$ | Basic $\varepsilon_{\text{tot}}$ vs. Adv. $\varepsilon_{\text{adv}}$ | Max Membership Posterior ($\pi = 0.50$, basic) | Single-Query $\sigma_{\text{DP}}$ & $\text{SNR}$ | Governance Interpretation |
| --- | --- | ---: | --- | ---: | --- | --- |
| Strict large cohort (single release) | $n = 2{,}000,\ k = 1$ | $0.50$ | $0.50$ (exact pure) | $0.622$ | $1.414 \times 10^{-3}$, $\text{SNR} = 56.6$ | Strong privacy + high common-variant utility |
| Small underrepresented cohort | $n = 80,\ k = 1$ | $0.50$ | $0.50$ (exact pure) | $0.622$ | $3.536 \times 10^{-2}$, $\text{SNR} = 2.26$ | Utility collapses; rare alleles unreadable |
| Moderate multi-query dashboard | $n = 2{,}000,\ k = 6$ | $0.25$ | $1.50$ vs. $3.37$ (basic tighter) | $0.818$ | $2.828 \times 10^{-3}$, $\text{SNR} = 28.3$ | Basic composition beats advanced for small $k$ |
| High-throughput GWAS summary ($k = 100$) | $n = 10{,}000,\ k = 100$ | $0.05$ | $5.00$ vs. $2.66$ (adv. tighter) | $0.993$ (basic) vs. $0.934$ (adv.) | $2.828 \times 10^{-3}$, $\text{SNR} = 28.3$ | Advanced $\sqrt{k}$ accounting saves $47\%$ budget |
| Uncapped repeated querying | $n = 2{,}000,\ k = 40$ | $0.25$ | $10.00$ vs. $10.43$ | $> 0.9999$ | $2.828 \times 10^{-3}$ | Privacy budget exhausted; membership exposed |

Notice an essential mathematical crossover: for small $k$ (e.g., $k = 6$), linear basic composition ($\varepsilon_{\text{tot}} = 1.50$) is actually *tighter* than the asymptotic advanced formula; advanced composition only pays off once $k$ becomes large ($k \gtrsim 25\text{–}100$) and $\varepsilon_q$ is small!

## 4. Worked Example: Allele-Frequency Noise, Small-Cohort Collapse, and Budget Composition

Consider a synthetic biobank cohort of $n = 2{,}000$ participants releasing a minor allele frequency $p_{\text{MAF}} = 0.080$ with sensitivity $\Delta f = 1/n = 5.00 \times 10^{-4}$ per query:

1. **Single-query Laplace noise and SNR at $\varepsilon_q = 0.50$:**
   $$b = \frac{5.00 \times 10^{-4}}{0.50} = 1.00 \times 10^{-3}, \qquad \sigma_{\text{DP}} = \sqrt{2}(1.00 \times 10^{-3}) = 1.4142 \times 10^{-3}.$$
   Signal-to-noise ratio is $\text{SNR} = 0.080 / (1.4142 \times 10^{-3}) = 56.57$, so the noisy release preserves scientific precision for common variants while capping an adversary's posterior membership confidence (from $\pi = 0.50$) at $1 / (1 + e^{-0.50}) = 0.6225$ ($62.25\%$).
2. **Small-cohort breakdown ($n = 80$, same $\varepsilon_q = 0.50$):**
   $$\sigma_{\text{DP}} = \frac{\sqrt{2}}{80 \times 0.50} = 0.03536, \qquad \text{SNR} = \frac{0.080}{0.03536} = 2.26.$$
   Shrinking cohort size $25$-fold inflates Laplace noise $25$-fold, demonstrating why rare-disease or underrepresented cohorts suffer disproportionately from uniform $\varepsilon$ ceilings unless sample recruitment expands.
3. **Sequential composition and posterior drift:** Running $k = 6$ independent queries at $\varepsilon_q = 0.25$ consumes total pure budget $\varepsilon_{\text{tot}} = 6 \times 0.25 = 1.50$, raising the worst-case membership posterior ceiling (from $\pi = 0.50$) from $56.22\%$ (after one query) to $1 / (1 + e^{-1.50}) = 81.76\%$ after six queries.

## 5. Model Breakdown and Governance Confounders

Standard $\varepsilon$-DP equations rely on assumptions that can silently fail in biomedical data platforms:

- **Familial and pedigree correlation (group privacy):** Global sensitivity $\Delta f = 1/n$ assumes unrelated participants. When $c$ closely related family members share a rare variant inside the same cohort, changing one family alters $c$ records simultaneously, multiplying effective privacy loss from $\varepsilon$ to $c\,\varepsilon$ (**group privacy degradation**).
- **Floating-point side channels and data-dependent preprocessing:** Naively sampling continuous Laplace noise with IEEE-754 rounding or performing unbudgeted outlier clipping, imputation, or model-selection steps *before* adding noise leaks private information outside the formal $\varepsilon$ ledger.
- **Hidden exploratory queries ("budget laundering"):** Publishing only the final model's $\varepsilon$ while omitting dozens of preliminary exploratory data checks understates true $\varepsilon_{\text{tot}}$—analogous to undisclosed $p$-hacking in Module 4.
- **Disparate utility harm across minority strata:** Holding one global $\varepsilon$ across unequal subgroup sizes $n_A \gg n_B$ makes subgroup $B$'s summary statistics noisier by factor $n_A / n_B$, coupling strict privacy enforcement directly to downstream algorithmic unfairness.
- **Misinterpreting $\varepsilon$ as absolute harm immunity:** Differential privacy bounds *incremental* inference from participating in dataset $D$ rather than preventing general population-level scientific conclusions (e.g., if a study discovers a valid biomarker-disease correlation, that general biological fact still applies to everyone).

## 6. Scope Boundaries

All allele frequencies, sensitivities, Laplace standard deviations, composition totals, and posterior membership bounds above are synthetic analytical illustrations. Production cryptographic implementations, Rényi DP software certification, clinical EHR de-identification sign-off, and institutional IRB/HIPAA compliance determinations are strictly excluded from this course.
