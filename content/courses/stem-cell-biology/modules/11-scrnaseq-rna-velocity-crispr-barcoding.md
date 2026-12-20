# Single-Cell Transcriptomics, RNA Velocity ODEs, and CRISPR Lineage Barcoding

**Course:** Stem Cell Biology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or wet-lab culture claims.

## 1. Transcriptomic Manifolds, Pseudotime, and Dimensionality Pitfalls

Single-cell RNA sequencing (**scRNA-seq**) captures static transcript snapshots across thousands of genes per cell, enabling reconstruction of continuous differentiation manifolds and **pseudotime** orderings $\tau(\mathbf{x})$ along developmental trajectories. However, a static gene-expression manifold is fundamentally **directionless**: from expression coordinates $\mathbf{x}$ alone, a path connecting state $A$ to state $B$ cannot distinguish forward commitment ($A \to B$), dedifferentiation ($B \to A$), or reversible transcriptional oscillation without causal temporal information.

Furthermore, nonlinear 2D embeddings (UMAP, t-SNE) preserve local neighborhood graphs while distorting global Euclidean distances and cell-density volumes; inferring differentiation velocities directly from 2D step lengths generates spurious accelerations and bottlenecks. Quantitative trajectory inference therefore couples **unspliced/spliced RNA velocity ODEs** with **heritable CRISPR lineage barcoding**.

## 2. First-Principles Derivation: Analytic RNA Velocity Phase Portraits and CRISPR Barcode Coalescence Bounds

### 2.1 Spliced/Unspliced RNA Velocity ODEs and Exact Induction/Repression Phase Portraits

During transcription, RNA Polymerase II synthesizes nascent **unspliced pre-mRNA ($u$)** at rate $\alpha(t)$, which is spliced into mature **spliced mRNA ($s$)** at rate constant $\beta$ ($\text{h}^{-1}$) and degraded at rate constant $\gamma$ ($\text{h}^{-1}$):

$$\frac{du}{dt} = \alpha(t) - \beta u, \qquad \frac{ds}{dt} = \beta u - \gamma s.$$

The instantaneous **RNA velocity** of mature mRNA is $v(t) = \frac{ds}{dt} = \beta u - \gamma s$. At transcriptional steady state ($\frac{du}{dt} = \frac{ds}{dt} = 0$), $u^* = \alpha/\beta$ and $s^* = \alpha/\gamma$, placing every steady-state cell along the **steady-state diagonal line** in the $(s, u)$ phase plane:

$$u_{\text{eq}}(s) = \frac{\gamma}{\beta}\,s \qquad \left(\text{slope } \tilde{\gamma} = \frac{\gamma}{\beta}\right).$$

To prove why dynamic trajectories trace a clockwise almond-shaped loop around this line, solve the linear ODE system exactly for a piecewise-constant transcriptional switch (with $\beta \ne \gamma$):

1. **Transcriptional induction ($\alpha(t) = \alpha > 0$ from $u(0) = s(0) = 0$):**
   Integrating $\frac{du}{dt} + \beta u = \alpha$ directly gives:
   $$u(t) = \frac{\alpha}{\beta}\left(1 - e^{-\beta t}\right).$$
   Substituting $u(t)$ into $\frac{ds}{dt} + \gamma s = \beta u(t) = \alpha(1 - e^{-\beta t})$ and multiplying by integrating factor $e^{\gamma t}$:
   $$\frac{d}{dt}\!\left(s\,e^{\gamma t}\right) = \alpha\left(e^{\gamma t} - e^{(\gamma - \beta)t}\right) \implies s(t) e^{\gamma t} = \frac{\alpha}{\gamma}\left(e^{\gamma t} - 1\right) - \frac{\alpha}{\gamma - \beta}\left(e^{(\gamma - \beta)t} - 1\right).$$
   Dividing by $e^{\gamma t}$ and simplifying the fractions yields the exact **induction transient**:
   $$s(t) = \frac{\alpha}{\gamma}\left[1 - \frac{\beta e^{-\gamma t} - \gamma e^{-\beta t}}{\beta - \gamma}\right].$$
   Now compute the exact instantaneous RNA velocity during induction:
   $$v_{\text{ind}}(t) = \beta u(t) - \gamma s(t) = \alpha\left(1 - e^{-\beta t}\right) - \alpha\left[1 - \frac{\beta e^{-\gamma t} - \gamma e^{-\beta t}}{\beta - \gamma}\right] = \frac{\alpha \beta}{\beta - \gamma}\left(e^{-\gamma t} - e^{-\beta t}\right).$$
   Notice that $\frac{e^{-\gamma t} - e^{-\beta t}}{\beta - \gamma} > 0$ for every $t > 0$ regardless of whether $\beta > \gamma$ or $\beta < \gamma$! Therefore $v_{\text{ind}}(t) > 0$, proving rigorously that the entire induction trajectory arcs **strictly above** the steady-state line $u = (\gamma/\beta)s$ as it climbs toward $(\alpha/\gamma, \alpha/\beta)$.

2. **Transcriptional repression ($\alpha(t) = 0$ starting from steady state $u(0) = u_0$, $s(0) = s_0 = (\beta/\gamma)u_0$):**
   Unspliced pre-mRNA decays purely exponentially as $u(t) = u_0 e^{-\beta t}$, while integrating $\frac{ds}{dt} + \gamma s = \beta u_0 e^{-\beta t} = \gamma s_0 e^{-\beta t}$ yields:
   $$s(t) = s_0\,\frac{\beta e^{-\gamma t} - \gamma e^{-\beta t}}{\beta - \gamma}, \qquad v_{\text{rep}}(t) = \beta u(t) - \gamma s(t) = -\frac{\gamma \beta s_0}{\beta - \gamma}\left(e^{-\gamma t} - e^{-\beta t}\right) < 0.$$
   Thus every repression trajectory drops **strictly below** $u = (\gamma/\beta)s$ back toward $(0, 0)$, closing the clockwise phase-portrait loop. In the normalized convention $\beta = 1$ (time measured in splicing units $1/\beta$), steady-state slope equals $\tilde{\gamma} = \gamma / \beta$ and normalized velocity is $\tilde{v} = u - \tilde{\gamma} s$.

### 2.2 CRISPR Barcode Collision, Coalescent Ambiguity, and Editing-Window Saturation

Because transcriptional state can converge from distinct ancestries, **CRISPR–Cas9 lineage barcoding** records heritable DNA indels ("scars") at $L_s$ independent target sites. Suppose a single target site produces $K_s$ distinct scar alleles with outcome probabilities $\mathbf{p} = (p_1, \dots, p_{K_s})$ ($\sum_{a=1}^{K_s} p_a = 1$). When two unrelated clones independently undergo editing at this site, the **single-site homoplasy (convergent collision) probability** is:

$$P_{\text{coll},1} = \sum_{a=1}^{K_s} p_a^2.$$

Applying the Cauchy–Schwarz inequality $\left(\sum_{a=1}^{K_s} p_a \cdot 1\right)^2 \le \left(\sum_{a=1}^{K_s} p_a^2\right)\left(\sum_{a=1}^{K_s} 1^2\right)$ proves $P_{\text{coll},1} \ge 1 / K_s$, with equality only when all $K_s$ scars are equiprobable! Dominant microhomology-mediated end joining (MMEJ) deletions ($p_{\max} \gg 1/K_s$) sharply inflate $P_{\text{coll},1} \ge p_{\max}^2$. Across $L_s$ independently edited sites, joint homoplasy falls exponentially as $P_{\text{coll},L_s} = P_{\text{coll},1}^{L_s}$.

Now incorporate continuous-time **editing-window dynamics** where each of $M$ sites starts unedited and acquires an irreversible scar at Poisson rate $k_e$: the probability a site remains unedited at time $t$ is $e^{-k_e t}$, and the probability it acquires a scar within $[0, t]$ is $p_e(t) = 1 - e^{-k_e t}$. Consider two lineages that diverge from a common ancestor at time $t_1$ and are sampled at time $T > t_1$. At a single target site:
- A shared scar faithfully records common ancestry if the scar formed *before* splitting (probability $1 - e^{-k_e t_1}$).
- A false shared scar (convergent homoplasy) arises if the site was still unedited at $t_1$ (probability $e^{-k_e t_1}$) and then both sister branches independently acquired the *same* scar between $t_1$ and $T$ (probability $[1 - e^{-k_e(T - t_1)}]^2 P_{\text{coll},1}$).

Thus editing speed $k_e$ obeys a fundamental **recording-window trade-off**: if $k_e T \gg 1$, all $M$ sites saturate early (before late lineage splits occur, erasing late tree resolution); if $k_e T \ll 1$, most cells stay unedited and lineages cannot be resolved.

For static random barcode libraries containing $B$ unique equiprobable tags assigned to $N_c$ founder stem cells with replacement, the probability of **zero pairwise collisions** is $\prod_{j=0}^{N_c - 1}(1 - j/B)$. Taking logarithms and applying $\ln(1 - x) \approx -x$ for $N_c \ll B$ yields the exact **birthday-paradox collision bound**:

$$P(\ge 1\text{ collision}) = 1 - \prod_{j=0}^{N_c - 1}\!\left(1 - \frac{j}{B}\right) \approx 1 - \exp\!\left(-\frac{N_c(N_c - 1)}{2B}\right) \approx \frac{N_c^2}{2B} \quad \left(N_c \ll \sqrt{B}\right).$$

## 3. Quantitative Scaling & Regime Comparison Table

| Measurement / Recording Regime | Governing Kinetic / Combinatorial Law | Phase-Plane / Tree Signature | Dominant Resolution Limit |
| --- | :---: | --- | --- |
| Steady-state RNA equilibrium | $u^* = (\gamma/\beta) s^*$, $v = 0$ | Lies on diagonal slope $\gamma/\beta$ | Zero directional arrow signal |
| Transcriptional induction arc | $v(t) = \frac{\alpha\beta}{\beta-\gamma}(e^{-\gamma t} - e^{-\beta t}) > 0$ | Upper phase-portrait arc ($u > u_{\text{eq}}$) | Rapid bursts ($t \ll 1/\beta$) under-sampled |
| Transcriptional repression arc | $v(t) = -\frac{\gamma\beta s_0}{\beta-\gamma}(e^{-\gamma t} - e^{-\beta t}) < 0$ | Lower phase-portrait arc ($u < u_{\text{eq}}$) | Zero-inflated $u$ counts near $0$ |
| Skewed single-site CRISPR barcoding | $P_{\text{coll},1} = \sum p_a^2 \ge p_{\max}^2$ | High homoplasy merges unrelated clones | MMEJ dominance defeats nominal $K_s$ |
| Fast-saturating multi-site CRISPR ($k_e T \gg 1$) | $1 - e^{-k_e t} \to 1$ early | Sharp early branches, unresolved late tips | Exhausted target array before fate split |
| Static barcode library ($B$ tags, $N_c$ founders) | $P_{\text{coll}} \approx 1 - \exp(-N_c(N_c-1)/(2B))$ | Collision scales quadratically as $N_c^2/(2B)$ | Requires $B \gg N_c^2$ for unique clones |

## 4. Worked Example: Exact Induction Transient, RNA Velocity Sign, and CRISPR Collision

Consider synthetic lineage-tracing model `SynthSingleCell-11A`:

1. **Instantaneous RNA velocity sign reconciliation:** A marker gene has splicing rate $\beta = 1.60\text{ h}^{-1}$ and decay rate $\gamma = 0.40\text{ h}^{-1}$ (steady-state slope $\gamma/\beta = 0.250$).
   - In cluster C1 with $u = 15.0, s = 40.0$, predicted equilibrium is $u_{\text{eq}} = 0.250(40.0) = 10.0$. Because $u = 15.0 > 10.0$, the gene is actively **inducing**:
     $$v = 1.60(15.0) - 0.40(40.0) = 24.0 - 16.0 = +8.00\text{ h}^{-1}.$$
   - In cluster C2 with $u = 6.0, s = 40.0$, $u < u_{\text{eq}}$ and $v = 1.60(6.0) - 0.40(40.0) = -6.40\text{ h}^{-1}$ (active repression).
2. **Exact induction trajectory check:** Starting from $(0, 0)$ with $\alpha = 24.0\text{ h}^{-1}$, $\beta = 1.50\text{ h}^{-1}$, and $\gamma = 0.50\text{ h}^{-1}$ at $t = 2.00\text{ h}$:
   $$s(2.00) = \frac{24.0}{0.50}\left[1 - \frac{1.50 e^{-1.00} - 0.50 e^{-3.00}}{1.50 - 0.50}\right] = 48.0\left[1 - (0.55182 - 0.02489)\right] = 22.71\text{ molecules}.$$
3. **CRISPR scar collision check:** For a site with four unequal MMEJ alleles $(0.50, 0.25, 0.15, 0.10)$, single-site homoplasy is:
   $$P_{\text{coll},1} = 0.50^2 + 0.25^2 + 0.15^2 + 0.10^2 = 0.3450 \quad (34.5\%, \text{ vs. } 25.0\%\text{ uniform}).$$
   Across $L_s = 3$ independent sites, joint collision drops to $0.3450^3 = 0.04106$ ($4.11\%$).

## 5. Model Breakdown & Experimental Confounders

1. **Multiple-kinetics regime breaks:** Fitting a single global steady-state slope $\gamma/\beta$ across lineages fails whenever a differentiation branch boosts transcription ($\alpha_2 \gg \alpha_1$) or shifts mRNA stability ($\gamma_2 \ne \gamma_1$), which can invert inferred RNA velocity arrows backward along true developmental time.
2. **Internal poly-A priming and low unspliced UMI depth:** Droplet 3'-end scRNA-seq captures intronic reads largely through internal A-rich genomic tracts rather than true intron length, injecting gene-dependent capture biases and severe sparsity into $u$.
3. **2D embedding velocity projection artifacts:** Projecting high-dimensional velocity vectors onto low-dimensional UMAP/t-SNE coordinates can create directional streamlines solely from local k-nearest-neighbor density asymmetries even on pure steady-state noise.
4. **Multi-site CRISPR excision deletions:** Simultaneous double-strand breaks at two neighboring target sites inside a tandem barcode array excise all intervening scars, erasing recorded lineage history and invalidating the independent-site scaling $P_{\text{coll},1}^{L_s}$.
5. **Non-clinical and non-operational boundary:** All transcription rates, RNA counts, and scar probabilities are synthetic teaching inputs; no wet-lab sequencing protocol, bioinformatics pipeline deployment, or clinical biomarker threshold is implied.
