# Internal Heat Generation and Extended-Surface Fin Analysis

**Course:** Heat and Mass Transfer (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational reactor-fuel qualification or clinical thermal-ablation claims.

## 1. Distributed Volumetric Heating vs. Extended-Surface Augmentation

Two fundamental extensions of steady 1D conduction appear throughout thermal hardware: (1) solids that internally convert electrical, chemical, or radiant energy into thermal power at volumetric rate $\dot{q}$ ($\text{W/m}^3$), where heat flux varies spatially and peak internal temperature sets material limits; and (2) **extended surfaces (fins)** that project from a primary wall into a low-$h$ gas stream to enlarge convective area $A_s$, trading added surface area against an axial conductive temperature drop along the fin.

Because heat flux is no longer spatially constant when $\dot{q} \neq 0$ or when lateral convection drains heat along a fin, simple series thermal resistance formulas from Module 1 cannot be applied directly to the interior of the domain. Instead, both problems require solving second-order ordinary differential equations directly from differential control-volume energy balances and matching boundary fluxes rigorously.

## 2. First-Principles Derivation

### 2.1 Steady 1D Conduction with Uniform Internal Generation $\dot{q}$

Consider a plane wall of thickness $2L$ ($-L \le x \le L$), constant conductivity $k$, and uniform volumetric generation $\dot{q} > 0$. Setting $\partial T / \partial t = 0$ in the planar diffusion PDE yields:

$$\frac{d^2 T}{dx^2} = -\frac{\dot{q}}{k}.$$

Integrating twice with respect to $x$ produces the general parabolic profile:

$$\frac{dT}{dx} = -\frac{\dot{q}}{k}x + C_1, \qquad T(x) = -\frac{\dot{q}}{2k}x^2 + C_1 x + C_2.$$

For **symmetric convective cooling** ($h, T_\infty$ identical at $x = \pm L$), symmetry enforces zero flux at the midplane ($dT/dx|_{x=0} = 0 \implies C_1 = 0$) and equal surface temperatures $T(-L) = T(L) = T_s$. Evaluating $C_2 = T_s + \dot{q}L^2/(2k)$ yields the parabolic temperature profile:

$$T(x) = T_s + \frac{\dot{q}L^2}{2k}\left(1 - \frac{x^2}{L^2}\right).$$

Matching conductive heat flux leaving the solid at $x = L$ to convective heat flux entering the fluid fixes $T_s$ directly from global energy conservation (all energy generated in half-slab $[0, L]$ exits through $x = L$):

$$-k\left.\frac{dT}{dx}\right|_{x=L} = \dot{q}L = h(T_s - T_\infty) \implies T_s = T_\infty + \frac{\dot{q}L}{h}, \qquad T_{\max} = T(0) = T_\infty + \frac{\dot{q}L}{h} + \frac{\dot{q}L^2}{2k}.$$

When the two faces sit at **asymmetric fixed temperatures** $T(-L) = T_1$ and $T(L) = T_2$, solving for $C_1 = \frac{T_2 - T_1}{2L}$ and $C_2 = \frac{T_1 + T_2}{2} + \frac{\dot{q}L^2}{2k}$ gives:

$$T(x) = \frac{\dot{q}L^2}{2k}\left(1 - \frac{x^2}{L^2}\right) + \frac{T_2 - T_1}{2}\frac{x}{L} + \frac{T_1 + T_2}{2}, \qquad x_{\max} = \frac{k(T_2 - T_1)}{2\dot{q}L},$$

showing that the peak shifts toward the warmer boundary and remains strictly inside the slab only if $|x_{\max}| < L$.

In a **solid cylinder** of radius $r_o$ with uniform $\dot{q}$, the radial steady PDE is $\frac{1}{r}\frac{d}{dr}\left(r\frac{dT}{dr}\right) = -\frac{\dot{q}}{k}$. Integrating once gives $r\frac{dT}{dr} = -\frac{\dot{q}r^2}{2k} + C_1$. Bounded temperature at the axis $r = 0$ forces $C_1 = 0$ (eliminating the singular $\ln r$ mode), and a second integration with $T(r_o) = T_s$ plus boundary flux matching $-k\,dT/dr|_{r_o} = \dot{q}r_o / 2 = h(T_s - T_\infty)$ yields:

$$T(r) = T_s + \frac{\dot{q}r_o^2}{4k}\left(1 - \frac{r^2}{r_o^2}\right), \qquad T_s = T_\infty + \frac{\dot{q}r_o}{2h}, \qquad T_{\max} = T_\infty + \frac{\dot{q}r_o}{2h} + \frac{\dot{q}r_o^2}{4k}.$$

Because a cylinder exposes twice the surface-to-volume ratio of a slab at equal $r_o = L$ ($2/r_o$ vs. $1/L$), both its convective rise and internal conductive rise are halved. By the same token, a solid sphere ($n = 2$) reduces the factors further to $\dot{q}r_o/(3h)$ and $\dot{q}r_o^2/(6k)$.

### 2.2 Quasi-1D Extended-Surface Fin Differential Equation and Exact Solutions

Consider a straight fin of uniform cross-sectional area $A_c$, wetted perimeter $P$, length $L$, and constant conductivity $k$ projecting from a wall at $T_b$ into a fluid at $T_\infty$ with uniform $h$. Assuming **transverse isothermality**—valid when the cross-sectional Biot number $Bi_\delta = h\delta / k \ll 1$ (where $\delta = t/2$ is half-thickness for a plate fin or $D/4$ for a pin fin)—temperature varies only along axial coordinate $x$. Balancing axial conduction into slice $[x, x+dx]$ against conduction out at $x + dx$ and lateral convection $h P dx (T - T_\infty)$ yields:

$$q_x - q_{x+dx} - h P dx (T - T_\infty) = 0 \implies -\frac{d}{dx}\left(-k A_c \frac{dT}{dx}\right)dx - h P dx (T - T_\infty) = 0.$$

Defining excess temperature $\theta(x) = T(x) - T_\infty$ and the **fin parameter** $m = \sqrt{h P / (k A_c)}$ ($\text{m}^{-1}$) gives the canonical linear homogeneous fin ODE:

$$\frac{d^2\theta}{dx^2} - m^2\theta = 0, \qquad m = \sqrt{\frac{h P}{k A_c}},$$

with general solution $\theta(x) = C_1 e^{mx} + C_2 e^{-mx}$ (or equivalently $D_1 \cosh[m(L - x)] + D_2 \sinh[m(L - x)]$). Imposing base temperature $\theta(0) = \theta_b = T_b - T_\infty$ and evaluating base heat rate $q_f = -k A_c \left.\frac{d\theta}{dx}\right|_{x=0}$ yields three boundary regimes (writing $M = \sqrt{h P k A_c}\,\theta_b$):

1. **Convective tip** ($-k\left.\frac{d\theta}{dx}\right|_{x=L} = h\theta(L)$): matching $D_2 / D_1 = h/(m k)$ yields the exact solution:
   $$\frac{\theta(x)}{\theta_b} = \frac{\cosh[m(L - x)] + \frac{h}{m k}\sinh[m(L - x)]}{\cosh(m L) + \frac{h}{m k}\sinh(m L)}, \qquad q_f = M\,\frac{\sinh(m L) + \frac{h}{m k}\cosh(m L)}{\cosh(m L) + \frac{h}{m k}\sinh(m L)}.$$
2. **Adiabatic tip** ($\left.\frac{d\theta}{dx}\right|_{x=L} = 0$, setting $h/(mk) \to 0$):
   $$\frac{\theta(x)}{\theta_b} = \frac{\cosh[m(L - x)]}{\cosh(m L)}, \qquad q_f = M\,\tanh(m L).$$
   By the **Harper–Brown corrected-length approximation**, shifting the adiabatic tip length to $L_c = L + A_c / P$ (adding $\delta = t/2$ for a wide plate fin or $D/4$ for a cylindrical pin fin) reproduces the exact convective-tip heat rate within $< 1\%$ whenever $h/(m k) \le 0.25$.
3. **Infinitely long fin** ($m L \to \infty$, where $\tanh(m L) \to 1$): $\theta(x) = \theta_b e^{-mx}$ and $q_f = M = \sqrt{h P k A_c}\,\theta_b$. Because $\tanh(2.65) = 0.990$, extending a fin past $m L \approx 2.65$ yields virtually zero additional heat transfer while adding mass and flow resistance.

### 2.3 Fin Efficiency $\eta_f$, Effectiveness Criterion $\varepsilon_f > 2$, and Array Efficiency $\eta_o$

Comparing actual fin heat rate $q_f$ to an ideal isothermal fin held everywhere at $\theta_b$ over surface area $A_f = P L_c$ defines **fin efficiency**:

$$\eta_f = \frac{q_f}{h A_f \theta_b} = \frac{\sqrt{h P k A_c}\,\theta_b\,\tanh(m L_c)}{h P L_c \theta_b} = \frac{\tanh(m L_c)}{m L_c}.$$

As $m L_c \to 0$, $\tanh(m L_c) \approx m L_c - \frac{1}{3}(m L_c)^3$, so $\eta_f \to 1$; as $m L_c$ grows large, $\eta_f \sim (m L_c)^{-1}$ decays hyperbolically.

Comparing $q_f$ to the heat rate that would leave the bare wall footprint $A_c$ without a fin defines **fin effectiveness**:

$$\varepsilon_f = \frac{q_f}{h A_c \theta_b} = \sqrt{\frac{k P}{h A_c}}\,\tanh(m L_c) = \eta_f \frac{A_f}{A_c}.$$

For a wide rectangular plate fin of thickness $t = 2\delta$ ($W \gg t$), $P / A_c \approx 2/t = 1/\delta$, so $m = \sqrt{h / (k \delta)}$, $h/(m k) = \sqrt{Bi_\delta}$, and the effectiveness collapses directly to the transverse Biot number $Bi_\delta = h\delta / k$:

$$\varepsilon_f = \frac{1}{\sqrt{Bi_\delta}}\,\tanh(m L_c) \qquad \left(\text{exact convective tip: } \varepsilon_f = \frac{1}{\sqrt{Bi_\delta}}\,\frac{\sinh(m L) + \sqrt{Bi_\delta}\cosh(m L)}{\cosh(m L) + \sqrt{Bi_\delta}\sinh(m L)}\right).$$

This identity proves the classic **design criterion $\varepsilon_f > 2$**: even for an infinitely long fin ($\tanh \to 1$), $\varepsilon_f > 2$ requires $Bi_\delta < 1/4$, and achieving high effectiveness ($\varepsilon_f \gtrsim 10$) requires $Bi_\delta \ll 0.01$—high-$k$ alloys, thin profiles (large $P/A_c$), and low-$h$ gas streams. Conversely, installing thick low-$k$ fins in high-$h$ boiling or liquid flows can yield $\varepsilon_f < 1$, turning the fin into an insulator!

For an array of $N$ identical fins attached to prime unfinned wall area $A_b$ with total surface area $A_t = A_b + N A_f$, summing prime and fin heat rates defines **overall surface efficiency $\eta_o$**:

$$q_t = h A_b \theta_b + N \eta_f h A_f \theta_b = h A_t \theta_b \left[1 - \frac{N A_f}{A_t}(1 - \eta_f)\right] \implies \eta_o = 1 - \frac{N A_f}{A_t}(1 - \eta_f).$$

## 3. Quantitative Scaling and Regime Comparison

| Configuration / Regime | Governing Parameter | Peak / Performance Formula | Asymptotic Behavior | Engineering Interpretation |
| --- | --- | --- | --- | --- |
| Symmetric slab with $\dot{q}$ | $\dot{q}L^2 / (2k)$ | $T_{\max} - T_\infty = \frac{\dot{q}L}{h} + \frac{\dot{q}L^2}{2k}$ | Internal drop $\propto L^2$ | Halving thickness cuts internal $\Delta T$ by $4\times$ |
| Solid cylinder with $\dot{q}$ | $\dot{q}r_o^2 / (4k)$ | $T_{\max} - T_\infty = \frac{\dot{q}r_o}{2h} + \frac{\dot{q}r_o^2}{4k}$ | Half of slab rise at $r_o = L$ | Higher surface-to-volume ratio ($2/r_o$ vs. $1/L$) |
| Short fin ($m L_c < 0.5$) | $\eta_f = \tanh(m L_c)/(m L_c)$ | $\eta_f > 0.92$, $q_f \approx h P L_c \theta_b$ | Nearly isothermal at $T_b$ | Area-limited; lengthening fin raises $q_f$ linearly |
| Optimal-volume plate fin | $m L_c \approx 1.419$ | $\eta_f \approx 0.627$ | Maximizes $q_f$ per unit fin mass | Standard lightweight heat-sink target |
| Long fin ($m L_c > 2.65$) | $\tanh(m L_c) > 0.99$ | $q_f \to \sqrt{h P k A_c}\,\theta_b$ | Tip sits near $T_\infty$ | Extra length wastes material and adds drag |
| High-$h$ liquid fin ($Bi_\delta \ge 0.25$) | $\varepsilon_f \le Bi_\delta^{-1/2}$ | $\varepsilon_f \le 2$ (can fall $< 1$) | Quasi-1D breaks down ($Bi_\delta > 0.1$) | Fins counterproductive; enhance $h$ directly instead |

## 4. Worked Example: Heated Slab and Pin-Fin Array

Consider a synthetic heated plate ($2L = 0.040\text{ m}$, $k = 20.0\text{ W}/(\text{m}\cdot\text{K})$, $\dot{q} = 5.00 \times 10^5\text{ W/m}^3$) cooled symmetrically by $h = 250.0\text{ W}/(\text{m}^2\cdot\text{K})$ at $T_\infty = 300.0\text{ K}$:
- Boundary flux balance: $q''_s = \dot{q}L = (5.00 \times 10^5)(0.020) = 10{,}000\text{ W/m}^2$, giving surface temperature $T_s = 300.0 + \frac{10{,}000}{250.0} = 340.0\text{ K}$.
- Internal parabolic rise: $\Delta T_{\text{int}} = \frac{\dot{q}L^2}{2k} = \frac{5.00 \times 10^5 \times 0.020^2}{2(20.0)} = 5.0\text{ K}$, giving centerline $T_{\max} = 345.0\text{ K}$. Note that $Bi = h L / k = 0.250$, explaining why the external convective drop ($40.0\text{ K}$) exceeds the internal conductive drop ($5.0\text{ K}$) by $2 / Bi = 8\times$.

Separately, consider a cylindrical pin fin ($D = 0.0080\text{ m}$, $L = 0.060\text{ m}$, $k = 180.0\text{ W}/(\text{m}\cdot\text{K})$) in air ($h = 36.0\text{ W}/(\text{m}^2\cdot\text{K})$, $\theta_b = 60.0\text{ K}$) with an adiabatic tip:
- Cross-sectional Biot check: $Bi_\delta = h(D/4)/k = 36.0(0.0020)/180.0 = 4.00 \times 10^{-4} \ll 0.1$ (quasi-1D strictly valid).
- $P/A_c = 4/D = 500.0\text{ m}^{-1}$, so $m = \sqrt{36.0 \times 500.0 / 180.0} = 10.00\text{ m}^{-1}$ and $mL = 0.600$.
- Efficiency $\eta_f = \frac{\tanh(0.600)}{0.600} = 0.8951$, heat rate $q_f = \sqrt{36.0(\pi \times 0.0080)(180.0)(\pi \times 0.0040^2)}\,(60.0)\tanh(0.600) = 2.916\text{ W}$, and effectiveness $\varepsilon_f = \frac{2.916}{36.0(\pi \times 0.0040^2)(60.0)} = 26.85 \gg 2$. Including convective tip loss via $L_c = 0.060 + 0.0020 = 0.0620\text{ m}$ raises $q_f$ slightly by $2.6\%$ to $2.993\text{ W}$.

## 5. Model Breakdown and Experimental Confounders

- **Two-dimensional base depression and root constriction:** Attaching a high-heat-flux fin depresses the prime wall temperature directly beneath the fin root relative to the unfinned base, reducing actual $q_f$ when $Bi_\delta > 0.1$ or when wall thickness is thin relative to fin spacing.
- **Non-uniform convective coefficient $h(x)$ along fin channels:** Developing hydrodynamic and thermal boundary layers between closely spaced fins cause $h(x)$ to peak near the leading edge and drop sharply in the stagnant root corner, violating uniform-$h$ ODE integration.
- **Fin-to-fin boundary-layer interference and radiation trapping:** Narrowing fin pitch to boost $N A_f$ eventually merges adjacent thermal boundary layers, choking buoyant or pressure-driven flow and trapping thermal radiation inside deep inter-fin cavities.
- **Contact resistance at pressed or brazed fin joints:** Mechanical fin attachments introduce interface resistance $R''_{t,c}$ at $x = 0$, lowering the true fin base excess temperature $\theta(0) < \theta_b$ and degrading apparent $\eta_f$ in experiments.
- **Temperature-dependent electrical resistivity $\rho_e(T)$ in Joule heating:** In real metallic conductors, $\dot{q} = J^2 \rho_e(T)$ increases with local temperature, feeding positive thermal runaway and skewing profiles above the constant-$\dot{q}$ parabolic bound.

All geometries, generation rates, and convection coefficients above are synthetic teaching parameters without operational reactor-fuel qualification or clinical thermal-ablation claims.
