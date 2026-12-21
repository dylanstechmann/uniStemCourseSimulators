# Network Transfer Functions, Convolution, Pole-Zero Maps, and BIBO Stability

**Course:** Electrical Circuits II (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational utility-grid, clinical-device, or licensing claims.

## 1. Zero-State Network Functions $H(s)$ and Time-Domain Convolution

With all initial stored energies set strictly to zero ($i_L(0^-) = 0$, $v_C(0^-) = 0$), the ratio of transformed output $Y(s)$ to transformed independent input $X(s)$ defines the **network transfer function**:

$$H(s) = \frac{Y(s)}{X(s)} = \frac{N(s)}{D(s)} = \frac{b_m s^m + \dots + b_1 s + b_0}{a_n s^n + \dots + a_1 s + a_0} = K\,\frac{\prod_{k=1}^m (s - z_k)}{\prod_{i=1}^n (s - p_i)}.$$

Depending on the port variables selected, $H(s)$ represents dimensionless voltage gain ($V_2/V_1$) or current gain ($I_2/I_1$), transfer impedance ($V_2/I_1$ in $\Omega$), transfer admittance ($I_2/V_1$ in $\text{S}$), or driving-point impedance/admittance at a single port. Setting $X(s) = \mathcal{L}\{\delta(t)\} = 1$ reveals that $H(s)$ is the unilateral Laplace transform of the **unit-impulse response** $h(t) = \mathcal{L}^{-1}\{H(s)\}$. By the Laplace convolution theorem, any causal zero-state output equals the time-domain convolution integral:

$$y_{\mathrm{ZS}}(t) = (h * x)(t) = \int_0^t h(\tau)\,x(t - \tau)\,d\tau = \mathcal{L}^{-1}\!\bigl\{H(s)\,X(s)\bigr\}.$$

The roots $p_i$ of $D(s) = 0$ (after canceling common factors with $N(s)$) are the **poles** of $H(s)$, governing the natural modes $e^{\sigma_i t}\cos(\omega_{di} t)$ present in $h(t)$; the roots $z_k$ of $N(s) = 0$ are the **transmission zeros**, blocking excitations of form $e^{z_k t}$ and weighting the relative amplitudes and phases of the modal residues.

## 2. First-Principles Derivation: Matrix Decomposition, Pole-Zero Vector Geometry, and Hurwitz Stability

### 2.1 Rational Network Function $H(s) = N(s)/D(s)$ and Zero-State / Natural-Mode Decomposition

Write the complete $s$-domain nodal (or modified nodal) equations of an arbitrary lumped LTI circuit containing $N$ independent variables $\mathbf{V}(s)$, a single independent scalar input $X(s)$ coupled through column vector $\mathbf{b}(s)$, and initial-energy Norton injections $\mathbf{i}_0(s)$:

$$\mathbf{M}(s)\,\mathbf{V}(s) = \mathbf{b}(s)\,X(s) + \mathbf{i}_0(s).$$

Assuming the network determinant $\Delta(s) \triangleq \det\mathbf{M}(s)$ is not identically zero, Cramer's rule / matrix adjugate inversion $\mathbf{M}^{-1}(s) = \operatorname{adj}(\mathbf{M}(s)) / \Delta(s)$ extracts any scalar output $Y(s) = \mathbf{c}^T \mathbf{V}(s)$ in exact additive form:

$$Y(s) = \underbrace{\frac{\mathbf{c}^T \operatorname{adj}(\mathbf{M}(s))\,\mathbf{i}_0(s)}{\Delta(s)}}_{Y_{\mathrm{ZI}}(s)\text{ (zero-input natural response)}} + \underbrace{\frac{\mathbf{c}^T \operatorname{adj}(\mathbf{M}(s))\,\mathbf{b}(s)}{\Delta(s)}}_{H(s) = N(s)/D(s)}\,X(s).$$

This matrix proof establishes three fundamental theorems of linear circuit theory:
1. **Exact Zero-Input / Zero-State Superposition:** Total response always splits cleanly into $Y(s) = Y_{\mathrm{ZI}}(s) + Y_{\mathrm{ZS}}(s)$, where $Y_{\mathrm{ZI}}$ depends linearly on initial conditions and $Y_{\mathrm{ZS}} = H(s)X(s)$ depends linearly on external excitation.
2. **Shared Characteristic Modes:** Every transfer function $H(s)$ in the circuit has poles that form a **subset** of the roots of the global network determinant $\Delta(s) = 0$ (the natural frequencies of the unforced circuit).
3. **Hidden Unobservable/Uncontrollable Modes via Pole-Zero Cancellation:** If a common factor $(s - p^*)$ divides both $\mathbf{c}^T \operatorname{adj}(\mathbf{M}(s))\mathbf{b}(s)$ and $\Delta(s)$, it cancels from $H(s)$—making mode $e^{p^* t}$ invisible in the zero-state port map $Y_{\mathrm{ZS}}(s)$ even though it still appears in $Y_{\mathrm{ZI}}(s)$! If $\operatorname{Re}\{p^*\} \ge 0$, an apparently BIBO-stable transfer function conceals an **internally unstable** circuit that diverges from any infinitesimal initial perturbation.

### 2.2 Pole-Zero Geometric Vector Evaluation of $|H(j\omega)|$ and $\angle H(j\omega)$

For any strictly BIBO-stable rational network function $H(s) = K\,\frac{\prod_{k=1}^m (s - z_k)}{\prod_{i=1}^n (s - p_i)}$, sinusoidal steady-state frequency response is obtained by evaluating $H(s)$ along the imaginary axis $s = j\omega$. In the complex $s$-plane, each factor $(j\omega - z_k)$ or $(j\omega - p_i)$ is the **directed vector** originating at zero $z_k$ or pole $p_i$ and terminating at the test point $j\omega$ on the vertical axis. Writing each vector in polar form,

$$j\omega - z_k = r_{zk}(\omega)\,e^{j\psi_k(\omega)}, \qquad j\omega - p_i = r_{pi}(\omega)\,e^{j\phi_i(\omega)},$$

where $r_{zk}(\omega) = |j\omega - z_k|$, $r_{pi}(\omega) = |j\omega - p_i|$, and $\psi_k, \phi_i$ are counterclockwise angles measured from the positive real axis, yields the exact **geometric pole-zero magnitude and phase laws**:

$$|H(j\omega)| = |K|\,\frac{\prod_{k=1}^{m} r_{zk}(\omega)}{\prod_{i=1}^{n} r_{pi}(\omega)}, \qquad \angle H(j\omega) = \angle K + \sum_{k=1}^{m} \psi_k(\omega) - \sum_{i=1}^{n} \phi_i(\omega).$$

This geometric factorization explains every qualitative shape of AC frequency response instantaneously:
- **Resonant peaking:** When a lightly damped complex pole $p_i = -\sigma + j\omega_d$ sits close to the $j\omega$ axis ($\sigma \ll \omega_d$), sweeping $j\omega$ past $j\omega_d$ shrinks vector length $r_{pi}(\omega)$ to a sharp minimum $\sigma$ while swinging angle $\phi_i(\omega)$ rapidly from nearly $-90^\circ$ through $0^\circ$ to $+90^\circ$—driving a tall magnitude peak and rapid $-180^\circ$ phase drop!
- **Transmission notch:** Placing a conjugate zero pair directly on the imaginary axis ($z_{1,2} = \pm j\omega_z$) drives $r_{z1}(\omega_z) = 0$, forcing $|H(j\omega_z)| = 0$ identically and producing an instantaneous $+180^\circ$ phase jump as $j\omega$ crosses $j\omega_z$.
- **All-pass phase shift:** Pairing an LHP pole at $-\sigma$ with its mirror RHP zero at $+\sigma$ keeps $r_z(\omega) \equiv r_p(\omega)$ for *all* $\omega$ ($|H(j\omega)| = 1$ flat!), while angles sum constructively to $-2\arctan(\omega/\sigma)$.

### 2.3 BIBO Stability Proof and Hurwitz LHP Polynomial Conditions

An LTI network is **Bounded-Input, Bounded-Output (BIBO) stable** if every bounded input $|x(t)| \le M_x < \infty$ produces a bounded output $|y_{\mathrm{ZS}}(t)| \le M_y < \infty$ for all $t \ge 0$. Prove that absolute integrability $\int_0^\infty |h(\tau)|\,d\tau < \infty$ is both sufficient and necessary:
- **Sufficiency:** $|y_{\mathrm{ZS}}(t)| = \left|\int_0^t h(\tau)x(t - \tau)\,d\tau\right| \le M_x \int_0^\infty |h(\tau)|\,d\tau < \infty$.
- **Necessity:** Suppose $\int_0^\infty |h(\tau)|\,d\tau = \infty$. For any large $T > 0$, construct the bounded test input $x_T(t) = \operatorname{sgn}\!\bigl(h(T - t)\bigr)$ ($|x_T(t)| \le 1$). At time $t = T$, $y_{\mathrm{ZS}}(T) = \int_0^T |h(\tau)|\,d\tau$, which grows without bound as $T \to \infty$!

For a proper rational $H(s)$ whose impulse response is a finite sum of $t^{r-1}e^{\sigma_i t}\cos(\omega_{di} t + \phi_i)$ terms (plus optional $c_0\delta(t)$), $\int_0^\infty |h(t)|\,dt < \infty$ holds **if and only if every pole lies strictly in the open left-half plane ($\operatorname{Re}\{p_i\} < 0$)**. Notice why a lossless $LC$ tank with simple poles $s = \pm j\omega_0$ is **marginally stable, NOT BIBO stable**: $\int_0^\infty |\sin(\omega_0 t)|\,dt = \infty$, and driving it with bounded input $\cos(\omega_0 t)$ excites an unbounded ramp $\propto t\sin(\omega_0 t)$!

To test whether a denominator polynomial $D(s) = a_n s^n + a_{n-1}s^{n-1} + \dots + a_0$ ($a_n > 0$) is **Hurwitz** (all roots in open LHP) without root-finding:
1. **Necessary condition:** Expanding $a_n \prod (s + \sigma_k)\prod\bigl[(s + \alpha_\ell)^2 + \beta_\ell^2\bigr]$ with all $\sigma_k, \alpha_\ell > 0$ produces strictly positive coefficients—so *every* $a_k$ must exist and be strictly positive ($a_k > 0$). (Sufficient for $n = 1, 2$, but **not** for $n \ge 3$!)
2. **Sufficient condition for $n = 3$ (Routh–Hurwitz proof via $j\omega$-crossing):** For $D(s) = s^3 + a_2 s^2 + a_1 s + a_0$ ($a_2, a_1, a_0 > 0$), a conjugate pair crosses into the RHP when $D(j\omega_c) = (a_0 - a_2\omega_c^2) + j\omega_c(a_1 - \omega_c^2) = 0$. The imaginary part fixes $\omega_c^2 = a_1$, and substituting into the real part gives the stability boundary $a_0 = a_2 a_1$. Thus $D(s)$ is strictly Hurwitz **if and only if** $a_2, a_1, a_0 > 0$ and $a_2 a_1 > a_0$—matching positivity of the first column $\{1,\ a_2,\ (a_2 a_1 - a_0)/a_2,\ a_0\}$ of the Routh array!

## 3. Quantitative Scaling & Regime Comparison Table

| Pole-Zero Configuration | Pole Half-Plane Location | Impulse Response $h(t)$ Tail | BIBO Stability Class | Dominant Frequency / Circuit Behavior |
| --- | --- | --- | --- | --- |
| Strictly passive damped $RLC$ | All $\operatorname{Re}\{p_i\} < 0$ | Decays as $t^{r-1}e^{\sigma_{\max} t} \to 0$ | Strictly BIBO stable | Finite steady-state $H(j\omega)$ exists for all $\omega$ |
| Ideal lossless $LC$ / integrator | Simple poles on $\operatorname{Re}\{p\} = 0$ | Constant or sustained sinusoid | Marginally stable (NOT BIBO) | Bounded input at $\omega_0$ causes unbounded $t\sin\omega_0 t$ |
| Active positive feedback ($K \ge 3$) | $\ge 1$ pole in $\operatorname{Re}\{p\} > 0$ or double $j\omega$ | Diverges exponentially $e^{+\sigma t}$ | Unstable | Saturates into rails or self-oscillates without input |
| RHP zero ($z_1 = +\omega_z$), LHP poles | All $\operatorname{Re}\{p_i\} < 0$, $\operatorname{Re}\{z_1\} > 0$ | Exponentially decaying, reversed initial sign | Strictly BIBO stable | Non-minimum-phase lag and initial step undershoot |
| Exact RHP pole-zero cancellation | $p^* = z^* > 0$ cancels in $H(s)$ | Hidden mode absent from $h(t)$ | Externally BIBO, **internally unstable** | Any infinitesimal initial energy or tolerance drift blows up |

## 4. Worked Example: Second-Order Transfer Function Pole-Zero and DC Audit

Consider a synthetic active/passive network function $H(s) = \frac{100(s + 10)}{s^2 + 8.0 s + 100}$ (dimensionless voltage gain).

1. **Poles, zero, and DC gain:** Setting the numerator to zero locates a single LHP zero at $z_1 = -10.0\text{ rad/s}$. Solving $s^2 + 8.0 s + 100 = 0$ yields complex conjugate LHP poles:
   $$p_{1,2} = -4.0 \pm j\sqrt{100 - 16} = -4.0 \pm j\,9.165\text{ rad/s} \qquad (\omega_n = 10.0\text{ rad/s},\ \zeta = 0.400).$$
   Because all poles satisfy $\operatorname{Re}\{p\} = -4.0 < 0$, the network is strictly BIBO stable, with DC gain $H(0) = \frac{100 \times 10}{100} = 10.0$ and high-frequency rolloff $H(s) \sim 100/s$.
2. **Geometric vector check at $\omega = 9.165\text{ rad/s}$:** Vector distances to $s = j9.165$ are $r_z = \sqrt{10^2 + 84} = 13.565$, $r_{p1} = 4.000$ (horizontal distance to upper pole), and $r_{p2} = \sqrt{4^2 + (2 \times 9.165)^2} = 18.762$, predicting $|H(j9.165)| = \frac{100 \times 13.565}{4.000 \times 18.762} = 18.08$ (almost $1.81\times$ the DC gain due to proximity to $p_1$!).
3. **Impulse response:** Rewriting $H(s) = 100\frac{(s + 4) + 6}{(s + 4)^2 + 84}$ gives
   $$h(t) = e^{-4t}\!\left(100\cos(9.165 t) + \frac{600}{9.165}\sin(9.165 t)\right)u(t) = e^{-4t}\!\bigl(100\cos(9.165 t) + 65.47\sin(9.165 t)\bigr)u(t).$$

## 5. Model Breakdown & Bench Confounders

1. **Supply-Rail Saturation Masking Linear Instability:** An unstable active op-amp circuit with RHP poles cannot grow to infinity on a physical bench; its output clips at $\pm V_{\mathrm{cc}}$ or enters a nonlinear limit cycle, hiding the linear exponential growth rate once amplitude exceeds a few volts.
2. **Imperfect Pole-Zero Cancellation Under Component Tolerance:** Attempting to stabilize an unstable block by cascading a matching RHP zero fails physically because even a $0.1\%$ resistor mismatch splits the canceled pair into an observable RHP pole residue that grows exponentially.
3. **Unmodeled High-Frequency Parasitic Poles:** Measuring an op-amp filter only near its nominal passband omits high-frequency internal op-amp poles and PCB capacitance; closing a feedback loop around the circuit can drive those neglected poles across the $j\omega$ axis into high-frequency oscillation.
4. **Nonzero Initial Stored Energy Contaminating Zero-State Measurements:** Estimating $H(s) = Y(s)/X(s)$ from a bench step response assumes $i_L(0^-) = 0$ and $v_C(0^-) = 0$; residual charge on large electrolytic coupling capacitors adds $Y_{\mathrm{ZI}}(s)$ onto the measured waveform and biases fitted pole-zero locations.

All network transfer functions and stability boundaries in this module are original synthetic teaching models carrying no closed-loop hardware commissioning, industrial safety interlock, or clinical regulatory claims.
