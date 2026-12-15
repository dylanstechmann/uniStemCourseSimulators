# ddPCR and qPCR Titer Quantification: Poisson Partitioning, Amplification Efficiency, and Dynamic Range

**Course:** Gene Therapy (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab viral-packaging protocol claims.

## 1. Digital Droplet PCR (ddPCR) Poisson Partitioning and Precision

Digital droplet PCR quantifies absolute nucleic acid template copies without a calibration standard curve by partitioning a reaction of volume $V_{\text{rxn}}$ into $N_{\text{tot}}$ uniform nanoliter/picoliter droplets of volume $V_d$. When template molecules distribute independently and randomly across droplets with true mean copies per droplet $\lambda$, the number of template molecules in any droplet follows a Poisson distribution, so the expected fraction of empty negative droplets is $p_0 = e^{-\lambda}$. Observing $N_{\text{neg}}$ negative droplets out of $N_{\text{tot}}$ yields the maximum-likelihood estimator:

$$\hat{\lambda} = -\ln\!\left(\frac{N_{\text{neg}}}{N_{\text{tot}}}\right), \qquad \hat{C}_{\text{copies}/\mu\text{L}} = \frac{\hat{\lambda}}{V_{d,\mu\text{L}}}.$$

By the delta method applied to binomial sampling variance $\text{Var}(\hat{p}_0) = p_0(1 - p_0)/N_{\text{tot}}$, the asymptotic sampling variance and relative standard error (RSE) of $\hat{\lambda}$ are:

$$\text{Var}(\hat{\lambda}) \approx \frac{e^{\lambda} - 1}{N_{\text{tot}}}, \qquad \text{RSE}(\hat{\lambda}) = \frac{\sqrt{\text{Var}(\hat{\lambda})}}{\lambda} \approx \frac{\sqrt{e^{\lambda} - 1}}{\lambda\,\sqrt{N_{\text{tot}}}}.$$

Notice the sharp U-shaped precision curve: at very low occupancy ($\lambda \ll 0.01$), Poisson shot noise inflates $\text{RSE} \propto (\lambda N_{\text{tot}})^{-1/2}$, whereas at high saturation ($\lambda > 4$), $e^{\lambda}$ grows exponentially and positive droplet saturation collapses precision. Optimal ddPCR precision lies near $\lambda \approx 1.0\text{–}2.0$ copies/droplet (minimizing $(e^{\lambda}-1)/\lambda^2$ around $\lambda \approx 1.59$). When duplexed against a diploid single-copy genomic reference locus ($\hat{\lambda}_{\text{ref}}$ representing $2$ alleles per cell), bulk VCN per diploid cell is:

$$\text{VCN} = 2\,\frac{\hat{\lambda}_{\text{vec}}}{\hat{\lambda}_{\text{ref}}}.$$

## 2. qPCR Standard-Curve Efficiency and $\Delta\Delta C_q$ Bias

Real-time quantitative PCR (qPCR) infers relative or standard-curve concentration from threshold cycle $C_q$. Over serial dilutions with amplification efficiency $E \in [0, 1]$ per cycle, target amplicon copy number grows as $N_c = N_0 (1 + E)^c$, giving a linear standard-curve slope against $\log_{10}(N_0)$:

$$\text{slope} = -\frac{1}{\log_{10}(1 + E)} \implies E = 10^{-1/\text{slope}} - 1.$$

An ideal $100\%$ efficiency ($E = 1.000$) produces $\text{slope} = -1/\log_{10}(2) = -3.3219\text{ cycles/decade}$. Steeper negative slopes (e.g., $-3.65$) indicate sub-optimal $E < 1.0$. Applying the naive $2^{-\Delta C_q}$ formula when true efficiency is $E \neq 1.0$ introduces systematic multiplicative error: the ratio of true fold change $(1 + E)^{\Delta C_q}$ to naive $2^{\Delta C_q}$ is $((1 + E)/2)^{\Delta C_q}$, which compounds exponentially across large cycle shifts $\Delta C_q$.

## 3. Worked Example: Synthetic ddPCR VCN and qPCR Efficiency Correction

Suppose a duplex ddPCR run measures $N_{\text{tot}} = 20{,}000$ droplets of volume $V_d = 0.85\text{ nL} = 8.5 \times 10^{-4}\text{ }\mu\text{L}$, finding $N_{\text{neg,vec}} = 7{,}358$ negative droplets in the vector channel and $N_{\text{neg,ref}} = 12{,}130$ negative droplets in the diploid genomic reference channel. Separately, a qPCR assay has $\text{slope} = -3.585$ and $\Delta C_q = C_{q,\text{ref}} - C_{q,\text{sample}} = 5.0$ cycles.

1. **ddPCR copies per droplet and concentration:**
   $$\hat{\lambda}_{\text{vec}} = -\ln\!\left(\frac{7358}{20000}\right) = 0.9999\text{ copies/droplet}, \qquad \hat{C}_{\text{vec}} = \frac{0.9999}{8.5 \times 10^{-4}} = 1176.4\text{ copies/}\mu\text{L}.$$
   $$\hat{\lambda}_{\text{ref}} = -\ln\!\left(\frac{12130}{20000}\right) = 0.5000\text{ copies/droplet}, \qquad \text{VCN} = 2\,\frac{0.9999}{0.5000} = 4.00\text{ copies/diploid cell}.$$
   The relative standard error on $\hat{\lambda}_{\text{vec}}$ is $\sqrt{(e^{1.0} - 1)/20000}/1.0 = 0.00927$ ($0.93\%$).
2. **qPCR efficiency and bias:**
   $$E = 10^{1/3.585} - 1 = 0.9008\quad (90.08\%).$$
   True fold difference is $1.9008^{5.0} = 24.81$, whereas naive $2^{5.0} = 32.00$ overestimates fold abundance by $32.00/24.81 = 1.290$ ($+29.0\%$).

## 4. Model Assumptions and Scope Boundaries

ddPCR formulas assume monodisperse droplet volume $V_d$, zero amplicon shearing splitting the target locus, and complete separation of positive and negative fluorescence clusters ("zero rain"). qPCR efficiency assumes constant exponential amplification without late-cycle reagent depletion or matrix inhibition. All values are synthetic analytical exercises; GMP lot-release validation, clinical vector dosing titers, and laboratory PCR protocols are excluded.
