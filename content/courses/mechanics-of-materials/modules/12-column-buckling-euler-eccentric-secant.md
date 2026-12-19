# Column Buckling: Euler Critical Load, Effective Length, Slenderness Ratio, and Eccentric Secant Formula

**Course:** Mechanics of Materials (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no structural code-stamping, clinical, or regulatory claims.

## 1. Bifurcation Instability vs. Material Yielding

Short stocky compression blocks fail by ductile yielding or brittle crushing when axial stress reaches $\sigma_y$ or $\sigma_u$. By contrast, slender elastic columns undergo sudden transverse **buckling** at an axial compressive load well below material yield. Modeling a straight, pin-ended column of length $L$ and minimum bending rigidity $E I_{\min}$ in its slightly deflected equilibrium configuration gives $E I_{\min} v'' + P v = 0$. The smallest non-trivial eigenvalue defines **Euler's critical buckling load**:

$$P_{\text{cr}} = \frac{\pi^2 E I_{\min}}{(K L)^2}, \qquad \sigma_{\text{cr}} = \frac{P_{\text{cr}}}{A} = \frac{\pi^2 E}{(K L / r_{\min})^2} = \frac{\pi^2 E}{\lambda^2},$$

where $r_{\min} = \sqrt{I_{\min} / A}$ is the minimum radius of gyration, $\lambda = K L / r_{\min}$ is the **slenderness ratio**, and $K$ is the theoretical effective-length factor matching inflection-point spacing: $K = 1.0$ (pinned-pinned), $K = 0.5$ (fixed-fixed), $K \approx 0.7$ (fixed-pinned, exact $0.6992$), and $K = 2.0$ (fixed-free flagpole). Notice that an unbraced column always buckles about the **weak axis** ($I_{\min}$), regardless of how stiff the strong axis is.

## 2. Elastic-Inelastic Transition Slenderness

Euler's hyperbola $\sigma_{\text{cr}} = \pi^2 E / \lambda^2$ climbs unboundedly as $\lambda \to 0$, which is unphysical once $\sigma_{\text{cr}}$ reaches the proportional limit or yield strength $\sigma_y$. Equating $\sigma_{\text{cr}} = \sigma_y$ defines the theoretical elastic-inelastic **transition slenderness**:

$$\lambda_c = \pi \sqrt{\frac{E}{\sigma_y}}.$$

Columns with $\lambda > \lambda_c$ buckle elastically at Euler load $P_{\text{cr}}$ (note that substituting higher-strength steel leaves $E$ unchanged and therefore does *not* increase elastic buckling load!). Intermediate columns with $\lambda < \lambda_c$ suffer inelastic buckling governed by the tangent modulus $E_t < E$ or empirical design column curves.

## 3. Imperfect Columns and the Eccentric Secant Formula

Real columns carry initial crookedness or load eccentricity $e$ relative to the centroidal axis. Solving $E I v'' + P v = -P e$ for an eccentrically compressed pin-ended column shows that bending deflection amplifies nonlinearly with $P / P_{\text{cr}}$ as $\sec\left(\frac{K L}{2 r}\sqrt{\frac{P}{E A}}\right) = \sec\left(\frac{\pi}{2}\sqrt{\frac{P}{P_{\text{cr}}}}\right)$. Adding axial compression and amplified extreme-fiber bending produces the **secant formula** for peak compressive stress:

$$\sigma_{\max} = \frac{P}{A}\left[1 + \frac{e\,c}{r^2}\sec\left(\frac{K L}{2 r}\sqrt{\frac{P}{E A}}\right)\right],$$

where $c$ is the extreme fiber distance from the neutral axis on the bending-compression side and the argument of $\sec(\cdot)$ must be evaluated in **radians**. Because $\sigma_{\max}$ varies nonlinearly with $P$, superposition does not hold and a safety factor $n$ must multiply $P$ inside the secant argument ($\sigma_{\max}(n P) = \sigma_y$), not divide $\sigma_{\max}$ post hoc.

## 4. Worked Example: Euler Buckling and Eccentric Secant Stress

Consider a synthetic rectangular steel strut ($b = 50.0\text{ mm}$, $h = 80.0\text{ mm}$, $L = 3.00\text{ m}$, fixed-pinned $K = 0.70$, $E = 200.0\text{ GPa}$, $\sigma_y = 350.0\text{ MPa}$) carrying axial compression $P = 160.0\text{ kN}$ at weak-axis eccentricity $e = 10.0\text{ mm}$:

1. **Weak-axis properties:** $A = 4000\text{ mm}^2$, $I_{\min} = \frac{80(50)^3}{12} = 8.3333 \times 10^5\text{ mm}^4$, $r_{\min} = \frac{50}{\sqrt{12}} = 14.434\text{ mm}$, $c = 25.0\text{ mm}$.
2. **Slenderness and Euler load:** $\lambda = \frac{0.70 \times 3000}{14.434} = 145.49 > \lambda_c = \pi\sqrt{\frac{200{,}000}{350}} = 75.10$ (elastic buckling governs). Thus:
   $$P_{\text{cr}} = \frac{\pi^2 (2.00 \times 10^{11})(8.3333 \times 10^{-7})}{(0.70 \times 3.00)^2} = 373.00\text{ kN}.$$
3. **Secant peak fiber stress:** Argument $\theta = \frac{0.70 \times 3.00}{2 \times 0.014434}\sqrt{\frac{160{,}000}{2.00 \times 10^{11} \times 0.004}} = 1.0288\text{ rad}$, giving $\sec(1.0288) = 1.9374$, $e c / r^2 = 1.200$, and:
   $$\sigma_{\max} = 40.00\left[1 + 1.200(1.9374)\right] = 133.05\text{ MPa}.$$

## 5. Model Boundaries

Euler and secant formulas assume prismatic sections free from local flange/web crippling, linear elasticity ($\sigma_{\max} \le \sigma_y$), and idealized boundary stiffness $K$. This synthetic stability analysis implies no AISC column code qualification.
