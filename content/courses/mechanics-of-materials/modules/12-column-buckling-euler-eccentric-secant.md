# Column Buckling: Euler Critical Load, Effective Length, Slenderness Ratio, and Eccentric Secant Formula

**Course:** Mechanics of Materials (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no structural code-stamping, clinical, or regulatory claims.

## 1. Bifurcation Instability vs. Material Yielding

Short, stocky compression blocks fail by ductile yielding or brittle crushing when axial stress reaches $\sigma_y$ or $\sigma_u$. Slender compression struts, however, lose elastic stability and deflect laterally via sudden **buckling** at nominal compressive stresses far below yield. Balancing internal bending moment against the axial load in a slightly deflected configuration yields the beam-column equation $E I_{\min} v'' + P v = 0$, whose lowest nontrivial eigenvalue gives **Euler's critical buckling load**:

$$P_{\text{cr}} = \frac{\pi^2 E I_{\min}}{(K L)^2}, \qquad \sigma_{\text{cr}} = \frac{P_{\text{cr}}}{A} = \frac{\pi^2 E}{(K L / r_{\min})^2} = \frac{\pi^2 E}{\lambda^2},$$

where $r_{\min} = \sqrt{I_{\min}/A}$ is the minimum radius of gyration, $\lambda = K L / r_{\min}$ is the **effective slenderness ratio**, and $K$ is the effective-length factor matching inflection-point spacing: $K = 1.0$ (pinned–pinned), $K = 0.5$ (fixed–fixed), $K \approx 0.70$ (fixed–pinned, exact $0.6992$), and $K = 2.0$ (fixed–free flagpole). Unless braced independently about its weak axis, a column always buckles about $I_{\min}$.

## 2. Elastic–Inelastic Transition Slenderness and Imperfect Columns

Euler's hyperbola $\sigma_{\text{cr}} = \pi^2 E / \lambda^2$ predicts physically impossible stresses above the proportional limit as $\lambda \to 0$. Equating $\sigma_{\text{cr}} = \sigma_y$ marks the upper yield intersection $\lambda_c = \pi\sqrt{E/\sigma_y}$, while tangency to the J.B. Johnson inelastic parabola occurs at $\lambda_t = \sqrt{2\pi^2 E / \sigma_y}$ (where $\sigma_{\text{cr}} = \sigma_y / 2$). Crucially, substituting higher-strength alloy steel leaves Young's modulus $E$ essentially unchanged and therefore **cannot** raise slender elastic Euler capacity.

Real struts also carry geometric crookedness or axial load eccentricity $e$. Bending deflection grows nonlinearly as $P$ approaches $P_{\text{cr}}$, amplifying extreme-fiber compressive stress according to the **secant formula**:

$$\sigma_{\max} = \frac{P}{A}\left[1 + \frac{e\,c}{r^2}\sec\!\left(\frac{K L}{2 r}\sqrt{\frac{P}{E A}}\right)\right],$$

where $c$ is the extreme fiber distance on the concave compression face and the argument of $\sec(\cdot)$ is strictly in **radians**. Because $\sigma_{\max}$ is nonlinear in $P$, a load safety factor $n$ must multiply $P$ inside the secant argument ($\sigma_{\max}(n P) = \sigma_y$), never merely divide $\sigma_{\max}$ afterward.

## 3. First-Principles Derivation

### A. Beam-Column Eigenvalue Proof Across Boundary Conditions (Including Fixed–Pinned Root)

Consider an initially straight, homogeneous elastic column of length $L$ and minimum bending rigidity $E I$ compressed by concentric axial load $P$ along the $x$-axis. Suppose the column adopts a small transverse buckled profile $v(x)$. On a free body cut at coordinate $x$, the deflected axis displaces the internal axial force $P$ by lever arm $v(x)$, generating internal restoring moment $M(x) = -P v(x)$ (for pinned ends where end moments and shears vanish). Substituting into Euler–Bernoulli flexure $E I\,v''(x) = M(x)$ yields the homogeneous second-order eigenvalue ODE:

$$E I\,v''(x) + P\,v(x) = 0 \implies v''(x) + k^2 v(x) = 0, \qquad k \equiv \sqrt{\frac{P}{E I}}.$$

Its general solution is $v(x) = A\sin(kx) + B\cos(kx)$. Evaluating each ideal support condition determines the critical eigenvalue $kL = \pi / K$:
1. **Pinned–pinned ($v(0) = 0$, $v(L) = 0$):** $v(0) = 0 \implies B = 0$; $v(L) = A\sin(kL) = 0$. Nontrivial buckling ($A \neq 0$) requires $kL = n\pi$ ($n = 1, 2, \dots$). The fundamental mode ($n = 1$) gives $P_{\text{cr}} = \pi^2 E I / L^2$ ($K = 1.0$) with indeterminate amplitude $A$ (pitchfork bifurcation).
2. **Fixed–free flagpole ($v(0) = 0$, $v'(0) = 0$, free tip at $x = L$ with tip offset $\delta$):** Here $M(x) = P(\delta - v)$, so $v'' + k^2 v = k^2 \delta$, giving $v(x) = \delta[1 - \cos(kx)]$. Requiring $v(L) = \delta$ forces $\cos(kL) = 0 \implies kL = \pi/2 \implies P_{\text{cr}} = \frac{\pi^2 E I}{(2L)^2}$ ($K = 2.0$).
3. **Fixed–fixed ($v(0) = v'(0) = v(L) = v'(L) = 0$):** Unknown clamped end moments $M_0$ enter as $v'' + k^2 v = M_0 / (EI)$, giving $v(x) = \frac{M_0}{P}[1 - \cos(kx)]$. Satisfying $v(L) = v'(L) = 0$ requires $kL = 2\pi \implies P_{\text{cr}} = \frac{4\pi^2 E I}{L^2} = \frac{\pi^2 E I}{(0.5 L)^2}$ ($K = 0.5$).
4. **Fixed–pinned ($v(0) = v'(0) = 0$, $v(L) = 0$, $M(L) = 0$):** A horizontal pin reaction $R$ develops to equilibrate base moment $M_0 = R L$, giving $M(x) = -P v(x) + R(L - x)$ and ODE $v'' + k^2 v = \frac{R}{EI}(L - x)$. The general solution is $v(x) = A\sin(kx) + B\cos(kx) + \frac{R}{P}(L - x)$. Applying $v(0) = 0$ gives $B = -\frac{R L}{P}$; applying $v'(0) = 0$ gives $A = \frac{R}{k P}$; finally applying $v(L) = 0$ yields the exact transcendental buckling equation:
   $$\frac{R}{k P}\sin(kL) - \frac{R L}{P}\cos(kL) = 0 \implies \tan(kL) = kL.$$
   Solving numerically yields the smallest positive root $kL = 4.49341$, proving $P_{\text{cr}} = \frac{(4.49341)^2 E I}{L^2} = \frac{20.191\,E I}{L^2}$, which corresponds to effective-length factor $K = \frac{\pi}{4.49341} = 0.69916 \approx 0.70$.

### B. Exact Derivation of the Eccentric Secant Formula

Now offset the compressive load $P$ on a pinned–pinned column ($K = 1$) by radial eccentricity $e$ from the centroidal axis at both ends. At any section $x \in [0, L]$, total bending moment is $M(x) = -P\left(e + v(x)\right)$, yielding the inhomogeneous linear ODE:

$$E I\,v''(x) + P\,v(x) = -P\,e \implies v''(x) + k^2 v(x) = -k^2 e.$$

Adding the particular constant solution $v_p = -e$ to the homogeneous solution gives $v(x) = A\sin(kx) + B\cos(kx) - e$. Applying boundary conditions $v(0) = 0$ gives $B = e$; applying $v(L) = 0$ yields $A\sin(kL) + e\cos(kL) - e = 0$, so:

$$A = e\,\frac{1 - \cos(kL)}{\sin(kL)} = e\,\tan\!\left(\frac{kL}{2}\right).$$

Substituting $A$ and $B$ produces the exact deflected profile and peak midspan deflection at $x = L/2$:

$$v(x) = e\left[\tan\!\left(\frac{kL}{2}\right)\sin(kx) + \cos(kx) - 1\right],$$

$$v_{\max} = v\!\left(\frac{L}{2}\right) = e\left[\frac{\sin^2(kL/2)}{\cos(kL/2)} + \cos\!\left(\frac{kL}{2}\right) - 1\right] = e\left[\sec\!\left(\frac{kL}{2}\right) - 1\right].$$

Hence the maximum internal bending moment at midspan amplifies by exact factor $\sec(kL/2)$:

$$M_{\max} = P\left(e + v_{\max}\right) = P\,e\,\sec\!\left(\frac{kL}{2}\right).$$

Superposing uniform axial compression $P/A$ and extreme-fiber flexural compression $M_{\max} c / I$ (with $I = A r^2$ and $k = \sqrt{P/(EA r^2)}$) proves the eccentric **secant formula**:

$$\sigma_{\max} = \frac{P}{A} + \frac{P e c}{A r^2}\sec\!\left(\frac{L}{2 r}\sqrt{\frac{P}{E A}}\right) = \frac{P}{A}\left[1 + \frac{e\,c}{r^2}\sec\!\left(\frac{K L}{2 r}\sqrt{\frac{P}{E A}}\right)\right].$$

As $P \to P_{\text{cr}}$, the secant argument $\frac{kL}{2} = \frac{\pi}{2}\sqrt{\frac{P}{P_{\text{cr}}}} \to \frac{\pi}{2}$ and $\sec(\cdot) \to \infty$, proving smoothly how finite imperfection converts ideal bifurcation into unbounded asymptotic bending growth.

### C. Euler-to-Johnson Parabolic Transition and Tangent-Modulus Inelastic Buckling

For intermediate slenderness columns where residual rolling stresses and micro-yielding soften stiffness before Euler bifurcation, the classic **J.B. Johnson parabola** bridges full yield at $\lambda = 0$ smoothly into Euler's hyperbola at transition slenderness $\lambda_t$. Propose a quadratic curve $\sigma_{\text{cr},J}(\lambda) = \sigma_y - C\lambda^2$ and demand both value continuity and slope tangency ($C^1$ smoothness) with $\sigma_{\text{Euler}}(\lambda) = \pi^2 E / \lambda^2$ at $\lambda = \lambda_t$:

$$\sigma_y - C\lambda_t^2 = \frac{\pi^2 E}{\lambda_t^2}, \qquad -2 C\lambda_t = -\frac{2\pi^2 E}{\lambda_t^3} \implies C\lambda_t^2 = \frac{\pi^2 E}{\lambda_t^2}.$$

Substituting $C\lambda_t^2 = \pi^2 E / \lambda_t^2$ into the first equation immediately proves $\sigma_y - \frac{\pi^2 E}{\lambda_t^2} = \frac{\pi^2 E}{\lambda_t^2} \implies \sigma_{\text{cr}}(\lambda_t) = \frac{\sigma_y}{2}$, fixing both $\lambda_t$ and $C$ uniquely:

$$\lambda_t = \sqrt{\frac{2\pi^2 E}{\sigma_y}}, \qquad C = \frac{\sigma_y^2}{4\pi^2 E}, \qquad \sigma_{\text{cr},J}(\lambda) = \sigma_y\left(1 - \frac{\sigma_y\,\lambda^2}{4\pi^2 E}\right) \quad (\lambda \le \lambda_t).$$

Physically, when axial stress exceeds the proportional limit $\sigma_{\text{prop}}$, Engesser's **tangent-modulus theory** replaces elastic modulus $E$ with the instantaneous stress–strain slope $E_t(\sigma) = d\sigma/d\varepsilon < E$, yielding the implicit inelastic buckling load $P_t = \pi^2 E_t I / (K L)^2$.

## 4. Quantitative Scaling & Regime Comparison

| Buckling Regime / End Condition | Slenderness / $K$ Parameter | Governing Critical Stress / Load | Dominant Governing Variable |
| --- | --- | --- | --- |
| Fixed–free (flagpole) | $K = 2.0$ | $P_{\text{cr}} = \frac{\pi^2 E I}{4 L^2}$ ($0.25\times$ pinned) | Unsupported tip rotation multiplies effective length |
| Pinned–pinned (reference) | $K = 1.0$ | $P_{\text{cr}} = \frac{\pi^2 E I}{L^2}$ ($1.00\times$ pinned) | Minimum inertia $I_{\min}$ controls axis of collapse |
| Fixed–pinned | $K = 0.6992 \approx 0.70$ | $P_{\text{cr}} = \frac{20.19 E I}{L^2}$ ($2.05\times$ pinned) | Exact transcendental root $\tan(kL) = kL$ |
| Fixed–fixed | $K = 0.5$ | $P_{\text{cr}} = \frac{4\pi^2 E I}{L^2}$ ($4.00\times$ pinned) | Highly sensitive to minor clamp rotational compliance |
| Intermediate inelastic (Johnson) | $\lambda < \lambda_t = \sqrt{2\pi^2 E / \sigma_y}$ | $\sigma_{\text{cr},J} = \sigma_y\left(1 - \frac{\sigma_y \lambda^2}{4\pi^2 E}\right)$ | Coupled yield strength $\sigma_y$ and tangent modulus $E_t$ |
| Slender elastic (Euler) | $\lambda \ge \lambda_t$ | $\sigma_{\text{cr}} = \pi^2 E / \lambda^2$ | Pure elastic modulus $E$ (independent of $\sigma_y$!) |

## 5. Worked Example: Euler Buckling and Eccentric Secant Stress

Consider a synthetic rectangular steel strut ($b = 50.0\text{ mm}$, $h = 80.0\text{ mm}$, $L = 3.00\text{ m}$, fixed–pinned $K = 0.70$, $E = 200.0\text{ GPa}$, $\sigma_y = 350.0\text{ MPa}$) carrying compressive load $P = 160.0\text{ kN}$ at weak-axis eccentricity $e = 10.0\text{ mm}$:

1. **Weak-axis section properties:** $A = 4000\text{ mm}^2$, $I_{\min} = \frac{80(50)^3}{12} = 8.3333 \times 10^5\text{ mm}^4$, $r_{\min} = \frac{50}{\sqrt{12}} = 14.434\text{ mm}$, $c = 25.0\text{ mm}$.
2. **Slenderness, transition threshold, and Euler load:** $\lambda = \frac{0.70 \times 3000}{14.434} = 145.49$, well above both $\lambda_c = \pi\sqrt{200{,}000 / 350} = 75.10$ and the Johnson tangency point $\lambda_t = \sqrt{2\pi^2(200{,}000)/350} = 106.21$ (slender elastic regime governs). Thus:
   $$P_{\text{cr}} = \frac{\pi^2 (2.00 \times 10^{11})(8.3333 \times 10^{-7})}{(0.70 \times 3.00)^2} = 373.00\text{ kN}.$$
3. **Secant extreme-fiber stress:** Argument $\theta = \frac{0.70 \times 3.00}{2 \times 0.014434}\sqrt{\frac{160{,}000}{2.00 \times 10^{11} \times 0.004}} = 1.0288\text{ rad}$, giving $\sec(1.0288) = 1.9385$, dimensionless eccentricity ratio $e c / r^2 = 1.200$, and:
   $$\sigma_{\max} = 40.00\left[1 + 1.200(1.9385)\right] = 133.05\text{ MPa}.$$
   Notice that linear bending $P/A + P e c / I$ without $P$–$\Delta$ amplification would predict only $40.0(1 + 1.20) = 88.0\text{ MPa}$—underestimating peak stress by $34\%$!

## 6. Model Breakdown & Experimental Confounders

1. **Support-fixity compliance ($K_{\text{eff}} > K_{\text{ideal}}$):** Clamped laboratory grips always exhibit finite rotational stiffness; a nominal fixed–fixed strut ($K = 0.50$) operating at actual $K_{\text{eff}} = 0.65$ suffers a $1 - (0.50/0.65)^2 = 41\%$ drop in critical buckling load, easily mistaken for modulus error unless $E$ is measured independently.
2. **Initial out-of-straightness and Southwell-plot separation:** Manufacturing bow $v_0\sin(\pi x/L)$ amplifies deflection as $v_{\max} = \frac{v_0}{P_{\text{cr}}/P - 1}$. Plotting measured $v_{\max} / P$ against $v_{\max}$ yields a straight **Southwell line** whose inverse slope recovers true $P_{\text{cr}}$ and whose intercept isolates initial crookedness $v_0$ without destroying the column!
3. **Residual rolling stresses and premature inelastic tangent softening:** Hot-rolled steel I-sections lock in compressive flange-tip residual stresses up to $0.3\,\sigma_y$, causing flange tips to yield early and triggering Engesser tangent-modulus buckling well below the ideal Euler curve near $\lambda \approx \lambda_t$.
4. **Local wall crippling and torsional–flexural buckling:** Thin-walled open channels, angles, or high-$R/t$ tubes can ripple locally in flanges/webs or twist while bending before reaching global Euler load $P_{\text{cr}}$.

All strut cross sections, end-fixity factors, and buckling envelopes here are synthetic instructional models and imply no AISC structural column code qualification, LRFD design sign-off, or PE certification.
