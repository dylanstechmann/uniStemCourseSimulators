# Nucleic Acid Structure, Nearest-Neighbor Thermodynamics, and DNA Supercoiling

**Course:** Molecular Biology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or wet-lab protocol claims.

## 1. Helical Geometry and Phosphodiester Polarity

Deoxyribonucleic acid (DNA) and ribonucleic acid (RNA) are directional linear heteropolymers linked by $3' \to 5'$ phosphodiester bonds. In canonical right-handed B-form duplex DNA, antiparallel strands wind around a central helical axis with a helical repeat of $h_0 \approx 10.5\text{ bp/turn}$ (a pitch of roughly $3.57\text{ nm}$ at $0.34\text{ nm/bp}$ rise). The ribose $2'$-hydroxyl group in RNA sterically enforces a C3'-endo sugar pucker that favors A-form geometry ($h_0 \approx 11\text{ bp/turn}$, deeper major groove, shallower minor groove) and alters backbone hydration and hydrolysis susceptibility.

Two physical forces stabilize the duplex:
1. **Base-stacking interactions** between adjacent aromatic $\pi$ systems (hydrophobic expulsion plus van der Waals dispersion), which dominate the sequence-dependent enthalpy of helix formation.
2. **Watson–Crick hydrogen bonding** ($\text{A}=\text{T}$ with two hydrogen bonds; $\text{G}\equiv\text{C}$ with three hydrogen bonds), which provides base-pairing specificity and contributes to nearest-neighbor step stability relative to the solvent-exposed single-stranded state.

Opposing duplex formation are the large negative conformational entropy loss of restricting flexible single strands ($\Delta S^\circ < 0$) and electrostatic repulsion between negatively charged phosphate backbones, which monovalent or divalent counterions screen according to ionic strength.

## 2. Nearest-Neighbor Hybridization Thermodynamics and Melting Temperature

Because base stacking depends on both the identity and order of adjacent base pairs, duplex stability is accurately modeled by summing **nearest-neighbor (NN) dinucleotide step parameters** plus initiation and terminal corrections:

$$\Delta H^\circ = \Delta H_{\text{init}}^\circ + \sum_{k=1}^{N-1} \Delta H_k^\circ, \qquad \Delta S^\circ = \Delta S_{\text{init}}^\circ + \sum_{k=1}^{N-1} \Delta S_k^\circ,$$

where each step $k$ corresponds to a dinucleotide doublet (for example, $5'\text{-GC-3'}/3'\text{-CG-5'}$). Across a temperature window where $\Delta C_p^\circ \approx 0$, the standard hybridization free energy is:

$$\Delta G^\circ(T) = \Delta H^\circ - T \Delta S^\circ,$$

with $\Delta H^\circ < 0$ and $\Delta S^\circ < 0$ for duplex association from single strands.

For two **non-self-complementary** strands mixed at equal concentration $C_T / 2$ (total single-strand concentration $C_T = [A]_{\text{tot}} + [B]_{\text{tot}}$), let $\alpha$ be the fraction of strands in duplex form at equilibrium:

$$[AB] = \frac{\alpha C_T}{2}, \qquad [A] = [B] = \frac{(1 - \alpha) C_T}{2}.$$

The equilibrium association constant is:

$$K_{\text{eq}}(T) = \frac{[AB]}{[A][B]} = \frac{2\alpha}{(1 - \alpha)^2 C_T}.$$

At the thermal melting midpoint $T_m$, half of the strands are paired ($\alpha = 0.5$), so $K_{\text{eq}}(T_m) = \frac{2(0.5)}{(0.5)^2 C_T} = \frac{4}{C_T}$. Setting $\Delta G^\circ(T_m) = -R T_m \ln K_{\text{eq}}(T_m) = -R T_m \ln(4 / C_T)$ yields the classic non-self-complementary melting relation:

$$T_m = \frac{\Delta H^\circ}{\Delta S^\circ + R \ln(C_T / 4)},$$

where $R = 1.987 \times 10^{-3}\text{ kcal/(mol}\cdot\text{K)}$ ($8.31446 \times 10^{-3}\text{ kJ/(mol}\cdot\text{K)}$). Notice the sign check: both $\Delta H^\circ$ and $\Delta S^\circ$ are negative, and $\ln(C_T / 4) < 0$ for micromolar strands ($C_T = 2.0 \times 10^{-6}\text{ M}$), making the denominator more negative and lowering $T_m$ as strand concentration decreases. Increasing monovalent salt $[M^+]$ stabilizes the duplex by screening phosphate repulsion, typically shifting $\Delta S^\circ$ less negative by $+0.368 \cdot (N_{\text{bp}} - 1) \ln[M^+]$ in empirical SantaLucia salt corrections (expressed in $\text{cal/(mol}\cdot\text{K)}$).

## 3. DNA Topology: Linking Number, Twist, and Writhe

In a covalently closed circular DNA (cccDNA) or a topologically constrained chromosomal domain anchored at both ends, the strands cannot rotate freely around one another. The fundamental topological invariant is the **linking number** ($\text{Lk}$), an integer equal to the signed number of times one strand crosses through a surface bounded by the other strand. By White's theorem (the Călugăreanu–White–Fuller relation), $\text{Lk}$ partitions into two geometric quantities:

$$\text{Lk} = \text{Tw} + \text{Wr},$$

where **twist** ($\text{Tw}$) measures local helical winding of the strands around the duplex axis ($\text{Tw}_0 = N_{\text{bp}} / h_0$ for relaxed B-DNA), and **writhe** ($\text{Wr}$) measures coiling of the duplex axis in 3D space (plectonemic supercoils or toroidal wraps).

Topoisomerases change $\text{Lk}$ by transiently cleaving one strand (type I, $\Delta \text{Lk} = \pm 1$) or both strands (type II / gyrase, $\Delta \text{Lk} = \pm 2$). Between cleavage events, $\text{Lk}$ is strictly conserved: unwinding the helix locally ($\Delta \text{Tw} < 0$, e.g., during transcription bubble formation) forces compensating positive writhe ($\Delta \text{Wr} = -\Delta \text{Tw} > 0$) downstream unless relieved by topoisomerase action.

To compare molecules of different lengths, define the **linking difference** $\Delta \text{Lk} = \text{Lk} - \text{Lk}_0$ and the dimensionless **superhelical density**:

$$\sigma = \frac{\Delta \text{Lk}}{\text{Lk}_0}, \qquad \text{Lk}_0 = \frac{N_{\text{bp}}}{h_0}.$$

In bacteria and synthetic plasmid models, $\sigma \approx -0.05$ to $-0.07$ represents negative supercoiling, storing elastic torsional and bending free energy $\Delta G_{\text{sc}} \approx K_{\text{sc}} (\Delta \text{Lk})^2 / N_{\text{bp}}$ that lowers the energetic barrier for strand separation at replication origins and promoters.

## 4. Worked Example: Duplex Melting and Plasmid Supercoiling

Consider a synthetic non-self-complementary DNA probe `SynthOligo-1A` with $\Delta H^\circ = -168.0\text{ kcal/mol}$ and $\Delta S^\circ = -0.460\text{ kcal/(mol}\cdot\text{K)}$ at total strand concentration $C_T = 2.0\ \mu\text{M} = 2.0 \times 10^{-6}\text{ M}$ ($R = 1.987 \times 10^{-3}\text{ kcal/(mol}\cdot\text{K)}$).

1. **Concentration entropy term:**
   $$R \ln\!\left(\frac{C_T}{4}\right) = (1.987 \times 10^{-3}) \ln(5.0 \times 10^{-7}) = (1.987 \times 10^{-3})(-14.5087) = -0.02883\text{ kcal/(mol}\cdot\text{K)}.$$
2. **Melting midpoint temperature:**
   $$T_m = \frac{-168.0}{-0.460 - 0.02883} = \frac{-168.0}{-0.48883} = 343.68\text{ K}\ (70.5\,^\circ\text{C}).$$
3. **Standard free energy at $T = 310.0\text{ K}$ ($36.85\,^\circ\text{C}$):**
   $$\Delta G^\circ(310.0\text{ K}) = -168.0 - 310.0(-0.460) = -25.40\text{ kcal/mol}.$$
4. **Plasmid topology check:** Now consider a relaxed closed circular DNA of $N_{\text{bp}} = 4200\text{ bp}$ with $h_0 = 10.5\text{ bp/turn}$, giving $\text{Lk}_0 = 4200 / 10.5 = 400$. If DNA gyrase performs 12 negative supercoiling catalytic cycles ($\Delta \text{Lk} = -24$, so $\text{Lk} = 376$), the superhelical density is $\sigma = -24 / 400 = -0.060$. If $25\%$ of $\Delta \text{Lk}$ partitions into twist ($\Delta \text{Tw} = -6.0$) and $75\%$ into writhe ($\Delta \text{Wr} = -18.0$), $\text{Tw} + \text{Wr} = 394 + (-18) = 376 = \text{Lk}$ remains exact.

## 5. Model Assumptions and Scope Boundaries

Two-state nearest-neighbor melting models assume two-state unimolecular/bimolecular transitions without stable hairpin intermediates, base-pair mismatches, or non-zero $\Delta C_p^\circ$ curvature. Similarly, $\text{Lk} = \text{Tw} + \text{Wr}$ holds only for topologically closed domains without free nicks. All oligonucleotide parameters and plasmids in this lesson are original synthetic teaching models; no clinical diagnostic hybridization thresholds, PCR assay recipes, or therapeutic nucleic-acid dosing rules are presented.
