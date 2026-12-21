# Linear Elastic Fracture Mechanics (LEFM) and Paris Law Crack Growth

**Course:** Mechanical Design (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE certification, nondestructive-inspection (NDE) qualification, or aerospace/pressure-vessel regulatory sign-off.

## 1. Mode I Stress Intensity Factor $K_I$ and Plane-Strain Toughness $K_{Ic}$

Manufactured engineering parts inevitably harbor microvoids, non-metallic inclusions, weld lack-of-fusion, or surface tool scratches. Classical stress concentration factors $K_t = 1 + 2\sqrt{a/\rho}$ diverge toward infinity as a crack-tip root radius $\rho \to 0$, rendering local peak stress unusable for sharp cracks. George Irwin resolved this impasse by showing that every linear-elastic sharp crack shares the same universal inverse-square-root near-tip stress singularity whose scalar amplitude—the **Mode I (opening) stress intensity factor** $K_I$—uniquely governs fracture onset:

$$K_I = Y\,\sigma\,\sqrt{\pi a} \quad \left[\text{MPa}\sqrt{\text{m}}\right],$$

where $\sigma$ is remote nominal tensile stress, $a$ is the *half-length* of an internal center crack (or full depth of an edge crack), and $Y$ is a dimensionless geometry factor ($Y = 1.0$ for a central crack in an infinite plate, $Y \approx 1.12$ for a shallow edge crack). Always convert $a$ into **meters** when $\sigma$ is in megapascals so units remain strictly $\text{MPa}\sqrt{\text{m}}$.

Unstable brittle fracture occurs once $K_I$ reaches the material's **plane-strain fracture toughness** $K_{Ic}$ (valid when section thickness $B \ge 2.5(K_{Ic}/S_y)^2$ suppresses through-thickness Poisson contraction). Solving for critical flaw depth $a_c$ at operating stress $\sigma$:

$$a_c = \frac{1}{\pi}\left(\frac{K_{Ic}}{Y\,\sigma}\right)^2.$$

Because $a_c \propto \sigma^{-2}$, doubling allowable design stress cuts tolerable crack depth fourfold. High-strength alloys often trade lower $K_{Ic}$ for higher $S_y$, shrinking $a_c$ dangerously close to ultrasonic or eddy-current inspection thresholds.

## 2. Subcritical Fatigue Crack Growth: The Paris–Erdogan Law

Even while $K_{\max} < K_{Ic}$, cyclic tensile stress range $\Delta\sigma = \sigma_{\max} - \sigma_{\min} > 0$ advances an existing crack incrementally each cycle. Across Stage II propagation (above threshold $\Delta K_{\text{th}}$ and below fast tearing near $K_{Ic}$), crack growth rate $da/dN$ follows a log-log power law—the **Paris–Erdogan relation**:

$$\frac{da}{dN} = C\,(\Delta K)^m, \qquad \Delta K = Y\,\Delta\sigma\,\sqrt{\pi a},$$

where $C$ and $m$ (typically $m \approx 2.5\text{–}4.0$ for structural metals) are empirical material parameters. Damage-tolerant design integrates this rate law from initial inspectable flaw size $a_i$ to critical fracture length $a_c$ to quantify remaining safe inspection life $N_f$.

## 3. First-Principles Derivation

### A. Griffith Energy-Release-Rate Criterion ($G_c = K_{Ic}^2 / E'$)

A. A. Griffith formulated brittle fracture as a global thermodynamic energy balance rather than a local stress threshold. Consider a large elastic plate of thickness $B$ held at fixed remote tensile stress $\sigma$ containing a central through-crack of total length $2a$. Creating two stress-free crack faces requires surface energy $U_s = 2(2a B)\gamma_s = 4 a B \gamma_s$, where $\gamma_s$ is specific surface energy per unit area (generalized by Orowan and Irwin to $\gamma_{\text{eff}} = \gamma_s + \gamma_p$ to include localized crack-tip plastic work). Simultaneously, unloading a roughly elliptical zone of width $2a$ and height $\sim 2a$ around the crack releases stored elastic strain energy. From Inglis's exact elasticity solution for an elliptic slit, the potential-energy change per unit thickness is:

$$\frac{\Pi(a) - \Pi_0}{B} = -\frac{\pi\,\sigma^2\,a^2}{E'} + 4\,\gamma_{\text{eff}}\,a,$$

where the effective modulus is $E' = E$ in plane stress (thin sheets) and $E' = \frac{E}{1 - \nu^2}$ in plane strain (thick plates). Defining the **elastic energy release rate** $G$ as the mechanical energy available per unit increment of newly created crack-plane area $dA = B\,d(2a) = 2B\,da$:

$$G = -\frac{1}{B}\frac{\partial \Pi_{\text{el}}}{\partial (2a)} = \frac{1}{2}\frac{\partial}{\partial a}\!\left(\frac{\pi\,\sigma^2\,a^2}{E'}\right) = \frac{\pi\,\sigma^2\,a}{E'}.$$

Fracture becomes thermodynamically spontaneous when $G$ reaches the material's critical crack-extension resistance $G_c = 2\gamma_{\text{eff}}$, yielding Griffith's inverse-square-root fracture stress $\sigma_f = \sqrt{\frac{E' G_c}{\pi a}}$. Recognizing that for an infinite-plate center crack ($Y = 1$), $K_I = \sigma\sqrt{\pi a}$ gives $\pi\sigma^2 a = K_I^2$, Irwin proved via virtual crack-closure work that this equivalence holds for *every* crack geometry $Y$:

$$G = \frac{K_I^2}{E'}, \qquad G_{Ic} = \frac{(1 - \nu^2)\,K_{Ic}^2}{E} \;\;(\text{plane strain}).$$

Thus the local singular stress amplitude $K_I$ and the global thermodynamic energy release rate $G$ are mathematically equivalent descriptors of elastic crack driving force.

### B. Irwin Mode-I Crack-Tip Field and Small-Scale-Yielding Bound

Using Westergaard complex stress potentials near a traction-free Mode-I crack tip in polar coordinates $(r, \theta)$ measured from the tip, the leading $r^{-1/2}$ stress field is universally:

$$\begin{aligned}
\sigma_{xx}(r,\theta) &= \frac{K_I}{\sqrt{2\pi r}}\cos\frac{\theta}{2}\left(1 - \sin\frac{\theta}{2}\sin\frac{3\theta}{2}\right), \\
\sigma_{yy}(r,\theta) &= \frac{K_I}{\sqrt{2\pi r}}\cos\frac{\theta}{2}\left(1 + \sin\frac{\theta}{2}\sin\frac{3\theta}{2}\right), \\
\tau_{xy}(r,\theta) &= \frac{K_I}{\sqrt{2\pi r}}\cos\frac{\theta}{2}\sin\frac{\theta}{2}\cos\frac{3\theta}{2}.
\end{aligned}$$

Along the crack plane ($\theta = 0$), $\sigma_{xx} = \sigma_{yy} = K_I / \sqrt{2\pi r}$ and $\tau_{xy} = 0$. Setting $\sigma_{yy} = S_y$ gives the first-order plane-stress plastic-zone radius $r_y = \frac{1}{2\pi}\left(\frac{K_I}{S_y}\right)^2$; forcing load redistribution across the yielded tip doubles the Irwin-adjusted plane-stress plastic-zone diameter to $2 r_y$, with effective plastic radius $r_{p,\text{ps}} = \frac{1}{\pi}\left(\frac{K_I}{S_y}\right)^2$. In thick **plane-strain** plates, out-of-plane constraint induces triaxial tension $\sigma_{zz} = \nu(\sigma_{xx} + \sigma_{yy}) = 2\nu\,\sigma_{yy}$, suppressing von Mises shear stress to $\sigma' = (1 - 2\nu)\sigma_{yy}$ ($\approx 0.4\,\sigma_{yy}$ for $\nu = 0.30$) and raising effective local yield stress by a factor $\sim \sqrt{3}$–$2.5$:

$$r_{p,\text{p}\varepsilon} \approx \frac{1}{6\pi}\left(\frac{K_I}{S_y}\right)^2 \quad (\text{plane strain}) \quad \text{vs.} \quad r_{p,\text{ps}} \approx \frac{1}{2\pi}\left(\frac{K_I}{S_y}\right)^2 \quad (\text{first-order plane stress}).$$

LEFM remains valid only under **small-scale yielding** ($r_p \ll a, B, W - a$), standardized by ASTM E399 as $a, B, (W - a) \ge 2.5\left(\frac{K_{Ic}}{S_y}\right)^2 \approx 47\,r_{p,\text{p}\varepsilon}$. Equating gross yielding ($\sigma = S_y$) against LEFM fracture ($\sigma = K_{Ic}/(Y\sqrt{\pi a})$) also defines the **yield-before-fracture transition flaw size** $a_T = \frac{1}{\pi Y^2}\left(\frac{K_{Ic}}{S_y}\right)^2$: cracks shorter than $a_T$ yield plastically before cleaving, whereas cracks longer than $a_T$ fracture elastically below nominal yield.

### C. Closed-Form Paris-Law Life Integration

Substituting $\Delta K = Y\,\Delta\sigma\,\sqrt{\pi}\,a^{1/2}$ into $\frac{da}{dN} = C(\Delta K)^m$ and assuming constant geometry factor $Y$ over $[a_i, a_c]$ yields a separable differential equation:

$$dN = \frac{da}{C\,(Y\,\Delta\sigma\,\sqrt{\pi})^m\,a^{m/2}}.$$

Integrating from initial flaw $a_i$ to critical size $a_c$ splits into two exact analytical branches:

1. **General metallic case ($m \neq 2$):**
   $$N_f = \frac{1}{C\,(Y\,\Delta\sigma\,\sqrt{\pi})^m}\int_{a_i}^{a_c} a^{-m/2}\,da = \frac{a_c^{1 - m/2} - a_i^{1 - m/2}}{\left(1 - \frac{m}{2}\right) C\,(Y\,\Delta\sigma\,\sqrt{\pi})^m} = \frac{a_i^{1 - m/2} - a_c^{1 - m/2}}{\left(\frac{m}{2} - 1\right) C\,(Y\,\Delta\sigma\,\sqrt{\pi})^m}.$$
2. **Special logarithmic case ($m = 2$):**
   $$N_f = \frac{1}{C\,(Y\,\Delta\sigma\,\sqrt{\pi})^2}\,\ln\!\left(\frac{a_c}{a_i}\right).$$

Inspecting the numerator for $m = 3$ reveals why initial defect size dominates structural life: $a_i^{-1/2} - a_c^{-1/2}$. When $a_c = 16\,a_i$, $a_c^{-1/2} = 0.25\,a_i^{-1/2}$, meaning $75\%$ of total propagation life is already consumed while the crack grows from $a_i$ to $16\,a_i$, and even doubling $K_{Ic}$ (quadrupling $a_c$) increases $N_f$ by far less than cutting $a_i$ in half through finer NDE screening. Moreover, $N_f \propto (\Delta\sigma)^{-m}$ means a $20\%$ increase in cyclic stress range reduces propagation life by $1.20^{-3} = 0.579$ (a $42\%$ loss for $m = 3$).

## 4. Quantitative Scaling & Regime Comparison

| Fracture / Propagation Regime | Controlling Parameter | Governing Relation | Practical Breakdown Limit |
| --- | --- | --- | --- |
| Plane-strain LEFM (thick section) | $B, a, (W-a) \ge 2.5(K_{Ic}/S_y)^2$ | $K_I = Y\sigma\sqrt{\pi a} \le K_{Ic}$, $G_{Ic} = (1-\nu^2)K_{Ic}^2/E$ | Thin sheets show higher apparent toughness $K_c > K_{Ic}$ |
| Plane-stress / EPFM (ductile tough) | $r_p / a \gtrsim 0.05\text{–}0.10$ | Elastic–plastic $J$-integral / CTOD tearing curves | LEFM underpredicts plastic collapse load |
| Stage I near-threshold growth | $\Delta K \lesssim \Delta K_{\text{th}}$ | Crack arrest or ultra-slow growth ($< 10^{-10}\text{ m/cycle}$) | Short-crack Kitagawa–Takahashi anomaly below grain scale |
| Stage II Paris propagation | $\Delta K_{\text{th}} < \Delta K < 0.7 K_{Ic}$ | $da/dN = C(\Delta K)^m$; $N_f \propto a_i^{1-m/2}(\Delta\sigma)^{-m}$ | Non-constant $Y(a/W)$ requires numerical quadrature |
| Stage III unstable tearing | $K_{\max} \to K_{Ic}$ | Rapid acceleration (Forman relation $\propto (K_c - K_{\max})^{-1}$) | Paris law slightly overestimates final few cycles |

## 5. Worked Example: Critical Flaw, Energy Release Rate, and Paris Integration

Consider a synthetic structural alloy plate ($K_{Ic} = 54.0\text{ MPa}\sqrt{\text{m}}$, $E = 210\text{ GPa}$, $\nu = 0.30$, $Y = 1.12$) under remote tensile stress $\sigma = 240\text{ MPa}$, with Paris parameters $C = 1.5 \times 10^{-11}\text{ m/cycle}/(\text{MPa}\sqrt{\text{m}})^3$ and $m = 3.0$:

1. **Critical edge-crack depth and energy release rate:**
   $$a_c = \frac{1}{\pi}\left(\frac{54.0}{1.12 \times 240}\right)^2 = 0.01285\text{ m} = 12.85\text{ mm}, \qquad G_{Ic} = \frac{(1 - 0.30^2)(54.0 \times 10^6)^2}{210 \times 10^9} = 12.64\text{ kJ/m}^2.$$
2. **Closed-form Paris life from $a_i = 1.20\text{ mm}$ to $a_f = 12.0\text{ mm}$ under $\Delta\sigma = 150\text{ MPa}$:**
   With $(Y\Delta\sigma\sqrt{\pi})^3 = (1.12 \times 150 \times 1.77245)^3 = 2.6401 \times 10^7$ and $m/2 - 1 = 0.5$:
   $$N_f = \frac{0.0012^{-0.5} - 0.0120^{-0.5}}{0.5 \times 1.5 \times 10^{-11} \times 2.6401 \times 10^7} = \frac{28.8675 - 9.1287}{1.9801 \times 10^{-4}} = 9.968 \times 10^4\text{ cycles}.$$

## 6. Model Breakdown & Field/Tribology Confounders

1. **Variable geometry factor $Y(a/W)$ in finite widths:** As $a / W$ exceeds $\sim 0.15$, back-face compliance raises $Y(a/W)$ sharply (e.g., $\sec^{1/2}(\pi a / W)$ for center cracks), causing constant-$Y$ closed-form Paris integrals to overestimate remaining life; piecewise numerical integration corrects this bias.
2. **Crack closure, stress-ratio $R$ shifts, and overload retardation:** Plastic wakes left behind an advancing crack prop faces open above $\sigma_{\min}$ (Elber closure), reducing effective $\Delta K_{\text{eff}} = K_{\max} - K_{\text{op}}$; single tensile overloads create compressive residual zones that temporarily retard subsequent growth.
3. **Environmentally assisted cracking (stress-corrosion and corrosion fatigue):** Humid air, seawater chlorides, or hydrogen embrittlement lower threshold $K_{Iscc}$ well below inert $K_{Ic}$ and make $da/dN$ strongly dependent on cyclic loading frequency.
4. **Mixed-mode shear/opening loading and residual weld stresses:** Real flaws rarely orient strictly perpendicular to maximum tension, introducing Mode II/III shear ($K_{II}, K_{III}$) and tensile weld-residual mean stress that keeps cracks open even under nominally compressive cycles.

All flaw sizes, toughness values, and Paris constants are original synthetic instructional inputs and must not be used for fitness-for-service certification, pressure-vessel inspection intervals, or safety sign-off.
