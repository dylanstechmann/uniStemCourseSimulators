# Coupled Spectroscopic Elucidation: DBE, IR, Mass Spectrometry & 1D/2D NMR Trees

**Module:** 5 (`organic-chemistry-2-5`) | **Scope:** Theoretical & synthetic spectroscopic signal deconvolution (`organic-chemistry-2`, v0.1.0). Link-only comparators: [MIT OCW 5.13](https://ocw.mit.edu/courses/5-13-organic-chemistry-ii-fall-2006/pages/syllabus/), [OpenStax 12](https://openstax.org/books/organic-chemistry/pages/12-why-this-chapter), and [OpenStax 13.1](https://openstax.org/books/organic-chemistry/pages/13-1-nuclear-magnetic-resonance-spectroscopy).

## 1. Formula Constraints & Degree of Unsaturation (DBE)

Rigorous structural elucidation integrates orthogonal spectroscopic channels rather than relying on any single peak in isolation. Given an exact molecular formula $\text{C}_c\text{H}_h\text{N}_n\text{O}_o\text{X}_x$ (where $X \in \{\text{F, Cl, Br, I}\}$), the **Double Bond Equivalents (DBE)**—or Index of Hydrogen Deficiency—equals the sum of $\pi$-bonds plus rings:

$$\text{DBE} = c + 1 - \frac{h}{2} - \frac{x}{2} + \frac{n}{2}.$$

Divalent chalcogens ($\text{O}, \text{S}$) do not alter valence saturation and are omitted from the formula count, whereas each monovalent halogen ($\text{X}$) substitutes for one hydrogen and each trivalent nitrogen ($\text{N}$) adds one valence site. A benzene ring contributes $\text{DBE} = 4$ ($1\text{ ring} + 3\ \pi$-bonds), a carbonyl $\text{C=O}$ contributes $1$, and a nitrile $-\text{C}\equiv\text{N}$ or alkyne contributes $2$.

## 2. Mass Spectrometry: $M+1$ Carbon Counting & $M+2$ Halogen Signatures

High-resolution or unit-mass electron-ionization mass spectrometry constrains both molecular weight and elemental composition:

- **Nitrogen Rule:** Neutral molecules with an **even** nominal molecular ion $M^{+\bullet}$ contain an even number of nitrogen atoms ($0, 2, 4, \dots$); odd nominal $M^{+\bullet}$ indicates an odd number of nitrogens ($1, 3, \dots$).
- **$M+1$ Isotopic Envelope:** Natural carbon contains $1.07\%$ $^{13}\text{C}$ (commonly approximated as $1.10\%$ per carbon in unit-resolution screening). For a hydrocarbon/oxygenate with $n_C$ carbons, the relative intensity of the $[M+1]^{+\bullet}$ peak is:
  $$\frac{I(M+1)}{I(M)} \approx 0.0110 \, n_C \quad \Longrightarrow \quad n_C \approx \frac{100 \cdot [I(M+1)/I(M)]}{1.10}.$$
- **$M+2$ Halogen Signatures:** Chlorine ($^{35}\text{Cl} : {}^{37}\text{Cl} \approx 75.8\% : 24.2\%$, roughly $3 : 1$) and bromine ($^{79}\text{Br} : {}^{81}\text{Br} \approx 50.7\% : 49.3\%$, roughly $1 : 1$) produce unmistakable $[M+2]$ peaks:
  - One $\text{Cl}$: $M : M+2 \approx 3 : 1$ ($M+2 \approx 32\%$ of $M$).
  - One $\text{Br}$: $M : M+2 \approx 1 : 1$ ($M+2 \approx 97.3\%$ of $M$).
  - Multiple halogens follow the binomial expansion $(p_0 + p_2)^k$: for $\text{Cl}_2$, $M : M+2 : M+4 \approx 9 : 6 : 1$; for $\text{Br}_2$, $1 : 2 : 1$; for $\text{ClBr}$, $3 : 4 : 1$.

## 3. Infrared Hooke's-Law Vibrational Scaling

Infrared stretching wavenumbers $\tilde{\nu}$ (in $\text{cm}^{-1}$) follow the diatomic harmonic oscillator approximation:

$$\tilde{\nu} = \frac{1}{2\pi c}\sqrt{\frac{k}{\mu}}, \qquad \mu = \frac{m_1 m_2}{m_1 + m_2},$$

where $k$ is the bond force constant and $\mu$ is the reduced mass. Increasing bond order ($k_{\text{C}\equiv\text{C}} > k_{\text{C=C}} > k_{\text{C–C}}$) raises $\tilde{\nu}$, while conjugation lowers $k$ by delocalizing $\pi$-electron density (e.g., saturated ketone $\sim 1715\text{ cm}^{-1}$ vs. $\alpha,\beta$-unsaturated ketone $\sim 1680\text{ cm}^{-1}$; strained cyclobutanone $\sim 1780\text{ cm}^{-1}$ due to $s$-character stiffening of the exocyclic $\text{C=O}$). Isotopic substitution leaves $k$ nearly unchanged (Born–Oppenheimer approximation), yielding an exact reduced-mass frequency ratio:

$$\frac{\tilde{\nu}_{\text{iso}}}{\tilde{\nu}_0} = \sqrt{\frac{\mu_0}{\mu_{\text{iso}}}}.$$

For example, replacing $^{1}\text{H}$ ($1.007825\text{ u}$) with $^{2}\text{D}$ ($2.014102\text{ u}$) in a $\text{C–H}$ bond ($m_C = 12.000\text{ u}$) increases $\mu$ from $0.92974\text{ u}$ to $1.72462\text{ u}$, shifting a $3000\text{ cm}^{-1}$ $\text{C–H}$ stretch down to $3000\sqrt{0.92974/1.72462} = 2203\text{ cm}^{-1}$.

## 4. $^{1}\text{H}/^{13}\text{C}$ NMR Chemical Shifts, Coupling Trees & 2D Correlations

In first-order $^{1}\text{H}$ NMR ($\Delta\nu / J \gg 1$), chemical shift $\delta$ (ppm) tracks local diamagnetic deshielding, integrated peak area equals relative proton count, and scalar spin–spin splitting with $n$ equivalent neighbors produces $(n+1)$ lines with Pascal intensities. When a proton couples to two chemically inequivalent sets ($n_A$ with $J_A$, $n_B$ with $J_B$, $J_A \neq J_B$), the multiplet splits into $(n_A + 1)(n_B + 1)$ lines (e.g., a doublet of triplets for $n_A = 1, n_B = 2$).

Vicinal three-bond coupling $^{3}J_{HH}$ depends strongly on the dihedral angle $\phi$ via the **Karplus equation**:

$$^{3}J(\phi) = A\cos^2\phi + B\cos\phi + C,$$

typically yielding large couplings ($8\text{–}13\text{ Hz}$) for *anti*-periplanar protons ($\phi = 180^\circ$) and *syn*-periplanar protons ($\phi = 0^\circ$), and small couplings ($1\text{–}4\text{ Hz}$) near orthogonal $\phi = 90^\circ$—allowing direct axial/equatorial assignment in rigid chair cyclohexanes. Finally, **HSQC** maps direct one-bond $^{1}\text{J}_{\text{CH}}$ attachments (identifying quaternary carbons by absence of cross-peaks), **COSY** traces $^{2}J/^{3}J$ proton spin networks, and **HMBC** bridges across quaternary carbons and heteroatoms via $^{2}J_{\text{CH}}/^{3}J_{\text{CH}}$ correlations.

## 5. Worked Numerical Example

Consider unknown synthetic molecule **SynthSpec-5** with MS parent $M^{+\bullet} = 215/217$ (odd $M$, $M : M+2 = 1.00 : 0.973$), $[M+1]/M = 9.90\%$, and formula $\text{C}_9\text{H}_{10}\text{BrNO}$:

1. **DBE:** $\text{DBE} = 9 + 1 - 10/2 - 1/2 + 1/2 = 5.0$ (consistent with a benzene ring $\text{DBE} = 4$ plus one carbonyl $\text{DBE} = 1$).
2. **MS Isotopes:** Odd $M$ aligns with $1$ nitrogen; $9.90\% / 1.10\% = 9$ carbons; $1:1$ $M : M+2$ confirms $1$ bromine.
3. **IR Isotopic Shift:** If an amide $\text{N–H}$ stretch at $3320\text{ cm}^{-1}$ undergoes $\text{N–D}$ deuteration ($m_N = 14.0031\text{ u}$), then $\mu_{\text{NH}} = \frac{14.0031 \times 1.007825}{15.010925} = 0.94015\text{ u}$, $\mu_{\text{ND}} = \frac{14.0031 \times 2.014102}{16.017202} = 1.76084\text{ u}$, and $\tilde{\nu}_{\text{ND}} = 3320\sqrt{0.94015 / 1.76084} = 2426\text{ cm}^{-1}$.
4. **Karplus Coupling:** Using representative synthetic Karplus constants $A = 9.5\text{ Hz}$, $B = -1.2\text{ Hz}$, $C = 1.4\text{ Hz}$, an *anti*-diaxial proton pair ($\phi = 180^\circ$) gives $^{3}J = 9.5(1) - 1.2(-1) + 1.4 = 12.1\text{ Hz}$, whereas an axial–equatorial pair ($\phi = 60^\circ$) gives $9.5(0.25) - 1.2(0.5) + 1.4 = 3.175\text{ Hz}$.

## 6. Assumptions and Scope Boundaries

DBE is an integer for closed-shell neutral formulas; radical ions can yield half-integer values. First-order multiplet trees fail when $\Delta\nu / J < 6$ (roofing/second-order AB patterns). All spectral values are synthetic teaching models without spectrometer tuning or sample-preparation procedures.
