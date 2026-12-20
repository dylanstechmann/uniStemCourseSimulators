# Steel and Timber Framing: Column Buckling, Lateral-Torsional Stability, and Bolted Shear–Bearing

**Course:** Construction Engineering, Structural Systems & Site Infrastructure (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamp, structural fabrication specification, or weld/bolt shop SOP.

## 1. Elastic vs. Inelastic Column Buckling and Beam LTB

Slender compression members fail by lateral instability well below squash yield $P_y = A_g F_y$. For effective length $KL$, gross area $A_g$, and minimum radius of gyration $r = \sqrt{I_{\min}/A_g}$, slenderness $\lambda_c = KL/r$ sets Euler's elastic stress $F_e = \pi^2 E / (KL/r)^2$. Residual stresses and geometric imperfections trigger partial yielding below $F_e$, so synthetic steel columns transition at $(KL/r)_{\text{trans}} = 4.71\sqrt{E / F_y}$ ($F_y / F_e = 2.25$):

$$F_{\text{cr}} = \begin{cases} \left(0.658^{F_y / F_e}\right) F_y & \text{if } \dfrac{KL}{r} \le 4.71\sqrt{\dfrac{E}{F_y}} \quad (\text{inelastic}), \\[6pt] 0.877\, F_e & \text{if } \dfrac{KL}{r} > 4.71\sqrt{\dfrac{E}{F_y}} \quad (\text{elastic}), \end{cases}$$

with nominal capacity $P_n = F_{\text{cr}} A_g$. In the elastic zone, $F_{\text{cr}}$ depends only on $E$ and $KL/r$—higher-yield steel ($F_y$) adds zero buckling capacity. Lower timber modulus ($E \approx 11{,}000\text{–}13{,}000\text{ MPa}$) shifts instability to shorter spans. Similarly, unbraced I-beams with compression-flange bracing spacing $L_b > L_p$ fail by **lateral-torsional buckling (LTB)**:

$$M_{\text{cr}} \propto \frac{C_b \pi}{L_b}\sqrt{E I_y G J + \left(\frac{\pi E}{L_b}\right)^2 I_y C_w},$$

where midspan compression-flange bracing halves $L_b$ and boosts flexural stability without adding beam weight.

## 2. Concentric Bolted Shear–Bearing Limits

Bolted frame splices fail along the weakest of three competing limit states:
1. **Bolt shear rupture:** $R_{n,\text{shear}} = n_s F_{nv} A_b$ across $n_s$ shear planes ($A_b = \pi d_b^2 / 4$).
2. **Plate bearing and edge tearout:** $R_{n,\text{bearing}} = \min(1.2\,\ell_c\,t\,F_u,\; 2.4\,d_b\,t\,F_u)$ for thickness $t$, tensile strength $F_u$, and clear edge/spacing distance $\ell_c$.
3. **Plate gross yield vs. net-section fracture:** $F_y A_g$ vs. $F_u A_e$ (deducting hole diameter $d_h = d_b + 2\text{ mm}$). Per-bolt capacity is $\min(R_{n,\text{shear}}, R_{n,\text{bearing}})$.

## 3. First-Principles Derivation: Euler Eigenvalue Buckling, Tangent-Modulus Curve, Eccentric Bolt-Group Polar Moments, and Block-Shear Balance

### 3.1 Beam-Column ODE and Euler Eigenvalue Proof

Perturbing a straight pin-ended elastic column (length $L$, rigidity $EI$) under axial compression $P$ by lateral deflection $y(x)$ generates internal moment $M(x) = -P y(x)$. Substituting into Euler–Bernoulli curvature $E I y'' = M$ produces:

$$E I \frac{d^2 y}{dx^2} + P y = 0 \implies y'' + k^2 y = 0, \qquad k = \sqrt{\frac{P}{E I}}.$$

The general solution $y(x) = C_1 \sin(kx) + C_2 \cos(kx)$ with pinned boundaries $y(0) = 0 \implies C_2 = 0$ and $y(L) = 0 \implies C_1 \sin(kL) = 0$ admits nontrivial buckling only at eigenvalues $kL = n\pi$. The fundamental mode ($n = 1$) proves Euler's load, generalized via end-restraint effective length $KL$:

$$P_{\text{cr}} = \frac{\pi^2 E I}{(K L)^2} \implies F_e = \frac{\pi^2 E}{(KL / r)^2},$$

where $K = 0.5$ (fixed–fixed, $4\times$ load), $1.0$ (pinned–pinned), $0.7$ (fixed–pinned), and $2.0$ (cantilever, $1/4$ load).

### 3.2 Tangent-Modulus Softening and AISC Curve Continuity

Thermal cooling leaves compressive residual stresses $\sigma_r \approx 0.3 F_y$ at hot-rolled flange tips, causing partial yielding once average stress reaches $\sim 0.7 F_y$. Effective stiffness drops from $EI$ to Engesser's tangent-modulus rigidity $E_t I$ ($P_t = \pi^2 E_t I / (KL)^2$). Paired with initial bow $e_0 \approx L / 1000$, this inelastic transition bridges smoothly from $F_y$ at $KL/r \to 0$ to $0.877 F_e$ in the elastic regime. At the exact transition point $F_y / F_e = 2.25$ ($KL/r = \pi\sqrt{2.25 E/F_y} = 4.712\sqrt{E/F_y}$), the base $0.658$ enforces $C^0$ continuity:

$$0.658^{2.25} F_y = 0.3899\,F_y \approx 0.877\left(\frac{F_y}{2.25}\right) = 0.3898\,F_y.$$

### 3.3 Bolt-Group Polar-Moment Eccentric Shear Distribution

An in-plane load $\mathbf{P} = (P_x, P_y)$ acting at eccentricity $e$ from the centroid of $N_b$ equal-area bolts at coordinates $(x_i, y_i)$ resolves statically into centroidal force $\mathbf{P}$ plus torsional couple $M = P e$. Under rigid-plate rotation $\delta\theta$ and linear bolt stiffness $k_b$, bolt $i$ at radius $r_i = \sqrt{x_i^2 + y_i^2}$ develops perpendicular shear $R_{m,i} = k_b r_i \delta\theta$. Moment equilibrium about the centroid yields:

$$M = \sum_{i=1}^{N_b} r_i R_{m,i} = k_b \delta\theta \sum_{i=1}^{N_b} (x_i^2 + y_i^2) = k_b \delta\theta \, J_p \implies k_b \delta\theta = \frac{M}{J_p}, \qquad J_p = \sum_{i=1}^{N_b} (x_i^2 + y_i^2).$$

Superposing uniform direct shear $\mathbf{P}/N_b$ with Cartesian torsional components gives the vector resultant on bolt $i$:

$$R_{x,i} = \frac{P_x}{N_b} \mp \frac{M y_i}{J_p}, \qquad R_{y,i} = \frac{P_y}{N_b} \pm \frac{M x_i}{J_p}, \qquad R_i = \sqrt{R_{x,i}^2 + R_{y,i}^2},$$

with signs chosen so the extreme corner bolt farthest from the instantaneous center carries additive load components.

### 3.4 Block-Shear Rupture Path Balance

At compact gusset splices or coped beam webs, simultaneous shear failure along gross/net shear planes ($A_{gv}, A_{nv}$) and tensile fracture across net tension plane $A_{nt}$ yield block shear. Because gross shear yielding ($0.6 F_y A_{gv}$) caps shear transfer before rupture ($0.6 F_u A_{nv}$), nominal block-shear capacity balances:

$$R_{n,\text{bs}} = 0.6 F_u A_{nv} + U_{bs} F_u A_{nt} \le 0.6 F_y A_{gv} + U_{bs} F_u A_{nt},$$

with $U_{bs} = 1.0$ for uniform tension ($0.5$ for non-uniform moment tension). Comparing the two shear terms shows that shear rupture governs whenever $A_{nv} / A_{gv} < F_y / F_u$ (closely spaced large holes), whereas gross shear yielding governs when wide spacing preserves net shear area.

## 4. Worked Example: Column Buckling, Double-Shear Splice, and Eccentric Bracket

Evaluate synthetic column `SynthCol-5` ($A_g = 5800\text{ mm}^2$, $r_{\min} = 52.0\text{ mm}$, $E = 200{,}000\text{ MPa}$, $F_y = 345.0\text{ MPa}$, $K = 1.0$, $L = 4680\text{ mm}$).

1. **Column capacity ($\phi_c = 0.90$):** $KL/r = 90.0 \le 4.71\sqrt{200{,}000/345} = 113.4$ (inelastic), so $F_e = \pi^2(200{,}000)/90^2 = 243.7\text{ MPa}$, $F_{\text{cr}} = 0.658^{345/243.7}(345) = 190.8\text{ MPa}$, $P_n = 1106.4\text{ kN}$, and $\phi_c P_n = 995.7\text{ kN}$.
2. **Concentric double-shear splice:** A $t = 10.0\text{ mm}$ plate ($F_u = 450\text{ MPa}$, $\ell_c = 25.0\text{ mm}$) with one $d_b = 20.0\text{ mm}$ bolt ($A_b = 314.16\text{ mm}^2$, $F_{nv} = 372\text{ MPa}$, $n_s = 2$) gives bolt shear $233.7\text{ kN}$, bearing $216.0\text{ kN}$, and edge tearout $1.2(25)(10)(450)\times 10^{-3} = 135.0\text{ kN}$ (tearout governs).
3. **Eccentric 4-bolt bracket and block-shear cross-check:** Four bolts at $(\pm 50\text{ mm}, \pm 50\text{ mm})$ give $J_p = 4(5000) = 20{,}000\text{ mm}^2$. Vertical load $P = 80.0\text{ kN}$ at $e = 150.0\text{ mm}$ ($M = 12{,}000\text{ kN}\cdot\text{mm}$) produces $R_{dy} = 20.0\text{ kN}$ and $R_{my} = R_{mx} = 12{,}000(50)/20{,}000 = 30.0\text{ kN}$, yielding corner resultant $R_{\max} = \sqrt{50^2 + 30^2} = 58.31\text{ kN}$. For a $10.0\text{ mm}$ coped web ($F_y = 345\text{ MPa}, F_u = 450\text{ MPa}$) with $A_{gv} = 1200\text{ mm}^2$, $A_{nv} = 870\text{ mm}^2$, and $A_{nt} = 390\text{ mm}^2$ ($U_{bs} = 1.0$), $0.6 F_u A_{nv} = 234.9\text{ kN} < 0.6 F_y A_{gv} = 248.4\text{ kN}$, so shear rupture controls and $R_{n,\text{bs}} = 234.9 + 175.5 = 410.4\text{ kN}$.

## 5. Quantitative Scaling & Regime Comparison Table

| Stability / Connection Regime | Controlling Criterion | Governing Scaling Law | Design Leverage |
| --- | --- | --- | --- |
| Inelastic column | $KL/r \le 4.71\sqrt{E/F_y}$ | $F_{\text{cr}} = 0.658^{F_y/F_e} F_y$ | Higher $F_y$ and larger $r_{\min}$ both raise $P_n$ |
| Slender elastic column | $KL/r > 4.71\sqrt{E/F_y}$ | $F_{\text{cr}} = 0.877 \pi^2 E / (KL/r)^2$ | Upgrading $F_y$ yields zero gain; cut $KL$ or enlarge $r_{\min}$ |
| Unbraced I-beam LTB | $L_b > L_p$ | $M_{\text{cr}} \propto C_b / L_b$ to $C_b / L_b^2$ | Bracing the compression flange raises $M_n$ cheaply |
| Concentric bolted splice | $\ell_c / d_b < 2.0$ | Tearout $1.2 \ell_c t F_u$ vs. shear $n_s F_{nv} A_b$ | Double shear adds zero gain if edge tearout governs |
| Eccentric bolt bracket | $e / \bar{r} \gg 1$ | $R_{\max} \approx P e r_{\max} / J_p \propto e / r_{\max}$ | Spreading bolt pitch grows $J_p \propto r^2$ and cuts peak shear |

## 6. Model Breakdown & Field Confounders

Euler–AISC curves and elastic bolt-group superpositions break down under four field confounders:
1. **Local plate buckling and $P$-$\delta$ beam-column interaction:** Slender flanges/webs buckle locally before reaching global $F_{\text{cr}}$, while concurrent axial force and end moments amplify flexural stress nonlinearly.
2. **Semi-rigid joints and unbraced sidesway ($K > 1$):** Real bolted shear tabs offer partial fixity while unbraced moment frames exhibit sidesway $K > 1.0$, reducing buckling strength sharply below pinned estimates.
3. **Inelastic bolt redistribution and prying action:** Ductile eccentric bolt groups redistribute load via an instantaneous center of rotation (giving higher capacity than elastic vectors), whereas flexible flange legs add tensile prying loads.
4. **Non-operational boundaries:** Timber orthotropy, creep, and grain splitting require dedicated wood reductions. All equations (`SynthCol-5`) are synthetic teaching tools conferring no shop-drawing approval, torque procedure, or PE stamp.
