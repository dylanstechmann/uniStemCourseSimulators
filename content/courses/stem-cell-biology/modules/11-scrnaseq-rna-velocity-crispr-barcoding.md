# Single-Cell Transcriptomics, RNA Velocity ODEs, and CRISPR Lineage Barcoding

**Course:** Stem Cell Biology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or wet-lab culture claims.

## 1. Transcriptomic Manifolds, Pseudotime, and Dimensionality Pitfalls

Single-cell RNA sequencing (**scRNA-seq**) captures static snapshots of thousands of gene counts per cell, enabling reconstruction of continuous differentiation manifolds and **pseudotime** orderings $\tau(\mathbf{x})$ along developmental trajectories. However, a static gene-expression manifold is fundamentally **directionless**: from expression coordinates $\mathbf{x}$ alone, a trajectory connecting state $A$ to state $B$ cannot distinguish forward differentiation ($A \to B$), dedifferentiation ($B \to A$), or reversible oscillatory switching without additional temporal or causal constraints.

Moreover, nonlinear embeddings (such as UMAP or t-SNE) preserve local neighborhood topology at the expense of global Euclidean distances and cell-density volumes; computing differentiation rates directly from 2D embedding step lengths produces spurious accelerations and bottlenecks. Quantitative dynamics therefore rely on **unspliced/spliced RNA velocity** and **heritable CRISPR lineage barcoding**.

## 2. Spliced and Unspliced RNA Velocity ODEs

During transcription, RNA Polymerase II produces nascent **unspliced pre-mRNA ($u$)** at gene-specific transcription rate $\alpha(t)$, which is converted into mature **spliced mRNA ($s$)** at splicing rate constant $\beta$ ($\text{h}^{-1}$) and degraded at decay rate constant $\gamma$ ($\text{h}^{-1}$):

$$\frac{du}{dt} = \alpha(t) - \beta u, \qquad \frac{ds}{dt} = \beta u - \gamma s.$$

The instantaneous **RNA velocity** of spliced mRNA is $v(t) = \frac{ds}{dt} = \beta u - \gamma s$. Notice the diagnostic phase-portrait geometry in the $(s, u)$ plane:
- At **transcriptional steady state** ($du/dt = 0$ and $ds/dt = 0$), $\beta u^* = \gamma s^*$, defining the **steady-state diagonal line** $u^* = (\gamma / \beta) s^*$.
- During **transcriptional induction** ($\alpha$ jumps upward), $u$ rises rapidly before $s$ catches up, placing cells **above** the steady-state line ($u > (\gamma/\beta) s \implies v = \beta u - \gamma s > 0$).
- During **transcriptional repression** ($\alpha$ drops toward zero), $u$ decays rapidly while residual $s$ persists, placing cells **below** the steady-state line ($u < (\gamma/\beta) s \implies v < 0$).

In the common normalized parametrization setting $\beta = 1$ (measuring time in units of $1/\beta$), the steady-state slope is $\tilde{\gamma} = \gamma / \beta$, and normalized velocity is $\tilde{v} = u - \tilde{\gamma} s$. Crucially, RNA velocity fails when splicing or degradation kinetics shift across cell states (**kinetic regime breaks**), when introns are absent or unspliced reads are dominated by internal poly-A priming artifacts, or during rapid bursts shorter than $1/\gamma$.

## 3. CRISPR Lineage Barcoding and Barcode Collision Bounds

To reconstruct true **cell division phylogenies** independently of transcriptional state, CRISPR–Cas9 lineage-recording arrays introduce cumulative stochastic heritable indels ("scars") at $M$ target sites during development. If each target site $j$ starts unedited and transitions irreversibly to one of $K_s$ distinct scar outcomes with probability $p_e$ per window, two cells sharing an identical scar allele do **not** automatically share a unique common ancestor—they may have undergone **homoplasy (convergent barcode collision)**!

For two independent lineages editing a single target locus that has $K_s$ equally likely scar alleles (ignoring unedited outcomes for collision among edited scars, each occurring with probability $1/K_s$), the probability that two independent edits produce the **exact same scar** by chance is $1/K_s$. Across $L_s$ independently edited sites in a cassette, the collision probability drops exponentially as $K_s^{-L_s}$—whereas if one specific microhomology-mediated end joining (MMEJ) deletion dominates with probability $p_{\max} \gg 1/K_s$, the single-site collision probability jumps to $\sum_{a=1}^{K_s} p_a^2 \ge p_{\max}^2$!

Similarly, in static random barcode libraries of diversity $B$ unique tags used to label $N_c$ founder stem cells with replacement, the expected number of **double-labeled or colliding founder pairs** follows the classic birthday-paradox / Poisson approximation:

$$P(\text{at least one collision among } N_c\text{ founders}) \approx 1 - \exp\!\left(-\frac{N_c (N_c - 1)}{2 B}\right) \approx \frac{N_c^2}{2 B} \quad (N_c \ll \sqrt{B}).$$

## 4. Worked Example: RNA Velocity Sign Reconciliation and Barcode Collision Risk

Consider synthetic lineage-tracing model `SynthSingleCell-11A`:

1. **RNA velocity calculation:** A marker gene has splicing rate $\beta = 1.60\text{ h}^{-1}$ and spliced mRNA decay rate $\gamma = 0.40\text{ h}^{-1}$. In cell cluster C1, measured counts are $u = 15.0$ and $s = 40.0$.
   - Steady-state predicted $u$ at $s = 40.0$: $u_{\text{eq}} = (\gamma/\beta) s = (0.40 / 1.60)(40.0) = 10.0$. Because $u = 15.0 > 10.0$, the gene is actively **inducing**:
     $$v = \beta u - \gamma s = 1.60(15.0) - 0.40(40.0) = 24.0 - 16.0 = +8.00\text{ h}^{-1}.$$
   - In cluster C2 with $u = 6.0$ and $s = 40.0$, $v = 1.60(6.0) - 0.40(40.0) = 9.6 - 16.0 = -6.40\text{ h}^{-1}$ (active repression).
2. **CRISPR scar collision check:** Suppose a CRISPR scar site has $4$ unequal alleles with probabilities $(0.50, 0.25, 0.15, 0.10)$. The single-site homoplasy probability for two independent edits is:
   $$P_{\text{coll,1}} = 0.50^2 + 0.25^2 + 0.15^2 + 0.10^2 = 0.2500 + 0.0625 + 0.0225 + 0.0100 = 0.3450 \quad (34.5\%!).$$
   Even with $4$ nominal alleles, the dominant MMEJ scar ($0.50$) makes pairwise collision $38\%$ higher than uniform ($4 \times 0.25^2 = 0.250$). Requiring $L_s = 3$ independent sites reduces joint collision across all 3 sites to $0.3450^3 = 0.04106$ ($4.11\%$).

## 5. Model Assumptions and Non-Operational Boundaries

Constant-rate RNA velocity ODEs assume spatially homogeneous splicing/decay rates across the manifold, steady capture efficiency, and no poly-A internal priming bias; barcode collision estimates assume independent editing across sites without large multi-site deletions that excise intermediate scars. All numbers are synthetic mathematical inputs with no wet-lab sequencing protocol or diagnostic threshold implied.
