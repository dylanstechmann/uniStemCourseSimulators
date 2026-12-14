# Internal Heat Generation and Extended-Surface Fin Analysis

**Course:** Heat and Mass Transfer (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational reactor-fuel qualification or clinical thermal-ablation claims.

## 1. Steady 1D Conduction with Uniform Heat Generation

When electrical Joule heating, exothermic chemical reaction, or nuclear energy deposition releases heat uniformly at rate $\dot{q}$ ($\text{W/m}^3$) inside a solid, heat flux is no longer constant across the cross-section. Integrating the 1D planar heat diffusion equation $d^2T/dx^2 = -\dot{q}/k$ across a symmetric slab of half-thickness $L$ ($-L \le x \le L$) with zero centerline slope ($dT/dx|_{x=0} = 0$) and convective cooling to $T_\infty$ at $x = \pm L$ gives a parabolic profile:

$$T(x) = T_s + \frac{\dot{q}L^2}{2k}\left(1 - \frac{x^2}{L^2}\right), \qquad T_s = T_\infty + \frac{\dot{q}L}{h},$$

so peak temperature occurs at the symmetry plane $x = 0$: $T_{\max} = T_\infty + \dot{q}L/h + \dot{q}L^2/(2k)$. In a solid cylinder of radius $r_o$ with uniform $\dot{q}$, integrating $\frac{1}{r}\frac{d}{dr}(r\frac{dT}{dr}) = -\dot{q}/k$ yields:

$$T(r) = T_s + \frac{\dot{q}r_o^2}{4k}\left(1 - \frac{r^2}{r_o^2}\right), \qquad T_s = T_\infty + \frac{\dot{q}r_o}{2h}.$$

Comparing planar and cylindrical forms shows that at equal thickness/radius ($L = r_o$), the surface-to-volume ratio halves the cylindrical centerline rise ($\dot{q}r_o^2/(4k)$ vs. $\dot{q}L^2/(2k)$).

## 2. Extended-Surface Fin Differential Equation

Extended surfaces (fins) increase convective heat transfer by enlarging exposed area $A_s$ when convective coefficient $h$ is modest (as in gases). Under the quasi-1D fin approximation—requiring cross-sectional Biot number $Bi_\delta = h(t/2)/k \ll 1$ so transverse temperature gradients are negligible—energy conservation on a uniform cross-section $A_c$ with perimeter $P$ gives:

$$\frac{d^2\theta}{dx^2} - m^2\theta = 0, \qquad \theta(x) = T(x) - T_\infty, \qquad m = \sqrt{\frac{hP}{kA_c}},$$

where $m$ ($\text{m}^{-1}$) combines convective loss strength $hP$ against axial conduction capacity $kA_c$. Solving with base condition $\theta(0) = \theta_b = T_b - T_\infty$ yields three standard tip regimes:
- **Infinitely long fin ($mL \to \infty$):** $\theta(x) = \theta_b e^{-mx}$ and $q_f = \sqrt{hPkA_c}\,\theta_b$.
- **Adiabatic tip ($d\theta/dx|_{x=L} = 0$):** $\theta(x) = \theta_b \frac{\cosh[m(L - x)]}{\cosh(mL)}$ and $q_f = \sqrt{hPkA_c}\,\theta_b \tanh(mL)$.
- **Corrected length ($L_c = L + A_c/P$):** approximates convective tip loss using the adiabatic-tip formula evaluated at $L_c$.

## 3. Fin Efficiency, Effectiveness, and Overall Surface Efficiency

Three dimensionless metrics quantify extended-surface performance:
1. **Fin efficiency $\eta_f$:** ratio of actual heat rate to an ideal isothermal fin held everywhere at base temperature $T_b$:
   $$\eta_f = \frac{q_f}{h A_f \theta_b} = \frac{\tanh(mL_c)}{mL_c}.$$
2. **Fin effectiveness $\varepsilon_f$:** ratio of fin heat rate to the heat rate that would leave the uncovered base area $A_c$:
   $$\varepsilon_f = \frac{q_f}{h A_c \theta_b} = \sqrt{\frac{kP}{hA_c}}\,\tanh(mL_c).$$
   Adding fins is justified only if $\varepsilon_f \gg 2$; consequently, fins are built from high-$k$ metals ($\text{Al}, \text{Cu}$) with thin profiles ($P/A_c$ large) in low-$h$ gas flows.
3. **Overall surface efficiency $\eta_o$:** for an array of total area $A_t = A_b + N A_f$,
   $$\eta_o = 1 - \frac{N A_f}{A_t}(1 - \eta_f), \qquad q_t = \eta_o h A_t \theta_b.$$

## 4. Worked Example: Heated Slab and Pin-Fin Array

Consider a synthetic heated plate ($2L = 0.040\text{ m}$, $k = 20.0\text{ W}/(\text{m}\cdot\text{K})$, $\dot{q} = 5.00 \times 10^5\text{ W/m}^3$) cooled by $h = 250.0\text{ W}/(\text{m}^2\cdot\text{K})$ at $T_\infty = 300.0\text{ K}$:
- Surface temperature: $T_s = 300.0 + \frac{5.00 \times 10^5 \times 0.020}{250.0} = 340.0\text{ K}$.
- Centerline temperature: $T_{\max} = 340.0 + \frac{5.00 \times 10^5 \times 0.020^2}{2(20.0)} = 345.0\text{ K}$.

Separately, consider a cylindrical pin fin ($D = 0.0080\text{ m}$, $L = 0.060\text{ m}$, $k = 180.0\text{ W}/(\text{m}\cdot\text{K})$) in air ($h = 36.0\text{ W}/(\text{m}^2\cdot\text{K})$, $\theta_b = 60.0\text{ K}$) with an adiabatic tip:
- $P/A_c = 4/D = 500.0\text{ m}^{-1}$, so $m = \sqrt{36.0 \times 500.0 / 180.0} = 10.00\text{ m}^{-1}$ and $mL = 0.600$.
- Efficiency $\eta_f = \frac{\tanh(0.600)}{0.600} = 0.8951$, heat rate $q_f = \sqrt{36.0(\pi \times 0.0080)(180.0)(\pi \times 0.0040^2)}(60.0)\tanh(0.600) = 2.916\text{ W}$, and effectiveness $\varepsilon_f = \frac{2.916}{36.0(\pi \times 0.0040^2)(60.0)} = 26.85$.

## 5. Model Assumptions and Scope Boundaries

Quasi-1D fin equations require small transverse Biot number ($Bi_\delta < 0.1$), uniform $h$, constant $k$, and negligible thermal radiation. Internal heat generation profiles assume uniform $\dot{q}$ and fixed boundary $h$. All parameters are synthetic teaching models.
