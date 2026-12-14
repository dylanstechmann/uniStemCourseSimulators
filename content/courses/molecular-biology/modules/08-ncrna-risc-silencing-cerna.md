# Non-Coding RNA, RISC Kinetic Turnover, and Competitive Endogenous Sequestration

**Course:** Molecular Biology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or wet-lab protocol claims.

## 1. Small Non-Coding RNA Biogenesis and RISC Architecture

MicroRNAs (miRNAs) and small interfering RNAs (siRNAs) are $\sim 21\text{–}23\text{ nt}$ non-coding guides loaded into **Argonaute (AGO)** proteins within the RNA-induced silencing complex (RISC).
- **miRNA pathway:** Endogenous pri-miRNA hairpins are cleaved in the nucleus by Drosha–DGCR8 ($\text{pre-miRNA}$), exported via Exportin-5, and trimmed in the cytoplasm by Dicer. Upon guide-strand loading into AGO, the **seed region** (nucleotides $2\text{–}8$ from the $5'$ end) nucleates pairing with partially complementary $3'$ UTR sites, recruiting GW182/TNRC6, deadenylases (CCR4–NOT), and decapping factors to accelerate mRNA decay and inhibit translation initiation.
- **siRNA pathway:** Fully complementary guide–target duplexes trigger direct endonucleolytic slicing by catalytic AGO2 between target nucleotides opposite guide positions $10$ and $11$, yielding rapid catalytic turnover.

## 2. Michaelis–Menten RISC Kinetics and Fold-Repression Limits

Suppose free target mRNA $M$ is transcribed at rate $\alpha_m$ and cleared basally at rate $\gamma_m$. Active RISC complex $E_{\text{RISC}}$ (total concentration $E_T$) binds $M$ reversibly (dissociation constant $K_M = (k_{-1} + k_{\text{cat}}) / k_1$) and triggers accelerated cleavage/deadenylation at rate $k_{\text{cat}}$ (with catalytic efficiency $k_{\text{cat}} / K_M$).

In the **unsaturated linear regime** ($[M] \ll K_M$ and free RISC $E_{\text{free}} \approx E_T$), the effective mRNA decay rate increases from $\gamma_m$ to:

$$\gamma_{\text{eff}} = \gamma_m + k_{\text{RISC}}, \qquad k_{\text{RISC}} = \frac{k_{\text{cat}} E_T}{K_M}.$$

The steady-state target abundance drops by a **repression factor**:

$$R_{\text{miR}} = \frac{m_{\text{ss}}(E_T)}{m_{\text{ss}}(0)} = \frac{\gamma_m}{\gamma_m + k_{\text{cat}} E_T / K_M} = \frac{1}{1 + k_{\text{RISC}} / \gamma_m}.$$

Notice two critical physical insights:
1. Long-lived mRNAs (small basal $\gamma_m$) suffer **stronger** fractional steady-state knockdown for a fixed $k_{\text{RISC}}$ than rapidly turning-over mRNAs (large $\gamma_m$).
2. Under **saturating target abundance** ($[M] \gg K_M$), RISC becomes titrated by bound targets ($[EM] \approx E_T$), capping cleavage velocity at $V_{\max} = k_{\text{cat}} E_T$ and weakening per-molecule repression!

## 3. Stoichiometric Sequestration and Competitive Endogenous RNA (ceRNA) Thresholds

When two or more RNAs—for instance, target mRNA $M_1$ and a competing non-coding sponge/lncRNA/circRNA $M_2$—share binding sites for the same limiting miRNA pool $E_T$, mass-action conservation creates indirect **crosstalk (ceRNA coupling)** without physical interaction between $M_1$ and $M_2$.

In a stoichiometric titration model where free miRNA concentration is $E_{\text{free}}$ and species $i \in \{1, 2\}$ binds with dissociation constant $K_{d,i}$ (with $n_i$ sites per molecule, total site flux $\alpha_i n_i$):

$$E_T = E_{\text{free}} + \sum_{i} [E M_i], \qquad [M_i]_{\text{free}} = \frac{\alpha_{i}}{\gamma_i + \lambda_i E_{\text{free}}}.$$

Crucially, **substantial ceRNA derepression occurs only near a stoichiometric threshold** where the total miRNA-binding site flux of the sponge matches or exceeds the total miRNA supply rate/copy number ($\sum n_2 [M_2] \gtrsim E_T$). When a miRNA is vastly more abundant than the putative sponge ($E_T \gg n_2 [M_2]$), changing $M_2$ by twofold leaves $E_{\text{free}}$ practically unchanged, producing negligible crosstalk!

## 4. Feed-Forward Buffering via Co-Expressed Intronic miRNAs

Many metazoan miRNAs sit inside introns of host protein-coding genes or are co-activated with a transcription factor that drives both a target mRNA and its repressor miRNA (an **incoherent feed-forward loop**). If transcription factor $X$ drives both $M$ ($\alpha_m \propto X$) and miRNA $E_T$ ($\propto X$) in the linear regime ($k_{\text{RISC}} = c X$), then:

$$m_{\text{ss}}(X) = \frac{a X}{\gamma_m + c X} \xrightarrow{c X \gg \gamma_m} \frac{a}{c},$$

buffering steady-state protein output against upstream transcriptional bursts and gene-dosage noise!

## 5. Worked Example: RISC Knockdown, Target Saturation, and ceRNA Stoichiometry

Consider a synthetic transcript `SynthRNA-8A` synthesized at $\alpha_m = 4.00\text{ nM/h}$ with basal decay $\gamma_m = 0.200\text{ h}^{-1}$ ($m_0 = 20.0\text{ nM}$).

1. **Unsaturated RISC repression:** Active RISC at $E_T = 2.00\text{ nM}$ has $K_M = 10.0\text{ nM}$ and $k_{\text{cat}} = 0.400\text{ h}^{-1}$ ($k_{\text{cat}}/K_M = 0.040\text{ nM}^{-1}\text{h}^{-1}$). Then $k_{\text{RISC}} = 0.040 \times 2.00 = 0.080\text{ h}^{-1}$? Wait—let's check with $k_{\text{cat}} = 3.00\text{ h}^{-1}$: $k_{\text{RISC}} = (3.00 \times 2.00) / 10.0 = 0.600\text{ h}^{-1}$. Total clearance becomes $\gamma_{\text{eff}} = 0.200 + 0.600 = 0.800\text{ h}^{-1}$, reducing $m_{\text{ss}}$ from $20.0\text{ nM}$ to $4.00 / 0.800 = 5.00\text{ nM}$ ($4.0\times$ repression, $R_{\text{miR}} = 0.250$).
2. **Consistency check on unsaturation:** At $m_{\text{ss}} = 5.00\text{ nM}$, the ratio $m_{\text{ss}} / K_M = 0.50$ is already moderate, so exact Michaelis–Menten steady state satisfies $\alpha_m = \gamma_m m + \frac{V_{\max} m}{K_M + m}$ with $V_{\max} = 6.00\text{ nM/h}$: solving $0.200\,m + \frac{6.00\,m}{10.0 + m} = 4.00 \implies 0.200 m^2 + 4.00 m - 40.0 = 0 \implies m = 7.32\text{ nM}$! Comparing linear ($5.00\text{ nM}$) vs. saturating ($7.32\text{ nM}$) shows how even moderate target occupancy ($[M]/K_M \sim 0.7$) noticeably blunts repression.
3. **Stoichiometric sponge threshold:** If $E_T = 1000\text{ molecules/cell}$ and a synthetic competing RNA carries $n_2 = 5$ equivalent high-affinity sites, sequestering $80\%$ of the miRNA pool requires at least $800 / 5 = 160\text{ bound sponge molecules/cell}$—far above typical low-copy lncRNAs ($\sim 1\text{–}10\text{ copies/cell}$).

## 6. Model Assumptions and Non-Operational Boundaries

Single-pool well-mixed RISC kinetics omit spatial P-body sequestration, seed-mismatch cooperativity between adjacent $3'$ UTR sites, and miRNA turnover triggered by target-directed miRNA degradation (TDMD). All copy numbers, $K_M$, and cleavage rates are synthetic mathematical parameters; no therapeutic siRNA/miRNA dosing, delivery formulation, or clinical diagnostic biomarker cutoffs are covered.
