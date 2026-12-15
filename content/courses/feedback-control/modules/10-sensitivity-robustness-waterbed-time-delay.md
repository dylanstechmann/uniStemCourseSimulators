# Sensitivity $S(s)$, Complementary Sensitivity $T(s)$, Waterbed Limits, and Time Delays

**Course:** Feedback Control Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware commissioning, clinical dosing, or regulatory safety claims.

## 1. The Algebraic $S + T = 1$ Trade-Off and Performance Peaks

In unity negative feedback with open-loop $L(s) = G_c(s)G_p(s)$, output tracking $Y(s) = T(s)(R(s) - N(s)) + S(s)D_y(s)$ and tracking error $E(s) = S(s)R(s)$ are governed by the **sensitivity function** $S(s)$ and **complementary sensitivity function** $T(s)$:

$$S(s) = \frac{1}{1 + L(s)}, \qquad T(s) = \frac{L(s)}{1 + L(s)}, \qquad S(s) + T(s) \equiv 1 \quad \forall\,s \in \mathbb{C}.$$

Because $S + T = 1$ holds identically at every frequency $\omega$, you cannot make both $|S(j\omega)|$ and $|T(j\omega)|$ small at the same frequency:
- **Low frequencies ($\omega \ll \omega_{gc}$):** Make $|L(j\omega)| \gg 1$ so $|S| \ll 1$ (strong command tracking and output disturbance rejection) while $|T| \approx 1$.
- **High frequencies ($\omega \gg \omega_{gc}$):** Roll off $|L(j\omega)| \ll 1$ so $|T| \ll 1$ (attenuating high-frequency sensor noise $N(s)$ and tolerating unmodeled high-frequency plant dynamics) while $|S| \approx 1$.
- **Crossover band ($\omega \approx \omega_{gc}$):** Peak sensitivity $M_s = \|S\|_\infty = \sup_\omega |S(j\omega)| = 1/d_{\min}$ measures worst-case disturbance amplification and Nyquist proximity to $-1+j0$. Robust classical designs typically enforce $M_s \le 1.6\text{–}2.0$, guaranteeing both $\text{GM} \ge \frac{M_s}{M_s - 1}$ and $\text{PM} \ge 2\arcsin\!\left(\frac{1}{2M_s}\right)$.

## 2. Multiplicative Uncertainty Bounds and Bode's Sensitivity Integral

Suppose the true plant lies inside a multiplicative uncertainty family $\tilde{G}_p(s) = G_p(s)(1 + \Delta_m(s))$ with $|\Delta_m(j\omega)| \le W_m(\omega)$ and the same RHP pole count as $G_p(s)$. By the Small-Gain / Nyquist encirclement boundary, **robust stability** across all perturbations holds if and only if:

$$|T(j\omega)|\,W_m(\omega) < 1 \quad \forall\,\omega \ge 0 \iff |T(j\omega)| < \frac{1}{W_m(\omega)}.$$

When high-frequency model uncertainty exceeds 100% ($W_m(\omega) > 1$ for $\omega > \omega_u$), loop bandwidth $\omega_{gc}$ must stay safely below $\omega_u$ so $|T(j\omega)|$ rolls off before $1/W_m(\omega)$ drops below unity.

Even more fundamentally, for any open-loop $L(s)$ with relative degree $\ge 2$ and open-loop RHP poles $\{p_k\}$ ($\text{Re}(p_k) > 0$), **Bode's Sensitivity Integral** imposes a strict conservation law (**waterbed effect**):

$$\int_0^\infty \ln|S(j\omega)|\,d\omega = \pi \sum_{\text{Re}(p_k)>0} \text{Re}(p_k) \ge 0.$$

Push $|S(j\omega)| < 1$ ($\ln|S| < 0$) over a wider low-frequency band, and $|S(j\omega)|$ **must** bulge above $1$ ($\ln|S| > 0$) elsewhere! Open-loop unstable poles make the right-hand side strictly positive, forcing an even larger sensitivity peak $M_s$ if bandwidth is constrained.

## 3. Pure Time Delays and Phase-Margin Bounds

Transport or computation latency $\tau_d > 0$ multiplies $L(s)$ by $e^{-s\tau_d}$. On the imaginary axis, $|e^{-j\omega\tau_d}| = 1$ leaves the Bode magnitude plot untouched, but phase drops linearly without bound: $\angle e^{-j\omega\tau_d} = -\omega\tau_d\text{ rad} = -\frac{180}{\pi}\omega\tau_d\text{ deg}$. Consequently, a nominal delay-free loop with gain crossover $\omega_{gc}$ and phase margin $\text{PM}_0$ loses phase margin linearly with $\tau_d$, reaching marginal instability at maximum tolerable delay $\tau_{\max}$:

$$\text{PM}(\tau_d) = \text{PM}_0 - \frac{180}{\pi}\,\omega_{gc}\,\tau_d \quad [\text{deg}], \qquad \tau_{\max} = \frac{\text{PM}_{0,\text{rad}}}{\omega_{gc}} \quad [\text{s}].$$

When rational $s$-plane approximations are needed, the first-order Padé approximation $e^{-s\tau_d} \approx \frac{1 - s\tau_d/2}{1 + s\tau_d/2}$ introduces a **right-half-plane zero** at $+2/\tau_d$, accurately predicting initial undershoot and extra phase lag only for $\omega\tau_d \lesssim 1$.

## 4. Worked Example: Synthetic Robustness, Sensitivity Peak, and Delay Ceiling

Consider a synthetic loop whose Nyquist curve stays at minimum distance $d_{\min} = 0.550$ from $-1+j0$, with gain crossover $\omega_{gc} = 6.00\text{ rad/s}$ and delay-free phase margin $\text{PM}_0 = 54.0^\circ$.
- **Sensitivity peak and guaranteed margins:** $M_s = \frac{1}{0.550} = 1.8182$. Guaranteed lower bounds are $\text{GM} \ge \frac{1.8182}{0.8182} = 2.222$ and $\text{PM} \ge 2\arcsin\!\left(\frac{1}{2 \times 1.8182}\right) = 31.90^\circ$.
- **Multiplicative uncertainty:** If sensor/actuator uncertainty reaches $W_m = 0.60$ at a frequency where $|T(j\omega)| = 1.25$, $|T|W_m = 0.75 < 1$ (robustly stable), whereas $W_m = 0.85$ violates $1.25 \times 0.85 = 1.0625 > 1$.
- **Time-delay limit:** $\tau_{\max} = \frac{54.0 \times \pi/180}{6.00} = 0.1571\text{ s}$. Adding $\tau_d = 0.050\text{ s}$ reduces phase margin to $54.0 - \frac{180}{\pi}(6.00)(0.050) = 36.81^\circ$.

## 5. Model Assumptions and Scope Boundaries

Bode's integral assumes relative degree $\ge 2$ (a physical actuator roll-off) and linear time invariance; unstructured uncertainty disks $W_m(\omega)$ conservatively treat phase variations as arbitrary complex perturbations. All examples are synthetic.
