# Irradiation Swelling, Irradiation Creep, and Embrittlement in Structural Alloys

**Course:** Nuclear Thermal-Hydraulics, Shielding & Fuel Materials (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no reactor licensing, operational startup, or regulatory qualification claims.

## 1. Dislocation Bias, Void Swelling Window, and Incubation Dose

Because self-interstitial atoms produce larger lattice strain fields than vacancies, dislocations attract interstitials slightly more strongly than vacancies ($Z_i > Z_v$, defining **dislocation bias** $B = (Z_i - Z_v)/Z_i$). Under steady irradiation, excess surviving vacancies condense onto helium-stabilized cavities, causing macroscopic **void swelling** ($\Delta V / V_0$). Void swelling peaks inside a characteristic homologous temperature window ($0.30\,T_m \lesssim T \lesssim 0.55\,T_m$): below $0.30\,T_m$, sluggish vacancy mobility drives bulk recombination ($\eta \gg 1$); above $0.55\,T_m$, rapid thermal vacancy emission dissolves cavities faster than biased flux feeds them.

After an incubation dose $\text{dpa}_0$ required to nucleate stable bubbles and evolve dislocation networks, steady-state swelling grows linearly with dose:

$$\frac{\Delta V}{V_0}(\text{dpa}) = \max\!\left[0,\; S_0\,(\text{dpa} - \text{dpa}_0)\right], \qquad \frac{\Delta L}{L_0} \approx \frac{1}{3}\frac{\Delta V}{V_0},$$

where austenitic FCC alloys often exhibit $S_0 \approx 0.8\text{–}1.0\%/\text{dpa}$ after shorter incubation, whereas ferritic–martensitic BCC alloys exhibit much longer $\text{dpa}_0$ and lower $S_0 \approx 0.1\text{–}0.2\%/\text{dpa}$.

## 2. Irradiation Creep and Dispersed-Barrier Embrittlement

Even at temperatures far too cold for thermal dislocation climb, stress-induced preferential absorption (SIPA) and swelling-coupled climb produce **irradiation creep** proportional to equivalent stress $\sigma_{\text{eq}}$ and damage dose:

$$\varepsilon_{\text{irr}} = B_0\,\sigma_{\text{eq}}\,\text{dpa} + D_0\,\sigma_{\text{eq}}\,\left(\frac{\Delta V}{V_0}\right),$$

where $\Delta V/V_0$ enters as a fractional volume change (or scaled consistently with $D_0$). Simultaneously, defect clusters, dislocation loops, and precipitates pin gliding dislocations via the **dispersed-barrier hardening model**, raising yield stress $\Delta \sigma_y$:

$$\Delta \sigma_y = \alpha_b\,M\,\mu_s\,b\,\sqrt{N_d\,d_d}, \qquad \Delta\text{DBTT} = C_{\text{DBTT}}\,\Delta\sigma_y.$$

In BCC pressure-vessel and ferritic structural steels, raising yield strength $\Delta\sigma_y$ shifts the ductile-to-brittle transition temperature upward ($\Delta\text{DBTT} > 0$) because cleavage fracture stress is nearly temperature-independent while higher flow stress forces cleavage initiation at warmer temperatures.

## 3. Worked Example: Synthetic Swelling, Creep, and DBTT Shift

Consider a synthetic structural alloy irradiated to $26.0\text{ dpa}$ with incubation $\text{dpa}_0 = 10.0$ and steady slope $S_0 = 0.250\%/\text{dpa}$ under equivalent hoop stress $\sigma_{\text{eq}} = 140\text{ MPa}$ ($B_0 = 2.00 \times 10^{-6}\text{ MPa}^{-1}\cdot\text{dpa}^{-1}$, $D_0 = 8.00 \times 10^{-5}\text{ MPa}^{-1}$):

1. **Void swelling and linear elongation:**
   $$\frac{\Delta V}{V_0} = 0.250\,(26.0 - 10.0) = 4.000\% = 0.04000, \qquad \frac{\Delta L}{L_0} = \frac{4.000\%}{3} = 1.333\%.$$
2. **Irradiation creep strain:**
   $$\varepsilon_{\text{irr}} = (2.00 \times 10^{-6})(140)(26.0) + (8.00 \times 10^{-5})(140)(0.04000) = 0.007280 + 0.000448 = 0.007728 = 0.7728\%.$$
3. **Barrier hardening and DBTT shift:** For $\alpha_b = 0.35$, Taylor factor $M = 3.06$, shear modulus $\mu_s = 80.0\text{ GPa}$, Burgers vector $b = 0.250\text{ nm}$, obstacle density $N_d = 4.00 \times 10^{22}\text{ m}^{-3}$, diameter $d_d = 4.00\text{ nm}$, and $C_{\text{DBTT}} = 0.55\text{ K/MPa}$:
   $$\Delta\sigma_y = (0.35)(3.06)(8.00 \times 10^{4}\text{ MPa})(2.50 \times 10^{-10}\text{ m})\sqrt{(4.00 \times 10^{22})(4.00 \times 10^{-9})} = 271.1\text{ MPa},$$
   $$\Delta\text{DBTT} = 0.55 \times 271.1 = 149.1\text{ K}.$$

## 4. Assumptions and Boundaries

These bilinear swelling, creep, and hardening models omit stress-assisted swelling coupling, multi-obstacle root-sum-square superposition, and upper-shelf fracture-toughness drops. All constants are synthetic teaching numbers without surveillance licensing status.
