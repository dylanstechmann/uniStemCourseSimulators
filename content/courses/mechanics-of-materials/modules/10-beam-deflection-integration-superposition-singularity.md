# Beam Deflection: Euler-Bernoulli Integration, Boundary Conditions, Superposition, and Singularity Functions

**Course:** Mechanics of Materials (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no structural code-stamping, clinical, or regulatory claims.

## 1. The Euler–Bernoulli Fourth-Order Deflection Equations

For small deflections ($|v'(x)| \ll 1$), exact geometric curvature $\kappa = \frac{v''}{(1 + (v')^2)^{3/2}}$ linearizes cleanly to $\kappa \approx v''(x) = d^2 v / dx^2$, where $v(x)$ is upward transverse deflection of the centroidal neutral axis. Coupling $\kappa = M(x)/(EI)$ with differential equilibrium ($dM/dx = V$ and $dV/dx = w(x) = -q(x)$, where $w(x)$ denotes upward load intensity and $q(x) = -w(x)$ denotes downward load intensity) establishes the fourth-order Euler–Bernoulli beam hierarchy:

$$E I\,v''(x) = M(x), \qquad \frac{d}{dx}\!\left(E I\,v''\right) = V(x), \qquad \frac{d^2}{dx^2}\!\left(E I\,v''\right) = w(x) = -q(x).$$

For uniform flexural rigidity $E I$, this reduces to $E I\,v^{(4)}(x) = w(x)$. Four boundary conditions—two at each end, drawn from essential (kinematic) constraints on $(v, v')$ and natural (static) constraints on $(M, V)$—fix the integration constants uniquely:
- **Clamped (fixed) end:** essential conditions $v = 0$ and $v' = 0$.
- **Pinned or roller support:** essential $v = 0$ and natural $M = E I\,v'' = 0$.
- **Free end:** natural conditions $M = E I\,v'' = 0$ and $V = E I\,v''' = 0$.
- **Internal frictionless hinge:** continuous $v$, $M = 0$, while slope $v'$ may jump across the hinge.

## 2. Linear Superposition of Standard Beam Cases

Because the differential operator $\mathcal{L}[v] = (E I\,v'')''$ is strictly linear and boundary conditions are homogeneous, deflection and slope under multiple simultaneous loads equal the algebraic sum of the responses to each load applied separately on the same support geometry:
- **Cantilever (length $L$, fixed at $x = 0$):**
  - Downward tip force $P$ at $x = L$: $v_{\text{tip}} = -\frac{P L^3}{3 E I}$, $\theta_{\text{tip}} = -\frac{P L^2}{2 E I}$.
  - Downward uniform load $q_0$ on $[0, L]$: $v_{\text{tip}} = -\frac{q_0 L^4}{8 E I}$, $\theta_{\text{tip}} = -\frac{q_0 L^3}{6 E I}$.
- **Simply supported beam (span $L$):**
  - Midspan downward load $P$: $v_{\max} = -\frac{P L^3}{48 E I}$, $\theta(0) = -\frac{P L^2}{16 E I}$.
  - Off-center load $P$ at $x = a$ ($b = L - a$): $v(a) = -\frac{P a^2 b^2}{3 E I L}$, $\theta(0) = -\frac{P a b(L + b)}{6 E I L}$.
  - Uniform downward load $q_0$ on $[0, L]$: $v_{\max} = -\frac{5 q_0 L^4}{384 E I}$, $\theta(0) = -\frac{q_0 L^3}{24 E I}$.

## 3. Macaulay Singularity Functions

When concentrated forces, couples, or partial distributed loads partition a beam into multiple regions, **Macaulay brackets** $\langle x - a \rangle^n$ unify all zones into a single expression requiring only two global integration constants across the entire span. Defined as $0$ for $x < a$ and $(x - a)^n$ for $x \ge a$ when $n \ge 0$, they integrate across $x = a$ simply as $\int \langle x - a \rangle^n\,dx = \frac{\langle x - a \rangle^{n+1}}{n + 1}$.

## 4. First-Principles Derivation

### A. Fourth-Order Euler–Bernoulli Beam ODE and Linearization Error Bound

For a smooth planar elastic curve $y = v(x)$, differential geometry expresses signed curvature exactly as:

$$\kappa(x) = \frac{d\theta}{ds} = \frac{v''(x)}{\left(1 + \left[v'(x)\right]^2\right)^{3/2}}.$$

Expanding $(1 + (v')^2)^{-3/2} = 1 - \frac{3}{2}(v')^2 + \frac{15}{8}(v')^4 - \dots$ confirms that replacing $\kappa$ with $v''(x)$ incurs relative error $\approx \frac{3}{2}(v')^2$. At slope $|v'| = 0.01\text{ rad}$ ($0.57^\circ$), geometric linearization error is merely $0.015\%$; even at $|v'| = 0.10\text{ rad}$ ($5.7^\circ$), it remains under $1.5\%$, whereas large slopes ($|v'| > 0.25$) require the nonlinear elastica equation.

Substituting linearized Euler–Bernoulli flexure $M(x) = E I(x)\,\kappa(x) \approx E I(x)\,v''(x)$ into differential beam equilibrium $dM/dx = V(x)$ and $dV/dx = w(x)$ (with upward distributed load $w(x) = -q(x)$) yields directly:

$$\frac{d}{dx}\!\left(E I(x)\,\frac{d^2 v}{dx^2}\right) = V(x), \qquad \frac{d^2}{dx^2}\!\left(E I(x)\,\frac{d^2 v}{dx^2}\right) = w(x).$$

For prismatic beams ($E I$ constant), $E I\,v^{(4)}(x) = w(x)$. Because $\mathcal{L}[v] \equiv (E I\,v'')''$ satisfies $\mathcal{L}[\alpha v_1 + \beta v_2] = \alpha\mathcal{L}[v_1] + \beta\mathcal{L}[v_2]$, if $v_1$ solves $\mathcal{L}[v_1] = w_1$ and $v_2$ solves $\mathcal{L}[v_2] = w_2$ under identical homogeneous boundary conditions ($v = 0$, $v' = 0$, $v'' = 0$, or $v''' = 0$), then $v = v_1 + v_2$ satisfies both $\mathcal{L}[v] = w_1 + w_2$ and every boundary condition identically—proving the principle of elastic superposition.

### B. Distributional Proof of Macaulay Singularity Functions

Represent discontinuous point loads and partial distributed loads globally inside $w(x)$ using generalized functions (distributions) centered at $x = a$:
- **Unit couple doublet:** $\langle x - a \rangle^{-2} \equiv \delta'(x - a)$, integrating to $\int_{-\infty}^x \langle \xi - a \rangle^{-2}\,d\xi = \langle x - a \rangle^{-1}$.
- **Unit impulse (Dirac delta):** $\langle x - a \rangle^{-1} \equiv \delta(x - a)$, integrating to $\int_{-\infty}^x \langle \xi - a \rangle^{-1}\,d\xi = \langle x - a \rangle^{0}$ (Heaviside unit step).
- **Nonnegative powers ($n \ge 0$):** $\langle x - a \rangle^n = (x - a)^n H(x - a)$, integrating continuously as:
  $$\int_0^x \langle \xi - a \rangle^n\,d\xi = \frac{\langle x - a \rangle^{n+1}}{n + 1} \qquad (n \ge 0).$$

Consider a downward force $P$ at $x = a$, a clockwise point couple $M_0$ at $x = b$, and a downward uniform load $q_0$ starting at $x = c$ (running to $L$). The global upward load distribution is $w(x) = -P\langle x - a \rangle^{-1} - M_0\langle x - b \rangle^{-2} - q_0\langle x - c \rangle^{0}$ (excluding support reactions at $x = 0, L$). Integrating $E I\,v^{(4)} = w(x)$ twice yields:

$$E I\,v''(x) = M(x) = R_A x + M_A - P\langle x - a \rangle^1 + M_0\langle x - b \rangle^0 - \frac{q_0}{2}\langle x - c \rangle^2.$$

Integrating twice more yields $E I\,v'(x)$ and $E I\,v(x)$ with **only two constants** $(C_1, C_2)$: because $\langle x - a \rangle^2 = 0$ and $\langle x - a \rangle^3 = 0$ from both left and right at $x = a$, deflection $v$ and slope $v'$ are automatically $C^1$-continuous across every point load and partial distributed load! For example, on a cantilever clamped at $x = 0$ carrying a downward uniform load $q_0$ strictly over the outer half $L/2 \le x \le L$, wall reactions are $R_A = q_0 L / 2$ and $M_A = -\frac{3}{8}q_0 L^2$, giving:

$$E I\,v''(x) = -\frac{3}{8}q_0 L^2 + \frac{1}{2}q_0 L\,x - \frac{q_0}{2}\left\langle x - \frac{L}{2}\right\rangle^2.$$

Integrating twice with $v'(0) = v(0) = 0$ ($C_1 = C_2 = 0$) gives $E I\,v(x) = -\frac{3}{16}q_0 L^2 x^2 + \frac{1}{12}q_0 L x^3 - \frac{q_0}{24}\langle x - L/2 \rangle^4$. Evaluating at $x = L$ yields:

$$E I\,v(L) = q_0 L^4\left(-\frac{3}{16} + \frac{1}{12} - \frac{1}{384}\right) = -\frac{41}{384}\,q_0 L^4 \implies |v(L)| = \frac{41\,q_0 L^4}{384\,E I}.$$

Notice that the outer half of a full-span UDL generates $\frac{41/384}{1/8} = \frac{41}{48} = 85.4\%$ of the full-span cantilever tip sag!

### C. Proof of the First and Second Moment-Area Theorems

Starting from linearized curvature $\frac{d\theta}{dx} = v''(x) = \frac{M(x)}{E I(x)}$, integrate directly between any two points $A$ ($x = x_A$) and $B$ ($x = x_B$) along a continuous elastic curve (with no internal hinges between $A$ and $B$). This proves the **First Moment-Area Theorem**:

$$\theta_{B/A} \equiv \theta_B - \theta_A = \int_{x_A}^{x_B} \frac{M(x)}{E I(x)}\,dx.$$

Geometrically, the change in tangent angle from $A$ to $B$ equals the signed area under the $M/(EI)$ curvature diagram between $A$ and $B$.

Next, let $t_{B/A}$ denote the vertical tangential deviation of point $B$ measured from the tangent line drawn to the elastic curve at $A$. Each differential bend $d\theta = \frac{M(x)}{E I(x)}\,dx$ at station $x$ rotates the remaining lever arm $(x_B - x)$ by $dt_{B/A} = (x_B - x)\,d\theta$. Integrating across $[x_A, x_B]$ proves the **Second Moment-Area Theorem**:

$$t_{B/A} = \int_{x_A}^{x_B} (x_B - x)\,\frac{M(x)}{E I(x)}\,dx = \bar{x}_B \int_{x_A}^{x_B} \frac{M(x)}{E I(x)}\,dx,$$

where $\bar{x}_B$ is the horizontal distance from point $B$ to the centroid of the $M/(EI)$ area between $A$ and $B$. Applying this immediately to a uniform cantilever clamped at $A$ ($x = 0$, horizontal tangent $\theta_A = 0$) under full downward UDL $q_0$ ($M(x) = -\frac{q_0}{2}(L - x)^2$, parabolic area $-\frac{q_0 L^3}{6 E I}$ with centroid at $\bar{x}_B = \frac{3}{4}L$ from free tip $B$) gives:

$$v_{\text{tip}} = t_{B/A} = \left(-\frac{q_0 L^3}{6 E I}\right)\left(\frac{3 L}{4}\right) = -\frac{q_0 L^4}{8 E I}.$$

Likewise, for a simply supported beam with midspan load $P$, symmetry puts a horizontal tangent at midspan $C$ ($x = L/2$, $\theta_C = 0$); the triangular $M/(EI)$ half-diagram over $[0, L/2]$ has peak $\frac{P L}{4 E I}$, area $\frac{P L^2}{16 E I}$, and centroid at $\bar{x}_A = \frac{2}{3}(L/2) = \frac{L}{3}$ from left pin $A$, yielding:

$$|v_{\max}| = t_{A/C} = \left(\frac{P L^2}{16 E I}\right)\left(\frac{L}{3}\right) = \frac{P L^3}{48 E I}.$$

## 5. Quantitative Scaling & Regime Comparison

| Beam Support & Loading Case | Peak Deflection $|v_{\max}|$ | Peak Slope $|\theta_{\max}|$ | Scaling Sensitivity |
| --- | --- | --- | --- |
| Cantilever, tip point load $P$ | $\frac{P L^3}{3 E I}$ | $\frac{P L^2}{2 E I}$ | $16\times$ larger sag than simply supported midspan load |
| Cantilever, full-span UDL $q_0$ | $\frac{q_0 L^4}{8 E I}$ | $\frac{q_0 L^3}{6 E I}$ | $9.6\times$ larger sag than simply supported full UDL |
| Simply supported, midspan load $P$ | $\frac{P L^3}{48 E I}$ | $\frac{P L^2}{16 E I}$ | Halving $L$ cuts sag $8\times$; doubling depth $h$ cuts sag $8\times$ |
| Simply supported, full UDL $q_0$ | $\frac{5 q_0 L^4}{384 E I}$ | $\frac{q_0 L^3}{24 E I}$ | Doubling span $L$ multiplies UDL sag by $16\times$ |
| Fixed–fixed, midspan load $P$ | $\frac{P L^3}{192 E I}$ | $\frac{P L^2}{64 E I}$ (at $L/4$) | End clamping cuts midspan sag by $4\times$ vs. pinned ends |
| Fixed–fixed, full UDL $q_0$ | $\frac{q_0 L^4}{384 E I}$ | $\frac{q_0 L^3}{72\sqrt{3} E I}$ | End clamping cuts UDL sag by $5\times$ vs. pinned ends |

## 6. Worked Example: Macaulay Integration on a Stepped-Load Simply Supported Beam

Consider a uniform beam ($L = 6.00\text{ m}$, $E I = 18.0\text{ MN}\cdot\text{m}^2$) pinned at $x = 0$ and roller-supported at $x = 6.00\text{ m}$, carrying a downward concentrated load $P = 24.0\text{ kN}$ at $x = 2.00\text{ m}$ and a downward uniform load $q_0 = 6.00\text{ kN/m}$ from $x = 3.00\text{ m}$ to $x = 6.00\text{ m}$:

1. **Support reactions:** $\sum M_A = 0 \implies 6 R_B = 24(2) + (6 \times 3)(4.5) = 48 + 81 = 129 \implies R_B = 21.50\text{ kN}$, and $R_A = 24 + 18 - 21.50 = 20.50\text{ kN}$.
2. **Global moment equation ($\text{kN}\cdot\text{m}$):**
   $$E I\,v''(x) = 20.50\,x - 24.0\,\langle x - 2 \rangle^1 - \frac{6.00}{2}\langle x - 3 \rangle^2.$$
3. **Integrate twice using $v(0) = 0 \implies C_2 = 0$:**
   $$E I\,v'(x) = 10.25\,x^2 - 12.0\,\langle x - 2 \rangle^2 - 1.00\,\langle x - 3 \rangle^3 + C_1,$$
   $$E I\,v(x) = \frac{10.25}{3}x^3 - 4.00\,\langle x - 2 \rangle^3 - 0.25\,\langle x - 3 \rangle^4 + C_1 x.$$
4. **Enforce $v(6) = 0$:**
   $$0 = \frac{10.25}{3}(216) - 4.00(64) - 0.25(81) + 6 C_1 = 738.0 - 256.0 - 20.25 + 6 C_1 \implies C_1 = -76.958\text{ kN}\cdot\text{m}^2.$$
   Left-end slope is $v'(0) = \frac{-76.958 \times 10^3}{18.0 \times 10^6} = -4.275\text{ mrad}$, and midspan sag at $x = 3.00\text{ m}$ is $v(3) = \frac{10.25(9) - 4.00(1) - 76.958(3)}{18{,}000} = -7.924\text{ mm}$.

## 7. Model Breakdown & Experimental Confounders

1. **Timoshenko transverse shear deflection in stubby beams ($L / h < 8$):** Euler–Bernoulli theory omits shear rotation $\gamma = V / (\kappa_s G A)$; in deep beams or sandwich panels with soft foam cores, shear deflection can add $10\text{–}100\%$ extra sag beyond $E I$ bending predictions.
2. **Semi-rigid support rotation (elastic clamp compliance):** Real bolted or welded "fixed" walls rotate slightly under moment $M_A$ ($\theta_A = M_A / k_\theta$); even modest clamp compliance shifts a nominal fixed–fixed beam partway toward simply supported behavior, raising midspan sag far above $P L^3 / (192 E I)$.
3. **Large-deflection membrane stretching and elastica nonlinearity:** When transverse sag exceeds half the beam thickness ($|v| \gtrsim h / 2$) on axially immovable pin supports, longitudinal membrane tension develops and stiffens the beam nonlinearly, invalidating linear superposition.
4. **Stepped $E I(x)$ discontinuities:** Standard Macaulay integration assumes uniform $E I$ outside the brackets; when flexural rigidity steps along the span, $M(x) / [E I(x)]$ must be divided piecewise (via moment-area or Castigliano energy integration) before integrating.

All spans, flexural rigidities, and deflection schedules here are synthetic instructional models and imply no AISC/ACI serviceability code approval or licensed structural certification.
