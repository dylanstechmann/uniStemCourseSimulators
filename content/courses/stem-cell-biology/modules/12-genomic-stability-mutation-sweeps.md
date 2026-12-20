# Genomic Stability, Passage-Dependent Mutation Accumulation, and Selective Sweeps

**Course:** Stem Cell Biology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or wet-lab culture claims.

## 1. Replication-Coupled Mutation Accumulation Across Serial Passages

Every mitotic division carries nonzero risk of polymerase error, double-strand break misrepair, or chromosome mis-segregation, causing single-nucleotide variants (SNVs), structural variants, and recurrent aneuploidies to accrue across serial passaging. In a clock-like neutral replication model with baseline burden $M_0$ at passage $P = 0$, $d_{\text{div}} \approx \log_2(S)$ doublings per $1{:}S$ split, and de novo neutral rate $\mu$ SNVs per genome per division, expected burden grows linearly:

$$M(P) = M_0 + \mu\,d_{\text{div}}\,P.$$

For example, $M_0 = 80$, $\mu = 1.5\text{ SNVs/div}$, and $d_{\text{div}} = 3.0\text{ div/passage}$ reach $260\text{ SNVs/cell}$ by passage $40$. Crucially, **genetic drift bottlenecks** during clonal picking or low-density splits can fix neutral passenger SNVs at $\text{VAF} \approx 0.50$ purely by sampling, without selective advantage.

## 2. First-Principles Derivation: Moran Selective-Sweep Fixation, Luria–Delbrück Fluctuations, and Doubling-Time Takeover

When a recurrent alteration—such as chromosomal trisomy spanning proliferative/anti-apoptotic loci or a dominant-negative *TP53* variant—arises in a single cell, its fate unfolds in two stages: **stochastic establishment** at low copy number, followed by **deterministic logistic takeover**.

### 2.1 Moran Birth–Death Selective-Sweep Fixation Probability

In a constant-size **Moran birth–death pool** of $N$ stem cells, let $k$ mutants carry relative fitness $w = 1 + s$ ($s > 0$) against $N - k$ wild-type cells of fitness $1$. At each event, one cell divides proportional to fitness and one cell is randomly displaced (probability $1/N$), giving upward and downward jump probabilities:

$$p_k = \frac{w k}{w k + (N - k)}\,\frac{N - k}{N}, \qquad q_k = \frac{N - k}{w k + (N - k)}\,\frac{k}{N}, \qquad \frac{q_k}{p_k} = w^{-1}.$$

Since $q_k/p_k = w^{-1}$ is independent of $k$, the fixation probability $u_k = \mathbb{P}(\text{fixation} \mid k_0 = k)$ ($u_0 = 0, u_N = 1$) satisfies $u_k = p_k u_{k+1} + q_k u_{k-1} + (1 - p_k - q_k)u_k$, or $u_{k+1} - u_k = w^{-1}(u_k - u_{k-1}) = w^{-k} u_1$. Summing the telescoping geometric series from $k = 0$ to $N - 1$ enforces $1 = u_1 \frac{1 - w^{-N}}{1 - w^{-1}}$, yielding the exact **Moran fixation probability**:

$$p_{\text{fix}}^{\text{Moran}} = u_1 = \frac{1 - w^{-1}}{1 - w^{-N}} = \frac{1 - (1 + s)^{-1}}{1 - (1 + s)^{-N}}.$$

In the continuous weak-selection diffusion limit ($1 + s \approx e^s$, solving the Kimura backward equation $\frac{1}{2}v(f)u''(f) + s f(1-f)u'(f) = 0$ with Moran variance $v(f) = 2f(1-f)/N$):

$$p_{\text{fix}} = \frac{1 - e^{-s}}{1 - e^{-N s}}.$$

Two limits frame finite-pool evolution: as $s \to 0$ (L'Hôpital's rule), $p_{\text{fix}} \to 1/N$ (recovering Module 8 neutral drift); for $N s \gg 1$ and $s \ll 1$, $p_{\text{fix}} \approx 1 - e^{-s} \approx s$, so even a $5\%$ advantageous mutant ($s = 0.05$) still suffers $\sim 95\%$ stochastic loss prior to crossing establishment threshold $k_{\text{est}} \sim 1/s$.

### 2.2 Luria–Delbrück Jackpot Fluctuations in Exponential Expansion

Unlike clock-like neutral accumulation at constant pool size, when a stem-cell line expands exponentially from $1$ to $N$ cells (requiring $N - 1$ total divisions) with de novo driver mutation probability $\mu_d$ per division, mutations arising *early* produce huge clonal "jackpots" of mutant descendants. The number of independent mutational events follows a Poisson distribution with mean $m_{\text{events}} = \mu_d (N - 1)$, giving the **Luria–Delbrück zero-mutant probability**:

$$P_0 = e^{-\mu_d (N - 1)} \implies \mu_d = -\frac{\ln(P_0)}{N - 1},$$

which enables unbiased mutation-rate estimation without counting heavy-tailed jackpot clones. Meanwhile, integrating expected mutant descendants produced at every population size $n \in [1, N]$ (each surviving to expand by factor $N/n$) yields an expected mutant count exceeding naive Poisson expectations by $\ln(N)$:

$$\mathbb{E}[m_{\text{mut}}] = \int_1^N \mu_d\,\frac{N}{n}\,dn = \mu_d N \ln(N), \qquad \operatorname{Var}(m_{\text{mut}}) \gg \mathbb{E}[m_{\text{mut}}].$$

Thus replicate cultures seeded identically exhibit massive tube-to-tube variance (Fano factor $\operatorname{Var}/\mathbb{E} \gg 1$), sharply distinguishing pre-existing exponential mutations from uniform post-selection induction.

### 2.3 Deterministic Logistic Sweep and Doubling-Time Advantage in Serial Passaging

Once an aneuploid subclone crosses establishment ($N f_0 \gg 1/s$), deterministic competition governs its trajectory. Let wild-type cells divide with doubling time $T_{\text{wt}}$ ($r_{\text{wt}} = \ln(2)/T_{\text{wt}}$) and aneuploid cells divide faster with doubling time $T_{\text{mut}} < T_{\text{wt}}$ ($r_{\text{mut}} = \ln(2)/T_{\text{mut}}$). The differential growth rate is:

$$\Delta r = r_{\text{mut}} - r_{\text{wt}} = \ln(2)\left(\frac{1}{T_{\text{mut}}} - \frac{1}{T_{\text{wt}}}\right).$$

Tracking the mutant-to-wild-type odds ratio $u(t) = f(t) / [1 - f(t)]$ yields $\frac{du}{dt} = \Delta r\,u$, which integrates immediately to the **logit-linear sweep law** and explicit **logistic selective sweep equation**:

$$\ln\!\left[\frac{f(t)}{1 - f(t)}\right] = \ln\!\left[\frac{f_0}{1 - f_0}\right] + \Delta r\,t \implies f(t) = \frac{1}{1 + \left(\frac{1 - f_0}{f_0}\right)e^{-\Delta r\,t}}.$$

Setting $f(t_{50}) = 0.50$ gives the **50%-takeover time** $t_{50}$ and the corresponding **number of serial passages** $P_{50}$ (assuming $d_{\text{div}}$ wild-type doublings per passage, so passage duration is $\Delta t_P = d_{\text{div}} T_{\text{wt}}$):

$$t_{50} = \frac{1}{\Delta r}\ln\!\left(\frac{1 - f_0}{f_0}\right), \qquad P_{50} = \frac{t_{50}}{d_{\text{div}} T_{\text{wt}}} = \frac{\ln\!\left[(1 - f_0)/f_0\right]}{d_{\text{div}}\ln(2)\left(T_{\text{wt}}/T_{\text{mut}} - 1\right)}.$$

This expression exposes the **detection-limit lag**: while $f(t) < 0.05\text{–}0.10$, low-resolution bulk karyotyping misses the variant; once it crosses $10\%$, a modest $15\%$ shortening of doubling time ($T_{\text{wt}}/T_{\text{mut}} = 1.18$) sweeps the culture past $50\%$ and toward fixation within a handful of passages!

## 3. Distinguishing Selective Advantage from Bottleneck Drift

Two quantitative diagnostics separate deterministic sweeps ($\Delta r > 0$) from neutral founder bottlenecks ($\Delta r = 0$):
- **Parallel subline recurrence:** Random bottlenecks fix different passenger loci unpredictably across parallel replicates, whereas recurrent selective drivers sweep along reproducible positive slopes $\Delta r$ across replicate lineages once established.
- **Longitudinal logit linearity:** Plotting $\operatorname{logit}(f) = \ln[f/(1 - f)]$ against time or passage tests for a constant positive slope $\Delta r$, whereas a one-time bottleneck produces a step jump followed by a flat plateau ($\Delta r \approx 0$).

## 4. Quantitative Scaling & Regime Comparison Table

| Evolutionary / Genomic Regime | Selection Regime ($N s$) | Fixation Prob $p_{\text{fix}}$ | Replicate Dispersion | Logit Trajectory $\ln[f/(1-f)]$ | Takeover / Burden Scaling |
| --- | :---: | :---: | --- | --- | --- |
| Neutral passenger clock (large $N$) | $N s = 0$ | $1 / N \ll 1$ | Low bulk VAF unless bottlenecked | Flat ($\Delta r = 0$) | Linear burden $M_0 + \mu d_{\text{div}} P$ |
| Clonal-picking bottleneck drift | $N s = 0$, $N_b \ll N$ | $1 / N_b$ (elevated) | High stochastic variance | Step jump, then flat ($\Delta r = 0$) | Immediate passenger fixation |
| Weakly beneficial variant | $N s \sim 1$ | $(1 - e^{-s})/(1 - e^{-Ns}) > 1/N$ | Mixed loss and slow rise | Shallow positive slope | Vulnerable to early drift loss |
| Established aneuploid sweep | $N s \gg 1$, $N f_0 \gg 1/s$ | $\approx 1 - e^{-s} \approx s$ (from $k=1$) | Reproducible across replicates | Constant positive slope $\Delta r$ | Logistic takeover at $t_{50} = \ln[(1-f_0)/f_0]/\Delta r$ |
| Luria–Delbrück exponential jackpot | De novo during $1 \to N$ | Rare early hit $\to$ massive clone | Heavy-tailed ($\text{Fano} \gg 1$) | Driven by origin timing | $\mathbb{E}[m] = \mu_d N \ln(N)$, $P_0 = e^{-\mu_d(N-1)}$ |

## 5. Worked Example: Moran Fixation, Logistic Sweep, and Neutral Passage Burden

Consider synthetic stem-cell line `SynthGenom-12A` seeded with an initially rare aneuploid subclone at $f_0 = 0.010$ ($1.0\%$) carrying net growth advantage $\Delta r = 0.12\text{ d}^{-1}$ over wild-type cells:

1. **Takeover midpoint ($f = 0.50$) and fraction at $t = 30.0\text{ d}$:**
   $$t_{50} = \frac{1}{0.12}\ln\!\left(\frac{0.990}{0.010}\right) = \frac{\ln(99)}{0.12} = \frac{4.5951}{0.12} = 38.29\text{ d},$$
   $$f(30.0) = \frac{1}{1 + 99\,e^{-0.12 \times 30.0}} = \frac{1}{1 + 99(0.027324)} = \frac{1}{1 + 2.7050} = 0.2699 \quad (27.0\%).$$
   Notice that at $t = 20.0\text{ d}$, $f(20.0) = 1 / (1 + 99 e^{-2.4}) = 0.1001$ (barely $10\%$), yet by $t = 50.0\text{ d}$ the variant reaches $1 / (1 + 99 e^{-6.0}) = 0.8029$ ($80.3\%$).
2. **Moran establishment check:** In a small synthetic niche of $N = 40$ stem cells, a single newly arisen variant with selection advantage $s = 0.050$ ($N s = 2.00$) has Moran diffusion fixation probability:
   $$p_{\text{fix}} = \frac{1 - e^{-0.050}}{1 - e^{-2.00}} = \frac{0.04877}{0.86466} = 0.05640 \quad (\text{vs. neutral } 1/40 = 0.0250).$$
3. **Neutral passage burden comparison:** With $M_0 = 50$, $\mu = 1.2\text{ SNVs/div}$, and $d_{\text{div}} = 3.0\text{ div/passage}$, $P = 25$ passages yields $M(25) = 50 + 1.2(3.0)(25) = 140\text{ SNVs/cell}$.

## 6. Model Breakdown & Experimental Confounders

1. **Periodic serial-passaging bottlenecks:** Discrete subsampling at each passage lowers effective population size $N_e$ below peak cell number, increasing stochastic extinction of newly arisen beneficial variants while accelerating drift of neutral alleles.
2. **Clonal interference across competing drivers:** In large populations ($\mu_d N \gtrsim 1$), multiple independent beneficial variants (e.g., distinct chromosome gains and *TP53* alleles) arise concurrently and compete against one another, slowing single-clone logistic sweeps and bending $\operatorname{logit}(f)$ curves downward.
3. **Bulk assay detection ceilings:** Low-coverage cytogenetics or SNP arrays typically cannot detect mosaicism below $f \approx 5\%\text{–}10\%$, blinding single-timepoint checks to the entire establishment and early exponential phase prior to rapid takeover.
4. **Density- and stress-dependent selection:** Relative advantage $\Delta r$ often spikes during single-cell dissociation stress or metabolic crowding and narrows during gentle exponential growth, violating constant-$\Delta r$ logistic fits.
5. **Non-clinical and non-operational boundary:** All mutation rates, fixation probabilities, and takeover times are synthetic mathematical models; this reading provides no cytogenetics SOP, GMP cell-bank release criterion, FDA/EMA guidance, or clinical risk threshold.
