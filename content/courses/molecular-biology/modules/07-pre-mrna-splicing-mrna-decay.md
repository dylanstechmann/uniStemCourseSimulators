# Pre-mRNA Splicing, Splice-Site Information Content, Isoform Ratios, and mRNA Decay

**Course:** Molecular Biology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or wet-lab protocol claims.

## 1. Spliceosome Catalysis and Cotranscriptional Splicing

Eukaryotic protein-coding pre-mRNAs are interrupted by introns flanked by conserved $5'$ splice sites ($\text{GU}$), branch-point adenosines ($\text{A}$), polypyrimidine tracts, and $3'$ splice sites ($\text{AG}$). The spliceosome ($\text{U1, U2, U4/U6, U5}$ snRNPs plus $\sim 100$ proteins) executes two sequential $\text{S}_\text{N}2$ transesterification reactions without net ATP hydrolysis in bond chemistry (ATP/GTP is consumed by DEAD/DEAH-box helicases to enforce fidelity and structural rearrangements):
1. The branch-point $2'\text{-OH}$ attacks the $5'$ splice-site phosphate, forming a lariat intermediate and free $5'$ exon.
2. The $5'$ exon $3'\text{-OH}$ attacks the $3'$ splice-site phosphate, ligating the exons and releasing the intron lariat.

Because spliceosome assembly begins **cotranscriptionally**, RNA polymerase II elongation speed directly influences alternative exon inclusion: slower elongation widens the kinetic window for weak upstream $3'$ splice sites to recruit U2AF/U2 before a stronger downstream competitor emerges (**kinetic coupling**).

## 2. Position Weight Matrices and Splice-Site Information Content

How much sequence specificity resides in a short splice motif? Given a multiple alignment of $N$ functional splice sites across positions $i = 1, \dots, L$, let $p_{i,b}$ be the frequency of nucleotide $b \in \{\text{A, C, G, U}\}$ at position $i$ and $q_b$ be the background genomic base frequency (typically $q_b = 0.25$ for uniform models). The **information content** (relative entropy / Kullback–Leibler divergence) at position $i$ in **bits** is:

$$I_i = \sum_{b \in \{\text{A,C,G,U}\}} p_{i,b} \log_2\!\left(\frac{p_{i,b}}{q_b}\right), \qquad I_{\text{total}} = \sum_{i=1}^{L} I_i.$$

An invariant position ($p_{i,\text{G}} = 1$, others $0$) under uniform $q_b = 0.25$ contributes $\log_2(1 / 0.25) = 2.00\text{ bits}$, whereas a completely uninformative position ($p_{i,b} = 0.25$) contributes $0\text{ bits}$.

To score an individual candidate sequence $s = (b_1, \dots, b_L)$, the **Position Weight Matrix (PWM) log-odds score** is:

$$S(s) = \sum_{i=1}^{L} \log_2\!\left(\frac{p_{i,b_i}}{q_{b_i}}\right).$$

Under Berg–von Hippel thermodynamic approximation, $S(s)$ scales linearly with $-\Delta G_{\text{bind}} / (k_B T \ln 2)$, connecting sequence information directly to U1 snRNA / U2AF binding affinity.

## 3. Kinetic Competition in Alternative Splicing

Consider a skipped-exon locus where a nascent pre-mRNA intermediate $P$ commits irreversibly to exon inclusion ($I$) at rate $k_{\text{inc}}$ or exon skipping ($S$) at rate $k_{\text{skip}}$, while unspliced pre-mRNA degrades or clears at rate $k_{\text{deg}}$. If both isoforms subsequently decay at rates $\gamma_I$ and $\gamma_S$:

$$\frac{d[I]}{dt} = k_{\text{inc}}[P] - \gamma_I [I], \qquad \frac{d[S]}{dt} = k_{\text{skip}}[P] - \gamma_S [S].$$

At steady state, the **Percent Spliced In ($\Psi$, PSI)** ratio is:

$$\Psi = \frac{[I]_{\text{ss}}}{[I]_{\text{ss}} + [S]_{\text{ss}}} = \frac{k_{\text{inc}} / \gamma_I}{k_{\text{inc}} / \gamma_I + k_{\text{skip}} / \gamma_S}.$$

Notice a crucial subtlety: if exon skipping introduces a **premature termination codon (PTC)**, **nonsense-mediated decay (NMD)** accelerates $\gamma_S \gg \gamma_I$, inflating steady-state $\Psi$ even when splicing flux itself favors skipping! Measuring steady-state isoform ratios without accounting for differential mRNA decay confounds splicing regulation with post-transcriptional turnover.

## 4. mRNA Production–Decay Balance, Half-Life, and Dynamic Response Time

For a single mRNA species synthesized at rate $\alpha_m\ (\text{molecules/min})$ and cleared by first-order deadenylation/decapping/exosome decay at rate $\gamma_m\ (\text{min}^{-1})$ (plus cell-division dilution $\mu_{\text{div}}$ if dividing):

$$\frac{dm}{dt} = \alpha_m - \gamma_{\text{eff}}\,m, \qquad \gamma_{\text{eff}} = \gamma_m + \mu_{\text{div}}.$$

The steady-state abundance and half-life are:

$$m_{\text{ss}} = \frac{\alpha_m}{\gamma_{\text{eff}}}, \qquad t_{1/2} = \frac{\ln 2}{\gamma_{\text{eff}}}.$$

Upon a step change in transcription rate from $\alpha_1$ to $\alpha_2$ at $t = 0$, the trajectory relaxes exponentially as $m(t) = m_2 + (m_1 - m_2)e^{-\gamma_{\text{eff}} t}$. **Response time depends solely on the decay rate $\gamma_{\text{eff}}$, not on the synthesis rate $\alpha_m$!** Reaching $50\%$ of the new steady state takes exactly $t_{1/2} = \ln 2 / \gamma_{\text{eff}}$, explaining why rapid-response regulatory transcripts carry destabilizing AU-rich elements or NMD-linked introns.

## 5. Worked Example: Splice Information Content, NMD-Skewed PSI, and mRNA Relaxation

Consider a synthetic alternative exon `SynthExon-7B`.

1. **Position information content:** At a single splice-site position with uniform background $q_b = 0.25$ and observed base probabilities $(p_{\text{A}}, p_{\text{C}}, p_{\text{G}}, p_{\text{U}}) = (0.50, 0.00, 0.50, 0.00)$:
   $$I_i = 0.50 \log_2\!\left(\frac{0.50}{0.25}\right) + 0.50 \log_2\!\left(\frac{0.50}{0.25}\right) = 0.50(1) + 0.50(1) = 1.00\text{ bit}.$$
2. **NMD-skewed $\Psi$:** Suppose splicing kinetics produce inclusion at $k_{\text{inc}} = 0.30\text{ min}^{-1}$ and PTC-containing skipping at $k_{\text{skip}} = 0.60\text{ min}^{-1}$ (so true nascent inclusion fraction is $0.30 / 0.90 = 0.3333$). If $\gamma_I = 0.050\text{ min}^{-1}$ ($t_{1/2,I} = 13.86\text{ min}$) and NMD accelerates $\gamma_S = 0.300\text{ min}^{-1}$ ($t_{1/2,S} = 2.31\text{ min}$), then:
   $$\frac{k_{\text{inc}}}{\gamma_I} = 6.00, \qquad \frac{k_{\text{skip}}}{\gamma_S} = 2.00 \implies \Psi_{\text{ss}} = \frac{6.00}{6.00 + 2.00} = 0.750.$$
   NMD flips apparent inclusion from $33.3\%$ nascent flux to $75.0\%$ steady-state RNA!
3. **Decay relaxation:** If mRNA synthesis drops to zero from $m_0 = 80.0\text{ molecules}$ with $\gamma_{\text{eff}} = 0.100\text{ min}^{-1}$, then $t_{1/2} = \ln 2 / 0.100 = 6.931\text{ min}$ and at $t = 20.0\text{ min}$, $m(20) = 80.0\,e^{-2.00} = 10.83\text{ molecules}$.

## 6. Model Assumptions and Non-Operational Boundaries

PWM scoring assumes statistical independence across base positions (ignoring pairwise RNA secondary structure across splice junctions), and first-order decay assumes non-saturating deadenylase/NMD machinery. All motif frequencies and rate constants are synthetic educational models; no clinical splice-variant pathogenicity classification or antisense oligonucleotide dosing guidance is provided.
