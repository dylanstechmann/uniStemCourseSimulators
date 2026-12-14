# Cumulative Quantitative Synthesis: Multi-Mode Transport Limits

**Course:** Heat and Mass Transfer (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no facility design approval or safety-case certification claims.

## 1. End-to-End Conservation and Asymptotic Sanity Checks

Engineering analysis across conduction, convection, radiation, and mass transfer relies on two complementary verifications: (1) chaining individual rate laws cleanly with consistent SI units, and (2) checking that every formula collapses to exact physical limits as parameters approach zero or infinity. Key asymptotic invariants include:
- **Zero-thickness wall ($L \to 0$):** $R_{\text{wall}} \to 0$ and $T_s$ continuity is recovered; in transient conduction ($Bi \to 0$), temperature becomes spatially uniform.
- **Infinite fin ($mL \to \infty$):** $\tanh(mL) \to 1$, so heat rate saturates at $\sqrt{hPkA_c}\,\theta_b$ and efficiency decays as $(mL)^{-1}$.
- **Heat exchanger limits:** as $\text{NTU} \to 0$, $\varepsilon \to \text{NTU}$ ($q \to UA\,\Delta T_{\max}$); as $C_r \to 0$, counterflow and parallel flow converge to $1 - e^{-\text{NTU}}$.
- **Radiative shield limit:** adding $N$ equal-emissivity shields reduces parallel-plate flux strictly by $(N + 1)^{-1}$.
- **Diffusion–reaction limits:** as Thiele modulus $\phi \to 0$, $\eta_{\text{cat}} \to 1$ (kinetic control); as $\phi \to \infty$, $\eta_{\text{cat}} \to 1/\phi$ (diffusion control).

## 2. Chained Multi-Physics Audit Problem

Consider a synthetic heated cylindrical conduit ($D = 0.030\text{ m}$, $L = 2.00\text{ m}$, wall thickness $t_w = 0.0040\text{ m}$, $k_w = 24.0\text{ W}/(\text{m}\cdot\text{K})$) carrying turbulent gas ($Re_D = 30{,}000$, $Pr = 0.710$, $k_f = 0.0280\text{ W}/(\text{m}\cdot\text{K})$, $\rho c_p = 1160\text{ J}/(\text{m}^3\cdot\text{K})$, $Le = 1.10$). Inside, fluid bulk temperature is $T_m = 320.0\text{ K}$ and the outer wall radiates to a large surrounding enclosure ($T_{\text{sur}} = 300.0\text{ K}$, $\varepsilon = 0.800$, $T_{\text{wall,out}} = 450.0\text{ K}$) while a separate parallel counterflow unit ($C_{\min} = 400.0\text{ W/K}$, $C_r = 0.500$, $UA = 600.0\text{ W/K}$, $\Delta T_{\text{in}} = 100.0\text{ K}$) recovers heat:
1. Internal convection: $Nu_D = 0.023(30{,}000)^{0.8}(0.710)^{0.4} = 76.50$, giving $h_i = \frac{76.50 \times 0.0280}{0.030} = 71.40\text{ W}/(\text{m}^2\cdot\text{K})$.
2. Chilton–Colburn mass transfer: $h_m = \frac{71.40}{1160(1.10)^{2/3}} = 0.05776\text{ m/s}$.
3. Outer radiative flux: $q''_{\text{rad}} = 0.800(5.67037 \times 10^{-8})(450^4 - 300^4) = 1492.7\text{ W/m}^2$.
4. Exchanger effectiveness and heat rate: $\text{NTU} = 1.500$, $\varepsilon = \frac{1 - e^{-0.750}}{1 - 0.5 e^{-0.750}} = 0.6889$, so $\dot{Q} = 0.6889(400.0)(100.0) = 27{,}556\text{ W}$.

## 3. Model Assumptions and Scope Boundaries

Chaining linearized resistances, constant fluid properties, and lumped radiative surfaces omits nonlinear property coupling and 2D axial end conduction. Synthetic pedagogical models only.
