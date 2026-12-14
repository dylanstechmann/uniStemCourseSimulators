# First-Order Dynamic Sensor Response: Thermal and Fluid Probes

**Course:** Instrumentation and Sensors (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory clearance, or commercial claims.

## 1. Lumped-Parameter First-Order Governing Equation

Real physical sensors rarely track rapid changes instantaneously because energy or mass storage opposes sudden state transitions. A small thermometer bulb, bead thermistor, or RC low-pass transducer stage stores thermal energy $C_{\text{th}} = \rho c_p V$ and exchanges heat through a convective surface resistance $R_{\text{th}} = 1 / (h A)$, where $\rho$ is density, $c_p$ is specific heat, $V$ is volume, $A$ is exposed area, and $h$ is convective heat-transfer coefficient. When internal conduction resistance is negligible relative to surface convection (Biot number $\text{Bi} = h L_c / k < 0.1$), energy conservation yields the linear first-order differential equation:

$$\tau\,\frac{dy(t)}{dt} + y(t) = K\,u(t), \qquad \tau = R_{\text{th}} C_{\text{th}} = \frac{\rho c_p V}{h A},$$

where $u(t)$ is the true measurand, $y(t)$ is the sensor indication, $K$ is static sensitivity, and $\tau$ is the sensor time constant in seconds. Doubling the convective coefficient $h$ (for example by moving from stagnant air to stirred liquid) halves $\tau$ and doubles dynamic speed without altering the probe's static calibration sensitivity $K$.

## 2. Step Settling, Ramp Lag, and Sinusoidal Frequency Bandwidth

For a step input changing instantaneously from $y(0) = y_0$ to final steady value $y_\infty = K u_\infty$, integrating the first-order ODE gives an exponential approach:

$$y(t) = y_\infty + (y_0 - y_\infty)\,e^{-t/\tau}.$$

After one time constant ($t = \tau$), the sensor completes $1 - e^{-1} = 63.21\%$ of the step; after $3\tau$, $95.02\%$; and after $5\tau$, $99.33\%$. The 10%-to-90% rise time is $t_r = \tau\ln(0.90/0.10) = \tau\ln(9) \approx 2.197\,\tau$. Conversely, if the measurand ramps linearly at constant rate $u(t) = \dot{u}\,t$ (with $K=1$), the sensor trails behind the true input by a steady-state dynamic ramp error $e_{\text{ss}} = \dot{u}\,\tau$, corresponding to a constant pure time delay of $\tau$.

Taking the Fourier transform yields the complex frequency response $H(j\omega) = \frac{K}{1 + j\omega\tau}$, with normalized magnitude and phase lag:

$$\frac{|H(j\omega)|}{K} = \frac{1}{\sqrt{1 + (\omega\tau)^2}}, \qquad \phi(\omega) = -\arctan(\omega\tau).$$

At the $-3\text{ dB}$ corner frequency $f_{-3\text{dB}} = \frac{1}{2\pi\tau}$, output amplitude drops to $1/\sqrt{2} \approx 70.71\%$ of DC sensitivity and phase lags by $-45^\circ$. To maintain dynamic amplitude error within $2\%$ ($|H|/K \ge 0.98$), signal frequencies must stay below $f \le f_{-3\text{dB}} \sqrt{0.98^{-2} - 1} \approx 0.203\,f_{-3\text{dB}}$—illustrating that usable flat measurement bandwidth is roughly five times narrower than the $-3\text{ dB}$ corner.

## 3. Worked Example: Synthetic Cylindrical Thermal Probe

Suppose a cylindrical stainless-sheathed probe has volume $V = 2.50 \times 10^{-8}\text{ m}^3$, surface area $A = 4.00 \times 10^{-5}\text{ m}^2$, density $\rho = 7900\text{ kg/m}^3$, specific heat $c_p = 500\text{ J/(kg}\cdot\text{K)}$, and convective coefficient $h = 250\text{ W/(m}^2\cdot\text{K)}$ in flowing water. Its lumped time constant is:

$$\tau = \frac{7900 \times 500 \times 2.50 \times 10^{-8}}{250 \times 4.00 \times 10^{-5}} = \frac{0.09875}{0.0100} = 9.875\text{ s}.$$

If the probe begins at $293.15\text{ K}$ and experiences a step to $353.15\text{ K}$, reaching $98\%$ of the step requires $t = -\tau\ln(0.02) = 9.875 \times 3.9120 = 38.63\text{ s}$. Its $-3\text{ dB}$ bandwidth is $f_{-3\text{dB}} = 1/(2\pi \times 9.875) = 0.01612\text{ Hz}$, and at a sinusoidal excitation of $0.010\text{ Hz}$ ($\omega\tau = 0.6205$), normalized amplitude drops to $1/\sqrt{1 + 0.6205^2} = 0.8498$.

## 4. Model Assumptions and Scope Boundaries

The lumped-capacitance model assumes uniform internal probe temperature ($\text{Bi} < 0.1$), constant fluid film coefficient $h$, and negligible radiative heat exchange or lead-wire axial conduction. All probe dimensions and fluid coefficients are synthetic instructional parameters; clinical thermometry validation and regulatory certification are outside course scope.
