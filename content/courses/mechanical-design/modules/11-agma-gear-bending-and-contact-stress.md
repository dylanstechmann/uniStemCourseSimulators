# Spur and Helical Gears: Involute Kinematics, AGMA Bending, and Contact Stress

**Course:** Mechanical Design (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no AGMA 2001/2101 commercial gearbox rating claim or tooth-profile manufacturing specification.

## 1. Involute Kinematics and Transmitted Mesh Loads

Conjugate involute gear teeth maintain a constant angular velocity ratio $\omega_p / \omega_g = Z_g / Z_p$ even under slight center-distance variations, because the line of action remains tangent to both base circles along pressure angle $\phi$ (commonly $20^\circ$). In metric module sizing with module $m_t$ (mm/tooth) and tooth count $Z$, pitch diameter is $d = m_t\,Z$. Transmitting power $P$ (kW) at pinion speed $n_p$ (rpm) develops torque $T$ and tangential force $W_t$ at pitch-line speed $V$:

$$T = \frac{30{,}000\,P_{\text{kW}}}{\pi\,n_p} \quad [\text{N}\cdot\text{m}], \qquad W_t = \frac{2000\,T}{d_p} \quad [\text{N}], \qquad V = \frac{\pi\,d_p\,n_p}{60{,}000} \quad [\text{m/s}],$$

where $d_p$ is in millimeters. Total tooth normal force is $W_n = W_t / \cos\phi$, producing a separating radial load $W_r = W_t\tan\phi$ on shafts and bearings.

## 2. AGMA Tooth Root Bending Stress (Lewis Foundation)

Modeling each gear tooth as a cantilever beam subjected to $W_t$ at its tip or highest point of single-tooth contact (HPSTC), AGMA modifies Lewis's bending formula with application overload ($K_o$), dynamic velocity ($K_v$), size ($K_s$), face-load distribution ($K_H$), rim thickness ($K_B$), and bending geometry factor $J$:

$$\sigma_b = W_t\,K_o\,K_v\,K_s\,\frac{1}{b\,m_t}\,\frac{K_H\,K_B}{J} \quad [\text{MPa}],$$

with face width $b$ and module $m_t$ in millimeters and $W_t$ in newtons. Note how $\sigma_b$ scales **linearly** with tangential load $W_t$.

## 3. AGMA Surface Pitting Contact Stress (Hertzian Cylinder Model)

Two curved involute flanks pressed together by $W_n$ experience subsurface Hertzian shear fatigue (surface pitting). Using elastic coefficient $C_p = 191\text{ }\sqrt{\text{MPa}}$ for steel-on-steel gears, surface condition factor $Z_R$, and pitting geometry factor $I = \frac{\cos\phi\sin\phi}{2}\frac{m_G}{m_G + 1}$ (for external spur gears with ratio $m_G = Z_g / Z_p$):

$$\sigma_c = C_p\,\sqrt{W_t\,K_o\,K_v\,K_s\,\frac{K_H}{d_p\,b}\,\frac{Z_R}{I}} \quad [\text{MPa}].$$

Crucially, contact stress scales as $\sqrt{W_t}$, whereas bending stress scales linearly with $W_t$. Consequently, pitting safety factor $S_H = \sigma_{c,\text{allow}} / \sigma_c$ is *quadratic* in allowable stress, and changing $W_t$ by $20\%$ shifts $\sigma_b$ by $20\%$ but shifts $\sigma_c$ by only $9.5\%$.

## 4. Worked Example: AGMA Bending and Pitting Check

A 20-tooth spur pinion ($m_t = 4.0\text{ mm}, d_p = 80.0\text{ mm}, b = 40.0\text{ mm}$) transmits $20.0\text{ kW}$ at $1000\text{ rpm}$ ($K_o = 1.25, K_v = 1.15, K_s = 1.0, K_H = 1.12, K_B = 1.0, J = 0.33, I = 0.110, Z_R = 1.0, C_p = 191\text{ }\sqrt{\text{MPa}}$):

1. **Kinematics and tangential load:** $T = \frac{30{,}000 \times 20.0}{\pi \times 1000} = 190.99\text{ N}\cdot\text{m}$, $W_t = \frac{2000 \times 190.99}{80.0} = 4774.6\text{ N}$, and $V = \frac{\pi(80.0)(1000)}{60{,}000} = 4.189\text{ m/s}$.
2. **AGMA bending stress:** $\sigma_b = 4774.6(1.25)(1.15)\frac{1}{40.0 \times 4.0}\frac{1.12}{0.33} = 145.6\text{ MPa}$.
3. **AGMA pitting contact stress:** $\sigma_c = 191\sqrt{4774.6(1.25)(1.15)\frac{1.12}{80.0 \times 40.0 \times 0.110}} = 837.7\text{ MPa}$.

## 5. Model Assumptions and Scope Boundaries

Simplified AGMA algebraic equations assume uniform rigid tooth-mount alignment as captured by $K_H$, full oil-film elastohydrodynamic lubrication without scoring/scuffing flash-temperature limits, and non-hunting tooth contact without severe housing resonance. All parameters are synthetic instructional constructs and do not certify AGMA gear ratings.
