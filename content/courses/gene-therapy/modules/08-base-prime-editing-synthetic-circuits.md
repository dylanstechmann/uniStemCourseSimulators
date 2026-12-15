# Base Editing, Prime Editing, and Synthetic Transcriptional / Epigenetic Circuits

**Course:** Gene Therapy (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab viral-packaging protocol claims.

## 1. Base Editing Kinetic Windows and Bystander Probabilities

Cytosine base editors (CBEs, converting $\text{C}\cdot\text{G} \to \text{T}\cdot\text{A}$) and adenine base editors (ABEs, converting $\text{A}\cdot\text{T} \to \text{G}\cdot\text{C}$) fuse a catalytically impaired Cas9 nickase (nCas9) to a single-stranded DNA deaminase, avoiding double-strand breaks. Upon R-loop formation, the displaced single-stranded protospacer exposes a narrow editing activity window (typically positions $4\text{–}8$ counting from the PAM-distal $5'$ end). If a target window contains one desired nucleotide edited with probability $p_t$ and $m$ adjacent bystander nucleotides of the same base edited independently with probabilities $p_{b,1}, \dots, p_{b,m}$, the probability of achieving **clean, bystander-free target editing** is:

$$P_{\text{clean}} = p_t \prod_{j=1}^{m} (1 - p_{b,j}).$$

When all $m$ bystanders share equal conversion probability $p_b$, $P_{\text{clean}} = p_t\,(1 - p_b)^m$, while the probability of generating at least one unwanted bystander edit alongside the target edit is $p_t\,[1 - (1 - p_b)^m]$. Narrowing the deaminase linker or introducing catalytic-pocket mutations reduces $p_b$ more strongly than $p_t$, sharply increasing the purity ratio $P_{\text{clean}} / p_t$.

## 2. Prime Editing Flap Equilibrium and Transcriptional Hill Switching

Prime editors (PE2/PE3) fuse nCas9(H840A) to an engineered reverse transcriptase programmed by a prime editing guide RNA (pegRNA) carrying a primer-binding site and reverse-transcription template. After nicking and reverse transcription synthesize a $3'$ edited DNA flap, the edited $3'$ flap competes against the unedited $5'$ genomic flap for duplex annealing with equilibrium ratio $K_{\text{flap}} = [3'\text{-flap annealed}] / [5'\text{-flap annealed}]$, followed by cellular mismatch repair (MMR) bias toward the edited strand with retention probability $p_{\text{MMR}}$:

$$\eta_{\text{PE}} = \eta_{\text{RT}}\left(\frac{K_{\text{flap}}}{1 + K_{\text{flap}}}\right) p_{\text{MMR}}.$$

Inhibition or evasion of host MMR raises $p_{\text{MMR}}$ toward $1$, whereas MMR recognition of single-base mismatches reverts a substantial fraction of heteroduplex intermediates back to wild type.

For reversible gene modulation without DNA sequence change, nuclease-dead dCas9 fused to transcriptional activators (CRISPRa) or repressors (CRISPRi, e.g., KRAB/DNMT3L) regulates promoter output $Y$ via a Hill binding isotherm. With repressor complex concentration $[R]$, dissociation constant $K_d$, Hill coefficient $n$, basal leaky rate $\beta_{\text{leak}}$, and maximal expression $\alpha$:

$$Y([R]) = \beta_{\text{leak}} + \frac{\alpha}{1 + ([R]/K_d)^n}, \qquad \text{Fold Repression} = \frac{Y(0)}{Y([R])}.$$

Notice that leaky basal transcription $\beta_{\text{leak}} > 0$ imposes a hard ceiling on maximum achievable fold repression: as $[R]/K_d \to \infty$, fold repression saturates at $(\beta_{\text{leak}} + \alpha)/\beta_{\text{leak}}$.

## 3. Worked Example: Bystander Purity, Prime Flap Yield, and CRISPRi Ceiling

Consider a synthetic ABE window containing one target adenine ($p_t = 0.64$) and two identical bystander adenines ($p_b = 0.25$ each), a prime editing locus with $\eta_{\text{RT}} = 0.50$, $K_{\text{flap}} = 1.50$, and $p_{\text{MMR}} = 0.60$, and a CRISPRi promoter with $\alpha = 95.0\text{ units/h}$ and $\beta_{\text{leak}} = 5.0\text{ units/h}$.

1. **Bystander-free ABE purity:**
   $$P_{\text{clean}} = 0.64 \times (1 - 0.25)^2 = 0.64 \times 0.5625 = 0.3600\quad (36.00\%).$$
   Mixed alleles carrying both target and at least one bystander edit occur at $0.64 - 0.3600 = 0.2800$ ($28.00\%$).
2. **Prime editing yield:**
   $$\eta_{\text{PE}} = 0.50 \times \frac{1.50}{1 + 1.50} \times 0.60 = 0.50 \times 0.60 \times 0.60 = 0.1800\quad (18.00\%).$$
3. **CRISPRi dynamic-range ceiling and occupancy at $[R] = 3 K_d$, $n = 2$:**
   $$Y(0) = 100.0\text{ units/h}, \qquad Y(3K_d) = 5.0 + \frac{95.0}{1 + 3^2} = 5.0 + 9.5 = 14.5\text{ units/h},$$
   giving fold repression $100.0 / 14.5 = 6.90$-fold (compared to the saturation ceiling $100.0 / 5.0 = 20.0$-fold).

## 4. Model Assumptions and Scope Boundaries

Independent bystander site probabilities ignore sequence-context cooperativity and deaminase dwell-time coupling across neighboring bases, and the two-state flap equilibrium omits secondary-structure hairpins in longer pegRNA templates. All parameters are synthetic analytical examples; human therapeutic editing, sequence-specific guide selection, and clinical trial endpoints are excluded.
