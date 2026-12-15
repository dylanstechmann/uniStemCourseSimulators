# Convective Mass Transfer and the Heat–Mass Analogy

**Course:** Heat and Mass Transfer (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no industrial scrubber licensing or atmospheric dispersion regulatory claims.

## 1. Sherwood, Schmidt, and Lewis Numbers

When a fluid flows past a soluble, evaporating, or catalytically active wall, a concentration boundary layer of thickness $\delta_c$ develops analogously to the thermal boundary layer $\delta_t$. Defining the **convective mass transfer coefficient** $h_m$ ($\text{m/s}$) via $N''_{A,s} = h_m (c_{A,s} - c_{A,\infty})$ in the dilute limit maps heat-transfer dimensionless groups directly onto mass transfer:

$$Sh = \frac{h_m L}{D_{AB}} \leftrightarrow Nu, \qquad Sc = \frac{\nu}{D_{AB}} \leftrightarrow Pr, \qquad Le = \frac{\alpha}{D_{AB}} = \frac{Sc}{Pr}.$$

Here the **Sherwood number** $Sh$ measures dimensionless wall concentration gradient, the **Schmidt number** $Sc$ compares momentum to species diffusivity ($Sc \sim 0.6$–$2.5$ in gases; $Sc \sim 500$–$2000$ in liquids), and the **Lewis number** $Le$ compares thermal and mass boundary-layer thicknesses ($\delta_t / \delta_c \approx Le^{1/3}$).

## 2. Chilton–Colburn Heat–Mass Analogy

Under low mass-transfer rates (where wall blowing/suction velocities are negligible) and matching boundary conditions, replacing $(Nu, Pr)$ with $(Sh, Sc)$ in external or internal forced-convection correlations yields exact mass-transfer predictions. Equating the Colburn heat and mass $j$-factors ($j_H = St_H Pr^{2/3} = j_D = St_M Sc^{2/3}$) connects $h$ and $h_m$ in the same flow:

$$\frac{h}{h_m} = \rho c_p\,Le^{2/3}, \qquad h_m = \frac{h}{\rho c_p\,Le^{2/3}}.$$

Thus, measuring heat transfer $h$ on a geometrically identical rig immediately predicts $h_m$ without separate concentration sensors, provided the medium properties ($\rho c_p, Le$) are known and blowing distortion is small.

## 3. Two-Film Interfacial Resistance and Henry's Law

Across a gas–liquid interface, concentration $c_A$ is generally discontinuous because of phase partitioning, whereas chemical potential (or partial pressure) is continuous. Modeling dilute equilibrium via Henry's law ($c_{A,L}^* = H_{\text{inv}}\,p_{A,G}$ or dimensionless partition $y_A = m\,x_A$, or $c_{A,G,i} = K_{GL}\,c_{A,L,i}$) combines gas-side resistance $1/k_G$ and liquid-side resistance $1/k_L$ in series:

$$\frac{1}{K_L} = \frac{1}{k_L} + \frac{1}{H_c\,k_G},$$

where $H_c = c_{A,G}/c_{A,L}$ at equilibrium. Sparingly soluble gases ($H_c \gg 1$, e.g., $\text{O}_2$ in water) are **liquid-film controlled** ($1/K_L \approx 1/k_L$), whereas highly soluble gases ($H_c \ll 1$) are **gas-film controlled**.

## 4. Worked Example: Tube Mass Convection and Chilton–Colburn Prediction

Suppose dry air ($\rho c_p = 1180\text{ J}/(\text{m}^3\cdot\text{K})$, $k_f = 0.0265\text{ W}/(\text{m}\cdot\text{K})$, $Pr = 0.710$, $Le = 1.12$) flows turbulently at $Re_D = 25{,}000$ inside a tube ($D = 0.0250\text{ m}$) coated with a slightly soluble volatile film ($c_{A,s} = 0.0500\text{ mol/m}^3$, $c_{A,\infty} = 0$):
1. Dittus–Boelter heat transfer: $Nu_D = 0.023(25{,}000)^{0.8}(0.710)^{0.4} = 66.16$, so $h = \frac{66.16 \times 0.0265}{0.0250} = 70.13\text{ W}/(\text{m}^2\cdot\text{K})$.
2. Chilton–Colburn analogy: $h_m = \frac{70.13}{1180 \times (1.12)^{2/3}} = \frac{70.13}{1180 \times 1.0785} = 0.05511\text{ m/s}$.
3. Molar evaporation flux: $N''_A = 0.05511(0.0500 - 0) = 2.755 \times 10^{-3}\text{ mol}/(\text{m}^2\cdot\text{s})$.

## 5. Model Assumptions and Scope Boundaries

The heat–mass analogy breaks down under high blowing fluxes (film boiling, rapid sublimation), homogeneous chemical reactions within the boundary layer, strong buoyancy-concentration coupling, or radiative heat addition at the interface. Synthetic pedagogical models only.
