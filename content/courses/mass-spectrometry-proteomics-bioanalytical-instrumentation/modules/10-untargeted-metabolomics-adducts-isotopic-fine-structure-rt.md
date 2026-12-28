# Untargeted Metabolomics: Adduct Deconvolution, Isotopic Fine Structure & Retention-Time Indexing

## Learning aims

Unlike bottom-up proteomics—where linear biopolymers built from $20$ canonical amino acids obey predictable backbone $b$/$y$ fragmentation ladders tied directly to a reference genome—untargeted metabolomics confronts tens of thousands of structurally diverse small molecules ($50$–$1500\ \mathrm{Da}$) spanning polar amino acids, sugars, organic acids, nucleotides, lipids, and exogenous xenobiotics with no universal template genome. Worse still, a single genuine metabolite routinely spawns $5$ to $20$ redundant peak features in an ESI LC-MS chromatogram via salt adduction ($[\mathrm{M}+\mathrm{Na}]^+$, $[\mathrm{M}+\mathrm{NH}_4]^+$), multimers ($[2\mathrm{M}+\mathrm{H}]^+$), $^{13}\mathrm{C}/^{34}\mathrm{S}/^{37}\mathrm{Cl}$ isotopologues, and in-source neutral losses ($[\mathrm{M}+\mathrm{H}-\mathrm{H}_2\mathrm{O}]^+$). In this module we derive adduct mass deconvolution on the synthetic metabolomics benchmark `SynMetab-10`, quantify the ultra-high resolving power required for **isotopic fine structure (IFS)** discrimination of $^{34}\mathrm{S}$ versus $^{13}\mathrm{C}_2$ and $^{37}\mathrm{Cl}$ $M+2$ signatures, formulate linear chromatographic retention-time indexing ($\mathrm{RI}$), evaluate feature-table degeneracy collapse and in-source fragmentation diagnostics, and apply the Metabolomics Standards Initiative (MSI) confidence hierarchy.

## Adduct degeneracy, in-source fragmentation, and MSI confidence levels

When an untargeted peak-picking pipeline (such as XCMS or MZmine) extracts $4800$ distinct $(m/z,\ t_R)$ features from a reversed-phase or HILIC LC-HRMS chromatogram, treating each feature as an independent metabolite severely inflates multiple-testing penalties and generates misleading pathway enrichment! Because adducts, isotopologues, and in-source fragments all derive from the exact same eluting chromatographic band, they share **identical retention times** ($\Delta t_R < 1$–$2\ \mathrm{s}$) and **tightly correlated extracted-ion chromatographic peak shapes** ($r > 0.90$) across samples, allowing automated grouping algorithms (CAMERA / CliqueMS) to collapse raw features by $65\%$–$85\%$ into unique neutral-mass compound groups.

Distinguishing an **authentic low-mass metabolite** from an **in-source fragment** of a heavier co-eluting parent ion (for example, in-source loss of $\mathrm{H}_2\mathrm{O}$ or decarboxylation inside a hot ESI transfer tube) relies on three rigorous diagnostics:
1. Exact chromatographic co-elution and peak-shape correlation with a higher-$m/z$ parent peak across multiple gradient conditions (an authentic co-eluting metabolite separates when column chemistry or gradient slope changes, whereas an in-source fragment remains locked rigidly to its parent's apex!).
2. Presence of the exact same low-$m/z$ ion inside the MS2 collision spectrum of the higher-$m/z$ parent ion at minimal collision energy.
3. Sharp intensity sensitivity to source cone/capillary temperature and declustering voltage.

To prevent over-claiming chemical identity from accurate mass alone, the **Metabolomics Standards Initiative (MSI)** defines four explicit annotation confidence tiers:
- **Level 1 (Identified compound):** Confirmed against an authentic chemical reference standard analyzed on the same analytical platform using at least two orthogonal properties (typically exact $m/z$ + MS2 spectrum + retention time / $\mathrm{RI}$).
- **Level 2 (Putatively annotated compound):** Matched by exact mass plus spectral-library MS2 cosine similarity (without an in-house reference standard analyzed under identical conditions).
- **Level 3 (Putatively characterized compound class):** Matched to a chemical family or substructure via diagnostic neutral losses or class-specific fragment patterns.
- **Level 4 (Unknown feature):** Reproducible $(m/z,\ t_R)$ signal lacking confident formula or structural assignment.

## Derivation: Adduct deconvolution, isotopic fine structure, halogen $M+2$ signatures, and retention indexing

### 1. ESI positive-mode adduct neutral-mass deconvolution

In positive-mode ESI, trace alkali and ammonium ions present in mobile phases and glassware compete with protons to form multiple adducts of the identical neutral molecule $M$:

$$
\begin{aligned}
\left(\frac{m}{z}\right)_{[\mathrm{M}+\mathrm{H}]^{+}} &= M + 1.007276, \\
\left(\frac{m}{z}\right)_{[\mathrm{M}+\mathrm{NH}_4]^{+}} &= M + 18.033826 \quad (\Delta = +17.02655\ \mathrm{Da\ vs.\ }[\mathrm{M}+\mathrm{H}]^{+}), \\
\left(\frac{m}{z}\right)_{[\mathrm{M}+\mathrm{Na}]^{+}} &= M + 22.989221 \quad (\Delta = +21.98195\ \mathrm{Da\ vs.\ }[\mathrm{M}+\mathrm{H}]^{+}), \\
M &= \left(\frac{m}{z}\right)_{\mathrm{adduct}} - m_{\mathrm{cation}^{+}}.
\end{aligned}
$$

Spotting two strictly co-eluting peaks separated by exactly $21.9819\ \mathrm{Da}$ immediately locks in the $[\mathrm{M}+\mathrm{H}]^+$ / $[\mathrm{M}+\mathrm{Na}]^+$ pair and recovers neutral monoisotopic mass $M$ unambiguously, preventing catastrophic misassignment of a sodiated ion as a completely unrelated protonated formula!

### 2. Ultra-high-resolution Isotopic Fine Structure (IFS) at $M+2$

At nominal or moderate resolution ($R = 10000$), the $M+2$ peak blends all two-neutron-heavier isotopologues together. At ultra-high resolution ($R \ge 30000$–$100000$), nuclear mass-defect differences split $M+2$ into distinct **isotopic fine structure (IFS)** sub-peaks! Consider sulfur-34 ($^{34}\mathrm{S} - ^{32}\mathrm{S} = +1.995796\ \mathrm{Da}$, natural abundance $4.25\%$) versus two carbon-13 atoms ($2(^{13}\mathrm{C} - ^{12}\mathrm{C}) = +2.006710\ \mathrm{Da}$):

$$
\begin{aligned}
\Delta m_{\mathrm{IFS}}\!\left(^{13}\mathrm{C}_2 - {}^{34}\mathrm{S}\right) &= 2.006710 - 1.995796 = 0.010914\ \mathrm{Da} \approx 0.0109\ \mathrm{Da}, \\
R_{\mathrm{IFS}} &= \frac{m/z}{\Delta m_{\mathrm{IFS}}}.
\end{aligned}
$$

Resolving this $10.9\ \mathrm{mDa}$ doublet proves directly whether sulfur is present in an unknown molecular formula—cutting candidate chemical formulas by $80\%$–$95\%$ without MS2 fragmentation!

### 3. Halogenated $M+2 / M$ isotopic ratio signature

Chlorine possesses two high-abundance stable isotopes: $^{35}\mathrm{Cl}$ ($75.78\%$) and $^{37}\mathrm{Cl}$ ($24.22\%$, $\Delta m = +1.99705\ \mathrm{Da}$). For a monochlorinated compound (neglecting minor $^{13}\mathrm{C}_2$ and $^{18}\mathrm{O}$ contributions at $M+2$), the single-atom binomial ratio produces a unmistakable one-third-height $M+2$ peak:

$$
\begin{aligned}
\frac{I_{M+2}}{I_{M}}\bigg|_{1\ \mathrm{Cl}} &= \frac{p_{37}}{p_{35}} = \frac{0.2422}{0.7578} = 0.3196 \quad (31.96\%).
\end{aligned}
$$

(Similarly, a single bromine atom with $^{79}\mathrm{Br} = 50.69\%$ and $^{81}\mathrm{Br} = 49.31\%$ creates a near-$1:1$ $M+2/M$ doublet of $97.28\%$!)

### 4. Linear chromatographic Retention-Time Indexing (RI)

Raw retention times $t_R$ drift whenever column length, dead volume, or laboratory temperature shifts across instruments. Normalizing $t_R$ linearly against a homologous bracket of internal calibration standards (such as $n$-alkanes in GC-MS or alkyl-pyridinium / fatty-acid methyl-ester ladders in LC-MS) eluting immediately before ($t_n$, carbon index $n$) and after ($t_{n+1}$, carbon index $n+1$) the target defines a transferable **Retention Index ($\mathrm{RI}$)**:

$$
\begin{aligned}
\mathrm{RI} &= 100 \left(n + \frac{t_R - t_n}{t_{n+1} - t_n}\right).
\end{aligned}
$$

## Fully worked example

Analyze all five untargeted metabolomics annotation metrics on the synthetic feature-deconvolution benchmark `SynMetab-10`:

1. **Positive-mode sodiated adduct neutral-mass deconvolution (monosaccharide vs. disaccharide):**
   A polar sugar analyte produces an intense $[\mathrm{M}+\mathrm{Na}]^+$ peak at $m/z = 203.0526$ (using $m_{\mathrm{Na}^+} = 22.9892\ \mathrm{Da}$):

$$
\begin{aligned}
M &= 203.0526 - 22.9892 = 180.0634\ \mathrm{Da} \quad (\text{exact monoisotopic formula } \mathrm{C}_6\mathrm{H}_{12}\mathrm{O}_6).
\end{aligned}
$$

   In a second region of the chromatogram, a disaccharide $[\mathrm{M}+\mathrm{Na}]^+$ peak at $m/z = 365.1054$ deconvolves cleanly to $M = 365.1054 - 22.9892 = 342.1162\ \mathrm{Da}$ ($\mathrm{C}_{12}\mathrm{H}_{22}\mathrm{O}_{11}$). Note that hexose isomers (glucose, galactose, fructose) share identical $M = 180.0634\ \mathrm{Da}$ and require chromatographic retention indexing plus authentic standards (MSI Level 1) to distinguish!

2. **Isotopic fine-structure resolving power ($^{34}\mathrm{S}$ vs. $^{13}\mathrm{C}_2$):**
   At $m/z = 327.0$, separating the $^{34}\mathrm{S}$ fine-structure peak ($+1.9958\ \mathrm{Da}$) from $^{13}\mathrm{C}_2$ ($+2.0067\ \mathrm{Da}$, spacing $\Delta m = 0.0109\ \mathrm{Da}$) requires:

$$
\begin{aligned}
R_{\mathrm{IFS}} &= \frac{327.0}{0.0109} = 30000.
\end{aligned}
$$

   A modern Orbitrap at $R_{200} = 60000$ delivers $R(327) = 60000\sqrt{200/327} = 46930 > 30000$, resolving the sulfur doublet cleanly in a single MS1 scan.

3. **Linear retention-time index ($\mathrm{RI}$):**
   A synthetic metabolite elutes at $t_R = 11.40\ \mathrm{min}$ between reference bracket standards $n = 10$ ($t_{10} = 10.00\ \mathrm{min}$) and $n = 11$ ($t_{11} = 12.50\ \mathrm{min}$):

$$
\begin{aligned}
\mathrm{RI} &= 100 \left(10 + \frac{11.40 - 10.00}{12.50 - 10.00}\right) = 100 \left(10 + \frac{1.40}{2.50}\right) = 100(10.56) = 1056.0.
\end{aligned}
$$

4. **Monochlorinated $M+2 / M$ signature:**
   For a monochlorinated synthetic reference compound ($^{37}\mathrm{Cl} = 24.22\%$, $^{35}\mathrm{Cl} = 75.78\%$):

$$
\begin{aligned}
\frac{I_{M+2}}{I_{M}} &= 100 \times \frac{24.22}{75.78} = 31.96\%.
\end{aligned}
$$

5. **Untargeted feature-table degeneracy collapse:**
   Starting from $4800$ raw picked $(m/z,\ t_R)$ features, grouping adducts, isotopologues, dimers, and in-source fragments eliminates $75.0\%$ redundant degeneracy, leaving $4800 \times (1 - 0.750) = 1200$ unique putative compounds for statistical auditing and MSI-tiered reporting.

## Regimes, model breakdown and non-clinical scope

Untargeted metabolomics annotation hits four structural and statistical walls that learners must audit explicitly:
- **Combinatorial formula explosion above $500\ \mathrm{Da}$:** Even at $1\ \mathrm{ppm}$ mass accuracy, the number of mathematically valid $\mathrm{C}_c\mathrm{H}_h\mathrm{N}_n\mathrm{O}_o\mathrm{P}_p\mathrm{S}_s$ compositions grows exponentially above $500$–$700\ \mathrm{Da}$; applying the **Seven Golden Rules** (Lewis valence/nitrogen rule, $\mathrm{H/C}$ and heteroatom element ratios, isotopic envelope fit, and IFS) narrows candidates dramatically yet never guarantees a unique isomer.
- **Stereoisomer and positional-isomer MS2 blindness:** Enantiomers and many diastereomers or double-bond lipid positional isomers yield indistinguishable MS1 and CID/HCD MS2 spectra—requiring chiral LC, ion-mobility collision cross-section ($\mathrm{CCS}$), or ozone/UVPD dissociation plus MSI Level 1 standards.
- **Blank-contaminant and plasticizer false positives:** Mobile-phase phthalates, polyethylene glycol (PEG) oligomers, and syringe-filter leachables create intense reproducible features across runs; process extraction blanks must be filtered systematically before statistical comparison.
- **Overstating MSI Level 2/3 hits as confirmed biology:** Reporting exact-mass database hits (MSI Level 3/4) as confirmed endogenous biomarkers leads to widespread misannotation across complex mixtures.

All adduct tables, retention indices, and chlorine/sulfur signatures in `SynMetab-10` are strictly benign `synthetic-original` computational teaching models. This package is an unreviewed, formative-only, personal open-source learning resource developed with substantial AI assistance; it confers no academic credit, contains zero clinical metabolomics diagnostic, forensic toxicology, or wet-lab extraction protocols, and makes strictly zero clinical or regulated bioanalytical claims.
