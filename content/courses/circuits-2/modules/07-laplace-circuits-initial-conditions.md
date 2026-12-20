# Laplace-Domain Circuit Analysis with Nonzero Initial Conditions

**Course:** Electrical Circuits II (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational utility-grid, clinical-device, or licensing claims.

## 1. The Unilateral Laplace Transform and Switching at $t = 0^-$

For causal switching circuits initialized with nonzero stored energy in inductors and capacitors, the **unilateral ($0^-$) Laplace transform**

$$F(s) = \mathcal{L}\{f(t)\} \triangleq \int_{0^-}^{\infty} f(t)\,e^{-st}\,dt \qquad (s = \sigma + j\omega)$$

converts coupled integro-differential equations with arbitrary switching steps and impulses directly into linear algebraic nodal or mesh equations over the complex frequency variable $s$. Selecting the lower limit $0^-$ (just *before* the switch moves at $t = 0$) rather than $0^+$ is decisive: any Dirac impulse $\delta(t)$ generated at $t = 0$ (such as sudden charge redistribution between two capacitors or flux conservation across switched inductors) lies strictly inside the integration interval $[0^-, \infty)$, where $\int_{0^-}^{\infty} \delta(t)e^{-st}\,dt = 1$.

Moreover, Laplace analysis handles multi-mesh, higher-order, and mutually coupled circuits uniformly: every independent source, dependent source, initial inductor current $i_L(0^-)$, and initial capacitor voltage $v_C(0^-)$ enters the right-hand side of a single $s$-domain matrix equation $\mathbf{Y}_n(s)\mathbf{V}_n(s) = \mathbf{I}_s(s) + \mathbf{I}_{\mathrm{ic}}(s)$, eliminating manual $0^+$ derivative chaining altogether.

## 2. First-Principles Derivation: $s$-Domain Element Equivalents, Heaviside Residue Inversion, and IVT/FVT Proofs

### 2.1 Unilateral Laplace $s$-Domain Element Models from Integration by Parts

Derive the differentiation and integration properties directly from the $0^-$ definition by integration by parts (assuming $f(t)$ is of exponential order so $\lim_{t\to\infty} f(t)e^{-st} = 0$ inside the region of convergence $\operatorname{Re}\{s\} > \sigma_0$):

$$\mathcal{L}\!\left\{\frac{df}{dt}\right\} = \int_{0^-}^{\infty} \frac{df}{dt}\,e^{-st}\,dt = \Bigl[f(t)\,e^{-st}\Bigr]_{0^-}^{\infty} + s\int_{0^-}^{\infty} f(t)\,e^{-st}\,dt = sF(s) - f(0^-).$$

Dually, setting $g(t) = \int_{0^-}^t f(\tau)\,d\tau$ (so $g(0^-) = 0$ and $g'(t) = f(t)$) gives $\mathcal{L}\!\left\{\int_{0^-}^t f(\tau)\,d\tau\right\} = \frac{F(s)}{s}$. Now transform the exact time-domain constitutive equations of every passive lumped element:

- **Resistor ($v_R = R\,i_R$):** $V_R(s) = R\,I_R(s)$.
- **Inductor ($v_L(t) = L\,\frac{di_L}{dt}$):** Taking $\mathcal{L}\{\cdot\}$ directly yields the **series Thévenin $s$-domain equivalent** (impedance $sL$ in series with an impulsive voltage source $-L\,i_L(0^-)$ opposing the current reference arrow), and dividing by $sL$ yields the **parallel Norton $s$-domain equivalent**:
  $$V_L(s) = sL\,I_L(s) - L\,i_L(0^-) \iff I_L(s) = \frac{1}{sL}V_L(s) + \frac{i_L(0^-)}{s}.$$
- **Capacitor ($i_C(t) = C\,\frac{dv_C}{dt}$):** Taking $\mathcal{L}\{\cdot\}$ directly yields the **parallel Norton $s$-domain equivalent** (admittance $sC$ in parallel with an impulsive current source $C\,v_C(0^-)$ pointing toward the $+$ terminal), and dividing by $sC$ yields the **series Thévenin $s$-domain equivalent**:
  $$I_C(s) = sC\,V_C(s) - C\,v_C(0^-) \iff V_C(s) = \frac{1}{sC}I_C(s) + \frac{v_C(0^-)}{s}.$$
- **Mutually Coupled Inductors ($v_1 = L_1\frac{di_1}{dt} \pm M\frac{di_2}{dt}$):** Transforming term-by-term adds cross-coupling impedance $\pm sM$ plus cross initial-flux sources $\mp M i_2(0^-)$ and $\mp M i_1(0^-)$.

Verify that source transformation links both models identically: for the inductor, dividing the series voltage source $-L\,i_L(0^-)$ by impedance $sL$ produces the parallel downward current source $+i_L(0^-)/s$; for the capacitor, multiplying the parallel upward current source $C\,v_C(0^-)$ by impedance $1/(sC)$ produces the series additive voltage source $+v_C(0^-)/s$. In nodal analysis, Norton initial-condition sources inject straight into the RHS current vector without creating extra intermediate nodes; in mesh analysis, Thévenin initial-condition sources enter straight into the RHS loop-voltage vector.

### 2.2 Partial-Fraction Heaviside Residue Inversion Across Pole Types

Solving the $s$-domain circuit produces a rational function $Y(s) = N(s)/D(s)$ with real polynomial coefficients. If $\deg N \ge \deg D$, polynomial long division first extracts an impulsive polynomial $Q(s) = c_0 + c_1 s + \dots$ (corresponding to $c_0\delta(t) + c_1\delta'(t) + \dots$) plus a strictly proper remainder $Y_p(s) = N_p(s)/D(s)$ with $\deg N_p < \deg D$. Factor $D(s)$ over $\mathbb{C}$ into poles and invert each factor rigorously:

1. **Simple real pole at $s = p_i$:** Writing $Y_p(s) = \frac{k_i}{s - p_i} + R_i(s)$ where $R_i(s)$ is analytic at $p_i$, multiplying both sides by $(s - p_i)$ and taking $s \to p_i$ proves **Heaviside's cover-up residue formula**:
   $$k_i = \lim_{s \to p_i}(s - p_i)Y_p(s) \implies \mathcal{L}^{-1}\!\left\{\frac{k_i}{s - p_i}\right\} = k_i e^{p_i t}\,u(t).$$
2. **Repeated pole of multiplicity $m$ at $s = p_i$:** Multiply $Y_p(s) = \sum_{r=1}^{m}\frac{k_{ir}}{(s - p_i)^r} + R_i(s)$ by $(s - p_i)^m$ to form the analytic function $G(s) \triangleq (s - p_i)^m Y_p(s) = k_{im} + k_{i,m-1}(s - p_i) + \dots + k_{i1}(s - p_i)^{m-1} + (s - p_i)^m R_i(s)$. Differentiating $q$ times at $s = p_i$ extracts each Taylor coefficient exactly:
   $$k_{i,m-q} = \frac{1}{q!}\left.\frac{d^q}{ds^q}\Bigl[(s - p_i)^m Y_p(s)\Bigr]\right|_{s = p_i}, \qquad \mathcal{L}^{-1}\!\left\{\frac{k_{ir}}{(s - p_i)^r}\right\} = k_{ir}\frac{t^{r-1}}{(r - 1)!}e^{p_i t}\,u(t).$$
3. **Complex conjugate pole pair $s = -\sigma \pm j\omega_d$:** Because $Y_p(s)$ has real coefficients, the residues at conjugate poles are complex conjugates $k$ and $k^*$, where $k = |k|e^{j\phi} = \lim_{s \to -\sigma + j\omega_d}(s + \sigma - j\omega_d)Y_p(s)$. Combining the pair directly proves the **real damped-cosine residue formula**:
   $$\frac{k}{s + \sigma - j\omega_d} + \frac{k^*}{s + \sigma + j\omega_d} \;\longleftrightarrow\; \bigl(k e^{j\omega_d t} + k^* e^{-j\omega_d t}\bigr)e^{-\sigma t}u(t) = 2|k|\,e^{-\sigma t}\cos(\omega_d t + \phi)\,u(t),$$
   which is identically equivalent to completing the square into $\frac{A(s + \sigma) + B\omega_d}{(s + \sigma)^2 + \omega_d^2} \leftrightarrow e^{-\sigma t}(A\cos\omega_d t + B\sin\omega_d t)\,u(t)$ with $A = 2\operatorname{Re}\{k\}$ and $B = -2\operatorname{Im}\{k\}$.

### 2.3 Initial Value Theorem (IVT) and Final Value Theorem (FVT) Proofs and Breakdown Boundaries

Split the differentiation integral across the potential jump discontinuity at $t = 0$ (assuming $f(t)$ has no Dirac impulse at $t = 0$, so $F(s)$ is strictly proper):

$$sF(s) - f(0^-) = \int_{0^-}^{0^+} \bigl[f(0^+) - f(0^-)\bigr]\delta(t)\,e^{-st}\,dt + \int_{0^+}^{\infty} f'(t)\,e^{-st}\,dt = f(0^+) - f(0^-) + \int_{0^+}^{\infty} f'(t)\,e^{-st}\,dt.$$

Canceling $-f(0^-)$ from both sides leaves the exact bridge identity $sF(s) = f(0^+) + \int_{0^+}^{\infty} f'(t)\,e^{-st}\,dt$:
- **Proof of IVT:** Let $s \to +\infty$ along the real axis. Because $e^{-st} \to 0$ uniformly on $t > 0$ and $f'(t)$ is exponentially bounded, the integral vanishes by dominated convergence, proving
  $$f(0^+) = \lim_{s \to \infty} sF(s) \qquad (\text{valid iff } F(s) \text{ is strictly proper}).$$
  Note carefully that IVT recovers the **post-switching** value $f(0^+)$—even when $f(0^+) \neq f(0^-)$! If $F(s)$ is improper ($\deg N \ge \deg D$), long-divide out impulsive terms before applying IVT to the strictly proper remainder.
- **Proof of FVT:** Provided every pole of $sF(s)$ lies strictly in the open left-half plane ($\operatorname{Re}\{p_i\} < 0$), the abscissa of convergence is strictly negative so $s = 0$ lies strictly *inside* the region of convergence. Taking $s \to 0^+$ inside the integral gives
  $$\lim_{s \to 0^+} sF(s) = f(0^+) + \int_{0^+}^{\infty} f'(t)\,dt = f(0^+) + \bigl[f(\infty) - f(0^+)\bigr] = f(\infty).$$
  **Fatal Trap:** If $sF(s)$ possesses *any* pole on the $j\omega$ axis or in the RHP, $s = 0$ lies outside the region of convergence and FVT yields a false finite number! For example, $F(s) = \frac{s}{s^2 + \omega_0^2}$ ($\cos\omega_0 t$) gives $\lim_{s\to 0} sF(s) = 0$ even though $\cos\omega_0 t$ never settles; worse, $F(s) = \frac{1}{s - 2}$ ($e^{+2t}$) gives $\lim_{s\to 0} sF(s) = 0$ even though $e^{+2t} \to +\infty$! Always screen the poles of $sF(s)$ *before* evaluating $\lim_{s\to 0} sF(s)$.

## 3. Quantitative Scaling & Regime Comparison Table

| $s$-Domain Structure of $Y(s)$ | Pole Location / Degree Condition | Time-Domain Form $y(t)$ ($t \ge 0^+$) | IVT Validity ($\lim_{s\to\infty} sY$) | FVT Validity ($\lim_{s\to 0} sY$) |
| --- | --- | --- | --- | --- |
| Improper ($\deg N = \deg D$) | Direct feedthrough $c_0 + Y_p(s)$ | $c_0\delta(t) + y_p(t)$ (impulse at $0$) | Fails on $Y$; valid on $Y_p$ | Valid iff poles of $sY_p$ in open LHP |
| Simple open-LHP poles + $1/s$ | $s = 0$ simple; all others $\sigma_i < 0$ | $k_0 + \sum k_i e^{\sigma_i t}$ | Exact $y(0^+)$ | Valid; yields exact $k_0 = y(\infty)$ |
| Repeated open-LHP pole $(s + a)^{-m}$ | $s = -a < 0$, multiplicity $m \ge 2$ | $\sum_{r=1}^m k_r \frac{t^{r-1}}{(r-1)!}e^{-at}$ | Exact $y(0^+)$ | Valid; yields $0$ (decays as $t^{m-1}e^{-at}$) |
| Undamped $j\omega$ poles $(s^2 + \omega_0^2)^{-1}$ | $s = \pm j\omega_0$ ($\operatorname{Re}\{p\} = 0$) | Sustained sinusoid $\cos/\sin(\omega_0 t)$ | Exact $y(0^+)$ | **INVALID** (no finite steady limit) |
| Open-RHP pole $(s - a)^{-1}$ ($a > 0$) | $s = +a > 0$ ($\operatorname{Re}\{p\} > 0$) | Exponential blow-up $e^{+at}$ | Exact $y(0^+)$ | **INVALID** (false $0$ despite divergence) |

## 4. Worked Example: Complete Series $RLC$ Response with Nonzero Initial Energy

Consider a synthetic series loop with $R = 10.0\ \Omega$, $L = 1.00\text{ H}$, $C = 0.0400\text{ F}$ ($1/C = 25.0\text{ F}^{-1}$), driven by step source $v_s(t) = 24.0\,u(t)\text{ V}$ with initial conditions $i_L(0^-) = 2.00\text{ A}$ and $v_C(0^-) = 6.00\text{ V}$.

1. **$s$-domain loop equation:** Using series Thévenin models for $L$ and $C$:
   $$\left(s + 10.0 + \frac{25.0}{s}\right)I(s) = \frac{24.0}{s} + 1.00(2.00) - \frac{6.00}{s} = 2.00 + \frac{18.0}{s}.$$
   Multiplying numerator and denominator by $s$ yields a strictly proper rational function with a repeated pole at $s = -5$:
   $$I(s) = \frac{2.00 s + 18.0}{s^2 + 10.0 s + 25.0} = \frac{2(s + 5) + 8}{(s + 5)^2} = \frac{2.00}{s + 5} + \frac{8.00}{(s + 5)^2}.$$
2. **Boundary checks and inverse transform:** Because $I(s)$ is strictly proper, IVT gives $i(0^+) = \lim_{s\to\infty} s I(s) = 2.00\text{ A}$ (matching $i_L(0^-)$ continuously!). Since the only poles of $s I(s)$ lie at $s = -5 < 0$ (open LHP), FVT is valid and gives $i(\infty) = 0\text{ A}$. Inverting term-by-term yields the critically damped response:
   $$i(t) = (2.00 + 8.00\,t)\,e^{-5.00 t}\,u(t)\text{ A}, \qquad i(0.100\text{ s}) = 2.80\,e^{-0.500} = 1.6983\text{ A}.$$

## 5. Model Breakdown & Bench Confounders

1. **Unilateral vs. Bilateral Causality:** The $0^-$ unilateral transform assumes every excitation begins at or after $t = 0^-$ and encapsulates all pre-history strictly inside $(i_L(0^-), v_C(0^-))$; non-causal signals or two-sided filtering require the bilateral transform with explicit strip-of-convergence tracking.
2. **Time-Varying or Switched-Mode Parameters:** Linear $s$-domain impedances assume $R, L, C$ remain strictly constant for all $t > 0$. Circuits that toggle switches periodically (such as DC–DC buck/boost converters or sample-and-hold gates) require piecewise-Laplace matching across each switching interval rather than a single global $I(s)$.
3. **Numerical Ill-Conditioning of Closely Spaced Poles:** When two poles lie near each other ($p_2 = p_1 + \epsilon$), Heaviside residues scale as $\pm O(1/\epsilon)$ with nearly canceling signs, amplifying floating-point or component-measurement errors in reconstructed waveforms unless folded into a damped-exponential/secular basis.
4. **Impulsive Capacitor Charge Redistribution:** Connecting two unequal capacitors through an ideal zero-ohm switch produces an exact $c_0\delta(t)$ current spike in $I(s)$ and instantaneously dissipates $\frac{1}{2}\frac{C_1 C_2}{C_1 + C_2}(V_1 - V_2)^2$—physically absorbed by stray loop resistance and radiated electromagnetic fields omitted from the ideal lumped schematic.

All $s$-domain models and initial-condition circuits in this module are original synthetic teaching examples carrying no operational hardware-switching, protection-relay, or clinical-device claims.
