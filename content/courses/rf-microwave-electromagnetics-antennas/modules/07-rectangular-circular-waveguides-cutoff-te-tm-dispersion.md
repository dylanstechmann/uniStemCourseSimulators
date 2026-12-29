# Rectangular & Circular Waveguides: Cutoff Frequencies, Group Velocity & TE/TM Mode Dispersion

## Learning aims

Push microwave power above several kilowatts or climb into X-band ($8$–$12\ \mathrm{GHz}$), Ka-band ($26$–$40\ \mathrm{GHz}$), and W-band ($75$–$110\ \mathrm{GHz}$), and coaxial cables plus microstrip PCBs hit two hard physical walls: dielectric breakdown across millimeter center-conductor gaps and severe dielectric plus inner-conductor skin-effect loss. Eliminating the center conductor and dielectric entirely leaves a **hollow air-filled metallic pipe**—a **metallic waveguide** capable of carrying megawatts of radar or plasma-heating RF power with tiny wall attenuation! Yet removing the inner conductor changes the electromagnetic physics fundamentally: a hollow single-conductor pipe **cannot support a pure TEM wave**, every allowed **Transverse Electric ($\mathrm{TE}$)** or **Transverse Magnetic ($\mathrm{TM}$)** mode exhibits a sharp **high-pass cutoff frequency $f_c$**, guided wavelength stretches beyond free space ($\lambda_g > \lambda_0$), phase velocity exceeds $c$ while group velocity slows below $c$ ($v_p v_g = c^2$), and frequencies below cutoff decay exponentially as reactive **evanescent waves**. This module proves the non-existence of hollow-guide TEM modes, derives rectangular $\mathrm{TE}_{mn}/\mathrm{TM}_{mn}$ and circular $\mathrm{TE}_{11}/\mathrm{TM}_{01}$ cutoff relations, establishes the unimodal $1.25$–$1.90\,f_{c,10}$ operating window, and computes dispersive $\lambda_g$, $v_g$, $Z_{\mathrm{TE}}$, and evanescent attenuation $\alpha_{\mathrm{ev}}$.

## Proof of TEM impossibility and waveguide modal structure

Could a hollow conducting pipe of arbitrary cross-section $S$ bounded by a single closed conducting wall $\partial S$ carry a pure TEM wave ($E_z = H_z = 0$)? Look at Faraday's law in the transverse cross-sectional plane when $H_z = 0$: $\nabla_t \times \mathbf{E}_t = -j\omega\mu H_z \hat{\mathbf{z}} = \mathbf{0}$. Because $\mathbf{E}_t$ is curl-free in the 2D cross section, it must be the gradient of a scalar electrostatic potential $\mathbf{E}_t = -\nabla_t \Phi(x, y)$. Simultaneously, Gauss's law inside charge-free air requires $\nabla_t \cdot \mathbf{E}_t = 0$, so $\Phi$ satisfies **Laplace's equation** $\nabla_t^2 \Phi = 0$ inside $S$ subject to **constant equipotential** $\Phi = \Phi_0$ everywhere on the single connected metal boundary $\partial S$. By the uniqueness theorem (maximum principle) for harmonic functions, the ONLY solution is $\Phi(x, y) \equiv \Phi_0$ identically throughout the interior, forcing $\mathbf{E}_t = -\nabla_t \Phi = \mathbf{0}$ everywhere! Thus a TEM wave strictly requires **at least two disconnected conductors** at different potentials (coax, stripline, twin-lead); hollow single-conductor pipes propagate strictly **TE ($E_z = 0, H_z \neq 0$)** or **TM ($H_z = 0, E_z \neq 0$)** waveguide modes!

| Standard waveguide band | Designation | Broad wall $a$ ($\mathrm{mm}$) | Narrow wall $b$ ($\mathrm{mm}$) | Dominant $\mathrm{TE}_{10}$ $f_{c,10}$ | Recommended single-mode band |
|---|---|---:|---:|---:|---|
| S-band (Capstone) | WR-284 | $72.14$ | $34.04$ | $2.078\ \mathrm{GHz}$ | $2.60$–$3.95\ \mathrm{GHz}$ |
| C-band | WR-137 | $34.85$ | $15.80$ | $4.301\ \mathrm{GHz}$ | $5.85$–$8.20\ \mathrm{GHz}$ |
| X-band (Radar/Bench) | WR-90 | $22.86$ | $10.16$ | $6.557\ \mathrm{GHz}$ | $8.20$–$12.4\ \mathrm{GHz}$ |
| Ka-band | WR-28 | $7.112$ | $3.556$ | $21.08\ \mathrm{GHz}$ | $26.5$–$40.0\ \mathrm{GHz}$ |

## Derivation: rectangular and circular cutoffs, modal dispersion, wave impedance, and evanescent decay

### 1. Rectangular waveguide $\mathrm{TE}_{mn}$ and $\mathrm{TM}_{mn}$ cutoffs

For a hollow air-filled rectangular pipe of broad wall $a$ along $x$ and narrow wall $b$ along $y$ ($a > b$) with propagation factor $e^{-\gamma z}$, solving the 2D Helmholtz equation $(\nabla_t^2 + k_c^2)\psi = 0$ subject to tangential $E = 0$ on all four walls ($x = 0, a$ and $y = 0, b$) quantizes the transverse cutoff wavenumber $k_c$:

$$
k_{c,mn} = \sqrt{\left(\frac{m\pi}{a}\right)^2 + \left(\frac{n\pi}{b}\right)^2}, \qquad f_{c,mn} = \frac{c}{2}\sqrt{\left(\frac{m}{a}\right)^2 + \left(\frac{n}{b}\right)^2}.
$$

For **$\mathrm{TM}_{mn}$** modes, $E_z \propto \sin(m\pi x/a)\sin(n\pi y/b)$, so BOTH $m \ge 1$ and $n \ge 1$ are required ($\mathrm{TM}_{11}$ is the lowest TM mode). For **$\mathrm{TE}_{mn}$** modes, $H_z \propto \cos(m\pi x/a)\cos(n\pi y/b)$, allowing either $m$ or $n$ (not both) to be zero! Therefore, for $a > b$, the **dominant mode** with lowest cutoff frequency is always **$\mathrm{TE}_{10}$**:

$$
\lambda_{c,10} = 2\,a, \qquad f_{c,10} = \frac{c}{2\,a}.
$$

Look at why standard waveguides choose aspect ratio **$a \approx 2b$**: the next two higher-order modes are $\mathrm{TE}_{20}$ ($f_{c,20} = c/a = 2 f_{c,10}$) and $\mathrm{TE}_{01}$ ($f_{c,01} = c/(2b)$). Setting $b = a/2$ makes both higher modes turn on together at $2 f_{c,10}$, maximizing the **single-mode bandwidth**! Engineers restrict practical operation to **$1.25\,f_{c,10} \le f \le 1.90\,f_{c,10}$** because below $1.25\,f_{c,10}$ wall losses and dispersion explode near cutoff, while above $2.0\,f_{c,10}$ simultaneous $\mathrm{TE}_{20}/\mathrm{TE}_{01}$ overmoding propagates multiple phase velocities and ruins S-parameter repeatability (exactly why Capstone candidate `P_RF_3` fails with $a = 100\ \mathrm{mm} \implies r_{\mathrm{mode}} = 2.001$!).

### 2. Propagation constant, dispersive velocities ($v_p v_g = c^2$), and modal wave impedance

From the 3D dispersion relation $\gamma^2 = k_c^2 - k_0^2$ where $k_0 = 2\pi f / c = 2\pi / \lambda_0$:
- **Propagating regime ($f > f_c$):** $\gamma = j\beta$ is purely imaginary with

$$
\beta = k_0\,\sqrt{1 - \left(\frac{f_c}{f}\right)^2}, \qquad \lambda_g = \frac{2\pi}{\beta} = \frac{\lambda_0}{\sqrt{1 - (f_c/f)^2}} > \lambda_0.
$$

Differentiating $\omega(\beta) = c\sqrt{\beta^2 + k_c^2}$ reveals phase velocity $v_p = \omega/\beta$ and energy/signal group velocity $v_g = d\omega/d\beta$:

$$
v_p = \frac{c}{\sqrt{1 - (f_c/f)^2}} > c, \qquad v_g = c\,\sqrt{1 - \left(\frac{f_c}{f}\right)^2} < c, \qquad v_p\,v_g = c^2!
$$

Phase crests exceed $c$ (like scissors blades closing), yet actual electromagnetic energy and modulated information travel strictly at $v_g < c$ (approaching $0$ at cutoff $f \to f_c^+$). Taking transverse field ratios gives the **TE and TM modal wave impedances** (with $\eta_0 = \sqrt{\mu_0/\varepsilon_0} = 376.73\ \Omega$):

$$
Z_{\mathrm{TE}} = \frac{\eta_0}{\sqrt{1 - (f_c/f)^2}} > \eta_0, \qquad Z_{\mathrm{TM}} = \eta_0\,\sqrt{1 - \left(\frac{f_c}{f}\right)^2} < \eta_0.
$$

- **Evanescent below-cutoff regime ($f < f_c$):** $\gamma = \alpha_{\mathrm{ev}}$ becomes purely real! Fields decay exponentially along $z$ as $e^{-\alpha_{\mathrm{ev}} z}$ with purely reactive wave impedance—meaning a lossless below-cutoff waveguide **reflects** incident RF power elastically rather than burning it into wall heat (forming precision rotary vane attenuators and honeycomb EMI ventilation waveguides-below-cutoff in Module 12!):

$$
\alpha_{\mathrm{ev}} = \sqrt{k_c^2 - k_0^2} = \frac{2\pi}{\lambda_c}\,\sqrt{1 - \left(\frac{f}{f_c}\right)^2}.
$$

### 3. Circular waveguide Bessel-root cutoffs

In cylindrical coordinates $(r, \phi, z)$ inside a circular pipe of radius $a$, solutions take the form $J_n(k_c r)\cos(n\phi)$. Enforcing $E_z(a) = 0$ (TM) requires Bessel zeros $J_n(p_{nm}) = 0$, while enforcing $E_\phi(a) \propto \partial H_z / \partial r = 0$ (TE) requires derivative zeros $J'_n(p'_{nm}) = 0$. The lowest root overall is **$p'_{11} = 1.8412$** ($\mathrm{TE}_{11}$ dominant mode), followed by $p_{01} = 2.4048$ ($\mathrm{TM}_{01}$):

$$
\lambda_{c,\mathrm{TE}_{11}} = \frac{2\pi\,a}{p'_{11}} = \frac{2\pi\,a}{1.8412} \approx 3.412\,a, \qquad f_{c,\mathrm{TE}_{11}} = \frac{1.8412\,c}{2\pi\,a}.
$$

## Fully worked example

Compute modal dispersion, WR-90 X-band guide wavelength, wave impedance, circular cutoff wavelength, and evanescent below-cutoff attenuation ($c = 2.99792458 \times 10^8\ \mathrm{m/s}$, $\eta_0 = 376.73\ \Omega$).

1. **Modal group velocity $v_g$ at $f_c / f = 0.800$ versus $0.600$:**
   - At $f = 1.25\,f_c$ ($f_c / f = 0.800$): $\sqrt{1 - 0.800^2} = \sqrt{0.360} = 0.600$, so

$$
v_g = 0.600 \times 299{,}792.5\ \mathrm{km/s} = 179{,}875\ \mathrm{km/s} \qquad (v_p = 499{,}654\ \mathrm{km/s}).
$$

   - *(Compare $f_c / f = 0.600$: $\sqrt{1 - 0.360} = 0.800 \implies v_g = 239{,}834\ \mathrm{km/s}$, and $\mathrm{TE}_{10}$ wave impedance is $Z_{\mathrm{TE}} = 376.73 / 0.800 = 470.9\ \Omega$.)*

2. **X-band WR-90 guided wavelength at $f = 10{,}000{,}000\ \mathrm{kHz}$ ($10.0\ \mathrm{GHz}$, $a = 22.86\ \mathrm{mm}$):**
   - Dominant cutoff: $f_{c,10} = c / (2 \times 0.02286) = 6.55714 \times 10^9\ \mathrm{Hz} = 6{,}557{,}140\ \mathrm{kHz}$ ($\lambda_c = 45.72\ \mathrm{mm}$).
   - Free-space wavelength $\lambda_0 = 29.979\ \mathrm{mm}$, dispersion root $\sqrt{1 - (6.55714/10.0)^2} = \sqrt{1 - 0.4300} = 0.7550$:

$$
\lambda_g = \frac{29.979\ \mathrm{mm}}{0.7550} = 39.71\ \mathrm{mm}.
$$

3. **Below-cutoff evanescent attenuation in WR-90 at $f / f_c = 0.600$ ($3.934\ \mathrm{GHz}$):**

$$
\alpha_{\mathrm{ev}} = \frac{2\pi}{0.04572\ \mathrm{m}}\,\sqrt{1 - (0.600)^2} = (137.43)\,(0.800) = 109.9\ \mathrm{m^{-1}} \quad (9.55\ \mathrm{dB/cm}!).
$$

   Just $5\ \mathrm{cm}$ of WR-90 tubing attenuates a $3.93\ \mathrm{GHz}$ leakage wave by $47.7\ \mathrm{dB}$!

4. **Circular waveguide dominant $\mathrm{TE}_{11}$ cutoff wavelength (inner radius $a = 15.0\ \mathrm{mm}$):**

$$
\lambda_{c,11} = \frac{2\pi\,(15.0\ \mathrm{mm})}{1.8412} = 51.19\ \mathrm{mm} \qquad (f_{c,11} = 5.857\ \mathrm{GHz}).
$$

## Regimes, assumptions, and non-regulatory scope boundaries

Real metallic waveguide walls have finite surface resistance $R_s$ (Module 6), producing small wall attenuation $\alpha_w$ that diverges near cutoff as $(1 - (f_c/f)^2)^{-1/2}$—reinforcing the $f \ge 1.25 f_{c,10}$ rule—while circular $\mathrm{TE}_{01}$ exhibits the remarkable property that its wall attenuation *decreases* monotonically as frequency increases (used in high-power gyrotron transmission lines). All waveguide models in this personal hobby and learning open-source STEM module are `synthetic-original` AI-assisted educational exercises (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no FCC/ITU RF authorization, high-power microwave thermal/arc-flash safety clearance, medical-MRI SAR approval, CISPR/MIL-STD regulatory EMC certification, PE design stamp, university academic credit, or HR credentialing**.
