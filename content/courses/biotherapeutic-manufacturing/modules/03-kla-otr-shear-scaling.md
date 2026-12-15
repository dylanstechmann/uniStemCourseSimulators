# Gas–Liquid Mass Transfer ($k_La$), Oxygen Transfer Rate (OTR), and Hydrodynamic Shear Scaling

**Course:** Biotherapeutic Manufacturing (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or physical facility commissioning claims.

## 1. Oxygen Transfer Rate (OTR) vs. Oxygen Uptake Rate (OUR)

Because dissolved oxygen solubility in aqueous culture media at $37\,^\circ\text{C}$ under air is low ($C^* \approx 0.20\text{–}0.22\text{ mmol/L}$), continuous sparging and agitation are required to prevent hypoxia. Across the gas–liquid film, the volumetric oxygen transfer rate (OTR) is proportional to the volumetric mass-transfer coefficient $k_La$ [$\text{h}^{-1}$] and concentration driving force $(C^* - C_L)$:

$$\text{OTR} = k_La\,(C^* - C_L) \quad [\text{mmol}/(\text{L}\cdot\text{h})].$$

At quasi-steady dissolved oxygen concentration $C_L$, OTR must match the cellular oxygen uptake rate $\text{OUR} = q_{O_2}\,X_v$, where $q_{O_2}$ is specific oxygen consumption (e.g., $\text{pmol}/(\text{cell}\cdot\text{h}) = \text{mmol}/(10^9\text{ cells}\cdot\text{h})$). Setting $\text{OTR} = \text{OUR}$ yields the minimum required mass-transfer coefficient:

$$k_La_{\min} = \frac{q_{O_2}\,X_v}{C^* - C_L}.$$

## 2. Van't Riet $k_La$ Correlation and Impeller Power Scaling

In turbulent stirred bioreactors, empirical Van't Riet correlations relate $k_La$ to gassed power input per liquid volume $(P_g/V)$ and superficial gas velocity $v_s = Q_g / A_{\text{tank}}$:

$$k_La = K\,\left(\frac{P_g}{V}\right)^{\alpha}\,v_s^{\beta},$$

with typical exponents $\alpha \approx 0.40\text{–}0.70$ and $\beta \approx 0.40\text{–}0.60$. Ungassed impeller power in the fully turbulent regime obeys $P = N_p\,\rho\,N^3\,D_i^5$, where $N_p$ is the impeller power number, $N$ is rotational speed [$\text{s}^{-1}$], and $D_i$ is impeller diameter.

## 3. Kolmogorov Microscale and Geometric Scale-Up Conflicts

Mammalian cells lack rigid cell walls and suffer hydrodynamic membrane damage when turbulent eddies shrink toward cell diameters ($12\text{–}20\,\mu\text{m}$). Energy dissipation per unit mass $\varepsilon = P_g / (\rho V)$ [$\text{m}^2/\text{s}^3$] sets the smallest viscous Kolmogorov eddy length scale $\eta$:

$$\eta = \left(\frac{\nu^3}{\varepsilon}\right)^{1/4}, \qquad \nu = \frac{\mu}{\rho}.$$

Safe operation generally maintains $\eta$ well above the cell diameter (typically $> 30\text{–}50\,\mu\text{m}$). Meanwhile, maximum local shear around impeller blades scales with impeller tip speed $v_{\text{tip}} = \pi N D_i$. Under geometric similarity ($V \propto D_i^3$), scaling from diameter $D_1$ to $D_2 = s D_1$ creates an unavoidable multi-criteria conflict:
- **Constant $P/V$:** Requires $N^3 D_i^2 = \text{const}$, so $N \propto s^{-2/3}$, causing $v_{\text{tip}} \propto s^{1/3}$ to **increase** and raising local tip shear at large scale.
- **Constant $v_{\text{tip}}$:** Requires $N \propto s^{-1}$, causing $P/V \propto N^3 D_i^2 \propto s^{-1}$ to **drop** inversely with scale, degrading $k_La$ and lengthening mixing time $\theta_{\text{mix}}$.
- **Constant $\text{Re}$:** Requires $N \propto s^{-2}$, dropping $P/V \propto s^{-4}$, which is practically unusable for oxygen delivery at production scale.

## 4. Worked Example: Synthetic $k_La$ and Kolmogorov Eddy Scale

Consider a synthetic mammalian culture at $X_v = 20.0 \times 10^6\text{ cells/mL}$ with $q_{O_2} = 0.300\text{ pmol}/(\text{cell}\cdot\text{h})$, saturation $C^* = 0.210\text{ mmol/L}$, and target dissolved oxygen $C_L = 0.060\text{ mmol/L}$. Liquid properties are $\rho = 1005\text{ kg/m}^3$ and $\mu = 1.15 \times 10^{-3}\text{ Pa}\cdot\text{s}$, with gassed power density $P_g/V = 60.0\text{ W/m}^3$:

1. **OUR and required $k_La$:** $\text{OUR} = 0.300 \times 20.0 = 6.00\text{ mmol}/(\text{L}\cdot\text{h})$, requiring $k_La = \frac{6.00}{0.210 - 0.060} = 40.0\text{ h}^{-1}$.
2. **Kolmogorov eddy length:** $\nu = \frac{1.15\times 10^{-3}}{1005} = 1.144 \times 10^{-6}\text{ m}^2/\text{s}$ and $\varepsilon = \frac{60.0}{1005} = 0.05970\text{ m}^2/\text{s}^3$, so:
   $$\eta = \left(\frac{(1.144\times 10^{-6})^3}{0.05970}\right)^{1/4} = 7.08 \times 10^{-5}\text{ m} = 70.8\,\mu\text{m},$$
   safely larger than typical mammalian cell diameters.

## 5. Model Assumptions and Scope Boundaries

Isotropic turbulence scaling uses average volume dissipation $\varepsilon$, whereas local energy dissipation near impeller blade tips can exceed tank-average $\varepsilon$ by an order of magnitude; bubble-bursting shear at the gas headspace also requires surfactant protection in physical media. All quantities are synthetic engineering approximations, not plant vessel design certifications.
