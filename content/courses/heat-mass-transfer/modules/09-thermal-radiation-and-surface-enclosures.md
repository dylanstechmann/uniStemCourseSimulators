# Thermal Radiation, View Factors, and Gray Diffuse Enclosure Networks

**Course:** Heat and Mass Transfer (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no aerospace thermal-vacuum qualification or laser/optical safety claims.

## 1. Blackbody Emission, Spectral Bands, and Surface Properties

Unlike conduction and convection, thermal radiation requires no intervening material medium and scales with the fourth power of absolute temperature. An ideal blackbody at temperature $T$ emits maximum hemispherical spectral power according to Planck's distribution, whose peak wavelength obeys **Wien's displacement law** ($\lambda_{\max} T = 2897.8\,\mu\text{m}\cdot\text{K}$) and whose total hemispherical emissive power obeys the **Stefan–Boltzmann law**:

$$E_b(T) = \sigma T^4, \qquad \sigma = 5.67037 \times 10^{-8}\text{ W}/(\text{m}^2\cdot\text{K}^4).$$

Integrating Planck's law from $0$ to $\lambda$ defines the blackbody band fraction $F_{0\to\lambda T}$, allowing exact evaluation of emission within finite wavelength windows $[\lambda_1, \lambda_2]$ as $F_{0\to\lambda_2 T} - F_{0\to\lambda_1 T}$. Real surfaces emit a fraction $\varepsilon = E / E_b$ of blackbody power and partition incident irradiation $G$ into reflected ($\rho G$), absorbed ($\alpha G$), and transmitted ($\tau G$) components ($\rho + \alpha + \tau = 1$). Under **Kirchhoff's law** for diffuse or spectral-directional equilibrium, $\varepsilon_\lambda = \alpha_\lambda$; for a **gray diffuse** surface (properties independent of wavelength and direction), $\varepsilon = \alpha$ globally.

## 2. View Factors and Algebraic Identities

For diffuse isothermal surfaces $i$ and $j$, the **view factor** $F_{ij}$ is the fraction of radiation leaving surface $i$ that directly strikes surface $j$. Geometry alone dictates two fundamental conservation laws:
1. **Reciprocity:** $A_i F_{ij} = A_j F_{ji}$.
2. **Summation (closed enclosure of $N$ surfaces):** $\sum_{j=1}^N F_{ij} = 1$, where concave surfaces have $F_{ii} > 0$ while flat or convex surfaces satisfy $F_{ii} = 0$.

These laws immediately yield analytical view factors without double area integration—for instance, a small convex body $1$ completely enclosed by a cavity $2$ satisfies $F_{11} = 0 \implies F_{12} = 1$ and $F_{21} = A_1 / A_2$, $F_{22} = 1 - A_1/A_2$.

## 3. Radiosity Networks and Radiation Shields

Defining **radiosity** $J_i = \varepsilon_i E_{bi} + (1 - \varepsilon_i) G_i$ as the total radiant flux leaving opaque diffuse surface $i$ converts enclosure energy balances into linear circuit networks:
- **Surface resistance** between $E_{bi}$ and $J_i$: $R_{\text{surf},i} = \frac{1 - \varepsilon_i}{\varepsilon_i A_i}$.
- **Space resistance** between $J_i$ and $J_j$: $R_{\text{space},ij} = \frac{1}{A_i F_{ij}}$.

For a two-surface closed enclosure ($F_{11} = F_{22} = 0$ or concentric cylinders/spheres with $F_{12} = 1$):

$$q_{12} = \frac{\sigma(T_1^4 - T_2^4)}{\frac{1 - \varepsilon_1}{\varepsilon_1 A_1} + \frac{1}{A_1 F_{12}} + \frac{1 - \varepsilon_2}{\varepsilon_2 A_2}}.$$

For two infinite parallel plates ($A_1 = A_2 = A$, $F_{12} = 1$), inserting $N$ low-emissivity radiation shields of emissivity $\varepsilon_s$ multiplies total resistance by $(N+1)$ when $\varepsilon_s = \varepsilon_1 = \varepsilon_2$, slashing radiative transfer by $(N+1)^{-1}$. An adiabatic **reradiating surface** ($q_r = 0$) floats at $E_{br} = J_r$ regardless of its emissivity.

## 4. Worked Example: Two-Plate Enclosure and Reradiating Shield

Consider two large parallel gray diffuse plates ($A = 1.00\text{ m}^2$, $F_{12} = 1$) at $T_1 = 800.0\text{ K}$ ($\varepsilon_1 = 0.400$) and $T_2 = 400.0\text{ K}$ ($\varepsilon_2 = 0.600$) in vacuum:
- Blackbody powers: $E_{b1} = 5.67037 \times 10^{-8}(800^4) = 23{,}225.8\text{ W/m}^2$, $E_{b2} = 5.67037 \times 10^{-8}(400^4) = 1451.6\text{ W/m}^2$.
- Bare radiative heat flux: $q''_{12} = \frac{23{,}225.8 - 1451.6}{1/0.400 + 1/0.600 - 1} = \frac{21{,}774.2}{3.1667} = 6876.1\text{ W/m}^2$.
- Inserting one thin double-sided radiation shield ($\varepsilon_s = 0.100$ on both faces) adds surface resistance $2(1 - 0.100)/0.100 = 18.0$ plus an extra unit space resistance, raising total denominator resistance to $3.1667 + 19.0 = 22.1667$ and cutting flux to $q''_{12,\text{shield}} = 982.3\text{ W/m}^2$ ($85.7\%$ reduction), with shield temperature $T_s = [(18{,}078.4 + 1451.6 \text{ adjusted})]^{1/4}$ found from equal flux across both gaps.

## 5. Model Assumptions and Scope Boundaries

Radiosity networks assume diffuse, gray, isothermal surface zones separated by a non-participating transparent medium (neglecting $\text{H}_2\text{O}/\text{CO}_2$ gas absorption bands and specular reflections). Synthetic pedagogical models only.
