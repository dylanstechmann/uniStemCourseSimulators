# Irradiation Swelling, Irradiation Creep, and Embrittlement in Structural Alloys

**Course:** Nuclear Thermal-Hydraulics, Shielding & Fuel Materials (partial version 0.3.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no reactor licensing, operational startup, or regulatory qualification claims.

## 1. Macroscopic Consequences of Point-Defect Fluxes in Structural Alloys

Surviving point defects generated in displacement cascades (Module 9) do not simply anneal away without trace; their asymmetric absorption at internal sinks drives three coupled macroscopic degradation phenomena in core structural steels and pressure-vessel alloys:

1. **Void swelling ($\Delta V / V_0$):** Because self-interstitials introduce larger lattice strain fields than vacancies, edge dislocations capture interstitials slightly preferentially ($Z_i^d > Z_v^d$). This **dislocation bias** leaves a net surplus of surviving vacancies that precipitate onto helium-stabilized cavities, causing isotropic macroscopic volume expansion inside the homologous temperature window $0.30\,T_m \lesssim T \lesssim 0.55\,T_m$.
2. **Irradiation creep ($\varepsilon_{\text{irr}}$):** Applied stress breaks the directional symmetry of interstitial absorption across dislocation orientations (SIPA) and accelerates dislocation climb over obstacles during swelling, producing athermal, stress-linear plastic deformation even far below thermal creep temperatures.
3. **Radiation hardening and embrittlement ($\Delta\sigma_y, \Delta\text{DBTT}$):** Nanoscale defect clusters, Frank loops, and solute precipitates act as glide barriers that elevate yield strength $\sigma_y$. In body-centered cubic (BCC) ferritic pressure-vessel steels, raising flow stress forces brittle cleavage fracture to initiate at higher temperatures, shifting the **ductile-to-brittle transition temperature (DBTT)** sharply upward.

## 2. First-Principles Derivation

### 2.1 Dislocation Bias-Driven Void Swelling Growth Rate and Incubation Dose

Consider a crystalline alloy containing two dominant sink populations: biased dislocations of density $\rho_d$ (sink strengths $k_{i,d}^2 = Z_i^d \rho_d$ and $k_{v,d}^2 = Z_v^d \rho_d$, with bias $B \equiv (Z_i^d - Z_v^d)/Z_i^d > 0$, typically $1\text{–}5\%$) and neutral spherical cavities of radius $r_c$ and number density $N_c$ (sink strength $k_c^2 = 4\pi r_c N_c$, equal capture efficiency $Z_i^c = Z_v^c = 1$). Total sink strengths are $k_i^2 = Z_i^d \rho_d + k_c^2$ and $k_v^2 = Z_v^d \rho_d + k_c^2$.

Volumetric swelling rate $\dot{S} \equiv \frac{d}{dt}\!\left(\frac{\Delta V}{V_0}\right)$ equals the net excess rate of vacancy arrivals minus interstitial arrivals and thermal vacancy re-emission at cavities:

$$\dot{S} = k_c^2\left[D_v (C_v - C_v^{\text{th}}) - D_i C_i\right].$$

Inside the peak swelling temperature window ($0.30\,T_m \lesssim T \lesssim 0.55\,T_m$), thermal emission is small ($C_v^{\text{th}} \ll C_v$), and steady-state rate theory (Module 9) gives exact total sink fluxes $k_v^2 D_v C_v = k_i^2 D_i C_i = K_0\,f_{\text{sink}}$, where $f_{\text{sink}} = \frac{2}{\eta}(\sqrt{1+\eta} - 1)$ is the fraction of surviving defects reaching sinks rather than recombining. Substituting $D_v C_v = \frac{K_0 f_{\text{sink}}}{Z_v^d \rho_d + k_c^2}$ and $D_i C_i = \frac{K_0 f_{\text{sink}}}{Z_i^d \rho_d + k_c^2}$ directly into $\dot{S}$ proves the classical **Brailsford–Bullough void swelling rate equation**:

$$\dot{S} = K_0 f_{\text{sink}}\,k_c^2\left(\frac{1}{Z_v^d \rho_d + k_c^2} - \frac{1}{Z_i^d \rho_d + k_c^2}\right) = K_0 f_{\text{sink}}\,\frac{(Z_i^d - Z_v^d)\,\rho_d\,k_c^2}{(Z_i^d \rho_d + k_c^2)(Z_v^d \rho_d + k_c^2)}.$$

Dividing by $K_0$ gives fractional swelling per surviving dpa. Introducing the dimensionless **sink-strength ratio** $Q \equiv \frac{k_c^2}{Z_v^d \rho_d}$ and noting $Z_i^d \approx Z_v^d$ in the denominator simplifies the dependence to a universal bell curve:

$$\frac{dS}{d(\text{dpa})} \approx B\,\frac{Q}{(1 + Q)^2}\,f_{\text{sink}}.$$

Differentiating $\frac{Q}{(1 + Q)^2}$ with respect to $Q$ proves that steady swelling rate reaches its strict maximum at **balanced sink strengths** ($Q = 1 \implies k_c^2 = Z_v^d \rho_d$, where $\frac{Q}{(1+Q)^2} = \frac{1}{4}$). Crucially, as $Q \to 0$ (fresh alloy before voids nucleate and grow past critical bubble radius), $\frac{dS}{d(\text{dpa})} \to 0$—explaining the finite **incubation dose** $\text{dpa}_0$! Once $Q$ nears unity, steady swelling proceeds at a nearly constant slope $S_0$ ($\text{\%/dpa}$), yielding the standard bilinear engineering law and isotropic linear strain:

$$\frac{\Delta V}{V_0}(\text{dpa}) = \max\!\left[0,\; S_0\,(\text{dpa} - \text{dpa}_0)\right], \qquad \frac{\Delta L}{L_0} = \left(1 + \frac{\Delta V}{V_0}\right)^{1/3} - 1 \approx \frac{1}{3}\frac{\Delta V}{V_0}.$$

At low temperatures ($T < 0.30\,T_m$), low $D_v$ drives $\eta \gg 1$ and $f_{\text{sink}} \to 0$ (recombination cutoff); above $0.55\,T_m$, $C_v^{\text{th}} \propto e^{-E_f^v/(k_B T)}$ rises to cancel $C_v$ (thermal evaporation cutoff), bounding swelling tightly to the $0.30\text{–}0.55\,T_m$ bell window.

### 2.2 SIPA and Climb-Glide Irradiation Creep Coupling

Under an applied deviatoric equivalent stress $\sigma_{\text{eq}}$, two irradiation-driven creep mechanisms operate without requiring thermal diffusion activation:

1. **Stress-Induced Preferential Absorption (SIPA):** Elastic modulus mismatch between an interstitial's distortion field and dislocation strain fields biases interstitial capture toward dislocations whose Burgers vectors align parallel to the tensile stress axis, forcing climb elongation proportional to $\sigma_{\text{eq}}$ and damage rate ($B_0 \sigma_{\text{eq}} \dot{D}$).
2. **Swelling-Coupled Climb–Glide (I-Creep):** During active void swelling ($\dot{S} > 0$), net excess interstitial flux arriving at dislocations forces rapid climb past pinning precipitates, unlocking slip glide across the lattice at a rate proportional to $\sigma_{\text{eq}}\,\dot{S}$.

Combining both mechanisms produces the **coupled irradiation creep constitutive equation**:

$$\dot{\varepsilon}_{\text{irr}} = \left(B_0 + D_0\,\frac{dS}{d(\text{dpa})}\right)\sigma_{\text{eq}}\,\dot{D} \implies \varepsilon_{\text{irr}} = B_0\,\sigma_{\text{eq}}\,\text{dpa} + D_0\,\sigma_{\text{eq}}\,\left(\frac{\Delta V}{V_0}\right),$$

where $\Delta V / V_0$ enters as a dimensionless fractional volume change (so $4\% = 0.040$), $B_0$ ($\text{MPa}^{-1}\cdot\text{dpa}^{-1}$) is the baseline SIPA compliance, and $D_0$ ($\text{MPa}^{-1}$) is the creep–swelling coupling coefficient. Notice the linear stress exponent ($\dot{\varepsilon}_{\text{irr}} \propto \sigma_{\text{eq}}^1$), contrasting sharply with power-law thermal creep ($\sigma_{\text{eq}}^{4\text{–}7}$).

### 2.3 Dispersed-Barrier Hardening and Davidenkov–Yoffe DBTT Shift

Irradiation generates a dispersed array of defect loops, cavities, and copper/solute-rich precipitates of volumetric number density $N_d$ ($\text{m}^{-3}$) and mean diameter $d_d$ ($\text{m}$). Consider a glide plane intersecting these obstacles: any obstacle whose center lies within distance $\pm d_d / 2$ of the slip plane pierces it, producing a planar intersection density $n_s = N_d d_d$ ($\text{m}^{-2}$) and mean obstacle spacing along the dislocation line $\ell = n_s^{-1/2} = (N_d d_d)^{-1/2}$.

By **Orowan line-tension equilibrium**, bowing a dislocation of Burgers vector $b$ and line tension $T_L \approx \frac{1}{2}\mu_s b^2$ through critical breakaway angle $\phi_c$ between obstacles spaced by $\ell$ requires critical resolved shear stress $\Delta \tau_c = \frac{\alpha_b \mu_s b}{\ell} = \alpha_b \mu_s b \sqrt{N_d d_d}$, where obstacle barrier strength $\alpha_b \in (0.1, 1.0)$ measures pinning stiffness ($\alpha_b \approx 0.2\text{–}0.4$ for small loops, up to $0.8\text{–}1.0$ for large voids). Averaging slip-plane orientations across random polycrystalline grains via the **Taylor factor** $M$ ($M \approx 3.06$ for FCC/BCC polycrystals) yields the **dispersed-barrier hardening model**:

$$\Delta\sigma_y = M\,\Delta\tau_c = M\,\alpha_b\,\mu_s\,b\,\sqrt{N_d\,d_d}.$$

In BCC ferritic steels, yield stress $\sigma_y(T)$ rises steeply as temperature falls (Peierls lattice friction), whereas brittle cleavage fracture stress $\sigma_f^*$ is nearly temperature-independent. Under the **Davidenkov–Yoffe criterion**, the ductile-to-brittle transition occurs at $T = \text{DBTT}$ where $\sigma_y(T) = \sigma_f^*$. Lifting the entire yield curve upward by $\Delta\sigma_y$ shifts the intersection to warmer temperatures in direct proportion to hardening:

$$\Delta\text{DBTT} = C_{\text{DBTT}}\,\Delta\sigma_y,$$

with empirical sensitivity $C_{\text{DBTT}} \approx 0.50\text{–}0.70\text{ K/MPa}$ for ferritic pressure-vessel steels.

## 3. Quantitative Scaling and Regime Comparison

| Alloy Family | Swelling Incubation $\text{dpa}_0$ | Steady Swelling Slope $S_0$ | Irradiation Creep Coupling | DBTT Vulnerability & Primary Mitigation |
| --- | --- | --- | --- | --- |
| Austenitic FCC steel (316-type, annealed) | Short ($10\text{–}20\text{ dpa}$) | High ($0.8\text{–}1.0\%/\text{dpa}$) | High $D_0 \dot{S}$ above $\text{dpa}_0$ | No BCC cleavage DBTT; cold work delays $\text{dpa}_0$ |
| Cold-worked FCC steel ($20\%\text{ CW}$) | Extended ($40\text{–}80\text{ dpa}$) | High once nucleated ($0.8\text{–}1.0\%/\text{dpa}$) | Delayed onset of $D_0 \dot{S}$ | High initial $\rho_d$ suppresses $C_v$ and nucleation |
| Ferritic–martensitic BCC (HT9/F82H-type) | Very long ($> 80\text{–}150\text{ dpa}$) | Low ($0.1\text{–}0.2\%/\text{dpa}$) | Low (minimal swelling term) | Pronounced $\Delta\text{DBTT}$ at $T < 350^\circ\text{C}$; low Cu/Ni/P |
| Oxide-dispersion-strengthened (ODS) BCC | Extreme ($> 200\text{ dpa}$) | Very low ($< 0.05\%/\text{dpa}$) | Suppressed via high sink $k^2$ | Nanoscale Y–Ti–O oxides trap He & recombine defects |

## 4. Worked Example: Synthetic Swelling, Creep, and DBTT Shift

Consider a synthetic structural alloy irradiated to $26.0\text{ dpa}$ with incubation $\text{dpa}_0 = 10.0$ and steady slope $S_0 = 0.250\%/\text{dpa}$ under equivalent hoop stress $\sigma_{\text{eq}} = 140\text{ MPa}$ ($B_0 = 2.00 \times 10^{-6}\text{ MPa}^{-1}\cdot\text{dpa}^{-1}$, $D_0 = 8.00 \times 10^{-5}\text{ MPa}^{-1}$):

1. **Void swelling and linear elongation:**
   $$\frac{\Delta V}{V_0} = 0.250\,(26.0 - 10.0) = 4.000\% = 0.04000, \qquad \frac{\Delta L}{L_0} = \frac{4.000\%}{3} = 1.333\%.$$
2. **Irradiation creep strain:**
   $$\varepsilon_{\text{irr}} = (2.00 \times 10^{-6})(140)(26.0) + (8.00 \times 10^{-5})(140)(0.04000) = 0.007280 + 0.000448 = 0.007728 = 0.7728\%.$$
   SIPA accounts for $94.2\%$ of total creep strain at $4\%$ swelling, whereas at $20\%$ swelling the swelling-coupled term grows fivefold and rivals SIPA.
3. **Barrier hardening and DBTT shift:** For $\alpha_b = 0.35$, Taylor factor $M = 3.06$, shear modulus $\mu_s = 80.0\text{ GPa}$, Burgers vector $b = 0.250\text{ nm}$, obstacle density $N_d = 4.00 \times 10^{22}\text{ m}^{-3}$, diameter $d_d = 4.00\text{ nm}$, and $C_{\text{DBTT}} = 0.55\text{ K/MPa}$:
   $$\Delta\sigma_y = (0.35)(3.06)(8.00 \times 10^{4}\text{ MPa})(2.50 \times 10^{-10}\text{ m})\sqrt{(4.00 \times 10^{22})(4.00 \times 10^{-9})} = 271.1\text{ MPa},$$
   $$\Delta\text{DBTT} = 0.55 \times 271.1 = 149.1\text{ K}.$$

## 5. Model Breakdown and Engineering Confounders

- **Multi-obstacle superposition laws:** Real irradiated alloys contain simultaneous populations of weak loops, intermediate precipitates, and strong voids. Weak obstacles of comparable strength combine via root-sum-square ($\Delta\sigma_y = \sqrt{\sum \Delta\sigma_j^2}$), whereas combining weak and strong obstacles requires mixed linear–quadratic weighting rather than a single $(N_d, d_d)$ term.
- **High-temperature helium embrittlement ($T > 0.55\,T_m$):** Even after void swelling ceases above $0.55\,T_m$, $(n,\alpha)$ transmutation helium migrates to grain boundaries, forming pressurized bubbles that trigger intergranular creep rupture at tiny strains (**non-hardening embrittlement**).
- **Upper-shelf fracture energy (USE) degradation:** Radiation hardening not only shifts DBTT rightward but also depresses ductile upper-shelf Charpy fracture toughness, narrowing the safe pressure–temperature operating window from both directions.
- **Stress-assisted swelling and creep-swelling runaway:** High triaxial tensile stress reduces thermal vacancy emission from cavities ($C_v^{\text{th}} \propto e^{-\sigma_H \Omega / (k_B T)}$), shortening $\text{dpa}_0$ and coupling swelling directly to structural stress distributions.

These bilinear swelling, creep, and hardening models omit stress-assisted swelling coupling, multi-obstacle superposition, and upper-shelf toughness loss. All constants are synthetic teaching numbers without surveillance or ASME/NRC licensing status.
