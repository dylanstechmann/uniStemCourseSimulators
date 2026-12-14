# Chromatin Organization, Nucleosome Occupancy Models, and Accessibility Thermodynamics

**Course:** Molecular Biology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or wet-lab protocol claims.

## 1. Hierarchical Packaging and the Nucleosome Core Particle

Eukaryotic genomic DNA of length $\sim 10^8\text{–}10^9\text{ bp}$ (roughly $1\text{–}2\text{ m}$ of contour length) is compacted inside a nucleus of radius $\sim 3\text{–}5\ \mu\text{m}$ while remaining selectively accessible to polymerases and transcription factors. The fundamental repeating unit of chromatin is the **nucleosome core particle**, in which $\sim 147\text{ bp}$ of duplex DNA wraps $\sim 1.65$ left-handed superhelical turns around an octamer of core histones ($\text{H2A}$, $\text{H2B}$, $\text{H3}$, $\text{H4}$, two copies each), separated by $20\text{–}80\text{ bp}$ of linker DNA.

This wrapping carries a sharp mechanical and topological cost:
1. **Bending work:** Because B-DNA has persistence length $L_p \approx 50\text{ nm}$ ($\sim 150\text{ bp}$) and wraps around a histone core of radius $R_{\text{core}} \approx 4.3\text{ nm}$, elastic bending energy across $L_{\text{wrap}} \approx 50\text{ nm}$ is roughly $E_{\text{bend}} = \frac{1}{2} k_B T L_p L_{\text{wrap}} / R_{\text{core}}^2 \approx 68\,k_B T$, compensated by favorable electrostatic salt bridges and hydrogen bonds between basic histone side chains and DNA phosphate minor grooves.
2. **Topological absorption:** Each left-handed nucleosomal wrap stabilizes $\Delta \text{Lk}_{\text{nuc}} \approx -1.0$ to $-1.2$ turns of toroidal writhe/twist, shielding negative supercoils until nucleosome eviction releases unconstrained superhelical tension.

## 2. Thermodynamic Equilibrium Models of Nucleosome Occupancy

When histones are in limiting or balanced equilibrium with naked DNA at chemical potential $\mu_{\text{hist}}$ (or dimensionless effective histone concentration $c_{\text{eff}} = c / c_0$), a genomic locus $i$ of footprint $L_{\text{nuc}} = 147\text{ bp}$ can be modeled as a local two-state binding site (unbound vs. nucleosome-wrapped) with intrinsic sequence-dependent bending/affinity free energy $\Delta G_i^\circ$ relative to thermal energy $k_B T$:

$$P_{\text{occ}, i} = \frac{c_{\text{eff}} e^{-\Delta G_i^\circ / (k_B T)}}{1 + c_{\text{eff}} e^{-\Delta G_i^\circ / (k_B T)}} = \frac{1}{1 + c_{\text{eff}}^{-1} e^{\Delta G_i^\circ / (k_B T)}}.$$

Sequence stiffness modulates $\Delta G_i^\circ$: periodic AA/TT dinucleotides phased every $10.5\text{ bp}$ pre-bend into the minor groove toward the octamer ($\Delta G_i^\circ < 0$, raising $P_{\text{occ}}$), whereas stiff poly(dA:dT) tracts resist sharp bending ($\Delta G_i^\circ > 0$, creating intrinsic nucleosome-depleted regions at promoters).

On a 1D DNA lattice, however, nucleosomes cannot overlap: if one octamer occupies base pairs $[j, j + 146]$, no second octamer can initiate within $\pm 146\text{ bp}$. In **Tonks-gas / Percus statistical-mechanical models**, steric exclusion between neighboring hard-core particles of size $L_{\text{nuc}}$ generates damped oscillatory phasing downstream of a strong barrier (such as a bound insulator protein or +1 nucleosome), with period $\approx L_{\text{nuc}} + \bar{L}_{\text{linker}}$ even without sequence specificity!

## 3. Site-Exposure Thermodynamics and Transcription Factor Competition

Even when a nucleosome is assembled on a locus, DNA does not remain permanently locked. **DNA breathing** (transient unwrapping from the entry/exit edge) exposes buried transcription-factor (TF) binding sites with an equilibrium accessibility constant $K_{\text{acc}} = \exp(-\Delta G_{\text{unwrap}} / (k_B T)) \ll 1$, typically $10^{-2}$ near the entry/exit DNA and $10^{-4}$ near the dyad axis.

If a TF with intrinsic naked-DNA dissociation constant $K_{d,\text{naked}}$ competes with nucleosome wrapping (whose unwrapping free energy to expose the motif is $\Delta G_{\text{unwrap}} > 0$), the apparent dissociation constant on chromatin becomes:

$$K_{d,\text{app}} = K_{d,\text{naked}} \left(1 + \frac{1}{K_{\text{acc}}}\right) \approx \frac{K_{d,\text{naked}}}{K_{\text{acc}}} = K_{d,\text{naked}} e^{+\Delta G_{\text{unwrap}} / (k_B T)}.$$

Crucially, **collaborative binding** (or pioneer-factor recruitment) lets two TFs bind within the same nucleosome footprint without physically touching: binding of the first TF pays the $\Delta G_{\text{unwrap}}$ penalty, leaving the motif already exposed for the second TF at its naked affinity $K_{d,\text{naked}}$.

## 4. Histone Modifications and Chromatin-State Switching

Post-translational modifications on flexible N-terminal histone tails—such as lysine acetylation ($\text{H3K27ac}$, neutralizing $+1$ charge and weakening histone–DNA electrostatic attraction) versus methylation ($\text{H3K9me3}$ or $\text{H3K27me3}$, recruiting reader-writer complexes such as HP1 or PRC2)—shift chromatin between transcriptionally permissive euchromatin ($A$) and repressed heterochromatin ($R$).

In a **reader–writer kinetic switch** across a domain of $N$ nucleosomes, let $f_R$ be the fraction of repressed nucleosomes. If writer complexes convert $A \to R$ through cooperative recruitment proportional to $f_R$ (rate $k_+ f_R$) plus basal nucleation $k_0$, while erasers/dilution revert $R \to A$ at rate $k_-$, then:

$$\frac{df_R}{dt} = (k_0 + k_+ f_R)(1 - f_R) - k_- f_R.$$

When cooperative feedback $k_+$ exceeds eraser turnover $k_-$ relative to basal conversion $k_0$, the domain exhibits **bistable epigenetic memory**—preserving either high-$f_R$ silent or low-$f_R$ active states across DNA replication cycles, provided daughter octamers segregate to both sister chromatids to re-seed reader–writer spreading.

## 5. Worked Example: Chromatin Accessibility and Apparent TF Dissociation

Suppose a synthetic promoter `SynthProm-2B` contains a TF binding motif buried $30\text{ bp}$ inside a nucleosome core, requiring an unwrapping free-energy penalty $\Delta G_{\text{unwrap}} = 4.60\,k_B T$ to expose the site. The TF has naked-DNA affinity $K_{d,\text{naked}} = 2.00\text{ nM}$ and nuclear concentration $[TF] = 50.0\text{ nM}$.

1. **Site-exposure equilibrium constant:**
   $$K_{\text{acc}} = e^{-4.60} = 0.01005\ (\approx 1.0\%\ \text{exposed}).$$
2. **Apparent chromatin dissociation constant:**
   $$K_{d,\text{app}} = 2.00\text{ nM} \left(1 + \frac{1}{0.01005}\right) = 2.00 \times 100.48 = 200.97\text{ nM}.$$
3. **Fractional TF occupancy on chromatin vs. naked DNA:**
   $$\theta_{\text{naked}} = \frac{50.0}{50.0 + 2.00} = 0.9615, \qquad \theta_{\text{chrom}} = \frac{50.0}{50.0 + 200.97} = 0.1992.$$
   Nucleosome steric occlusion suppresses occupancy nearly fivefold at fixed TF concentration.
4. **Acetylation shift:** If histone tail acetylation lowers $\Delta G_{\text{unwrap}}$ by $2.30\,k_B T$ (to $2.30\,k_B T$), then $K_{\text{acc}}$ jumps tenfold to $e^{-2.30} = 0.1003$, $K_{d,\text{app}}$ drops to $21.95\text{ nM}$, and $\theta_{\text{chrom}}$ rises to $50.0 / (50.0 + 21.95) = 0.6950$.

## 6. Model Assumptions and Non-Operational Boundaries

Equilibrium occupancy and two-state breathing formulas neglect ATP-dependent chromatin remodelers (SWI/SNF, ISWI, CHD), which consume ATP to slide or evict nucleosomes away from thermodynamic equilibrium, and ignore 3D topologically associating domain (TAD) loop extrusion. All energies, loci, and histone-state parameters are synthetic teaching quantities; no clinical epigenetic biomarker cutoffs or wet-lab chromatin immunoprecipitation protocols are provided.
