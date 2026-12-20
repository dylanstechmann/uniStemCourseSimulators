# Pre-mRNA Splicing, Splice-Site Information Content, Isoform Ratios, and mRNA Decay

**Course:** Molecular Biology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or wet-lab protocol claims.

## 1. Spliceosome Catalysis and Splice-Site Information Content

Eukaryotic pre-mRNA introns are bounded by conserved $5'$ splice sites ($\text{GU}$), branch-point adenosines ($\text{A}$), polypyrimidine tracts, and $3'$ splice sites ($\text{AG}$). The spliceosome ($\text{U1, U2, U4/U6, U5}$ snRNPs plus $\sim 100$ proteins) catalyzes two sequential $\text{S}_\text{N}2$ transesterifications—lariat formation via branch-point $2'\text{-OH}$ attack at the $5'$ junction, followed by exon ligation via $5'$ exon $3'\text{-OH}$ attack at the $3'$ junction—using DEAD/DEAH-box ATP/GTP helicases to power kinetic proofreading and conformational remodeling.

For an alignment of functional splice sites across positions $i = 1, \dots, L$ with observed nucleotide frequencies $p_{i,b}$ and background frequencies $q_b$ (uniform $q_b = 0.25$), the **information content** (Kullback–Leibler divergence) in **bits** and **Position Weight Matrix (PWM)** log-odds score for sequence $s = (b_1, \dots, b_L)$ are:

$$I_i = \sum_{b \in \{\text{A,C,G,U}\}} p_{i,b} \log_2\!\left(\frac{p_{i,b}}{q_b}\right), \qquad I_{\text{total}} = \sum_{i=1}^{L} I_i, \qquad S(s) = \sum_{i=1}^{L} \log_2\!\left(\frac{p_{i,b_i}}{q_{b_i}}\right).$$

An invariant base under uniform background contributes $\log_2(4) = 2.00\text{ bits}$, whereas a uniform site contributes $0\text{ bits}$. Under the Berg–von Hippel thermodynamic approximation, $S(s)$ maps linearly onto $-\Delta G_{\text{bind}}/(k_B T \ln 2)$ for U1 snRNA or U2AF binding, so a single point mutation altering the PWM score by $\Delta S = S(s_{\text{mut}}) - S(s_{\text{wt}})$ shifts the splice-site association equilibrium constant by a factor of $K_{\text{bind,mut}} / K_{\text{bind,wt}} \approx 2^{\Delta S}$ (a $-3\text{ bit}$ drop weakens binding roughly $8$-fold).

## 2. Kinetic Branching in Alternative Splicing and NMD Confounding

When nascent pre-mRNA $P$ commits irreversibly to exon inclusion ($I$, rate $k_{\text{inc}}$) or skipping ($S$, rate $k_{\text{skip}}$) with mature isoform decay rates $\gamma_I$ and $\gamma_S$:

$$\frac{d[I]}{dt} = k_{\text{inc}}[P] - \gamma_I [I], \qquad \frac{d[S]}{dt} = k_{\text{skip}}[P] - \gamma_S [S].$$

At steady state, the **Percent Spliced In ($\Psi$, PSI)** equals:

$$\Psi = \frac{[I]_{\text{ss}}}{[I]_{\text{ss}} + [S]_{\text{ss}}} = \frac{k_{\text{inc}} / \gamma_I}{k_{\text{inc}} / \gamma_I + k_{\text{skip}} / \gamma_S}.$$

If exon skipping creates a **premature termination codon (PTC)**, **nonsense-mediated decay (NMD)** accelerates $\gamma_S \gg \gamma_I$, inflating steady-state $\Psi$ far above the nascent splicing flux fraction $k_{\text{inc}}/(k_{\text{inc}} + k_{\text{skip}})$.

## 3. First-Principles Derivation: Cotranscriptional Splicing Window and mRNA Relaxation ODE

### A. Kinetic Competition Between Spliceosome Commitment and RNAP II Elongation Rate
Because spliceosome assembly begins **cotranscriptionally** on nascent RNA emerging from RNAP II, alternative exon choice often operates as a **window-of-opportunity** race. Suppose an alternative cassette exon carries a weak upstream $3'$ splice site whose spliceosome commitment follows first-order assembly rate $k_{\text{sp}}$, while a stronger downstream competing $3'$ splice site lies at distance $L_{\text{int}}$ across the downstream intron.

While RNAP II elongates across $L_{\text{int}}$ at constant velocity $v_{\text{el}}$, the weak upstream site enjoys an exclusive head-start window of duration:

$$t_w = \frac{L_{\text{int}}}{v_{\text{el}}}$$

before the strong downstream competitor emerges and outcompetes it. Let $U(t)$ be the probability that the upstream weak site remains uncommitted at elapsed time $t \in [0, t_w]$ after its synthesis ($U(0) = 1$):

$$\frac{dU}{dt} = -k_{\text{sp}}\,U \implies U(t_w) = \exp(-k_{\text{sp}} t_w) = \exp\!\left(-\frac{k_{\text{sp}} L_{\text{int}}}{v_{\text{el}}}\right).$$

Assuming upstream commitment before $t_w$ guarantees exon inclusion whereas failing to commit before the strong competitor emerges leads to skipping, the **cotranscriptional exon-inclusion probability** is:

$$P_{\text{inc}}(v_{\text{el}}) = 1 - U(t_w) = 1 - \exp\!\left(-\frac{k_{\text{sp}} L_{\text{int}}}{v_{\text{el}}}\right).$$

Differentiating with respect to elongation speed confirms $\frac{\partial P_{\text{inc}}}{\partial v_{\text{el}}} = -\frac{k_{\text{sp}} L_{\text{int}}}{v_{\text{el}}^2} \exp\!\left(-\frac{k_{\text{sp}} L_{\text{int}}}{v_{\text{el}}}\right) < 0$: **slowing RNAP II widens $t_w$ and increases weak-exon inclusion** without altering splice-site sequences or splicing-factor abundances. Defining the dimensionless kinetic ratio $\kappa = k_{\text{sp}} L_{\text{int}} / v_{\text{el}}$ exposes why sensitivity to polymerase speed peaks at intermediate splice-site strengths ($\kappa \sim 1$): constitutively strong exons ($\kappa \gg 1$) already saturate near $P_{\text{inc}} \to 1$ regardless of speed, whereas very weak cryptic exons ($\kappa \ll 1$) scale linearly as $P_{\text{inc}} \approx \kappa$ and respond sharply to polymerase pausing or slow mutants. (When downstream splicing factors act as repressive silencers, the reversed "Goldilocks" or recruitment-coupled effect can invert this sign.)

### B. Exact Solution of mRNA Synthesis–Decay ODE and Relaxation Half-Life
For a mature mRNA species transcribed at rate $\alpha_m$ and cleared by combined enzymatic decay and cell-division dilution $\gamma_{\text{eff}} = \gamma_m + \mu_{\text{div}}$:

$$\frac{dm}{dt} + \gamma_{\text{eff}}\,m = \alpha_m, \qquad m(0) = m_0.$$

Multiplying both sides by the integrating factor $e^{\gamma_{\text{eff}} t}$ collapses the left side into an exact derivative:

$$\frac{d}{dt}\left(m(t)\,e^{\gamma_{\text{eff}} t}\right) = \alpha_m e^{\gamma_{\text{eff}} t}.$$

Integrating from $0$ to $t$ yields $m(t)\,e^{\gamma_{\text{eff}} t} - m_0 = \frac{\alpha_m}{\gamma_{\text{eff}}}\left(e^{\gamma_{\text{eff}} t} - 1\right)$. Dividing by $e^{\gamma_{\text{eff}} t}$ gives the exact relaxation trajectory toward steady state $m^* = \alpha_m / \gamma_{\text{eff}}$:

$$m(t) = m^* + (m_0 - m^*)\,e^{-\gamma_{\text{eff}} t}.$$

To find the relaxation half-life $t_{1/2}$ required to bridge $50\%$ of any step change from $m_0$ to $m^*$, set $\frac{m(t_{1/2}) - m^*}{m_0 - m^*} = \frac{1}{2}$:

$$e^{-\gamma_{\text{eff}} t_{1/2}} = \frac{1}{2} \implies t_{1/2} = \frac{\ln 2}{\gamma_{\text{eff}}}.$$

Crucially, **response speed depends solely on $\gamma_{\text{eff}}$ and is completely independent of $\alpha_m$**: achieving fast transcriptional switching requires rapid mRNA turnover, imposing a continuous NTP synthesis cost $\alpha_m = \gamma_{\text{eff}} m^*$ proportional to $\gamma_{\text{eff}}$ to hold the same steady-state copy number $m^*$.

## 4. Worked Example: Splice Information, Window Kinetics, NMD Skew, and Decay

Consider synthetic alternative exon `SynthExon-7B`.

1. **Splice-site information:** At a purine-only position $(p_{\text{A}}, p_{\text{C}}, p_{\text{G}}, p_{\text{U}}) = (0.50, 0, 0.50, 0)$ under uniform $q_b = 0.25$:
   $$I_i = 0.50\log_2(2) + 0.50\log_2(2) = 1.00\text{ bit}.$$
2. **Cotranscriptional elongation window:** With downstream intron $L_{\text{int}} = 3000\text{ nt}$ and commitment rate $k_{\text{sp}} = 0.010\text{ s}^{-1}$, fast RNAP II ($v_{\text{fast}} = 60.0\text{ nt/s}$, $t_w = 50.0\text{ s}$) gives $P_{\text{inc}} = 1 - e^{-0.500} = 0.3935$. Slowing RNAP II threefold ($v_{\text{slow}} = 20.0\text{ nt/s}$, $t_w = 150.0\text{ s}$) raises inclusion to $P_{\text{inc}} = 1 - e^{-1.500} = 0.7769$—nearly doubling inclusion purely via elongation kinetics.
3. **NMD-skewed steady-state $\Psi$:** With $k_{\text{inc}} = 0.30\text{ min}^{-1}$ and PTC-bearing $k_{\text{skip}} = 0.60\text{ min}^{-1}$ (true nascent inclusion $0.3333$), if $\gamma_I = 0.050\text{ min}^{-1}$ and NMD accelerates $\gamma_S = 0.300\text{ min}^{-1}$, then $k_{\text{inc}}/\gamma_I = 6.00$ and $k_{\text{skip}}/\gamma_S = 2.00$, shifting $\Psi_{\text{ss}} = 6.00/8.00 = 0.750$.
4. **Post-shutoff decay relaxation:** Stopping synthesis from $m_0 = 80.0\text{ molecules}$ at $\gamma_{\text{eff}} = 0.100\text{ min}^{-1}$ yields $t_{1/2} = \ln 2 / 0.100 = 6.931\text{ min}$ and $m(20.0\text{ min}) = 80.0\,e^{-2.00} = 10.83\text{ molecules}$.

## 5. Quantitative Scaling & Regime Comparison Table

| Splicing & Decay Regime | Controlling Parameter / Criterion | Scaling Law | Molecular & Assay Outcome |
| --- | --- | --- | --- |
| Conserved splice junction | $p_{i,b} \to 1$, $q_b = 0.25$ | $I_i \to 2.00\text{ bits}$ per base | Strong U1/U2AF binding; high splice commitment $k_{\text{sp}}$ |
| Fast elongation window | $k_{\text{sp}} L_{\text{int}} / v_{\text{el}} \ll 1$ | $P_{\text{inc}} \approx k_{\text{sp}} L_{\text{int}} / v_{\text{el}}$ | Weak cassette exons frequently skipped before commitment |
| Slow elongation window | $k_{\text{sp}} L_{\text{int}} / v_{\text{el}} \gg 1$ | $P_{\text{inc}} = 1 - e^{-k_{\text{sp}} L_{\text{int}}/v_{\text{el}}} \to 1$ | Widened window rescues weak upstream exon inclusion |
| Equal-decay isoforms | $\gamma_I = \gamma_S$ | $\Psi_{\text{ss}} = k_{\text{inc}} / (k_{\text{inc}} + k_{\text{skip}})$ | Steady-state RNA-seq $\Psi$ faithfully tracks nascent splicing |
| NMD-coupled skipping | $\gamma_S \gg \gamma_I$ (PTC in $S$) | $\Psi_{\text{ss}} = \frac{k_{\text{inc}}/\gamma_I}{k_{\text{inc}}/\gamma_I + k_{\text{skip}}/\gamma_S}$ | Steady-state $\Psi$ masks true splicing bias; requires NMD block or nascent RNA |
| Fast-response transcript | High $\gamma_{\text{eff}}$, fixed $m^*$ | $t_{1/2} = \ln 2/\gamma_{\text{eff}}$, $\alpha_m = \gamma_{\text{eff}} m^*$ | Rapid step tracking at linearly higher NTP synthesis cost |

## 6. Model Breakdown & Experimental Confounders

Independent-position PWMs, simple window races, and single-exponential mRNA decay fail under four confounders:

1. **RNA secondary structure and positional epistasis:** Intramolecular stem-loops sequestering $5'$ splice sites or branch points couple distant nucleotides, causing additive PWM scores to mispredict actual spliceosome binding.
2. **Non-monotonic elongation effects and chromatin marks:** Very slow RNAP II can alternatively promote recruitment of negative splicing repressors or exon-skipping RNA folds, reversing the simple monotone window prediction.
3. **Multi-step deadenylation and non-exponential decay:** Poly(A)-tail shortening introduces a deterministic lag before decapping/exosome degradation, producing non-exponential decay curves and biasing single-rate $\gamma_m$ fits from transcriptional shutoff assays.
4. **Strict non-operational scope boundaries:** All PWM probabilities, commitment rates, and decay constants are original synthetic models; clinical splice-variant pathogenicity scoring, diagnostic isoform thresholds, and antisense oligonucleotide dosing are strictly excluded.
