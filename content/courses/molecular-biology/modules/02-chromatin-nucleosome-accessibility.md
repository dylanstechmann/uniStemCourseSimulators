# Chromatin Organization, Nucleosome Occupancy Models, and Accessibility Thermodynamics

**Course:** Molecular Biology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or wet-lab protocol claims.

## 1. Hierarchical Packaging and the Nucleosome Core Particle

Eukaryotic genomic DNA ($\sim 10^8\text{–}10^9\text{ bp}$, $1\text{–}2\text{ m}$ contour length) compacts inside a $3\text{–}5\ \mu\text{m}$ nucleus while remaining selectively accessible to regulatory machinery. The repeating unit is the **nucleosome core particle**: $\sim 147\text{ bp}$ of duplex DNA wrapped $\sim 1.65$ left-handed superhelical turns around a histone octamer ($\text{H2A}$, $\text{H2B}$, $\text{H3}$, $\text{H4}$, two copies each), separated by $20\text{–}80\text{ bp}$ linkers.

Wrapping imposes sharp mechanical and topological penalties:
1. **Bending work:** Bending B-DNA ($L_p \approx 50\text{ nm}$) around $R_{\text{core}} \approx 4.3\text{ nm}$ across $L_{\text{wrap}} \approx 50\text{ nm}$ costs $E_{\text{bend}} = \frac{1}{2} k_B T L_p L_{\text{wrap}} / R_{\text{core}}^2 \approx 68\,k_B T$, offset by electrostatic salt bridges and hydrogen bonds between basic histone residues and minor-groove phosphates.
2. **Topological storage:** Each left-handed wrap constrains $\Delta \text{Lk}_{\text{nuc}} \approx -1.0$ to $-1.2$ turns of toroidal writhe/twist, releasing negative superhelical tension upon eviction.

## 2. Equilibrium Nucleosome Occupancy and Site Exposure

At effective dimensionless histone concentration $c_{\text{eff}} = c / c_0$, a locus $i$ with intrinsic wrapping free energy $\Delta G_i^\circ$ exhibits two-state equilibrium occupancy:

$$P_{\text{occ}, i} = \frac{c_{\text{eff}} e^{-\Delta G_i^\circ / (k_B T)}}{1 + c_{\text{eff}} e^{-\Delta G_i^\circ / (k_B T)}} = \frac{1}{1 + c_{\text{eff}}^{-1} e^{\Delta G_i^\circ / (k_B T)}}.$$

Periodic AA/TT dinucleotides phased every $10.5\text{ bp}$ pre-bend into the minor groove ($\Delta G_i^\circ < 0$), whereas rigid poly(dA:dT) tracts resist curvature ($\Delta G_i^\circ > 0$, forming promoter nucleosome-depleted regions). Because neighboring $147\text{ bp}$ footprints cannot overlap, **Tonks-gas steric exclusion** generates damped periodic phasing downstream of strong genomic barriers with period $\approx L_{\text{nuc}} + \bar{L}_{\text{linker}}$ even on uniform sequence.

Even wrapped DNA undergoes **DNA breathing**—transient peeling from the entry/exit edge—exposing buried transcription-factor (TF) motifs with equilibrium constant $K_{\text{acc}} = \exp(-\Delta G_{\text{unwrap}} / (k_B T)) \ll 1$ ($\sim 10^{-2}$ near edges, $\sim 10^{-4}$ near the dyad). For a TF with naked affinity $K_{d,\text{naked}}$, chromatin occlusion elevates apparent dissociation to:

$$K_{d,\text{app}} = K_{d,\text{naked}} \left(1 + \frac{1}{K_{\text{acc}}}\right) \approx K_{d,\text{naked}} e^{+\Delta G_{\text{unwrap}} / (k_B T)}.$$

## 3. First-Principles Derivation: Position-Dependent Site Exposure and Cooperative TF Eviction

### A. Grand-Canonical Occupancy and Unwrapping Ladder $K_{\text{eq}}(x)$
Coupling a $147\text{ bp}$ DNA window to a histone octamer reservoir at chemical potential $\mu_{\text{hist}} = k_B T \ln c_{\text{eff}}$ defines the grand-canonical partition function $\Xi_i = 1 + e^{(\mu_{\text{hist}} - \Delta G_i^\circ)/(k_B T)} = 1 + c_{\text{eff}} e^{-\Delta G_i^\circ/(k_B T)}$, yielding $P_{\text{occ},i} = \partial \ln \Xi_i / \partial(\mu_{\text{hist}}/(k_B T))$.

Inside a wrapped core particle, DNA contacts the octamer at $\sim 14$ discrete minor-groove anchors spaced every $10.5\text{ bp}$ from the entry/exit edge ($x = 0$) to the dyad ($x = 73\text{ bp}$). Modeling progressive peeling from the entry edge as breaking net adhesion free energy $\Delta g_{\text{wrap}} > 0$ per base pair (electrostatic binding minus recovered bending strain, $\approx 0.14\text{–}0.20\,k_B T/\text{bp}$), the statistical weight of unwrapping $y$ base pairs relative to the fully wrapped state is $w(y) = e^{-\beta \Delta g_{\text{wrap}} y}$ with $\beta = (k_B T)^{-1}$.

A binding site at depth $x$ is accessible whenever unwrapping reaches $y \ge x$. Summing microstates (approximated continuously up to half-core unwrapping) gives the Polach–Widom site-exposure factor:

$$K_{\text{eq}}(x) = \frac{\int_x^{\infty} e^{-\beta \Delta g_{\text{wrap}} y}\,dy}{\int_0^{x} e^{-\beta \Delta g_{\text{wrap}} y}\,dy} = \frac{e^{-\beta \Delta g_{\text{wrap}} x}}{1 - e^{-\beta \Delta g_{\text{wrap}} x}} \approx \exp\!\left(-\frac{\Delta g_{\text{wrap}}\,x}{k_B T}\right) \qquad (\beta \Delta g_{\text{wrap}} x \gg 1).$$

Each extra $15\text{ bp}$ of burial toward the dyad therefore reduces $K_{\text{eq}}(x)$ by roughly an order of magnitude, sharply biasing functional TF binding toward linker-adjacent nucleosome edges.

### B. Cooperative TF-Induced Nucleosome Eviction Partition Function
Consider two non-interacting TFs $A$ and $B$ targeting distinct motifs within one nucleosome half-footprint requiring shared unwrapping penalty $\Delta G_{\text{unwrap}} > 0$ ($K_{\text{acc}} = e^{-\beta \Delta G_{\text{unwrap}}}$). Setting the fully wrapped, TF-free nucleosome state to weight $1$, five microstates enter the canonical partition function: wrapped ($1$), unwrapped empty ($K_{\text{acc}}$), unwrapped with $A$ ($K_{\text{acc}} a$), unwrapped with $B$ ($K_{\text{acc}} b$), and unwrapped with both $A$ and $B$ ($K_{\text{acc}} a b$, zero direct protein–protein contact $\omega_{AB} = 1$), where $a = [A]/K_{d,A}$ and $b = [B]/K_{d,B}$:

$$Z_{\text{collab}} = 1 + K_{\text{acc}} + K_{\text{acc}} a + K_{\text{acc}} b + K_{\text{acc}} a b = 1 + K_{\text{acc}}(1 + a)(1 + b).$$

The nucleosome-evicted (open) fraction $P_{\text{open}}$ and factor-$A$ occupancy $\theta_A$ follow immediately:

$$P_{\text{open}} = \frac{K_{\text{acc}}(1 + a)(1 + b)}{1 + K_{\text{acc}}(1 + a)(1 + b)}, \qquad \theta_A([A],[B]) = \frac{K_{\text{acc}}\,a\,(1 + b)}{1 + K_{\text{acc}}(1 + a)(1 + b)}.$$

Casting $\theta_A$ into Langmuir form $\theta_A = \frac{[A]}{[A] + K_{d,A,\text{eff}}([B])}$ isolates the nucleosome-mediated apparent dissociation constant:

$$K_{d,A,\text{eff}}([B]) = K_{d,A}\left[1 + \frac{1}{K_{\text{acc}}(1 + [B]/K_{d,B})}\right].$$

Without any direct physical contact between $A$ and $B$, increasing $[B]$ cuts $K_{d,A,\text{eff}}$ by up to $1 + K_{\text{acc}}^{-1}$ because the first bound factor pays $\Delta G_{\text{unwrap}}$ for both. Eviction crosses $50\%$ when $K_{\text{acc}}(1 + a)(1 + b) > 1$, generating cooperative switch-like chromatin opening ($n_H > 1$) purely from steric competition against the octamer.

## 4. Histone Modifications and Chromatin-State Switching

Histone-tail post-translational modifications—lysine acetylation ($\text{H3K27ac}$, neutralizing $+1$ charge to lower $\Delta G_{\text{unwrap}}$) versus methylation ($\text{H3K9me3}$, $\text{H3K27me3}$, recruiting HP1 or PRC2 reader–writer complexes)—govern domain switching between active ($A$) and repressed ($R$) states. For repressed nucleosome fraction $f_R$ under basal nucleation $k_0$, cooperative recruitment $k_+ f_R$, and eraser/dilution turnover $k_-$:

$$\frac{df_R}{dt} = (k_0 + k_+ f_R)(1 - f_R) - k_- f_R.$$

When $k_+$ sufficiently exceeds $k_-$ relative to $k_0$, the domain achieves **bistable epigenetic memory** across cell divisions as parental modified histones re-seed daughter chromatids.

## 5. Worked Example: Chromatin Accessibility, Apparent $K_d$, and Collaborative Eviction

On synthetic promoter `SynthProm-2B`, a TF motif buried $30\text{ bp}$ inside a nucleosome requires $\Delta G_{\text{unwrap}} = 4.60\,k_B T$ ($\Delta g_{\text{wrap}} \approx 0.153\,k_B T/\text{bp}$). Factor $A$ has $K_{d,\text{naked}} = 2.00\text{ nM}$ and $[A] = 50.0\text{ nM}$ ($a = 25.0$).

1. **Site exposure and solo occupancy:**
   $$K_{\text{acc}} = e^{-4.60} = 0.01005, \qquad K_{d,\text{app}} = 2.00\left(1 + \frac{1}{0.01005}\right) = 200.97\text{ nM},$$
   $$\theta_{\text{naked}} = \frac{50.0}{52.0} = 0.9615, \qquad \theta_{\text{chrom}} = \frac{50.0}{250.97} = 0.1992.$$
2. **Acetylation shift:** Lowering $\Delta G_{\text{unwrap}}$ by $2.30\,k_B T$ increases $K_{\text{acc}}$ tenfold to $0.1003$, dropping $K_{d,\text{app}}$ to $21.95\text{ nM}$ and lifting $\theta_{\text{chrom}}$ to $0.6950$.
3. **Collaborative TF eviction:** On unacetylated chromatin ($K_{\text{acc}} = 0.01005$), adding a non-interacting factor $B$ ($K_{d,B} = 5.00\text{ nM}$, $[B] = 100.0\text{ nM}$, $b = 20.0$) inside the same footprint gives:
   $$Z_{\text{collab}} = 1 + 0.01005(26.0)(21.0) = 6.488, \qquad P_{\text{open}} = \frac{5.488}{6.488} = 0.8459, \qquad \theta_A = \frac{0.01005(25.0)(21.0)}{6.488} = 0.8134,$$
   a $4.08$-fold collaborative activation with zero direct TF–TF interaction.

## 6. Quantitative Scaling & Regime Comparison Table

| Chromatin Accessibility Regime | Controlling Parameter / Criterion | Scaling Law | Biophysical & Transcriptional Outcome |
| --- | --- | --- | --- |
| Entry/exit DNA breathing | Depth $x \approx 10\text{–}30\text{ bp}$ | $K_{\text{eq}}(x) \approx \exp(-\Delta g_{\text{wrap}} x / k_B T) \sim 10^{-1}\text{–}10^{-2}$ | Frequent thermal unwrapping; moderate TFs bind readily |
| Deep dyad burial | Depth $x \approx 60\text{–}73\text{ bp}$ | $K_{\text{eq}}(x) \sim 10^{-4}\text{–}10^{-5}$, $K_{d,\text{app}} \approx K_d / K_{\text{eq}}$ | Strongly occluded unless pioneer TFs or ATP remodelers intervene |
| Solo TF competition | $K_{\text{acc}}([A]/K_{d,A}) \ll 1$ | $\theta_A \approx K_{\text{acc}}([A]/K_{d,A})$ | Linearly suppressed occupancy; minimal nucleosome eviction |
| Collaborative $n$-TF eviction | $K_{\text{acc}}\prod_{j=1}^n (1 + [T_j]/K_{d,j}) > 1$ | $K_{d,A,\text{eff}} = K_{d,A}\!\left[1 + \frac{1}{K_{\text{acc}}(1+b)}\right]$ | Switch-like eviction without direct TF–TF protein contacts |
| Hard-core Tonks-gas phasing | Density $\rho$, anchored barrier | Oscillation period $\approx L_{\text{nuc}} + \bar{L}_{\text{linker}}$ | Statistical positioning creates phased $+1, +2, +3$ arrays |
| Reader–writer bistability | Spreading $k_+ > k_-$, small $k_0$ | $\frac{df_R}{dt} = (k_0 + k_+ f_R)(1 - f_R) - k_- f_R$ | Heritable bimodal silent ($f_R \approx 1$) vs. active ($f_R \approx 0$) memory |

## 7. Model Breakdown & Experimental Confounders

Equilibrium unwrapping ladders and collaborative partition functions break down under four experimental confounders:

1. **Active ATP-dependent chromatin remodeling:** SWI/SNF, ISWI, and CHD remodelers hydrolyze ATP to slide, space, or evict nucleosomes directionally, overriding sequence-driven Boltzmann equilibrium occupancy.
2. **Pioneer transcription factor binding:** Pioneer TFs recognize partial motifs directly on solvent-exposed wrapped gyres without paying full $\Delta G_{\text{unwrap}}$, creating an entry pathway omitted from all-or-none unwrapping states.
3. **Assay cleavage bias and nuclear compaction:** MNase/ATAC-seq digestion profiles confound true thermodynamic exposure with enzymatic sequence preference, linker histone H1 compaction, and cell-cycle chromatin condensation.
4. **Strict non-operational scope boundaries:** All wrapping energies, collaborative concentrations, and reader–writer parameters are original synthetic teaching models; clinical epigenetic biomarker cutoffs, therapeutic chromatin-modifier dosing, and wet-lab MNase/ChIP/ATAC protocols are strictly excluded.
