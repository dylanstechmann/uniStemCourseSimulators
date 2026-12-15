# Frequency Response, Asymptotic Bode Plots, Gain Margin, and Phase Margin

**Course:** Feedback Control Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware commissioning, clinical dosing, or regulatory safety claims.

## 1. Sinusoidal Steady State and Asymptotic Bode Construction

Evaluating a stable LTI transfer function $L(s)$ along the imaginary axis $s = j\omega$ gives the complex frequency response $L(j\omega) = |L(j\omega)|e^{j\angle L(j\omega)}$. A **Bode plot** graphs log-magnitude $20\log_{10}|L(j\omega)|$ in decibels ($\text{dB}$) and phase $\angle L(j\omega)$ in degrees against $\log_{10}\omega$ so multiplicative factors add cleanly:
- **Gain $K$:** Constant $20\log_{10}|K|\text{ dB}$, phase $0^\circ$ (or $-180^\circ$ if $K<0$).
- **Origin poles/zeros $(j\omega)^{\pm N}$:** Slope $\pm 20N\text{ dB/decade}$, constant phase $\pm 90N^\circ$.
- **Real LHP pole $(1 + j\omega/\omega_c)^{-1}$:** Break frequency $\omega_c$; asymptote shifts by $-20\text{ dB/decade}$ above $\omega_c$ (actual curve is $-3.01\text{ dB}$ at $\omega_c$), with phase $-45^\circ$ at $\omega_c$ and $-90^\circ$ asymptotically.
- **Underdamped quadratic poles $\left(1 + 2\zeta(j\omega/\omega_n) + (j\omega/\omega_n)^2\right)^{-1}$:** Asymptote shifts by $-40\text{ dB/decade}$ above $\omega_n$, while exact magnitude at $\omega_n$ is $\frac{1}{2\zeta}$. For $\zeta < 1/\sqrt{2} = 0.7071$, a resonant peak $M_r = \frac{1}{2\zeta\sqrt{1-\zeta^2}} > 1$ occurs at $\omega_r = \omega_n\sqrt{1 - 2\zeta^2}$.

The closed-loop **$-3\text{ dB}$ bandwidth** $\omega_{BW}$ (frequency where $|T(j\omega)| = |T(0)|/\sqrt{2}$) scales proportionally with speed ($\omega_{BW} \approx \omega_n\sqrt{1 - 2\zeta^2 + \sqrt{4\zeta^4 - 4\zeta^2 + 2}}$), trading off fast tracking against high-frequency sensor noise rejection.

## 2. Gain Crossover, Phase Crossover, Gain Margin, and Phase Margin

For an open-loop minimum-phase transfer function $L(s)$ whose closed-loop is nominally stable:
- **Gain crossover frequency $\omega_{gc}$:** The frequency where $|L(j\omega_{gc})| = 1$ ($0\text{ dB}$).
- **Phase crossover frequency $\omega_{pc}$:** The frequency where $\angle L(j\omega_{pc}) = -180^\circ$.
- **Phase Margin ($\text{PM}$):** Distance in phase above $-180^\circ$ at $\omega_{gc}$:
  $$\text{PM} = 180^\circ + \angle L(j\omega_{gc}).$$
- **Gain Margin ($\text{GM}$):** Factor by which loop gain can be multiplied before reaching instability at $\omega_{pc}$:
  $$\text{GM}_{\text{linear}} = \frac{1}{|L(j\omega_{pc})|}, \qquad \text{GM}_{\text{dB}} = -20\log_{10}|L(j\omega_{pc})|.$$

Positive margins ($\text{GM}_{\text{dB}} > 0$ and $\text{PM} > 0^\circ$) indicate stability for minimum-phase open-loop systems. Under second-order dominance ($L(s) = \frac{\omega_n^2}{s(s + 2\zeta\omega_n)}$), phase margin maps directly to closed-loop damping ratio via:

$$\text{PM} = \arctan\!\left(\frac{2\zeta}{\sqrt{\sqrt{1 + 4\zeta^4} - 2\zeta^2}}\right) \approx 100^\circ\,\zeta \quad (\text{for } 0 \le \text{PM} \le 65^\circ).$$

## 3. Worked Example: Synthetic Third-Order Bode Crossover and Margin Audit

Consider $L(s) = \frac{40}{s(s + 2)(s + 5)}$.
- **Phase crossover $\omega_{pc}$:** Setting $\angle L(j\omega_{pc}) = -90^\circ - \arctan(\omega_{pc}/2) - \arctan(\omega_{pc}/5) = -180^\circ$ requires $\arctan(\omega_{pc}/2) + \arctan(\omega_{pc}/5) = 90^\circ$, i.e., $\omega_{pc} = \sqrt{2 \times 5} = \sqrt{10} = 3.1623\text{ rad/s}$. Evaluating magnitude there:
  $$|L(j\sqrt{10})| = \frac{40}{\sqrt{10}\sqrt{10 + 4}\sqrt{10 + 25}} = \frac{40}{\sqrt{10 \times 14 \times 35}} = \frac{40}{70} = 0.5714.$$
  Hence $\text{GM}_{\text{linear}} = \frac{70}{40} = 1.750$ ($\text{GM}_{\text{dB}} = 20\log_{10}(1.750) = 4.861\text{ dB}$).
- **Gain crossover $\omega_{gc}$:** Solving $\omega_{gc}\sqrt{\omega_{gc}^2 + 4}\sqrt{\omega_{gc}^2 + 25} = 40$ numerically gives $\omega_{gc} = 2.257\text{ rad/s}$, where $\angle L(j2.257) = -90^\circ - 48.45^\circ - 24.30^\circ = -162.75^\circ$, yielding $\text{PM} = 180^\circ - 162.75^\circ = 17.25^\circ$. Using $\zeta \approx \text{PM}/100^\circ \approx 0.17$, the loop will ring heavily unless a lead compensator raises $\text{PM}$ above $45^\circ$.

## 4. Model Assumptions and Scope Boundaries

Reading stability directly from $\text{GM} > 1$ and $\text{PM} > 0^\circ$ on a Bode plot assumes a single crossover each and no open-loop RHP poles; non-minimum-phase or open-loop unstable plants require the full Nyquist criterion. All calculations are synthetic teaching exercises.
