# Electrokinetics: Electro-Osmotic Flow (EOF) & Dielectrophoresis (DEP)

## Learning aims

Pressure-driven pumping suffers from two stubborn drawbacks at sub-$50\ \mu\mathrm{m}$ scales: hydraulic resistance explodes as $h^{-3}$, and parabolic velocity profiles smear analyte bands via Taylor-Aris dispersion. Applying electric fields across microfluidic channels offers two non-mechanical alternatives: **electro-osmotic flow (EOF)** pumps bulk electrolyte with a flat, plug-like velocity profile independent of channel height, while **dielectrophoresis (DEP)** exerts label-free polarizability forces on neutral or charged cells and microparticles inside non-uniform AC electric fields. This module derives the Debye screening length, Helmholtz-Smoluchowski EOF mobility, Joule heating constraints, and the real Clausius-Mossotti DEP force and crossover frequency.

## Electric double layer and Helmholtz-Smoluchowski electro-osmosis

When an aqueous electrolyte contacts a negatively charged glass or plasma-oxidized PDMS wall (deprotonated silanol groups $\mathrm{SiO}^-$), mobile cations accumulate near the wall to shield the surface charge, creating an **electric double layer (EDL)** of characteristic thickness equal to the **Debye length** $\lambda_D$:

$$
\lambda_D = \sqrt{\frac{\varepsilon k_B T}{2 N_A e^2 I}},
$$

where $\varepsilon = \varepsilon_r \varepsilon_0$ is fluid permittivity, $k_B T$ is thermal energy, $N_A$ is Avogadro's number, $e$ is elementary charge, and $I = \frac{1}{2}\sum_i c_i z_i^2$ is ionic strength ($\mathrm{mol/m^3}$). For monovalent aqueous buffer at $25\ ^\circ\mathrm{C}$ ($\varepsilon_r \approx 78.5$), $\lambda_D \approx 9.6\ \mathrm{nm}$ at $1\ \mathrm{mM}$ and drops to $\approx 0.96\ \mathrm{nm}$ at $100\ \mathrm{mM}$—orders of magnitude thinner than a $50\ \mu\mathrm{m}$ microchannel!

Applying a tangential electric field $E_x$ pulls the excess positive counter-ions in the diffuse mobile layer toward the cathode. Viscous shear transfers that momentum across the nanometer-thin EDL to drag the entire electrically neutral bulk fluid along at a uniform plug velocity!

## Derivation: Helmholtz-Smoluchowski velocity, Joule heating, and DEP force

### 1. Electro-osmotic velocity profile (thin-EDL limit $\lambda_D \ll h$)

Inside the diffuse layer near a planar wall ($y = 0$), steady axial momentum balances viscous shear against the electrostatic body force $\rho_e E_x$:

$$
\mu \frac{d^2 u_x}{dy^2} + \rho_e E_x = 0.
$$

Substitute Poisson's electrostatic equation $\rho_e = -\varepsilon \frac{d^2 \psi}{dy^2}$, where $\psi(y)$ is the electrical potential decaying from the **zeta potential** $\zeta$ at the shear plane ($y = 0$) to $0$ in the bulk ($y \to \infty$):

$$
\mu \frac{d^2 u_x}{dy^2} = \varepsilon E_x \frac{d^2 \psi}{dy^2}.
$$

Integrating twice with zero bulk shear ($du_x/dy \to 0$, $d\psi/dy \to 0$ as $y \to \infty$) and no-slip at the shear plane ($u_x(0) = 0$, $\psi(0) = \zeta$) yields

$$
u_x(y) = -\frac{\varepsilon \zeta}{\mu} E_x \left(1 - \frac{\psi(y)}{\zeta}\right).
$$

Outside the nanometer-thin EDL ($\psi(y) \to 0$), velocity reaches the constant **Helmholtz-Smoluchowski electro-osmotic velocity**:

$$
u_{\mathrm{EOF}} = -\frac{\varepsilon \zeta}{\mu} E_x = \mu_{\mathrm{EOF}} E_x, \qquad \mu_{\mathrm{EOF}} = -\frac{\varepsilon \zeta}{\mu}.
$$

Because negatively charged glass has $\zeta < 0$ (typically $-30$ to $-70\ \mathrm{mV}$), $\mu_{\mathrm{EOF}} > 0$ and fluid moves in the direction of $E_x$ (anode to cathode) with a flat plug profile—eliminating shear-driven Taylor-Aris dispersion! A charged analyte with electrophoretic mobility $\mu_{\mathrm{EP}}$ migrates at apparent velocity $u_{\mathrm{app}} = (\mu_{\mathrm{EOF}} + \mu_{\mathrm{EP}}) E_x$, enabling high-resolution capillary electrophoresis on a chip.

However, electric current dissipates volumetric **Joule heat** at power density

$$
q''' = \sigma E_x^2,
$$

where $\sigma$ is buffer electrical conductivity ($\mathrm{S/m}$). Doubling $E_x$ quadruples heat generation! High surface-to-volume ratios ($S/V \propto h^{-1}$) in microchannels allow steady heat removal up to moderate fields, while high-conductivity physiological buffers ($\sigma \approx 1.5\ \mathrm{S/m}$) overheat rapidly at large $E_x$, causing viscosity gradients, bubbles, and cell damage.

### 2. Dielectrophoresis (DEP) and Clausius-Mossotti crossover

Unlike electrophoresis (which requires a net particle charge and uniform DC field), **dielectrophoresis** acts on an induced dipole in a *spatially non-uniform* AC electric field. For a homogeneous spherical particle of radius $r_p$ suspended in medium permittivity $\varepsilon_m$, the time-averaged DEP force is

$$
\mathbf{F}_{\mathrm{DEP}} = 2\pi \varepsilon_m r_p^3 \operatorname{Re}\!\left[f_{\mathrm{CM}}(\omega)\right] \nabla \left|\mathbf{E}_{\mathrm{rms}}\right|^2,
$$

where the complex **Clausius-Mossotti factor** is

$$
f_{\mathrm{CM}}(\omega) = \frac{\tilde{\varepsilon}_p - \tilde{\varepsilon}_m}{\tilde{\varepsilon}_p + 2\tilde{\varepsilon}_m}, \qquad \tilde{\varepsilon} = \varepsilon - j\frac{\sigma}{\omega}.
$$

Its real part is strictly bounded between $-0.5$ and $+1.0$ and exhibits two clean asymptotic limits:
- **Low-frequency (conductivity-dominated, $\omega \to 0$):**
  $$
  \operatorname{Re}[f_{\mathrm{CM}}] \to \frac{\sigma_p - \sigma_m}{\sigma_p + 2\sigma_m}.
  $$
- **High-frequency (permittivity-dominated, $\omega \to \infty$):**
  $$
  \operatorname{Re}[f_{\mathrm{CM}}] \to \frac{\varepsilon_p - \varepsilon_m}{\varepsilon_p + 2\varepsilon_m}.
  $$

When $\operatorname{Re}[f_{\mathrm{CM}}] > 0$, **positive DEP (pDEP)** pulls particles *up* the field-squared gradient toward high-field electrode edges; when $\operatorname{Re}[f_{\mathrm{CM}}] < 0$, **negative DEP (nDEP)** repels particles *down* the gradient into low-field traps. Setting $\operatorname{Re}[f_{\mathrm{CM}}(\omega_{\mathrm{co}})] = 0$ yields the **crossover frequency** (for a homogeneous sphere with opposite low- and high-frequency polarizability signs):

$$
\omega_{\mathrm{co}} = \sqrt{-\frac{(\sigma_p - \sigma_m)(\sigma_p + 2\sigma_m)}{(\varepsilon_p - \varepsilon_m)(\varepsilon_p + 2\varepsilon_m)}}, \qquad f_{\mathrm{co}} = \frac{\omega_{\mathrm{co}}}{2\pi}.
$$

For biological cells modeled as conductive cytoplasm inside a thin insulating lipid membrane, $\operatorname{Re}[f_{\mathrm{CM}}]$ is negative at low frequencies (membrane shields the interior) and switches to positive above a first crossover frequency $f_{\mathrm{co},1} \sim \frac{\sigma_m}{\sqrt{2}\pi r_p C_{\mathrm{mem}}}$ (tens to hundreds of $\mathrm{kHz}$ in low-conductivity sucrose-adjusted buffer), allowing label-free dielectric sorting of distinct cell types.

## Fully worked example

1. **Electro-osmotic velocity and Joule heating:** A glass microchannel ($L = 20\ \mathrm{mm}$, $w = 100\ \mu\mathrm{m}$, $h = 50\ \mu\mathrm{m}$) filled with dilute buffer ($\varepsilon_r = 78.5$, $\varepsilon_0 = 8.854 \times 10^{-12}\ \mathrm{F/m}$, so $\varepsilon = 6.950 \times 10^{-10}\ \mathrm{F/m}$; $\mu = 1.00 \times 10^{-3}\ \mathrm{Pa\cdot s}$; $\zeta = -50\ \mathrm{mV} = -0.050\ \mathrm{V}$; $\sigma = 0.050\ \mathrm{S/m}$) has $400\ \mathrm{V}$ applied across its length.
   - Electric field: $E_x = 400 / 0.020 = 20{,}000\ \mathrm{V/m} = 200\ \mathrm{V/cm}$.
   - Electro-osmotic mobility:
     $$
     \mu_{\mathrm{EOF}} = -\frac{\varepsilon \zeta}{\mu} = -\frac{(6.950 \times 10^{-10})(-0.050)}{1.00 \times 10^{-3}} = 3.475 \times 10^{-8}\ \mathrm{m^2/(V\cdot s)}.
     $$
   - Plug velocity: $u_{\mathrm{EOF}} = \mu_{\mathrm{EOF}} E_x = (3.475 \times 10^{-8})(20{,}000) = 6.950 \times 10^{-4}\ \mathrm{m/s} = 0.695\ \mathrm{mm/s}$.
   - Volumetric Joule heat: $q''' = \sigma E_x^2 = 0.050 \times (20{,}000)^2 = 2.00 \times 10^{7}\ \mathrm{W/m^3}$. Over the tiny channel volume $V = whL = 1.0 \times 10^{-10}\ \mathrm{m^3}$, total dissipated power is only $P_{\mathrm{Joule}} = q''' V = 2.00 \times 10^{-3}\ \mathrm{W} = 2.00\ \mathrm{mW}$—easily conducted away by the glass substrate!

2. **Dielectrophoretic force and Stokes balance:** A $5.0\ \mu\mathrm{m}$ radius synthetic dielectric microsphere ($\operatorname{Re}[f_{\mathrm{CM}}] = -0.40$, nDEP) in water ($\varepsilon_m = 6.950 \times 10^{-10}\ \mathrm{F/m}$) encounters a field-squared gradient $\nabla|\mathbf{E}_{\mathrm{rms}}|^2 = 1.0 \times 10^{14}\ \mathrm{V^2/m^3}$:
   $$
   F_{\mathrm{DEP}} = 2\pi (6.950 \times 10^{-10})(5.0 \times 10^{-6})^3(-0.40)(1.0 \times 10^{14}) = -2.183 \times 10^{-11}\ \mathrm{N} \quad (-21.8\ \mathrm{pN}).
   $$
   Balancing against Stokes drag $6\pi\mu r_p v_{\mathrm{DEP}}$ gives a lateral repulsion speed $v_{\mathrm{DEP}} = 2.183 \times 10^{-11} / [6\pi(1.0 \times 10^{-3})(5.0 \times 10^{-6})] = 231.7\ \mu\mathrm{m/s}$.

## Regimes and model breakdown

Helmholtz-Smoluchowski EOF fails when: (i) nanochannel height approaches $\lambda_D$ (overlapping double layers distort the plug profile); (ii) any hydrostatic pressure mismatch between reservoirs superimposes parabolic Poiseuille backflow onto the plug flow; (iii) non-uniform surface charge or protein fouling alters $\zeta(x)$ along the wall, inducing internal pressure gradients and recirculating dispersion; or (iv) high buffer conductivity causes severe Joule heating and electrochemical electrolysis bubbles at immersed electrodes. Similarly, the dipole DEP formula breaks down when particle radius approaches the electrode spacing (multipole terms matter), when electrothermal fluid vortices stir the suspension at high $\sigma$, or when cell membrane dielectric dispersion requires a multi-shell rather than homogeneous-sphere model. All examples are original synthetic teaching calculations and not clinical cell-sorting or therapeutic instrument specifications.
