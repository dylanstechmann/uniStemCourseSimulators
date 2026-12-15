# Energy-Tissue Coupling: SAR, Pennes Bioheat Steady-State, and Thermal Damage Integrals

**Course:** Biomedical Engineering Design (partial version 0.1.0; unreviewed and formative-only). **Status:** original quantitative design instruction; excludes clinical trials, regulatory submissions, and human dosing.

## 1. Electromagnetic Energy Deposition (SAR) and Skin Depth

When an electromagnetic sensor or inductive telemetry coil couples time-harmonic fields into a conductive medium of electrical conductivity $\sigma$ ($	ext{S/m}$) and mass density $\rho$ ($	ext{kg/m}^3$), Ohmic power dissipation per unit mass defines the Specific Absorption Rate ($	ext{SAR}$, in $\text{W/kg}$):

$$\text{SAR} = \frac{\sigma\,|E_0|^2}{2\,\rho},$$

where $|E_0|$ is peak electric-field amplitude ($	ext{V/m}$). In good-to-moderate conductive media where conduction current dominates displacement current ($\sigma \gg \omega \varepsilon$), field amplitude decays exponentially with depth at characteristic skin depth $\delta$:

$$\delta = \frac{1}{\sqrt{\pi\,f\,\mu_0\,\sigma}},$$

where $\mu_0 = 4\pi \times 10^{-7}\text{ H/m}$. Higher carrier frequencies shrink $\delta$, concentrating heating closer to the surface boundary.

## 2. Conceptual Pennes Bioheat Steady-State and Perfusion Length Scale

Pennes' continuum bioheat energy balance models volumetric heat conduction ($k_t \nabla^2 T$), volumetric electromagnetic deposition ($\rho\,\text{SAR}$), and microvascular convective perfusion cooling ($W_b = \omega_b\,\rho_b\,c_b$, in $\text{W}/(\text{m}^3\cdot\text{K})$):

$$\rho\,c_t\frac{\partial T}{\partial t} = k_t\,\nabla^2 T - W_b\,(T - T_{\text{ref}}) + \rho\,\text{SAR}.$$

In a uniform infinite-medium steady-state limit ($\nabla^2 T = 0$), perfusion strictly caps conceptual temperature elevation at:

$$\Delta T_{\text{ss}} = \frac{\rho\,\text{SAR}}{W_b}.$$

Balancing conduction against perfusion defines the characteristic thermal perfusion length scale $\lambda_b = \sqrt{k_t / W_b}$ (typically $8\text{–}15\text{ mm}$), over which localized boundary thermal perturbations decay exponentially.

## 3. Arrhenius Thermal Damage Integral $\Omega(t)$

Conceptual thermal-exposure thresholds are bounded via first-order chemical denaturation kinetics through the dimensionless Arrhenius integral $\Omega(t)$:

$$\Omega(t) = \int_0^t A\,\exp\left(-\frac{E_a}{R\,T(\tau)}\right) d\tau,$$

where $A$ is frequency factor ($	ext{s}^{-1}$), $E_a$ is activation energy ($	ext{J/mol}$), $R = 8.31446\text{ J}/(\text{mol}\cdot\text{K})$, and $T(\tau)$ is absolute temperature in Kelvin. For constant temperature exposure over $\Delta t$, $\Omega = A\,e^{-E_a/(R T)}\,\Delta t$.

## 4. Worked Example: Synthetic Phantom SAR, Bioheat Rise, and Skin Depth

Evaluate a conceptual tissue-simulating phantom ($\sigma = 0.80\text{ S/m}$, $\rho = 1050\text{ kg/m}^3$, $k_t = 0.50\text{ W}/(\text{m}\cdot\text{K})$, $W_b = 3600\text{ W}/(\text{m}^3\cdot\text{K})$) exposed to $E_0 = 100\text{ V/m}$ at $f = 100\text{ MHz}$:

1. **SAR and skin depth:**
   $$\text{SAR} = \frac{0.80 \times 100^2}{2 \times 1050} = 3.810\text{ W/kg}, \qquad \delta = \frac{1}{\sqrt{\pi(10^8)(4\pi\times 10^{-7})(0.80)}} = 0.05627\text{ m} = 56.27\text{ mm}.$$
2. **Perfusion length and steady-state rise:**
   $$\lambda_b = \sqrt{\frac{0.50}{3600}} = 0.01179\text{ m} = 11.79\text{ mm}, \qquad \Delta T_{\text{ss}} = \frac{1050 \times 3.810}{3600} = 1.111\text{ K}.$$

## 5. Model Assumptions and Scope Boundaries

Pennes' isotropic continuum sink term omits discrete vessel thermal equilibration and temperature-dependent vasodilation. The $\delta$ formula omits permittivity contributions when $\omega\varepsilon$ is comparable to $\sigma$. All calculations here are strictly conceptual phantom energy-balance bounds and exclude clinical hyperthermia protocols, patient exposure dosing, or regulatory SAR compliance testing.
