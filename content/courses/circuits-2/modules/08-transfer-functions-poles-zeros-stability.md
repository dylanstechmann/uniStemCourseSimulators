# Network Transfer Functions, Convolution, Pole-Zero Maps, and BIBO Stability

**Course:** Electrical Circuits II (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational utility-grid, clinical-device, or licensing claims.

## 1. Zero-State Network Functions $H(s)$ and Time-Domain Convolution

With all initial stored energies set strictly to zero ($i_L(0^-) = 0, v_C(0^-) = 0$), the ratio of transformed output $Y(s)$ to transformed independent input $X(s)$ defines the **network transfer function**:

$$H(s) = \frac{Y(s)}{X(s)} = \frac{b_m s^m + \dots + b_1 s + b_0}{a_n s^n + \dots + a_1 s + a_0} = K\,\frac{\prod_{k=1}^m (s - z_k)}{\prod_{i=1}^n (s - p_i)}.$$

Depending on the port variables selected, $H(s)$ represents dimensionless voltage gain ($V_2/V_1$) or current gain ($I_2/I_1$), transfer impedance ($V_2/I_1$ in $\Omega$), transfer admittance ($I_2/V_1$ in $\text{S}$), or driving-point impedance/admittance at a single port. Crucially, the total Laplace response decomposes cleanly into $Y(s) = Y_{\text{ZI}}(s) + H(s) X(s)$, separating initial-energy decay from zero-state forced excitation.

Setting $X(s) = \mathcal{L}\{\delta(t)\} = 1$ reveals that $H(s)$ is the Laplace transform of the **unit-impulse response** $h(t) = \mathcal{L}^{-1}\{H(s)\}$. By the Laplace convolution theorem, any causal zero-state output equals the convolution integral:

$$y_{\text{ZS}}(t) = (h * x)(t) = \int_0^t h(\tau)\,x(t - \tau)\,d\tau.$$

## 2. Pole-Zero Maps, BIBO Stability, and Routh–Hurwitz Algebraic Screening

The roots $p_i$ of $D(s) = 0$ (after canceling any common factors with $N(s)$) are the **poles** of $H(s)$; they govern the natural exponential and oscillatory modes $e^{\sigma_i t}\cos(\omega_{di} t)$ present in $h(t)$. The roots $z_k$ of $N(s) = 0$ are the **transmission zeros**; at any frequency $s = z_k$, a sinusoidal-exponential input $e^{z_k t}$ is completely blocked from appearing at the output, and complex zeros alter the phase and residue weights of nearby poles without shifting pole locations.

An LTI network is **Bounded-Input, Bounded-Output (BIBO) stable** if and only if $\int_0^\infty |h(t)|\,dt < \infty$. For rational transfer functions $H(s)$ with no pole-zero cancellations:
- **Strictly BIBO stable:** All poles lie strictly in the open left-half $s$-plane ($\operatorname{Re}\{p_i\} < 0$). Passive $RLC$ networks containing positive dissipation are always BIBO stable.
- **Marginally stable (NOT BIBO stable):** Simple (non-repeated) poles on the $j\omega$ axis (e.g., lossless $LC$ tank $H(s) = \frac{1}{s^2+\omega_0^2}$) and no RHP poles. Driving a lossless tank with a bounded sinusoid $\cos(\omega_0 t)$ produces an unbounded resonant ramp $t\sin(\omega_0 t)$!
- **Unstable:** At least one pole in the open right-half plane ($\operatorname{Re}\{p_i\} > 0$) or a repeated pole on the $j\omega$ axis (can occur in active op-amp or dependent-source feedback circuits).

When a denominator polynomial $D(s) = a_n s^n + a_{n-1}s^{n-1} + \dots + a_0$ ($a_n > 0$) has degree $n \ge 3$, the **Routh–Hurwitz criterion** checks LHP stability without factoring roots: necessary conditions require all coefficients $a_k > 0$ (same sign, none missing), and sufficient conditions require every entry in the first column of the Routh array to remain strictly positive (e.g., for cubic $s^3 + a_2 s^2 + a_1 s + a_0$, $a_2, a_1, a_0 > 0$ and $a_2 a_1 > a_0$). Note an important subtlety: if an unstable RHP pole cancels a RHP zero algebraically in $H(s)$, the input-output map looks stable while the circuit remains **internally unstable**—a fatal trap in active synthesis.

## 3. Worked Example: Second-Order Transfer Function Pole-Zero & DC Audit

Consider a synthetic active/passive network function $H(s) = \frac{100(s + 10)}{s^2 + 8.0 s + 100}$ (dimensionless voltage gain).

1. **Poles, zero, and DC gain:** Setting the numerator to zero locates a single LHP zero at $z_1 = -10\text{ rad/s}$. Solving $s^2 + 8.0 s + 100 = 0$ yields complex conjugate LHP poles:
   $$p_{1,2} = -4.0 \pm j\sqrt{100 - 16} = -4.0 \pm j\,9.165\text{ rad/s} \qquad (\omega_n = 10.0\text{ rad/s},\ \zeta = 0.400).$$
   Because all poles satisfy $\operatorname{Re}\{p\} = -4.0 < 0$, the network is strictly BIBO stable, with DC gain $H(0) = \frac{100 \times 10}{100} = 10.0$ and high-frequency rolloff $H(s) \sim 100/s$.
2. **Impulse response:** Rewriting $H(s) = 100\frac{(s+4) + 6}{(s+4)^2 + 84}$ gives
   $$h(t) = e^{-4t}\left(100\cos(9.165 t) + \frac{600}{9.165}\sin(9.165 t)\right)u(t) = e^{-4t}\left(100\cos(9.165 t) + 65.47\sin(9.165 t)\right)u(t).$$

## 4. Model Assumptions and Scope Boundaries

Transfer-function analysis strictly requires zero initial energy at $t=0^-$ and linear operation away from op-amp supply rails or saturation. Pole-zero cancellation hides unobservable or uncontrollable internal modes, so state-space verification is required whenever internal stability matters.
