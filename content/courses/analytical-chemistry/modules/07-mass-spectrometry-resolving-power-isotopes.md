# Mass Spectrometry: Resolving Power, Exact Mass Defect, Isotopic Binomials, and Ionization Matrix Suppression

**Course:** Analytical Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory validation, or laboratory operating claims.

## 1. Mass Resolving Power, Exact Mass Defect, and Mass Accuracy

Mass spectrometry separates gas-phase ions by their mass-to-charge ratio $m/z$. Under IUPAC definitions, **mass resolving power** $R$ quantifies the ability of a mass analyzer to distinguish two closely spaced peaks of nearly equal mass $m_1$ and $m_2 = m_1 + \Delta m$:

$$R = \frac{m}{\Delta m},$$

where $\Delta m$ is either the peak separation at a specified valley (e.g., $10\%$ valley for magnetic sectors) or the full width at half maximum ($\Delta m_{\text{FWHM}}$) of a single isolated peak in time-of-flight (TOF), Orbitrap, or FT-ICR analyzers.

High-resolution mass spectrometry (HRMS) resolves molecules sharing the same nominal integer mass (**isobars**) because nuclear binding energy per nucleon varies across elements. By definition, $^{12}\text{C}$ has exact atomic mass $12.000000\text{ Da}$, whereas other major organic nuclides carry distinct **mass defects** ($\Delta m_{\text{defect}} = m_{\text{exact}} - m_{\text{nominal}}$):
- $^{1}\text{H} = 1.007825\text{ Da}$ ($+0.007825\text{ Da}$)
- $^{14}\text{N} = 14.003074\text{ Da}$ ($+0.003074\text{ Da}$)
- $^{16}\text{O} = 15.994915\text{ Da}$ ($-0.005085\text{ Da}$)
- $^{32}\text{S} = 31.972071\text{ Da}$ ($-0.027929\text{ Da}$)

For example, at nominal mass $28\text{ Da}$, $\text{CO}^+$ ($12.000000 + 15.994915 = 27.994915\text{ Da}$, less $m_e = 0.000549\text{ Da}$) and $\text{N}_2^+$ ($2 \times 14.003074 = 28.006148\text{ Da}$, less $m_e$) differ by $\Delta m = 0.011233\text{ Da}$, requiring $R = 28.00 / 0.011233 \approx 2493$ to separate. **Mass accuracy** is reported in parts per million (ppm):

$$\text{Mass Error (ppm)} = \frac{m_{\text{meas}} - m_{\text{calc}}}{m_{\text{calc}}} \times 10^6.$$

At $m/z = 500$, a $5\text{ ppm}$ tolerance spans only $\pm 0.0025\text{ Da}$, sharply restricting candidate elemental formulas—though constitutional isomers share identical exact mass and still require tandem MS ($\text{MS/MS}$) fragmentation or chromatographic retention matching.

## 2. Isotopic Cluster Envelopes and ESI Matrix Suppression

Natural terrestrial elements contain characteristic minor isotopes ($^{13}\text{C}$ at $p \approx 0.0107$, $^{37}\text{Cl}$ at $p \approx 0.2423$ vs. $^{35}\text{Cl}$ at $0.7577$, $^{81}\text{Br}$ at $p \approx 0.4931$ vs. $^{79}\text{Br}$ at $0.5069$). For $n$ equivalent atoms of a two-isotope element with heavy-isotope abundance $p$ and light abundance $q = 1 - p$, the probability of observing $k$ heavy isotopes follows the **binomial distribution**:

$$P(k) = \binom{n}{k} p^k (1 - p)^{n - k}.$$

Soft ionization interfaces—**electrospray ionization (ESI)** for solution-phase polar/multiply charged ions and **matrix-assisted laser desorption/ionization (MALDI)** for predominantly singly charged solid-phase laser desorption—transfer intact molecules into vacuum without thermal destruction. In ESI, however, co-eluting salts, surfactants, and competing basic matrix molecules compete for finite surface charge on shrinking droplets, causing **ESI ion suppression** quantified via post-extraction spiked matrix peak area $A_{\text{post}}$ relative to neat standard area $A_{\text{neat}}$:

$$\text{Matrix Factor (MF)} = \frac{A_{\text{post}}}{A_{\text{neat}}}, \qquad \text{Matrix Effect (\%)} = 100 \times (\text{MF} - 1).$$

## 3. First-Principles Derivation: Analyzer Resolving-Power Scaling, Isotope Generating Functions, and Rayleigh ESI Competition

### 3.1 First-Principles $m/z$ Scaling of TOF, Orbitrap, and FT-ICR Resolving Power

Why does resolving power remain nearly flat across $m/z$ in TOF instruments yet drop steeply at high $m/z$ in Orbitrap and FT-ICR analyzers? Derive each scaling law directly from ion equations of motion:

1. **Time-of-Flight (TOF):** An ion of mass $m$ and charge $z e$ accelerated through potential $V$ acquires kinetic energy $\frac{1}{2} m v^2 = z e V$, traversing field-free drift tube length $L$ in flight time:
   $$t = L\sqrt{\frac{m}{2 z e V}} \propto \left(\frac{m}{z}\right)^{1/2}.$$
   Logarithmic differentiation gives $\frac{\Delta t}{t} = \frac{1}{2}\frac{\Delta(m/z)}{m/z}$, so:
   $$R_{\text{TOF}} = \frac{m}{\Delta m} = \frac{t}{2\,\Delta t}.$$
   When detector/turn-around pulse width $\Delta t$ is fixed, $R_{\text{TOF}} \propto \sqrt{m/z}$ increases slightly at higher mass; when spatial/energy spread makes $\Delta t \propto t$, $R_{\text{TOF}}$ stays approximately constant across the mass range.
2. **Orbitrap (Electrostatic Harmonic Trap):** Ions trapped around a central spindle electrode oscillate axially with simple harmonic angular frequency $\omega = \sqrt{k_{\text{orb}} (z/m)}$, where $k_{\text{orb}}$ is the electrostatic field curvature constant. Logarithmic differentiation yields $\left|\frac{\Delta\omega}{\omega}\right| = \frac{1}{2}\left|\frac{\Delta(m/z)}{m/z}\right|$, so:
   $$R_{\text{Orbitrap}} = \frac{m}{\Delta m} = \frac{f}{2\,\Delta f}.$$
   Because Fourier transformation of an image-current transient of fixed duration $T_{\text{acq}}$ sets frequency peak width $\Delta f \propto 1/T_{\text{acq}}$ independent of $m/z$, while $f \propto (m/z)^{-1/2}$, Orbitrap resolving power scales strictly as:
   $$R_{\text{Orbitrap}}(m/z) = R_{\text{ref}}\sqrt{\frac{(m/z)_{\text{ref}}}{m/z}} \propto T_{\text{acq}}\left(\frac{m}{z}\right)^{-1/2}.$$
   Doubling $T_{\text{acq}}$ doubles $R$ (at half the scan rate across narrow UHPLC peaks!), whereas quadrupling $m/z$ from $200$ to $800$ cuts $R$ in half!
3. **FT-ICR (Magnetic Cyclotron Trap):** In a uniform magnetic field $B$, the Lorentz force $z e v B = m v^2/r$ fixes cyclotron angular frequency $\omega_c = \frac{z e B}{m} \propto (m/z)^{-1}$. Differentiating gives $\left|\frac{\Delta f_c}{f_c}\right| = \left|\frac{\Delta(m/z)}{m/z}\right|$, so at fixed transient duration $T_{\text{acq}}$ ($\Delta f \propto 1/T_{\text{acq}}$):
   $$R_{\text{FT-ICR}}(m/z) = \frac{f_c}{\Delta f} \propto B\,T_{\text{acq}}\left(\frac{m}{z}\right)^{-1}.$$

### 3.2 Probability Generating Function for Multi-Element Isotopic Envelopes

For a molecule of elemental formula $\text{C}_{n_C}\text{H}_{n_H}\text{N}_{n_N}\text{O}_{n_O}\text{S}_{n_S}\text{Cl}_{n_{\text{Cl}}}\text{Br}_{n_{\text{Br}}}$, independence of isotopic occupancy across every atomic site means the exact nominal-mass isotopic probability distribution is the coefficient expansion of the **polynomial generating function**:

$$G(x) = \prod_{e} \left(q_e + p_{e,1} x + p_{e,2} x^2\right)^{n_e},$$

where the coefficient of $x^k$ equals the probability of nominal mass $M + k$. Factoring out the monoisotopic probability $P(0) = \prod_e q_e^{n_e}$ and expanding in ratios $r_{e,1} = p_{e,1}/q_e$ and $r_{e,2} = p_{e,2}/q_e$ yields exact analytical expressions for the first two diagnostic peaks:

$$\frac{I(M+1)}{I(M)} = n_C r_{\text{C},1} + n_H r_{\text{H},1} + n_N r_{\text{N},1} + n_O r_{\text{O},1} + n_S r_{\text{S},1} \approx 0.0108\,n_C + 0.00012\,n_H + 0.0037\,n_N,$$

$$\frac{I(M+2)}{I(M)} \approx \frac{n_C(n_C - 1)}{2}\,r_{\text{C},1}^2 + n_O r_{\text{O},2} + n_S r_{\text{S},2} + n_{\text{Cl}} r_{\text{Cl},2} + n_{\text{Br}} r_{\text{Br},2}.$$

Observe the immense diagnostic leverage: a $2$-chlorine ion ($r_{\text{Cl},2} = 0.2423/0.7577 = 0.3198$) exhibits $M : (M+2) : (M+4)$ intensities $q^2 : 2pq : p^2 = 0.5741 : 0.3672 : 0.0587 \approx 9 : 6 : 1$, while a $2$-bromine ion ($p = 0.4931 \approx q$) exhibits a nearly symmetric $1 : 2 : 1$ triplet! Meanwhile, at ultra-high resolution ($R > 10^5$), $^{34}\text{S}$ ($M + 1.9958\text{ Da}$) separates directly from $^{13}\text{C}_2$ ($M + 2.0067\text{ Da}$, $\Delta m = 0.0109\text{ Da}$), revealing **isotopic fine structure** that nails elemental composition uniquely.

### 3.3 Rayleigh Instability Limit and Competitive ESI Surface Partitioning

As an electrospray droplet of radius $R_d$ and surface tension $\gamma_{\text{surf}}$ evaporates solvent at constant net charge $Q$, outward electrostatic stress grows faster than inward Laplace capillary pressure until Coulomb fission occurs at the **Rayleigh stability limit**:

$$Q_R = 8\pi\sqrt{\varepsilon_0\,\gamma_{\text{surf}}\,R_d^3}.$$

Because total excess charge on droplet surfaces is strictly bounded by $Q_R$, analyte ion $A$ (surface affinity $K_A$, bulk concentration $C_A$) competes against co-eluting matrix species $j$ (affinity $K_j$, concentration $C_j$) for surface charge sites. Under Langmuir-like competitive equilibrium, the fraction of analyte reaching gas-phase ions follows:

$$\text{MF}_A = \frac{A_{\text{post}}}{A_{\text{neat}}} \approx \frac{1}{1 + \sum_j K_j C_j}.$$

Introducing a co-eluting **stable-isotope-labeled internal standard** (SIL-IS, such as $^{13}\text{C}_6$-labeled analyte) guarantees identical retention time ($t_{R,\text{IS}} = t_{R,A}$) and surface affinity ($K_{\text{IS}} = K_A$), so $\text{MF}_{\text{IS}} = \text{MF}_A$ cancels out identically in the area ratio $A_A / A_{\text{IS}}$. By contrast, a non-coeluting structural analog experiences a different matrix sum $\sum_j K_j C_j(t_{R,\text{IS}})$, leaving residual proportional bias $\text{MF}_A / \text{MF}_{\text{IS}} - 1$.

## 4. Quantitative Scaling and Regime Comparison

| Mass Analyzer | Separation Physics | Resolving Power Scaling $R(m/z)$ | Typical $R$ (at $m/z\ 200\text{–}400$) | Typical Accuracy (ppm) | Acquisition Speed vs. $R$ Trade-Off |
| --- | --- | --- | --- | --- | --- |
| Quadrupole (Q / QqQ) | RF/DC Mathieu stability | Unit $\Delta m \approx 0.7\text{ Da}$ ($R \propto m/z$) | $300\text{–}1{,}000$ | Nominal ($\sim 500\text{ ppm}$) | Fast MRM switching; cannot resolve isobars |
| Reflectron TOF | Kinetic flight time $t \propto (m/z)^{1/2}$ | Roughly constant (or $\propto (m/z)^{1/2}$) | $20{,}000\text{–}60{,}000$ | $1\text{–}5\text{ ppm}$ | Fast ($20\text{–}100\text{ Hz}$); $R$ independent of scan rate |
| Orbitrap | Axial harmonic $\omega \propto (m/z)^{-1/2}$ | $R \propto T_{\text{acq}}\,(m/z)^{-1/2}$ | $60{,}000\text{–}240{,}000$ | $< 1\text{–}3\text{ ppm}$ | Higher $R$ requires longer $T_{\text{acq}}$ (fewer points/peak) |
| FT-ICR | Cyclotron $\omega_c \propto B\,(m/z)^{-1}$ | $R \propto B\,T_{\text{acq}}\,(m/z)^{-1}$ | $250{,}000\text{–}>10^6$ | $< 0.5\text{ ppm}$ | Resolves isotopic fine structure; slowest scan rate |

## 5. Worked Example: Resolving Power, Orbitrap Scaling, Chlorine Binomial, and ESI Matrix Factor

1. **Separating an isobaric doublet and mass accuracy:** Consider synthetic nominal-$300$ ions `Ion-A` ($\text{C}_{17}\text{H}_{20}\text{N}_2\text{O}_3^+$, exact mass $300.14684\text{ Da}$) and `Ion-B` ($\text{C}_{16}\text{H}_{16}\text{N}_2\text{O}_2\text{S}^+$, exact mass $300.09270\text{ Da}$), differing by $\Delta m = 0.05414\text{ Da}$. Required resolving power is:
   $$R = \frac{300.12}{0.05414} = 5543.$$
   If a synthetic TOF analyzer measures `Ion-A` at $m_{\text{meas}} = 300.14834\text{ Da}$, the mass error is $\frac{300.14834 - 300.14684}{300.14684} \times 10^6 = +5.00\text{ ppm}$.
2. **Orbitrap $m/z$ resolving-power scaling:** An Orbitrap set to nominal $R_{200} = 70{,}000$ at $m/z = 200$ drops at $m/z = 800$ to $R(800) = 70{,}000\sqrt{200/800} = 35{,}000$, widening minimum resolvable mass spacing from $0.00286\text{ Da}$ at $m/z = 200$ to $800 / 35{,}000 = 0.0229\text{ Da}$ at $m/z = 800$.
3. **Chlorine-3 binomial cluster:** For a synthetic trichloro molecule ($n_{\text{Cl}} = 3$, $p = 0.2423$, $q = 0.7577$, neglecting $^{13}\text{C}$):
   - $P(0) = q^3 = 0.7577^3 = 0.4350$ ($M$)
   - $P(1) = 3 p q^2 = 3(0.2423)(0.7577)^2 = 0.4173$ ($M+2$)
   - $P(2) = 3 p^2 q = 3(0.2423)^2(0.7577) = 0.1335$ ($M+4$)
   - $P(3) = p^3 = 0.2423^3 = 0.0142$ ($M+6$)
   Normalized to $M = 100$, the cluster signature is $100 : 95.9 : 30.7 : 3.3$.
4. **ESI matrix factor:** If a neat standard yields $A_{\text{neat}} = 8.00 \times 10^5$ counts and a post-extraction matrix spike yields $A_{\text{post}} = 5.20 \times 10^5$ counts, then $\text{MF} = 0.650$ ($-35.0\%$ ion suppression).

## 6. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Experimental Confounders

1. **Deuterium chromatographic isotope effect on SIL-IS:** Heavily deuterated internal standards (e.g., $\text{D}_8$-analogs) have slightly lower hydrophobicity than protiated analytes in RP-HPLC and can elute $0.05\text{–}0.15\text{ min}$ earlier—exposing the analyte and IS to slightly different co-eluting matrix profiles during ESI suppression! Carbon-$13$ or $^{15}\text{N}$ labels eliminate this retention shift.
2. **Detector dead-time and space-charge isotope distortion:** At intense ion fluxes, TOF time-to-digital converter dead time selectively clips the tall monoisotopic $M$ peak more than minor $M+1/M+2$ peaks, artificially inflating apparent $I(M+1)/I(M)$ and corrupting carbon-count estimation. In Orbitrap/FT-ICR traps, excessive ion fill induces Coulombic peak coalescence and mass-accuracy drift.
3. **In-source fragmentation and adduct splitting:** Fragile conjugates (glucuronides, sulfates) can fragment inside the ESI source into the aglycone $m/z$, creating an additive false-positive peak at the aglycone mass unless chromatographically resolved. Conversely, variable traces of $\text{Na}^+$ or $\text{K}^+$ split analyte intensity across $[\text{M}+\text{H}]^+$, $[\text{M}+\text{Na}]^+$, and $[\text{M}+\text{K}]^+$, causing apparent signal loss.
4. **Insufficient scan density across narrow UHPLC peaks:** Running an Orbitrap at ultra-high $R$ lengthens $T_{\text{acq}}$ so much that a $4\text{ s}$ UHPLC peak receives fewer than $5$ data points across its width, degrading peak-area precision and chromatographic reproducibility.

### 6.2 Scope Boundaries

Binomial isotope models assume natural terrestrial abundances without synthetic isotopic enrichment, and analyzer scaling laws represent idealized vacuum trajectories. No mass spectrometer voltage tuning recipes, vacuum maintenance protocols, regulatory bioanalytical criteria, or clinical biomarker interpretations are supplied.
