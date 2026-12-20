# Epigenetic Plasticity and Chromatin Memory: Bivalent Domains, Methylation Fidelity, and X-State

**Course:** Stem Cell Biology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or wet-lab culture claims.

## 1. Bivalent Chromatin Poising in Pluripotent Genomes

Cells sharing identical DNA sequences and similar transcription-factor levels still respond differently to inductive cues depending on **chromatin accessibility** and **histone modification memory**. Pluripotent promoters frequently carry **bivalent chromatin**: simultaneous **H3K4me3** (activating mark deposited by Trithorax/COMPASS) and **H3K27me3** (repressive mark deposited by Polycomb repressive complex 2, PRC2). In a three-state promoter model—**active ($A$)**, **bivalent ($B$)**, and **repressed ($R$)**—H3K4me3 primes RNA Polymerase II initiation while H3K27me3 holds elongation in check, keeping basal transcription near zero while lowering the barrier for rapid resolution into $A$ or $R$. By contrast, compacted heterochromatin (DNA methylation + H3K9me3) suppresses reactivation rates $k_{RA}$ by orders of magnitude, producing strong **epigenetic hysteresis**.

## 2. First-Principles Derivation: Stochastic Histone Master Equation, Cooperative Feedback, and Epigenetic Memory Timescales

### 2.1 Two-State and Three-State Histone Markov Master Equations

Model an independent nucleosome switching between unmodified ($U$) and modified ($M$, e.g., H3K27me3) states with writer rate $k_+$ and combined erasure/dilution rate $k_-$. The state probabilities $\mathbf{P}(t) = (P_U, P_M)^\top$ satisfy the **continuous-time Markov master equation**:

$$\frac{d}{dt}\begin{pmatrix} P_U \\ P_M \end{pmatrix} = \begin{pmatrix} -k_+ & k_- \\ k_+ & -k_- \end{pmatrix}\begin{pmatrix} P_U \\ P_M \end{pmatrix} = \mathbf{Q}\mathbf{P}.$$

Using $P_U = 1 - P_M$ gives $\frac{dP_M}{dt} = k_+ - (k_+ + k_-) P_M$. Generator $\mathbf{Q}$ has eigenvalues $\lambda_0 = 0$ and $\lambda_1 = -(k_+ + k_-)$, yielding equilibrium occupancy and transient relaxation:

$$P_M^* = \frac{k_+}{k_+ + k_-}, \qquad P_M(t) = P_M^* + \left[P_M(0) - P_M^*\right]e^{-(k_+ + k_-)t}.$$

For the binary indicator $X(t) \in \{0, 1\}$ at stationarity, $\mathbb{E}[X(\Delta t) \mid X(0) = 1] = P_M^* + (1 - P_M^*) e^{-(k_+ + k_-)\Delta t}$, yielding the exact two-time autocorrelation function:

$$C(\Delta t) = \operatorname{Cov}(X(0), X(\Delta t)) = P_M^*(1 - P_M^*)\,\exp\!\left(-\frac{\Delta t}{\tau_{\text{mem}}}\right), \qquad \tau_{\text{mem}} = \frac{1}{k_+ + k_-}.$$

An independent histone mark therefore forgets its parental state on the turnover scale $\tau_{\text{mem}} = (k_+ + k_-)^{-1}$—under two cell cycles when replication halves histones each S phase ($k_{\text{dil}} \approx \ln(2)/T_{\text{cyc}}$).

For the **three-state bivalent promoter** $(A, B, R)$ resolving from $B \to A$ at rate $k_{BA}$ and $B \to R$ at rate $k_{BR}$ (slow return $k_{AB}, k_{RB} \ll k_{BA}, k_{BR}$), $\frac{dP_B}{dt} = -(k_{BA} + k_{BR})P_B$ and $\frac{dP_A}{dt} = k_{BA} P_B$ integrate from $P_B(0) = 1$ to $P_A(t) = \frac{k_{BA}}{k_{BA} + k_{BR}}[1 - e^{-(k_{BA} + k_{BR})t}]$, proving:

$$P_{\text{act}} = \frac{k_{BA}}{k_{BA} + k_{BR}}, \qquad \tau_{\text{res}} = \frac{1}{k_{BA} + k_{BR}}.$$

### 2.2 Cooperative Read–Write Positive Feedback and Multi-Generation Memory

How do differentiated tissues maintain histone silencing across dozens of mitoses despite $50\%$ histone dilution at each S phase? Through **cooperative read–write positive feedback**: the EED subunit of PRC2 binds pre-existing H3K27me3 on neighboring nucleosomes and allosterically stimulates EZH2 to methylate newly incorporated unmodified histones across a domain of $N_{\text{nuc}}$ nucleosomes. Modeling the domain-averaged modified fraction $m \in [0, 1]$ with basal recruitment $k_0$, cooperative read–write feedback $k_{\text{fb}}$, and Hill exponent $n \ge 2$:

$$\frac{dm}{dt} = \left(k_0 + k_{\text{fb}}\frac{m^n}{K_m^n + m^n}\right)(1 - m) - k_- m.$$

When cooperative feedback exceeds the bifurcation threshold ($k_{\text{fb}} > k_{\text{fb,crit}}$), the chromatin domain becomes bistable between a low-mark active state $m_-$ and a high-mark silenced state $m_+$. In the underlying $N_{\text{nuc}}$-nucleosome birth–death master equation, stochastic switching between $m_+$ and $m_-$ requires a collective fluctuation across roughly $N_{\text{nuc}}$ coupled nucleosomes; by large-deviation (Wentzell–Freidlin / Kramers) scaling, the epigenetic memory autocorrelation time grows **exponentially with chromatin domain size**:

$$\tau_{\text{mem}}(N_{\text{nuc}}) \sim \tau_0\,\exp\!\left(\Delta \Phi \, N_{\text{nuc}}\right),$$

where $\Delta \Phi > 0$ is the per-nucleosome epigenetic barrier. Even a modest domain of $N_{\text{nuc}} = 20\text{–}40$ coupled nucleosomes transforms an hour-scale single-nucleosome mark into stable multi-generation cellular memory.

### 2.3 Mitotic CpG Maintenance Methylation Recurrence and Relaxation Constant

Symmetric **5-methylcytosine (5mC) at CpG dinucleotides** provides an even more direct mitotic copy mechanism. During S phase, each methylated parental CpG becomes hemimethylated across both daughter duplexes. Maintenance methyltransferase **DNMT1** (guided by UHRF1) restores full methylation with per-division **maintenance fidelity** $f_m \in [0, 1]$, while *de novo* methylation (DNMT3A/3B) methylates unmethylated sites at rate $f_d \in [0, 1]$. The single-site probability $M_n$ after $n$ divisions obeys the affine Markov recurrence:

$$M_{n+1} = f_m M_n + f_d (1 - M_n) = f_d + (f_m - f_d) M_n.$$

Setting $M_\infty = f_d + (f_m - f_d) M_\infty$ gives the steady-state equilibrium, and subtracting $M_\infty$ from both sides reveals exact geometric contraction with eigenvalue $\rho = f_m - f_d$:

$$M_\infty = \frac{f_d}{1 - f_m + f_d}, \qquad M_n - M_\infty = (M_0 - M_\infty)(f_m - f_d)^n.$$

In the pure passive-loss limit ($f_d = 0$), $M_\infty = 0$ and $M(n) = M_0 f_m^n$. Writing $(f_m - f_d)^n = \exp(-n / n_{\text{mem}})$ for $f_m > f_d$ defines the exact **mitotic epigenetic memory autocorrelation constant** in cell divisions:

$$n_{\text{mem}} = -\frac{1}{\ln(f_m - f_d)} \approx \frac{1}{(1 - f_m) + f_d} \quad \text{when } (1 - f_m) + f_d \ll 1.$$

At high somatic fidelity ($f_m = 0.995, f_d = 0$), $n_{\text{mem}} = -1/\ln(0.995) = 199.5$ divisions ($f_m^{50} = 0.7783$); under naive global erasure ($f_m = 0.50, f_d = 0$), $n_{\text{mem}} = 1/\ln(2) = 1.44$ divisions ($0.50^{10} = 9.77 \times 10^{-4}$).

## 3. X-Chromosome Dosage State Across Pluripotency Transitions

In female ($XX$) mammalian pluripotent cells, X-chromosome state provides a genome-wide chromatin integrity benchmark:
- **Naive pluripotency ($X_a X_a$):** Both X chromosomes stay transcriptionally active (*XIST* repressed by the naive core network), maintaining biallelic X-linked expression.
- **Primed pluripotency and somatic states ($X_a X_i$):** One X chromosome is coated by *XIST* lncRNA, recruits PRC2/H3K27me3 and promoter CpG methylation, and forms silenced Barr-body heterochromatin ($f_{\text{biallelic}} \to 0$ outside escapee loci).
- **Erosion artifact ($X_a X_e$):** Prolonged maintenance in suboptimal primed states can cause irreversible *XIST* loss and partial derepression without restoring genuine naive regulation, degrading downstream differentiation fidelity.

## 4. Quantitative Scaling & Regime Comparison Table

| Chromatin / Epigenetic Mechanism | Governing Kinetic Law | Characteristic Memory Time $\tau_{\text{mem}}$ or $n_{\text{mem}}$ | Reversibility / Hysteresis | Primary Diagnostic Readout |
| --- | --- | --- | --- | --- |
| Independent single-nucleosome mark | 2-state Markov $dP_M/dt = k_+ P_U - k_- P_M$ | $\tau_{\text{mem}} = (k_+ + k_-)^{-1}$ ($\lesssim 1\text{–}2$ cycles) | Rapidly reversible; no hysteresis | Exponential $C(\Delta t)$ decay |
| Bivalent poised promoter ($B \to A/R$) | 3-state absorbing/slow-return chain | $\tau_{\text{res}} = (k_{BA} + k_{BR})^{-1}$ | Low activation barrier; rapid fork | $P_{\text{act}} = k_{BA}/(k_{BA} + k_{BR})$ |
| Cooperative PRC2/H3K27me3 domain | Nonlinear read–write feedback ($N_{\text{nuc}}$ sites) | $\tau_{\text{mem}} \propto \exp(\Delta \Phi \, N_{\text{nuc}})$ | Strong bistable hysteresis | Sharp bimodal domain switching |
| High-fidelity somatic CpG ($f_m \approx 0.995$) | Affine Markov $M_{n+1} = f_d + (f_m - f_d) M_n$ | $n_{\text{mem}} = -1/\ln(f_m - f_d) \approx 200$ div | Slow somatic memory decay | Residual tissue-of-origin 5mC |
| Naive replication-coupled demethylation | Pure dilution ($f_m \approx 0.50, f_d \approx 0$) | $n_{\text{mem}} = 1/\ln(2) = 1.44$ div | Global hypomethylation reset | Rapid $2^{-n}$ global 5mC drop |
| X-chromosome state ($X_a X_a, X_a X_i, X_a X_e$) | Chromosome-wide *XIST* + PRC2 + 5mC lock | Stable across $> 100$ divisions | Irreversible upon $X_a X_e$ erosion | Allelic SNP ratio & *XIST* coating |

## 5. Worked Example: Methylation Decay, Steady State, and Epigenetic Memory Constant

Consider synthetic stem-cell locus `SynthEpi-4A` starting at somatic methylation $M_0 = 0.950$ during a transition with maintenance fidelity $f_m = 0.960$ and *de novo* methylation rate $f_d = 0.010$ per division:

1. **Steady-state equilibrium and relaxation eigenvalue:**
   $$M_\infty = \frac{f_d}{1 - f_m + f_d} = \frac{0.010}{1 - 0.960 + 0.010} = \frac{0.010}{0.050} = 0.200, \qquad \rho = f_m - f_d = 0.950.$$
   The exact mitotic epigenetic memory constant is $n_{\text{mem}} = -1 / \ln(0.950) = 19.50$ cell divisions.
2. **Methylation after $n = 20$ divisions:** Using $M_n = M_\infty + (M_0 - M_\infty)\rho^n$ with $0.950^{20} = 0.35849$:
   $$M_{20} = 0.200 + (0.950 - 0.200)(0.35849) = 0.200 + 0.750(0.35849) = 0.4689.$$
3. **Pure passive loss comparison ($f_d = 0, f_m = 0.960$):** Without *de novo* writing, $M_{20}^{\text{passive}} = 0.950 \times 0.960^{20} = 0.950 \times 0.44200 = 0.4199$.

Even after 20 divisions ($\approx 1\times n_{\text{mem}}$), $M_{20} = 0.4689$ remains more than double $M_\infty = 0.200$, explaining why low-passage reprogrammed clones retain detectable epigenetic memory of their donor lineage.

## 6. Model Breakdown & Experimental Confounders

1. **Population-averaging pseudo-bivalency:** Standard bulk ChIP-seq cannot distinguish true simultaneous H3K4me3 + H3K27me3 co-occupancy on the same nucleosome ($B$) from a heterogeneous $50{:}50$ mixture of pure active ($A$) and pure repressed ($R$) cells; sequential re-ChIP or single-cell multi-mark profiling is required to verify true bivalency.
2. **Bisulfite ambiguity between 5mC and 5hmC:** Conventional sodium bisulfite sequencing reads both 5-methylcytosine (5mC) and TET-oxidized 5-hydroxymethylcytosine (5hmC) as methylated, masking active enzymatic demethylation as artificially high maintenance fidelity $f_m$.
3. **Neighbor-coupled CpG island spreading:** Independent single-CpG Markov chains neglect cooperative DNMT1/UHRF1 and TET recruitment across dense CpG islands, which sharpens switch-like island methylation compared to single-site geometric decay.
4. **Asynchronous cell-cycle timing:** Population-averaged methylation vs. elapsed calendar time blurs division number $n$ when subpopulations divide at heterogeneous rates or enter transient $G_0$ quiescence.
5. **Non-clinical and non-operational boundary:** All chromatin rates, fidelities, and epigenetic trajectories are synthetic mathematical models; no laboratory assay recipe, reprogramming procedure, or clinical diagnostic standard is implied.
