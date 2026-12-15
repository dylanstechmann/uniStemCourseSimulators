# Bode Magnitude and Phase Plots: Asymptotes, Corner Corrections, and RHP Zeros

**Course:** Electrical Circuits II (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational utility-grid, clinical-device, or licensing claims.

## 1. Standard Bode Factorization and Straight-Line Magnitude/Phase Rules

Evaluating a stable transfer function along the imaginary axis $s = j\omega$ gives the sinusoidal steady-state frequency response $H(j\omega) = |H(j\omega)| \angle H(j\omega)$. Expressing magnitude in **decibels** ($\text{dB}$) via $|H(j\omega)|_{\text{dB}} = 20\log_{10}|H(j\omega)|$ converts multiplicative poles and zeros into additive curves. First factor $H(j\omega)$ into **Bode standard (time-constant) form**, normalizing every nonzero pole and zero constant term to $1$:

$$H(j\omega) = K_0\,(j\omega)^N \,\frac{\prod_k \left(1 + j\frac{\omega}{\omega_{zk}}\right)\prod_q \left(1 + j2\zeta_q\frac{\omega}{\omega_{nq}} - \left(\frac{\omega}{\omega_{nq}}\right)^2\right)}{\prod_i \left(1 + j\frac{\omega}{\omega_{pi}}\right)\prod_r \left(1 + j2\zeta_r\frac{\omega}{\omega_{nr}} - \left(\frac{\omega}{\omega_{nr}}\right)^2\right)},$$

where $K_0$ is the low-frequency (or midband) gain constant (distinct from the root-locus leading gain $K$!). Each elementary factor contributes cleanly on a $\log_{10}\omega$ axis:

1. **Constant $K_0$:** Flat magnitude $20\log_{10}|K_0|\text{ dB}$; phase $0^\circ$ ($K_0 > 0$) or $-180^\circ$ ($K_0 < 0$).
2. **Origin pole/zero $(j\omega)^N$:** Slope $+20N\text{ dB/decade}$ passing through $0\text{ dB}$ at $\omega = 1\text{ rad/s}$ (for $K_0=1$); constant phase $+90^\circ \cdot N$.
3. **Simple LHP corner $(1 + j\omega/\omega_c)^{\pm 1}$:**
   - **Magnitude:** $0\text{ dB}$ for $\omega < \omega_c$, transitioning to $\pm 20\text{ dB/dec}$ for $\omega > \omega_c$. Exact corner error at $\omega = \omega_c$ is $\pm 20\log_{10}(\sqrt{2}) = \pm 3.01\text{ dB}$ (and $\pm 0.97\text{ dB}$ at $0.5\omega_c$ and $2\omega_c$).
   - **Phase:** Approximated linearly from $0^\circ$ at $0.1\omega_c$ to $\pm 90^\circ$ at $10\omega_c$ (slope $\pm 45^\circ/\text{dec}$, passing through $\pm 45^\circ$ at $\omega_c$). Exact error at $0.1\omega_c$ and $10\omega_c$ is $\pm 5.71^\circ$.
4. **Complex conjugate pair $\left[1 - (\omega/\omega_n)^2 + j2\zeta(\omega/\omega_n)\right]^{-1}$:** Slope changes by $-40\text{ dB/dec}$ above $\omega_n$, and phase transitions by $-180^\circ$. Crucially, at $\omega = \omega_n$, the exact magnitude is $|H_{\text{quad}}(j\omega_n)| = \frac{1}{2\zeta}$, adding $-20\log_{10}(2\zeta)\text{ dB}$ over the asymptote: for $\zeta < 0.5$, this yields positive **resonant peaking** ($+6.02\text{ dB}$ at $\zeta = 0.25$). The peak magnitude $M_r = \frac{1}{2\zeta\sqrt{1-\zeta^2}}$ occurs at $\omega_r = \omega_n\sqrt{1 - 2\zeta^2}$ whenever $\zeta < 1/\sqrt{2} \approx 0.7071$.

## 2. Minimum-Phase vs. Non-Minimum-Phase (RHP) Zeros

Suppose a factor has a **right-half-plane (RHP) zero** at $s = +\omega_z$: $(1 - j\omega/\omega_z)$. Its magnitude $\sqrt{1 + (\omega/\omega_z)^2}$ is **identical** to that of an LHP zero at $-\omega_z$, so Bode magnitude cannot distinguish them! However, its phase is $-\arctan(\omega/\omega_z) \in (0^\circ, -90^\circ)$—adding **negative phase lag** just like an LHP pole while boosting high-frequency gain. Networks containing RHP zeros (such as bridged-T or feedthrough paths) are **non-minimum-phase** and exhibit initial undershoot in step responses.

## 3. Worked Example: Exact vs. Asymptotic Bode Audit

Consider the transfer function $H(s) = \frac{20.0\,(1 + s/100)}{(1 + s/10.0)(1 + s/1000)}$.

1. **DC level and asymptotic magnitude:** At low frequencies ($\omega \ll 10\text{ rad/s}$), $20\log_{10}(20.0) = 26.02\text{ dB}$. From $\omega = 10$ to $\omega = 100\text{ rad/s}$, the pole at $10$ drops the asymptote at $-20\text{ dB/dec}$ to $26.02 - 20.00 = 6.02\text{ dB}$ at $\omega = 100\text{ rad/s}$. Above $100\text{ rad/s}$, the zero at $100$ flattens the slope to $0\text{ dB/dec}$ until the second pole at $1000\text{ rad/s}$ resumes $-20\text{ dB/dec}$.
2. **Exact magnitude and phase at $\omega = 100\text{ rad/s}$:**
   $$H(j100) = \frac{20.0\,(1 + j1.00)}{(1 + j10.0)(1 + j0.100)} \implies |H(j100)| = \frac{20\sqrt{2}}{\sqrt{101}\sqrt{1.01}} = 2.8004 = +8.944\text{ dB},$$
   Notice the exact value $+8.944\text{ dB}$ sits $+2.92\text{ dB}$ above the $+6.02\text{ dB}$ corner asymptote (reflecting $+3.01\text{ dB}$ from the zero corner minus $0.086\text{ dB}$ from the adjacent poles!). Meanwhile, exact phase at $\omega = 100\text{ rad/s}$ is
   $$\angle H(j100) = \arctan(1) - \arctan(10) - \arctan(0.1) = 45^\circ - 84.29^\circ - 5.71^\circ = -45.0^\circ.$$

## 4. Model Assumptions and Scope Boundaries

Bode plots strictly represent steady-state linear sinusoidal gain and phase; they require all poles of $H(s)$ to lie in the open LHP (stable network) for steady-state sinusoidal measurements to exist physically. Nonlinear harmonic distortion and loop-closing Nyquist stability criteria lie outside this module.
