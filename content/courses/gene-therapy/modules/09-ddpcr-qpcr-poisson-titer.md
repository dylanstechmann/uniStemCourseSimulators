# ddPCR and qPCR Titer Quantification: Poisson Partitioning, Amplification Efficiency, and Dynamic Range

**Course:** Gene Therapy (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab viral-packaging protocol claims.

## 1. Digital Droplet PCR (ddPCR) Poisson Partitioning and Precision

Digital droplet PCR (ddPCR) provides calibration-free absolute nucleic acid quantification by partitioning a reaction of volume $V_{\text{rxn}}$ into $N_{\text{tot}}$ uniform nanoliter or picoliter droplets of volume $V_d$. When template DNA molecules distribute independently and uniformly across droplets with true mean occupancy $\lambda$ copies/droplet, the copy count inside any droplet follows a Poisson distribution whose empty-droplet probability is $p_0 = e^{-\lambda}$. Counting $N_{\text{neg}}$ negative droplets (or $k = N_{\text{tot}} - N_{\text{neg}}$ positive droplets) out of $N_{\text{tot}}$ recovers the exact maximum-likelihood occupancy estimator and volumetric concentration:

$$\hat{\lambda} = -\ln\!\left(\frac{N_{\text{neg}}}{N_{\text{tot}}}\right) = -\ln\!\left(1 - \frac{k}{N_{\text{tot}}}\right), \qquad \hat{C}_{\text{copies}/\mu\text{L}} = \frac{\hat{\lambda}}{V_{d,\mu\text{L}}}.$$

Applying the Cramér–Rao bound or first-order delta method to binomial negative-droplet sampling gives the asymptotic sampling variance and relative standard error ($\text{RSE}$) of $\hat{\lambda}$:

$$\text{Var}(\hat{\lambda}) \approx \frac{e^{\lambda} - 1}{N_{\text{tot}}}, \qquad \text{RSE}(\hat{\lambda}) = \frac{\sqrt{\text{Var}(\hat{\lambda})}}{\lambda} \approx \frac{\sqrt{e^{\lambda} - 1}}{\lambda\,\sqrt{N_{\text{tot}}}}.$$

This expression exhibits a classic U-shaped precision profile across dynamic range: at dilute occupancy ($\lambda \ll 0.01$), rare positive counts drive Poisson shot noise $\text{RSE} \approx (\lambda N_{\text{tot}})^{-1/2}$, whereas at high saturation ($\lambda > 4$), $e^\lambda$ explodes exponentially as almost no negative droplets remain to anchor the logarithm. Optimal precision occurs near $\lambda^* \approx 1.59$ copies/droplet. When duplexed against a diploid single-copy genomic reference locus ($\hat{\lambda}_{\text{ref}}$ representing $2$ alleles per cell), bulk vector copy number per diploid cell is:

$$\text{VCN} = 2\,\frac{\hat{\lambda}_{\text{vec}}}{\hat{\lambda}_{\text{ref}}}.$$

## 2. qPCR Standard-Curve Efficiency and $\Delta\Delta C_q$ Bias

Real-time quantitative PCR (qPCR) infers target concentration from the fractional threshold cycle $C_q$ at which fluorescence crosses a fixed threshold $F_{\text{th}}$. Across serial dilutions undergoing constant per-cycle amplification efficiency $E \in [0, 1]$, amplicon copy number grows geometrically as $N_c = N_0 (1 + E)^c$. Relating $C_q$ to $\log_{10}(N_0)$ gives a straight line with slope:

$$\text{slope} = -\frac{1}{\log_{10}(1 + E)} \implies E = 10^{-1/\text{slope}} - 1.$$

Ideal doubling ($E = 1.000$) produces $\text{slope} = -1/\log_{10}(2) = -3.3219\text{ cycles/decade}$, whereas steeper negative slopes (e.g., $-3.65$) indicate PCR inhibition or suboptimal priming ($E < 1.0$). Applying the naive doubling formula $2^{\Delta C_q}$ when actual efficiency is $E \neq 1.0$ creates a systematic multiplicative bias factor $\left(\frac{1 + E}{2}\right)^{\Delta C_q}$ that compounds exponentially across multi-cycle shifts $\Delta C_q$.

## 3. First-Principles Derivation: ddPCR MLE, Cramér–Rao Optimum ($\lambda^* \approx 1.59$), and qPCR Efficiency Bias

### 3.1 Exact Maximum-Likelihood Inversion and Fisher Information of ddPCR

Let $X_i \in \{0, 1\}$ indicate whether droplet $i \in \{1, \dots, N_{\text{tot}}\}$ is empty ($X_i = 1$ with probability $p_0 = e^{-\lambda}$) or occupied ($X_i = 0$ with probability $1 - e^{-\lambda}$). Observing $N_{\text{neg}} = \sum_{i=1}^{N_{\text{tot}}} X_i$ negative droplets and $k = N_{\text{tot}} - N_{\text{neg}}$ positive droplets yields the exact Bernoulli log-likelihood (up to an additive combinatorial constant independent of $\lambda$):

$$\ell(\lambda) = N_{\text{neg}}\ln\!\left(e^{-\lambda}\right) + k\ln\!\left(1 - e^{-\lambda}\right) = -N_{\text{neg}}\,\lambda + \left(N_{\text{tot}} - N_{\text{neg}}\right)\ln\!\left(1 - e^{-\lambda}\right).$$

Differentiating with respect to $\lambda$ gives the score function:

$$\frac{\partial \ell}{\partial \lambda} = -N_{\text{neg}} + \left(N_{\text{tot}} - N_{\text{neg}}\right)\frac{e^{-\lambda}}{1 - e^{-\lambda}} = \frac{N_{\text{tot}} e^{-\lambda} - N_{\text{neg}}}{1 - e^{-\lambda}}.$$

Setting $\partial \ell / \partial \lambda = 0$ solves uniquely for $e^{-\hat{\lambda}} = N_{\text{neg}} / N_{\text{tot}} = 1 - k / N_{\text{tot}}$, proving that $\hat{\lambda} = -\ln(1 - k/N_{\text{tot}})$ is the exact maximum-likelihood estimator! Differentiating a second time gives:

$$\frac{\partial^2 \ell}{\partial \lambda^2} = -\left(N_{\text{tot}} - N_{\text{neg}}\right)\frac{e^{-\lambda}}{\left(1 - e^{-\lambda}\right)^2}.$$

Taking the negative expectation using $\mathbb{E}[N_{\text{tot}} - N_{\text{neg}}] = N_{\text{tot}}(1 - e^{-\lambda})$ yields the exact **Fisher information** $\mathcal{I}(\lambda)$ and **Cramér–Rao variance lower bound**:

$$\mathcal{I}(\lambda) = -\mathbb{E}\!\left[\frac{\partial^2 \ell}{\partial \lambda^2}\right] = N_{\text{tot}}\,\frac{e^{-\lambda}}{1 - e^{-\lambda}} = \frac{N_{\text{tot}}}{e^{\lambda} - 1} \implies \text{Var}_{\text{CR}}(\hat{\lambda}) = \frac{1}{\mathcal{I}(\lambda)} = \frac{e^{\lambda} - 1}{N_{\text{tot}}}.$$

Equivalently, by the first-order delta method on $g(p_0) = -\ln p_0$ ($g'(p_0) = -1/p_0$) with binomial variance $\text{Var}(\hat{p}_0) = p_0(1 - p_0)/N_{\text{tot}}$, we recover $\text{Var}(\hat{\lambda}) \approx (1/p_0^2)\frac{p_0(1-p_0)}{N_{\text{tot}}} = \frac{1/p_0 - 1}{N_{\text{tot}}} = \frac{e^{\lambda} - 1}{N_{\text{tot}}}$, proving that the ddPCR MLE asymptotically attains the Cramér–Rao efficiency bound!

### 3.2 Derivation of the Cramér–Rao Relative-Variance Optimum ($\lambda^* \approx 1.5936$)

To find the occupancy $\lambda^*$ that minimizes relative standard error $\text{RSE}(\hat{\lambda}) = \frac{1}{\sqrt{N_{\text{tot}}}}\sqrt{\frac{e^\lambda - 1}{\lambda^2}}$, minimize the dimensionless variance kernel $h(\lambda) = \frac{e^\lambda - 1}{\lambda^2}$ for $\lambda > 0$:

$$h'(\lambda) = \frac{\lambda^2 e^\lambda - 2\lambda(e^\lambda - 1)}{\lambda^4} = \frac{e^\lambda(\lambda - 2) + 2}{\lambda^3} = 0.$$

Solving the transcendental stationarity condition:

$$e^{\lambda^*}\left(2 - \lambda^*\right) = 2 \iff \left(\lambda^* - 2\right)e^{\lambda^* - 2} = -2 e^{-2} \implies \lambda^* = 2 + W_0\!\left(-2 e^{-2}\right) \approx 1.59362,$$

where $W_0$ is the principal branch of the Lambert $W$ function. At $\lambda^* = 1.59362$, the positive droplet fraction is $1 - e^{-\lambda^*} = 79.68\%$, $h(\lambda^*) = 1.54414$, and the minimum achievable relative standard error across $N_{\text{tot}}$ droplets is:

$$\text{RSE}_{\min}(N_{\text{tot}}) = \frac{\sqrt{h(\lambda^*)}}{\sqrt{N_{\text{tot}}}} \approx \frac{1.2426}{\sqrt{N_{\text{tot}}}} \implies N_{\min}(\text{RSE}_{\text{target}}) = \frac{e^{\lambda^*} - 1}{(\lambda^*)^2\,\text{RSE}_{\text{target}}^2} \approx \frac{1.5441}{\text{RSE}_{\text{target}}^2}.$$

In duplex VCN quantification ($\text{VCN} = 2\,\hat{\lambda}_{\text{vec}}/\hat{\lambda}_{\text{ref}}$), assuming independent channel partitioning without physical linkage, error propagation in relative variance yields:

$$\text{RSE}(\text{VCN}) = \sqrt{\text{RSE}(\hat{\lambda}_{\text{vec}})^2 + \text{RSE}(\hat{\lambda}_{\text{ref}})^2} = \frac{1}{\sqrt{N_{\text{tot}}}}\sqrt{\frac{e^{\lambda_{\text{vec}}} - 1}{\lambda_{\text{vec}}^2} + \frac{e^{\lambda_{\text{ref}}} - 1}{\lambda_{\text{ref}}^2}}.$$

### 3.3 qPCR Exponential Amplification Inversion and Efficiency-Mismatch Bias

From geometric amplification $N_c = N_0 (1 + E)^c$, reaching constant fluorescence threshold $N_{\text{th}}$ at cycle $C_q$ requires $N_0 (1 + E)^{C_q} = N_{\text{th}}$. Taking base-$10$ logarithms isolates $C_q$:

$$\log_{10}(N_0) + C_q \log_{10}(1 + E) = \log_{10}(N_{\text{th}}) \implies C_q = -\frac{1}{\log_{10}(1 + E)}\log_{10}(N_0) + \frac{\log_{10}(N_{\text{th}})}{\log_{10}(1 + E)}.$$

Comparing two samples ($S$ and reference $R$) with equal efficiency $E$ gives true ratio $\frac{N_{0,S}}{N_{0,R}} = (1 + E)^{C_{q,R} - C_{q,S}} = (1 + E)^{\Delta C_q}$. Now suppose a user computes relative vector-to-reference abundance via naive $2^{C_{q,\text{ref}} - C_{q,\text{vec}}}$ when the vector amplicon has efficiency $E_{\text{vec}}$ and the genomic reference amplicon has efficiency $E_{\text{ref}}$:

$$\frac{N_{0,\text{vec}}}{N_{0,\text{ref}}} = \frac{N_{\text{th,vec}}}{N_{\text{th,ref}}}\,\frac{(1 + E_{\text{ref}})^{C_{q,\text{ref}}}}{(1 + E_{\text{vec}})^{C_{q,\text{vec}}}}.$$

Even if $C_{q,\text{vec}} = C_{q,\text{ref}} = C_q = 25$ and $E_{\text{ref}} = 1.00$ while $E_{\text{vec}} = 0.90$ (a mere $10\%$ efficiency drop from ITR hairpin secondary structure!), the true ratio differs from naive $1:1$ by $(2.00 / 1.90)^{25} = 3.60$-fold! Because ddPCR counts end-point binary occupancy rather than exponential cycle rate, moderate reductions in $E$ shift droplet fluorescence amplitude without biasing $\hat{\lambda}$—provided positive and negative clusters remain cleanly separable.

## 4. Worked Example: Synthetic ddPCR Precision Design, Duplex VCN, and qPCR Efficiency Bias

Suppose a duplex ddPCR run measures $N_{\text{tot}} = 20{,}000$ droplets of volume $V_d = 0.85\text{ nL} = 8.5 \times 10^{-4}\ \mu\text{L}$, observing $N_{\text{neg,vec}} = 7{,}358$ and $N_{\text{neg,ref}} = 12{,}130$. Separately, a qPCR assay shows $\text{slope} = -3.585$ and $\Delta C_q = C_{q,\text{ref}} - C_{q,\text{sample}} = 5.0$ cycles.

1. **ddPCR occupancy, titer, VCN, and duplex RSE:**
   $$\hat{\lambda}_{\text{vec}} = -\ln\!\left(\frac{7358}{20000}\right) = 0.9999\text{ copies/droplet}, \qquad \hat{C}_{\text{vec}} = \frac{0.9999}{8.5 \times 10^{-4}} = 1176.4\text{ copies/}\mu\text{L},$$
   $$\hat{\lambda}_{\text{ref}} = -\ln\!\left(\frac{12130}{20000}\right) = 0.5000\text{ copies/droplet}, \qquad \text{VCN} = 2\,\frac{0.9999}{0.5000} = 4.00\text{ copies/diploid cell}.$$
   Single-channel precision is $\text{RSE}(\hat{\lambda}_{\text{vec}}) = \sqrt{(e^{1.0} - 1)/20000}/1.0 = 0.00927$ ($0.93\%$), while $\text{RSE}(\hat{\lambda}_{\text{ref}}) = \sqrt{(e^{0.5} - 1)/20000}/0.5 = 0.01139$ ($1.14\%$), yielding combined duplex $\text{RSE}(\text{VCN}) = \sqrt{0.927^2 + 1.139^2} = 1.47\%$.
2. **Minimum droplets at the Cramér–Rao optimum ($\lambda^* = 1.59362$) for $\text{RSE}_{\text{target}} = 1.0\%$:**
   $$N_{\min} = \frac{e^{1.59362} - 1}{(1.59362)^2\,(0.010)^2} = \frac{3.92155}{2.53962 \times 10^{-4}} = 15{,}441\text{ droplets}.$$
   Achieving $1.0\%$ precision at $\lambda = 0.10$ instead would demand $(e^{0.1}-1)/(0.01 \times 0.0001) = 105{,}171$ droplets ($6.8\times$ more partitions)!
3. **qPCR standard-curve efficiency and naive bias:**
   $$E = 10^{1/3.585} - 1 = 0.9008\quad (90.08\%).$$
   True fold ratio is $1.9008^{5.0} = 24.81$, whereas naive $2^{5.0} = 32.00$ overstates concentration by $32.00 / 24.81 = 1.290$ ($+29.0\%$).

## 5. Quantitative Scaling & Regime Comparison Table

| Quantification Regime | Controlling Criterion | Governing Precision / Bias Law | Analytical Performance |
| --- | --- | --- | --- |
| ddPCR dilute shot-noise | $\lambda \ll 0.05$ | $\text{RSE}(\hat{\lambda}) \approx (\lambda N_{\text{tot}})^{-1/2}$ | Unbiased mean, but wide counting noise; poor precision per partition |
| ddPCR Cramér–Rao optimum | $\lambda^* = 2 + W_0(-2e^{-2}) \approx 1.5936$ | $\text{RSE}_{\min} \approx 1.2426 / \sqrt{N_{\text{tot}}}$ | Minimum relative variance ($79.7\%$ positive droplets) |
| ddPCR upper saturation | $\lambda > 4.5$ ($N_{\text{neg}} \lesssim 0.01 N_{\text{tot}}$) | $\text{RSE}(\hat{\lambda}) \approx e^{\lambda/2}/(\lambda\sqrt{N_{\text{tot}}})$ | Exponential variance blow-up; sample requires serial dilution |
| qPCR matched high efficiency | $E_{\text{vec}} = E_{\text{ref}} \approx 1.00$ | $\text{slope} = -3.3219\text{ cycles/decade}$ | Broad $6\text{–}7$-log dynamic range; low relative bias |
| qPCR efficiency mismatch | $E_{\text{vec}} \neq E_{\text{ref}}$, high $C_q$ | Multiplicative bias $((1+E_{\text{ref}})/(1+E_{\text{vec}}))^{C_q}$ | Small slope/efficiency error compounds exponentially into multi-fold bias |
| Duplex VCN linkage distortion | Tandem/linked copies in same droplet | Co-segregation inflates $N_{\text{neg,vec}}$ | Underestimates true copy number unless restriction digestion unlinks templates |

## 6. Model Breakdown & Experimental Confounders

Ideal Poisson droplet partitioning and constant-$E$ qPCR curves break down under four experimental confounders:

1. **Fluorescence "rain" and threshold placement bias:** Partially inhibited or late-amplifying droplets land between negative and positive fluorescence clusters ("rain"); misclassifying rain droplets into $N_{\text{neg}}$ systematically biases $\hat{\lambda}$ downward, with greatest relative impact near high occupancy ($\lambda > 2$).
2. **Physical template linkage and droplet volume polydispersity:** Tandem viral concatemers or undigested multi-copy plasmids co-partition into single droplets rather than distributing independently, violating Poisson independence and undercounting genomes; conversely, variation in droplet volume $V_d$ across microfluidics channels directly scales $\hat{C} = \hat{\lambda}/V_d$ and adds variance beyond the Cramér–Rao bound.
3. **ITR secondary-structure interference in viral genome titering:** Palindromic AAV ITR hairpins resist polymerase extension and cause severe qPCR slope flattening/steepening or ddPCR sub-clusters unless amplicons are positioned cleanly or linearized prior to partitioning.
4. **Strict non-operational scope boundaries:** All droplet counts, qPCR slopes, and VCN titers are original synthetic mathematical examples; wet-lab PCR master-mix recipes, primer design protocols, GMP lot-release validation, and clinical vector dosing titers are strictly excluded.
