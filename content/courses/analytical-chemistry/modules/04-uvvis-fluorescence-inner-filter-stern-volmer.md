# UV-Vis and Fluorescence Spectroscopy: Polychromatic Deconvolution, Stray Light, and Stern-Volmer Quenching

**Course:** Analytical Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory validation, or laboratory operating claims.

## 1. Beer-Lambert Law, Polychromatic Deviations, and Stray Light

Under monochromatic collimated illumination of path length $b$ through a non-scattering, dilute absorbing solution of concentration $c$, transmittance $T = P / P_0$ and decadic absorbance $A = -\log_{10}(T)$ obey the **Beer-Lambert law**:

$$A(\lambda) = \varepsilon(\lambda)\,b\,c,$$

where $\varepsilon(\lambda)$ is the molar absorptivity ($\text{L}\cdot\text{mol}^{-1}\cdot\text{cm}^{-1}$). Linearity breaks down systematically via three distinct physical mechanisms:
1. **Chemical deviations:** Concentration-dependent shifts in dimerization, acid–base ionization, or complexation alter the true absorbing species fraction even when $\varepsilon$ of each individual species is constant. Measuring at an **isosbestic wavelength** where two interconverting species share identical $\varepsilon$ restores linearity with total formal concentration.
2. **Polychromatic bandpass error:** Real monochromators pass a finite spectral bandpass $\Delta \lambda$. If $\varepsilon(\lambda)$ varies sharply across $\Delta \lambda$, total transmitted power integrates $\int P_0(\lambda) 10^{-\varepsilon(\lambda)bc}\,d\lambda$, causing downward (concave) curvature in $A_{\text{app}}$ versus $c$ because the less-absorbed wavelengths dominate transmission at high concentration.
3. **Stray-light nonlinearity:** If parasitic unabsorbed stray radiation $P_s$ reaches the detector alongside attenuated sample beam $P_0 10^{-\varepsilon bc}$, the apparent absorbance saturates asymptotically:
   $$A_{\text{app}} = -\log_{10}\!\left(\frac{P_0 10^{-\varepsilon b c} + P_s}{P_0 + P_s}\right) = -\log_{10}\!\left(\frac{10^{-A_{\text{true}}} + \rho_s}{1 + \rho_s}\right), \qquad \rho_s = \frac{P_s}{P_0}.$$
   Even a $1\%$ stray-light fraction ($\rho_s = 0.010$) caps maximum measurable apparent absorbance at $-\log_{10}(0.010 / 1.010) = 2.004$, regardless of how high $c$ becomes.

## 2. Multi-Component Spectrophotometric Deconvolution

When $k$ non-interacting chromophores overlap spectrally across $m \ge k$ wavelengths, Beer-Lambert additivity gives a linear system $\mathbf{A} = \mathbf{K}\,\mathbf{c}$, where $A_i = \sum_{j=1}^k \varepsilon_{ij} b c_j$. For two components ($k = 2$) measured at two wavelengths $\lambda_1, \lambda_2$ ($b = 1\text{ cm}$), exact matrix inversion yields:

$$c_1 = \frac{\varepsilon_{2,2} A_1 - \varepsilon_{1,2} A_2}{\varepsilon_{1,1}\varepsilon_{2,2} - \varepsilon_{1,2}\varepsilon_{2,1}}, \qquad c_2 = \frac{\varepsilon_{1,1} A_2 - \varepsilon_{2,1} A_1}{\varepsilon_{1,1}\varepsilon_{2,2} - \varepsilon_{1,2}\varepsilon_{2,1}}.$$

Overdetermined **classical least squares (CLS)** across $m > k$ wavelengths, $\hat{\mathbf{c}} = (\mathbf{K}^\top \mathbf{K})^{-1}\mathbf{K}^\top \mathbf{A}$, improves noise rejection—provided **every** absorbing component in the sample is included in $\mathbf{K}$ and the condition number $\kappa(\mathbf{K})$ is modest. Unmodeled background absorbers bias CLS estimates severely, motivating partial least squares (PLS) or derivative spectrophotometry when matrix spectra are unknown.

## 3. Fluorescence Linearity, Inner-Filter Effects, and Stern-Volmer Quenching

In dilute fluorescence with incident excitation power $P_0$, quantum yield $\Phi_F$, and geometric collection factor $G$, emitted intensity $I_F$ is proportional to absorbed power $P_0(1 - 10^{-\varepsilon b c})$. Expanding $1 - 10^{-A} = 1 - e^{-2.3026 A} \approx 2.3026 A$ for $A \ll 0.05$ yields linear fluorescence $I_F \approx 2.3026\,G\,\Phi_F\,P_0\,\varepsilon\,b\,c$.

At higher optical densities, **primary and secondary inner-filter effects** attenuate excitation beam intensity before it reaches the detection volume and re-absorb emitted photons along the exit path. For a central cuvette geometry of effective excitation and emission half-paths $d_{\text{ex}}$ and $d_{\text{em}}$, the first-order multiplicative correction factor is:

$$I_{F,\text{corr}} \approx I_{F,\text{obs}}\,10^{\left(A_{\text{ex}} d_{\text{ex}} + A_{\text{em}} d_{\text{em}}\right) / b_{\text{abs}}} \quad (\text{commonly } 10^{(A_{\text{ex}} + A_{\text{em}})/2}\text{ for centered }1\text{ cm cells}).$$

Ignoring inner-filter attenuation turns linear concentration curves downward and can mimic false quenching.

True **dynamic (collisional) quenching** by quencher $[Q]$ competes with radiative ($k_r$) and nonradiative ($k_{nr}$) decay of the excited state ($\tau_0 = 1/(k_r + k_{nr})$), reducing both intensity and excited-state lifetime proportionally according to the **Stern-Volmer equation**:

$$\frac{I_0}{I} = \frac{\tau_0}{\tau} = 1 + K_{\text{SV}}[Q] = 1 + k_q \tau_0 [Q].$$

By contrast, **static quenching** forms a non-fluorescent ground-state complex with association constant $K_S$, lowering $I_0 / I = 1 + K_S [Q]$ while leaving the uncomplexed fluorophore lifetime unchanged ($\tau_0 / \tau = 1$). When both mechanisms operate simultaneously, $I_0 / I = (1 + K_D [Q])(1 + K_S [Q])$ curves upward quadratically.

## 4. Worked Example: Stray Light Saturation and Two-Component UV-Vis Inversion

1. **Stray-light bias:** Suppose a synthetic dye has true absorbance $A_{\text{true}} = 1.500$ ($10^{-1.500} = 0.031623$) in a spectrophotometer with stray light $\rho_s = 0.0080$ ($0.80\%$). Apparent absorbance is:
   $$A_{\text{app}} = -\log_{10}\!\left(\frac{0.031623 + 0.0080}{1.0080}\right) = -\log_{10}(0.039308) = 1.4055,$$
   a $-6.30\%$ underestimate relative to $A_{\text{true}}$.
2. **Two-component mixture:** Synthetic chromophores `X` and `Y` ($b = 1.00\text{ cm}$) have absorptivities $(\varepsilon_{X,1} = 12000, \varepsilon_{Y,1} = 3000)\text{ M}^{-1}\text{cm}^{-1}$ at $\lambda_1$ and $(\varepsilon_{X,2} = 2000, \varepsilon_{Y,2} = 10000)\text{ M}^{-1}\text{cm}^{-1}$ at $\lambda_2$. Mixture absorbances $A_1 = 0.660$ and $A_2 = 0.460$ yield determinant $\Delta = 12000(10000) - 3000(2000) = 1.14 \times 10^8\text{ M}^{-2}\text{cm}^{-2}$, giving:
   $$c_X = \frac{10000(0.660) - 3000(0.460)}{1.14 \times 10^8} = 4.579 \times 10^{-5}\text{ M}\ (45.79\ \mu\text{M}), \quad c_Y = \frac{12000(0.460) - 2000(0.660)}{1.14 \times 10^8} = 36.84\ \mu\text{M}.$$

## 5. Model Boundaries and Non-Operational Scope

All optical models above assume negligible scattering, non-interacting chromophores, and uniform cuvette path geometry. No instrument alignment instructions, optical safety procedures, or clinical assay protocols are provided.
