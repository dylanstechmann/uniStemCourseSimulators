# Beam Deflection: Euler-Bernoulli Integration, Boundary Conditions, Superposition, and Singularity Functions

**Course:** Mechanics of Materials (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no structural code-stamping, clinical, or regulatory claims.

## 1. The Euler-Bernoulli Fourth-Order Deflection Equations

For small deflections ($|v'(x)| \ll 1$), exact geometric curvature $\kappa = \frac{v''}{(1 + v'^2)^{3/2}}$ linearizes to $\kappa \approx v''(x) = d^2v/dx^2$, where $v(x)$ denotes upward transverse deflection of the centroidal neutral axis. Combining $\kappa = M(x)/(EI)$ with differential equilibrium ($M' = V$, $V' = -q$) yields the hierarchy of beam equations:

$$E I\,v''(x) = M(x), \qquad (E I\,v'')' = V(x), \qquad (E I\,v'')'' = -q(x).$$

Integrating $E I v'' = M(x)$ twice introduces two integration constants $(C_1, C_2)$ per piecewise moment zone, determined by boundary conditions and interior continuity of deflection $v$ and slope $v'$:
- **Clamped (fixed) support:** kinematic conditions $v = 0$ and $v' = 0$.
- **Pinned or roller support:** kinematic $v = 0$ and static $M = E I v'' = 0$.
- **Free end:** static conditions $M = E I v'' = 0$ and $V = (E I v'')' = 0$.
- **Internal hinge:** $v$ continuous and $M = 0$, while slope $v'$ may jump across the hinge.

## 2. Linear Superposition of Standard Beam Cases

Because the Euler-Bernoulli operator $E I\,d^4/dx^4$ is linear, the deflection and slope caused by multiple transverse loads acting simultaneously equal the algebraic sum of deflections and slopes produced by each load acting individually on the same support configuration:
- **Cantilever (length $L$, fixed at $x=0$):**
  - Tip downward load $P$ at $x = L$: $v_{\text{tip}} = -\frac{P L^3}{3 E I}$, $\theta_{\text{tip}} = -\frac{P L^2}{2 E I}$.
  - Uniform downward load $w$ on $[0, L]$: $v_{\text{tip}} = -\frac{w L^4}{8 E I}$, $\theta_{\text{tip}} = -\frac{w L^3}{6 E I}$.
- **Simply supported beam (span $L$):**
  - Midspan load $P$: $v_{\max} = -\frac{P L^3}{48 E I}$, $\theta(0) = -\frac{P L^2}{16 E I}$.
  - Off-center load $P$ at $x = a$ ($b = L - a$): $v(a) = -\frac{P a^2 b^2}{3 E I L}$, $\theta(0) = -\frac{P a b (L + b)}{6 E I L}$.
  - Uniform load $w$ on $[0, L]$: $v_{\max} = -\frac{5 w L^4}{384 E I}$, $\theta(0) = -\frac{w L^3}{24 E I}$.

## 3. Macaulay Singularity Functions

When concentrated forces, couples, or partial distributed loads divide a beam into multiple segments, **Macaulay brackets** $\langle x - a \rangle^n$ eliminate multi-zone matching constants. Defined as $0$ for $x < a$ and $(x - a)^n$ for $x \ge a$ ($n \ge 0$), they integrate cleanly as $\int \langle x - a \rangle^n\,dx = \frac{\langle x - a \rangle^{n+1}}{n+1}$ (with $\langle x - a \rangle^{-1}$ representing a unit impulse at $x = a$ and $\langle x - a \rangle^{-2}$ a unit couple doublet). Thus a single global moment expression $E I v''(x) = M(x)$ integrates across the entire span with only two global constants.

## 4. Worked Example: Macaulay Integration on a Stepped-Load Simply Supported Beam

Consider a uniform beam ($L = 6.00\text{ m}$, $E I = 18.0\text{ MN}\cdot\text{m}^2$) pinned at $x = 0$ and roller-supported at $x = 6.00\text{ m}$, carrying a downward concentrated load $P = 24.0\text{ kN}$ at $x = 2.00\text{ m}$ and a downward uniform load $w = 6.00\text{ kN/m}$ starting at $x = 3.00\text{ m}$ through $x = 6.00\text{ m}$:

1. **Support reactions:** $\sum M_A = 0 \implies 6 R_B = 24(2) + (6 \times 3)(4.5) = 48 + 81 = 129 \implies R_B = 21.50\text{ kN}$, and $R_A = 24 + 18 - 21.50 = 20.50\text{ kN}$.
2. **Global moment equation ($\text{kN}\cdot\text{m}$):**
   $$E I\,v''(x) = 20.50\,x - 24.0\,\langle x - 2 \rangle^1 - \frac{6.00}{2}\langle x - 3 \rangle^2.$$
3. **Integrate twice with $v(0) = 0 \implies C_2 = 0$:**
   $$E I\,v'(x) = 10.25\,x^2 - 12.0\,\langle x - 2 \rangle^2 - 1.00\,\langle x - 3 \rangle^3 + C_1,$$
   $$E I\,v(x) = \frac{10.25}{3}x^3 - 4.00\,\langle x - 2 \rangle^3 - 0.25\,\langle x - 3 \rangle^4 + C_1 x.$$
4. **Enforce $v(6) = 0$:**
   $$0 = \frac{10.25}{3}(216) - 4.00(64) - 0.25(81) + 6 C_1 = 738.0 - 256.0 - 20.25 + 6 C_1 \implies C_1 = -76.958\text{ kN}\cdot\text{m}^2.$$
   Hence left-end slope is $v'(0) = \frac{-76.958 \times 10^3}{18.0 \times 10^6} = -4.275\text{ mrad}$, and midspan deflection at $x = 3.00\text{ m}$ is $v(3) = \frac{10.25(9) - 4.00(1) - 76.958(3)}{18{,}000} = -7.924\text{ mm}$.

## 5. Model Boundaries

Euler-Bernoulli deflection neglects transverse shear deflection (significant when span-to-depth $L/h < 8$), assumes small slopes ($|v'| \ll 0.1$) without axial geometric stiffening, and requires uniform $E I$ for standard Macaulay bracket tables.
