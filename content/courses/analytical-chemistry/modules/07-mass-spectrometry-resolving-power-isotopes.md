# Mass Spectrometry: Resolving Power, Exact Mass Defect, Isotopic Binomials, and Ionization Matrix Suppression

**Course:** Analytical Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory validation, or laboratory operating claims.

## 1. Mass Resolving Power and Exact Mass Defect

Mass spectrometry separates gas-phase ions by their mass-to-charge ratio $m/z$. Under IUPAC definitions, **mass resolving power** $R$ quantifies the ability of a mass analyzer to distinguish two closely spaced peaks of nearly equal mass $m_1$ and $m_2 = m_1 + \Delta m$:

$$R = \frac{m}{\Delta m},$$

where $\Delta m$ is either the peak separation at a specified valley (e.g., $10\%$ valley for magnetic sectors) or the full width at half maximum ($\Delta m_{\text{FWHM}}$) of a single isolated peak in time-of-flight (TOF), Orbitrap, or FT-ICR analyzers.

Why can high-resolution mass spectrometry (HRMS) distinguish two molecules with the same nominal integer mass (isobars)? By convention, $^{12}\text{C}$ has exact atomic mass $12.000000\text{ Da}$. Because nuclear binding energy per nucleon varies across elements, other stable isotopes exhibit small **mass defects** ($\Delta m_{\text{defect}} = m_{\text{exact}} - m_{\text{nominal}}$):
- $^{1}\text{H} = 1.007825\text{ Da}$ ($+0.007825\text{ Da}$)
- $^{14}\text{N} = 14.003074\text{ Da}$ ($+0.003074\text{ Da}$)
- $^{16}\text{O} = 15.994915\text{ Da}$ ($-0.005085\text{ Da}$)
- $^{32}\text{S} = 31.972071\text{ Da}$ ($-0.027929\text{ Da}$)

Consider nominal mass $28\text{ Da}$: $\text{CO}^+$ ($12.000000 + 15.994915 = 27.994915\text{ Da}$) and $\text{N}_2^+$ ($2 \times 14.003074 = 28.006148\text{ Da}$) differ by $\Delta m = 0.011233\text{ Da}$, requiring $R = 28.00 / 0.011233 \approx 2493$ to separate. Similarly, **mass accuracy** is reported in parts per million:

$$\text{Mass Error (ppm)} = \frac{m_{\text{meas}} - m_{\text{calc}}}{m_{\text{calc}}} \times 10^6.$$

At $m/z = 500$, a $5\text{ ppm}$ tolerance window spans $\pm 0.0025\text{ Da}$, drastically constraining candidate elemental formulas, though isomer connectivity still requires tandem MS ($\text{MS/MS}$) fragmentation or chromatographic retention matching.

## 2. Isotopic Cluster Distributions via Binomial and Multinomial Expansion

Natural elements possess characteristic minor isotopes ($^{13}\text{C}$ at $p \approx 0.0107$, $^{37}\text{Cl}$ at $p \approx 0.2423$ vs. $^{35}\text{Cl}$ at $0.7577$, $^{81}\text{Br}$ at $p \approx 0.4931$ vs. $^{79}\text{Br}$ at $0.5069$). For $n$ equivalent atoms of a two-isotope element with heavy-isotope fraction $p$ and light fraction $q = 1 - p$, the probability of observing $k$ heavy isotopes in the molecular ion is given by the **binomial distribution**:

$$P(k) = \binom{n}{k} p^k (1 - p)^{n - k}.$$

For carbon alone ($n_C$ carbons, $p_{^{13}\text{C}} = 0.0107$), the ratio of the $M+1$ peak to the monoisotopic $M$ peak is approximately:

$$\frac{I(M+1)}{I(M)} \approx n_C \frac{p_{^{13}\text{C}}}{1 - p_{^{13}\text{C}}} \approx 0.0108\,n_C \quad (\text{plus small } ^{2}\text{H}, ^{15}\text{N}, ^{17}\text{O}\text{ contributions}).$$

Halogens produce unmistakable multi-peak envelopes: a molecule with $n_{\text{Cl}} = 2$ chlorine atoms yields $M : (M+2) : (M+4)$ relative intensities proportional to $q^2 : 2pq : p^2 = 0.5741 : 0.3672 : 0.0587 \approx 9 : 6 : 1$ (ignoring minor $^{13}\text{C}$ overlap), immediately identifying chlorine stoichiometry from the mass spectrum.

## 3. Electrospray Ionization (ESI) and MALDI Matrix Suppression

Soft ionization interfaces—**electrospray ionization (ESI)** for solution-phase ions and **matrix-assisted laser desorption/ionization (MALDI)** for solid-phase laser desorption—transfer intact polar or macromolecular ions into vacuum without extensive thermal fragmentation. However, ESI droplet fission has finite surface charge capacity $Q_{\text{Rayleigh}}$ and finite droplet surface sites. When high concentrations of co-eluting salts, surfactants, or competing basic analytes enter the electrospray droplet simultaneously, they compete for surface excess charge, causing **ESI ion suppression** (multiplicative loss of analyte response factor).

Quantifying ESI matrix effects compares post-extraction spiked matrix peak area $A_{\text{post}}$ against neat solvent standard area $A_{\text{neat}}$ at identical nominal concentration:

$$\text{Matrix Factor (MF)} = \frac{A_{\text{post}}}{A_{\text{neat}}}, \qquad \text{Matrix Effect (\%)} = 100 \times (\text{MF} - 1).$$

An $\text{MF} = 0.65$ indicates $35\%$ ion suppression. Stable-isotope-labeled internal standards (e.g., $^{13}\text{C}_6$ or $\text{D}_5$ analogs) co-elute identically with the analyte inside the same droplets, compensating multiplicative suppression, whereas structurally shifted internal standards may experience different suppression factors.

## 4. Worked Example: Resolving Power, Mass Accuracy, and Chlorine Binomial Envelope

1. **Separating an isobaric doublet:** Consider synthetic nominal-$300$ ions `Ion-A` ($\text{C}_{17}\text{H}_{20}\text{N}_2\text{O}_3^+$, exact mass $300.14684\text{ Da}$) and `Ion-B` ($\text{C}_{16}\text{H}_{16}\text{N}_2\text{O}_2\text{S}^+$, exact mass $300.09270\text{ Da}$), differing by $\Delta m = 0.05414\text{ Da}$. Required resolving power is:
   $$R = \frac{300.12}{0.05414} = 5543.$$
   If a synthetic TOF analyzer measures `Ion-A` at $m_{\text{meas}} = 300.14834\text{ Da}$, the mass error is $\frac{300.14834 - 300.14684}{300.14684} \times 10^6 = +5.00\text{ ppm}$.
2. **Chlorine-3 binomial cluster:** For a synthetic trichloro molecule ($n_{\text{Cl}} = 3$, $p = 0.2423$, $q = 0.7577$, neglecting $^{13}\text{C}$):
   - $P(0) = q^3 = 0.7577^3 = 0.4350$ ($M$)
   - $P(1) = 3 p q^2 = 3(0.2423)(0.7577)^2 = 0.4173$ ($M+2$)
   - $P(2) = 3 p^2 q = 3(0.2423)^2(0.7577) = 0.1335$ ($M+4$)
   - $P(3) = p^3 = 0.2423^3 = 0.0142$ ($M+6$)
   Normalized to $M = 100$, the cluster signature is $100 : 95.9 : 30.7 : 3.3$.
3. **ESI matrix factor:** If a neat standard yields $A_{\text{neat}} = 8.00 \times 10^5$ counts and a post-extraction matrix spike yields $A_{\text{post}} = 5.20 \times 10^5$ counts, then $\text{MF} = 0.650$ ($-35.0\%$ ion suppression).

## 5. Model Boundaries and Non-Operational Scope

Binomial isotope models assume natural terrestrial abundances without isotopic enrichment; real TOF/Orbitrap resolving power varies with $m/z$ differently ($R$ roughly constant in TOF vs. $R \propto (m/z)^{-1/2}$ in Orbitrap and $(m/z)^{-1}$ in FT-ICR). No MS voltage tuning recipes or clinical biomarker interpretations are supplied.
