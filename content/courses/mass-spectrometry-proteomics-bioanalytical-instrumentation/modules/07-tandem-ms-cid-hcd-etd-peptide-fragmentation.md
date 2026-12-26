# Tandem MS (CID/HCD/ETD) Peptide Backbone $b$/$y$ Fragmentation & De Novo / Library Scoring

## Learning aims

Measuring an intact precursor ion's $m/z$ to $1\ \mathrm{ppm}$ narrows elemental composition dramatically, yet fails completely to distinguish sequence isomers (such as peptides `G-A-V-K` versus `A-G-V-K` or `V-A-G-K`), pinpoint post-translational modification (PTM) sites, or resolve structural metabolites with identical molecular formulas. Tandem mass spectrometry (MS/MS) solves structural ambiguity by isolating a narrow precursor packet in $Q_1$, activating it inside a collision or reaction cell to cleave covalent backbone bonds cleanly, and measuring the resulting product-ion spectrum in MS2. In this module we derive center-of-mass collision energy conversion ($E_{\mathrm{cm}}$) in beam-type HCD and CID on the synthetic fragmentation model `SynFrag-7`, construct exact monoisotopic peptide $b$-ion and $y$-ion ladders obeying the Roepstorff–Fohlman–Biemann nomenclature and complementary sum identity, quantify spectral-library cosine similarity, calculate doubly charged phosphorylation neutral-loss shifts, and contrast vibrational CID/HCD cleavage against non-ergodic radical electron-transfer dissociation (ETD).

## Ion activation physics: Vibrational CID/HCD vs. radical ETD

Three distinct gas-phase dissociation mechanisms underpin modern proteomics and bioanalytical tandem MS:
1. **Resonant Ion-Trap CID (Collision-Induced Dissociation):** Trapped precursor ions are resonantly excited by a narrow-band supplemental RF waveform inside a helium-filled ion trap. Successive low-energy collisions pump vibrational energy slowly across all internal degrees of freedom (ergodic intramolecular vibrational energy redistribution, IVR), rupturing the weakest covalent bonds—primarily amide $\mathrm{C}-\mathrm{N}$ peptide bonds (producing N-terminal **$b$-ions** and C-terminal **$y$-ions**) and, unfortunately, labile PTM bonds such as serine/threonine O-phosphorylation ($-\mathrm{H}_3\mathrm{PO}_4$, $-97.9769\ \mathrm{Da}$). Because the ion trap must hold the precursor at $q \approx 0.25$ during excitation while ejecting any fragment with $q > 0.908$, resonant ion-trap CID suffers from the **one-third low-mass cutoff (LMCO)**, losing low-$m/z$ $b_1/y_1$ ions and isobaric TMT/iTRAQ reporter ions ($m/z\ 114$–$134$).
2. **Beam-Type HCD (Higher-Energy Collisional Dissociation / Q-TOF CID):** Precursor ions accelerate linearly across a DC potential drop ($E_{\mathrm{lab}} = z e \Delta V$) into a multipole collision cell pressurized with $\mathrm{N}_2$ or $\mathrm{Ar}$. Higher collision energies and multiple sequential collisions still cleave amide bonds into rich $b$- and $y$-ion series (often favoring intense $y$-ions and informative immonium ions while secondary fragmentation attenuates higher $b$-ions), yet **completely eliminate the one-third low-mass cutoff**, preserving $y_1$, $b_2$, and reporter ions cleanly.
3. **Electron-Transfer Dissociation (ETD) and Electron-Capture Dissociation (ECD):** Multiply protonated cations ($z \ge 2$, optimally $z \ge 3$) react with radical fluoranthene anions (ETD) or low-energy free electrons (ECD), transferring an electron to a protonated backbone site to create an odd-electron radical cation. Rapid, **non-ergodic** radical cleavage breaks the backbone $\mathrm{N}-\mathrm{C}_\alpha$ bond into **$c$-ions** and **$z^{\bullet}$-ions** before energy redistributes into weak side-chain bonds—leaving labile phosphorylation, O-GlcNAcylation, and sulfation modifications completely intact on the backbone fragments for unambiguous site localization!

Under the **Mobile Proton Model** of CID/HCD, when ionizing protons outnumber strongly basic arginine residues, thermal activation mobilizes a proton onto backbone amide nitrogens, weakening the amide bond and promoting nucleophilic attack by the adjacent N-terminal carbonyl oxygen to form an oxazolone $b_i^+$ ion and neutral C-terminal peptide (or protonated $y_{n-i}^+$ ion). Cleavage immediately N-terminal to **proline** (the "proline effect") yields unusually intense $y$-ions due to proline's high tertiary-amide proton affinity and favorable ring geometry, while cleavage C-terminal to proline is strongly disfavored.

## Derivation: Center-of-mass energy, $b$/$y$ ion ladders, complementary sums, cosine scoring, and PTM shifts

### 1. Center-of-mass collision energy ($E_{\mathrm{cm}}$)

When an ion of mass $m_p$ and laboratory kinetic energy $E_{\mathrm{lab}} = z e \Delta V$ strikes a stationary neutral collision-gas atom or molecule of mass $m_g$ ($\mathrm{He} = 4.0$, $\mathrm{N}_2 = 28.0$, $\mathrm{Ar} = 40.0\ \mathrm{Da}$), conservation of linear momentum requires the combined system to retain kinetic energy of the center of mass. Only the remaining **center-of-mass collision energy** $E_{\mathrm{cm}}$ is physically available to convert into internal vibrational excitation:

$$
\begin{aligned}
E_{\mathrm{cm}} &= E_{\mathrm{lab}}\,\frac{m_g}{m_p + m_g}.
\end{aligned}
$$

Two critical design consequences emerge immediately: heavier collision gases ($\mathrm{Ar}$ vs. $\mathrm{N}_2$ vs. $\mathrm{He}$) transfer a much larger fraction of $E_{\mathrm{lab}}$ into internal energy per collision, and larger peptides ($m_p \gg m_g$) require proportionally higher $E_{\mathrm{lab}}$ (scaled linearly with precursor $m/z$ via Normalized Collision Energy, NCE) to achieve equivalent internal fragmentation energy!

### 2. Monoisotopic peptide $b$-ion and $y$-ion ladders and complementary sum identity

Let $r_1, r_2, \ldots, r_n$ denote the monoisotopic **residue masses** (exact amino acid mass minus $\mathrm{H}_2\mathrm{O} = 18.0106\ \mathrm{Da}$) from N-terminus to C-terminus. The intact neutral peptide mass is $M = \sum_{k=1}^{n} r_k + m_{\mathrm{H}_2\mathrm{O}}$, and its singly protonated precursor is $[\mathrm{M}+\mathrm{H}]^+ = M + m_{\mathrm{H}^+}$ (with $m_{\mathrm{H}^+} = 1.0073\ \mathrm{Da}$). Cleaving the amide bond after residue $i$ generates singly charged $b_i^+$ (carrying the N-terminal $\mathrm{H}$ plus one proton, canceling the lost $\mathrm{OH}$) and $y_{n-i}^+$ (retaining the C-terminal $\mathrm{OH}$, gaining an H-transfer across the cleaved bond, plus one proton—i.e., one complete $\mathrm{H}_2\mathrm{O}$ plus $\mathrm{H}^+$):

$$
\begin{aligned}
b_i^{+} &= \sum_{k=1}^{i} r_k + m_{\mathrm{H}^{+}}, \\
y_{n-i}^{+} &= \sum_{k=i+1}^{n} r_k + m_{\mathrm{H}_2\mathrm{O}} + m_{\mathrm{H}^{+}}.
\end{aligned}
$$

Adding any complementary pair $(b_i^+, y_{n-i}^+)$ recovers the entire peptide sum plus two protons—the **complementary ion sum identity** that de novo sequencing algorithms exploit to separate $b$-series from $y$-series peaks:

$$
\begin{aligned}
b_i^{+} + y_{n-i}^{+} &= \sum_{k=1}^{n} r_k + m_{\mathrm{H}_2\mathrm{O}} + 2 m_{\mathrm{H}^{+}} = [\mathrm{M}+\mathrm{H}]^{+} + m_{\mathrm{H}^{+}}.
\end{aligned}
$$

Successive peaks within the same ion series differ by exact amino-acid residue masses ($b_{i+1}^+ - b_i^+ = r_{i+1}$ and $y_{j+1}^+ - y_j^+ = r_{n-j}$), enabling direct sequence read-off except for strictly isobaric leucine/isoleucine ($\mathrm{L/I} = 113.0841\ \mathrm{Da}$) and nearly isobaric lysine/glutamine ($\mathrm{K} = 128.0950$ vs. $\mathrm{Q} = 128.0586\ \mathrm{Da}$, $\Delta m = 0.0364\ \mathrm{Da}$, easily resolved by HRMS!).

### 3. Spectral-library cosine similarity scoring

Matching an experimental MS2 fragment-intensity vector $\mathbf{u}$ (binned or peak-matched by $m/z$) against a reference library or deep-learning-predicted spectrum $\mathbf{v}$ quantifies pattern concordance independently of overall signal intensity via the normalized inner product (**cosine similarity**):

$$
\begin{aligned}
\cos\theta &= \frac{\mathbf{u} \cdot \mathbf{v}}{\|\mathbf{u}\|_2\,\|\mathbf{v}\|_2} = \frac{\sum_k u_k v_k}{\sqrt{\sum_k u_k^{2}}\,\sqrt{\sum_k v_k^{2}}}.
\end{aligned}
$$

Values near $1.00$ denote tightly matched fragment intensity patterns, whereas mismatched isomers or heavily chimeric spectra drop sharply toward zero.

### 4. Labile phosphorylation neutral-loss $m/z$ shift

Adding a phosphate group to serine, threonine, or tyrosine shifts neutral peptide mass by $+\mathrm{HPO}_3 = +79.9663\ \mathrm{Da}$. Under vibrational CID/HCD, $\beta$-elimination of intact phosphoric acid ($\mathrm{H}_3\mathrm{PO}_4$, neutral mass $97.9769\ \mathrm{Da}$) from a precursor of charge state $z$ produces a signature neutral-loss peak shifted downward on the $m/z$ axis by:

$$
\begin{aligned}
\Delta\!\left(\frac{m}{z}\right)_{\mathrm{NL}} &= \frac{97.9769}{z}.
\end{aligned}
$$

## Fully worked example

Work through all five tandem-MS calculations on the synthetic fragmentation platform `SynFrag-7`, using exact monoisotopic residue masses $\mathrm{G} = 57.0215$, $\mathrm{A} = 71.0371$, $\mathrm{V} = 99.0684$, $\mathrm{K} = 128.0950$, $\mathrm{H}_2\mathrm{O} = 18.0106$, and $\mathrm{H}^+ = 1.0073\ \mathrm{Da}$:

1. **Center-of-mass collision energy ($\mathrm{N}_2$ vs. $\mathrm{Ar}$ at $E_{\mathrm{lab}} = 30.0\ \mathrm{eV}$):**
   For a peptide ion of mass $m_p = 772.0\ \mathrm{Da}$ colliding with $\mathrm{N}_2$ ($m_g = 28.0\ \mathrm{Da}$, total mass $800.0\ \mathrm{Da}$):

$$
\begin{aligned}
E_{\mathrm{cm}}(\mathrm{N}_2) &= 30.0 \times \frac{28.0}{772.0 + 28.0} = 30.0 \times 0.0350 = 1.050\ \mathrm{eV}.
\end{aligned}
$$

   Switching collision gas to heavier argon ($m_g = 40.0\ \mathrm{Da}$ with $m_p = 760.0\ \mathrm{Da}$) raises $E_{\mathrm{cm}}$ to $30.0 \times (40.0 / 800.0) = 1.500\ \mathrm{eV}$—converting $43\%$ more laboratory kinetic energy into vibrational excitation per single collision!

2. **Exact $b$/$y$ ladder and complementary sum for synthetic tetrapeptide `G-A-V-K`:**
   The neutral mass is $M = 57.0215 + 71.0371 + 99.0684 + 128.0950 + 18.0106 = 373.2326\ \mathrm{Da}$, so $[\mathrm{M}+\mathrm{H}]^+ = 374.2399$. Computing $b_2^+$ (`GA`) and $y_2^+$ (`VK`):

$$
\begin{aligned}
b_2^{+} &= 57.0215 + 71.0371 + 1.0073 = 129.0659, \\
y_2^{+} &= 99.0684 + 128.0950 + 18.0106 + 1.0073 = 246.1813, \\
b_2^{+} + y_2^{+} &= 129.0659 + 246.1813 = 375.2472 = 374.2399 + 1.0073 = [\mathrm{M}+\mathrm{H}]^{+} + m_{\mathrm{H}^{+}}.
\end{aligned}
$$

   Given only $[\mathrm{M}+\mathrm{H}]^+ = 374.2399$ and observed $b_2^+ = 129.0659$, the complementary identity immediately predicts $y_2^+ = 374.2399 + 1.0073 - 129.0659 = 246.1813$ without knowing the C-terminal sequence in advance!

3. **Spectral-library cosine similarity:**
   Comparing observed 3-peak fragment intensity vector $\mathbf{u} = (3, 4, 0)$ ($\|\mathbf{u}\|_2 = 5$) against library vector $\mathbf{v} = (4, 3, 0)$ ($\|\mathbf{v}\|_2 = 5$):

$$
\begin{aligned}
\cos\theta &= \frac{3(4) + 4(3) + 0(0)}{5 \times 5} = \frac{24}{25} = 0.9600.
\end{aligned}
$$

4. **Doubly charged phosphopeptide neutral-loss shift:**
   For a $z = 2$ phosphopeptide shedding neutral $\mathrm{H}_3\mathrm{PO}_4$ ($97.9769\ \mathrm{Da}$):

$$
\begin{aligned}
\Delta\!\left(\frac{m}{z}\right)_{\mathrm{NL}} &= \frac{97.9769}{2} = 48.9885\ \mathrm{Th}.
\end{aligned}
$$

   Observing a dominant $-48.99\ \mathrm{Th}$ loss peak below a doubly charged precursor immediately flags serine/threonine phosphorylation while signaling that ETD or supplemental activation (EThcD) is needed to localize the exact modified residue if multiple Ser/Thr sites coexist.

## Regimes, model breakdown and non-clinical scope

Several chemical and instrumental realities complicate idealized $b$/$y$ ladder interpretation:
- **Internal fragments, water/ammonia losses, and sequence scrambling:** At elevated HCD energies, primary $b$-ions undergo secondary cyclization and re-opening ("$b$-ion scrambling") or shed $\mathrm{CO}$ ($-27.9949\ \mathrm{Da}$, forming $a$-ions), $\mathrm{H}_2\mathrm{O}$ ($-18.0106\ \mathrm{Da}$ from Ser/Thr/Glu/Asp), and $\mathrm{NH}_3$ ($-17.0265\ \mathrm{Da}$ from Asn/Gln/Lys/Arg), cluttering spectra with non-canonical peaks.
- **Leucine/isoleucine structural degeneracy:** Because Leu and Ile are constitutional isomers with identical monoisotopic mass ($113.0841\ \mathrm{Da}$), standard CID/HCD $b$/$y$ ladders cannot distinguish them; resolving $\mathrm{L}$ from $\mathrm{I}$ requires side-chain $w$-ion cleavage via hot-ECD, EThcD, or $\mathrm{MS}^3$ fragmentation.
- **Charge-state constraints in ETD:** Because ETD neutralizes one unit of charge upon electron transfer, singly charged precursors ($z = 1$) yield neutral fragments invisible to the mass analyzer, and doubly charged low-charge-density precursors often undergo nondissociative electron transfer (ETnoD) unless gentle vibrational activation (EThcD / AI-ETD) disrupts noncovalent hydrogen bonds holding the $c/z^{\bullet}$ pair together.
- **Chimeric precursor co-isolation:** When multiple peptides co-elute inside the same quadrupole isolation window, their overlaid $b$/$y$ ladders depress cosine similarity and require multiplexed scoring or narrower isolation.

All peptide sequences (`G-A-V-K`), collision energies, and library vectors in `SynFrag-7` are strictly benign `synthetic-original` computational teaching models. This package is an unreviewed, formative-only, personal open-source learning resource developed with substantial AI assistance; it confers no academic credit, contains zero wet-lab proteomics digestion or clinical diagnostic SOPs, and makes strictly zero clinical, diagnostic, forensic, or regulated bioanalytical claims.
