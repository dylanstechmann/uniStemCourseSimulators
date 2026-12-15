# Neutron Activation Kinetics, Burnup Correction, and Shutdown Decay Inventory

**Course:** Nuclear Thermal-Hydraulics, Shielding & Fuel Materials (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no reactor licensing, operational startup, or regulatory qualification claims.

## 1. Activation ODE with Daughter Burnup Correction

Structural alloys, coolant impurities, and shielding steel exposed to core neutron flux $\phi$ accumulate radioactive activation products via $(n,\gamma)$, $(n,p)$, or $(n,\alpha)$ transmutation. When a stable parent nuclide of nearly constant number density $N_0$ activates at rate $R_0 = N_0 \sigma_{\text{act}} \phi$ ($\text{cm}^{-3}\cdot\text{s}^{-1}$) into a daughter nuclide with decay constant $\lambda_a$ and secondary neutron absorption cross section $\sigma_{a,2}$, the daughter concentration $N_a(t)$ evolves as:

$$\frac{dN_a}{dt} = R_0 - \left(\lambda_a + \sigma_{a,2}\phi\right) N_a = R_0 - \lambda_{\text{eff}} N_a.$$

Integrating from $N_a(0) = 0$ over irradiation duration $t_{\text{irr}}$ gives the end-of-irradiation specific activity $A(t_{\text{irr}}) = \lambda_a N_a(t_{\text{irr}})$ ($\text{Bq/cm}^3$):

$$A(t_{\text{irr}}) = \frac{\lambda_a R_0}{\lambda_{\text{eff}}}\left(1 - e^{-\lambda_{\text{eff}} t_{\text{irr}}}\right), \qquad \lambda_{\text{eff}} = \lambda_a + \sigma_{a,2}\phi.$$

When daughter neutron burnup is negligible ($\sigma_{a,2}\phi \ll \lambda_a$), asymptotic saturation activity ($t_{\text{irr}} \gg 1/\lambda_a$) equals the production rate $R_0$ and scales linearly with flux $\phi$. However, when $\sigma_{a,2}\phi$ competes with $\lambda_a$, daughter destruction depresses saturation activity below $R_0$ by the factor $\lambda_a / (\lambda_a + \sigma_{a,2}\phi)$ and accelerates approach to equilibrium.

## 2. Post-Shutdown Decay Cooling and Multi-Isotope Decay Power

Once neutron irradiation ceases ($\phi = 0$), burnup stops and each activation product decays independently over cooling time $t_c$:

$$A_k(t_{\text{irr}} + t_c) = A_k(t_{\text{irr}})\,e^{-\lambda_{a,k} t_c}, \qquad P_{\text{act}}(t_c) = \sum_k A_k(t_{\text{irr}} + t_c)\,\bar{E}_k,$$

where $\bar{E}_k$ is the average recoverable decay energy per disintegration ($1\text{ MeV} = 1.60218 \times 10^{-13}\text{ J}$). Short-lived isotopes (such as ${}^{56}\text{Mn}$ with $t_{1/2} \approx 2.58\text{ h}$ or ${}^{24}\text{Na}$) reach saturation rapidly during operation and dominate early shutdown activity, then vanish within days—leaving long-lived impurities such as ${}^{60}\text{Co}$ ($t_{1/2} \approx 5.27\text{ yr}$, formed from trace ${}^{59}\text{Co}$) to govern multi-year structural gamma fields. Consequently, specifying ultra-low cobalt steels is a primary materials-engineering lever for shutdown gamma reduction.

## 3. Worked Example: Synthetic Burnup-Corrected Activation and Cooling Power

Consider a synthetic structural alloy containing $N_0 = 8.00 \times 10^{20}\text{ cm}^{-3}$ target atoms with $\sigma_{\text{act}} = 4.00 \times 10^{-24}\text{ cm}^2$, irradiated at $\phi = 2.50 \times 10^{14}\text{ cm}^{-2}\cdot\text{s}^{-1}$ for $t_{\text{irr}} = 2.00 \times 10^7\text{ s}$. Suppose the daughter has $\lambda_a = 1.20 \times 10^{-7}\text{ s}^{-1}$ and $\sigma_{a,2} = 1.20 \times 10^{-22}\text{ cm}^2$:

1. **Production rate and effective removal constant:**
   $$R_0 = (8.00 \times 10^{20})(4.00 \times 10^{-24})(2.50 \times 10^{14}) = 8.00 \times 10^{11}\text{ cm}^{-3}\cdot\text{s}^{-1},$$
   $$\sigma_{a,2}\phi = (1.20 \times 10^{-22})(2.50 \times 10^{14}) = 3.00 \times 10^{-8}\text{ s}^{-1}, \qquad \lambda_{\text{eff}} = 1.50 \times 10^{-7}\text{ s}^{-1}.$$
2. **End-of-irradiation activity ($\lambda_{\text{eff}} t_{\text{irr}} = 3.000$):**
   $$A(t_{\text{irr}}) = \frac{1.20 \times 10^{-7}}{1.50 \times 10^{-7}}(8.00 \times 10^{11})(1 - e^{-3.000}) = (6.40 \times 10^{11})(0.95021) = 6.081 \times 10^{11}\text{ Bq/cm}^3.$$
3. **Cooling for $t_c = 1.00 \times 10^7\text{ s}$ ($\lambda_a t_c = 1.200$):**
   $$A(t_{\text{irr}} + t_c) = 6.081 \times 10^{11}\,e^{-1.200} = 1.832 \times 10^{11}\text{ Bq/cm}^3.$$
   At $\bar{E} = 1.50\text{ MeV} = 2.4033 \times 10^{-13}\text{ J/decay}$, volumetric decay heat is $P_{\text{act}} = 0.0440\text{ W/cm}^3$.

## 4. Assumptions and Boundaries

This single-group activation model assumes constant flux spectrum, negligible parent depletion ($\sigma_{\text{act}}\phi t_{\text{irr}} \ll 1$), and zero multi-step parent-daughter decay feeding. All cross sections and trace concentrations are synthetic teaching numbers, and human dose calculations or waste-disposal regulatory classifications are excluded.
