# Spur and Helical Gears: Involute Kinematics, AGMA Bending, and Contact Stress

**Course:** Mechanical Design (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no AGMA 2001/2101 commercial gearbox rating claim or tooth-profile manufacturing specification.

## 1. Involute Kinematics and Transmitted Mesh Loads

Conjugate involute gear teeth transmit power smoothly at a strictly constant angular velocity ratio $m_G = \omega_p / \omega_g = Z_g / Z_p$ even when manufacturing tolerances or shaft deflections shift the center distance slightly. In metric sizing with transverse module $m_t$ ($\text{mm/tooth}$) and tooth count $Z$, pitch diameter is $d = m_t Z$. Transmitting steady power $P_{\text{kW}}$ at pinion speed $n_p$ ($\text{rpm}$) produces torque $T$, tangential mesh force $W_t$, and pitch-line speed $V$:

$$T = \frac{30{,}000\,P_{\text{kW}}}{\pi\,n_p} \quad [\text{N}\cdot\text{m}], \qquad W_t = \frac{2000\,T}{d_p} \quad [\text{N}], \qquad V = \frac{\pi\,d_p\,n_p}{60{,}000} \quad [\text{m/s}],$$

with $d_p$ in millimeters. Because tooth flanks push along the pressure angle $\phi$ (commonly $20^\circ$), total normal contact force is $W_n = W_t / \cos\phi$, generating a radial separating force $W_r = W_t\tan\phi$ on shafts and bearings (plus axial thrust $W_a = W_t\tan\psi$ for helical gears of helix angle $\psi$).

## 2. AGMA Bending Stress ($\sigma_b$) and Pitting Contact Stress ($\sigma_c$)

Spur and helical gears fail primarily by two independent fatigue modes—**tooth root bending fracture** and **flank subsurface Hertzian pitting**—evaluated respectively by the metric AGMA equations:

$$\sigma_b = W_t\,K_o\,K_v\,K_s\,\frac{1}{b\,m_t}\,\frac{K_H\,K_B}{J} \quad [\text{MPa}], \qquad \sigma_c = C_p\,\sqrt{W_t\,K_o\,K_v\,K_s\,\frac{K_H}{d_p\,b}\,\frac{Z_R}{I}} \quad [\text{MPa}],$$

where $b$ is face width (mm), $K_o, K_v, K_s, K_H, K_B, Z_R$ capture overload, dynamic pitch-line vibration, size, face-load distribution, rim backup, and surface condition, $J$ and $I$ are bending and pitting geometry factors, and $C_p = 191\text{ }\sqrt{\text{MPa}}$ is the steel-on-steel elastic coefficient.

## 3. First-Principles Derivation

### A. Fundamental Law of Gearing and Involute Tooth Geometry

For two mating rigid tooth profiles rotating about fixed centers $O_1, O_2$ at angular speeds $\omega_1, \omega_2$ to remain in continuous smooth contact without penetrating or separating, their velocity components along the **common normal** at the contact point $C$ must be identical:

$$v_{C1,n} = \omega_1\,d_1 = \omega_2\,d_2 = v_{C2,n},$$

where $d_1$ and $d_2$ are perpendicular lever arms dropped from $O_1$ and $O_2$ onto the common normal line. Let the common normal intersect the line of centers $O_1 O_2$ at the **pitch point** $P$. By right-triangle similarity, $d_1 / d_2 = O_1 P / O_2 P$, which immediately proves the **Fundamental Law of Gearing**:

$$\frac{\omega_1}{\omega_2} = \frac{O_2 P}{O_1 P} = \text{const} \iff \text{the common normal passes through a fixed pitch point } P \text{ at every instant}.$$

The **involute of a circle**—traced by the taut end of a string unwinding from a base circle of radius $r_b$—automatically satisfies this theorem because the taut string is always perpendicular to the involute flank and simultaneously tangent to both base circles along a single straight **line of action** inclined at pressure angle $\phi$, with $r_b = r_p\cos\phi$. Consequently, if shaft deflection or housing tolerances increase center distance from $C$ to $C'$, the fixed base circles ($r_{b1}, r_{b2}$) merely establish a new operating pressure angle $\cos\phi' = \frac{r_{b1} + r_{b2}}{C'}$ while keeping the velocity ratio $\omega_1 / \omega_2 = r_{b2} / r_{b1}$ **mathematically exact**! To ensure smooth continuous hand-off before the leading tooth disengages, the **contact ratio** $m_p = L_{ab} / (\pi m_t\cos\phi)$ (length of action divided by base pitch) must exceed $1.2$ (typically $1.4\text{–}1.7$ for spur gears).

### B. Lewis Cantilever Beam Derivation to AGMA Root Bending Stress ($\sigma_b$)

Wilfred Lewis (1892) modeled a single spur-gear tooth of face width $b$ as a uniform-strength parabolic cantilever beam of thickness $t$ at the critical root fillet loaded at radial distance $h$ by the tangential component $W_t$ (conservatively neglecting the compressive radial component $W_r$, which slightly reduces tensile root stress). At the root cross section (section modulus $I/c = b t^2 / 6$), nominal cantilever bending stress is:

$$\sigma = \frac{M\,c}{I} = \frac{(W_t\,h)(6)}{b\,t^2} = \frac{W_t}{b\,m_t\,\left(\frac{t^2}{6 h m_t}\right)} = \frac{W_t}{b\,m_t\,Y_L},$$

where $Y_L = \frac{t^2}{6 h m_t}$ is the dimensionless **Lewis form factor** determined by inscribing the largest parabola tangent to the tooth root fillets (using right-triangle geometry $x = t^2 / (4h) \implies Y_L = \frac{2x}{3 m_t}$). Notice that $Y_L$ depends *solely* on tooth count $Z$ and pressure angle $\phi$, independent of module $m_t$.

Real meshing gears deviate from Lewis's static tip-loaded cantilever in three key ways: (1) load sharing across adjacent teeth moves the maximum single-tooth load from the tip down to the **highest point of single-tooth contact (HPSTC)**, shortening $h$; (2) root fillet curvature introduces a Dolan–Broghamer fatigue stress concentration $K_f$; and (3) pitch errors, shaft misalignment, and thin rims amplify load locally. Folding load sharing and root $K_f$ into the **AGMA geometry factor** $J = Y_J / K_f$ and multiplying by empirical operating modifiers transforms Lewis's cantilever directly into AGMA root bending stress:

$$\sigma_b = W_t\,K_o\,K_v\,K_s\,\frac{1}{b\,m_t}\,\frac{K_H\,K_B}{J}.$$

Crucially, $\sigma_b$ scales **linearly** with tangential load $W_t$ and inversely with module $m_t$ and face width $b$.

### C. Hertzian Cylinder-on-Cylinder Contact Derivation to AGMA Pitting Stress ($\sigma_c$)

At the pitch point, two mating involute flanks behave instantaneously as two parallel elastic circular cylinders of face length $b$ pressed together by normal force $W_n = W_t / \cos\phi$, whose local radii of curvature equal the taut unwinding-string lengths from each base circle:

$$\rho_p = \frac{d_p\,\sin\phi}{2}, \qquad \rho_g = \frac{d_g\,\sin\phi}{2} = \frac{m_G\,d_p\,\sin\phi}{2}.$$

From Heinrich Hertz's 3D elasticity solution for two parallel elastic cylinders (moduli $E_p, E_g$, Poisson ratios $\nu_p, \nu_g$), contact flattens into a narrow rectangular strip of half-width $b_H$ carrying a semi-elliptical pressure profile with peak surface pressure $p_{\max} = \frac{2 W_n}{\pi b b_H}$:

$$b_H = \sqrt{\frac{2\,W_n}{\pi\,b}\,\frac{\frac{1-\nu_p^2}{E_p} + \frac{1-\nu_g^2}{E_g}}{\frac{1}{\rho_p} + \frac{1}{\rho_g}}} \implies p_{\max} = \sqrt{\frac{W_n}{\pi\,b}\,\frac{\frac{1}{\rho_p} + \frac{1}{\rho_g}}{\frac{1-\nu_p^2}{E_p} + \frac{1-\nu_g^2}{E_g}}}.$$

Now simplify the combined curvature $\frac{1}{\rho_p} + \frac{1}{\rho_g}$ for external meshing gears ($+$ sign; internal ring gears use $-$):

$$\frac{1}{\rho_p} + \frac{1}{\rho_g} = \frac{2}{d_p\sin\phi}\left(1 + \frac{1}{m_G}\right) = \frac{2}{d_p\sin\phi}\,\frac{m_G + 1}{m_G}.$$

Substitute $W_n = W_t / \cos\phi$ and the combined curvature directly into $p_{\max}$:

$$p_{\max} = \underbrace{\sqrt{\frac{1}{\pi\left(\frac{1-\nu_p^2}{E_p} + \frac{1-\nu_g^2}{E_g}\right)}}}_{C_p}\;\sqrt{\frac{W_t}{d_p\,b\,\underbrace{\left(\frac{\cos\phi\sin\phi}{2}\,\frac{m_G}{m_G + 1}\right)}_{I}}}.$$

This proves from pure continuum elasticity both the exact **elastic coefficient** $C_p$ (for steel-on-steel with $E = 207\text{ GPa}, \nu = 0.292$, $C_p = 191\text{ }\sqrt{\text{MPa}}$) and the **AGMA surface pitting geometry factor** $I = \frac{\cos\phi\sin\phi}{2}\frac{m_G}{m_G + 1}$! Including dynamic/alignment load factors ($K_o K_v K_s K_H Z_R$) recovers the exact AGMA contact stress formula $\sigma_c$. Because peak subsurface Hertzian shear occurs at depth $\approx 0.78\,b_H$ with $\tau_{\max} \approx 0.30\,p_{\max}$, surface pitting scales as $\sqrt{W_t}$—meaning **pitting safety factor $S_H = \sigma_{c,\text{allow}}/\sigma_c$ corresponds to a quadratic load margin $S_H^2$**, whereas bending safety factor $S_F = \sigma_{b,\text{allow}}/\sigma_b$ is linear in load!

## 4. Quantitative Scaling & Regime Comparison

| Gear Failure / Geometry Mode | Scaling with Load & Size | Governing Formula | Comparative Engineering Significance |
| --- | --- | --- | --- |
| Root bending fatigue ($\sigma_b$) | $\sigma_b \propto W_t\,b^{-1}\,m_t^{-1}$ (linear in $W_t$) | $\sigma_b = W_t K_o K_v K_s \frac{K_H K_B}{b m_t J}$ | Catastrophic tooth snap; larger module $m_t$ cures directly |
| Surface pitting fatigue ($\sigma_c$) | $\sigma_c \propto \sqrt{W_t}\,d_p^{-1/2}\,b^{-1/2}$ | $\sigma_c = C_p\sqrt{W_t K_o K_v K_s \frac{K_H Z_R}{d_p b I}}$ | Progressive spalling; depends on $d_p b$ (not $m_t$ directly!) |
| Spur vs. helical gears | Helical overlap $\psi \approx 15^\circ\text{–}30^\circ$ | $W_a = W_t\tan\psi$; higher contact ratio | Quieter, higher $I$ & $J$, but adds axial thrust on bearings |
| Hunting tooth ratio | $\gcd(Z_p, Z_g) = 1$ | Every pinion tooth contacts every gear tooth | Distributes wear evenly; avoids repetitive tooth-error scoring |
| Pinion undercutting limit | $\phi = 20^\circ$ full-depth spur | $Z_{p,\min} \ge 17\text{–}18$ (or profile shift) | Prevents involute tip cutting into root fillet |

## 5. Worked Example: AGMA Bending and Pitting Check

A $20$-tooth metric spur pinion ($m_t = 4.0\text{ mm}, d_p = 80.0\text{ mm}, b = 40.0\text{ mm}$) transmits $P = 20.0\text{ kW}$ at $n_p = 1000\text{ rpm}$ ($K_o = 1.25, K_v = 1.15, K_s = 1.0, K_H = 1.12, K_B = 1.0, J = 0.33, I = 0.110, Z_R = 1.0, C_p = 191\text{ }\sqrt{\text{MPa}}$):

1. **Kinematics and tangential load:**
   $$T = \frac{30{,}000(20.0)}{\pi(1000)} = 190.99\text{ N}\cdot\text{m}, \qquad W_t = \frac{2000(190.99)}{80.0} = 4774.6\text{ N}, \qquad V = \frac{\pi(80.0)(1000)}{60{,}000} = 4.189\text{ m/s}.$$
2. **AGMA tooth root bending stress:**
   $$\sigma_b = 4774.6(1.25)(1.15)\left(\frac{1}{40.0 \times 4.0}\right)\left(\frac{1.12}{0.33}\right) = 145.6\text{ MPa}.$$
3. **AGMA surface pitting contact stress:**
   $$\sigma_c = 191\sqrt{4774.6(1.25)(1.15)\frac{1.12}{80.0 \times 40.0 \times 0.110}} = 191\sqrt{21.838} = 892.6\text{ MPa}.$$

Notice how pitting stress ($892.6\text{ MPa}$) sits close to medium-hardened steel contact limits ($\sim 900\text{–}1100\text{ MPa}$) while bending stress ($145.6\text{ MPa}$) retains substantial margin—illustrating why case-hardening (carburizing/nitriding) is vital for compact high-power gearboxes.

## 6. Model Breakdown & Field/Tribology Confounders

1. **Shaft misalignment and crownless edge loading ($K_H$ explosion):** Even $0.001\text{ rad}$ of shaft slope across a wide face ($b / d_p > 1.2$) shifts contact onto one tooth edge, raising real $K_H$ well above $1.5$ unless teeth are longitudinally crowned or lead-modified.
2. **Scuffing / scoring from flash-temperature film breakdown:** At high pitch-line speeds ($V > 15\text{ m/s}$) and high sliding near tooth tips, Blok flash heating collapses the elastohydrodynamic oil film, causing instantaneous adhesive welding (scuffing) not predicted by $\sigma_b$ or $\sigma_c$.
3. **Dynamic mesh-frequency resonance:** Pitch-spacing errors excite gear-mesh frequency $f_m = Z_p n_p / 60$ and its harmonics; hitting a torsional or housing natural mode amplifies dynamic $K_v$ far beyond empirical ISO/AGMA curves.
4. **Thin-rim web cracking ($K_B > 1$):** When rim backup thickness $t_R$ beneath the tooth root falls below $1.2\,h_t$, cracks propagate radially through the gear web rather than shearing off a single tooth, causing total drivetrain seizure.

All tooth counts, gear factors, and stress numbers are synthetic instructional constructs and provide no AGMA 2001/2101 commercial gearbox rating or manufacturing specification.
