# Nucleic Acid Structure, Nearest-Neighbor Thermodynamics, and DNA Supercoiling

**Course:** Molecular Biology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or wet-lab protocol claims.

## 1. Helical Geometry and Phosphodiester Polarity

Deoxyribonucleic acid (DNA) and ribonucleic acid (RNA) are directional heteropolymers linked by $3' \to 5'$ phosphodiester bonds. Canonical right-handed B-form duplex DNA winds with helical repeat $h_0 \approx 10.5\text{ bp/turn}$ (pitch $\approx 3.57\text{ nm}$ at $0.34\text{ nm/bp}$ rise). In RNA, the ribose $2'$-hydroxyl enforces C3'-endo sugar puckering that favors A-form geometry ($h_0 \approx 11\text{ bp/turn}$, deep major groove, shallow minor groove) and alters backbone hydration.

Two physical interactions stabilize the duplex:
1. **Base stacking** between adjacent aromatic $\pi$ systems (hydrophobic expulsion and van der Waals dispersion), dominating sequence-dependent enthalpy.
2. **Watson–Crick hydrogen bonding** ($\text{A}=\text{T}$ with two bonds; $\text{G}\equiv\text{C}$ with three), supplying base-pairing specificity relative to solvent-exposed single strands.

Opposing association are conformational entropy loss ($\Delta S^\circ < 0$) and electrostatic repulsion between anionic phosphate backbones, screened by counterions according to ionic strength.

## 2. Nearest-Neighbor Hybridization Thermodynamics and Melting Temperature

Because base stacking depends on the identity and order of adjacent base pairs, duplex stability sums **nearest-neighbor (NN) dinucleotide steps** plus initiation and terminal corrections:

$$\Delta H^\circ = \Delta H_{\text{init}}^\circ + \sum_{k=1}^{N-1} \Delta H_k^\circ, \qquad \Delta S^\circ = \Delta S_{\text{init}}^\circ + \sum_{k=1}^{N-1} \Delta S_k^\circ, \qquad \Delta G^\circ(T) = \Delta H^\circ - T \Delta S^\circ,$$

where $\Delta H^\circ < 0$ and $\Delta S^\circ < 0$ across a window with negligible $\Delta C_p^\circ \approx 0$.

For two **non-self-complementary** strands mixed at equal concentration $C_T / 2$ ($C_T = [A]_{\text{tot}} + [B]_{\text{tot}}$), let $\alpha$ be the duplex fraction: $[AB] = \alpha C_T / 2$ and $[A] = [B] = (1 - \alpha) C_T / 2$, giving $K_{\text{eq}}(T) = \frac{2\alpha}{(1 - \alpha)^2 C_T}$. At the melting midpoint $T_m$ ($\alpha = 0.5$), $K_{\text{eq}}(T_m) = 4 / C_T$, yielding:

$$T_m = \frac{\Delta H^\circ}{\Delta S^\circ + R \ln(C_T / 4)},$$

with $R = 1.987 \times 10^{-3}\text{ kcal/(mol}\cdot\text{K)}$. Because $\Delta H^\circ, \Delta S^\circ$, and $\ln(C_T/4)$ are all negative for micromolar strands, diluting $C_T$ makes the denominator more negative and lowers $T_m$.

## 3. DNA Topology: Linking Number, Twist, and Writhe

In covalently closed circular DNA (cccDNA) or anchored chromosomal loops, strands cannot rotate freely. The integer topological invariant **linking number** ($\text{Lk}$) obeys White's theorem:

$$\text{Lk} = \text{Tw} + \text{Wr},$$

partitioning into local helical **twist** ($\text{Tw}$, relaxed $\text{Tw}_0 = N_{\text{bp}} / h_0$) and 3D axis coiling **writhe** ($\text{Wr}$). Topoisomerases alter $\text{Lk}$ in steps of $\pm 1$ (type I) or $\pm 2$ (type II / gyrase); between cleavage events, local unwinding ($\Delta\text{Tw} < 0$) forces compensating positive writhe ($\Delta\text{Wr} = -\Delta\text{Tw} > 0$). Normalizing $\Delta\text{Lk} = \text{Lk} - \text{Lk}_0$ by $\text{Lk}_0 = N_{\text{bp}}/h_0$ defines the **superhelical density** $\sigma = \Delta\text{Lk} / \text{Lk}_0$ (typically $-0.05$ to $-0.07$ in bacterial plasmids), storing elastic free energy that facilitates strand separation at origins and promoters.

## 4. First-Principles Derivation: SantaLucia Melting, Salt Correction, and Twist–Writhe Elasticity

### A. Chemical-Potential Derivation of $T_m$ and Monovalent Salt Screening
At equilibrium for $A + B \rightleftharpoons AB$, chemical potentials satisfy $\mu_{AB} = \mu_A + \mu_B$. Expanding ideal-dilute chemical potentials relative to $c^\circ = 1\text{ M}$ gives $\mu_i = \mu_i^\circ + R T \ln([i]/c^\circ)$, hence:

$$\Delta G^\circ(T) = \mu_{AB}^\circ - \mu_A^\circ - \mu_B^\circ = -R T \ln K_{\text{eq}}(T).$$

Substituting $\Delta G^\circ(T_m) = \Delta H^\circ - T_m \Delta S^\circ$ and $K_{\text{eq}}(T_m) = 4/C_T$ (or $1/C_T$ for self-complementary palindromes) produces the van 't Hoff inverse-temperature relation:

$$\frac{1}{T_m} = \frac{\Delta S^\circ}{\Delta H^\circ} + \frac{R}{\Delta H^\circ}\ln\!\left(\frac{C_T}{4}\right) \implies T_m = \frac{\Delta H^\circ}{\Delta S^\circ + R \ln(C_T / 4)}.$$

Plotting $1/T_m$ against $\ln(C_T/4)$ isolates $\Delta H^\circ$ from the slope $R/\Delta H^\circ$ independently of $\Delta S^\circ$.

In Manning counterion-condensation theory, duplex hybridization increases axial linear charge density relative to single strands, condensing additional monovalent cations $M^+$ onto the backbone. This entropic cation uptake shifts $\Delta S^\circ$ logarithmically with $[M^+]$ while leaving $\Delta H^\circ$ nearly salt-independent. In the unified SantaLucia salt correction referenced to $1.0\text{ M}$ monovalent salt (expressed in $\text{kcal/(mol}\cdot\text{K)}$):

$$\Delta S^\circ([M^+]) = \Delta S^\circ(1\text{ M}) + 0.368 \times 10^{-3}\,(N_{\text{bp}} - 1)\ln[M^+].$$

For $[M^+] < 1\text{ M}$, $\ln[M^+] < 0$ makes $\Delta S^\circ([M^+])$ more negative, increasing denominator magnitude and shifting $T_m$ downward by $\Delta T_m \approx -(T_m^2/\Delta H^\circ)\,\Delta S_{\text{salt}}$.

### B. Gauss Linking Conservation and Twist–Writhe Elastic Energy Partitioning
For two closed backbone curves $\gamma_1, \gamma_2$, the Gauss double integral guarantees that $\text{Lk}$ is strictly invariant under smooth deformations without strand cutting:

$$\text{Lk} = \frac{1}{4\pi} \oint_{\gamma_1} \oint_{\gamma_2} \frac{(\mathbf{r}_1 - \mathbf{r}_2) \cdot (d\mathbf{r}_1 \times d\mathbf{r}_2)}{\|\mathbf{r}_1 - \mathbf{r}_2\|^3} = \text{Tw} + \text{Wr}.$$

Imposing linking deficit $\Delta\text{Lk} = \Delta\text{Tw} + \Delta\text{Wr}$ on a plasmid of contour length $L = 0.34\,N_{\text{bp}}\text{ nm}$ stores harmonic torsional twist energy (stiffness $C$) and plectonemic writhing/bending energy (effective stiffness $B_{\text{eff}}$):

$$\Delta G_{\text{el}}(\Delta\text{Tw}, \Delta\text{Wr}) = \frac{2\pi^2 C}{L}(\Delta\text{Tw})^2 + \frac{2\pi^2 B_{\text{eff}}}{L}(\Delta\text{Wr})^2.$$

Minimizing the Lagrangian $\mathcal{L} = \Delta G_{\text{el}} - \lambda(\Delta\text{Tw} + \Delta\text{Wr} - \Delta\text{Lk})$ with respect to $\Delta\text{Tw}$ and $\Delta\text{Wr}$ sets $\frac{4\pi^2 C}{L}\Delta\text{Tw} = \frac{4\pi^2 B_{\text{eff}}}{L}\Delta\text{Wr} = \lambda$, giving $C\,\Delta\text{Tw} = B_{\text{eff}}\,\Delta\text{Wr}$. Combining with $\Delta\text{Tw} + \Delta\text{Wr} = \Delta\text{Lk}$ yields the exact equilibrium partition fractions:

$$\frac{\Delta\text{Tw}}{\Delta\text{Lk}} = \frac{B_{\text{eff}}}{C + B_{\text{eff}}}, \qquad \frac{\Delta\text{Wr}}{\Delta\text{Lk}} = \frac{C}{C + B_{\text{eff}}}.$$

Substituting back yields the total elastic supercoiling free energy and restoring torque $\Gamma$:

$$\Delta G_{\text{sc}} = \frac{2\pi^2 K_{\text{eff}}}{L}(\Delta\text{Lk})^2, \qquad K_{\text{eff}} = \frac{C B_{\text{eff}}}{C + B_{\text{eff}}}, \qquad \Gamma = \frac{1}{2\pi}\frac{\partial \Delta G_{\text{sc}}}{\partial (\Delta\text{Lk})} = \frac{2\pi K_{\text{eff}}}{L}\Delta\text{Lk}.$$

Because twist and writhe act like springs in series, the softer writhing mode ($B_{\text{eff}} < C$) absorbs $\sim 75\%$ of $\Delta\text{Lk}$ while maintaining uniform negative torque $\Gamma < 0$ that lowers promoter melting work.

## 5. Worked Example: Duplex Melting, Salt Correction, and Plasmid Supercoiling

Consider synthetic non-self-complementary probe `SynthOligo-1A` ($N_{\text{bp}} = 21\text{ bp}$) with $1.0\text{ M}$ parameters $\Delta H^\circ = -168.0\text{ kcal/mol}$ and $\Delta S^\circ(1\text{ M}) = -0.460\text{ kcal/(mol}\cdot\text{K)}$ at $C_T = 2.0\ \mu\text{M} = 2.0 \times 10^{-6}\text{ M}$.

1. **Concentration entropy term and $1.0\text{ M}$ melting temperature:**
   $$R \ln\!\left(\frac{C_T}{4}\right) = (1.987 \times 10^{-3})\ln(5.0 \times 10^{-7}) = -0.02883\text{ kcal/(mol}\cdot\text{K)},$$
   $$T_m(1.0\text{ M}) = \frac{-168.0}{-0.460 - 0.02883} = 343.68\text{ K}\ (70.5\,^\circ\text{C}), \qquad \Delta G^\circ(310.0\text{ K}) = -168.0 - 310.0(-0.460) = -25.40\text{ kcal/mol}.$$
2. **SantaLucia salt shift at $[M^+] = 0.10\text{ M}$:** With $N_{\text{bp}} - 1 = 20$ steps, $\Delta S_{\text{salt}} = (0.368 \times 10^{-3})(20)\ln(0.10) = -0.01695\text{ kcal/(mol}\cdot\text{K)}$, giving:
   $$T_m(0.10\text{ M}) = \frac{-168.0}{-0.460 - 0.01695 - 0.02883} = 332.16\text{ K}\ (59.0\,^\circ\text{C}),$$
   an $11.5\text{ K}$ drop under tenfold lower counterion screening.
3. **Plasmid supercoiling and elastic partitioning:** For a $N_{\text{bp}} = 4200\text{ bp}$ cccDNA ($L = 1428\text{ nm}$, $\text{Lk}_0 = 400$) with $C = 96.0\text{ nm}\cdot k_B T$ and $B_{\text{eff}} = 32.0\text{ nm}\cdot k_B T$, 12 gyrase cycles introduce $\Delta\text{Lk} = -24$ ($\text{Lk} = 376$, $\sigma = -0.060$):
   $$\frac{\Delta\text{Tw}}{\Delta\text{Lk}} = \frac{32.0}{128.0} = 0.250 \implies \Delta\text{Tw} = -6.0, \qquad \Delta\text{Wr} = -18.0,$$
   preserving $\text{Tw} + \text{Wr} = 394 + (-18) = 376$. With $K_{\text{eff}} = 24.0\text{ nm}\cdot k_B T$, stored elastic free energy is $\Delta G_{\text{sc}} = \frac{2\pi^2(24.0)}{1428}(-24)^2 = 191.1\,k_B T$ ($117.7\text{ kcal/mol}$ at $310\text{ K}$) and torque is $|\Gamma| = 2.53\,k_B T/\text{rad}$.

## 6. Quantitative Scaling & Regime Comparison Table

| Physical Regime | Controlling Parameter / Criterion | Scaling Law | Biophysical & Quantitative Outcome |
| --- | --- | --- | --- |
| Dilute two-state duplex | $C_T / 4 \ll 1\text{ M}$, $\Delta C_p^\circ \approx 0$ | $T_m^{-1} = \frac{\Delta S^\circ}{\Delta H^\circ} + \frac{R}{\Delta H^\circ}\ln(C_T/4)$ | Higher strand concentration raises $T_m$ logarithmically; step order sets $\Delta H^\circ$ |
| Monovalent salt screening | $[M^+] \in [0.01, 1.0]\text{ M}$ | $\Delta S^\circ([M^+]) = \Delta S^\circ(1\text{ M}) + 0.368 \times 10^{-3}(N_{\text{bp}}-1)\ln[M^+]$ | Tenfold lower salt lowers $T_m$ by $\sim 10\text{–}16\text{ K}$ for $20\text{ bp}$ duplexes |
| Unimolecular hairpin | Intramolecular stem folding | $T_m = \Delta H^\circ/\Delta S^\circ$ (independent of $C_T$) | Concentration-independent melting; competes kinetically with duplex pairing |
| Mildly supercoiled cccDNA | $|\sigma| \lesssim 0.06$, intact backbones | $\Delta G_{\text{sc}} = \frac{2\pi^2 K_{\text{eff}}}{L}(\Delta\text{Lk})^2$, $\Delta\text{Wr}/\Delta\text{Tw} = C/B_{\text{eff}}$ | $\sim 75\%$ writhe share; negative torque assists origin and promoter unwinding |
| Strongly underwound DNA | $\sigma \lesssim -0.07$ or AT-rich tract | $\Delta G_{\text{melt}} < |\Gamma|\,2\pi\,\Delta\text{Tw}$ | Local denaturation bubbles, cruciforms, or B-to-Z transitions clamp torque |
| Single-strand nicked plasmid | One broken phosphodiester bond | $\text{Lk}$ invariant broken; $\Delta G_{\text{sc}} \to 0$ | Free swivel relaxation collapses $\text{Wr} \to 0$ and restores $\text{Tw} \to \text{Lk}_0$ |

## 7. Model Breakdown & Experimental Confounders

Two-state nearest-neighbor melting and harmonic elastic-rod topology fail under four experimental confounders:

1. **Heat-capacity curvature and multistate melting:** Long or GC-segmented duplexes exhibit $\Delta C_p^\circ \neq 0$ (curving van 't Hoff plots) and form internal bubbles or intramolecular hairpins, breaking two-state $\alpha = 0.5$ extraction.
2. **Divalent cations and cellular crowding:** Millimolar $\text{Mg}^{2+}$ bridges phosphate backbones far more strongly than monovalent $\ln[M^+]$ scaling predicts, while macromolecular crowding shifts water activity and effective strand concentration.
3. **Plectonemic buckling and stress-induced denaturation:** High $|\sigma|$ triggers electrostatic strand-strand repulsion, abrupt buckling thresholds, and local melting (SIDD), invalidating constant-$K_{\text{eff}}$ quadratic elasticity.
4. **Strict non-operational scope boundaries:** All oligonucleotide parameters, salt shifts, and supercoiled plasmid models are original synthetic teaching examples; clinical diagnostic hybridization thresholds, wet-lab melting or amplification recipes, and therapeutic nucleic-acid dosing rules are strictly excluded.
