# Module 12: Colloidal Metrology Foundations — Intensity- vs Number-Weighted DLS, Cumulant PDI & Mass-Balance Closure

**Scope notice:** This module develops mathematical signal-weighting, cumulant statistics, and mass-balance reconciliation for synthetic characterization outputs. It supplies no instrument operating instructions, laser alignment procedures, clinical diagnostics, or GMP batch-release criteria.

## Learning objectives

1. Derive the Siegert intensity autocorrelation relation $g_2(\tau) = 1 + \beta |g_1(\tau)|^2$ and second-order cumulant expansion yielding the intensity-weighted $Z$-average hydrodynamic diameter $d_Z$ and polydispersity index $\text{PDI} = \mu_2 / \bar{\Gamma}^2$.
2. Quantify Rayleigh $I \propto d^6$ large-aggregate intensity skew and diagnose why trace aggregates distort both $d_Z$ and $\text{PDI}$ relative to number-weighted size distributions.
3. Reconcile analytical drug encapsulation mass-balance closure across retained, filtrate, and unaccounted fractions while preserving blank or unvalidated zeta-potential cells as `unknown`.

## Optical metrology and hydrodynamic size extraction

Dynamic light scattering (DLS) probes Brownian fluctuations in a dilute nanoparticle suspension illuminated by a coherent monochromatic laser of vacuum wavelength $\lambda_0$ in a solvent of refractive index $n$. Scattered photons collected at angle $\theta$ interfere constructively and destructively as particles diffuse across the scattering wave vector magnitude:

$$q = \frac{4\pi n}{\lambda_0}\sin\!\left(\frac{\theta}{2}\right).$$

Rather than sizing particles directly like electron microscopy, DLS measures how rapidly scattered intensity $I(t)$ decorrelates over lag time $\tau$, extracts an intensity-weighted average translational diffusivity $\bar{D}$, and inverts the Stokes–Einstein relation to report an apparent spherical hydrodynamic diameter:

$$d_H = \frac{k_B T}{3\pi \eta \bar{D}}.$$

Because DLS measures a *hydrodynamic* sphere moving with its bound hydration shell and adsorbed polymer brush or corona, $d_H$ systematically exceeds the dry core diameter imaged by TEM—and becomes acutely sensitive to rare large aggregates.

## First-Principles Derivation

### Siegert autocorrelation relation and second-order cumulant expansion

A DLS correlator records the normalized intensity–intensity time autocorrelation function:

$$g_2(\tau) = \frac{\langle I(t)\,I(t + \tau) \rangle}{\langle I(t) \rangle^2}.$$

Assuming scattered electric field fluctuations $E(t)$ follow Gaussian statistics (valid when many independent diffusing scatterers occupy the illuminated volume), the **Siegert relation** connects measurable intensity correlation $g_2(\tau)$ to the normalized electric-field autocorrelation function $g_1(\tau) = \frac{\langle E^*(t)\,E(t + \tau) \rangle}{\langle |E(t)|^2 \rangle}$:

$$g_2(\tau) = 1 + \beta\,|g_1(\tau)|^2,$$

where $0 < \beta \le 1$ is an instrument coherence factor determined by detector optics.

For an idealized monodisperse population with single diffusivity $D$, Brownian phase decorrelation decays as a pure single exponential:

$$|g_1(\tau)| = \exp(-\Gamma \tau), \qquad \Gamma = q^2 D = \frac{q^2 k_B T}{3\pi\eta d_H}.$$

For any realistic polydisperse suspension containing a continuous or discrete intensity-weighted distribution of decay rates $G(\Gamma)$ normalized so $\int_0^\infty G(\Gamma)\,d\Gamma = 1$, the field correlation function is the Laplace transform of $G(\Gamma)$:

$$|g_1(\tau)| = \int_0^\infty G(\Gamma)\,e^{-\Gamma \tau}\,d\Gamma.$$

Expanding $e^{-\Gamma \tau} = e^{-\bar{\Gamma}\tau}\,e^{-(\Gamma - \bar{\Gamma})\tau}$ in a Taylor series around the intensity-weighted mean decay rate $\bar{\Gamma} \equiv \int_0^\infty \Gamma G(\Gamma)\,d\Gamma$ yields:

$$|g_1(\tau)| = e^{-\bar{\Gamma}\tau} \int_0^\infty G(\Gamma)\left[1 - (\Gamma - \bar{\Gamma})\tau + \frac{1}{2}(\Gamma - \bar{\Gamma})^2 \tau^2 - \frac{1}{6}(\Gamma - \bar{\Gamma})^3 \tau^3 + \cdots\right] d\Gamma.$$

By definition of the mean, the linear centered moment vanishes ($\int (\Gamma - \bar{\Gamma}) G(\Gamma)\,d\Gamma = 0$), while the quadratic moment is the variance $\mu_2 \equiv \int (\Gamma - \bar{\Gamma})^2 G(\Gamma)\,d\Gamma$. Taking the natural logarithm and using $\ln(1 + u) = u - \frac{1}{2}u^2 + \cdots$ yields the **Koppel second-order cumulant expansion** (ISO 22412 standard):

$$\ln |g_1(\tau)| = -\bar{\Gamma}\tau + \frac{\mu_2}{2}\tau^2 - \frac{\mu_3}{6}\tau^3 + \cdots.$$

From the first two fitted cumulants ($\bar{\Gamma}$ and $\mu_2$), DLS instruments compute the two headline batch parameters:
1. **Intensity-weighted $Z$-average hydrodynamic diameter ($d_Z$):** Inverting $\bar{\Gamma} = q^2 \bar{D}$ gives an *intensity-weighted harmonic mean* of individual diameters $d_i$ (since $\Gamma_i \propto d_i^{-1}$):
   $$\bar{D} = \frac{\bar{\Gamma}}{q^2} = \sum_i w_i D_i \implies \frac{1}{d_Z} = \sum_i \frac{w_i}{d_i}, \qquad d_Z = \frac{k_B T q^2}{3\pi\eta \bar{\Gamma}},$$
   where $w_i = I_i / \sum_j I_j$ is the fractional scattered light intensity of species $i$.
2. **Cumulant Polydispersity Index ($\text{PDI}$):** Normalizing decay-rate variance by the squared mean decay rate gives the dimensionless relative variance:
   $$\text{PDI} \equiv \frac{\mu_2}{\bar{\Gamma}^2} = \frac{\langle (\Gamma - \bar{\Gamma})^2 \rangle}{\bar{\Gamma}^2} = \frac{\sigma_D^2}{\bar{D}^2} \approx \left(\frac{\sigma_d}{d_Z}\right)^2$$
   (the final approximation holds for narrow unimodal distributions where $\sigma_d \ll d_Z$).

### Rayleigh $I \propto d^6$ large-aggregate bias

In the Rayleigh scattering regime ($d \ll \lambda_0 / n$, roughly $d \lesssim 80\text{–}100\text{ nm}$ for a $632.8\text{ nm}$ red laser), each spherical particle behaves as an oscillating electric dipole whose polarizability scales with particle volume $V \propto d^3$. Because radiated dipole power scales with polarizability squared, scattered intensity scales with the **sixth power of diameter**:

$$I_i \propto N_i d_i^6 \implies w_i = \frac{N_i d_i^6}{\sum_j N_j d_j^6}.$$

Consequently, a single $300\text{ nm}$ aggregate scatters $(300/60)^6 = 5^6 = 15{,}625$ times more light than a single $60\text{ nm}$ monomer! Even a $0.1\%$ number fraction of aggregates overwhelms the optical signal. Paradoxically, if the aggregate fraction grows to $1\%$ by number, aggregates generate $99.4\%$ of total intensity—causing cumulant $\text{PDI}$ to drop *back down* below $0.10$ while $d_Z$ jumps to $293\text{ nm}$, hiding the $99\%$ monomer population entirely! Converting intensity distributions back to number-weighted curves ($N_i \propto I_i / d_i^6$) magnifies small baseline noise by $d^{-6}$ and requires exact refractive-index and Mie-theory assumptions, so number-weighted DLS plots should never replace raw intensity and cumulant diagnostics.

## Encapsulation mass-balance closure and missing-data discipline

Complete colloidal characterization pairs sizing and electrophoresis with analytical drug conservation across purified retentate ($m_{\text{encap}}$) and filtrate ($m_{\text{free}}$) fractions relative to initial feed ($m_{\text{feed}}$):

$$\text{EE}\ (\%) = \frac{m_{\text{encap}}}{m_{\text{feed}}}\times 100\%, \qquad \frac{\text{D}}{\text{L}} = \frac{m_{\text{encap}}}{m_{\text{lipid}}}, \qquad \text{MBR}\ (\%) = \frac{m_{\text{encap}} + m_{\text{free}}}{m_{\text{feed}}}\times 100\%,$$

with unaccounted loss $m_{\text{loss}} = m_{\text{feed}} - (m_{\text{encap}} + m_{\text{free}})$. Whenever $\text{MBR}$ drops below $90\text{–}95\%$, drug may have adsorbed onto dialysis membranes, precipitated, or degraded; quoting $\text{EE}$ alone conceals analytical bias. Equally critical: when an electrophoresis capillary fails conductivity or phase-analysis quality checks and returns a blank $\zeta$ cell, the record must remain explicitly **`unknown`**—never coerced to `0.0 mV`, which fabricates a neutral surface charge.

## Worked numerical checks

**1. Rayleigh intensity skew:** For $N_1 = 999$ particles of $d_1 = 60\text{ nm}$ and $N_2 = 1$ aggregate of $d_2 = 300\text{ nm}$ ($0.10\%$ by number): $N_1 d_1^6 = 999 \times 4.6656 \times 10^{10} = 4.661 \times 10^{13}\text{ nm}^6$ versus $N_2 d_2^6 = 7.290 \times 10^{14}\text{ nm}^6$. Thus the $0.10\%$ aggregate generates $7.290 / (0.4661 + 7.290) = 94.0\%$ of scattered light, shifting $d_Z = (0.0601/60 + 0.9399/300)^{-1} = 241.9\text{ nm}$ even though $d_{\text{num}} = 60.2\text{ nm}$.

**2. Cumulant $d_Z$ from decay rate:** At $T = 298\text{ K}$ ($k_B T = 4.114 \times 10^{-21}\text{ J}$), $\eta = 0.890 \times 10^{-3}\text{ Pa}\cdot\text{s}$, $n = 1.333$, $\lambda_0 = 632.8\text{ nm}$, and $\theta = 90^\circ$: $q = \frac{4\pi (1.333)}{632.8 \times 10^{-9}}\sin 45^\circ = 1.872 \times 10^7\text{ m}^{-1}$ ($q^2 = 3.504 \times 10^{14}\text{ m}^{-2}$). A fitted $\bar{\Gamma} = 1850\text{ s}^{-1}$ yields $\bar{D} = 5.280 \times 10^{-12}\text{ m}^2/\text{s}$ and $d_Z = 92.9\text{ nm}$.

## Quantitative Scaling & Design Trade-Off Table

Exact cumulant distortion in a synthetic bimodal mixture of $60\text{ nm}$ primary carriers contaminated by $300\text{ nm}$ aggregates under Rayleigh weighting ($I \propto d^6$).

| Aggregate Number Fraction $f_{\text{agg}}$ (%) | Aggregate Intensity Share $w_2$ (%) | Number Mean $d_{\text{num}}$ (nm) | Cumulant $Z$-Average $d_Z$ (nm) | Cumulant $\text{PDI} = \mu_2 / \bar{\Gamma}^2$ | Metrology Interpretation & Pitfall |
| ---: | ---: | ---: | ---: | ---: | --- |
| 0.000 | 0.00 | 60.00 | 60.00 | 0.000 | Ideal monodisperse baseline; $d_Z = d_{\text{num}}$ |
| 0.001 | 13.51 | 60.00 | 67.27 | 0.094 | Subtle $12\%$ $d_Z$ upward drift despite $\text{PDI} < 0.10$ |
| 0.010 | 60.98 | 60.02 | 117.15 | 0.581 | Clear bimodal warning ($\text{PDI} > 0.30$); single $d_Z$ invalid |
| 0.100 | 93.99 | 60.24 | 241.86 | 0.587 | Trace $0.1\%$ aggregate dominates intensity; massive size skew |
| 1.000 | 99.37 | 62.40 | 292.63 | 0.095 | False unimodality trap: $\text{PDI}$ drops below $0.10$ while $99\%$ monomers vanish |

## Common mistakes

- Treating intensity-weighted $d_Z$ as the number-average diameter in bimodal suspensions, or trusting noise-amplified number-weighted DLS inversions without orthogonal sizing.
- Assuming $\text{PDI} < 0.10$ proves absence of bimodal contamination when $>1\%$ large aggregates can swamp smaller scatterers completely.
- Reporting $\text{EE}$ without $\text{MBR}$, or coercing blank/unvalidated $\zeta$ fields to `0.0 mV` instead of preserving `unknown`.

## Comparator link

Compare nanoscale characterization concepts with [MIT OCW 2.674 — Micro/Nano Engineering Laboratory](https://ocw.mit.edu/courses/2-674-micro-nano-engineering-laboratory-spring-2016/).
