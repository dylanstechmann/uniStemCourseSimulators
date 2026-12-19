# First-Order Dynamic Sensor Response: Thermal and Fluid Probes

**Course:** Instrumentation and Sensors (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory clearance, or commercial claims.

## 1. Lumped-Parameter First-Order Governing Equation

Real physical sensors rarely track rapid changes instantaneously because internal energy or mass storage opposes sudden transitions. A cylindrical thermometer bulb, bead thermistor, pneumatic cavity, or RC front-end filter stores energy in a single capacitance while exchanging flux across a single resistance.

For a small thermal probe of mass $m = \rho V$, specific heat $c_p$, surface area $A$, and uniform temperature $T(t)$ in a fluid at $T_\infty(t)$ with convective coefficient $h$, the thermal capacitance is $C_{\text{th}} = \rho c_p V$ [J/K] and convective surface resistance is $R_{\text{th}} = 1 / (h A)$ [K/W]. Balancing stored heat against convection gives $C_{\text{th}}\,\dot{T} = h A\,(T_\infty(t) - T(t))$. Expressing calibrated output $y(t)$ driven by measurand $u(t)$ with static sensitivity $K$ yields the canonical linear time-invariant (LTI) first-order sensor ODE:

$$\tau\,\frac{dy(t)}{dt} + y(t) = K\,u(t), \qquad \tau = R_{\text{th}} C_{\text{th}} = \frac{\rho c_p V}{h A}.$$

Crucially, $\tau$ is an **extrinsic system property**: moving a probe from stagnant air ($h \approx 10\text{ W/(m}^2\cdot\text{K)}$) to stirred water ($h \approx 500\text{ W/(m}^2\cdot\text{K)}$) cuts $\tau$ fiftyfold without changing static sensitivity $K$. The lumped reduction holds when internal conduction resistance is negligible relative to surface convection, quantified by the dimensionless **Biot number**:

$$\text{Bi} = \frac{h L_c}{k_s} < 0.1, \qquad L_c = \frac{V}{A},$$

where $k_s$ is the solid's thermal conductivity and $L_c$ is its characteristic volume-to-area ratio ($r/2$ for a long cylinder, $r/3$ for a sphere).

## First-Principles Derivation

### Exact Step Response via Integrating Factor

Consider a probe initially at $y(0)$ subjected at $t = 0$ to a step input $u(t) = u_0$ ($t \ge 0$). Writing the ODE in standard linear form and multiplying by the integrating factor $\mu(t) = e^{t/\tau}$:

$$\frac{dy}{dt} + \frac{1}{\tau}\,y(t) = \frac{K u_0}{\tau} \implies \frac{d}{dt}\!\left(e^{t/\tau} y(t)\right) = \frac{K u_0}{\tau}\,e^{t/\tau}.$$

Integrating from $0$ to $t$ gives $e^{t/\tau} y(t) - y(0) = K u_0(e^{t/\tau} - 1)$, yielding the exact step solution:

$$y(t) = K u_0\left(1 - e^{-t/\tau}\right) + y(0)\,e^{-t/\tau} = y_\infty + (y_0 - y_\infty)\,e^{-t/\tau},$$

where $y_\infty = K u_0$. From the zero-initial-state form $y(t) = K u_0(1 - e^{-t/\tau})$, standard timing metrics follow immediately:
- **Time-constant milestones:** $63.21\%$ completion at $t = \tau$, $95.02\%$ at $3\tau$, and $99.33\%$ at $5\tau$.
- **Arbitrary fractional settling:** Reaching fraction $1 - \epsilon$ requires $t_{1-\epsilon} = -\tau\ln(\epsilon)$ (e.g., $98\%$ requires $\tau\ln(50) \approx 3.912\,\tau$).
- **10%-to-90% rise time:** $t_r = t_{90} - t_{10} = \tau\ln(0.90/0.10) = \tau\ln(9) \approx 2.197\,\tau$.
- **Log-linear identification:** Plotting $\ln\!\left(\frac{y_\infty - y(t)}{y_\infty - y_0}\right) = -t / \tau$ against $t$ yields a straight line of slope $-1/\tau$, diagnosing single-pole behavior directly.

### Steady-State Sinusoidal Magnitude and Phase Lag

Applying complex harmonic excitation $u(t) = \operatorname{Re}\{U_0 e^{j\omega t}\}$ and solving for steady-state output $y_{\text{ss}}(t) = \operatorname{Re}\{Y_0 e^{j\omega t}\}$ replaces $d/dt$ with $j\omega$:

$$(1 + j\omega\tau)\,Y_0 = K\,U_0 \implies H(j\omega) = \frac{K}{1 + j\omega\tau} = \frac{K(1 - j\omega\tau)}{1 + (\omega\tau)^2}.$$

Taking modulus and argument yields exact amplitude attenuation and phase lag:

$$|H(j\omega)| = \frac{K}{\sqrt{1 + (\omega\tau)^2}}, \qquad \phi(\omega) = -\arctan(\omega\tau).$$

At the $-3\text{ dB}$ corner $f_{-3\text{dB}} = \frac{1}{2\pi\tau}$ ($\omega\tau = 1$), $|H|/K = 1/\sqrt{2} \approx 0.7071$ and $\phi = -45^\circ$; for $\omega\tau \gg 1$, amplitude rolls off at $-20\text{ dB/decade}$ with $\phi \to -90^\circ$. Crucially, maintaining dynamic amplitude error within tolerance $\delta_A$ ($|H|/K \ge 1 - \delta_A$) restricts frequency to:

$$\omega\tau \le \sqrt{(1 - \delta_A)^{-2} - 1} \approx \sqrt{2\delta_A}\quad (\delta_A \ll 1).$$

Thus a $2\%$ accuracy limit ($\delta_A = 0.02$) requires $f \le 0.203\,f_{-3\text{dB}}$—nearly five times narrower than the $-3\text{ dB}$ corner—and $1\%$ accuracy requires $f \le 0.1425\,f_{-3\text{dB}}$.

### Exact Dynamic Ramp Tracking Error

Now apply a constant-rate ramp $u(t) = \dot{u}_0\,t$ ($t \ge 0$) starting from $y(0) = 0$. Substituting trial particular solution $y_p(t) = A t + B$ into $\tau \dot{y}_p + y_p = K \dot{u}_0 t$ yields $A = K \dot{u}_0$ and $B = -K \dot{u}_0 \tau$. Adding the homogeneous decay $C e^{-t/\tau}$ and enforcing $y(0) = 0$ gives $C = +K \dot{u}_0 \tau$, so:

$$y(t) = K \dot{u}_0\!\left[t - \tau\!\left(1 - e^{-t/\tau}\right)\right].$$

Converting indication back to measurand units ($y(t)/K$), the instantaneous ramp tracking error $e(t) \equiv u(t) - y(t)/K$ grows monotonically toward a constant steady-state lag:

$$e(t) = \dot{u}_0 \tau\!\left(1 - e^{-t/\tau}\right), \qquad e_{\text{ss}} = \lim_{t \to \infty} e(t) = \dot{u}_0\,\tau.$$

For $t \gg \tau$, $y(t)/K = \dot{u}_0(t - \tau) = u(t - \tau)$: the probe trails the true ramp by pure time lag $\tau$ and measurand offset $\dot{u}_0\tau$. Because $e_{\text{ss}}$ flips sign between heating and cooling ramps, static offset trimming cannot remove it.

## Quantitative Scaling & Regime Comparison

| Dynamic Excitation / Metric | Governing Expression | Normalized Parameter | Error or Lag Behavior | Engineering Design Implication |
| --- | --- | --- | --- | --- |
| Flat passband ($\le 2\%$ error) | $f \le 0.203\,f_{-3\text{dB}}$ | $\omega\tau \le 0.203$ | $|H|/K \ge 0.98$, $|\phi| \le 11.5^\circ$ | True quantitative band is $\sim 5\times$ below $f_{-3\text{dB}}$ |
| Half-power corner ($-3\text{ dB}$) | $f_{-3\text{dB}} = 1/(2\pi\tau)$ | $\omega\tau = 1$ | $|H|/K = 0.7071$, $\phi = -45^\circ$ | Useful for noise cutoff, not amplitude fidelity |
| High-frequency roll-off | $|H|/K \approx (\omega\tau)^{-1}$ | $\omega\tau \gg 1$ | $-20\text{ dB/decade}$, $\phi \to -90^\circ$ | Sensor acts as a leaky integrator of fast spikes |
| Step settling ($95\%$ / $99\%$) | $t_{95} = 3.00\,\tau$, $t_{99} = 4.61\,\tau$ | $t / \tau$ | Residual error $e^{-t/\tau}$ | Wait $\ge 4\text{–}5\tau$ after immersion before reading |
| Constant-rate ramp ($\dot{u}_0 t$) | $e(t) = \dot{u}_0\tau(1 - e^{-t/\tau})$ | $t / \tau \gg 1$ | Steady lag $e_{\text{ss}} = \dot{u}_0\tau$ | Halving probe radius ($V/A \propto r$) halves lag |
| Low-Biot lumped regime | $\text{Bi} = h L_c / k_s < 0.1$ | $\text{Bi} \ll 1$ | Single-exponential decay ($\tau$ unique) | High-conductivity thin sheaths preserve 1st-order response |

## 3. Worked Example: Synthetic Cylindrical Thermal Probe

Suppose a stainless-sheathed probe has $V = 2.50 \times 10^{-8}\text{ m}^3$, $A = 4.00 \times 10^{-5}\text{ m}^2$, $\rho = 7900\text{ kg/m}^3$, $c_p = 500\text{ J/(kg}\cdot\text{K)}$, $k_s = 16.0\text{ W/(m}\cdot\text{K)}$, and $h = 250\text{ W/(m}^2\cdot\text{K)}$ in flowing water.

1. **Biot-number check:** $L_c = V/A = 6.25 \times 10^{-4}\text{ m}$, so $\text{Bi} = (250 \times 6.25 \times 10^{-4})/16.0 = 0.00977 \ll 0.1$, validating the lumped model.
2. **Time constant:** $\tau = \frac{7900 \times 500 \times 2.50 \times 10^{-8}}{250 \times 4.00 \times 10^{-5}} = 9.875\text{ s}$.
3. **Step settling and rise time:** Stepping from $293.15\text{ K}$ to $353.15\text{ K}$, $98\%$ completion requires $t_{98} = -\tau\ln(0.02) = 38.63\text{ s}$, with 10%–90% rise time $t_r = 9.875\ln(9) = 21.70\text{ s}$.
4. **Bandwidth and sinusoid:** $f_{-3\text{dB}} = 1/(2\pi \times 9.875) = 0.01612\text{ Hz}$ ($2\%$ flat band $0.00327\text{ Hz}$). At $0.010\text{ Hz}$ ($\omega\tau = 0.6205$), $|H|/K = 1/\sqrt{1 + 0.6205^2} = 0.8498$ and $\phi = -31.8^\circ$.
5. **Ramp error:** Under a $\dot{u}_0 = 0.200\text{ K/s}$ ramp, $e_{\text{ss}} = 1.975\text{ K}$, reaching $e(15.0\text{ s}) = 1.975(1 - e^{-15/9.875}) = 1.543\text{ K}$ at $t = 15.0\text{ s}$.

## Model Breakdown & Hardware Confounders

Real thermal and fluid probes depart from the single-pole ODE whenever internal diffusion, flow modulation, or coupled heat paths emerge:

- **High Biot number ($\text{Bi} \ge 0.1$) and multilayer encapsulation:** Thick polymer or ceramic coatings ($k_s \sim 0.2\text{–}1\text{ W/(m}\cdot\text{K)}$) in fast liquids add internal diffusive lag, producing an S-shaped onset (higher-order spatial eigenmodes) poorly fit by one exponential.
- **Velocity-dependent convection $h(v)$:** Boundary-layer $h$ scales roughly as $v^{0.5}$ (laminar) to $v^{0.8}$ (turbulent); pulsating flows modulate $\tau(t)$ dynamically, breaking LTI assumptions.
- **Axial stem conduction and thermal radiation:** Conduction along metal sheaths and leads toward a cooler mounting flange creates immersion-depth static error and distorts $\tau$, while high-temperature gas sensing introduces nonlinear $T^4$ radiative heat transfer.
- **Protective thermowells:** Placing a sensor inside a heavy thermowell cascades two thermal capacitances, yielding an overdamped second-order response with noticeable dead-time lag.

All probe geometries and fluid coefficients are synthetic instructional parameters; clinical thermometry validation and industrial safety certification lie outside course scope.
