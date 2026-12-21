# Internal Forces, Shear-Force and Bending-Moment Diagrams, and Differential Load Relations

**Course:** Engineering Statics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE structural certification, building-code compliance, or construction-approval claims.

## 1. Method of Sections for Internal Resultants and Sign Convention

Before sizing cross sections for flexural stress ($\sigma = -My/I$), transverse shear stress, or elastic beam deflection ($EI\,v'' = M$) in `mechanics-of-materials`, engineering statics determines the internal **axial force** $N(x)$, **transverse shear force** $V(x)$, and **bending moment** $M(x)$ transmitted across every beam cross section $x \in [0, L]$. Conceptually cutting a horizontal planar beam at station $x$ and exposing the positive right face of the left segment (and equal-opposite left face of the right segment by Newton's third law) establishes the universal engineering beam sign convention:
- **Positive axial force ($N > 0$):** Pulls outward normal to the cut face (tension).
- **Positive shear force ($V > 0$):** Points **downward** on the right face of a left segment (and upward on the left face of a right segment), creating a clockwise shearing couple on an element.
- **Positive bending moment ($M > 0$):** Acts **counterclockwise** on the right face of a left segment (clockwise on the left face of a right segment), curving the beam concave upward (**sagging**, compressing top fibers and tensioning bottom fibers).

## 2. Integral Diagram Rules and Graphical Construction

Away from concentrated point loads and external couples, internal shear and bending moment evolve smoothly along the span according to exact differential and integral identities derived below:

$$\frac{dV}{dx} = -w(x), \qquad \frac{dM}{dx} = V(x),$$

where $w(x)$ denotes **downward** distributed load intensity ($\text{kN/m}$). Integrating between stations $x_1$ and $x_2$ yields five graphical rules for constructing $V(x)$ and $M(x)$ diagrams:
1. **Shear increment:** $V(x_2) - V(x_1) = -\int_{x_1}^{x_2} w(x)\,dx$ equals the negative area under the downward distributed load diagram.
2. **Moment increment:** $M(x_2) - M(x_1) = \int_{x_1}^{x_2} V(x)\,dx$ equals the net signed area under the shear-force diagram.
3. **Point-load jump:** Moving left to right across a concentrated downward force $P$ drops $V(x)$ by $-P$ (an upward reaction $+R$ jumps $V(x)$ upward by $+R$).
4. **Concentrated-couple jump:** Moving left to right across a **clockwise** external couple $M_0$ jumps $M(x)$ **upward** by $+M_0$ (a counterclockwise couple drops $M(x)$ by $-M_0$).
5. **Extreme-moment station:** Interior local extrema of $M(x)$ occur strictly where $V(x) = 0$ or jumps sign across zero.

## 3. First-Principles Derivation: Infinitesimal Slice Equilibrium, Distributional Jump Conditions, and Extreme-Moment Theorem

### 3.1 Differential Beam Equilibrium on an Infinitesimal Slice

Isolate a differential beam slice spanning $[x, x + dx]$ in a region where $w(x)$ is continuous and no point loads or external couples act. On the left cut face at $x$, positive internal resultants act as $N(x)$ leftward, $V(x)$ upward, and $M(x)$ clockwise. On the right cut face at $x + dx$, they act as $N + dN$ rightward, $V + dV$ downward, and $M + dM$ counterclockwise. Across length $dx$, the downward distributed load has resultant $dR = w(x)\,dx$ acting at distance $\kappa\,dx$ from the right face (with $\kappa \in (0, 1)$, approaching $1/2$ as $dx \to 0$).

1. **Horizontal equilibrium ($\sum F_x = 0$):** Including any rightward distributed axial traction $p(x)$ ($\text{kN/m}$),
   $$(N + dN) - N + p(x)\,dx = 0 \implies \frac{dN}{dx} = -p(x).$$
2. **Vertical equilibrium ($\sum F_y = 0$):**
   $$V - (V + dV) - w(x)\,dx = 0 \implies dV = -w(x)\,dx \implies \frac{dV}{dx} = -w(x).$$
3. **Rotational equilibrium about the right cut face $O'$ ($\sum M_{O'} = 0$, CCW positive):**
   $$(M + dM) - M - V\,dx + \big(w(x)\,dx\big)(\kappa\,dx) = 0 \implies dM = V\,dx - \kappa\,w(x)\,(dx)^2.$$
   Dividing through by $dx$ and taking the limit $dx \to 0$ eliminates the higher-order $O(dx)$ term identically:
   $$\frac{dM}{dx} = \lim_{dx \to 0}\big[V(x) - \kappa\,w(x)\,dx\big] = V(x).$$

Differentiating the moment equation once more couples load intensity directly to bending-moment curvature via a second-order linear ODE:

$$\frac{d^2 M}{dx^2} = \frac{dV}{dx} = -w(x).$$

This immediately reveals polynomial hierarchy: a constant uniform load ($w \propto x^0$) generates linear shear ($V \propto x^1$) and parabolic bending moment ($M \propto x^2$); a linear triangular load ($w \propto x^1$) generates parabolic shear ($V \propto x^2$) and cubic bending moment ($M \propto x^3$).

### 3.2 Proof of Point-Load and Concentrated-Couple Jump Discontinuities

Now isolate an infinitesimal slice $[x_0 - \epsilon, x_0 + \epsilon]$ straddling a station $x_0$ where both a concentrated downward point force $P$ and a concentrated **clockwise** external couple $M_0$ are applied, while distributed load $w(x)$ remains bounded. Taking the limit $\epsilon \to 0^+$ so $w(x)(2\epsilon) \to 0$ and $V(x_0^-)(2\epsilon) \to 0$:
- **Vertical balance across $[x_0^-, x_0^+]$:**
  $$V(x_0^-) - V(x_0^+) - P = 0 \implies \Delta V = V(x_0^+) - V(x_0^-) = -P.$$
  Thus a downward force $P$ drops the shear diagram vertically by $-P$, while creating a sharp slope discontinuity (kink) in $M(x)$ because $M'(x_0^+) - M'(x_0^-) = -P$, yet $M(x)$ itself remains continuous across a point load.
- **Moment balance about $x_0^+$ across $[x_0^-, x_0^+]$ (CCW positive):** Note that a clockwise external couple contributes $-M_0$ to the CCW moment sum:
  $$M(x_0^+) - M(x_0^-) - M_0 = 0 \implies \Delta M = M(x_0^+) - M(x_0^-) = +M_0.$$
  Thus a clockwise external couple jumps $M(x)$ strictly upward by $+M_0$ while leaving $V(x)$ completely continuous ($\Delta V = 0$). In distributional calculus, representing point loads via Dirac deltas $w_{\text{eff}}(x) = w(x) + P\,\delta(x - x_0)$ and integrating $\frac{dV}{dx} = -w_{\text{eff}}$ recovers $\Delta V = -P$ identically.

### 3.3 Extreme-Moment Theorem and Triangular-Load Peak Derivation

Because $M(x)$ is piecewise differentiable with $M'(x) = V(x)$, by Fermat's theorem every interior local maximum or minimum of $|M(x)|$ must occur at one of three candidate stations: (i) a **continuous zero-crossing** $V(x^*) = 0$, (ii) a **jump zero-crossing** where $V(x_0^-)$ and $V(x_0^+)$ have opposite signs across a point load or support reaction, or (iii) a **boundary or couple-jump station** (such as a fixed cantilever wall or an applied couple $M_0$).

As a first-principles demonstration, consider a simply supported beam of span $L$ under a linearly increasing downward triangular load $w(x) = w_0(x/L)$ ($w(0) = 0, w(L) = w_0$). Total resultant $R = \frac{1}{2}w_0 L$ acts at $\frac{2}{3}L$, giving reactions $R_A = \frac{1}{6}w_0 L$ and $R_B = \frac{1}{3}w_0 L$. Integrating $\frac{dV}{dx} = -w_0(x/L)$ from $V(0^+) = R_A$ gives

$$V(x) = \frac{w_0 L}{6} - \frac{w_0 x^2}{2L}.$$

Setting $V(x^*) = 0$ locates the exact maximum-moment station strictly past midspan:

$$\frac{w_0 (x^*)^2}{2L} = \frac{w_0 L}{6} \implies x^* = \frac{L}{\sqrt{3}} \approx 0.5774\,L.$$

Integrating $M(x) = \int_0^x V(\xi)\,d\xi$ with $M(0) = 0$ yields the cubic bending moment curve and exact peak sagging moment:

$$M(x) = \frac{w_0 L}{6}x - \frac{w_0 x^3}{6L} \implies M_{\max} = M\!\left(\frac{L}{\sqrt{3}}\right) = \frac{w_0 L^2}{6\sqrt{3}}\left(1 - \frac{1}{3}\right) = \frac{w_0 L^2}{9\sqrt{3}} \approx 0.06415\,w_0 L^2.$$

Notice that checking only midspan ($M(L/2) = \frac{1}{16}w_0 L^2 = 0.06250\,w_0 L^2$) underestimates the true peak moment by $2.6\%$ because the load skew shifts the zero-shear station to $0.5774\,L$.

## 4. Quantitative Scaling and Regime Comparison

| Canonical Beam & Load Case | Support Type | Peak Shear $|V_{\max}|$ | Peak Moment Station $x^*$ | Peak Bending Moment $M_{\max}$ | Degree of $(w, V, M)$ |
| --- | --- | --- | --- | --- | --- |
| Uniform load $w_0$ | Simply supported | $w_0 L / 2$ | $L / 2$ | $+w_0 L^2 / 8$ | $(0, 1, 2)$ |
| Midspan point load $P$ | Simply supported | $P / 2$ | $L / 2$ (jump) | $+P L / 4$ | $(\delta, 0, 1)$ |
| Triangular load $w_0(x/L)$ | Simply supported | $w_0 L / 3$ (at $B$) | $L / \sqrt{3} \approx 0.577L$ | $+w_0 L^2 / (9\sqrt{3})$ | $(1, 2, 3)$ |
| Symmetric tent load (peak $w_0$) | Simply supported | $w_0 L / 4$ | $L / 2$ | $+w_0 L^2 / 12$ | $(1, 2, 3)$ |
| Tip point load $P$ | Cantilever (fixed at $0$) | $P$ (constant) | $0$ (wall) | $-P L$ (hogging) | $(\delta, 0, 1)$ |
| Uniform load $w_0$ | Cantilever (fixed at $0$) | $w_0 L$ (wall) | $0$ (wall) | $-w_0 L^2 / 2$ (hogging) | $(0, 1, 2)$ |

Notice the dramatic span scaling: doubling span $L$ under a fixed distributed intensity $w_0$ doubles peak shear ($V \propto L$) while **quadrupling** peak bending moment ($M \propto L^2$).

## 5. Worked Example: Simply Supported Beam Shear and Moment Peak

Consider a $6.00\text{ m}$ simply supported beam (pin at $A(0)$, roller at $B(6.00\text{ m})$) carrying a uniform downward load $w = 8.00\text{ kN/m}$ over the entire span:

1. **Support reactions:** By symmetry, $R_A = R_B = \frac{8.00 \times 6.00}{2} = 24.0\text{ kN}$.
2. **Shear diagram $V(x)$:** Starting from $V(0^+) = +24.0\text{ kN}$, integrating $dV/dx = -8.00$ yields linear shear $V(x) = 24.0 - 8.00x\text{ kN}$, crossing zero at midspan $x^* = 3.00\text{ m}$ and reaching $-24.0\text{ kN}$ at $x = 6.00^-$, where $R_B = +24.0\text{ kN}$ closes the diagram back to zero.
3. **Bending moment diagram $M(x)$:** Starting from $M(0) = 0$, the positive triangular shear area from $0$ to $3.00\text{ m}$ gives the parabolic peak sagging moment
   $$M_{\max} = M(3.00) = \frac{1}{2}(24.0)(3.00) = 36.0\text{ kN}\cdot\text{m} = \frac{w L^2}{8},$$
   returning symmetrically across the negative shear triangle ($-36.0\text{ kN}\cdot\text{m}$) to $M(6.00) = 0$.

## 6. Model Breakdown, Physical Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Physical Confounders

- **Finite bearing-pad smearing:** Mathematical point loads create sharp jumps in $V(x)$ and cusps in $M(x)$; physical steel bearing pads spread reactions over finite width $a$, rounding peak bending moments slightly by $\Delta M \approx -R a / 8$.
- **Deep-beam and shear-center effects:** Standard 1D $V(x), M(x)$ beam diagrams assume slender geometry ($L/h \gtrsim 5$) and loads passing through the cross-sectional shear center; stubby deep beams carry load through arch action, and eccentric loads on channel sections induce coupled torsion.
- **Neglected beam self-weight:** Omitting dead weight $w_{\text{dead}} = \rho g A$ from $w(x)$ underpredicts long-span bending moments because dead-load moment grows as $L^2$.
- **Sign-convention reversal pitfalls:** Confusing left-segment and right-segment positive shear arrows or misreading clockwise vs. counterclockwise external couples flips moment jumps and misidentifies tension vs. compression flanges.

### 6.2 Scope Boundaries

All shear-force and bending-moment diagrams above are synthetic rigid-body equilibrium derivations. Sizing cross sections against flexural yield stress, web shear buckling, or allowable elastic deflection belongs to `mechanics-of-materials`; nothing here constitutes PE structural design, building-code compliance, or construction approval.
