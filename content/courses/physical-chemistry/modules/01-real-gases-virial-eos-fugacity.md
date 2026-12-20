# Real Gases, Virial and Cubic Equations of State, and Fugacity

**Course:** Physical Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational plant, clinical, or regulatory claims.

## 1. Deviations from Ideality and the Compressibility Factor

At moderate-to-high pressures or low temperatures, finite molecular volumes and intermolecular attractions invalidate the ideal-gas equation of state $P V_m = R T$. We quantify departures from ideality using the dimensionless **compressibility factor**:

$$Z = \frac{P V_m}{R T} = \frac{V_m}{V_m^{\text{id}}}.$$

When $Z < 1$, attractive London dispersion, dipole–dipole, or induction forces pull molecules closer together than predicted for point particles, reducing wall-collision momentum flux and lowering $P V_m / (R T)$ below unity. When $Z > 1$, short-range Pauli repulsive cores exclude accessible free volume, stiffening the fluid against compression and driving $P V_m / (R T) > 1$.

Expanding $Z$ systematically in powers of molar density $\rho_m = 1/V_m$ or pressure $P$ generates the Kamerlingh Onnes **virial equations of state**:

$$Z = 1 + \frac{B(T)}{V_m} + \frac{C(T)}{V_m^2} + \frac{D(T)}{V_m^3} + \cdots = 1 + B'(T)P + C'(T)P^2 + \cdots,$$

where $B(T)$ (second virial coefficient) encodes pairwise molecular interactions, $C(T)$ (third virial coefficient) encodes simultaneous three-body encounters, and $B'(T) = B(T)/(RT)$. At the **Boyle temperature** $T_B$, attractive and repulsive contributions to pairwise encounters cancel exactly so that $B(T_B) = 0$ and the initial isothermal slope $(\partial Z / \partial P)_T|_{P\to 0} = 0$. Near $T_B$, a real gas tracks ideal behavior across a remarkably wide low-pressure window because leading nonideality enters only at $\mathcal{O}(P^2)$.

## 2. Cubic Equations of State and Corresponding States

Two-parameter cubic equations capture both excluded-volume repulsion ($b$) and mean-field pairwise attraction ($a$) across gas, supercritical, and qualitative liquid branches:

$$P = \frac{R T}{V_m - b} - \frac{a}{V_m^2} \quad (\text{van der Waals}), \qquad P = \frac{R T}{V_m - b} - \frac{a}{\sqrt{T}\,V_m(V_m + b)} \quad (\text{Redlich–Kwong}).$$

Introducing reduced coordinates $T_r = T / T_c$, $P_r = P / P_c$, and $V_r = V_m / V_{m,c}$ eliminates substance-specific constants $(a, b)$ from the van der Waals equation, producing a universal reduced equation of state:

$$P_r = \frac{8 T_r}{3 V_r - 1} - \frac{3}{V_r^2}.$$

This motivates the two-parameter **principle of corresponding states**, asserting that structurally simple nonpolar fluids sharing equal $(T_r, P_r)$ exhibit nearly identical compressibility factors $Z(T_r, P_r)$. For nonspherical or weakly polar fluids, Pitzer's **acentric factor** $\omega = -1 - \log_{10} P_r^{\text{sat}}(T_r = 0.7)$ introduces a third parameter capturing departure from spherical Lennard–Jones symmetry.

## 3. First-Principles Derivation: Virial Inversion, Boyle Temperature, Fugacity Integral, and Joule–Thomson Inversion

### 3.1 Density-to-Pressure Virial Conversion

To express the density virial expansion $Z = 1 + B/V_m + C/V_m^2 + \mathcal{O}(V_m^{-3})$ in powers of pressure $P$, invert $P V_m = R T Z$ iteratively for $1/V_m$:

$$\frac{1}{V_m} = \frac{P}{R T Z} = \frac{P}{R T}\left(1 + \frac{B}{V_m} + \mathcal{O}\!\left(V_m^{-2}\right)\right)^{-1} = \frac{P}{R T}\left(1 - \frac{B P}{R T} + \mathcal{O}\!\left(P^2\right)\right).$$

Substituting this expansion back into $Z = 1 + B/V_m + C/V_m^2 + \cdots$ and collecting terms through $\mathcal{O}(P^2)$ gives:

$$Z = 1 + \frac{B}{R T}\,P + \frac{C - B^2}{(R T)^2}\,P^2 + \mathcal{O}\!\left(P^3\right),$$

identifying the exact mapping between pressure-series and density-series virial coefficients:

$$B'(T) = \frac{B(T)}{R T}, \qquad C'(T) = \frac{C(T) - B(T)^2}{(R T)^2}.$$

Consequently, even if three-body collisions vanish ($C = 0$), the pressure series retains a nonzero quadratic term $-B^2 P^2 / (R T)^2$.

### 3.2 van der Waals Virial Expansion, Boyle Temperature, and Critical Inflection

Factor $V_m$ from the denominator of the van der Waals equation and apply the geometric series $(1 - u)^{-1} = 1 + u + u^2 + \cdots$ for $u = b/V_m < 1$:

$$Z_{\text{vdW}} = \frac{P V_m}{R T} = \frac{1}{1 - b/V_m} - \frac{a}{R T V_m} = 1 + \left(b - \frac{a}{R T}\right)\frac{1}{V_m} + \frac{b^2}{V_m^2} + \frac{b^3}{V_m^3} + \cdots.$$

Matching powers of $1/V_m$ yields exact van der Waals virial coefficients $B_{\text{vdW}}(T) = b - a/(R T)$ and $C_{\text{vdW}} = b^2$. Setting $B_{\text{vdW}}(T_B) = 0$ immediately gives the **Boyle temperature**:

$$T_B = \frac{a}{R b}.$$

At the critical isotherm $T = T_c$, the liquid–vapor spinodal loop shrinks to a single horizontal inflection point obeying $(\partial P / \partial V_m)_{T_c} = 0$ and $(\partial^2 P / \partial V_m^2)_{T_c} = 0$:

$$-\frac{R T_c}{(V_{m,c} - b)^2} + \frac{2a}{V_{m,c}^3} = 0, \qquad \frac{2 R T_c}{(V_{m,c} - b)^3} - \frac{6a}{V_{m,c}^4} = 0.$$

Dividing the second equation by the first eliminates $R T_c$ and $a$, leaving $\frac{2}{V_{m,c} - b} = \frac{3}{V_{m,c}} \implies V_{m,c} = 3b$. Substituting $V_{m,c} = 3b$ back into the first derivative and the equation of state yields:

$$V_{m,c} = 3b, \qquad T_c = \frac{8a}{27 R b} = \frac{8}{27}\,T_B, \qquad P_c = \frac{a}{27 b^2}, \qquad Z_c = \frac{P_c V_{m,c}}{R T_c} = \frac{3}{8} = 0.375.$$

### 3.3 Exact Fugacity Coefficient Integral and van der Waals Closed Form

To preserve the ideal-gas logarithmic chemical potential $\mu(T, P) = \mu^\circ(T) + R T \ln(f / P^\circ)$ for real gases, G. N. Lewis defined **fugacity** $f = \phi P$ with boundary condition $\lim_{P\to 0}\phi(T, P) = 1$. Subtracting the ideal-gas isothermal pressure derivative $(\partial \mu^{\text{id}}/\partial P)_T = R T / P$ from the exact real-gas relation $(\partial \mu/\partial P)_T = V_m$ gives:

$$\left(\frac{\partial (\mu - \mu^{\text{id}})}{\partial P}\right)_T = V_m - \frac{R T}{P} = \frac{R T}{P}\,(Z - 1).$$

Since $\mu - \mu^{\text{id}} = R T \ln(f / P) = R T \ln\phi$ and $\ln\phi \to 0$ as $P \to 0$, integrating from $P' = 0$ to $P$ proves the exact **fugacity coefficient integral**:

$$\ln\phi(T, P) = \int_0^P \frac{Z(T, P') - 1}{P'}\,dP'.$$

In the truncated pressure-virial regime $Z = 1 + B'(T)P + C'(T)P^2$, direct integration yields $\ln\phi = B'(T)P + \frac{1}{2} C'(T) P^2$; keeping only the leading pairwise term gives $\phi \approx \exp\!\left(B(T) P / (R T)\right)$. To integrate the full van der Waals equation without pressure truncation, change variables via $d(P V_m) = R T\,dZ \implies dP/P = dZ/Z - dV_m/V_m$:

$$\frac{Z - 1}{P}\,dP = dZ - \frac{dZ}{Z} - \left(\frac{P}{R T} - \frac{1}{V_m}\right)dV_m = dZ - d\ln Z + d\ln\!\left(\frac{V_m}{V_m - b}\right) - d\!\left(\frac{a}{R T V_m}\right).$$

Integrating from the ideal limit ($V_m \to \infty$, $Z \to 1$) to finite molar volume $V_m$ and noting $Z(V_m - b)/V_m = Z - b P/(R T)$ establishes the exact cubic fugacity expression:

$$\ln\phi_{\text{vdW}}(T, V_m) = (Z - 1) - \ln\!\left(Z - \frac{b P}{R T}\right) - \frac{a}{R T V_m}.$$

### 3.4 van der Waals Joule–Thomson Inversion Curve and Inversion Pressure

Isenthalpic throttling cools a real gas when $\mu_{\text{JT}} = \frac{V_m}{C_{P,m}}(\alpha T - 1) > 0$, where $\alpha = \frac{1}{V_m}(\partial V_m/\partial T)_P$. The **inversion boundary** ($\mu_{\text{JT}} = 0$) satisfies $T(\partial V_m/\partial T)_P = V_m$, equivalently $(\partial Z/\partial T)_P = 0$. Implicitly differentiating the van der Waals equation at constant $P$:

$$0 = \frac{R}{V_m - b} + \left[-\frac{R T}{(V_m - b)^2} + \frac{2a}{V_m^3}\right]\left(\frac{\partial V_m}{\partial T}\right)_P.$$

Multiplying by $T$ and substituting $T(\partial V_m/\partial T)_P = V_m$ yields:

$$\frac{R T}{V_m - b} = \frac{R T V_m}{(V_m - b)^2} - \frac{2a}{V_m^2} \implies \frac{2a}{V_m^2} = \frac{R T b}{(V_m - b)^2} \implies T_{\text{inv}}(V_m) = \frac{2a}{R b}\left(1 - \frac{b}{V_m}\right)^2.$$

In the zero-pressure limit ($V_m \to \infty$), this gives the maximum inversion temperature $T_{\text{inv},\max} = \frac{2a}{R b} = 2 T_B = \frac{27}{4} T_c = 6.75\,T_c$. Defining the dimensionless ratio $u = \sqrt{T / (2 T_B)} = 1 - b/V_m \in [1/3, 1]$, we substitute $b/V_m = 1 - u$ and $R T = (2a/b)u^2$ back into the van der Waals pressure to obtain the closed-form **Joule–Thomson inversion pressure**:

$$P_{\text{inv}}(T) = \frac{a}{b^2}\,(1 - u)\,(3u - 1) = \frac{a}{b^2}\left(4u - 3u^2 - 1\right), \qquad u = \sqrt{\frac{R b T}{2 a}} = \sqrt{\frac{T}{2 T_B}}.$$

Differentiating with respect to $u$ locates the apex of the inversion dome at $u = 2/3$ ($T = 3 T_c = \frac{8}{9} T_B$), where the maximum inversion pressure reaches $P_{\text{inv},\max} = \frac{a}{3 b^2} = 9 P_c$. In reduced units ($P_r = P/P_c$, $T_r = T/T_c$), the universal inversion parabola is $P_{r,\text{inv}} = 24\sqrt{3 T_r} - 12 T_r - 27$, crossing $P_r = 0$ at $T_r = 0.75$ (lower inversion temperature) and $T_r = 6.75$ (upper inversion temperature).

## 4. Quantitative Scaling and Regime Comparison

| Regime | Dimensionless criterion | Dominant physics | Governing $Z$ and $\ln\phi$ scaling | Typical accuracy & failure mode |
| --- | --- | --- | --- | --- |
| Ideal dilute gas | $P_r \ll 0.05$, $T_r \gtrsim 1$ | Kinetic translation; negligible collisions | $Z = 1$, $\phi = 1$ | $< 1\%$ error; fails as $b/V_m$ or $a/(RTV_m)$ exceeds $0.01$ |
| Moderate attractive virial | $T < T_B$, $P_r \lesssim 0.5$ | Pairwise dispersion / dipole attraction | $Z = 1 + B(T)P/(RT) < 1$, $\phi < 1$ | $\sim 1\text{–}3\%$ error; omits $C(T)/V_m^2$ three-body clusters |
| Boyle window | $T \approx T_B$, $P_r \lesssim 1$ | Pairwise attraction balances core repulsion | $B(T_B) = 0$; $Z = 1 + C'(T_B)P^2$ | Ideal-like initial slope; quadratic repulsion emerges at high $P$ |
| High-$T$ repulsive gas | $T > T_B$ (e.g., $\text{H}_2$, He at $300\text{ K}$) | Hard-core excluded volume ($b$) | $B(T) > 0$, $Z > 1$, $\phi > 1$ | Gas warms on throttling when $T > 2 T_B$ ($\mu_{\text{JT}} < 0$) |
| Near-critical fluid | $|T_r - 1| \lesssim 0.1$, $P_r \approx 1$ | Diverging correlation length & compressibility | Cubic inflection predicts $Z_c = 0.375$ | Mean-field cubic overpredicts real $Z_c \approx 0.27\text{–}0.29$ |
| Dense supercritical / liquid | $b/V_m \gtrsim 0.3$, $P_r \gg 1$ | Packing & multi-body correlations | Full cubic $\ln\phi_{\text{vdW}}$ or multi-term EOS | Truncated pressure virial diverges; requires density-based EOS |

## 5. Worked Example: Synthetic Virial Gas Compressibility, Fugacity, and Inversion Dome

Consider a synthetic nonpolar gas at $T = 320.0\text{ K}$ and $P = 18.0\text{ bar} = 1.80 \times 10^6\text{ Pa}$ modeled with van der Waals parameters $a = 0.420\text{ Pa}\cdot\text{m}^6/\text{mol}^2$ and $b = 4.80 \times 10^{-5}\text{ m}^3/\text{mol}$:

1. **Second virial coefficient:**
   $$B(T) = b - \frac{a}{R T} = 4.80 \times 10^{-5} - \frac{0.420}{8.31446 \times 320.0} = 4.80 \times 10^{-5} - 1.5786 \times 10^{-4} = -1.0986 \times 10^{-4}\text{ m}^3/\text{mol}.$$
2. **Compressibility factor (virial truncation):**
   $$Z = 1 + \frac{B P}{R T} = 1 + \frac{(-1.0986 \times 10^{-4})(1.80 \times 10^6)}{8.31446 \times 320.0} = 1 - 0.07432 = 0.9257.$$
3. **Fugacity coefficient and fugacity:**
   $$\phi = \exp(-0.07432) = 0.9284, \qquad f = \phi P = 0.9284 \times 18.0 = 16.71\text{ bar}.$$
4. **Boyle temperature, critical point, and inversion apex:**
   $$T_B = \frac{a}{R b} = \frac{0.420}{8.31446 \times 4.80 \times 10^{-5}} = 1052.4\text{ K}, \qquad T_c = \frac{8}{27}\,T_B = 311.8\text{ K},$$
   $$P_c = \frac{a}{27 b^2} = 6.752\text{ MPa}, \qquad T_{\text{inv},\max} = 2 T_B = 2104.8\text{ K}, \qquad P_{\text{inv},\max} = 9 P_c = 60.76\text{ MPa}.$$

## 6. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Experimental Confounders

1. **Single-point $(a, b)$ non-identifiability:** Measuring $Z$ at a single $(T_0, P_0)$ fixes only the combination $B(T_0) = b - a/(R T_0)$, confounding repulsive excluded volume $b$ with attractive parameter $a$. Resolving $(a, b)$ requires isothermal $Z(P)$ sweeps across multiple temperatures to separate the high-$T$ intercept $b$ from the $1/T$ slope $-a/R$.
2. **Critical-point mean-field error:** Classical cubic equations assume spatially uniform density fluctuations, forcing classical critical exponents ($\beta = 1/2$, $\delta = 3$) and $Z_c = 0.375$ (van der Waals) or $Z_c = 0.333$ (Redlich–Kwong), whereas experimental nonpolar fluids cluster near $Z_c \approx 0.27\text{–}0.29$ with non-classical Ising exponents ($\beta \approx 0.326$).
3. **Adsorption and trace-moisture confounders:** In low-pressure Burnett or piezometric virial measurements, wall adsorption of polar impurities artificially depresses apparent $P V_m$ as $P \to 0$, biasing fitted $B(T)$ too negative and distorting extrapolated fugacity coefficients.
4. **Association and quantum diffraction:** Strongly hydrogen-bonded vapors (e.g., carboxylic acid dimers) exhibit anomalously negative $B(T)$ poorly described by pair Lennard–Jones potentials, while light gases ($\text{H}_2$, He) below $50\text{ K}$ require Wigner–Kirkwood $\hbar^2$-order quantum corrections to $B(T)$.

### 6.2 Scope Boundaries

All gases and numerical parameters above are synthetic instructional models. No high-pressure industrial process engineering, pipeline commissioning, cryogenic liquefaction operations, or clinical gas-delivery claims are represented.
