# Nucleosome Positioning Energetics, Histone-Tail Thermodynamics & Chromatin Cooperative Switching

## Learning aims

Eukaryotic genomes store roughly two meters of double-stranded DNA inside a cell nucleus only a few micrometers across, yet regulatory enzymes must locate specific cis-regulatory motifs within minutes. Packaging DNA around histone octamers resolves the physical compaction problem while simultaneously erecting an energetic gate over transcriptional access. Rather than acting as inert structural spools, nucleosomes behave as thermally fluctuating statistical-mechanical machines whose positioning, spontaneous DNA unwrapping, electrostatic tail contacts, and cooperative remodeling govern gene expression and age-associated chromatin drift. In this module we derive the worm-like chain (WLC) elastic bending penalty required to wrap $147\ \mathrm{bp}$ of B-form DNA around the nucleosome core particle, connect sequence-dependent $10.4\ \mathrm{bp}$ dinucleotide anisotropy to rotational phasing, formulate Polach–Widom Boltzmann site-exposure probabilities, quantify the exponential accessibility gain from histone-tail lysine acetylation, and model cooperative chromatin domain opening via Hill switching.

## Structural architecture of the nucleosome core particle

The fundamental repeating subunit of eukaryotic chromatin is the nucleosome core particle (NCP), comprising an octamer of two copies each of core histones H2A, H2B, H3, and H4 wrapped by approximately $147\ \mathrm{bp}$ (about $1.65$ left-handed superhelical turns) of B-form double-stranded DNA. Adjacent core particles are separated by variable-length linker DNA—typically $20$ to $70\ \mathrm{bp}$ depending on cell type, transcriptional activity, and linker histone H1 occupancy—giving a nucleosome repeat length ($\mathrm{NRL}$) of $167$ to $217\ \mathrm{bp}$:

$$\begin{aligned}
L_{\mathrm{linker}} &= \mathrm{NRL} - 147\ \mathrm{bp}.
\end{aligned}$$

Two competing physical forces set the free-energy balance of nucleosome assembly. First, double-stranded B-DNA is a remarkably stiff semiflexible polymer with a persistence length $l_p \approx 50.0\ \mathrm{nm}$ (roughly $147\ \mathrm{bp}$ at $0.34\ \mathrm{nm/bp}$). Bending one persistence length of DNA tightly around an octamer radius of $R_w \approx 4.30\ \mathrm{nm}$ costs well over $150\ \mathrm{kJ/mol}$ of elastic distortion energy. Second, the globular histone core presents a curved ramp of $14$ periodic arginine-rich minor-groove contact patches and positively charged basic surface residues that form electrostatic ion pairs and hydrogen bonds with the negatively charged phosphodiester backbone, releasing counterions into bulk solvent and supplying sufficient favorable binding free energy ($\sim 180$–$220\ \mathrm{kJ/mol}$) to yield a modestly stable net wrapping free energy of roughly $20$–$50\ \mathrm{kJ/mol}$ under physiological ionic strength.

Because the net stability equals the small difference between two very large opposing energies (elastic bending cost minus electrostatic binding gain), subtle variations in DNA sequence flexibility or histone post-translational modifications produce dramatic exponential shifts in nucleosome occupancy and DNA accessibility.

## Derivation: Worm-like chain DNA bending, Boltzmann site exposure, and electrostatic acetylation shifts

### 1. Worm-like chain elastic bending energy of nucleosomal DNA

Modeling double-stranded DNA as an isotropic inextensible elastic rod (the worm-like chain, WLC) with bending rigidity $\kappa_B = l_p k_B T$, the molar bending energy required to curve a contour length $L_{\mathrm{wrap}}$ into a uniform circular arc of radius $R_w$ (curvature $1 / R_w$) at temperature $T$ (with molar gas constant $R = 8.3145 \times 10^{-3}\ \mathrm{kJ/(mol \cdot K)}$) is:

$$\begin{aligned}
E_{\mathrm{bend}} &= \frac{1}{2}\,\kappa_B \int_{0}^{L_{\mathrm{wrap}}} \left(\frac{1}{R_w}\right)^2 ds \cdot N_A = \frac{l_p\,L_{\mathrm{wrap}}}{2 R_w^2}\,R T.
\end{aligned}$$

Here $L_{\mathrm{wrap}} = N_{\mathrm{bp}} \times 0.34\ \mathrm{nm/bp}$ gives $L_{\mathrm{wrap}} \approx 50.0\ \mathrm{nm}$ for $147\ \mathrm{bp}$. Because $E_{\mathrm{bend}}$ scales linearly with sequence-dependent persistence length $l_p$ and inversely with $R_w^2$, stiff homopolymeric poly(dA:dT) tracts with elevated $l_p$ incur a severe bending penalty and act as intrinsic nucleosome-excluding barriers upstream of active promoters. Conversely, sequences containing AA, TT, or TA dinucleotides spaced every $\approx 10.4\ \mathrm{bp}$ (one helical pitch of nucleosomal DNA) exhibit intrinsic minor-groove narrowing that aligns inward toward the histone core, whereas GC dinucleotides compress the major groove outward—lowering $E_{\mathrm{bend}}$ by $10$–$20\ \mathrm{kJ/mol}$ and locking both translational and rotational phasing.

### 2. Polach–Widom spontaneous DNA breathing and site exposure

Even without ATP-dependent chromatin remodelers, nucleosomal DNA undergoes rapid thermally driven partial unwrapping starting from either entry/exit end. If exposing a transcription-factor recognition site at depth $x$ inside the core particle requires breaking a subset of histone–DNA contacts with net unfolding free-energy cost $\Delta G_{\mathrm{unwrap}}(x) > 0$, detailed balance defines the site-exposure equilibrium constant $K_{\mathrm{eq}}(x)$ and open probability $f_{\mathrm{open}}(x)$:

$$\begin{aligned}
K_{\mathrm{eq}}(x) &= \frac{[\mathrm{unwrapped}]}{[\mathrm{wrapped}]} = \exp\!\left(-\frac{\Delta G_{\mathrm{unwrap}}(x)}{R T}\right), \\
f_{\mathrm{open}}(x) &= \frac{K_{\mathrm{eq}}(x)}{1 + K_{\mathrm{eq}}(x)} = \frac{1}{1 + \exp\!\left(\Delta G_{\mathrm{unwrap}}(x) / (R T)\right)}.
\end{aligned}$$

Because $\Delta G_{\mathrm{unwrap}}(x)$ climbs roughly monotonically from the DNA entry site toward the central dyad axis, accessibility drops by three to five orders of magnitude across just $50\ \mathrm{bp}$ of inward displacement. Pioneer transcription factors overcome this gradient either by recognizing partial motifs displayed on the solvent-exposed outer face of wrapped DNA or by exploiting cooperative binding with adjacent factors that capture transiently unwrapped conformations ("collaborative competition").

### 3. Histone-tail lysine acetylation electrostatics

Core histones carry intrinsically disordered N-terminal tails rich in positively charged lysine ($\mathrm{Lys}^+$) and arginine ($\mathrm{Arg}^+$) side chains that protrude between DNA gyres and contact both linker DNA and the acidic patch of neighboring octamers. Histone acetyltransferases (HATs) transfer an uncharged acetyl group onto the $\varepsilon$-amino nitrogen of target lysines (such as H3K9ac, H3K27ac, or H4K16ac), neutralizing one full unit of positive charge per modification. In the tightly wrapped limit ($\Delta G_{\mathrm{unwrap}} \gg R T$), if neutralizing $n_{\mathrm{Ac}}$ lysines lowers the unwrapping free-energy barrier by $n_{\mathrm{Ac}} |\Delta g_{\mathrm{Ac}}|$ (where $|\Delta g_{\mathrm{Ac}}|$ is the per-lysine electrostatic stabilization magnitude), the site-exposure equilibrium constant amplifies exponentially:

$$\begin{aligned}
\Delta G_{\mathrm{unwrap,Ac}} &= \Delta G_{\mathrm{unwrap,0}} - n_{\mathrm{Ac}}\,|\Delta g_{\mathrm{Ac}}|, \\
\frac{K_{\mathrm{eq,Ac}}}{K_{\mathrm{eq,0}}} &= \exp\!\left(\frac{n_{\mathrm{Ac}}\,|\Delta g_{\mathrm{Ac}}|}{R T}\right).
\end{aligned}$$

Beyond direct electrostatic weakening of DNA wrapping and inter-nucleosome fiber compaction, acetyl-lysine marks act as docking ligands for bromodomain-containing ATP-dependent remodelers (such as SWI/SNF complexes), coupling thermodynamic destabilization to active nucleosome sliding and eviction.

### 4. Cooperative chromatin domain Hill switching

Across multi-nucleosome enhancer or promoter domains, ATP-dependent remodelers, histone acetyltransferases, and transcription factors act synergistically to open compacted chromatin arrays. Phenomenologically, when a cooperative regulatory complex of effective stoichiometry $n$ (Hill coefficient) at nuclear concentration $[A]$ drives the transition from closed to accessible chromatin with half-activation midpoint $K_A$, the steady-state open fraction follows the Hill switch equation:

$$\begin{aligned}
f_{\mathrm{open}}([A]) &= \frac{[A]^n}{K_A^n + [A]^n} = \frac{([A]/K_A)^n}{1 + ([A]/K_A)^n}.
\end{aligned}$$

High Hill cooperativity ($n \ge 3$) sharpens chromatin accessibility into an ultrasensitive digital switch, converting modest $2$-fold changes in nuclear activator concentration into nearly complete transitions between silent and transcriptionally poised regulatory elements.

## Fully worked example

Consider the abstract synthetic nucleosome core model `SynNuc-1` analyzed at physiological reference temperature $T = 298.15\ \mathrm{K}$ ($R T = 2.47897\ \mathrm{kJ/mol}$, displayed to three decimals as $2.479\ \mathrm{kJ/mol}$):

1. **Worm-like chain DNA bending energy (`SynNuc-1` canonical versus stiff poly(dA:dT) tract):**
   For a wrapped contour length $L_{\mathrm{wrap}} = 50.0\ \mathrm{nm}$, curvature radius $R_w = 4.30\ \mathrm{nm}$ ($2 R_w^2 = 36.98\ \mathrm{nm}^2$), and standard B-DNA persistence length $l_p = 50.0\ \mathrm{nm}$:

$$\begin{aligned}
E_{\mathrm{bend}} &= \frac{50.0 \times 50.0}{2 \times (4.30)^2} \times 2.47897 = \frac{2500.0}{36.98} \times 2.47897 = 67.6041 \times 2.47897 = 167.59\ \mathrm{kJ/mol}.
\end{aligned}$$

   Replacing the sequence with a stiffer poly(dA:dT)-enriched tract having $l_p = 60.0\ \mathrm{nm}$ raises $E_{\mathrm{bend}}$ proportionally to $(3000.0 / 36.98) \times 2.47897 = 201.11\ \mathrm{kJ/mol}$—an extra $+33.52\ \mathrm{kJ/mol}$ elastic penalty that strongly excludes nucleosome occupancy.

2. **Linker DNA length from nucleosome repeat length:**
   A differentiated tissue array exhibiting $\mathrm{NRL} = 192\ \mathrm{bp}$ around the conserved $147\ \mathrm{bp}$ core particle leaves $L_{\mathrm{linker}} = 192 - 147 = 45\ \mathrm{bp}$ of exposed linker DNA available for linker histone H1 or transposase access.

3. **Polach–Widom site-exposure breathing probability:**
   For a regulatory motif positioned inside the core particle with unwrapping barrier $\Delta G_{\mathrm{unwrap}} = 6.00\ \mathrm{kJ/mol}$ at $T = 298.15\ \mathrm{K}$:

$$\begin{aligned}
\frac{\Delta G_{\mathrm{unwrap}}}{R T} &= \frac{6.00}{2.47897} = 2.42036, \\
f_{\mathrm{open}} &= \frac{1}{1 + \exp(2.42036)} = \frac{1}{1 + 11.2499} = 0.081636 \quad (8.16\%).
\end{aligned}$$

   Over $91.8\%$ of the time the binding site remains occluded by the histone core unless assisted by tail modifications or active remodeling.

4. **Histone-tail lysine acetylation fold enhancement:**
   Neutralizing $n_{\mathrm{Ac}} = 3$ positively charged tail lysines where each acetylation relieves $|\Delta g_{\mathrm{Ac}}| = 2.50\ \mathrm{kJ/mol}$ of wrapping stability reduces the unwrapping barrier by $7.50\ \mathrm{kJ/mol}$, boosting the wrapped-limit equilibrium exposure constant by:

$$\begin{aligned}
\frac{K_{\mathrm{eq,Ac}}}{K_{\mathrm{eq,0}}} &= \exp\!\left(\frac{3 \times 2.50}{2.47897}\right) = \exp(3.02545) = 20.60\ \text{fold}.
\end{aligned}$$

5. **Cooperative Hill domain opening:**
   For a multi-nucleosome enhancer switch with midpoint $K_A = 40.0\ \mathrm{nM}$, cooperativity $n = 4$, and activator concentration $[A] = 60.0\ \mathrm{nM}$ ($[A]/K_A = 1.50$, $1.50^4 = 5.0625$):

$$\begin{aligned}
f_{\mathrm{open}} &= \frac{5.0625}{1 + 5.0625} = 0.83505 \quad (83.51\%).
\end{aligned}$$

   Increasing $[A]$ by just $50\%$ above the midpoint drives open-chromatin occupancy from $50.0\%$ to $83.51\%$.

## Regimes, model breakdown and non-clinical scope

The isotropic WLC rod, equilibrium Polach–Widom breathing, and Hill switch equations capture first-order chromatin physics cleanly, yet break down in four important biophysical regimes:
- **Discrete kinking and anisotropic DNA mechanics:** High-resolution nucleosome structures reveal localized base-pair roll kinks at superhelical locations $\mathrm{SHL} \pm 1.5$ and $\pm 4.5$ rather than uniform curvature; sequence-dependent twist–roll coupling alters local bending energies beyond a single scalar $l_p$.
- **Non-equilibrium ATP-driven nucleosome remodeling:** Living nuclei continuously expend ATP hydrolysis free energy ($\sim 50\ \mathrm{kJ/mol}$) through SWI/SNF, ISWI, and CHD remodelers to slide, space, and evict nucleosomes away from thermodynamic DNA-sequence minima—explaining why in vivo nucleosome-depleted regions (NDRs) at transcription start sites differ markedly from salt-dialyzed in vitro nucleosome maps.
- **Higher-order 3D chromatin architecture and phase separation:** Nucleosome arrays fold into topologically associating domains (TADs) bounded by CTCF/cohesin loops and phase-separated heterochromatin condensates mediated by HP1 and histone-tail multivalency, which couple distant genomic loci beyond local single-nucleosome energetics.
- **Ionic strength and divalent cation sensitivity:** Tail–DNA electrostatic energies depend strongly on physiological $\mathrm{Mg}^{2+}$ and $\mathrm{K}^+$ concentrations via nonlinear Poisson–Boltzmann counterion condensation.

All nucleosome parameters (`SynNuc-1`), bending energies, and accessibility values in this module are strictly benign `synthetic-original` computational teaching models. This package is an unreviewed, formative-only, personal open-source learning resource developed with substantial AI assistance; it confers no academic credit, includes zero actionable wet-lab chromatin extraction or remodeling protocols, and makes strictly zero clinical, diagnostic, or therapeutic claims.
