# Laplace-Domain Circuit Analysis with Nonzero Initial Conditions

**Course:** Electrical Circuits II (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational utility-grid, clinical-device, or licensing claims.

## 1. Unilateral Laplace Transform and $s$-Domain Element Models

For causal switching problems with nonzero initial stored energy, the **unilateral Laplace transform**

$$F(s) = \mathcal{L}\{f(t)\} = \int_{0^-}^{\infty} f(t)\,e^{-st}\,dt \qquad (s = \sigma + j\omega)$$

incorporates pre-switching initial conditions directly into algebraic KVL/KCL equations. Choosing the lower integration limit $0^-$ captures any Dirac impulse $\delta(t)$ occurring at $t=0$ cleanly without requiring manual $0^+$ derivative matching. Integrating by parts gives $\mathcal{L}\{df/dt\} = s F(s) - f(0^-)$, which transforms each passive element's time-domain law into an exact $s$-domain **Norton or Thevenin equivalent** valid for all $t \ge 0$:

- **Resistor:** $V(s) = R\,I(s)$.
- **Inductor ($L$, initial current $i_L(0^-)$):**
  - Series (Thevenin) form: $V(s) = sL\,I(s) - L\,i_L(0^-)$ (impedance $sL$ in series with opposing voltage source $L\,i_L(0^-)$).
  - Parallel (Norton) form: $I(s) = \frac{1}{sL}V(s) + \frac{i_L(0^-)}{s}$ (impedance $sL$ in parallel with downward current source $i_L(0^-)/s$).
- **Capacitor ($C$, initial voltage $v_C(0^-)$):**
  - Series (Thevenin) form: $V(s) = \frac{1}{sC}I(s) + \frac{v_C(0^-)}{s}$ (impedance $\frac{1}{sC}$ in series with additive voltage source $v_C(0^-)/s$).
  - Parallel (Norton) form: $I(s) = sC\,V(s) - C\,v_C(0^-)$ (impedance $\frac{1}{sC}$ in parallel with upward current source $C\,v_C(0^-)$).

Notice a decisive advantage over time-domain ODE methods: in nodal analysis, parallel Norton initial-condition sources inject directly into the RHS current vector, while in mesh analysis, series Thevenin sources enter directly into the RHS loop-voltage vector—even in multi-mesh, higher-order networks with mutual inductance ($sM$ coupling plus $\pm M i_k(0^-)$ initial-flux sources).

## 2. Partial-Fraction Expansion and Initial/Final Value Theorems

Once a nodal or mesh response $Y(s) = N(s)/D(s)$ is obtained as a rational function of $s$, long-divide if $\deg N \ge \deg D$ to isolate impulsive terms, then expand the strictly proper remainder into partial fractions according to the pole structure of $D(s)$:
1. **Simple real poles:** $\frac{k_i}{s + p_i} \leftrightarrow k_i e^{-p_i t} u(t)$, where $k_i = (s+p_i)Y(s)\big|_{s=-p_i}$.
2. **Repeated pole of multiplicity $m$:** $\sum_{r=1}^m \frac{k_{ir}}{(s+p_i)^r} \leftrightarrow \sum_{r=1}^m k_{ir}\frac{t^{r-1}}{(r-1)!}e^{-p_i t}u(t)$, found via derivatives $k_{i,m-q} = \frac{1}{q!}\frac{d^q}{ds^q}\left[(s+p_i)^m Y(s)\right]_{s=-p_i}$.
3. **Complex conjugate pair:** $\frac{\alpha_c (s + \sigma) + \beta_c \omega_d}{(s + \sigma)^2 + \omega_d^2} \leftrightarrow e^{-\sigma t}\left(\alpha_c \cos\omega_d t + \beta_c \sin\omega_d t\right)u(t)$.

Two boundary theorems verify algebra rapidly:
- **Initial Value Theorem (IVT):** If $Y(s)$ is strictly proper (no impulses at $t=0$), $y(0^+) = \lim_{s\to\infty} s Y(s)$.
- **Final Value Theorem (FVT):** $y(\infty) = \lim_{s\to 0} s Y(s)$ holds **if and only if** every pole of $s Y(s)$ lies strictly in the open left-half plane ($\operatorname{Re}\{p_i\} < 0$). Applying FVT to an undamped pole on the $j\omega$ axis (e.g., $\cos\omega_0 t$) or a RHP pole produces a mathematically false finite limit!

## 3. Worked Example: Complete Series RLC Response with Nonzero Initial Energy

Consider a synthetic series loop with $R = 10.0\ \Omega$, $L = 1.00\text{ H}$, $C = 0.0400\text{ F}$ ($1/C = 25.0\text{ F}^{-1}$), driven by step source $v_s(t) = 24.0\,u(t)\text{ V}$ with initial conditions $i_L(0^-) = 2.00\text{ A}$ and $v_C(0^-) = 6.00\text{ V}$.

1. **$s$-domain loop equation:** Using series Thevenin models for $L$ and $C$:
   $$\left(s + 10.0 + \frac{25.0}{s}\right)I(s) = \frac{24.0}{s} + 1.00(2.00) - \frac{6.00}{s} = 2.00 + \frac{18.0}{s}.$$
   Multiplying numerator and denominator by $s$:
   $$I(s) = \frac{2.00 s + 18.0}{s^2 + 10.0 s + 25.0} = \frac{2(s + 5) + 8}{(s + 5)^2} = \frac{2.00}{s + 5} + \frac{8.00}{(s + 5)^2}.$$
2. **Boundary checks and inverse transform:** IVT gives $i(0^+) = \lim_{s\to\infty} s I(s) = 2.00\text{ A}$ (matching $i_L(0^-)$!), and FVT gives $i(\infty) = 0\text{ A}$ (all poles at $s = -5 < 0$, valid). Inverting term-by-term yields the critically damped response:
   $$i(t) = (2.00 + 8.00\,t)\,e^{-5.00 t}\,u(t)\text{ A}, \qquad i(0.100\text{ s}) = 2.80\,e^{-0.500} = 1.6983\text{ A}.$$

## 4. Model Assumptions and Scope Boundaries

Unilateral Laplace methods assume linear time-invariant lumped parameters after switching at $t=0$ and causal input excitation starting at $t=0^-$. Non-causal two-sided transforms, distributed transmission-line delays, and switched nonlinear converter stability lie outside this package.
