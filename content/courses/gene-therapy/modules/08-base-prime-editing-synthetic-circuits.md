# Base Editing, Prime Editing, and Synthetic Transcriptional / Epigenetic Circuits

**Course:** Gene Therapy (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab viral-packaging protocol claims.

## 1. Base Editing Kinetic Windows and Bystander Probabilities

Cytosine base editors (CBEs, converting $\text{C}\cdot\text{G} \to \text{T}\cdot\text{A}$) and adenine base editors (ABEs, converting $\text{A}\cdot\text{T} \to \text{G}\cdot\text{C}$) fuse a catalytically impaired Cas9 nickase (nCas9) to a single-stranded DNA deaminase, installing point transitions without introducing double-strand breaks. Upon R-loop formation, the displaced single-stranded protospacer exposes a localized deamination activity window (typically positions $4\text{–}8$ counting from the PAM-distal $5'$ end). If the activity window contains one intended target base edited with probability $p_t$ and $m$ adjacent bystander nucleotides of the same base class edited independently with probabilities $p_{b,1}, \dots, p_{b,m}$, the probability of **clean, bystander-free target editing** is:

$$P_{\text{clean}} = p_t \prod_{j=1}^{m}\left(1 - p_{b,j}\right).$$

When all $m$ bystander positions share uniform edit probability $p_b$, $P_{\text{clean}} = p_t\,(1 - p_b)^m$, while mixed alleles carrying both the desired edit and at least one unwanted bystander conversion occur with probability $P_{\text{mixed}} = p_t\,[1 - (1 - p_b)^m]$. Engineering a tighter deaminase catalytic pocket or shorter linker suppresses $p_b$ far more steeply than $p_t$, sharply elevating editing purity $P_{\text{clean}} / p_t$.

## 2. Prime Editing Flap Equilibrium and Transcriptional Hill Switching

Prime editors (PE2/PE3) fuse nCas9(H840A) to a reverse transcriptase programmed by a pegRNA carrying a primer-binding site (PBS) and reverse-transcription template (RTT). After nicking and reverse transcription (yield $\eta_{\text{RT}}$), the edited $3'$ flap competes against the unedited $5'$ flap with equilibrium ratio $K_{\text{flap}}$, followed by host mismatch repair (MMR) retention probability $p_{\text{MMR}}$:

$$\eta_{\text{PE}} = \eta_{\text{RT}}\left(\frac{K_{\text{flap}}}{1 + K_{\text{flap}}}\right)p_{\text{MMR}}.$$

For reversible transcriptional control without DNA cuts, dCas9 fused to activators (CRISPRa) or repressors (CRISPRi, e.g., KRAB/DNMT3L) follows a leaky Hill transfer curve with basal rate $\beta_{\text{leak}}$, regulatable amplitude $\alpha$, dissociation constant $K_d$, and cooperativity $n$:

$$Y([R]) = \beta_{\text{leak}} + \frac{\alpha}{1 + ([R]/K_d)^n}, \qquad \text{Fold Repression} = \frac{Y(0)}{Y([R])},$$

which saturates at hard ceiling $(\beta_{\text{leak}} + \alpha)/\beta_{\text{leak}}$ as $[R]/K_d \to \infty$.

## 3. First-Principles Derivation: Deamination Exposure Optimum, Flap Thermodynamics, and Negative-Feedback Dosage Control

### 3.1 Base-Editing Deamination Kinetics and Exact Optimal Exposure Window

Suppose the deaminase domain acts on the exposed single-stranded R-loop with first-order target deamination rate $k_t$ and bystander deamination rate $k_b < k_t$ at each of $m$ identical bystander sites over cumulative active exposure duration $\tau$. Integrating independent first-order conversion kinetics $dp/d\tau = k(1 - p)$ from $p(0) = 0$ gives $p_t(\tau) = 1 - e^{-k_t \tau}$ and bystander survival $1 - p_b(\tau) = e^{-k_b \tau}$. Multiplying across the target and $m$ independent bystanders produces the exact time-varying clean editing curve:

$$P_{\text{clean}}(\tau) = \left(1 - e^{-k_t \tau}\right) e^{-m k_b \tau} = e^{-m k_b \tau} - e^{-(k_t + m k_b)\tau}.$$

Observe the non-monotonic behavior: at $\tau = 0$, $P_{\text{clean}}(0) = 0$; as $\tau \to \infty$, bystander accumulation drives $P_{\text{clean}}(\tau) \to 0$ even though $p_t(\tau) \to 1$! Differentiating with respect to $\tau$ and setting $\frac{dP_{\text{clean}}}{d\tau} = 0$ locates the unique maximum:

$$-m k_b\,e^{-m k_b \tau_{\text{opt}}} + (k_t + m k_b)\,e^{-(k_t + m k_b)\tau_{\text{opt}}} = 0 \implies e^{k_t \tau_{\text{opt}}} = 1 + \frac{k_t}{m k_b}.$$

Defining the dimensionless **kinetic selectivity ratio** $\rho = \frac{k_t}{m k_b}$ yields closed-form expressions for both the optimal exposure duration $\tau_{\text{opt}}$ and the absolute kinetic ceiling on clean bystander-free editing $P_{\text{clean,max}}$:

$$\tau_{\text{opt}} = \frac{\ln(1 + \rho)}{k_t}, \qquad P_{\text{clean,max}} = \left(1 - \frac{1}{1 + \rho}\right)\left(1 + \rho\right)^{-1/\rho} = \frac{\rho}{(1 + \rho)^{1 + 1/\rho}}.$$

This derivation delivers a crucial engineering insight: pushing base-editor expression time or dose past $\tau_{\text{opt}}$ strictly *degrades* clean allele purity by converting clean single-edited alleles into mixed bystander alleles! Achieving $P_{\text{clean,max}} > 0.70$ requires $\rho > 9.6$, emphasizing why narrowing the activity window (raising $k_t/k_b$) outperforms simply boosting editor abundance.

### 3.2 Prime-Editing Flap-Equilibration Thermodynamics and Excision Coupling

In prime editing, the $3'$ edited flap ($F_3$) and $5'$ unedited flap ($F_5$) compete to anneal to the complementary DNA strand, differing in base-pairing enthalpy/entropy and mismatch penalty by $\Delta G_{\text{flap}}^\circ = \Delta G_{F_3}^\circ - \Delta G_{F_5}^\circ$. Under rapid local flap equilibration prior to endonucleolytic cleavage, Boltzmann statistics set the equilibrium ratio:

$$K_{\text{flap}} = \frac{[F_3\text{ annealed}]}{[F_5\text{ annealed}]} = \exp\!\left(-\frac{\Delta G_{\text{flap}}^\circ}{RT}\right).$$

Flap resolution becomes irreversible when cellular $5'$ flap endonuclease FEN1 excises the displaced unedited $5'$ flap (at rate $k_{\text{FEN1}}$ from the $F_3$-annealed state) versus $3'$ exonuclease trimming of the displaced edited $3'$ flap (at rate $k_{\text{exo}}$ from the $F_5$-annealed state). Combining pre-equilibrium occupancy with irreversible nuclease commitment yields the generalized kinetic flap-retention factor:

$$f_{\text{flap,kin}} = \frac{k_{\text{FEN1}} K_{\text{flap}}}{k_{\text{exo}} + k_{\text{FEN1}} K_{\text{flap}}} = \frac{K_{\text{flap,eff}}}{1 + K_{\text{flap,eff}}}, \qquad K_{\text{flap,eff}} = \frac{k_{\text{FEN1}}}{k_{\text{exo}}}\,\exp\!\left(-\frac{\Delta G_{\text{flap}}^\circ}{RT}\right).$$

Because a mismatch inside the edited $3'$ flap typically incurs $\Delta G_{\text{flap}}^\circ > 0$ (thermodynamically disfavoring $F_3$), efficient prime editing relies heavily on $k_{\text{FEN1}} \gg k_{\text{exo}}$ and multi-base silent mutations that evade host MMR excision.

### 3.3 Synthetic Negative-Feedback Dosage-Control Circuit Transfer Sensitivity

In gene-therapy cassettes where copy number varies widely across cells (Poisson or Negative Binomial VCN in Module 3), open-loop expression scales linearly with vector copy number ($P^* \propto \text{VCN}$), risking toxicity in high-copy tail cells. Consider a synthetic **negative-autoregulatory dosage-control circuit** (e.g., CRISPRi or synthetic zinc-finger repressor co-expressed with the transgene) where promoter synthesis rate $\alpha = \alpha_0\,\text{VCN}$ scales with copy number while protein $R$ represses its own promoter with Hill cooperativity $n$ and zero leak ($\beta_{\text{leak}} \approx 0$):

$$\frac{dR}{dt} = \frac{\alpha}{1 + (R/K_d)^n} - \gamma R.$$

At steady state, $\gamma R^* \left[1 + (R^*/K_d)^n\right] = \alpha$. Taking natural logarithms of both sides gives:

$$\ln \gamma + \ln R^* + \ln\!\left[1 + \left(\frac{R^*}{K_d}\right)^n\right] = \ln \alpha.$$

Differentiating implicitly with respect to $\ln \alpha$ yields the exact **closed-loop logarithmic dosage sensitivity** $S_\alpha^{R^*} = \frac{d\ln R^*}{d\ln \alpha}$:

$$\left[1 + \frac{n\,(R^*/K_d)^n}{1 + (R^*/K_d)^n}\right] \frac{d\ln R^*}{d\ln \alpha} = 1 \implies S_\alpha^{R^*} = \frac{1}{1 + n\,\frac{(R^*/K_d)^n}{1 + (R^*/K_d)^n}}.$$

Whereas an open-loop promoter has constant sensitivity $S_\alpha^{R^*} = 1$ (doubling VCN doubles protein), a strong negative-feedback loop ($R^* \gg K_d$) drives $S_\alpha^{R^*} \to \frac{1}{1 + n}$: at $n = 2$, $S_\alpha^{R^*} = 1/3$, compressing a $8$-fold VCN swing across transduced cells down to a mere $8^{1/3} = 2.0$-fold variation in steady-state transgene expression! Adding nonzero promoter leak $\beta_{\text{leak}} > 0$ restores $S_\alpha^{R^*} \to 1$ at very high copy numbers once leaky synthesis dominates regulated output.

## 4. Worked Example: Bystander Exposure Optimum, Prime Flap Yield, and CRISPRi Repression

Consider a synthetic ABE window with $p_t = 0.64$ and two identical bystanders ($p_b = 0.25$), a kinetic exposure model with $k_t = 0.60\text{ h}^{-1}$ and $m = 2$ bystanders at $k_b = 0.075\text{ h}^{-1}$, a prime-editing locus ($\eta_{\text{RT}} = 0.50$, $K_{\text{flap}} = 1.50$, $p_{\text{MMR}} = 0.60$), and a CRISPRi promoter ($\alpha = 95.0\text{ units/h}$, $\beta_{\text{leak}} = 5.0\text{ units/h}$, $n = 2$).

1. **Snapshot bystander-free ABE purity:**
   $$P_{\text{clean}} = 0.64 \times (1 - 0.25)^2 = 0.64 \times 0.5625 = 0.3600\quad (36.00\%),$$
   with mixed target+bystander alleles at $0.64 - 0.3600 = 0.2800$ ($28.00\%$).
2. **Optimal exposure time and maximum clean base-editing yield:**
   With $k_t = 0.60\text{ h}^{-1}$, $m = 2$, and $k_b = 0.075\text{ h}^{-1}$, selectivity ratio is $\rho = \frac{0.60}{2 \times 0.075} = 4.00$:
   $$\tau_{\text{opt}} = \frac{\ln(1 + 4.00)}{0.60} = \frac{1.6094}{0.60} = 2.682\text{ h}, \qquad P_{\text{clean,max}} = \frac{4.00}{5.00^{1.25}} = \frac{4.00}{7.4767} = 0.5350\quad (53.50\%).$$
   At $\tau_{\text{opt}}$, $p_t = 80.0\%$ and $(1 - p_b)^2 = 66.87\%$; extending exposure to $2\tau_{\text{opt}} = 5.36\text{ h}$ raises $p_t$ to $96.0\%$ but drops $P_{\text{clean}}$ to $0.960 \times 0.4472 = 42.93\%$!
3. **Prime editing yield and CRISPRi repression ceiling:**
   $$\eta_{\text{PE}} = 0.50 \times \frac{1.50}{1 + 1.50} \times 0.60 = 0.1800\quad (18.00\%),$$
   $$Y(0) = 100.0\text{ units/h}, \qquad Y(3K_d) = 5.0 + \frac{95.0}{1 + 3^2} = 14.5\text{ units/h} \implies \text{Fold} = \frac{100.0}{14.5} = 6.90\text{-fold},$$
   bounded above by the leaky-promoter saturation ceiling $100.0 / 5.0 = 20.0$-fold.

## 5. Quantitative Scaling & Regime Comparison Table

| Editing / Circuit Regime | Controlling Parameter / Criterion | Scaling Law | Functional Performance & Limit |
| --- | --- | --- | --- |
| Base editor (short exposure) | $\tau \ll \tau_{\text{opt}}$ | $P_{\text{clean}} \approx k_t \tau$, purity $\approx 1$ | High purity but low absolute edited yield |
| Base editor (optimal window) | $\rho = k_t / (m k_b)$, $\tau = \tau_{\text{opt}}$ | $P_{\text{clean,max}} = \rho / (1 + \rho)^{1+1/\rho}$ | Global maximum clean yield; further expression lowers purity |
| Prime editing (MMR active) | $K_{\text{flap,eff}}$, basal $p_{\text{MMR}}$ | $\eta_{\text{PE}} = \eta_{\text{RT}}\frac{K_{\text{flap,eff}}}{1+K_{\text{flap,eff}}} p_{\text{MMR}}$ | Single-base substitutions often reverted unless MMR is evaded |
| Open-loop CRISPRi promoter | $\beta_{\text{leak}} > 0$, $[R] \gg K_d$ | $\text{Fold}_{\max} = 1 + \alpha/\beta_{\text{leak}}$ | Leaky basal transcription imposes hard repression ceiling |
| Negative-feedback dosage clamp | $R^* \gg K_d$, cooperativity $n$, $\beta_{\text{leak}} \approx 0$ | $S_\alpha^{R^*} \to \frac{1}{1 + n}$ | Compresses VCN-driven expression variance by factor $(1+n)$ |
| Leak-dominated feedback failure | High copy number, $\beta_{\text{leak}}\text{VCN} \gg \alpha/(R/K_d)^n$ | $S_\alpha^{R^*} \to 1$ | Feedback saturation loses dosage buffering at extreme VCN |

## 6. Model Breakdown & Experimental Confounders

Independent-site deamination, two-state flap equilibria, and steady-state Hill transfer models break down under four experimental confounders:

1. **Processive deaminase cooperativity and RNA/DNA Cas-independent off-targets:** Some deaminase domains edit adjacent cytosines or adenines processively within a single R-loop dwell event (correlating $p_t$ and $p_b$ positively so $P_{\text{clean}}$ deviates from independent products), and high cytosolic editor levels cause Cas9-independent transcriptome-wide RNA deamination.
2. **pegRNA self-complementarity and $3'$ degradation:** Base-pairing between the pegRNA primer-binding site and spacer induces hairpin folding that suppresses $\eta_{\text{RT}}$ while exposed $3'$ pegRNA tails suffer exonuclease truncation, motivating engineered $3'$ pseudoknot motifs (epegRNAs) outside simple thermodynamic flap ratios.
3. **Epigenetic hysteresis and transcriptional burst noise:** KRAB/DNMT3L CRISPRoff repression establishes heritable DNA methylation memory that persists even after $[R] \to 0$ (breaking memoryless $Y([R])$ isotherms), while finite-copy transcriptional bursting introduces intrinsic noise that negative autoregulation can amplify if feedback delay exceeds transcript lifetime.
4. **Strict non-operational scope boundaries:** All kinetic parameters, flap equilibria, and circuit sensitivities are original synthetic pedagogical exercises; human therapeutic editing, sequence-specific guide selection, clinical endpoints, and wet-lab delivery recipes are strictly excluded.
