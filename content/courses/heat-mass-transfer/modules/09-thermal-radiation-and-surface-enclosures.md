# Thermal Radiation, View Factors, and Gray Diffuse Enclosure Networks

**Course:** Heat and Mass Transfer (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no aerospace thermal-vacuum qualification or laser/optical safety claims.

## 1. Electromagnetic Thermal Emission and Real Surface Properties

Unlike conduction and convection, thermal radiation transfers energy via electromagnetic waves across vacuum and scales strongly with absolute temperature ($T^4$). Real surfaces emit a fraction $\varepsilon = E / E_b$ of blackbody power and partition incident irradiation $G$ into reflected ($\rho G$), absorbed ($\alpha G$), and transmitted ($\tau G$) fractions obeying $\rho + \alpha + \tau = 1$. Under **Kirchhoff's law** for spectral-directional equilibrium, $\varepsilon_{\lambda,\theta} = \alpha_{\lambda,\theta}$; for an opaque ($\tau = 0$), **gray diffuse** surface (properties independent of wavelength $\lambda$ and angle $\theta$), $\varepsilon = \alpha$ and $\rho = 1 - \varepsilon$ globally.

## 2. First-Principles Derivation

### 2.1 Planck's Law to Wien Displacement and Stefan–Boltzmann $T^4$ Proofs

An ideal blackbody at absolute temperature $T$ emits maximum hemispherical spectral emissive power given by **Planck's distribution**:

$$E_{b\lambda}(\lambda, T) = \frac{C_1}{\lambda^5\left[\exp\left(\frac{C_2}{\lambda T}\right) - 1\right]},$$

where $C_1 = 2\pi h_P c_0^2 = 3.7418 \times 10^8\text{ W}\cdot\mu\text{m}^4/\text{m}^2$ and $C_2 = h_P c_0 / k_B = 14{,}388\,\mu\text{m}\cdot\text{K}$.

To derive **Wien's displacement law**, introduce the dimensionless photon-to-thermal energy ratio $x = C_2 / (\lambda T)$, so $E_{b\lambda} = (C_1 / C_2^5)\,T^5\,\frac{x^5}{e^x - 1}$. Locating the spectral maximum at fixed $T$ sets $\frac{d}{dx}\left(\frac{x^5}{e^x - 1}\right) = 0$:

$$5 x^4 (e^x - 1) - x^5 e^x = 0 \implies \frac{x e^x}{e^x - 1} = 5 \implies x_{\max} = 4.96511 \implies \lambda_{\max} T = \frac{C_2}{4.96511} = 2897.8\,\mu\text{m}\cdot\text{K}.$$

To derive the **Stefan–Boltzmann $T^4$ law**, integrate $E_{b\lambda}$ over all wavelengths $\lambda \in (0, \infty)$ via the same substitution $\lambda = C_2 / (x T)$, $d\lambda = -\frac{C_2}{x^2 T}\,dx$:

$$E_b(T) = \int_0^\infty E_{b\lambda}(\lambda, T)\,d\lambda = \frac{C_1 T^4}{C_2^4}\int_0^\infty \frac{x^3}{e^x - 1}\,dx.$$

Expanding $(e^x - 1)^{-1} = \sum_{n=1}^\infty e^{-nx}$ evaluates the exact Bose–Einstein integral as $\Gamma(4)\zeta(4) = 6 \cdot \frac{\pi^4}{90} = \frac{\pi^4}{15}$, proving:

$$E_b(T) = \sigma T^4, \qquad \sigma = \frac{C_1 \pi^4}{15 C_2^4} = \frac{2\pi^5 k_B^4}{15 c_0^2 h_P^3} = 5.67037 \times 10^{-8}\text{ W}/(\text{m}^2\cdot\text{K}^4).$$

Integrating from $0$ to a finite cutoff $\lambda$ defines the universal **blackbody band fraction** $F_{0 \to \lambda T} = \frac{15}{\pi^4}\int_{C_2/(\lambda T)}^\infty \frac{x^3}{e^x - 1}\,dx$, allowing exact fractional emission within window $[\lambda_1, \lambda_2]$ as $F_{0 \to \lambda_2 T} - F_{0 \to \lambda_1 T}$.

### 2.2 View-Factor Reciprocity and Enclosure Summation Algebra

For isothermal diffuse surfaces $A_i$ and $A_j$ separated by a transparent medium, the **view factor** $F_{ij}$ is the fraction of diffuse radiation leaving $i$ intercepted directly by $j$. Projecting differential areas along connecting ray $R$ at polar angles $(\theta_i, \theta_j)$ gives the symmetric double-area integral:

$$F_{ij} = \frac{1}{A_i}\iint_{A_i}\iint_{A_j} \frac{\cos\theta_i \cos\theta_j}{\pi R^2}\,dA_j\,dA_i.$$

Multiplying by $A_i$ yields an expression invariant under exchanging indices $i \leftrightarrow j$, immediately proving **reciprocity**:

$$A_i F_{ij} = A_j F_{ji}.$$

Inside any closed $N$-surface enclosure, every ray emitted by $i$ must strike some boundary surface $j$, proving the **summation rule** $\sum_{j=1}^N F_{ij} = 1$, where flat or convex surfaces cannot see themselves ($F_{ii} = 0$) whereas concave surfaces satisfy $F_{ii} > 0$. Together, reciprocity and summation yield closed-form view factors without integration—for example, a convex body $1$ completely enclosed by cavity $2$ satisfies $F_{11} = 0 \implies F_{12} = 1$, so $F_{21} = A_1 / A_2$ and $F_{22} = 1 - A_1 / A_2$.

### 2.3 Oppenheim Radiosity Network and $N$-Shield Attenuation Proof

Define **radiosity** $J_i$ ($\text{W/m}^2$) as total radiant flux leaving opaque, gray, diffuse surface $i$ (emission plus reflection):

$$J_i = \varepsilon_i E_{bi} + \rho_i G_i = \varepsilon_i E_{bi} + (1 - \varepsilon_i) G_i.$$

The net radiative heat rate leaving surface $i$ is $q_i = A_i(J_i - G_i)$. Solving the radiosity definition for irradiation $G_i = \frac{J_i - \varepsilon_i E_{bi}}{1 - \varepsilon_i}$ and substituting into $q_i$ eliminates $G_i$ completely:

$$q_i = A_i\left(J_i - \frac{J_i - \varepsilon_i E_{bi}}{1 - \varepsilon_i}\right) = \frac{E_{bi} - J_i}{\frac{1 - \varepsilon_i}{\varepsilon_i A_i}} = \frac{E_{bi} - J_i}{R_{\text{surf},i}}, \qquad R_{\text{surf},i} = \frac{1 - \varepsilon_i}{\varepsilon_i A_i}.$$

Meanwhile, the net radiative exchange between nodes $i$ and $j$ across transparent space uses reciprocity ($A_i F_{ij} = A_j F_{ji}$):

$$q_{ij} = A_i F_{ij} J_i - A_j F_{ji} J_j = \frac{J_i - J_j}{\frac{1}{A_i F_{ij}}} = \frac{J_i - J_j}{R_{\text{space},ij}}, \qquad R_{\text{space},ij} = \frac{1}{A_i F_{ij}}.$$

This **Oppenheim radiosity network** maps any $N$-surface gray diffuse enclosure onto an exact linear resistor circuit with potential nodes $E_{bi}$ and $J_i$ obeying Kirchhoff current conservation $q_i = \sum_{j=1}^N q_{ij}$. An adiabatic **reradiating surface** ($q_r = 0$) draws zero current through $R_{\text{surf},r}$, forcing $E_{br} = J_r$ regardless of its emissivity $\varepsilon_r$.

For a two-surface closed enclosure ($q_1 = -q_2 = q_{12}$), summing the three series resistances gives:

$$q_{12} = \frac{\sigma(T_1^4 - T_2^4)}{\frac{1 - \varepsilon_1}{\varepsilon_1 A_1} + \frac{1}{A_1 F_{12}} + \frac{1 - \varepsilon_2}{\varepsilon_2 A_2}}.$$

Between two infinite parallel plates ($A_1 = A_2 = A$, $F_{12} = 1$), the unshielded dimensionless resistance is $R''_0 = \frac{1}{\varepsilon_1} + \frac{1}{\varepsilon_2} - 1$. Inserting $N$ thin, floating double-sided **radiation shields** of emissivity $\varepsilon_s$ inserts $N$ pairs of surface resistances ($2(1 - \varepsilon_s)/\varepsilon_s$) plus $N$ additional unit space resistances in series:

$$R''_{\text{tot},N} = \frac{1}{\varepsilon_1} + \frac{1}{\varepsilon_2} - 1 + N\left(\frac{2}{\varepsilon_s} - 1\right) \implies q''_{12,N} = \frac{\sigma(T_1^4 - T_2^4)}{\frac{1}{\varepsilon_1} + \frac{1}{\varepsilon_2} - 1 + N\left(\frac{2}{\varepsilon_s} - 1\right)}.$$

When all emissivities are equal ($\varepsilon_1 = \varepsilon_2 = \varepsilon_s = \varepsilon$), $R''_{\text{tot},N} = (N + 1)(2/\varepsilon - 1)$, proving the exact **$N$-shield attenuation factor**:

$$\frac{q''_{12,N}}{q''_{12,0}} = \frac{1}{N + 1},$$

and using low-emissivity metallic shields ($\varepsilon_s \ll \varepsilon_1, \varepsilon_2$) multiplies attenuation far beyond $1/(N + 1)$ by adding $2/\varepsilon_s - 1 \gg 1$ per shield.

## 3. Quantitative Scaling and Regime Comparison

| Radiative Configuration | Resistance / Formula | Key Scaling | Limiting Behavior | Engineering Application |
| --- | --- | --- | --- | --- |
| Blackbody cavity ($\varepsilon = 1$) | $E_b = \sigma T^4$, $\lambda_{\max} T = 2897.8\,\mu\text{m}\cdot\text{K}$ | $R_{\text{surf}} = 0$, $J_i = E_{bi}$ | Peak shifts into visible near $5800\text{ K}$ | Furnace calibration; solar vs. IR bands |
| Small convex body in large room ($A_1 / A_2 \to 0$) | $q_{12} = \varepsilon_1 A_1 \sigma(T_1^4 - T_2^4)$ | Independent of $\varepsilon_2$ | Surroundings act as blackbody ($R_{\text{surf},2} \to 0$) | Linearized $h_{\text{rad}} = \varepsilon_1 \sigma(T_1 + T_2)(T_1^2 + T_2^2)$ |
| Infinite parallel gray plates | $q''_{12} = \frac{\sigma(T_1^4 - T_2^4)}{1/\varepsilon_1 + 1/\varepsilon_2 - 1}$ | $F_{12} = 1$, symmetric $A$ | Drops linearly with $\varepsilon$ when $\varepsilon \ll 1$ | Vacuum furnace liners and planar gaps |
| Concentric spheres / cylinders | $q_{12} = \frac{A_1 \sigma(T_1^4 - T_2^4)}{\frac{1}{\varepsilon_1} + \frac{1-\varepsilon_2}{\varepsilon_2}(A_1/A_2)}$ | Weighted by $A_1 / A_2$ | Sensitive to $\varepsilon_2$ only when $A_1/A_2 \sim 1$ | Cryogenic dewar annular insulation |
| $N$ parallel gray shields ($\varepsilon_s$) | $R''_{\text{tot}} = R''_0 + N(2/\varepsilon_s - 1)$ | $1/(N + 1)$ if $\varepsilon_s = \varepsilon_{1,2}$ | Multi-layer foil cuts $q''$ by $100\times$+ | Multi-layer insulation (MLI) blankets |
| Spectrally selective surface | $\alpha_{\text{solar}} \neq \varepsilon_{\text{IR}}$ | Violates gray $\alpha = \varepsilon$ | High $\alpha_{\text{sol}} / \varepsilon_{\text{IR}}$ raises equilibrium $T$ | Solar collectors vs. daytime radiative coolers |

## 4. Worked Example: Two-Plate Enclosure and Low-Emissivity Shield

Consider two large parallel gray diffuse plates ($A = 1.00\text{ m}^2$, $F_{12} = 1$) at $T_1 = 800.0\text{ K}$ ($\varepsilon_1 = 0.400$) and $T_2 = 400.0\text{ K}$ ($\varepsilon_2 = 0.600$) in vacuum:
- Blackbody powers: $E_{b1} = 5.67037 \times 10^{-8}(800^4) = 23{,}225.8\text{ W/m}^2$ and $E_{b2} = 5.67037 \times 10^{-8}(400^4) = 1451.6\text{ W/m}^2$.
- Bare radiative heat flux: $q''_{12} = \frac{23{,}225.8 - 1451.6}{1/0.400 + 1/0.600 - 1} = \frac{21{,}774.2}{3.1667} = 6876.1\text{ W/m}^2$.
- Inserting one thin double-sided radiation shield ($\varepsilon_s = 0.100$ on both faces) inserts resistance $2/\varepsilon_s - 1 = 19.0$, raising total dimensionless resistance to $3.1667 + 19.0 = 22.1667$ and slashing flux by $85.7\%$ to $q''_{12,\text{shield}} = 21{,}774.2 / 22.1667 = 982.3\text{ W/m}^2$.
- Equilibrium shield temperature: across gap 2 (shield to plate 2), resistance is $R''_{s2} = \frac{1 - 0.100}{0.100} + 1 + \frac{1 - 0.600}{0.600} = 10.6667$, so $E_{bs} = E_{b2} + q''_{12,\text{shield}} R''_{s2} = 1451.6 + 982.3(10.6667) = 11{,}929.4\text{ W/m}^2$, giving $T_s = (11{,}929.4 / \sigma)^{1/4} = 677.3\text{ K}$.

## 5. Model Breakdown and Experimental Confounders

- **Non-gray spectral selectivity ($\alpha_\lambda \neq \text{const}$):** When short-wavelength solar irradiation ($\lambda_{\max} \approx 0.5\,\mu\text{m}$) strikes a surface emitting in the thermal infrared ($\lambda_{\max} \approx 10\,\mu\text{m}$), setting $\alpha = \varepsilon$ fails dramatically; white paint ($\alpha_{\text{solar}} \approx 0.15, \varepsilon_{\text{IR}} \approx 0.90$) stays cool while black chrome ($\alpha_{\text{solar}} \approx 0.95, \varepsilon_{\text{IR}} \approx 0.10$) runs hot.
- **Participating gas absorption bands ($\text{H}_2\text{O}, \text{CO}_2$, soot):** Combustion gases emit and absorb strongly in discrete vibrational–rotational infrared bands, adding volumetric attenuation ($e^{-\kappa_\lambda s}$) and invalidating transparent space resistances $1/(A_i F_{ij})$.
- **Specular reflection and directional emissivity:** Polished metals exhibit mirror-like (specular) reflections and sharp grazing-angle emissivity spikes (Fresnel optics), invalidating Lambertian diffuse view-factor algebra inside polished cavities.
- **Finite-zone non-isothermality and non-uniform radiosity:** Representing a large wall as a single node assumes uniform $T_i$ and uniform $J_i$; strong spatial gradients near corners require subdividing surfaces into fine radiosity patches.
- **Parasitic gas conduction and support struts in MLI shields:** In practical vacuum shields, residual gas pressure above $\sim 0.1\text{ Pa}$ or metallic spacers conducting heat across layers shunt the radiative resistance network, preventing theoretical $(N + 1)^{-1}$ attenuation.

All surface temperatures, emissivities, and enclosure geometries above are synthetic pedagogical models without aerospace thermal-vacuum qualification or laser/optical safety claims.
