# Off-Target Editing Detection: Binomial Sequencing Sensitivity, UMI Collapsing, and Statistical Power

**Course:** Gene Therapy (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab viral-packaging protocol claims.

## 1. Binomial Detection Probability and Minimum Sequencing Depth

Targeted amplicon next-generation sequencing (NGS) screens nominated off-target genomic loci by counting variant-supporting reads $X$ out of $n$ independent aligned template molecules. Under independent sampling at a true off-target variant allele fraction (VAF) $p_{\text{true}}$ in an error-free assay, $X \sim \text{Binomial}(n, p_{\text{true}})$. The probability of detecting at least one variant molecule ($X \ge 1$) is:

$$P(X \ge 1 \mid n, p_{\text{true}}) = 1 - (1 - p_{\text{true}})^n.$$

To guarantee detection power $\gamma = 1 - \alpha$ (for example, $\gamma = 0.95$ when $\alpha = 0.05$) at a target sensitivity floor $p_{\min} = p_{\text{true}}$, solving $(1 - p_{\min})^n \le 1 - \gamma$ yields the exact minimum independent molecule depth:

$$n_{\min} = \left\lceil \frac{\ln(1 - \gamma)}{\ln(1 - p_{\min})} \right\rceil \approx \frac{-\ln(1 - \gamma)}{p_{\min}}.$$

At $\gamma = 0.95$ ($\alpha = 0.05$), $-\ln(0.05) = 2.9957 \approx 3.0$, generating the classic **rule of three**: observing $X = 0$ edited molecules among $n$ independent templates places an exact one-sided $95\%$ upper confidence bound on true off-target frequency of $p_{\text{upper},95} = 1 - 0.05^{1/n} \approx 3/n$. Consequently, $n = 300$ independent templates can only rule out $p_{\text{true}} \ge 1.0\%$, whereas ruling out $p_{\text{true}} \ge 0.1\%$ ($10^{-3}$) requires at least $n = 2{,}995$ independent molecules.

## 2. Background Error Floors, Statistical Contrast, and UMI Collapsing

Standard short-read NGS exhibits base-substitution and polymerase indel background error rate $p_{\text{err}}$ (commonly $0.05\%\text{–}0.2\%$, or $5 \times 10^{-4}\text{–}2 \times 10^{-3}$). Once $p_{\text{true}}$ approaches or falls below $p_{\text{err}}$, a naive $X \ge 1$ detection rule breaks down because untreated mock controls also generate variant reads. Contrasting a treated library $(X_t, n_t)$ against a matched untreated mock control $(X_c, n_c)$ under pooled null proportion $\hat{p} = (X_t + X_c)/(n_t + n_c)$ uses the two-proportion $Z$-statistic:

$$Z = \frac{\hat{p}_t - \hat{p}_c}{\sqrt{\hat{p}(1 - \hat{p})\left(\frac{1}{n_t} + \frac{1}{n_c}\right)}}.$$

Crucially, raw PCR-amplified sequencing reads $N_{\text{raw}}$ are **not** statistically independent genomic molecules: if each original template strand is tagged prior to PCR with a Unique Molecular Identifier (UMI) and amplified to mean family size $c_{\text{dup}}$, the effective number of independent sampled genomes is only $n_{\text{UMI}} = N_{\text{raw}} / c_{\text{dup}}$. Treating $N_{\text{raw}}$ as independent molecules falsely inflates $Z$ by $\sqrt{c_{\text{dup}}}$ and understates $p_{\text{upper},95}$ by $c_{\text{dup}}$-fold!

## 3. First-Principles Derivation: Binomial / Clopper–Pearson Depth, Duplex-UMI Error Suppression, and Benjamini–Hochberg FDR

### 3.1 Exact Binomial Power, Clopper–Pearson Confidence Bounds, and Small-$p$ Expansion

For $X \sim \text{Binomial}(n, p_{\min})$, the miss probability is $P(X = 0) = (1 - p_{\min})^n$. Requiring $1 - (1 - p_{\min})^n \ge \gamma$ is equivalent to $(1 - p_{\min})^n \le 1 - \gamma$. Taking natural logarithms—remembering $\ln(1 - p_{\min}) < 0$, which reverses the inequality direction—directly proves:

$$n\,\ln(1 - p_{\min}) \le \ln(1 - \gamma) \implies n \ge \frac{\ln(1 - \gamma)}{\ln(1 - p_{\min})}.$$

Expanding $\ln(1 - p_{\min}) = -p_{\min} - \frac{1}{2}p_{\min}^2 - \mathcal{O}(p_{\min}^3)$ gives the small-$p_{\min}$ asymptotic expansion:

$$n_{\min} = \frac{-\ln(1 - \gamma)}{p_{\min}}\left(1 - \frac{p_{\min}}{2} + \mathcal{O}(p_{\min}^2)\right).$$

For a general observed count $X = k \ge 0$ out of $n$ independent molecules, the exact one-sided $(1 - \alpha)$ **Clopper–Pearson upper confidence bound** $p_{\text{upper}}$ is defined by inverting the exact binomial lower tail:

$$\sum_{j=0}^{k} \binom{n}{j}\,p_{\text{upper}}^j\left(1 - p_{\text{upper}}\right)^{n - j} = \alpha.$$

Using the standard regularized incomplete beta identity $\sum_{j=0}^k \binom{n}{j} p^j (1 - p)^{n-j} = 1 - I_p(k + 1, n - k)$, the exact upper bound equals the $(1 - \alpha)$ quantile of the $\text{Beta}(k + 1, n - k)$ distribution. For the zero-event case $k = 0$, the sum collapses to a single term $(1 - p_{\text{upper}})^n = \alpha$, solving in closed form to $p_{\text{upper}} = 1 - \alpha^{1/n}$. Expanding $1 - \alpha^{1/n} = 1 - e^{(\ln\alpha)/n} \approx \frac{-\ln\alpha}{n}$ recovers the rule of three ($2.996/n$) at $\alpha = 0.05$ and the rule of $4.6$ ($4.605/n$) at $\alpha = 0.01$.

### 3.2 Background Error Floor vs. Duplex-UMI Quadratic Error Suppression

When background sequencing/damage error $p_c = p_{\text{err}} > 0$ cannot be ignored, distinguishing a true excess edit rate $\Delta = p_t - p_c > 0$ from mock noise requires $Z \ge Z_{\alpha}$ with statistical power $1 - \beta$ (normal quantile $Z_\beta$) across equal per-arm independent UMI counts $n_t = n_c = n_{\text{arm}}$. Equating signal $\Delta$ to $(Z_\alpha + Z_\beta)\,\text{SE}$ under pooled mean $\bar{p} = (p_t + p_c)/2$ gives the **error-floor contrast depth**:

$$\Delta = \left(Z_\alpha + Z_\beta\right)\sqrt{\bar{p}(1 - \bar{p})\,\frac{2}{n_{\text{arm}}}} \implies n_{\text{arm}} = \frac{2\,\bar{p}(1 - \bar{p})\left(Z_\alpha + Z_\beta\right)^2}{\Delta^2}.$$

Observe the devastating quadratic depth penalty imposed by background noise: whereas error-free detection scales only as $n_{\min} \propto 1/\Delta$, detecting a signal $\Delta \ll p_{\text{err}}$ buried inside error floor $p_{\text{err}}$ scales as $n_{\text{arm}} \propto p_{\text{err}} / \Delta^2$!

**Duplex UMI sequencing** overcomes this noise wall by ligating unique molecular tags to *both* complementary original strands (Watson and Crick) prior to PCR. Single-strand consensus collapses PCR duplicates down to the single-strand damage floor $p_{\text{ss}} \sim 10^{-4}\text{–}10^{-3}$; requiring an identical complementary substitution independently on both strands suppresses false positives quadratically across $3$ alternate bases:

$$p_{\text{err,duplex}} = \frac{1}{3}\,p_{\text{ss}}^2.$$

At $p_{\text{ss}} = 3.0 \times 10^{-4}$, duplex consensus lowers the error floor to $3.0 \times 10^{-8}$, restoring $1/\Delta$ scaling down to ultra-rare VAFs.

### 3.3 Multiple-Loci Screening: Bonferroni vs. Benjamini–Hochberg FDR Control

Panels routinely interrogate $M = 50\text{–}500$ candidate off-target loci simultaneously; testing at nominal $\alpha = 0.05$ yields $M\alpha$ expected false positives. Two standard corrections manage multiplicity:

1. **Bonferroni FWER control:** Setting $\alpha_{\text{loc}} = \alpha / M$ bounds $P(\text{any false positive}) \le \alpha$ by Boole's union bound, at the cost of higher $Z_{\alpha/M}$ and larger $n_{\text{arm}}$.
2. **Benjamini–Hochberg (BH) FDR control:** Ordering locus $p$-values $p_{(1)} \le \dots \le p_{(M)}$ and rejecting $1, \dots, k^*$ up to the largest $k$ satisfying the linear step-up threshold controls expected false-discovery proportion $\mathbb{E}[V/\max(R,1)] \le q$:
   $$p_{(k)} \le \frac{k}{M}\,q, \qquad q_{(k)} = \min_{j \ge k}\left[\min\!\left(1,\,\frac{M}{j}\,p_{(j)}\right)\right].$$
   BH matches Bonferroni at $k = 1$ ($q/M$) but scales linearly with $k$, retaining far higher power across multi-locus panels.

## 4. Worked Example: Synthetic Depth Sizing, UMI Collapsing, and Multi-Loci Contrast

Consider three synthetic off-target screening calculations: (a) error-free $95\%$ power for $p_{\min} = 0.0015$; (b) UMI collapsing of $N_{\text{raw}} = 24{,}000$ reads at $c_{\text{dup}} = 8.0$ with $0$ variant families; and (c) multi-loci background-error contrast across $M = 50$ loci ($p_c = 0.0020$, $p_t = 0.0050$, Bonferroni two-sided $\alpha = 0.05 \implies \alpha_{\text{loc}} = 0.001$, $Z_{\alpha} = 3.291$, $80\%$ power $Z_\beta = 0.842$).

1. **Error-free minimum independent depth ($95\%$ power, $p_{\min} = 0.0015$):**
   $$n_{\min} = \frac{\ln(0.05)}{\ln(1 - 0.0015)} = \frac{-2.99573}{-0.0015011} = 1995.7 \implies 1{,}996\text{ independent molecules}.$$
2. **UMI collapsing and exact Clopper–Pearson $95\%$ upper bound:**
   Effective independent count is $n_{\text{UMI}} = 24{,}000 / 8.0 = 3{,}000$. Exact upper bound is $p_{\text{upper},95} = 1 - 0.05^{1/3000} = 9.981 \times 10^{-4}$ ($0.0998\%$). Using raw reads $24{,}000$ would falsely report $1.248 \times 10^{-4}$—an $8$-fold anti-conservative error.
3. **Two-proportion contrast ($4{,}000$ UMI molecules/arm, $\hat{p}_t = 24/4000$, $\hat{p}_c = 6/4000$):**
   Pooled $\hat{p} = 30/8000 = 0.00375$, $\text{SE} = \sqrt{0.00375(0.99625)(2/4000)} = 1.3667 \times 10^{-3}$, yielding $Z = (0.0060 - 0.0015)/(1.3667 \times 10^{-3}) = 3.293$.
4. **Multi-loci error-floor sizing ($M = 50$ loci, $\bar{p} = 0.0035$, $\Delta = 0.0030$, $Z_\alpha = 3.291$, $Z_\beta = 0.842$):**
   $$n_{\text{arm}} = \frac{2\,(0.0035)(0.9965)\,(3.291 + 0.842)^2}{(0.0030)^2} = \frac{0.0069755 \times 17.0817}{9.0 \times 10^{-6}} = 13{,}239\text{ independent UMI molecules/arm}.$$
   Notice that background noise ($p_c = 0.20\%$) plus $50$-locus multiplicity inflates required independent UMI depth more than $13$-fold over error-free single-locus sizing ($3/\Delta = 1{,}000$)!

## 5. Quantitative Scaling & Regime Comparison Table

| Off-Target NGS Statistical Regime | Controlling Parameter / Criterion | Scaling Law | Detection Sensitivity & Cost |
| --- | --- | --- | --- |
| Error-free binomial detection | $p_{\text{err}} \ll p_{\min}$, power $\gamma$ | $n_{\min} = \lceil \ln(1-\gamma)/\ln(1-p_{\min}) \rceil \approx \frac{-\ln(1-\gamma)}{p_{\min}}$ | Linear $1/p_{\min}$ depth scaling; $3/p_{\min}$ at $95\%$ power |
| Zero-event Clopper–Pearson bound | $X = 0$ in $n_{\text{UMI}}$ molecules | $p_{\text{upper},1-\alpha} = 1 - \alpha^{1/n_{\text{UMI}}} \approx (-\ln\alpha)/n_{\text{UMI}}$ | Exact upper bound; raw reads anti-conservatively underestimate by $c_{\text{dup}}\times$ |
| Noise-limited two-arm contrast | $p_c = p_{\text{err}} \gtrsim \Delta$ | $n_{\text{arm}} = \frac{2\bar{p}(1-\bar{p})(Z_\alpha + Z_\beta)^2}{\Delta^2}$ | Quadratic $p_{\text{err}}/\Delta^2$ depth blow-up demands error suppression |
| Single-strand UMI consensus | Collapses PCR duplicates ($c_{\text{dup}}$) | Background floor $p_{\text{ss}} \sim 10^{-4}\text{–}10^{-3}$ | Removes PCR/sequencer noise but retains single-strand lesion damage |
| Duplex UMI consensus | Concordant Watson + Crick strands | $p_{\text{err,duplex}} = \frac{1}{3}\,p_{\text{ss}}^2 \sim 10^{-8}\text{–}10^{-6}$ | Eliminates background floor; restores $1/\Delta$ scaling for rare VAFs |
| Multi-loci panel ($M$ sites) | Bonferroni vs. Benjamini–Hochberg | $\alpha_{\text{loc}} = \alpha/M$ vs. $p_{(k)} \le (k/M) q$ | BH preserves superior power across $M = 50\text{–}500$ sites at controlled FDR |

## 6. Model Breakdown & Experimental Confounders

Binomial read statistics and symmetric error models break down under four experimental confounders:

1. **Large-deletion amplicon dropout:** CRISPR-induced kilobase deletions or chromosomal translocations eliminate one or both short-amplicon PCR primer sites, rendering edited alleles completely invisible to short-read amplicon NGS ($n_{\text{obs}}$ counts only intact/small-indel templates) and requiring orthogonal long-read or anchored-primer translocation assays.
2. **Sequence-context-dependent background error heterogeneity:** Homopolymer runs, GC-rich motifs, and cytosine-deamination hotspots exhibit locus-specific $p_{\text{err}}$ up to $10\times$ higher than genome-wide averages; pooling a single global error rate across loci inflates false positives on noisy loci and suppresses power on clean loci.
3. **UMI collisions, index hopping, and barcode errors:** When sequencing depth approaches UMI tag complexity or when PCR/sequencing errors mutate a UMI sequence by $1\text{ bp}$, distinct templates either merge spuriously (undercounting $n_{\text{UMI}}$) or split into phantom families (re-inflating $n_{\text{UMI}}$ and breaking independence unless directional edit-distance clustering is applied).
4. **Strict non-operational scope boundaries:** All read depths, error rates, UMI family sizes, and FDR thresholds are original synthetic statistical exercises; clinical off-target clearance specifications, human biopsy genomics, and FDA/EMA regulatory safety filings are strictly excluded.
