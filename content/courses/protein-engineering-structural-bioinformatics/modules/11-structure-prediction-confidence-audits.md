# Structure-Prediction Confidence Audits: pLDDT, PAE, TM-Score, RMSD & Domain-Hinge Traps

## Learning aims

Deep-learning macromolecular structure predictors (such as AlphaFold-class neural architectures) generate atomic coordinates for almost any amino-acid sequence in minutes. Yet raw PDB/mmCIF coordinate files look deceptively crisp and physically complete even when a loop is completely disordered or two domains are oriented arbitrarily! Responsible structural bioinformatics therefore treats **confidence auditing** as mandatory before feeding any predicted structure into docking, mutagenesis, or MD workflows. In this module we derive Root-Mean-Square Deviation ($\mathrm{RMSD}$) and prove its extreme vulnerability to flexible-tail outliers, formulate the length-normalized Template Modeling score ($\mathrm{TM\text{-}score}$), compute exact local Distance Difference Test ($\mathrm{lDDT}$) scores, and dissect **pLDDT versus Predicted Aligned Error (PAE)** matrices to catch the pervasive **domain-hinge trap**.

## Global structural similarity: RMSD versus TM-score

Suppose we compare a predicted 3D protein model against an experimentally determined reference structure of length $L$ residues by optimally superimposing their $\mathrm{C}_\alpha$ coordinates (Kabsch rotation/translation) to yield per-residue Euclidean distances $d_1, d_2, \dots, d_L$ (conventionally in angstroms, $\text{\AA}$, where $1\ \text{\AA} = 0.1\ \mathrm{nm}$).

### 1. Root-Mean-Square Deviation (RMSD) and tail-outlier inflation

The classical **$\mathrm{C}_\alpha$ RMSD** averages squared displacements across all $N$ aligned atoms:

$$\mathrm{RMSD} = \sqrt{\frac{1}{N}\sum_{i=1}^{N} d_i^2}.$$

If a structure partitions into $K$ distinct blocks (for example, a rigid folded core of fractional length $w_1$ with internal $\mathrm{RMSD}_1$ and a disordered flexible loop or terminal tail of fractional length $w_2 = 1 - w_1$ with $\mathrm{RMSD}_2$), exact quadratic additivity gives:

$$\mathrm{RMSD}_{\mathrm{global}} = \sqrt{w_1\,\mathrm{RMSD}_1^2 + w_2\,\mathrm{RMSD}_2^2}.$$

Because RMSD weights every error **quadratically** ($d_i^2$), a tiny $10\%$ floppy terminal tail displaced by $15\ \text{\AA}$ completely swamps a sub-angstrom $90\%$ folded core, inflating global RMSD from $1.00\ \text{\AA}$ all the way to $4.84\ \text{\AA}$! Furthermore, RMSD grows monotonically with protein chain length $L$: a $3.5\ \text{\AA}$ RMSD on a $40$-residue peptide represents a completely wrong fold, whereas a $3.5\ \text{\AA}$ RMSD on a $500$-residue multi-domain enzyme represents an accurate fold match.

### 2. Length-normalized Template Modeling score (TM-score)

To cure both outlier sensitivity and chain-length dependence, Zhang and Skolnick introduced the **$\mathrm{TM\text{-}score} \in (0, 1]$**, which weights each residue by a bounded Lorentzian kernel normalized by a length-dependent distance scale $d_0(L)$ (in $\text{\AA}$, for target length $L > 21$):

$$\begin{aligned}
d_0(L) &= 1.24\,(L - 15)^{1/3} - 1.8\ \text{\AA}, \\
\mathrm{TM\text{-}score} &= \frac{1}{L_{\mathrm{target}}} \sum_{i=1}^{L_{\mathrm{aligned}}} \frac{1}{1 + (d_i / d_0)^2}.
\end{aligned}$$

Notice how gracefully TM-score handles flexible tails: when $d_i \gg d_0$, the bounded term $\frac{1}{1 + (d_i/d_0)^2}$ smoothly approaches $0$ rather than exploding quadratically! Calibration across massive PDB structural benchmarks established two length-independent topological thresholds:
- $\mathrm{TM\text{-}score} \approx 0.17$: expected score between two unrelated random protein structures.
- $\mathrm{TM\text{-}score} \ge 0.50$: high probability that both structures share the **same global fold topology** (same CATH/SCOP fold).

## Derivation: Local superposition-free lDDT, pLDDT, and PAE domain-hinge traps

### 1. Local Distance Difference Test (lDDT) and pLDDT

Even TM-score requires a single global rigid-body superposition—meaning if a two-domain protein rotates around a flexible linker by $45^\circ$, *global* superposition fails to align both domains simultaneously! The **lDDT** metric avoids global superposition altogether by measuring, for each residue $i$, what fraction of inter-atomic distances $D_{ij}$ to all reference neighbors $j$ within an inclusion radius ($R_0 = 15\ \text{\AA}$) are preserved in the predicted model within four fixed tolerance thresholds $\tau \in \{0.5,\ 1.0,\ 2.0,\ 4.0\ \text{\AA}\}$:

$$\begin{aligned}
\mathrm{lDDT}_i &= \frac{1}{4}\sum_{\tau \in \{0.5, 1.0, 2.0, 4.0\}} \frac{1}{|N_i|} \sum_{j \in N_i} \mathbf{1}\!\left(\big|D_{ij}^{\mathrm{pred}} - D_{ij}^{\mathrm{ref}}\big| < \tau\right).
\end{aligned}$$

In neural structure predictors, **pLDDT** (scaled $0$ to $100$) is the model's per-residue predicted $\mathrm{lDDT\text{-}C}_\alpha$ accuracy:
- $\mathrm{pLDDT} > 90$: very high local backbone and often side-chain accuracy (suitable for careful local structural inspection).
- $70 \le \mathrm{pLDDT} \le 90$: reliable backbone fold prediction; side chains and loops require caution.
- $50 \le \mathrm{pLDDT} < 70$: low confidence; treat atomic coordinates skeptically.
- $\mathrm{pLDDT} < 50$: very low confidence—in isolation, contiguous low-pLDDT ribbons are typically strong predictors of **intrinsic conformational disorder** (IDRs) or regions that fold only upon binding a missing partner, NOT rigid low-energy helices or ribbons!

### 2. Predicted Aligned Error (PAE) and the domain-hinge trap

Because pLDDT evaluates strictly **local** neighbor distances ($< 15\ \text{\AA}$), it is **mathematically blind to long-range relative domain orientation**! That role belongs exclusively to the 2D **$L \times L$ Predicted Aligned Error (PAE)** matrix $\mathrm{PAE}_{ij}$ (in $\text{\AA}$), which reports the model's expected position error at residue $j$ when the predicted and true structures are aligned on the local backbone frame of residue $i$.

Consider the classic **domain-hinge trap**: a two-domain synthetic scaffold (`Domain A`, residues $1$–$100$; `Domain B`, residues $110$–$210$) connected by a flexible linker displays $\mathrm{pLDDT} = 93$ across both domains and clean low intra-domain PAE blocks ($2$–$4\ \text{\AA}$ along the diagonal), yet displays bright high off-diagonal inter-domain PAE blocks ($\mathrm{PAE}_{AB} = 22\ \text{\AA}$)! A naïve practitioner who checks only mean pLDDT ($> 90$) might run rigid docking inside the cleft *between* Domain A and Domain B—designing binders against a completely non-existent phantom interface whose true relative geometry is uncertain by $22\ \text{\AA}$! Auditing *both* pLDDT and the off-diagonal PAE blocks immediately catches this trap and restricts rigid structural modeling to individually well-packed domains (or low-PAE interfaces where inter-chain $\mathrm{PAE} \lesssim 5$–$8\ \text{\AA}$).

## Fully worked example

Audit predicted structural models of a benign $140$-residue synthetic teaching scaffold (`SynFold-11`):

1. **Global RMSD inflation by a $10\%$ disordered loop:**
   A $100$-residue prediction has a $90$-residue folded core ($w_1 = 0.90$) at $\mathrm{RMSD}_1 = 1.00\ \text{\AA}$ and a $10$-residue flexible loop ($w_2 = 0.10$) at $\mathrm{RMSD}_2 = 15.0\ \text{\AA}$:

$$\begin{aligned}
\mathrm{RMSD}_{\mathrm{global}} &= \sqrt{0.90(1.00)^2 + 0.10(15.0)^2} = \sqrt{0.90 + 22.50} = \sqrt{23.40} = 4.837\ \text{\AA}.
\end{aligned}$$

   (In a parallel variant with $w_1 = 0.80$ at $1.20\ \text{\AA}$ and $w_2 = 0.20$ at $10.0\ \text{\AA}$, $\mathrm{RMSD}_{\mathrm{global}} = \sqrt{0.80(1.44) + 0.20(100)} = \sqrt{21.152} = 4.599\ \text{\AA}$.) Similarly, for four aligned residues with displacements $0.8, 1.0, 1.2,$ and $6.0\ \text{\AA}$:

$$\begin{aligned}
\mathrm{RMSD} &= \sqrt{\frac{0.64 + 1.00 + 1.44 + 36.00}{4}} = \sqrt{\frac{39.08}{4}} = \sqrt{9.77} = 3.126\ \text{\AA}.
\end{aligned}$$

2. **TM-score length scale $d_0(L)$ and block TM-score for $L = 140$:**
   Because $L - 15 = 125 = 5^3$, the exact length scale is:

$$\begin{aligned}
d_0(140) &= 1.24 \times (140 - 15)^{1/3} - 1.8 = 1.24 \times 5.0 - 1.8 = 6.20 - 1.80 = 4.40\ \text{\AA}.
\end{aligned}$$

   Now suppose $112$ core residues align within $d_i = 1.10\ \text{\AA}$ ($d_i / d_0 = 0.25$) while $28$ flexible tail residues sit at $d_i = 8.80\ \text{\AA}$ ($d_i / d_0 = 2.00$):

$$\begin{aligned}
\mathrm{TM\text{-}score} &= \frac{1}{140}\left[\frac{112}{1 + (0.25)^2} + \frac{28}{1 + (2.00)^2}\right] \\
&= \frac{1}{140}\left[\frac{112}{1.0625} + \frac{28}{5.0}\right] = \frac{105.4118 + 5.6000}{140} = 0.7929.
\end{aligned}$$

   Despite the $28$-residue tail inflating global RMSD to $4.05\ \text{\AA}$, $\mathrm{TM\text{-}score} = 0.793 \gg 0.50$ cleanly identifies the exact shared fold!

3. **Single-residue lDDT calculation:**
   Suppose residue $i$ has $10$ neighbor reference distances within $15\ \text{\AA}$, of which $10, 9, 8,$ and $5$ satisfy distance errors below $4.0, 2.0, 1.0,$ and $0.5\ \text{\AA}$ respectively:

$$\begin{aligned}
\mathrm{lDDT}_i &= \frac{1}{4}\left(\frac{10}{10} + \frac{9}{10} + \frac{8}{10} + \frac{5}{10}\right) = \frac{3.2}{4} = 0.800 \quad (80.0\%).
\end{aligned}$$

## Regimes, model breakdown and biosafety/non-clinical scope

Neural structure-prediction confidence scores (pLDDT, PAE, ipTM) are remarkably well-calibrated on well-folded globular monomers from deep MSAs, yet fail systematically in four critical regimes:
- **Single-point destabilizing mutations:** Standard MSA-conditioned structure predictors frequently predict an almost identical high-pLDDT wild-type backbone even for a core mutation that completely unfolds the protein experimentally! Never mistake high mutant pLDDT for thermodynamic folding stability $\Delta G_u$.
- **Alternative conformational states and allostery:** Static single-state predictions typically collapse onto the most PDB-abundant apo or holo state, hiding cryptic pockets, fold-switching proteins, and kinetic conformational ensembles.
- **Missing cofactors, metals, post-translational modifications, and oligomer stoichiometry:** Omitting an obligate structural $\mathrm{Zn}^{2+}$ ion, heme cofactor, or homodimeric partner distorts local active-site geometry even when global pLDDT looks high.
- **Hallucinated low-pLDDT ribbons:** Long stretches below $\mathrm{pLDDT} < 50$ represent high uncertainty/disorder and must be trimmed or treated as dynamic ensembles before docking or surface-area analysis.

All structural models, coordinate displacements, and confidence tables in this module are strictly benign `synthetic-original` computational teaching examples. This package is unreviewed, formative-only, non-clinical, and non-GMP, with zero clinical diagnostic or hazardous biological agent design content.
