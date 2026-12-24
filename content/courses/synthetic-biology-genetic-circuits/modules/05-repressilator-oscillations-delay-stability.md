# Synthetic Oscillators: Repressilator Hopf Bifurcations & Delay Stability

## Learning aims

Biological clocks—from bacterial circadian timing to synthetic cellular oscillators—convert steady biochemical energy and transcriptional regulation into autonomous, sustained rhythmic oscillations. Engineering a synthetic genetic oscillator exposes a subtle dynamical requirement: unlike bistable memory (which needs net positive feedback), sustained autonomous oscillation requires **negative feedback combined with sufficient nonlinearity (steepness) and phase delay**. In this module we formulate both the simplified three-ODE and full six-ODE symmetric **repressilator** rings, compute their circulant Jacobian eigenvalues, derive exact Hopf bifurcation thresholds linking Hill cooperativity $n$, promoter strength $\alpha$, and mRNA-to-protein timescale ratio $\beta$, and solve the critical delay $\tau_c$ and oscillation period of a single-gene delayed negative-feedback oscillator.

## Ring topology and why phase lag creates oscillation

In a single first-order negative autoregulator without delay ($\frac{dy}{dt} = f(y) - \gamma y$), the phase space is one-dimensional and trajectories cannot cross themselves; consequently, a scalar ODE with instantaneous feedback can **never** oscillate. Oscillations emerge only when negative feedback traverses multiple sequential biochemical steps (such as a three-gene transcriptional ring, explicit transcription-translation intermediates, or finite maturation delays) so that the repressive signal arrives approximately $180^\circ$ ($\pi$ radians) out of phase with the current protein peak. Together with the inherent $180^\circ$ sign inversion of negative feedback, total loop phase lag reaches $360^\circ$, turning corrective damping into self-sustaining regenerative oscillations via a **Hopf bifurcation**.

Consider three abstract synthetic transcriptional repressors $(p_1, p_2, p_3)$ wired in a cyclic inhibition ring: $p_3$ represses synthesis of $p_1$, $p_1$ represses $p_2$, and $p_2$ represses $p_3$. Notice that a ring with an **odd** number of repressors has net negative loop feedback ($-1 \times -1 \times -1 = -1$), favoring oscillation, whereas an **even** ring (such as the two-repressor toggle switch of Module 4) has net positive feedback ($-1 \times -1 = +1$), favoring bistability!

## Derivation: Hopf bifurcation thresholds for 3-ODE, 6-ODE, and delayed oscillators

### 1. Three-ODE protein-only repressilator ring

In dimensionless concentration and time units ($\gamma_p = 1$, $K = 1$), the symmetric three-gene repressilator with Hill cooperativity $n$ and maximal synthesis rate $\alpha$ obeys:

$$\begin{aligned}
\frac{dp_1}{dt} &= \frac{\alpha}{1 + p_3^n} - p_1, \\
\frac{dp_2}{dt} &= \frac{\alpha}{1 + p_1^n} - p_2, \\
\frac{dp_3}{dt} &= \frac{\alpha}{1 + p_2^n} - p_3.
\end{aligned}$$

A unique symmetric fixed point $(p^*, p^*, p^*)$ satisfies $p^*(1 + (p^*)^n) = \alpha$. Defining the local negative-feedback slope magnitude $s = \left|f'(p^*)\right| = \frac{\alpha\,n (p^*)^{n-1}}{(1 + (p^*)^n)^2} = \frac{n (p^*)^n}{1 + (p^*)^n}$, the $3 \times 3$ Jacobian matrix at $(p^*, p^*, p^*)$ is circulant:

$$J = \begin{pmatrix} -1 & 0 & -s \\ -s & -1 & 0 \\ 0 & -s & -1 \end{pmatrix}.$$

Its characteristic polynomial factors cleanly as $(\lambda + 1)^3 + s^3 = 0$, yielding the three exact eigenvalues from the cube roots of $-1$ ($\{-1,\, e^{+i\pi/3},\, e^{-i\pi/3}\}$):

$$\begin{aligned}
\lambda_0 &= -1 - s < 0, \\
\lambda_{1,2} &= -1 + s\left(\frac{1}{2} \pm i\frac{\sqrt{3}}{2}\right) = \left(-1 + \frac{s}{2}\right) \pm i\frac{\sqrt{3}}{2}\,s.
\end{aligned}$$

The complex-conjugate pair $\lambda_{1,2}$ crosses the imaginary axis (triggering a **Hopf bifurcation** into sustained limit-cycle oscillations) precisely when $\mathrm{Re}(\lambda_{1,2}) > 0$:

$$-1 + \frac{s}{2} > 0 \iff s > 2 \iff \frac{n (p^*)^n}{1 + (p^*)^n} > 2 \iff (n - 2)(p^*)^n > 2.$$

This inequality yields a celebrated structural bound: because $\frac{(p^*)^n}{1 + (p^*)^n} < 1$, a 3-ODE protein-only repressilator **can never oscillate when $n \le 2$**! Sustained oscillation in the reduced 3-ODE model strictly requires $n > 2$ (for instance $n = 3$, requiring $(p^*)^3 > 2$, i.e. $p^* > 2^{1/3} = 1.2599$ and $\alpha > 3 \cdot 2^{1/3} = 3.7798$). At the Hopf onset ($s = 2$), the imaginary frequency is $\omega_H = \sqrt{3}$ (dimensionless period $T_H = 2\pi / \sqrt{3} = 3.628$).

### 2. Six-ODE repressilator with explicit mRNA intermediate dynamics

Why did the classic Elowitz-Leibler synthetic repressilator oscillate experimentally with dimeric repressors ($n \approx 2$)? Because explicit transcription and translation add three extra first-order lag stages! Including dimensionless mRNA levels $(m_1, m_2, m_3)$ alongside protein levels $(p_1, p_2, p_3)$ with protein-to-mRNA decay ratio $\beta = \gamma_p / \gamma_m$ (measuring time in units of mRNA lifetime $1 / \gamma_m$):

$$\begin{aligned}
\frac{dm_i}{dt} &= \frac{\alpha}{1 + p_{i-1}^n} - m_i, \\
\frac{dp_i}{dt} &= \beta\big(m_i - p_i\big), \qquad i \in \{1, 2, 3\} \pmod{3}.
\end{aligned}$$

Linearizing around the identical symmetric fixed point $m_i^* = p_i^* = p^*$ yields the six-degree characteristic equation $(\lambda + 1)^3(\lambda + \beta)^3 = -(\beta s)^3$. Extracting the complex root $\lambda = i \omega$ ($\omega > 0$) matching $e^{+i\pi/3} = \frac{1}{2} + i\frac{\sqrt{3}}{2}$ gives:

$$\begin{aligned}
(\beta - \omega^2) + i\omega(1 + \beta) &= \beta s\left(\frac{1}{2} + i\frac{\sqrt{3}}{2}\right), \\
\omega &= \frac{\sqrt{3}\,\beta s}{2(1 + \beta)}, \qquad \beta - \omega^2 = \frac{1}{2}\,\beta s.
\end{aligned}$$

Substituting $\omega$ into the real-part balance and dividing by $\beta > 0$ produces the exact six-ODE Hopf instability boundary for $0 < s < 2$:

$$\frac{(1 + \beta)^2}{\beta} < \frac{3 s^2}{4 - 2 s}.$$

Observe two striking physical consequences of this exact formula:
1. The left-hand side $(1 + \beta)^2 / \beta = \beta + 2 + 1/\beta$ attains its **minimum value of $4$** precisely when $\beta = 1$ ($\gamma_p = \gamma_m$, matched protein and mRNA lifetimes)!
2. At $\beta = 1$, setting $4 < \frac{3 s^2}{4 - 2 s}$ simplifies to $3 s^2 + 8 s - 16 > 0 \implies s > \frac{4}{3} = 1.333$! Because dimeric cooperativity ($n = 2$) achieves slopes up to $s \to 2 > 4/3$, **matched mRNA and protein degradation rates ($\beta \approx 1$, achieved in practice by adding fast degradation tags to the repressors) unlock robust dimeric oscillations**! Conversely, when proteins are very stable ($\beta \ll 1$, so $(1+\beta)^2/\beta \gg 4$), the required slope $s$ is forced back toward $2$, extinguishing dimeric oscillations!

### 3. Single-gene delayed negative-feedback oscillator

Adding an explicit lumped transcription-translation-folding delay $\tau$ to a single negative autoregulator gives the delay differential equation (DDE) linearized around steady state $y^*$:

$$\frac{d(\delta y)}{dt} = -k\,\delta y(t - \tau) - \gamma\,\delta y(t), \qquad k = |f'(y^*)| > \gamma.$$

Substituting the marginal oscillatory ansatz $\delta y(t) = e^{i \omega t}$ yields $i\omega + \gamma = -k(\cos(\omega\tau) - i\sin(\omega\tau))$. Separating real and imaginary parts gives:

$$\begin{aligned}
\cos(\omega \tau_c) &= -\frac{\gamma}{k} \in (-1, 0), \\
\sin(\omega \tau_c) &= \frac{\omega}{k} \implies \omega = \sqrt{k^2 - \gamma^2}, \\
\tau_c &= \frac{\arccos(-\gamma / k)}{\sqrt{k^2 - \gamma^2}}, \qquad T_{\mathrm{osc}} = \frac{2\pi}{\sqrt{k^2 - \gamma^2}}.
\end{aligned}$$

Oscillations occur if and only if feedback gain exceeds degradation ($k > \gamma$) AND total delay exceeds the critical threshold $\tau > \tau_c$. Notice that as $k \to \gamma^+$, $\tau_c \to \infty$, while in the strong-gain limit ($k \gg \gamma$), $\omega \tau_c \to \pi / 2$ so the oscillation period approaches $T_{\mathrm{osc}} \approx 4 \tau_c$.

## Fully worked example

1. **Three-ODE repressilator stability at $n = 3$, $\alpha = 18.0$:**
   Test $p^* = 2.0$: $2.0(1 + 2.0^3) = 2.0 \times 9 = 18.0$ exactly! Compute the feedback slope and eigenvalues:

$$\begin{aligned}
s &= \frac{3 (2.0)^3}{1 + (2.0)^3} = \frac{24}{9} = 2.6667 > 2, \\
\mathrm{Re}(\lambda_{1,2}) &= -1 + \frac{2.6667}{2} = +0.3333 > 0, \\
\mathrm{Im}(\lambda_{1,2}) &= \pm \frac{\sqrt{3}}{2}\left(\frac{8}{3}\right) = \pm 2.3094.
\end{aligned}$$

   Because $\mathrm{Re}(\lambda_{1,2}) > 0$, the symmetric steady state is an unstable spiral and trajectories converge onto a sustained three-phase oscillation (with linear frequency estimate $T_{\mathrm{dim}} = 2\pi / 2.3094 = 2.721$ dimensionless time units).

2. **Six-ODE dimeric repressilator ($n = 2$, $\beta = 1.0$, $p^* = 2.0$, $\alpha = 10.0$):**
   Here $s = \frac{2 (2.0)^2}{1 + (2.0)^2} = 1.600 < 2$ (so the 3-ODE model would remain damped and stable!). Check the six-ODE Hopf criterion:

$$\begin{aligned}
\text{LHS} &= \frac{(1 + 1.0)^2}{1.0} = 4.000, \\
\text{RHS} &= \frac{3 (1.600)^2}{4 - 2(1.600)} = \frac{7.680}{0.800} = 9.600.
\end{aligned}$$

   Because $4.000 < 9.600$, the six-ODE dimeric repressilator oscillates robustly! If protein stability increases ten-fold ($\beta = 0.10$), then LHS jumps to $(1.10)^2 / 0.10 = 12.10 > 9.600$, quenching oscillations completely!

3. **Delayed single-gene oscillator ($\gamma = 0.050\ \mathrm{min}^{-1}$, $k = 0.100\ \mathrm{min}^{-1}$):**
   Here $k / \gamma = 2.0$, so $\cos(\omega \tau_c) = -0.500 \implies \omega \tau_c = 2\pi / 3 = 2.0944\ \mathrm{rad}$ ($120^\circ$):

$$\begin{aligned}
\omega &= \sqrt{0.100^2 - 0.050^2} = \sqrt{0.0075} = 0.08660\ \mathrm{min}^{-1}, \\
\tau_c &= \frac{2.0944}{0.08660} = 24.18\ \mathrm{min}, \\
T_{\mathrm{osc}} &= \frac{2\pi}{0.08660} = 72.55\ \mathrm{min}.
\end{aligned}$$

   Any lumped delay exceeding $24.18\ \mathrm{min}$ destabilizes steady state into a $72.6\ \mathrm{min}$ oscillation!

## Regimes, model breakdown and biosafety/non-clinical scope

Symmetric ODE/DDE oscillator models predict regular, noise-free limit cycles with identical amplitude and phase across all cells. In real cellular populations, three effects govern performance:

- **Intrinsic stochastic phase drift:** Small copy-number fluctuations cause individual cell clocks to diffuse out of phase with one another; without cell-to-cell synchronization or low-noise promoter designs ("sponge" titration elimination and balanced plasmid partitioning), bulk population fluorescence averages out to a flat line even while single cells continue oscillating!
- **Protease queuing saturation:** When all three repressors share a single proteolytic degradation machinery (to make $\beta \approx 1$), Michaelis-Menten saturation of the shared protease couples degradation rates and can widen or synchronize oscillations—or conversely stall them under heavy burden.
- **Basal promoter leakiness:** Adding leakiness $\alpha_0 > 0$ shifts the fixed point upward and compresses effective slope $s$, shrinking the oscillatory parameter window.

All oscillator rate constants, delays, and Hopf boundaries in this module are strictly benign `synthetic-original` teaching models. This package is unreviewed, formative-only, non-clinical, and non-GMP, with zero wet-lab protocols or biosafety authorization.
