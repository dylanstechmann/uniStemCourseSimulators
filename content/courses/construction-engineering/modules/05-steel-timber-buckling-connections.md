# Steel and Timber Framing: Column Buckling, Lateral-Torsional Stability, and Bolted Shear–Bearing

**Course:** Construction Engineering, Structural Systems & Site Infrastructure (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamp, structural fabrication specification, or weld/bolt shop SOP.

## 1. Elastic and Inelastic Column Buckling

Slender compression members fail by lateral elastic instability well below material squash yield $P_y = A_g F_y$. For an idealized pin-ended column of effective length $KL$, cross-sectional area $A_g$, and minimum radius of gyration $r = \sqrt{I_{\min}/A_g}$, the dimensionless **slenderness ratio** is $\lambda_c = KL/r$, and Euler's critical elastic buckling stress is:

$$F_e = \frac{\pi^2 E}{(KL / r)^2}.$$

Real steel and timber columns contain geometric out-of-straightness imperfections and residual rolling or drying stresses that trigger partial yielding before Euler's hyperbola is reached. In synthetic steel-column modeling, the transition slenderness $(KL/r)_{\text{trans}} = 4.71\sqrt{E / F_y}$ (corresponding to $F_y / F_e = 2.25$) separates inelastic from elastic buckling:

$$F_{\text{cr}} = \begin{cases} \left(0.658^{F_y / F_e}\right) F_y & \text{if } \dfrac{KL}{r} \le 4.71\sqrt{\dfrac{E}{F_y}} \quad (\text{inelastic buckling}), \\[6pt] 0.877\, F_e & \text{if } \dfrac{KL}{r} > 4.71\sqrt{\dfrac{E}{F_y}} \quad (\text{elastic buckling}), \end{cases}$$

with nominal axial capacity $P_n = F_{\text{cr}} A_g$. Notice the contrasting sensitivities: in the elastic regime, $F_{\text{cr}}$ depends solely on stiffness $E$ and slenderness $KL/r$—upgrading to higher-yield steel ($F_y$) adds zero buckling capacity! In the inelastic regime, both $F_y$ and $E$ govern $F_{\text{cr}}$. For timber columns ($E \approx 11{,}000\text{–}13{,}000\text{ MPa}$), lower elastic modulus shifts instability to shorter spans, making intermediate bracing essential.

## 2. Lateral-Torsional Buckling of Unbraced Beams

Open-section I-beams bending about their strong axis carry high compression in the top flange. If the compression flange lacks continuous lateral bracing (e.g., open-bay roof girders between purlins spaced at $L_b$), the compressed flange can buckle sideways while twisting the web—**lateral-torsional buckling (LTB)**. When $L_b$ exceeds a plastic bracing threshold $L_p$, nominal moment capacity $M_n$ drops roughly linearly through an inelastic zone and then inversely with $L_b$ in the elastic LTB regime:

$$M_{\text{cr}} \propto \frac{C_b \pi}{L_b}\sqrt{E I_y G J + \left(\frac{\pi E}{L_b}\right)^2 I_y C_w},$$

where $I_y$ is weak-axis moment of inertia, $G J$ is St. Venant torsional stiffness, $C_w$ is warping constant, and $C_b \ge 1.0$ accounts for non-uniform moment gradients. Halving unbraced length $L_b$ with a single midspan lateral brace dramatically raises LTB resistance without adding steel weight to the girder.

## 3. Bolted and Fastener Shear–Bearing Limits

Connections between modular frame members typically fail in one of three competing limit states—not all simultaneously:
1. **Bolt shear rupture:** across $n_s$ shear planes per bolt ($n_s = 1$ single shear, $n_s = 2$ double-shear clevis) with nominal shear strength $F_{nv}$ and gross bolt area $A_b = \pi d_b^2 / 4$:
   $$R_{n,\text{shear}} = n_s F_{nv} A_b.$$
2. **Plate bearing and edge tearout:** for plate thickness $t$, ultimate tensile strength $F_u$, bolt diameter $d_b$, and clear edge/spacing distance $\ell_c$ (with deformation considered):
   $$R_{n,\text{bearing}} = \min\left(1.2\,\ell_c\, t\, F_u,\;\; 2.4\, d_b\, t\, F_u\right).$$
3. **Gross yielding vs. net-section fracture of the connected plate:** $R_{n,y} = F_y A_g$ vs. $R_{n,u} = F_u A_e$, where $A_e$ deducts bolt-hole diameters ($d_h = d_b + 2\text{ mm}$ in synthetic metric accounting). The governing connection capacity per fastener is $\min(R_{n,\text{shear}}, R_{n,\text{bearing}})$, summed over $N_b$ bolts only when ductility allows uniform load sharing.

## 4. Worked Example: Steel Column Buckling and Double-Shear Bolted Splice

Evaluate a synthetic wide-flange column (`SynthCol-5`) with $A_g = 5800\text{ mm}^2$, $r_{\min} = 52.0\text{ mm}$, $E = 200{,}000\text{ MPa}$, $F_y = 345.0\text{ MPa}$, effective length $K = 1.0$, and unbraced height $L = 4.68\text{ m}$ ($4680\text{ mm}$).

1. **Slenderness and Euler stress:**
   $$\frac{KL}{r} = \frac{4680}{52.0} = 90.0, \qquad 4.71\sqrt{\frac{200{,}000}{345.0}} = 4.71 \times 24.077 = 113.4.$$
   Since $90.0 \le 113.4$, the column lies in the inelastic buckling regime:
   $$F_e = \frac{\pi^2 (200{,}000)}{90.0^2} = \frac{1{,}973{,}921}{8100} = 243.7\text{ MPa}.$$
2. **Critical stress and factored capacity ($\phi_c = 0.90$):**
   $$\frac{F_y}{F_e} = \frac{345.0}{243.7} = 1.4157 \implies F_{\text{cr}} = \left(0.658^{1.4157}\right) \times 345.0 = 0.5529 \times 345.0 = 190.8\text{ MPa},$$
   $$P_n = 190.8 \times 5800 \times 10^{-3} = 1106.4\text{ kN}, \qquad \phi_c P_n = 0.90(1106.4) = 995.7\text{ kN}.$$
3. **Bolted splice connection check:** A $t = 10.0\text{ mm}$ gusset plate ($F_u = 450.0\text{ MPa}$) is connected in **double shear** ($n_s = 2$) using a single $d_b = 20.0\text{ mm}$ bolt ($A_b = 314.16\text{ mm}^2$, $F_{nv} = 372.0\text{ MPa}$) with clear edge distance $\ell_c = 25.0\text{ mm}$:
   - Bolt double shear: $R_{n,\text{shear}} = 2 \times 372.0 \times 314.16 \times 10^{-3} = 233.7\text{ kN}$.
   - Plate tearout vs. bearing: $1.2(25.0)(10.0)(450.0) \times 10^{-3} = 135.0\text{ kN}$ vs. $2.4(20.0)(10.0)(450.0) \times 10^{-3} = 216.0\text{ kN}$.
   - Governing nominal capacity per bolt is $135.0\text{ kN}$ (edge tearout controls, not bolt shear!). Switching from single shear to double shear without increasing plate thickness or edge distance yields zero gain because plate tearout already governs.

## 5. Model Assumptions and Non-Operational Boundaries

Column and connection models assume concentric axial loading without local flange/web plate buckling, prying action, or eccentric bolt-group moment amplification. Timber orthotropy, moisture-duration creep, and fastener grain splitting require separate wood-mechanics reductions. All equations here are synthetic teaching tools and provide no shop drawing approval, torque procedure, or PE stamp.
