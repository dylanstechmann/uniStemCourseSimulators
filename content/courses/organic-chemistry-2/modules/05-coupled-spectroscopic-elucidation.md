# Coupled Spectroscopic Elucidation: DBE, IR, Mass Spectrometry & 1D/2D NMR Trees

**Module:** 5 (`organic-chemistry-2-5`) | **Scope:** Theoretical & synthetic spectroscopic signal deconvolution (`organic-chemistry-2`, v0.2.0). Link-only comparators: [MIT OCW 5.13](https://ocw.mit.edu/courses/5-13-organic-chemistry-ii-fall-2006/pages/syllabus/), [OpenStax 12](https://openstax.org/books/organic-chemistry/pages/12-why-this-chapter), and [OpenStax 13.1](https://openstax.org/books/organic-chemistry/pages/13-1-nuclear-magnetic-resonance-spectroscopy).

## 1. Formula Constraints & Degree of Unsaturation (DBE)

Rigorous structural elucidation integrates orthogonal spectroscopic channels rather than relying on any single peak in isolation. Given an exact molecular formula $\text{C}_c\text{H}_h\text{N}_n\text{O}_o\text{X}_x$ (where $X \in \{\text{F, Cl, Br, I}\}$), the **Double Bond Equivalents (DBE)**—or Index of Hydrogen Deficiency—equals the sum of $\pi$-bonds plus rings:

$$\text{DBE} = c + 1 - \frac{h}{2} - \frac{x}{2} + \frac{n}{2}.$$

Divalent chalcogens ($\text{O}, \text{S}$) do not alter valence saturation and are omitted from the formula count, whereas each monovalent halogen ($\text{X}$) substitutes for one hydrogen and each trivalent nitrogen ($\text{N}$) adds one valence site. A benzene ring contributes $\text{DBE} = 4$ ($1\text{ ring} + 3\ \pi$-bonds), a carbonyl $\text{C=O}$ contributes $1$, and a nitrile $-\text{C}\equiv\text{N}$ or alkyne contributes $2$.

## 2. First-Principles Derivation: Graph-Theoretic DBE, Vibrational ZPE–KIE Coupling & AB Spin Systems

### 2.1 Euler Graph-Theoretic Proof of the DBE Formula

Represent a connected, closed-shell neutral organic molecule as a multigraph whose vertices $V$ are atoms and whose edges $E = E_{\sigma} + E_{\pi}$ count every single $\sigma$-bond and every extra $\pi$-bond (so a double bond contributes $2$ edges and a triple bond contributes $3$). Because the sum of atomic valences equals twice the total edge count (the handshaking lemma):

$$2\left(E_{\sigma} + E_{\pi}\right) = 4c + 3n + 2o + h + x, \qquad V = c + n + o + h + x.$$

For a connected molecular skeleton, the number of independent rings (cycle rank, or Euler's circuit number) equals $R = E_{\sigma} - V + 1$. Adding the number of $\pi$-bonds $E_{\pi}$ to both sides yields $\text{DBE} \equiv R + E_{\pi} = (E_{\sigma} + E_{\pi}) - V + 1$. Substituting $E_{\sigma} + E_{\pi}$ and $V$ directly eliminates $o$ identically:

$$\text{DBE} = \frac{4c + 3n + 2o + h + x}{2} - (c + n + o + h + x) + 1 = c + 1 - \frac{h}{2} - \frac{x}{2} + \frac{n}{2}.$$

Notice why divalent atoms ($\text{O}, \text{S}$) vanish identically ($2o/2 - o = 0$), why a neutral radical or odd-electron ion (one unbonded valence electron) shifts $2E$ by $-1$ to give a half-integer DBE, and why the **MS nitrogen rule** follows immediately: since $\text{DBE}$ is an integer for closed-shell neutrals, $h + x - n$ must be even, and because nominal atomic masses of $^{12}\text{C}, {}^{16}\text{O}$ are even while $^{1}\text{H}, {}^{19}\text{F}, {}^{35}\text{Cl}, {}^{79}\text{Br}, {}^{127}\text{I}$ are odd and $^{14}\text{N}$ is even, nominal molecular weight parity matches $h + x \equiv n \pmod{2}$.

### 2.2 Harmonic Oscillator Stretching, Zero-Point Energy & Semi-Classical Primary KIE

Treating a localized stretching bond between atoms of masses $m_1$ and $m_2$ as a quantum harmonic oscillator with force constant $k$ and reduced mass $\mu = m_1 m_2 / (m_1 + m_2)$ gives quantized vibrational levels $E_v = (v + 1/2)h\nu$, where the spectroscopic wavenumber $\tilde{\nu} = \nu / c$ (in $\text{cm}^{-1}$) is:

$$\tilde{\nu} = \frac{1}{2\pi c}\sqrt{\frac{k}{\mu}}, \qquad \frac{\tilde{\nu}_{\text{iso}}}{\tilde{\nu}_0} = \sqrt{\frac{\mu_0}{\mu_{\text{iso}}}}.$$

Under the **Born–Oppenheimer approximation**, isotopic substitution (e.g., $\text{H} \to \text{D}$) alters nuclear mass $\mu$ without changing the electronic potential surface or force constant $k$. Consequently, the ground-state **zero-point energy** ($\text{ZPE} = \frac{1}{2} N_A h c \tilde{\nu}$) drops upon deuteration by:

$$\Delta\text{ZPE} = \text{ZPE}_{\text{H}} - \text{ZPE}_{\text{D}} = \frac{1}{2} N_A h c \left(\tilde{\nu}_{\text{H}} - \tilde{\nu}_{\text{D}}\right),$$

where $N_A h c = 1.19627 \times 10^{-2}\text{ kJ}\cdot\text{cm/mol}$ converts $\text{cm}^{-1}$ directly into molar energy ($\text{kJ/mol}$). If the $\text{C–H}$ (or $\text{C–D}$) stretching mode converts completely into the unbound reaction coordinate in the rate-determining transition state (vanishing stretching ZPE at the saddle point), the activation barrier for $\text{C–D}$ cleavage exceeds that for $\text{C–H}$ cleavage by $\Delta\Delta G^\ddagger \approx \Delta\text{ZPE}$, generating the classic semi-classical maximum **primary kinetic isotope effect (KIE)**:

$$\left(\frac{k_{\text{H}}}{k_{\text{D}}}\right)_{\max} = \exp\!\left(\frac{\Delta\text{ZPE}}{R T}\right) = \exp\!\left(\frac{N_A h c\left(\tilde{\nu}_{\text{H}} - \tilde{\nu}_{\text{D}}\right)}{2 R T}\right).$$

For a typical $sp^2$ or $sp^3$ $\text{C–H}$ stretch at $\tilde{\nu}_{\text{CH}} = 3000.0\text{ cm}^{-1}$ ($m_C = 12.000\text{ u}$, $m_H = 1.007825\text{ u}$, $m_D = 2.014102\text{ u}$), $\mu_{\text{CH}} = 0.92974\text{ u}$ and $\mu_{\text{CD}} = 1.72464\text{ u}$, shifting $\tilde{\nu}_{\text{CD}} = 3000.0\sqrt{0.92974 / 1.72464} = 2202.69\text{ cm}^{-1}$. Thus $\Delta\text{ZPE} = 0.5 \times 0.0119627 \times (3000.0 - 2202.69) = 4.7690\text{ kJ/mol}$, predicting $(k_{\text{H}}/k_{\text{D}})_{\max} = \exp(4.7690 / 2.47896) = 6.85$ at $298.15\text{ K}$—directly linking IR vibrational spectroscopy to mechanistic rate-law diagnostics.

### 2.3 Binomial MS Isotope Envelopes and Second-Order NMR AB Quartet Roof Effect

In mass spectrometry, the probability of finding exactly $k$ heavy isotopes across $n$ equivalent sites with natural abundance $p$ follows the binomial distribution $P(k) = \binom{n}{k} p^k (1-p)^{n-k}$. For $^{13}\text{C}$ ($p \approx 0.0107$, screened at $1.10\%$ per carbon including minor $^{2}\text{H}/^{15}\text{N}$ contributions), the ratio $P(1)/P(0) = n p / (1-p) \approx 0.0110\,n_C$. For multiple halogens $\text{Cl}_a\text{Br}_b$, multiplying their generating polynomials $(p_{35} + p_{37} z)^a (p_{79} + p_{81} z)^b$ yields exact $[M]:[M+2]:[M+4]$ intensity profiles: $\text{Cl}_1$ gives $1 : 0.320$, $\text{Br}_1$ gives $1 : 0.973$, $\text{Cl}_2$ gives $1 : 0.640 : 0.102$ ($\approx 9:6:1$), and $\text{Br}_2$ gives $1 : 1.946 : 0.946$ ($\approx 1:2:1$).

In $^{1}\text{H}$ NMR at spectrometer frequency $\nu_0$ (in MHz), chemical-shift separation in hertz is $\Delta\nu = \nu_0 |\delta_A - \delta_B|$. Diagonalizing the two-spin $I = 1/2$ nuclear Hamiltonian $\hat{H} = -\nu_A \hat{I}_{zA} - \nu_B \hat{I}_{zB} + J \hat{\mathbf{I}}_A \cdot \hat{\mathbf{I}}_B$ produces an **AB quartet** whose inner-to-outer line intensity ratio ("roofing") depends solely on $\Delta\nu / J$:

$$\frac{I_{\text{inner}}}{I_{\text{outer}}} = \frac{\sqrt{\Delta\nu^2 + J^2} + J}{\sqrt{\Delta\nu^2 + J^2} - J}.$$

As $\Delta\nu / J \to \infty$, $I_{\text{inner}} / I_{\text{outer}} \to 1$ (ideal first-order AX doublet pair); when $\Delta\nu / J$ drops below $6$, inner lines tower over outer lines ($I_{\text{inner}}/I_{\text{outer}} > 1.39$), and at $\Delta\nu / J = 1$ the ratio reaches $5.83$, distorting naive Pascal splitting rules.

## 3. Coupled IR, MS & 1D/2D NMR Interpretation Strategy

Integrating all four analytical channels sequentially eliminates constitutional and stereochemical candidates systematically:

1. **Formula & MS Isotopes:** Establish $\text{DBE}$, check the nitrogen rule for odd/even $n$, count carbons via $n_C \approx 100 \cdot [I(M+1)/I(M)] / 1.10$, and inspect $M+2$ for $\text{Cl}$ ($32\%$), $\text{Br}$ ($97.3\%$), or $\text{S}$ ($\sim 4.4\%$ from $^{34}\text{S}$). Remember that monoisotopic $^{19}\text{F}$ and $^{127}\text{I}$ give zero halogen $M+2$ signature.
2. **IR Functional-Group & Strain Diagnostics:** Increasing bond order ($k_{\text{C}\equiv\text{C}} > k_{\text{C=C}} > k_{\text{C–C}}$) raises $\tilde{\nu}$, while conjugation delocalizes $\pi$-electrons and lowers $k$ (saturated ketone $\sim 1715\text{ cm}^{-1}$ vs. $\alpha,\beta$-unsaturated ketone $\sim 1680\text{ cm}^{-1}$; amide $\sim 1650\text{–}1680\text{ cm}^{-1}$). Conversely, small-ring angle strain increases exocyclic $s$-character and raises $\tilde{\nu}$ (cyclopentanone $\sim 1745\text{ cm}^{-1}$, cyclobutanone $\sim 1780\text{ cm}^{-1}$).
3. **1D $^{1}\text{H}/^{13}\text{C}$ & Karplus Dihedral Coupling:** First-order coupling to two inequivalent neighbor sets ($n_A$ with $J_A$, $n_B$ with $J_B$) yields $(n_A + 1)(n_B + 1)$ lines. Vicinal three-bond coupling $^{3}J_{HH}$ maps onto dihedral angle $\phi$ through the **Karplus equation**:
   $$^{3}J(\phi) = A\cos^2\phi + B\cos\phi + C,$$
   producing large couplings ($8\text{–}13\text{ Hz}$) for *anti*-periplanar ($\phi = 180^\circ$) and *syn*-periplanar ($\phi = 0^\circ$) protons and small couplings ($1\text{–}4\text{ Hz}$) near $\phi = 90^\circ$—diagnosing axial/equatorial stereochemistry in rigid cyclohexanes.
4. **2D NMR Connectivity:** **HSQC** maps direct one-bond $^{1}J_{\text{CH}}$ attachments (quaternary carbons show no cross-peaks), **COSY** traces $^{2}J/^{3}J$ proton spin systems, **HMBC** bridges across quaternary centers and heteroatoms via $^{2}J_{\text{CH}}/^{3}J_{\text{CH}}$ correlations, and **NOESY** detects through-space dipolar proximity ($< 5\text{ Å}$).

## 4. Quantitative Scaling and Regime Comparison

The table below benchmarks harmonic ZPE–KIE scaling across common $\text{X–H}$ bonds at $298.15\text{ K}$ alongside AB strong-coupling NMR roof ratios as $\Delta\nu / J$ decreases:

| Spectroscopic channel / regime | Input parameters | Derived shift / coupling metric | Quantitative diagnostic value | Interpretive classification |
| --- | --- | --- | ---: | --- |
| $\text{C–H} \to \text{C–D}$ IR & KIE | $\tilde{\nu}_{\text{CH}} = 3000\text{ cm}^{-1}$ | $\tilde{\nu}_{\text{CD}} = 2202.7\text{ cm}^{-1}$, $\Delta\text{ZPE} = 4.77\text{ kJ/mol}$ | $(k_{\text{H}}/k_{\text{D}})_{\max} = 6.85$ | Classic primary C–H KIE benchmark |
| $\text{N–H} \to \text{N–D}$ IR & KIE | $\tilde{\nu}_{\text{NH}} = 3320\text{ cm}^{-1}$ | $\tilde{\nu}_{\text{ND}} = 2425.9\text{ cm}^{-1}$, $\Delta\text{ZPE} = 5.35\text{ kJ/mol}$ | $(k_{\text{H}}/k_{\text{D}})_{\max} = 8.65$ | Higher $\tilde{\nu}$ amplifies $\Delta\text{ZPE}$ |
| $\text{O–H} \to \text{O–D}$ IR & KIE | $\tilde{\nu}_{\text{OH}} = 3400\text{ cm}^{-1}$ | $\tilde{\nu}_{\text{OD}} = 2475.2\text{ cm}^{-1}$, $\Delta\text{ZPE} = 5.53\text{ kJ/mol}$ | $(k_{\text{H}}/k_{\text{D}})_{\max} = 9.31$ | Rapidly exchanges in protic media |
| NMR first-order AX limit | $\Delta\nu / J = 20.0$ | Weak roofing ($I_{\text{in}}/I_{\text{out}}$) | $1.105$ | First-order Pascal tree valid |
| NMR crossover boundary | $\Delta\nu / J = 6.0$ | Noticeable roofing ($I_{\text{in}}/I_{\text{out}}$) | $1.393$ | Upper edge of strong-coupling distortion |
| NMR strong-coupling AB | $\Delta\nu / J = 1.0$ | Severe roofing ($I_{\text{in}}/I_{\text{out}}$) | $5.828$ | First-order rules fail; simulate spin matrix |

## 5. Worked Numerical Example

Consider unknown synthetic molecule **SynthSpec-5** with MS parent $M^{+\bullet} = 215/217$ (odd $M$, $M : M+2 = 1.00 : 0.973$), $[M+1]/M = 9.90\%$, and formula $\text{C}_9\text{H}_{10}\text{BrNO}$:

1. **DBE:** $\text{DBE} = 9 + 1 - 10/2 - 1/2 + 1/2 = 5.0$ (consistent with a benzene ring $\text{DBE} = 4$ plus one carbonyl $\text{DBE} = 1$).
2. **MS Isotopes:** Odd $M$ aligns with $1$ nitrogen; $9.90\% / 1.10\% = 9$ carbons; $1:1$ $M : M+2$ confirms $1$ bromine.
3. **IR Isotopic Shift:** If an amide $\text{N–H}$ stretch at $3320\text{ cm}^{-1}$ undergoes $\text{N–D}$ deuteration ($m_N = 14.0031\text{ u}$), then $\mu_{\text{NH}} = \frac{14.0031 \times 1.007825}{15.010925} = 0.94016\text{ u}$, $\mu_{\text{ND}} = \frac{14.0031 \times 2.014102}{16.017202} = 1.76084\text{ u}$, and $\tilde{\nu}_{\text{ND}} = 3320\sqrt{0.94016 / 1.76084} = 2426\text{ cm}^{-1}$.
4. **Karplus Coupling:** Using representative synthetic Karplus constants $A = 9.5\text{ Hz}$, $B = -1.2\text{ Hz}$, $C = 1.4\text{ Hz}$, an *anti*-diaxial proton pair ($\phi = 180^\circ$) gives $^{3}J = 9.5(1) - 1.2(-1) + 1.4 = 12.1\text{ Hz}$, whereas an axial–equatorial pair ($\phi = 60^\circ$) gives $9.5(0.25) - 1.2(0.5) + 1.4 = 3.175\text{ Hz}$.

## 6. Model Breakdown and Experimental Confounders

Each idealized spectroscopic equation faces specific physical confounders in real molecules:

- **Vibrational anharmonicity and Fermi resonance:** Real chemical bonds follow an anharmonic Morse potential rather than a pure parabola, so experimental $\tilde{\nu}_{\text{H}}/\tilde{\nu}_{\text{D}}$ ratios typically sit slightly below $\sqrt{\mu_{\text{D}}/\mu_{\text{H}}}$ (e.g., $1.35$ vs. harmonic $1.362$ for $\text{C–H}$). In addition, **Fermi resonance** splits a single carbonyl band into a doublet whenever an overtone or combination band shares the same symmetry and frequency (classic in aldehydes and acid anhydrides), mimicking two distinct carbonyls.
- **Quantum tunneling and asymmetric transition states in KIEs:** Semi-classical $\Delta\text{ZPE}$ gives $k_{\text{H}}/k_{\text{D}} \approx 6.85$ only for symmetric linear $\text{C}\cdots\text{H}\cdots\text{B}$ transition states; strongly early or late transition states retain partial $\text{C–H}$ or $\text{B–H}$ zero-point stretching and reduce KIE to $2\text{–}4$, whereas light-atom quantum tunneling can elevate KIE well above $10\text{–}20$.
- **Second-order ABX coupling, diastereotopicity & dynamic exchange:** Whenever $\Delta\nu / J < 6$, line positions shift away from true chemical shifts and "virtual coupling" adds deceptive peaks. Furthermore, a $\text{CH}_2$ adjacent to a stereocenter contains **diastereotopic** protons ($H_a \neq H_b$) that split each other geminally ($^{2}J \approx 12\text{–}16\text{ Hz}$), and rapid conformational ring flipping or protic $\text{O–H}/\text{N–H}$ exchange coalesces peaks into broadened singlets whose apparent $^{3}J$ is a Boltzmann time-average rather than a single Karplus dihedral angle.
- **Absent molecular ion in EI-MS:** Labile tertiary alcohols, acetals, and heavily branched hydrocarbons frequently fragment completely before reaching the detector, making the highest observed peak $[M - \text{H}_2\text{O}]^{+\bullet}$ or $[M - \text{Me}]^+$ rather than $M^{+\bullet}$ unless soft ionization (ESI/CI) confirms molecular mass.

## 7. Assumptions and Scope Boundaries

DBE is an integer for closed-shell neutral formulas; radical ions can yield half-integer values. First-order multiplet trees fail when $\Delta\nu / J < 6$, and Karplus coefficients depend on electronegative $\alpha$-substituents (Haasnoot–Altona corrections). All spectral values are synthetic teaching models without spectrometer tuning or sample-preparation procedures.
