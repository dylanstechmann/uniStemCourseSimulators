# Bisulfite Sequencing & Array Beta/M-Value Statistics, Binomial Read-Depth Variance & Conversion-Error Bias

## Learning aims

Quantitative epigenomics depends entirely on transforming raw fluorescence intensities (methylation BeadChip microarrays) or cytosine-to-thymine alignment counts (whole-genome, reduced-representation, or targeted bisulfite sequencing) into unbiased, variance-calibrated methylation estimates. Two deceptively subtle statistical traps routinely corrupt downstream differential methylation and epigenetic clock studies: first, bounded methylation fractions ($\beta \in [0, 1]$) suffer severe variance compression near $0$ and $1$ (heteroscedasticity) alongside finite read-depth binomial sampling noise; second, incomplete sodium bisulfite conversion of unmethylated cytosines introduces systematic **upward** bias precisely at unmethylated CpG islands where biological differences are smallest. In this module we derive the offset-stabilized array $\beta$-value and logit $M$-value transformation, quantify binomial variance ratios and minimum read-depth bounds, derive exact algebraic de-biasing from unmethylated spike-in conversion controls, and examine chemical limitations including 5mC/5hmC indistinguishability.

## Physical readout principles: bead arrays versus bisulfite sequencing

Both major DNA methylation platforms begin with selective chemical or enzymatic deamination: treating denatured DNA with sodium bisulfite converts unmodified cytosine ($\mathrm{C}$) into uracil ($\mathrm{U}$, subsequently read as thymine $\mathrm{T}$ after amplification), whereas 5-methylcytosine (5mC) resists deamination and remains read as cytosine ($\mathrm{C}$).
- **Methylation microarrays (e.g., 450k / EPIC platforms):** Hybridize bisulfite-converted DNA onto probes measuring methylated signal intensity $M \ge 0$ and unmethylated signal intensity $U \ge 0$, returning an offset-stabilized continuous ratio $\beta \in [0, 1)$.
- **Bisulfite sequencing (WGBS / RRBS / targeted amplicon):** Counts $k$ methylated ($\mathrm{C}$) reads out of $N = k + u$ total aligned reads spanning a specific CpG site, returning the discrete empirical proportion $\hat{\beta} = k / N$.

While $\beta$-values offer direct intuitive interpretation as the fraction of methylated alleles in a sample ($0\%$ to $100\%$), raw $\beta$-values violate the homoscedastic Gaussian error assumptions of standard linear regression whenever CpGs span both extreme promoters ($\beta \approx 0.05$) and intermediate enhancers ($\beta \approx 0.50$).

## Derivation: Beta/M-value statistics, binomial read-depth variance, and conversion-error correction

### 1. Offset-stabilized $\beta$-value and logit $M$-value transformation

To prevent division-by-zero blowup when both $M$ and $U$ approach background noise on arrays, standard preprocessing introduces a positive stabilization offset $\alpha > 0$ (conventionally $\alpha = 100$ on Illumina bead intensities):

$$\begin{aligned}
\beta &= \frac{M}{M + U + \alpha}.
\end{aligned}$$

To map the bounded interval $(0, 1)$ onto the entire real line $(-\infty, +\infty)$ and stabilize variance across the methylation spectrum, Du and colleagues formalized the base-2 logit transformation known as the **$M$-value**:

$$\begin{aligned}
M_{\mathrm{val}} &= \log_2\!\left(\frac{\beta}{1 - \beta}\right).
\end{aligned}$$

At $\beta = 0.50$, $M_{\mathrm{val}} = 0$; hypermethylated sites ($\beta > 0.50$) map to positive $M_{\mathrm{val}}$ and hypomethylated sites ($\beta < 0.50$) map to negative $M_{\mathrm{val}}$. Notice the exact symmetry $M_{\mathrm{val}}(1 - \beta) = -M_{\mathrm{val}}(\beta)$. In differential methylation workflows, best practice conducts hypothesis testing and linear modeling on $M_{\mathrm{val}}$ (where residual variance is far more uniform) and reports biological effect sizes alongside $\Delta\beta$ for interpretability.

### 2. Binomial read-depth variance, heteroscedasticity ratio, and minimum depth

In bisulfite sequencing of a homogeneous sample with true methylated allele fraction $p$ covered by $N$ independent reads, the methylated read count follows $K \sim \mathrm{Binomial}(N, p)$. The empirical estimate $\hat{\beta} = K / N$ is unbiased ($E[\hat{\beta}] = p$) with exact sampling variance and standard error:

$$\begin{aligned}
\mathrm{Var}(\hat{\beta}) &= \frac{p(1 - p)}{N}, \qquad \mathrm{SE}(\hat{\beta}) = \sqrt{\frac{p(1 - p)}{N}}.
\end{aligned}$$

Because $p(1 - p)$ peaks sharply at $p = 0.50$ ($0.25$) and shrinks toward zero at the edges ($p \to 0$ or $p \to 1$), two CpGs sequenced at identical depth $N$ exhibit dramatically unequal variances! Specifically, the variance ratio between an intermediate enhancer ($p_1 = 0.50$) and a hypomethylated CpG island ($p_2$) is:

$$\begin{aligned}
\frac{\mathrm{Var}(\hat{\beta} \mid p_1)}{\mathrm{Var}(\hat{\beta} \mid p_2)} &= \frac{p_1(1 - p_1)}{p_2(1 - p_2)}.
\end{aligned}$$

Inverting the worst-case standard error at $p = 0.50$ determines the minimum read depth $N_{\min}$ required to guarantee $\mathrm{SE}(\hat{\beta}) \le \sigma_{\max}$ uniformly across every CpG in a sequencing panel:

$$\begin{aligned}
\sqrt{\frac{0.25}{N_{\min}}} &\le \sigma_{\max} \implies N_{\min} = \frac{0.25}{\sigma_{\max}^2}.
\end{aligned}$$

Notice the harsh quadratic scaling: cutting estimation uncertainty in half (from $\sigma_{\max} = 0.05$ to $0.025$) requires quadrupling read depth from $N = 100$ to $N = 400$ reads per CpG!

### 3. Incomplete bisulfite conversion bias and spike-in correction

Suppose unmethylated cytosines fail to convert to uracil with non-conversion error probability $\varepsilon_{\mathrm{nc}} = 1 - c \in [0, 1)$, where $c$ is the conversion efficiency measured empirically from spiked-in unmethylated bacteriophage lambda DNA (or non-CpG CHH contexts in non-neural somatic tissues). Assuming methylated cytosines are protected against over-conversion, a read appears methylated ($\mathrm{C}$) either because the cytosine was genuinely methylated (probability $p$) or because it was unmethylated (probability $1 - p$) yet failed to convert (probability $\varepsilon_{\mathrm{nc}}$):

$$\begin{aligned}
\hat{\beta}_{\mathrm{obs}} &= p + (1 - p)\,\varepsilon_{\mathrm{nc}} = \varepsilon_{\mathrm{nc}} + (1 - \varepsilon_{\mathrm{nc}})\,p.
\end{aligned}$$

Solving algebraically for the conversion-corrected true methylation fraction $p_{\mathrm{corr}}$ yields:

$$\begin{aligned}
p_{\mathrm{corr}} &= \frac{\hat{\beta}_{\mathrm{obs}} - \varepsilon_{\mathrm{nc}}}{1 - \varepsilon_{\mathrm{nc}}}.
\end{aligned}$$

Notice that the absolute upward bias $(1 - p)\varepsilon_{\mathrm{nc}}$ is largest at unmethylated CpG islands ($p \approx 0$): even a $2\%$ conversion drop ($c = 98.0\%$, $\varepsilon_{\mathrm{nc}} = 0.02$) inflates an unmethylated promoter from $0\%$ to $+2.0\%$, which can completely mimic or exceed small age-associated promoter hypermethylation effects across batches processed with different conversion efficiencies!

## Fully worked example

Consider the synthetic bisulfite and array QC benchmark panel `SynBS-4`:

1. **Array $\beta$-value and logit $M$-value conversion:**
   For a probe recording methylated intensity $M = 8{,}000$, unmethylated intensity $U = 1{,}900$, and offset $\alpha = 100$:

$$\begin{aligned}
\beta &= \frac{8{,}000}{8{,}000 + 1{,}900 + 100} = \frac{8{,}000}{10{,}000} = 0.800, \\
M_{\mathrm{val}}(0.800) &= \log_2\!\left(\frac{0.800}{1 - 0.800}\right) = \log_2(4.00) = +2.000.
\end{aligned}$$

   By symmetry, a hypomethylated probe with $\beta = 0.200$ transforms to $M_{\mathrm{val}}(0.200) = \log_2(0.200 / 0.800) = \log_2(0.25) = -2.000$.

2. **Binomial read-depth standard error and heteroscedasticity ratio:**
   At worst-case intermediate methylation $p = 0.50$ and sequencing depth $N = 100$ reads:

$$\begin{aligned}
\mathrm{SE}(\hat{\beta}) &= \sqrt{\frac{0.50 \times 0.50}{100}} = \sqrt{0.0025} = 0.0500 \quad (\text{fraction}, \text{ or } 5.00\ \text{percentage points}).
\end{aligned}$$

   Comparing binomial variance at $p_1 = 0.50$ ($p_1(1 - p_1) = 0.2500$) against a hypomethylated promoter at $p_2 = 0.05$ ($p_2(1 - p_2) = 0.0475$) at matched read depth $N$:

$$\begin{aligned}
\frac{\mathrm{Var}(\hat{\beta} \mid p = 0.50)}{\mathrm{Var}(\hat{\beta} \mid p = 0.05)} &= \frac{0.2500}{0.0475} = 5.263.
\end{aligned}$$

   Mid-range CpGs carry over $5.26$-fold higher raw $\beta$-value sampling variance than boundary CpGs at identical sequencing coverage!

3. **Minimum read depth for uniform target precision:**
   To bound worst-case $\mathrm{SE}(\hat{\beta}) \le 0.025$ across all loci ($p = 0.50$):

$$\begin{aligned}
N_{\min} &= \frac{0.25}{(0.025)^2} = \frac{0.25}{0.000625} = 400\ \text{reads per CpG}.
\end{aligned}$$

4. **De-biasing incomplete bisulfite conversion:**
   Suppose an unmethylated lambda-DNA spike-in measures conversion efficiency $c = 98.0\%$ ($\varepsilon_{\mathrm{nc}} = 0.0200$), and a low-methylation promoter CpG reads $\hat{\beta}_{\mathrm{obs}} = 0.1180$ ($11.80\%$):

$$\begin{aligned}
p_{\mathrm{corr}} &= \frac{0.1180 - 0.0200}{1 - 0.0200} = \frac{0.0980}{0.9800} = 0.1000 \quad (10.00\%).
\end{aligned}$$

   Failing to subtract the $2.0\%$ conversion artifact would falsely overestimate methylation at this locus by $1.80$ percentage points (an $18\%$ relative error!).

## Regimes, model breakdown and non-clinical scope

Pure binomial sampling and simple linear conversion-error corrections capture leading measurement physics, yet fail in four real-world epigenomic assay regimes:
- **Indistinguishability of 5mC and 5hmC under standard bisulfite treatment:** Both 5-methylcytosine and its TET oxidation product 5-hydroxymethylcytosine resist bisulfite deamination and read out identically as cytosine! In tissues rich in 5hmC (notably adult brain and embryonic stem cells), standard bisulfite $\beta$-values report the sum $\text{5mC} + \text{5hmC}$; resolving them requires paired oxidative bisulfite (oxBS) or enzymatic methyl-seq/APOBEC-coupled assays (EM-seq/ACE-seq).
- **Beta-binomial overdispersion across biological replicates and PCR duplicates:** Biological inter-individual variability and PCR amplification duplicates create extra-binomial variance ($\mathrm{Var} > p(1-p)/N$), requiring beta-binomial dispersion models (such as DSS or methylKit) and unique molecular identifier (UMI) deduplication rather than naive binomial Wald tests.
- **Bisulfite DNA degradation and GC/methylation amplification bias:** Harsh acidic bisulfite chemistry fragments DNA heavily, and PCR primers can preferentially amplify either T-rich (unmethylated) or C-rich (methylated) converted templates unless calibrated with synthetic methylation standards.
- **Probe cross-reactivity and SNP confounding on bead arrays:** Type I versus Type II Illumina probe design shifts dynamic range (requiring BMIQ or RCP normalization), while C/T single-nucleotide polymorphisms directly at CpG sites mimic unmethylated bisulfite reads identically.

All signal intensities, read counts, and conversion efficiencies for `SynBS-4` are strictly benign `synthetic-original` computational teaching models. This package is an unreviewed, formative-only, personal open-source learning resource developed with substantial AI assistance; it grants no university credit, contains zero actionable wet-lab bisulfite conversion or bench chemistry recipes, and makes strictly zero clinical, diagnostic, or regulatory claims.
