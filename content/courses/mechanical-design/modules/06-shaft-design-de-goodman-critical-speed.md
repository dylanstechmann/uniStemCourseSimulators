# Power Transmission Shafts: DE-Goodman Sizing, Deflection, and Critical Speed

**Course:** Mechanical Design (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamp, rotor-dynamics certification, or operational balancing procedure.

## 1. Combined Rotating Bending and Steady Torsion

A rotating shaft carrying stationary transverse gear, belt, or pulley loads experiences a **completely reversed** bending stress ($M_a = M$, $M_m = 0$) at every revolution because each outer fiber alternates between maximum tension and maximum compression. Meanwhile, steady power transmission imposes a nearly **constant** mean torque ($T_m = T$, $T_a = 0$). Combining distortion-energy (von Mises) equivalent alternating and mean stresses:

$$\sigma_a' = \frac{32\,K_f\,M_a}{\pi\,d^3}, \qquad \sigma_m' = \sqrt{3}\,\frac{16\,K_{fs}\,T_m}{\pi\,d^3}.$$

Substituting $\sigma_a'$ and $\sigma_m'$ into the Modified Goodman equation ($1/n_f = \sigma_a'/S_e + \sigma_m'/S_{ut}$) yields the **DE-Goodman shaft-sizing equation** for minimum solid diameter $d$:

$$d = \left\{\frac{16\,n_f}{\pi}\left[\frac{2\,K_f\,M_a}{S_e} + \frac{\sqrt{3}\,K_{fs}\,T_m}{S_{ut}}\right]\right\}^{1/3}.$$

When alternating torque $T_a$ and mean bending $M_m$ are nonzero, the bracket generalizes with $\sqrt{4(K_f M_a)^2 + 3(K_{fs} T_a)^2}/S_e$ and $\sqrt{4(K_f M_m)^2 + 3(K_{fs} T_m)^2}/S_{ut}$. Always remember to check static von Mises yielding at peak torque/moment as well, and recognize that $S_e$ depends weakly on $d$ via Marin size factor $k_b$, often requiring one quick iteration.

## 2. Stress Concentrations, Stepped Geometry, and Deflection Limits

Shafts require stepped shoulders to locate rolling bearings, keyways or splines to transmit torque, and snap-ring grooves for axial retention. Whenever possible, locate sharp retaining grooves or keyways in low-moment spans, give shoulders generous fillet radii, and keep overall span $L$ compact. Even when fatigue strength satisfies $n_f \ge 2.0$, excessive shaft slope at rolling bearings (typically constrained below $0.0005\text{–}0.002\text{ rad}$) or lateral deflection at spur gear meshes (often $\le 0.05\text{–}0.12\text{ mm}$) can cause premature edge loading; stiffness depends on $EI$ ($\propto d^4$), independent of alloy strength $S_{ut}$.

## 3. Lateral Critical Speed via Rayleigh–Ritz Static Deflection

Spinning shafts possess natural transverse bending frequencies $\omega_n$ where residual rotor unbalance resonates violently. Modeling $N$ mounted gears or pulleys of weights $w_i = m_i g$ whose static gravitational deflections under the shaft's bending stiffness are $y_i$ (all taken positive in the same downward direction for the fundamental mode), equating maximum potential and kinetic energies yields **Rayleigh's upper-bound first critical speed**:

$$\omega_n = \sqrt{\frac{g\,\sum_{i=1}^{N} w_i\,y_i}{\sum_{i=1}^{N} w_i\,y_i^2}} = \sqrt{\frac{g\,\sum_{i=1}^{N} m_i\,y_i}{\sum_{i=1}^{N} m_i\,y_i^2}} \quad [\text{rad/s}], \qquad n_{\text{crit}} = \frac{60\,\omega_n}{2\pi} \quad [\text{rpm}].$$

Standard machine practice keeps operating shaft speed well below $0.5\,n_{\text{crit}}$ (subcritical stiff-shaft design), or transitions rapidly through resonance when supercritical operation is unavoidable. Notice that upgrading from mild steel to alloy steel does *not* raise $n_{\text{crit}}$ because elastic modulus $E \approx 207\text{ GPa}$ is virtually invariant across steels!

## 4. Worked Example: DE-Goodman Diameter and Rayleigh Speed

Size a rotating steel shaft ($n_f = 1.80$, $M_a = 300\text{ N}\cdot\text{m}$, $T_m = 400\text{ N}\cdot\text{m}$, $K_f = 1.60$, $K_{fs} = 1.30$, $S_e = 250\text{ MPa}$, $S_{ut} = 740\text{ MPa}$):

1. **DE-Goodman sizing ($1\text{ N}\cdot\text{m} = 10^3\text{ N}\cdot\text{mm}$):**
   $$d = \left\{\frac{16 \times 1.80}{\pi}\left[\frac{2(1.60)(300{,}000)}{250} + \frac{\sqrt{3}(1.30)(400{,}000)}{740}\right]\right\}^{1/3} = \left\{9.1673\,(3840 + 1217.1)\right\}^{1/3} = 35.80\text{ mm}.$$
2. **Rayleigh critical speed:** Suppose two gears ($m_1 = 10.0\text{ kg}, m_2 = 15.0\text{ kg}$) produce static deflections $y_1 = 0.15\text{ mm}, y_2 = 0.22\text{ mm}$:
   $$\omega_n = \sqrt{\frac{9.81\,(10(1.5 \times 10^{-4}) + 15(2.2 \times 10^{-4}))}{10(1.5 \times 10^{-4})^2 + 15(2.2 \times 10^{-4})^2}} = \sqrt{\frac{9.81 \times 0.00480}{9.51 \times 10^{-7}}} = 222.5\text{ rad/s} \;\; (2125\text{ rpm}).$$

## 5. Model Assumptions and Scope Boundaries

The Rayleigh equation assumes rigid bearings, negligible shaft self-mass (or includes shaft segments as lumped stations), and negligible gyroscopic stiffening. DE-Goodman assumes purely reversed bending and steady torque. All dimensions are synthetic instructional cases, not certified industrial rotor designs.
