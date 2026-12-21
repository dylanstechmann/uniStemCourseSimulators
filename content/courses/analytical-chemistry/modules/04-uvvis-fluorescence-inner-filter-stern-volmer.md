# UV-Vis and Fluorescence Spectroscopy: Polychromatic Deconvolution, Stray Light, and Stern-Volmer Quenching

**Course:** Analytical Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory validation, or laboratory operating claims.

## 1. Beer-Lambert Law, Polychromatic Deviations, and Stray Light

Under monochromatic collimated illumination of path length $b$ through a non-scattering, dilute absorbing solution of concentration $c$, transmittance $T = P / P_0$ and decadic absorbance $A = -\log_{10}(T)$ obey the **Beer-Lambert law**:

$$A(\lambda) = \varepsilon(\lambda)\,b\,c,$$

where $\varepsilon(\lambda)$ is the molar absorptivity ($\text{L}\cdot\text{mol}^{-1}\cdot\text{cm}^{-1}$). Linearity breaks down systematically via three distinct physical mechanisms:
1. **Chemical deviations:** Concentration-dependent shifts in dimerization, acid–base ionization, or complexation alter the true absorbing species fraction even when $\varepsilon$ of each individual species is constant. Measuring at an **isosbestic wavelength** where two interconverting species share identical $\varepsilon$ restores linearity with total formal concentration.
2. **Polychromatic bandpass error:** Real monochromators pass a finite spectral bandpass $\Delta \lambda$. Whenever $\varepsilon(\lambda)$ varies across $\Delta \lambda$, transmitted power integrates across wavelengths and forces downward (concave) curvature in $A_{\text{app}}$ versus $c$.
3. **Stray-light nonlinearity:** If parasitic unabsorbed stray radiation $P_s$ reaches the detector alongside the attenuated sample beam $P_0 10^{-\varepsilon b c}$, apparent absorbance saturates asymptotically:
   $$A_{\text{app}} = -\log_{10}\!\left(\frac{P_0 10^{-\varepsilon b c} + P_s}{P_0 + P_s}\right) = -\log_{10}\!\left(\frac{10^{-A_{\text{true}}} + \rho_s}{1 + \rho_s}\right), \qquad \rho_s = \frac{P_s}{P_0}.$$
   Even a $1.0\%$ stray-light fraction ($\rho_s = 0.010$) caps maximum measurable apparent absorbance at $-\log_{10}(0.010 / 1.010) = 2.004$, regardless of how high $c$ becomes.

## 2. Multi-Component Spectrophotometric Deconvolution and Fluorescence Quenching

When $k$ non-interacting chromophores overlap spectrally across $m \ge k$ wavelengths, Beer-Lambert additivity gives a linear system $\mathbf{A} = \mathbf{K}\,\mathbf{c}$, where $A_i = \sum_{j=1}^k \varepsilon_{ij} b c_j$. For two components ($k = 2$) measured at two wavelengths $\lambda_1, \lambda_2$ ($b = 1\text{ cm}$), exact $2 \times 2$ inversion yields:

$$c_1 = \frac{\varepsilon_{2,2} A_1 - \varepsilon_{1,2} A_2}{\varepsilon_{1,1}\varepsilon_{2,2} - \varepsilon_{1,2}\varepsilon_{2,1}}, \qquad c_2 = \frac{\varepsilon_{1,1} A_2 - \varepsilon_{2,1} A_1}{\varepsilon_{1,1}\varepsilon_{2,2} - \varepsilon_{1,2}\varepsilon_{2,1}}.$$

Overdetermined **classical least squares (CLS)** across $m > k$ wavelengths, $\hat{\mathbf{c}} = (\mathbf{K}^\top \mathbf{K})^{-1}\mathbf{K}^\top \mathbf{A}$, improves noise rejection—provided **every** absorbing component in the sample is included in $\mathbf{K}$ and the condition number $\kappa(\mathbf{K})$ is modest. Unmodeled background absorbers bias CLS estimates severely, motivating partial least squares (PLS) or chromatographic separation when matrix spectra are unknown.

In dilute fluorescence with incident excitation power $P_0$, quantum yield $\Phi_F$, and geometric collection factor $G$, emitted intensity $I_F$ is proportional to absorbed power $P_0(1 - 10^{-\varepsilon b c})$. Expanding $1 - 10^{-A} = 1 - e^{-(\ln 10) A} \approx 2.3026 A$ for $A \ll 0.05$ yields linear fluorescence $I_F \approx 2.3026\,G\,\Phi_F\,P_0\,\varepsilon\,b\,c$. At higher optical densities, **primary and secondary inner-filter effects** attenuate the excitation beam before it reaches the detection volume and re-absorb emitted photons along the exit path; for a centered cuvette geometry of effective excitation and emission half-paths $d_{\text{ex}}$ and $d_{\text{em}}$:

$$I_{F,\text{corr}} \approx I_{F,\text{obs}}\,10^{\left(A_{\text{ex}} d_{\text{ex}} + A_{\text{em}} d_{\text{em}}\right) / b_{\text{abs}}} \quad (\text{commonly } 10^{(A_{\text{ex}} + A_{\text{em}})/2}\text{ for centered }1\text{ cm cells}).$$

## 3. First-Principles Derivation: Polychromatic Curvature, Ringbom Optimal Transmittance, and Stern–Volmer Kinetics

### 3.1 Differential Attenuation and Proof of Polychromatic Concavity (Jensen's Inequality)

Across an infinitesimal slab $dx$ containing absorbing molecules at concentration $c$, the fractional beam power lost is proportional to both $c$ and $dx$: $dP / P = -\kappa(\lambda)\,c\,dx$. Integrating from $x = 0$ ($P = P_0$) to $x = b$ ($P = P$) yields $P = P_0 e^{-\kappa c b} = P_0 10^{-\varepsilon b c}$ with $\varepsilon = \kappa / \ln 10$.

Now consider a finite monochromator bandpass passing two (or a continuum of) wavelengths with normalized incident power weights $w_j > 0$ ($\sum w_j = 1$) and distinct absorptivities $\varepsilon_j$. Total apparent transmittance is the power-weighted mean $T_{\text{app}} = \sum_j w_j 10^{-\varepsilon_j b c}$. Because the exponential function $f(x) = 10^{-x}$ is **strictly convex** ($f''(x) = (\ln 10)^2 10^{-x} > 0$), Jensen's inequality guarantees:

$$T_{\text{app}} = \sum_j w_j 10^{-\varepsilon_j b c} > 10^{-\left(\sum_j w_j \varepsilon_j\right) b c} \implies A_{\text{app}} = -\log_{10} T_{\text{app}} < \bar{\varepsilon}\,b\,c.$$

Thus **any** spectral heterogeneity across the slit width strictly bends the Beer-Lambert calibration curve **downward** (negative bias at high $c$). Expanding $A_{\text{app}}$ to second order in $c$ reveals the exact quadratic curvature term governed by the absorptivity variance $\text{Var}_w(\varepsilon) = \sum w_j (\varepsilon_j - \bar{\varepsilon})^2$:

$$A_{\text{app}}(c) \approx \bar{\varepsilon}\,b\,c - \frac{\ln 10}{2}\,\text{Var}_w(\varepsilon)\,(b c)^2,$$

proving why measuring near an absorption peak maximum (where $d\varepsilon/d\lambda = 0$, minimizing $\text{Var}_w(\varepsilon)$) preserves Beer-Lambert linearity over a far wider dynamic range than measuring on a steep spectral shoulder!

### 3.2 Ringbom Optimal Transmittance ($T = e^{-1} \approx 36.8\%$) for Photometric Precision

To determine the absorbance window that minimizes relative concentration uncertainty $\sigma_c / c$, invert $A = -\log_{10} T = -\frac{\ln T}{\ln 10} = \varepsilon b c$ for concentration:

$$c = -\frac{\ln T}{\varepsilon\,b\,\ln 10}.$$

Differentiating with respect to transmittance $T$ gives $\left|\frac{dc}{dT}\right| = \frac{1}{\varepsilon\,b\,(\ln 10)\,T}$. Dividing by $c$ yields the universal **Twyman–Lothian / Ringbom photometric error law**:

$$\frac{\sigma_c}{c} = \frac{|dc/dT|\,\sigma_T}{c} = \frac{\sigma_T}{-T \ln T} = \frac{\sigma_T}{(\ln 10)\,A\,10^{-A}}.$$

Notice the two competing physical blow-ups: as $T \to 1$ ($A \to 0$), $\ln T \to 0$ and relative error diverges because $P$ and $P_0$ are nearly indistinguishable; as $T \to 0$ ($A \to \infty$), $T$ vanishes and relative error diverges because almost no light reaches the detector!

1. **Constant transmittance readout noise ($\sigma_T = \text{const}$, thermal/Johnson-noise-limited detector):** Minimizing $\sigma_c / c$ maximizes $h(T) = -T \ln T$. Setting $h'(T) = -(\ln T + 1) = 0$ (and verifying $h''(T) = -1/T < 0$) proves:
   $$T_{\text{opt}} = e^{-1} \approx 0.3679\ (36.8\%), \qquad A_{\text{opt}} = -\log_{10}(e^{-1}) = \frac{1}{\ln 10} \approx 0.4343,$$
   with minimum relative error $(\sigma_c / c)_{\min} = e\,\sigma_T \approx 2.718\,\sigma_T$. Across the classic Ringbom working plateau $A \in [0.20, 1.00]$, $\sigma_c/c$ remains within $1.35\times$ of its optimum.
2. **Photon shot-noise limit ($\sigma_T = k_{\text{shot}}\sqrt{T}$, photomultiplier/photodiode at low flux):** Substituting $\sigma_T \propto \sqrt{T}$ gives $\sigma_c / c \propto \frac{1}{-\sqrt{T}\ln T}$. Setting $\frac{d}{dT}(\sqrt{T}\ln T) = \frac{1}{\sqrt{T}}\!\left(\frac{1}{2}\ln T + 1\right) = 0$ shifts the optimum to higher absorbance:
   $$T_{\text{opt,shot}} = e^{-2} \approx 0.1353\ (13.5\%), \qquad A_{\text{opt,shot}} = \frac{2}{\ln 10} \approx 0.8686.$$

### 3.3 Steady-State Kinetic Derivation of Dynamic vs. Static Stern–Volmer Quenching

Consider a fluorophore $F$ excited at rate $R_{\text{ex}} = I_{\text{abs}}$ into singlet state $F^*$, which decays via radiative emission ($k_r$), unimolecular nonradiative relaxation ($k_{nr}$), and bimolecular collisional quenching by quencher $Q$ ($k_q [Q]$). Under continuous illumination, steady-state balance $d[F^*]/dt = 0$ gives:

$$R_{\text{ex}} = \left(k_r + k_{nr} + k_q [Q]\right)[F^*].$$

In the absence of quencher ($[Q] = 0$), natural lifetime and quantum yield are $\tau_0 = (k_r + k_{nr})^{-1}$ and $\Phi_0 = k_r \tau_0$. With quencher present, $\tau = (k_r + k_{nr} + k_q[Q])^{-1} = \tau_0 / (1 + k_q \tau_0 [Q])$. Since emitted intensity $I \propto k_r [F^*] = R_{\text{ex}} k_r \tau$, both intensity and lifetime decrease identically:

$$\frac{I_0}{I} = \frac{\tau_0}{\tau} = 1 + k_q \tau_0 [Q] = 1 + K_D [Q].$$

Now add **static quenching**, where $Q$ forms a non-fluorescent ground-state complex $FQ$ with association constant $K_S = [FQ] / \left([F][Q]\right)$. Total fluorophore mass balance $C_F = [F] + [FQ] = [F]\,(1 + K_S [Q])$ reduces the fraction of excitable free fluorophores to $[F]/C_F = (1 + K_S [Q])^{-1}$ without altering the decay rate of the excited free fluorophores $F^*$ that do absorb photons! Consequently:

$$\frac{I_0}{I} = \left(1 + K_D [Q]\right)\left(1 + K_S [Q]\right) = 1 + (K_D + K_S)[Q] + K_D K_S [Q]^2, \qquad \frac{\tau_0}{\tau} = 1 + K_D [Q].$$

Measuring both steady-state intensity ($I_0/I$) and time-resolved lifetime ($\tau_0/\tau$) therefore breaks the static/dynamic degeneracy completely: upward curvature in $I_0/I$ accompanied by a linear $\tau_0/\tau$ plot isolates $K_D$ from lifetime and $K_S$ from the ratio $(I_0/I)/(\tau_0/\tau) = 1 + K_S [Q]$.

## 4. Quantitative Scaling and Regime Comparison

| Optical Regime | Governing Formula | Optimal / Valid Range | Primary Bias Signature | Diagnostic Control |
| --- | --- | --- | --- | --- |
| Thermal-noise UV-Vis | $\sigma_c/c = \sigma_T / (-T\ln T)$ | $A \approx 0.20\text{–}1.00$ ($A_{\text{opt}} = 0.4343$) | Diverging RSD at $A < 0.05$ or $A > 1.5$ | Adjust path length $b$ or dilution |
| Shot-noise UV-Vis | $\sigma_c/c \propto 1/(-\sqrt{T}\ln T)$ | $A \approx 0.40\text{–}1.50$ ($A_{\text{opt}} = 0.8686$) | High-end stray-light onset | Verify linearity at $b/2$ |
| Stray-light saturation | $A_{\text{app}} = -\log_{10}\!\left(\frac{10^{-A} + \rho_s}{1 + \rho_s}\right)$ | Breaks above $A \gtrsim -\log_{10}(10\,\rho_s)$ | Concave plateau at $-\log_{10}\rho_s$ | $2\times$ dilution or half-path check |
| Polychromatic bandpass | $A_{\text{app}} \approx \bar{\varepsilon}bc - \frac{\ln 10}{2}\text{Var}_w(\varepsilon)(bc)^2$ | $\Delta\lambda \ll \text{FWHM}_{\text{band}}$ | Concave curve on steep shoulders | Narrow slit; move to $\lambda_{\max}$ |
| Dilute linear fluorescence | $I_F \approx 2.3026\,G\Phi_F P_0 \varepsilon b c$ | $A_{\text{ex}} + A_{\text{em}} < 0.05$ | Inner-filter downturn above $A \sim 0.1$ | Apply $10^{(A_{\text{ex}}+A_{\text{em}})/2}$ or dilute |
| Combined quenching | $I_0/I = (1+K_D[Q])(1+K_S[Q])$ | Linear only if pure static or dynamic | Upward quadratic curve in $I_0/I$ | Measure lifetime ratio $\tau_0/\tau$ |

## 5. Worked Example: Stray Light, Ringbom Precision, and Two-Component UV-Vis Inversion

1. **Stray-light bias:** Suppose a synthetic dye has true absorbance $A_{\text{true}} = 1.500$ ($10^{-1.500} = 0.031623$) in a spectrophotometer with stray light $\rho_s = 0.0080$ ($0.80\%$). Apparent absorbance is:
   $$A_{\text{app}} = -\log_{10}\!\left(\frac{0.031623 + 0.0080}{1.0080}\right) = -\log_{10}(0.039308) = 1.4055,$$
   a $-6.30\%$ underestimate relative to $A_{\text{true}}$.
2. **Ringbom precision comparison:** For a thermal-noise-limited detector with $\sigma_T = 0.0020$ ($0.20\%$), the optimum at $A = 0.4343$ ($T = 0.3679$) achieves $\sigma_c / c = e(0.0020) = 0.544\%$. By contrast, measuring a very dilute sample at $A = 0.030$ ($T = 0.9333$, $-\ln T = 0.06908$) inflates $\sigma_c/c$ to $0.0020 / (0.9333 \times 0.06908) = 3.10\%$ ($5.7\times$ worse), while measuring a dark sample at $A = 2.00$ ($T = 0.0100$, $-\ln T = 4.605$) inflates $\sigma_c/c$ to $0.0020 / 0.04605 = 4.34\%$ ($8.0\times$ worse)—even before stray light enters!
3. **Two-component mixture:** Synthetic chromophores `X` and `Y` ($b = 1.00\text{ cm}$) have absorptivities $(\varepsilon_{X,1} = 12{,}000,\ \varepsilon_{Y,1} = 3{,}000)\text{ M}^{-1}\text{cm}^{-1}$ at $\lambda_1$ and $(\varepsilon_{X,2} = 2{,}000,\ \varepsilon_{Y,2} = 10{,}000)\text{ M}^{-1}\text{cm}^{-1}$ at $\lambda_2$. Mixture absorbances $A_1 = 0.660$ and $A_2 = 0.460$ yield determinant $\Delta = 12{,}000(10{,}000) - 3{,}000(2{,}000) = 1.14 \times 10^8\text{ M}^{-2}\text{cm}^{-2}$, giving:
   $$c_X = \frac{10{,}000(0.660) - 3{,}000(0.460)}{1.14 \times 10^8} = 4.579 \times 10^{-5}\text{ M}\ (45.79\ \mu\text{M}), \quad c_Y = \frac{12{,}000(0.460) - 2{,}000(0.660)}{1.14 \times 10^8} = 36.84\ \mu\text{M}.$$

## 6. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Experimental Confounders

1. **Turbidity and Rayleigh/Mie scattering:** Suspended sub-micrometer particulates scatter incident photons out of the detector cone ($\propto \lambda^{-4}$ in the Rayleigh limit), adding a sloping apparent-absorbance baseline that biases single-wavelength Beer-Lambert quantification and corrupts CLS deconvolution unless filtered or blank-modeled.
2. **Fresnel reflection and refractive-index mismatch:** Each air–quartz interface reflects $\approx 4\%$ of incident light; solvent-index changes between sample and reference cuvettes alter reflection losses and produce subtle baseline offsets at low absorbance.
3. **Inner-filter attenuation masquerading as Stern–Volmer quenching:** If the added quencher $Q$ itself absorbs at $\lambda_{\text{ex}}$ or $\lambda_{\text{em}}$, primary/secondary inner-filter absorption depresses $I_F$ exponentially ($10^{-\varepsilon_Q b [Q]/2}$), producing false apparent quenching and upward curvature unless corrected by measured absorbances or tested via fluorescence lifetime $\tau$.
4. **Photobleaching and dissolved oxygen quenching:** Intense excitation beams can photochemically degrade fluorophores during kinetic reads, while ambient dissolved $\text{O}_2$ ($\approx 0.25\text{ mM}$ in water) acts as a ubiquitous collisional quencher that alters both $\tau_0$ and apparent $K_{\text{SV}}$ if unmonitored.

### 6.2 Scope Boundaries

All optical models above assume negligible scattering, non-interacting chromophores, and uniform cuvette path geometry. No instrument alignment instructions, optical safety procedures, regulatory validation guidelines, or clinical assay protocols are provided.
