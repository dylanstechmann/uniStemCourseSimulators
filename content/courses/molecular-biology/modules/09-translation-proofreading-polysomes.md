# Translation Initiation, Ribosome Kinetic Proofreading, Codon Dwell Times, and Polysome Flux

**Course:** Molecular Biology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or wet-lab protocol claims.

## 1. Initiation Mechanics and Rate-Limiting Commitment

Protein synthesis converts nucleotide sequence into polypeptide chains via initiation, elongation, termination, and ribosome recycling. Because a single initiation event commits a ribosome to synthesizing hundreds of peptide bonds, initiation is usually the primary kinetic bottleneck controlling protein output:
- **Bacteria:** The $30\text{S}$ ribosomal subunit pairs its anti-Shine–Dalgarno $16\text{S}$ rRNA sequence with the mRNA Shine–Dalgarno (SD) motif upstream of $\text{AUG}$, assisted by $\text{IF1, IF2, IF3}$ and $\text{fMet-tRNA}_i^{\text{fMet}}$.
- **Eukaryotes:** The $43\text{S}$ pre-initiation complex binds the $5'\ \text{m}^7\text{G}$ cap via $\text{eIF4E/eIF4G}$ ($\text{eIF4F}$) and scans $5' \to 3'$ until base-pairing with the $\text{AUG}$ start codon triggers $\text{eIF2}$-GTP hydrolysis and $60\text{S}$ subunit joining.

If ribosome initiation occurs at effective rate $k_{\text{init}}\ (\text{s}^{-1})$ on an unsaturated mRNA ($L$ codons) and each ribosome clears the initiation footprint $l_{\text{rib}} \approx 10\text{ codons}$ in time $\tau_{\text{clear}} = l_{\text{rib}} / v_{\text{el}}$, the effective initiation flux saturates as $\alpha_p = k_{\text{init}} / (1 + k_{\text{init}}\tau_{\text{clear}})$.

## 2. Ribosome Kinetic Proofreading via Irreversible GTP Hydrolysis

How does the ribosome achieve a codon misreading error rate of $\sim 10^{-4}$ to $10^{-3}$ per amino acid when a single $\text{G:U}$ wobble mismatch in the codon–anticodon minihelix differs from a cognate $\text{G:C}$ pair by only $\Delta\Delta G^\circ \approx 2.5\text{–}3.5\text{ kcal/mol}$?

Equilibrium binding alone limits error to $f_{\text{eq}} = \exp(-\Delta\Delta G^\circ / RT) \sim 5 \times 10^{-3}$ to $1.5 \times 10^{-2}$. The ribosome overcomes this thermodynamic ceiling using **EF-Tu–GTP kinetic proofreading**:
1. **Initial selection (Step 1):** Ternary complex ($\text{aa-tRNA} \cdot \text{EF-Tu} \cdot \text{GTP}$) binds the A-site reversibly. Near-cognate complexes dissociate faster ($k_{-1,\text{near}} > k_{-1,\text{cog}}$) before 16S/18S monitoring bases trigger GTPase activation ($k_{\text{GTP}}$), yielding first-stage error $f_1 \approx f_{\text{eq}}$ (or lower when $k_{\text{GTP}}$ also favors cognate geometry).
2. **Proofreading rejection (Step 2):** Once $\text{EF-Tu}$ hydrolyzes GTP and releases $\text{GDP} + \text{P}_i$, the reaction cannot run backward. Before peptide-bond accommodation ($k_{\text{acc}}$), the unshielded aminoacyl-tRNA can still dissociate irreversibly ($k_{\text{rej}}$). Because near-cognate complexes reject much faster than cognate ones ($k_{\text{rej,near}} / k_{\text{acc}} \gg k_{\text{rej,cog}} / k_{\text{acc}}$), the second discrimination factor $f_2 \sim f_{\text{eq}}$ multiplies the first:

$$f_{\text{total}} = f_1 \cdot f_2 = \left(\frac{k_{\text{GTP}} / (k_{\text{GTP}} + k_{-1,\text{near}})}{k_{\text{GTP}} / (k_{\text{GTP}} + k_{-1,\text{cog}})}\right) \cdot \left(\frac{k_{\text{acc}} / (k_{\text{acc}} + k_{\text{rej,near}})}{k_{\text{acc}} / (k_{\text{acc}} + k_{\text{rej,cog}})}\right) \gtrsim f_{\text{eq}}^2.$$

Notice the fundamental thermodynamic trade-off: achieving quadratic error suppression requires burning free energy ($\Delta G_{\text{GTP}} \ll -10\,k_B T$) and discarding a fraction of correct cognate tRNAs as a proofreading tax!

## 3. Codon Dwell Times and Polysome Traffic (TASEP Flux Bounds)

Once in elongation, a ribosome spends average dwell time $\tau_i$ at codon $i$ ($i = 1, \dots, L_{\text{codons}}$), governed by cognate ternary-complex abundance and peptidyl-transfer kinetics. Total single-ribosome transit time and mean elongation rate are:

$$T_{\text{el}} = \sum_{i=1}^{L_{\text{codons}}} \tau_i, \qquad \bar{v}_{\text{el}} = \frac{L_{\text{codons}}}{T_{\text{el}}}.$$

Multiple ribosomes translate the same mRNA simultaneously as a **polysome**. By Little's law, when ribosomes do not collide (low density), steady-state ribosome count on the transcript is $\langle N_{\text{rib}} \rangle = J \, T_{\text{el}}$ and linear ribosome density is $\rho = \langle N_{\text{rib}} \rangle / L_{\text{codons}} = J / \bar{v}_{\text{el}}$, where $J$ is the protein synthesis current ($\text{proteins/s/mRNA}$).

However, each ribosome occupies a steric footprint of $l \approx 10\text{ codons}$. In the **Totally Asymmetric Simple Exclusion Process (TASEP)** with footprint $l$ and uniform hopping rate $v_0$:

$$J(\rho) = \frac{\rho \, v_0 \, (1 - \rho l)}{1 - \rho (l - 1)},$$

which reaches a **maximal elongation capacity** at density $\rho^* = \frac{1}{\sqrt{l}(\sqrt{l} + 1)}$:

$$J_{\max} = \frac{v_0}{(\sqrt{l} + 1)^2}.$$

If initiation attempts exceed $J_{\max}$ or a slow rare-codon cluster lowers local $v_{\text{slow}} < k_{\text{init}}$, ribosomes queue upstream of the bottleneck, causing ribosome collisions and triggering No-Go / Ribosome-Associated Quality Control (RQC) rather than faster protein synthesis!

## 4. Worked Example: Proofreading Fidelity, Polysome Spacing, and TASEP Capacity

Consider a synthetic mRNA `SynthORF-9A` of length $L_{\text{codons}} = 300\text{ codons}$ with ribosome footprint $l = 9\text{ codons}$ (so $\sqrt{l} = 3$).

1. **Kinetic proofreading discrimination:** Suppose a near-cognate mismatch has $\Delta\Delta G^\circ = 2.80\text{ kcal/mol}$ at $310\text{ K}$ ($RT = 0.616\text{ kcal/mol}$).
   - Equilibrium floor: $f_{\text{eq}} = \exp(-2.80 / 0.616) = 1.062 \times 10^{-2}$ ($\approx 1\text{ error in } 94\text{ codons}$).
   - Ideal two-step proofreading floor: $f_{\text{proof}} = f_{\text{eq}}^2 = 1.127 \times 10^{-4}$ ($\approx 1\text{ error in } 8870\text{ codons}$).
2. **Codon dwell and polysome occupancy:** Suppose $280$ fast codons take $\tau_{\text{fast}} = 0.050\text{ s}$ each ($14.0\text{ s}$) and $20$ slow codons take $\tau_{\text{slow}} = 0.300\text{ s}$ each ($6.0\text{ s}$), giving $T_{\text{el}} = 20.0\text{ s}$ and $\bar{v}_{\text{el}} = 300 / 20.0 = 15.0\text{ codons/s}$. At initiation flux $J = 0.400\text{ s}^{-1}$, mean polysome occupancy is $\langle N_{\text{rib}} \rangle = 0.400 \times 20.0 = 8.00\text{ ribosomes}$ (center-to-center spacing $300 / 8.00 = 37.5\text{ codons}$).
3. **TASEP maximum current:** With uniform local hopping rate $v_0 = 16.0\text{ codons/s}$ and $l = 9$, the theoretical TASEP current cap is:
   $$J_{\max} = \frac{16.0}{(\sqrt{9} + 1)^2} = \frac{16.0}{16} = 1.00\text{ proteins/s}.$$
   If a stall cluster drops local $v_{\text{slow}}$ to $2.00\text{ codons/s}$ while initiation pushes $J_{\text{attempt}} = 0.400\text{ s}^{-1} > 2.00 / 16 = 0.125\text{ s}^{-1}$, queuing and collisions become unavoidable.

## 5. Model Assumptions and Non-Operational Boundaries

TASEP current formulas assume homogeneous single-site stepping with fixed footprint $l$ and neglect co-translational protein folding forces, ribosomal frameshifting, and mRNA secondary-structure unwinding delays. All codon times and error floors are synthetic educational quantities; no mRNA codon-optimization algorithms for clinical therapeutics or cell-free manufacturing recipes are included.
