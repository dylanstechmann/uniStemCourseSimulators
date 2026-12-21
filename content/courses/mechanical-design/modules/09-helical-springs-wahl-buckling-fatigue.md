# Helical Compression and Extension Springs: Curvature Correction, Buckling, and Fatigue

**Course:** Mechanical Design (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no spring-coiling heat-treatment recipe or valve-train dynamic certification.

## 1. Helical Wire Torsion and Curvature Correction ($K_B$ / $K_W$)

An axial compressive or tensile load $F$ along a close-coiled helical spring of mean coil diameter $D$ and round wire diameter $d$ acts at radial lever arm $D/2$ from every wire cross section, imposing both a torsional moment $T = F D / 2$ and a direct transverse shear force $F$. Defining the dimensionless **spring index** $C = D / d$ (normally bounded to $4 \le C \le 12$ to avoid severe coiling work-hardening below $4$ or excessive tangling and buckling above $12$), combining torsion, direct shear, and inner-coil curvature yields peak inner-fiber shear stress via the **Bergsträsser factor** $K_B$ or **Wahl factor** $K_W$:

$$K_B = \frac{4C + 2}{4C - 3}, \qquad K_W = \frac{4C - 1}{4C - 4} + \frac{0.615}{C}, \qquad \tau_{\max} = K_B\,\frac{8\,F\,D}{\pi\,d^3}.$$

For statically loaded springs that are pre-set (scragged) to solid height, localized yielding at the inner curvature peak redistributes stress across the wire without reducing bulk load capacity, so designers check static torsional yield using only the direct-shear factor $K_s = 1 + 0.5/C$. Under cyclic fatigue loading, however, inner-coil curvature always initiates cracks, so $K_B$ (or $K_W$) must be retained in full.

## 2. Spring Rate $k$, End Conditions, and Clash Allowance

Applying strain-energy deflection across $N_a$ active coils of wire shear modulus $G$ yields linear axial stiffness:

$$k = \frac{F}{y} = \frac{d^4\,G}{8\,D^3\,N_a}.$$

End seating fixes total coil count $N_t$ and solid height $L_s$: **plain ends** give $N_t = N_a$ ($L_s = d(N_a + 1)$), **plain-and-ground** give $N_t = N_a + 1$ ($L_s = d N_t$), and **squared** or **squared-and-ground** ends give $N_t = N_a + 2$ ($L_s = d(N_t + 1)$ unground or $L_s = d N_t$ ground). Good practice maintains a **clash allowance** of at least $15\%$ of maximum working deflection above $L_s$ so transient surges do not hammer coils solid.

## 3. First-Principles Derivation

### A. Torsion + Direct-Shear Superposition and Curvature Factor ($K_B$ / $K_W$)

Make an axial cut through any active wire coil of circular cross section ($A = \pi d^2 / 4$, polar moment $J = \pi d^4 / 32$). Force and moment equilibrium across the cut require an internal torque $T = F D / 2$ and an internal transverse shear force $F$. At the **inner coil surface** (facing the spring axis), torsional shear $\tau_t$ and direct shear $\tau_d$ act in the *same* vertical direction and add directly:

$$\tau_t = \frac{T\,r}{J} = \frac{(FD/2)(d/2)}{\pi d^4 / 32} = \frac{8\,F\,D}{\pi\,d^3}, \qquad \tau_d = \frac{F}{A} = \frac{4\,F}{\pi\,d^2}.$$

Factoring out $\tau_t$ and introducing the spring index $C = D / d$ reveals the pure **shear-stress multiplication factor** $K_s$:

$$\tau_{\text{straight}} = \tau_t + \tau_d = \frac{8\,F\,D}{\pi\,d^3}\left(1 + \frac{d}{2D}\right) = \left(1 + \frac{1}{2C}\right)\frac{8\,F\,D}{\pi\,d^3} = K_s\,\frac{8\,F\,D}{\pi\,d^3}.$$

A helical wire, however, is not a straight bar—it is a **curved bar** of centerline radius $R = D / 2$. Over a differential coil arc angle $d\phi$, a wire fiber at the inner coil surface ($r_{\text{in}} = R - d/2$) spans arc length $ds_{\text{in}} = (R - d/2)\,d\phi$, whereas a fiber at the outer surface ($r_{\text{out}} = R + d/2$) spans $ds_{\text{out}} = (R + d/2)\,d\phi$. Because twist angle $d\theta$ is constant across the wire cross section, the steeper twist rate per unit length $d\theta / ds_{\text{in}}$ on the shorter inner fiber concentrates shear strain by the geometric ratio $R / (R - d/2) = \frac{C}{C - 1}$ (to leading order), while shifting the torsional axis slightly inward. Solving the 3D curved-bar elasticity problem (Wahl) and combining curvature with transverse shear yields:

$$K_W = \frac{4C - 1}{4C - 4} + \frac{0.615}{C}, \qquad K_B = \frac{4C + 2}{4C - 3}, \qquad K_c = \frac{K_B}{K_s} = \frac{2C(4C + 2)}{(4C - 3)(2C + 1)}.$$

Expanding both $K_W$ and $K_B$ for large $C$ gives $1 + \frac{1.365}{C} + O(C^{-2})$ versus $1 + \frac{1.25}{C} + O(C^{-2})$; across the entire practical design band $4 \le C \le 12$, $K_B$ and $K_W$ agree within $1\%$, making Bergsträsser's compact rational form the modern textbook standard.

### B. Castigliano Strain-Energy Proof of Spring Rate $k$

To derive axial deflection $y$ from first principles, integrate elastic torsional and transverse-shear strain energy along the active wire length $L_w = \pi D N_a$ (for small helix pitch angle $\alpha < 12^\circ$):

$$U = \int_{0}^{L_w}\left(\frac{T^2}{2\,G\,J} + \frac{\kappa\,F^2}{2\,G\,A}\right)ds = \frac{(F D / 2)^2 (\pi D N_a)}{2\,G\,(\pi d^4 / 32)} + \frac{F^2 (\pi D N_a)}{2\,G\,(\pi d^2 / 4)},$$

taking unit transverse-shear coefficient $\kappa \approx 1$ (circular section average $\kappa = 10/9$ changes the minor second term negligibly). Simplifying each fraction:

$$U = \frac{4\,F^2\,D^3\,N_a}{d^4\,G} + \frac{2\,F^2\,D\,N_a}{d^2\,G} = \frac{4\,F^2\,D^3\,N_a}{d^4\,G}\left(1 + \frac{1}{2\,C^2}\right).$$

Applying **Castigliano's second theorem** ($y = \frac{\partial U}{\partial F}$) immediately delivers exact axial deflection and spring rate:

$$y = \frac{\partial U}{\partial F} = \frac{8\,F\,D^3\,N_a}{d^4\,G}\left(1 + \frac{1}{2\,C^2}\right) \implies k = \frac{F}{y} \approx \frac{d^4\,G}{8\,D^3\,N_a}.$$

Notice how negligible direct-shear deflection is compared with torsion: at $C = 8$, the correction $1 / (2 C^2) = 1 / 128 = 0.78\%$, justifying the standard fourth-power wire-diameter stiffness law $k \propto d^4 D^{-3} N_a^{-1}$.

### C. Axial Surge Natural Frequency and Haringx Buckling Critical Free Length

In high-speed cam-driven valves or reciprocating actuators, an axial spring behaves as a continuous distributed elastic rod of axial stiffness $k$, active length $L_0$, and active wire mass $m_a = \rho\left(\frac{\pi d^2}{4}\right)(\pi D N_a) = \frac{\pi^2}{4}\rho\,d^2\,D\,N_a$. Longitudinal coil displacement $u(x, t)$ obeys the 1D wave equation:

$$\frac{\partial^2 u}{\partial t^2} = c_s^2\,\frac{\partial^2 u}{\partial x^2}, \qquad c_s = L_0\sqrt{\frac{k}{m_a}}.$$

For a compression spring clamped between two flat parallel plates ($u(0, t) = u(L_0, t) = 0$), the fundamental standing half-wave has wavelength $\lambda_1 = 2 L_0$, giving **fundamental surge frequency** $f_n = c_s / (2 L_0)$:

$$f_n = \frac{1}{2}\sqrt{\frac{k}{m_a}} = \frac{1}{2}\sqrt{\frac{d^4\,G / (8 D^3 N_a)}{(\pi^2 / 4)\rho\,d^2\,D\,N_a}} = \frac{d}{2\pi\,D^2\,N_a}\sqrt{\frac{G}{2\,\rho}} \quad [\text{Hz}].$$

To prevent violent coil-clash resonance against higher cam harmonics, valve-spring practice keeps $f_n \ge 15\text{–}20\,f_{\text{exc}}$ (if one end is free and the other fixed, the quarter-wave mode halves $f_n$ to $\frac{1}{4}\sqrt{k/m_a}$).

Separately, a tall compression spring can buckle sideways before reaching solid height. Unlike a solid Euler column, a helical spring exhibits large **transverse shear compliance** alongside flexural compliance. Solving Haringx's coupled flexural–shear buckling ODE for an equivalent beam of bending rigidity $\alpha_b$, shear rigidity $\gamma_s$, and end-condition length factor $\alpha$ ($\alpha = 0.5$ fixed–fixed parallel plates, $0.707$ fixed–pivoted, $1.0$ pivoted–pivoted) gives critical buckling deflection $y_{\text{cr}} = L_0 C_1'\left\{1 - \sqrt{1 - \frac{C_2'}{(\alpha L_0 / D)^2}}\right\}$, where $C_1' = \frac{E}{2(E - G)}$ and $C_2' = \frac{2\pi^2(E - G)}{2G + E}$. The radical becomes imaginary—guaranteeing **absolute stability against buckling at every deflection up to solid height**—whenever:

$$\frac{\alpha\,L_0}{D} < \sqrt{C_2'} \implies L_0 < \frac{\pi\,D}{\alpha}\sqrt{\frac{2(E - G)}{2G + E}} \approx 2.63\,\frac{D}{\alpha} \quad (\text{steel, }\nu \approx 0.29).$$

## 4. Quantitative Scaling & Regime Comparison

| Spring Design Limit | Dimensionless / Geometric Parameter | Governing Equation | Practical Design Boundary |
| --- | --- | --- | --- |
| Wire curvature & manufacturability | Spring index $C = D / d$ | $K_B = \frac{4C+2}{4C-3}$; $\tau = K_B\frac{8FD}{\pi d^3}$ | Keep $4 \le C \le 12$ ($C = 6\text{–}10$ preferred) |
| Axial stiffness & clash margin | Active coils $N_a$, solid height $L_s$ | $k = \frac{d^4 G}{8 D^3 N_a}$; $L_s = d N_t$ (sq. & ground) | Maintain $\ge 15\%$ clash allowance above $L_s$ |
| Lateral elastic buckling | Slenderness $L_0 / D$, seat factor $\alpha$ | Absolute stability $L_0 < 2.63\,D / \alpha$ | $L_0 < 5.26\,D$ (fixed–fixed) or guide over rod |
| Dynamic surge resonance | Excitation $f_{\text{exc}}$ vs. surge $f_n$ | $f_n = \frac{d}{2\pi D^2 N_a}\sqrt{\frac{G}{2\rho}}$ (fixed–fixed) | Keep $f_n \ge 15\text{–}20\,f_{\text{exc}}$ |
| Cyclic shear fatigue (Zimmerli) | Fluctuating $(\tau_a, \tau_m)$, peening | Goodman / Sines with $S_{su} \approx 0.67\,S_{ut}$ | Shot-peening lifts endurance $\sim 20\text{–}30\%$ |

## 5. Worked Example: Helical Spring Stress, Stiffness, Buckling, and Surge

Consider a squared-and-ground steel compression spring ($d = 3.50\text{ mm}$, $D = 28.0\text{ mm}$, $N_a = 12$, $G = 79.3\text{ GPa}$, $\rho = 7850\text{ kg/m}^3$) carrying $F = 350\text{ N}$:

1. **Index and Bergsträsser vs. Wahl factor:** $C = 28.0 / 3.50 = 8.00$, giving $K_B = \frac{34}{29} = 1.1724$ (within $1.0\%$ of Wahl $K_W = 1.1840$).
2. **Peak inner-coil shear stress:** $\tau_{\max} = 1.1724\,\frac{8(350)(28.0)}{\pi(3.50)^3} = 682.4\text{ MPa}$.
3. **Spring rate, deflection, and buckling bound:** $k = \frac{3.50^4(79{,}300)}{8(28.0)^3(12)} = 5.647\text{ N/mm}$, so $y = 350 / 5.647 = 61.98\text{ mm}$; fixed–fixed absolute stability requires $L_0 < 5.26 \times 28.0 = 147.3\text{ mm}$.
4. **Fundamental axial surge frequency:** $f_n = \frac{0.0035}{2\pi(0.028)^2(12)}\sqrt{\frac{79.3 \times 10^9}{2(7850)}} = 133.1\text{ Hz}$.

## 6. Model Breakdown & Field/Tribology Confounders

1. **Extension-spring hook bending–torsion failures:** Over $75\%$ of extension-spring failures fracture at the sharp bend radius of the end hook (where curved-beam bending and torsion combine at small $r_1 / d$), not in the helical body; standard body $\tau_{\max}$ underestimates hook stress dramatically.
2. **High-temperature stress relaxation and creep:** Music wire loses preload permanently above $\sim 120\,^\circ\text{C}$ as dislocations thermally relax shear stress; hot environments require chrome-vanadium, chrome-silicon, or nickel-superalloy wires.
3. **Guide-rod friction wear and coil fretting:** Supporting a slender spring ($L_0 > 5.26\,D$) inside a sleeve or over a guide rod introduces sliding contact abrasion, hysteresis damping, and fretting microcracks that shorten fatigue life.
4. **Surface decarburization and hydrogen embrittlement:** Electroplating carbon spring steel without post-bake hydrogen relief causes delayed brittle fracture well below static torsional yield $S_{sy}$.

All wire diameters, coil counts, and modulus values are synthetic teaching examples and do not certify spring manufacturing lots or valve-train durability.
