# Base-Editing Quantitative Efficiency & Off-Target Statistical Auditing (Synthetic Loci Only)

## Learning aims

Precision nucleotide-editing architectures such as base editors convert single target nucleotides within a localized activity window without introducing intentional double-strand breaks. Evaluating the computational performance of any editing system requires rigorous probability modeling and statistical auditing rather than quoting a single headline "efficiency percent": an editor that converts $60\%$ of target nucleotides while simultaneously modifying an adjacent bystander nucleotide $25\%$ of the time delivers markedly lower pure desired-product yield than a slightly slower editor with a tighter activity window, and declaring an off-target locus "clean" after shallow sequencing commits a classic statistical power fallacy. In this module—strictly limited to abstract, benign synthetic reporter sequences (`SYN_SEQ_1` through `SYN_SEQ_8`)—we derive editing-window purity equations, binomial sequencing limits of detection (LOD), zero-count upper confidence bounds, and Benjamini-Hochberg false discovery rate (FDR) auditing for off-target screening tables.

## Quantitative performance metrics on abstract synthetic reporter sequences

Represent a benign synthetic reporter sequence window as an ordered index of discrete nucleotide positions $j \in \{1, 2, \dots, 20\}$, where one designated index $t$ is the intended synthetic reporter mutation site and neighboring editable nucleotides $b_1, b_2, \dots$ within the catalytic activity window represent **bystander positions**. In an idealized independent-conversion probability model across $N_{\mathrm{alleles}}$ independently audited synthetic sequence reads:
- $\eta_t \in [0, 1]$ is the marginal conversion probability at target position $t$.
- $\eta_b \in [0, 1]$ is the marginal conversion probability at a single adjacent bystander position $b$.

Distinguish carefully between **marginal target efficiency** ($\eta_t$), **pure desired-allele yield** ($P_{\mathrm{pure}}$, target edited AND bystander unedited), and **product purity** ($\Pi$, fraction of *all modified alleles* that carry exclusively the desired edit).

## Derivation: Bystander purity, zero-read confidence bounds, and off-target FDR auditing

### 1. Joint editing outcomes and product purity

Assuming conditionally independent base conversion at target site $t$ and bystander site $b$ within the catalytic window, the four mutually exclusive allele classes sum to $1$:

$$\begin{aligned}
P_{\mathrm{pure}} &= \eta_t (1 - \eta_b) \qquad &&\text{(target edited, bystander clean)}, \\
P_{\mathrm{both}} &= \eta_t \eta_b \qquad &&\text{(both target and bystander edited)}, \\
P_{\mathrm{bys}} &= (1 - \eta_t) \eta_b \qquad &&\text{(only bystander edited)}, \\
P_{\mathrm{unedited}} &= (1 - \eta_t)(1 - \eta_b) \qquad &&\text{(neither edited)}.
\end{aligned}$$

The total fraction of modified alleles is $P_{\mathrm{mod}} = 1 - P_{\mathrm{unedited}} = \eta_t + \eta_b - \eta_t \eta_b$, giving the **desired-to-total edited product purity** $\Pi$ and the **desired-to-bystander odds ratio** $\rho_{\mathrm{db}}$:

$$\begin{aligned}
\Pi &= \frac{P_{\mathrm{pure}}}{P_{\mathrm{mod}}} = \frac{\eta_t (1 - \eta_b)}{\eta_t + \eta_b - \eta_t \eta_b}, \\
\rho_{\mathrm{db}} &= \frac{P_{\mathrm{pure}}}{P_{\mathrm{both}} + P_{\mathrm{bys}}} = \frac{\eta_t (1 - \eta_b)}{\eta_b}.
\end{aligned}$$

More generally, when $k$ independent bystander positions lie inside the window with equal conversion probability $\eta_b$, pure desired yield drops exponentially as $P_{\mathrm{pure}} = \eta_t (1 - \eta_b)^k$! Narrowing the editing window to exclude even one bystander site therefore boosts pure product fraction dramatically.

### 2. Sequencing depth Limit of Detection (LOD) and the Rule-of-Three bound

Now audit a candidate synthetic off-target locus by deep amplicon sequencing to depth $N$ independent reads. Suppose a true off-target edit exists at rare allele frequency $f_{\mathrm{ot}} \ll 1$. Neglecting background sequencing error for the lower-bound calculation, the count $X$ of variant reads follows $\mathrm{Binomial}(N, f_{\mathrm{ot}}) \approx \mathrm{Poisson}(N f_{\mathrm{ot}})$, so the probability of observing **zero** variant reads is:

$$P(X = 0 \mid f_{\mathrm{ot}}) = (1 - f_{\mathrm{ot}})^N \approx \exp(-N f_{\mathrm{ot}}).$$

Inverting this relation yields two fundamental statistical audit formulas:
1. **Minimum sequencing depth for detection power $1 - \beta$** (guaranteeing $P(X \ge 1) \ge 1 - \beta$, e.g. $95\%$ power means $\beta = 0.05$):

$$N_{\min} \ge \frac{-\ln \beta}{f_{\mathrm{ot}}} \approx \frac{2.996}{f_{\mathrm{ot}}} \quad (\text{at } 95\%\ \text{power}).$$

2. **Exact one-sided $(1 - \alpha)$ upper confidence bound when $X = 0$ variant reads are observed (Clopper-Pearson / Rule of Three):**

$$f_{\mathrm{upper}}(1 - \alpha) = 1 - \alpha^{1/N} \approx \frac{-\ln \alpha}{N} \approx \frac{2.996}{N} \quad (\text{for } \alpha = 0.05).$$

Think carefully about what this bound proves: **observing $0$ variant reads out of $N = 300$ reads NEVER proves that off-target frequency is zero!** At $95\%$ confidence, $0 / 300$ reads is fully consistent with a true off-target rate as high as $1.00\%$ ($2.996 / 300 = 0.00999$)! Certifying an upper bound below $0.10\%$ ($1.0 \times 10^{-3}$) at $95\%$ confidence requires at least $N \approx 3{,}000$ error-free independent reads per locus—and even more once sequencing error rate $\varepsilon > 0$ is subtracted against a matched untreated control!

### 3. Background sequencing error subtraction and Benjamini-Hochberg off-target FDR

Real sequencing instruments exhibit non-zero base-substitution error rate $\varepsilon$ (e.g., Phred $Q = 30 \implies \varepsilon = 0.001$, or $0.10\%$). At sequencing depth $N$, an untreated control locus already averages $\mu_0 = N \varepsilon$ false variant reads with Poisson standard deviation $\sigma_0 = \sqrt{N \varepsilon}$ (so any true off-target frequency $f_{\mathrm{ot}} \lesssim \varepsilon$ is drowned out unless error-corrected unique molecular identifiers are used).

When a computational off-target audit screens $m$ candidate synthetic loci simultaneously (producing sorted one-sided binomial/Fisher test $p$-values $p_{(1)} \le p_{(2)} \le \cdots \le p_{(m)}$ comparing edited versus untreated synthetic counts), applying unadjusted $p \le 0.05$ across $m = 50$ null loci yields $50 \times 0.05 = 2.5$ false-positive off-target calls on average! Controlling the False Discovery Rate at level $q$ via the **Benjamini-Hochberg (BH) step-up rule** finds the largest rank $k$ satisfying:

$$p_{(k)} \le \frac{k}{m}\,q,$$

and rejects all ranks $1, \dots, k$, while preserving monotonic adjusted $q$-values $q_{(j)} = \min_{r \ge j}\big(\min(1,\, m p_{(r)} / r)\big)$.

## Fully worked example

1. **Synthetic reporter editing-window purity (`SYN_SEQ_1`):**
   An abstract synthetic editor exhibits target conversion $\eta_t = 0.600$ and single-bystander conversion $\eta_b = 0.250$:

$$\begin{aligned}
P_{\mathrm{pure}} &= 0.600 \times (1 - 0.250) = 0.4500\ (45.0\%), \\
P_{\mathrm{both}} &= 0.600 \times 0.250 = 0.1500\ (15.0\%), \\
P_{\mathrm{bys}} &= 0.400 \times 0.250 = 0.1000\ (10.0\%), \\
P_{\mathrm{mod}} &= 0.4500 + 0.1500 + 0.1000 = 0.7000\ (70.0\%), \\
\Pi &= \frac{0.4500}{0.7000} = 0.6429\ (64.29\%).
\end{aligned}$$

   Although marginal target efficiency is $60.0\%$, only $45.0\%$ of all synthetic alleles carry the pure desired sequence, and $35.7\%$ of edited alleles contain unwanted bystander edits! If a second bystander with $\eta_b = 0.250$ also enters the window, $P_{\mathrm{pure}}$ drops further to $0.600 \times 0.750^2 = 0.3375$ ($33.75\%$).

2. **Sequencing depth LOD and zero-count upper bound (`SYN_SEQ_2`):**
   - To achieve $95\%$ power ($\beta = 0.05$, $-\ln 0.05 = 2.9957$) to observe at least one edited read at off-target frequency $f_{\mathrm{ot}} = 0.0020$ ($0.20\%$):

$$N_{\min} = \frac{2.9957}{0.0020} = 1{,}498\ \text{independent reads}.$$

   - If an audit inspects $N = 1{,}000$ independent reads and observes $X = 0$ variant reads, the $95\%$ one-sided upper confidence bound on true off-target frequency is:

$$f_{\mathrm{upper},95\%} = 1 - 0.05^{1/1{,}000} = 0.002991\ (0.299\% \approx 0.30\%).$$

3. **Background error and BH multiple-testing check across $m = 8$ synthetic off-target sites (`SYN_SEQ_1`–`SYN_SEQ_8`):**
   At depth $N = 10{,}000$ and base error $\varepsilon = 0.0010$, untreated control averages $\mu_0 = 10.0$ error reads ($\sigma_0 = 3.16$). Across $m = 8$ ranked candidate loci with $p$-values $[0.0005, 0.0040, 0.0150, 0.0320, 0.1200, 0.4100, 0.6500, 0.8900]$ at $q = 0.05$:
   - Rank 1: $0.0005 \le (1/8)(0.05) = 0.00625$ (pass)
   - Rank 2: $0.0040 \le (2/8)(0.05) = 0.01250$ (pass)
   - Rank 3: $0.0150 \le (3/8)(0.05) = 0.01875$ (pass!)
   - Rank 4: $0.0320 > (4/8)(0.05) = 0.02500$ (fail)
   Thus BH flags **3** synthetic loci (`SYN_SEQ_1`–`SYN_SEQ_3`), whereas Bonferroni ($\alpha/8 = 0.00625$) flags only **2**!

## Regimes, model breakdown and biosafety/non-clinical scope

Binomial/independent-window models establish clean baseline audit bounds, yet real sequence-editing datasets deviate in three critical ways:
- **Processive (correlated) bystander editing:** Many deaminase domains act processively along exposed single-stranded DNA, creating positive correlation between target and bystander conversion ($P_{\mathrm{both}} > \eta_t \eta_b$) and lowering $P_{\mathrm{pure}}$ below the independence prediction.
- **PCR duplication and overdispersion:** Counting PCR duplicates as independent reads artificially inflates apparent $N$, underestimating $f_{\mathrm{upper}}$ unless deduplicated via unique molecular identifiers (UMIs) and modeled with beta-binomial overdispersion.
- **Unbiased genome-wide vs. candidate-biased screening:** Testing only computationally predicted loci misses unexpected off-target events outside the candidate list; absence of evidence in a targeted panel never proves genome-wide zero off-target activity.

All sequence indices, conversion efficiencies, sequencing depths, and off-target $p$-values in this module are strictly benign `synthetic-original` statistical teaching exercises. This package is unreviewed, formative-only, strictly non-clinical, and non-GMP; it provides zero wet-lab genome-editing protocols, zero guide or construct design recipes, zero therapeutic or human germline/somatic editing guidance, and zero regulatory authorization.
