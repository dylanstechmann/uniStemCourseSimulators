# Mass-to-Charge Physics, Monoisotopic vs. Average Mass, Mass Defect & ppm Mass Accuracy

## Learning aims

Modern bioanalytical mass spectrometry measures neither neutral molecular weight directly nor chemical structure in a single step; instead, every mass analyzer separates gas-phase ions according to their mass-to-charge ratio $m/z$ through electromagnetic or kinematic trajectories. Interpreting high-resolution spectra of peptides, metabolites, lipids, and intact proteins therefore requires quantitative mastery of protonated multiply charged ion envelopes, the electron-mass correction that separates neutral masses from true ionic masses, the divergence between monoisotopic and chemical average masses across macromolecular mass regimes, nuclear binding-energy mass defects, Kendrick mass scaling, binomial $^{13}\mathrm{C}$ isotopic fine patterns, relative parts-per-million ($\mathrm{ppm}$) mass accuracy, and the resolving power $R = m/\Delta m$ required to separate nominally isobaric species. In this opening module we establish the exact mass-scale conventions used throughout the course on the abstract synthetic high-resolution model `SynMS-1`, bridging foundational analytical chemistry to Year-4 proteomics and metabolomics instrumentation.

## Ion mass-to-charge conventions, electron mass, and monoisotopic vs. average regimes

By IUPAC definition, the unified atomic mass unit ($\mathrm{u}$, commonly written $\mathrm{Da}$ in bioanalytical chemistry) equals exactly one-twelfth the mass of an unbound neutral $^{12}\mathrm{C}$ atom in its ground state ($1\ \mathrm{u} = 1.66053907 \times 10^{-27}\ \mathrm{kg}$). Although $^{12}\mathrm{C}$ has exact mass $12.000000\ \mathrm{Da}$ by definition, all other nuclides deviate from integer values because nuclear binding energy per nucleon varies across the periodic table ($E = \Delta m c^2$). In light bioorganic elements, hydrogen ($^{1}\mathrm{H} = 1.007825\ \mathrm{Da}$) and nitrogen ($^{14}\mathrm{N} = 14.003074\ \mathrm{Da}$) exhibit positive mass defects relative to their integer nucleon numbers, whereas oxygen ($^{16}\mathrm{O} = 15.994915\ \mathrm{Da}$), phosphorus ($^{31}\mathrm{P} = 30.973762\ \mathrm{Da}$), and sulfur ($^{32}\mathrm{S} = 31.972071\ \mathrm{Da}$) exhibit negative mass defects. These exact fractional excesses give every elemental composition a diagnostic signature that high-resolution mass analyzers exploit to filter candidate molecular formulas.

Equally critical at modern Orbitrap and FT-ICR accuracy ($\le 1$–$5\ \mathrm{ppm}$) is distinguishing a neutral hydrogen atom ($^{1}\mathrm{H} = 1.007825\ \mathrm{Da}$) from a bare proton ($\mathrm{H}^+ = 1.007276\ \mathrm{Da}$). Forming a positively charged ion removes $z$ electrons, each with rest mass $m_e = 0.00054858\ \mathrm{Da} \approx 0.000549\ \mathrm{Da}$. Neglecting the electron mass when calculating a singly charged $[\mathrm{M}+\mathrm{H}]^+$ ion at $m/z = 500$ introduces a systematic error of $+0.000549 / 500 = +1.10\ \mathrm{ppm}$—already comparable to the entire calibration tolerance of a high-resolution Orbitrap instrument, and magnified further in radical cations $[\mathrm{M}]^{+\bullet}$ or doubly charged ions if neutral atomic masses are mistakenly substituted for ionic masses.

As analyte size grows from small metabolites ($100$–$800\ \mathrm{Da}$) through tryptic peptides ($800$–$3500\ \mathrm{Da}$) to intact proteins ($15$–$150\ \mathrm{kDa}$), the natural $^{13}\mathrm{C}$ abundance ($p_{13} \approx 1.07\%$) reshapes the isotopic envelope qualitatively. The **monoisotopic mass** sums the exact mass of the most abundant stable isotope of each element ($^{12}\mathrm{C}, ^{1}\mathrm{H}, ^{14}\mathrm{N}, ^{16}\mathrm{O}, ^{32}\mathrm{S}$), producing the sharp $M_0$ peak that dominates small-molecule and peptide spectra when the analyzer resolves individual $1.003355\ \mathrm{Da}/z$ isotopologues. Conversely, the **average mass** weights every element by its terrestrial isotopic distribution ($\mathrm{C} = 12.011$, $\mathrm{H} = 1.008$, $\mathrm{N} = 14.007$, $\mathrm{O} = 15.999\ \mathrm{Da}$). Once a macromolecule contains roughly $n_C > 92$ carbons (around $1500$–$2000\ \mathrm{Da}$ for typical polypeptides), the probability of incorporating at least one $^{13}\mathrm{C}$ atom exceeds the probability of carrying zero $^{13}\mathrm{C}$ atoms, so the $M+1$ peak overtakes the monoisotopic $M_0$ peak. By $30\ \mathrm{kDa}$, the monoisotopic peak becomes vanishingly tiny (below $10^{-6}$ relative abundance) and analysts must determine either the unresolved centroid average mass or fit a full averagine binomial-multinomial model to recover monoisotopic mass indirectly.

## Derivation: Multiply charged $m/z$, $^{13}\mathrm{C}$ envelopes, mass defect, ppm accuracy, and isobar resolving power

### 1. Multiply charged protonated ion $m/z$ and charge-state spacing

For a neutral biomolecule of exact monoisotopic mass $M$ acquiring $z$ protons in positive-mode electrospray ionization to form $[\mathrm{M}+z\mathrm{H}]^{z+}$, the exact ionic mass-to-charge ratio incorporates the proton mass $m_{\mathrm{H}^+} = m_{\mathrm{H}} - m_e = 1.007276\ \mathrm{Da}$:

$$
\begin{aligned}
\left(\frac{m}{z}\right)_{z} &= \frac{M + z\,m_{\mathrm{H}^+}}{z} = \frac{M}{z} + 1.007276\ \mathrm{Da}.
\end{aligned}
$$

Two practical identities follow immediately. First, within a single charge state $z$, adjacent $^{13}\mathrm{C}$ isotopologue peaks are separated by $\Delta(m/z)_{\mathrm{iso}} = 1.003355 / z$, allowing direct read-off of charge state $z = 1 / \Delta(m/z)_{\mathrm{iso}}$ whenever the analyzer resolves the isotopic cluster (for example, $0.5017\ \mathrm{Th}$ spacing identifies $z = 2$, and $0.2508\ \mathrm{Th}$ identifies $z = 4$). Second, for two adjacent charge states $z$ and $z+1$ of an intact protein measured at $(m/z)_1$ and $(m/z)_2 < (m/z)_1$, eliminating $M$ yields the classic deconvolution formula $z = [(m/z)_2 - m_{\mathrm{H}^+}] / [(m/z)_1 - (m/z)_2]$.

### 2. Relative mass accuracy in ppm and IUPAC / Kendrick mass defects

Because electromagnetic mass analyzers exhibit fractional calibration uncertainty proportional to mass (or $m/z$), mass measurement accuracy is reported dimensionlessly in parts per million ($\mathrm{ppm}$):

$$
\begin{aligned}
\Delta m_{\mathrm{ppm}} &= 10^{6} \times \frac{m_{\mathrm{obs}} - m_{\mathrm{theo}}}{m_{\mathrm{theo}}}.
\end{aligned}
$$

Here a signed error distinguishes systematic calibration bias (such as flight-tube thermal expansion or Orbitrap space-charge frequency pulling) from random centroid noise. Meanwhile, the **IUPAC mass defect** is the difference between exact monoisotopic mass and integer nominal mass ($m_{\mathrm{nom}}$, the nucleon count sum), while **Kendrick mass scaling** renormalizes the mass axis so a repeating homologous unit such as $\mathrm{CH}_2$ ($14.01565\ \mathrm{Da}$) maps onto an exact integer $14.00000$:

$$
\begin{aligned}
\Delta m_{\mathrm{defect}} &= m_{\mathrm{exact}} - m_{\mathrm{nom}}, \\
\mathrm{KM} &= m_{\mathrm{IUPAC}} \times \frac{14.00000}{14.01565}, \\
\mathrm{KMD} &= \mathrm{round}(\mathrm{KM}) - \mathrm{KM}.
\end{aligned}
$$

All members of a homologous lipid or alkyl series differing only by integer $\mathrm{CH}_2$ extensions share an identical $\mathrm{KMD}$, collapsing complex petroleomics and lipidomics spectra into horizontal series lines.

### 3. Binomial $^{13}\mathrm{C}$ isotopic $M+1 / M$ intensity ratio

Modeling carbon isotope incorporation across $n_C$ equivalent carbon sites as $n_C$ independent Bernoulli trials with natural $^{13}\mathrm{C}$ probability $p_{13} = 0.0107$ (and $1 - p_{13} = 0.9893$), the probabilities of observing zero ($M$) or one ($M+1$) $^{13}\mathrm{C}$ atom are $P_0 = (1 - p_{13})^{n_C}$ and $P_1 = n_C\,p_{13}\,(1 - p_{13})^{n_C - 1}$. Taking their exact ratio cancels the exponential prefactor cleanly:

$$
\begin{aligned}
\frac{I_{M+1}}{I_{M}} &= \frac{P_1}{P_0} = n_C\,\frac{p_{13}}{1 - p_{13}} \approx 0.010816\,n_C.
\end{aligned}
$$

Consequently, measuring $I_{M+1}/I_M$ on an isolated monoisotopic peak immediately constrains the carbon count $n_C$ of an unknown metabolite before fragmenting a single bond, provided $^{15}\mathrm{N}$, $^{2}\mathrm{H}$, and $^{17}\mathrm{O}$ minor contributions are accounted for at high accuracy. The crossover where $I_{M+1} > I_M$ occurs when $n_C > (1 - p_{13})/p_{13} \approx 92.5$ carbons.

### 4. Isobar resolving power $R = m / \Delta m$

Two ions with the same nominal nucleon number but different elemental formulas—such as carbon monoxide $\mathrm{CO}^+$ ($27.9949\ \mathrm{Da}$) and molecular nitrogen $\mathrm{N}_2^+$ ($28.0061\ \mathrm{Da}$)—are **isobars**. Separating them requires an analyzer whose resolving power $R$ satisfies:

$$
\begin{aligned}
R &= \frac{m}{\Delta m} = \frac{m_{\mathrm{ref}}}{|m_2 - m_1|},
\end{aligned}
$$

where $\Delta m$ is operationally defined either by the $10\%$ valley criterion (magnetic sectors) or full width at half maximum ($\mathrm{FWHM}$, standard on TOF, Orbitrap, and FT-ICR platforms). Notice that a fixed mass difference $\Delta m = 0.010\ \mathrm{Da}$ requires $R = 2800$ at $m/z = 28$ yet demands $R = 100000$ at $m/z = 1000$—explaining why high-mass proteomics and lipidomics place far stricter resolving-power demands on instrumentation than low-mass gas analysis.

## Fully worked example

Consider the abstract synthetic high-resolution analytical benchmark `SynMS-1` calibrated with proton mass $m_{\mathrm{H}^+} = 1.007276\ \mathrm{Da}$ and carbon-13 probability $p_{13} = 0.0107$:

1. **Multiply charged peptide envelope ($z = 2$ and $z = 4$):**
   A neutral synthetic peptide with exact monoisotopic mass $M = 1600.8000\ \mathrm{Da}$ ionizes in positive-mode ESI into doubly charged $[\mathrm{M}+2\mathrm{H}]^{2+}$ and quadruply charged $[\mathrm{M}+4\mathrm{H}]^{4+}$ states:

$$
\begin{aligned}
\left(\frac{m}{z}\right)_{z=2} &= \frac{1600.8000 + 2(1.007276)}{2} = 800.4000 + 1.007276 = 801.4073, \\
\left(\frac{m}{z}\right)_{z=4} &= \frac{1600.8000 + 4(1.007276)}{4} = 400.2000 + 1.007276 = 401.2073.
\end{aligned}
$$

   In the $z = 2$ cluster, $^{13}\mathrm{C}$ isotopologues appear spaced by $0.5017\ \mathrm{Th}$; in the $z = 4$ cluster, spacing tightens to $0.2508\ \mathrm{Th}$.

2. **Relative mass accuracy in ppm:**
   When `SynMS-1` measures a calibration lock ion of theoretical $m_{\mathrm{theo}} = 500.2500$ at observed centroid $m_{\mathrm{obs}} = 500.2515$:

$$
\begin{aligned}
\Delta m_{\mathrm{ppm}} &= 10^{6} \times \frac{500.2515 - 500.2500}{500.2500} = 10^{6} \times \frac{0.0015}{500.2500} = +2.9985\ \mathrm{ppm}.
\end{aligned}
$$

   This $+3.00\ \mathrm{ppm}$ accuracy falls well within a $5.0\ \mathrm{ppm}$ Orbitrap screening tolerance yet still exceeds the $1.10\ \mathrm{ppm}$ bias that would arise from omitting electron rest mass.

3. **Binomial $^{13}\mathrm{C}$ $M+1 / M$ ratio for $n_C = 50$:**
   For a synthetic biomolecular fragment containing $n_C = 50$ carbons ($p_{13} = 0.0107$, $1 - p_{13} = 0.9893$):

$$
\begin{aligned}
\frac{I_{M+1}}{I_{M}} &= 50 \times \frac{0.0107}{0.9893} = 0.540786 \quad (54.08\%).
\end{aligned}
$$

   The $M+1$ peak reaches $54.08\%$ of the monoisotopic base peak; doubling carbon count to $n_C = 100$ pushes $I_{M+1}/I_M$ to $108.16\%$, where $M+1$ exceeds $M_0$.

4. **Isobar resolving power ($\mathrm{CO}^+$ vs. $\mathrm{N}_2^+$):**
   Separating $\mathrm{CO}^+$ ($27.9949\ \mathrm{Da}$) from $\mathrm{N}_2^+$ ($28.0061\ \mathrm{Da}$) across spacing $\Delta m = 0.0112\ \mathrm{Da}$ at midpoint $m_{\mathrm{ref}} = 28.0005\ \mathrm{Da}$ requires:

$$
\begin{aligned}
R &= \frac{28.0005}{0.0112} = 2500.04 \approx 2500.
\end{aligned}
$$

   A unit-resolution quadrupole ($R \approx 100$ at $m/z = 28$) blends both species into a single nominal peak at $m/z = 28$, whereas a reflectron TOF or Orbitrap separates them cleanly.

5. **Exact IUPAC mass defect of $\mathrm{C}_{20}\mathrm{H}_{34}\mathrm{O}_2$:**
   Summing exact monoisotopic masses $20(12.000000) + 34(1.007825) + 2(15.994915) = 240.000000 + 34.266050 + 31.989830 = 306.25588\ \mathrm{Da}$ against nominal mass $306$ gives a hydrogen-rich positive mass defect $\Delta m_{\mathrm{defect}} = +0.25588\ \mathrm{Da}$ ($+255.88\ \mathrm{mDa}$), cleanly distinguishing lipid-like compositions from oxygen- or halogen-rich interferents at the same nominal integer mass.

## Regimes, model breakdown and non-clinical scope

The clean closed-form expressions above hold across standard monoisotopic bioanalytical regimes, yet break down in four physically instructive cases:
- **Multi-element isotopic fine structure at ultra-high resolution:** The simple carbon-only binomial ratio $n_C\,p_{13}/(1 - p_{13})$ treats $^{13}\mathrm{C}$, $^{15}\mathrm{N}$, $^{2}\mathrm{H}$, and $^{17}\mathrm{O}$ as coalesced into one $M+1$ peak; at resolving powers $R > 250000$ (FT-ICR and high-field Orbitrap), $^{15}\mathrm{N}$ ($+0.9970\ \mathrm{Da}$) splits away from $^{13}\mathrm{C}$ ($+1.0034\ \mathrm{Da}$), requiring multinomial convolution.
- **Terrestrial isotopic fractionation:** Natural carbon-13 abundance varies slightly ($1.06\%$–$1.11\%$) between $\mathrm{C}_3$ and $\mathrm{C}_4$ plant-derived biomolecules and petroleum feedstocks, limiting pure-carbon counting accuracy to roughly $\pm 1$–$2$ carbons without calibrated standards.
- **High-mass protein envelopes ($M > 15\ \mathrm{kDa}$):** Above $15$–$20\ \mathrm{kDa}$, the monoisotopic $M_0$ peak sinks beneath detector noise; misidentifying the most intense isotopologue as $M_0$ produces multi-Dalton systematic errors ($+100$–$1000\ \mathrm{ppm}$) unless averagine envelope fitting is applied.
- **Peak-centroid coalescence under unresolved interferences:** If a co-eluting isobar sits within one FWHM of the target peak, the measured centroid pulls toward the weighted mean of both ions, corrupting $\Delta m_{\mathrm{ppm}}$ even when the instrument mass axis itself is perfectly calibrated.

All parameters and spectra in `SynMS-1` are strictly benign `synthetic-original` computational teaching models. This course package is an unreviewed, formative-only, personal open-source learning resource developed with substantial AI assistance; it confers no academic credit, provides zero actionable wet-lab or clinical procedures, and makes strictly zero clinical diagnostic, CLIA/CAP/IVD, forensic toxicology, or regulated bioanalytical validation claims.
