# Coupled Multi-Constraint Drivetrain Sizing: Shaft, Gear, Bearing, and Fastener Trade-Offs

**Course:** Mechanical Design (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamp, commercial gearbox certification, or safety release authorization.

## 1. Coupled Load Propagation Across Subsystems

In real powertrains, components cannot be sized in isolation because torque $T = \frac{30{,}000\,P_{\text{kW}}}{\pi\,n}$ and gear tangential mesh force $W_t = \frac{2000\,T}{d_p}$ couple directly across four mechanical interfaces:

1. **Gear flank pitting:** $\sigma_c = C_p\sqrt{\frac{W_t\,K_{\text{load}}}{b\,d_p\,I}} \propto W_t^{1/2}\,d_p^{-1/2}$.
2. **Shaft fatigue (DE-Goodman):** $1/n_f = \frac{16}{\pi d_s^3}\left[\frac{2 K_f M_a}{S_e} + \frac{\sqrt{3}\,T}{S_{ut}}\right]$, where radial gear force $W_t$ also drives bending moment $M_a$ when span $L$ is fixed.
3. **Rolling ball bearing $L_{10}$ life:** Radial load scales with mesh force ($P_b = 1.25\,W_t / 1000$ kN), making bearing endurance cubically sensitive to pitch diameter and speed:
   $$L_{10,\text{hr}} = \frac{10^6}{60\,n}\left(\frac{C_{10}}{1.25\,W_t / 1000}\right)^3 \propto d_p^3\,T^{-3}.$$
4. **Housing flange bolt separation:** Splitting housing force $P_{\text{flange}} = 0.60\,W_t/1000$ kN yields $n_{\text{sep}} = F_i / [(1 - C) P_{\text{flange}}]$.
5. **Single-stop clutch thermal rise:** $\Delta T = E_c / (m_d\,c_p)$ remains **decoupled** from gear pitch diameter $d_p$, depending instead on slip energy $E_c$ and rotor thermal mass $m_d$.

## 2. Hard Constraints vs. Compensating Levers

Multi-constraint sizing enforces all five inequalities simultaneously ($\sigma_c \le 1150\text{ MPa}$, $n_f \ge 1.80$, $L_{10} \ge 15{,}000\text{ h}$, $n_{\text{sep}} \ge 2.20$, $\Delta T \le 45.0\text{ K}$). Surplus safety factor in the shaft ($n_f = 3.5$) never compensates for inadequate bearing $L_{10}$ life! Recognizing which levers are **coupled** vs. **decoupled** avoids wasteful redesign:

- Enlarging pinion pitch diameter $d_p$ by $20\%$ at fixed torque cuts $W_t$ by $16.7\%$, improving gear contact stress, bearing $L_{10}$ life ($1.20^3 = 1.728\times$), and flange separation simultaneously—while leaving shaft torque $T$ and clutch $\Delta T$ unchanged.
- Conversely, raising bearing catalog rating $C_{10}$ or tightening bolt preload $F_i$ cures a single-channel bearing or flange deficit without perturbing gear stress or shaft sizing (within housing envelope limits).

## 3. Worked Example: 25 kW Coupled Drivetrain Audit

Evaluate a synthetic drivetrain with $P = 25.0\text{ kW}$, $n = 1250\text{ rpm}$, $d_p = 90.0\text{ mm}$, $b = 36.0\text{ mm}$, $K_{\text{load}} = 1.60$, $I = 0.110$, $d_s = 38.0\text{ mm}$, $M_a = 250\text{ N}\cdot\text{m}$, $K_f = 1.55$, $S_e = 270\text{ MPa}$, $S_{ut} = 750\text{ MPa}$, $C_{10} = 50.0\text{ kN}$, $F_i = 7.0\text{ kN}$, $C = 0.25$, $E_c = 42{,}000\text{ J}$, and $m_d = 2.60\text{ kg}$:

1. **Torque and tangential load:** $T = \frac{30{,}000(25.0)}{\pi(1250)} = 190.99\text{ N}\cdot\text{m}$, $W_t = \frac{2000(190.99)}{90.0} = 4244.1\text{ N}$.
2. **Five coupled margins:** $\sigma_c = 833.7\text{ MPa} \le 1150$, $n_f = 3.254 \ge 1.80$, $L_{10} = 11162\text{ h} \ge 15{,}000$, $n_{\text{sep}} = 3.67 \ge 2.20$, and $\Delta T = 35.12\text{ K} \le 45.0$.

## 4. Model Assumptions and Scope Boundaries

This algebraic coupling fixes $M_a$ independently of $W_t$ for clarity (in full 3D layouts, $M_a \propto W_t\,L$ couples bending directly to $d_p$ as well) and omits thermal oil-viscosity degradation. All values are synthetic teaching models and provide no PE certification.
