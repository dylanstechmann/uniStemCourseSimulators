# CRISPR-Cas9 R-Loop Energetics, PAM Search, and Double-Strand Break Repair Competition (NHEJ vs. HDR)

**Course:** Gene Therapy (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab viral-packaging protocol claims.

## 1. Facilitated PAM Search and R-Loop Mismatch Discrimination

Programmable RNA-guided endonucleases such as *Streptococcus pyogenes* Cas9 (SpCas9) locate a unique $20\text{ nt}$ target across a genome of $G$ base pairs containing $N_{\text{PAM}}$ protospacer adjacent motifs (PAMs, e.g., $5'\text{-NGG-}3'$ occurring roughly once every $8\text{–}16\text{ bp}$ on either strand). If interrogating each non-target PAM costs mean dwell time $\tau_{\text{PAM}}$ and $N_{\text{RNP}}$ active ribonucleoprotein complexes search independently in parallel, the characteristic expected search duration $\tau_{\text{search}}$ scales linearly with PAM burden and inversely with active complex abundance:

$$\tau_{\text{search}} \approx \frac{N_{\text{PAM}}\,\tau_{\text{PAM}}}{N_{\text{RNP}}}.$$

Once bound to a cognate PAM, Cas9 unwinds the adjacent dsDNA helix and initiates directional RNA–DNA hybridization (R-loop zipping) starting from the PAM-proximal **seed region** (positions $1\text{–}10$). In a reduced transition-state approximation, a mismatch in the seed elevates the conformational-gating barrier to HNH nuclease docking by $\Delta\Delta G_{\text{R-loop}}^\ddagger > 0$, suppressing off-target cleavage relative to on-target cleavage by a Boltzmann factor:

$$\frac{k_{\text{cleave,off}}}{k_{\text{cleave,on}}} = \exp\!\left(-\frac{\Delta\Delta G_{\text{R-loop}}^\ddagger}{RT}\right).$$

## 2. Competing Double-Strand Break Repair Pathways: NHEJ, MMEJ, and HDR

Once active nuclease complexes cleave unedited alleles $U(t)$ at effective cutting rate $k_{\text{cut}}$, host DNA repair machinery resolves the resulting double-strand break (DSB) intermediate $B(t)$ through three competing kinetic pathways: non-homologous end joining (NHEJ, rate $k_{\text{NHEJ}}$, error-prone small indels), microhomology-mediated end joining (MMEJ, rate $k_{\text{MMEJ}}$, short flanking-microhomology deletions), and homology-directed repair (HDR, rate $k_{\text{HDR}}$, templated precise correction). Treating pathway commitments as competing first-order exits from $B(t)$ yields branching fractions:

$$f_{\text{NHEJ}} = \frac{k_{\text{NHEJ}}}{k_{\text{tot}}}, \qquad f_{\text{MMEJ}} = \frac{k_{\text{MMEJ}}}{k_{\text{tot}}}, \qquad f_{\text{HDR}} = \frac{k_{\text{HDR,eff}}}{k_{\text{tot}}}, \qquad k_{\text{tot}} = k_{\text{NHEJ}} + k_{\text{MMEJ}} + k_{\text{HDR,eff}}.$$

Crucially, while NHEJ operates throughout the entire cell cycle ($G_1$, $S$, $G_2$), canonical HDR requires sister-chromatid/end-resection machinery active predominantly in $S/G_2$ phases (fraction $\phi_{S/G2}$ of an asynchronous population) and physical availability of exogenous donor template (probability $p_{\text{donor}}$):

$$k_{\text{HDR,eff}} = \phi_{S/G2}\,p_{\text{donor}}\,k_{\text{HDR,max}}.$$

In the fast-repair limit ($k_{\text{tot}} \gg k_{\text{cut}}$) with irreversible indel or HDR exit (where edits destroy the PAM/protospacer and block re-cutting), unedited alleles decay as $U(t) = e^{-k_{\text{cut}} t}$, leaving cumulative edited fraction $1 - e^{-k_{\text{cut}} t}$ partitioned cleanly into HDR yield $f_{\text{HDR}}(1 - e^{-k_{\text{cut}} t})$ and indel yield $(1 - f_{\text{HDR}})(1 - e^{-k_{\text{cut}} t})$.

## 3. First-Principles Derivation: Sequential R-Loop Zipping Free-Energy Landscape and Competing DSB Repair ODEs

### 3.1 Discrete R-Loop Zipping Random Walk and Position-Dependent Mismatch Splitting

Treat R-loop propagation across the $L = 20$ spacer base pairs as a one-dimensional discrete biased random walk over states $i = 0, 1, \dots, L$, where $i = 0$ is the PAM-bound closed complex (capable of dissociating back into solution) and $i = L$ is the fully zipped R-loop committed to HNH/RuvC cleavage. Each forward zipping step $i - 1 \to i$ swaps one DNA–DNA base pair for one RNA–DNA base pair with free-energy change $\Delta g_i$ ($\Delta g_i < 0$ for matched pairs; $\Delta g_i^{\text{mm}} = \Delta g_i + \Delta\Delta g_{\text{mm}} > 0$ at a mismatch). By detailed balance, forward rate $k_f$ and backward unzipping rate $k_b(i)$ obey:

$$\frac{k_b(i)}{k_f} = \exp\!\left(\frac{\Delta g_i}{RT}\right).$$

Define cumulative free energy relative to the PAM-bound state as $\Delta G_j = \sum_{i=1}^{j} \Delta g_i$ (with $\Delta G_0 = 0$). Let $P_j$ denote the splitting probability that an R-loop currently at length $j$ reaches irreversible cleavage at state $L$ before completely unzipping and dissociating at state $0$. At every interior state $1 \le j \le L - 1$, $P_j$ satisfies the discrete Kolmogorov backward recurrence:

$$P_j = \frac{k_f}{k_f + k_b(j)} P_{j+1} + \frac{k_b(j)}{k_f + k_b(j)} P_{j-1} \implies P_{j+1} - P_j = \frac{k_b(j)}{k_f}\left(P_j - P_{j-1}\right).$$

Iterating the difference equation from $j = 1$ gives $P_{j+1} - P_j = (P_1 - P_0)\prod_{i=1}^{j}\frac{k_b(i)}{k_f} = (P_1 - P_0)\exp(\Delta G_j / RT)$. Summing from $j = 0$ to $L - 1$ with absorbing boundary conditions $P_0 = 0$ and $P_L = 1$ yields the exact commitment probability upon entering step $1$:

$$1 = P_L - P_0 = P_1 \sum_{j=0}^{L-1} \exp\!\left(\frac{\Delta G_j}{RT}\right) \implies P_{\text{commit}} = P_1 = \left[\sum_{j=0}^{L-1} \exp\!\left(\frac{\Delta G_j}{RT}\right)\right]^{-1}.$$

This exact formula explains **seed versus PAM-distal specificity**: a PAM-proximal seed mismatch ($m \le 6$) elevates $\Delta G_j$ by $+\Delta\Delta g_{\text{mm}}$ for all $j \ge m$ while $\Delta G_j \approx 0$, suppressing $P_{\text{commit}}$ exponentially by $\sim e^{-\Delta\Delta g_{\text{mm}}/RT}$; by contrast, a PAM-distal mismatch ($m \approx 17\text{–}20$) sits atop a deep negative well $\Delta G_{m-1} \ll -RT$, so $e^{\Delta G_j/RT}$ remains tiny relative to the leading $j = 0$ term and off-target cleavage escapes strong rejection.

### 3.2 Exact 4-State DSB Cleavage–Repair ODEs, Peak Break Timing, and Scarless Re-Ligation

Now solve the exact coupled ODE system tracking unedited alleles $U(t)$, active broken DSB intermediates $B(t)$, HDR alleles $H(t)$, and indel alleles $I(t)$ (normalized to $U(0) = 1$, $B(0) = H(0) = I(0) = 0$):

$$\frac{dU}{dt} = -k_{\text{cut}} U, \qquad \frac{dB}{dt} = k_{\text{cut}} U - k_{\text{tot}} B, \qquad \frac{dH}{dt} = k_{\text{HDR,eff}} B, \qquad \frac{dI}{dt} = (k_{\text{NHEJ}} + k_{\text{MMEJ}}) B.$$

First, $U(t) = e^{-k_{\text{cut}} t}$. Substituting into the DSB equation and applying integrating factor $e^{k_{\text{tot}} t}$ (for $k_{\text{tot}} \neq k_{\text{cut}}$) yields the exact transient DSB population:

$$B(t) = \frac{k_{\text{cut}}}{k_{\text{tot}} - k_{\text{cut}}}\left(e^{-k_{\text{cut}} t} - e^{-k_{\text{tot}} t}\right).$$

Setting $\frac{dB}{dt} = 0$ gives $k_{\text{cut}} e^{-k_{\text{cut}} t_{\text{peak}}} = k_{\text{tot}} e^{-k_{\text{tot}} t_{\text{peak}}}$, solving directly for the exact time of maximum chromosomal double-strand break load (when translocation and p53-mediated toxicity risks peak):

$$t_{\text{peak}} = \frac{\ln(k_{\text{tot}} / k_{\text{cut}})}{k_{\text{tot}} - k_{\text{cut}}}, \qquad B_{\max} = B(t_{\text{peak}}) = \left(\frac{k_{\text{cut}}}{k_{\text{tot}}}\right)^{\frac{k_{\text{tot}}}{k_{\text{tot}} - k_{\text{cut}}}}.$$

Integrating $k_{\text{HDR,eff}} B(t)$ over $[0, t]$ yields the exact time-dependent HDR allele fraction (and identically for $I(t)$ with $1 - f_{\text{HDR}}$):

$$H(t) = f_{\text{HDR}}\left[1 - \frac{k_{\text{tot}}\,e^{-k_{\text{cut}} t} - k_{\text{cut}}\,e^{-k_{\text{tot}} t}}{k_{\text{tot}} - k_{\text{cut}}}\right], \qquad U(t) + B(t) + H(t) + I(t) = 1.$$

Taking the fast-repair limit $k_{\text{tot}} \gg k_{\text{cut}}$ confirms $B(t) \to 0$ and $H(t) \to f_{\text{HDR}}(1 - e^{-k_{\text{cut}} t})$. Finally, if canonical NHEJ ligates a fraction $f_{\text{scarless}}$ of breaks accurately without altering the protospacer, those alleles recycle back into $U(t)$ via $+k_{\text{scarless}} B$. Under quasi-steady $B$, $U$ loses breaks at net rate $k_{\text{cut}}(1 - f_{\text{scarless}})$, proving that scarless re-ligation simply rescales the effective irreversible editing rate to $k_{\text{cut,eff}} = k_{\text{cut}}(1 - f_{\text{scarless}})$ while leaving the asymptotic HDR-to-indel branching ratio $k_{\text{HDR,eff}} / (k_{\text{NHEJ,mut}} + k_{\text{MMEJ}})$ unchanged!

### 3.3 Cell-Cycle Gating and Synchronized vs. Asynchronous HDR Ceiling

Because $k_{\text{HDR}} = 0$ in $G_1/G_0$ cells, post-mitotic tissues ($\phi_{S/G2} \to 0$) drive $k_{\text{HDR,eff}} \to 0$ so nearly $100\%$ of Cas9 breaks resolve as NHEJ/MMEJ indels regardless of donor availability. Conversely, restricting Cas9 activity to $S/G_2$ eliminates futile $G_1$ cutting and boosts $f_{\text{HDR}}$ from $\frac{\phi_{S/G2} p_{\text{donor}} k_{\text{HDR,max}}}{k_{\text{NHEJ}} + k_{\text{MMEJ}} + \phi_{S/G2} p_{\text{donor}} k_{\text{HDR,max}}}$ to $\frac{p_{\text{donor}} k_{\text{HDR,max}}}{k_{\text{NHEJ}} + k_{\text{MMEJ}} + p_{\text{donor}} k_{\text{HDR,max}}}$.

## 4. Worked Example: Synthetic R-Loop Specificity, Repair Branching, and Peak DSB Timing

Consider a synthetic cell model starting at $U(0) = 1.000$ undergoing Cas9 cleavage at $k_{\text{cut}} = 0.080\text{ h}^{-1}$ over $T = 24.0\text{ h}$ with $k_{\text{NHEJ}} = 0.65\text{ h}^{-1}$, $k_{\text{MMEJ}} = 0.15\text{ h}^{-1}$, $k_{\text{HDR,max}} = 0.80\text{ h}^{-1}$, $\phi_{S/G2} = 0.40$, and $p_{\text{donor}} = 0.625$.

1. **Effective HDR rate and pathway branching fractions:**
   $$k_{\text{HDR,eff}} = 0.40 \times 0.625 \times 0.80 = 0.20\text{ h}^{-1}, \qquad k_{\text{tot}} = 0.65 + 0.15 + 0.20 = 1.00\text{ h}^{-1},$$
   $$f_{\text{HDR}} = \frac{0.20}{1.00} = 0.200\quad (20.0\%), \qquad f_{\text{NHEJ+MMEJ}} = 0.800\quad (80.0\%).$$
2. **Cumulative outcomes at $T = 24.0\text{ h}$ (fast-repair vs. exact):**
   Fast-repair approximation gives $U(24) = e^{-0.080 \times 24.0} = 0.14661$, $\text{HDR} = 0.200 \times 0.85339 = 17.07\%$, and $\text{indel} = 68.27\%$. Using the exact 4-state formula gives residual open breaks $B(24) = \frac{0.080}{0.920}(0.14661 - e^{-24.0}) = 0.01275$ ($1.28\%$ still unrepaired) and exact $H(24) = 16.81\%$—confirming the fast-repair limit within $0.26$ percentage points.
3. **Peak DSB accumulation timing in a higher-cutting model ($k_{\text{cut}} = 0.120\text{ h}^{-1}$, $k_{\text{tot}} = 0.920\text{ h}^{-1}$):**
   $$t_{\text{peak}} = \frac{\ln(0.920 / 0.120)}{0.920 - 0.120} = \frac{2.0369}{0.800} = 2.546\text{ h}, \qquad B_{\max} = \left(\frac{0.120}{0.920}\right)^{0.920/0.800} = 0.0961\quad (9.61\%).$$
4. **Seed mismatch specificity:** For $\Delta\Delta G_{\text{R-loop}}^\ddagger = 3.20\text{ kcal/mol}$ at $310.15\text{ K}$ ($RT = 0.6163\text{ kcal/mol}$), off-target cleavage slows by $\exp(-3.20 / 0.6163) = 5.56 \times 10^{-3}$ ($180$-fold suppression).

## 5. Quantitative Scaling & Regime Comparison Table

| CRISPR Biophysical Regime | Controlling Criterion | Governing Scaling Law | Editing & Specificity Outcome |
| --- | --- | --- | --- |
| Parallel PAM search | $N_{\text{RNP}}$ independent complexes | $\tau_{\text{search}} \approx N_{\text{PAM}}\,\tau_{\text{PAM}} / N_{\text{RNP}}$ | Doubling nuclear RNP concentration halves search time |
| PAM-proximal seed mismatch | Mismatch at $m \le 8$, $\Delta G_{m-1} \approx 0$ | $P_{\text{commit,off}}/P_{\text{commit,on}} \sim e^{-\Delta\Delta g_{\text{mm}}/RT}$ | Strong exponential rejection before HNH docking |
| PAM-distal mismatch | Mismatch at $m \ge 16$, $\Delta G_{m-1} \ll -RT$ | Weak shift in $\sum_j e^{\Delta G_j/RT}$ | Elevated off-target cleavage risk despite mismatch energy cost |
| Post-mitotic / $G_1$ repair | $\phi_{S/G2} \to 0$ | $k_{\text{HDR,eff}} \to 0$, $f_{\text{HDR}} \to 0$ | NHEJ/MMEJ indels dominate; HDR virtually inaccessible |
| Fast-repair vs. transient DSB | $k_{\text{tot}} \gg k_{\text{cut}}$ vs. $k_{\text{tot}} \sim k_{\text{cut}}$ | $t_{\text{peak}} = \frac{\ln(k_{\text{tot}}/k_{\text{cut}})}{k_{\text{tot}} - k_{\text{cut}}}$ | Rapid cleavage elevates transient $B_{\max}$, increasing translocation risk |
| Scarless NHEJ re-ligation | Recycle fraction $f_{\text{scarless}} > 0$ | $k_{\text{cut,eff}} = k_{\text{cut}}(1 - f_{\text{scarless}})$ | Slows net editing without altering asymptotic HDR:indel ratio |

## 6. Model Breakdown & Experimental Confounders

First-order DSB branching and 1D R-loop random-walk models break down under four key experimental confounders:

1. **Chromatin accessibility and nucleosome occlusion:** Heterochromatic compaction and tightly positioned nucleosomes physically block PAM interrogation, reducing local $k_{\text{cut}}$ by orders of magnitude relative to euchromatic loci with identical sequence.
2. **Large deletions, inversions, and chromosomal translocations:** Simultaneous DSBs at on-target and off-target sites undergo second-order inter-locus joining ($\propto B_{\text{on}} B_{\text{off}}$), while kilobase-scale unidirectional deletions remove PCR primer binding sites and evade standard short-amplicon counting (causing systematic underestimation of total editing and structural rearrangements).
3. **p53 DNA-damage arrest and fitness selection:** Sustained high $B_{\max}$ activates p53-dependent cell-cycle arrest or apoptosis preferentially in edited cells, depleting edited fractions over time and biasing apparent $f_{\text{HDR}}$ downward if donor delivery induces innate toxicity.
4. **Strict non-operational scope boundaries:** All cleavage rates, R-loop barriers, and repair fractions are original synthetic instructional models; therapeutic human sgRNA selection, clinical gene-editing protocols, germline modification, and wet-lab nucleofection or viral-packaging recipes are strictly excluded.
