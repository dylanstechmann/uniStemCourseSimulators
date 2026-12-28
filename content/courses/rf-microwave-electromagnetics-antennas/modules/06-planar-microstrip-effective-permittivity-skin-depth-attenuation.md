# Planar Transmission Lines: Microstrip Effective Permittivity, Skin Depth & Dielectric Attenuation

## Learning aims

Modern RF front-ends, radar modules, NMR preamplifiers, and software-defined radio (SDR) boards cannot be wired out of bulky coaxial plumbing—instead, copper traces etched onto printed circuit boards (PCBs) act directly as planar transmission lines, quarter-wave transformers, directional couplers, and resonant stubs. Among planar topologies, **microstrip** (a single copper strip of width $W$ over a dielectric substrate of thickness $h$ and relative permittivity $\varepsilon_r$ backed by a solid ground plane) dominates because surface-mount components drop straight onto the top surface without buried vias. Yet microstrip breaks pure TEM symmetry: electric field lines travel partly inside the substrate ($\varepsilon_r$) and partly in air above the trace ($\varepsilon_r = 1$), producing a **quasi-TEM** wave with intermediate **effective permittivity** $\varepsilon_{\mathrm{eff}} \in (1, \varepsilon_r)$. Simultaneously, high-frequency currents crowd into a razor-thin **electromagnetic skin depth** $\delta_s \propto f^{-1/2}$ at the copper surface, while polar dielectric substrates dissipate energy linearly with frequency ($\alpha_d \propto f\tan\delta$). This module derives microstrip $\varepsilon_{\mathrm{eff}}$ and guided wavelength $\lambda_g$, contrasts microstrip against pure-TEM **stripline**, derives **skin depth** ($\delta_s$) and **surface sheet resistance** ($R_s$) from Maxwell's diffusion equation, and quantifies the multi-GHz crossover where FR-4 dielectric loss overtakes copper conductor loss.

## Quasi-TEM microstrip versus pure-TEM stripline

Compare two foundational PCB transmission-line cross sections:
- **Homogeneous Stripline:** A copper trace buried symmetrically between two parallel ground planes inside a uniform dielectric of permittivity $\varepsilon_r$. Because the surrounding dielectric is completely uniform, Maxwell's equations admit an exact **pure TEM** mode propagating at $v_p = c / \sqrt{\varepsilon_r}$ ($\varepsilon_{\mathrm{eff}} = \varepsilon_r$ identically) with zero air radiation and excellent EMI shielding.
- **Open Microstrip:** A copper strip of width $W$ atop a substrate of height $h$ and permittivity $\varepsilon_r$, exposed to air ($\varepsilon_r = 1$) above. Because a wave in the substrate wants to travel at $c / \sqrt{\varepsilon_r}$ while a wave in air wants to travel at $c$, tangential field continuity at the air–dielectric interface ($y = h$) strictly forbids a pure TEM wave—small longitudinal $E_z$ and $H_z$ components must exist! Fortunately, whenever substrate thickness $h \ll \lambda_g$, those longitudinal fields remain tiny, so microstrip propagates a **quasi-TEM** mode described accurately by static per-unit-length capacitance $C'$ with and without the dielectric: $\varepsilon_{\mathrm{eff}} = C'(\varepsilon_r) / C'(\text{air})$.

Widening a microstrip trace (increasing $W/h$) raises parallel-plate capacitance per unit length—which **lowers characteristic impedance $Z_0$**—and concentrates a higher fraction of electric flux beneath the strip inside the substrate, **pushing $\varepsilon_{\mathrm{eff}}$ closer to $\varepsilon_r$**. Narrowing $W/h$ raises $Z_0$ and lets more fringing field spill into air, pulling $\varepsilon_{\mathrm{eff}}$ closer to $(\varepsilon_r + 1)/2$.

| PCB substrate family | Typical $\varepsilon_r$ | Typical $\tan\delta$ ($1$–$10\ \mathrm{GHz}$) | $50\ \Omega$ microstrip $W/h$ | Engineering role |
|---|---:|---:|---:|---|
| Standard FR-4 epoxy-glass | $4.40$ | $0.020$ | $\approx 1.85$–$2.0$ | Low-cost boards below $\sim 1$–$2\ \mathrm{GHz}$; high loss at $3$–$10\ \mathrm{GHz}$ |
| Hydrocarbon ceramic (RO4350B-class) | $3.48$ | $0.0037$ | $\approx 2.2$ | Mid-cost S/C/X-band RF front-ends and microstrip antennas |
| Woven PTFE (RT/duroid-class) | $2.20$ | $0.0009$ | $\approx 3.1$ | Ultra-low-loss microwave filters, phased arrays, millimeter-wave feeds |

## Derivation: microstrip $\varepsilon_{\mathrm{eff}}$, electromagnetic skin depth, surface resistance, and loss crossover

### 1. Hammerstad–Pozar microstrip effective permittivity and guided wavelength

Fitting full-wave quasi-static conformal-mapping solutions for zero-thickness strips yields the standard **Hammerstad–Pozar effective permittivity formula**:

$$
\varepsilon_{\mathrm{eff}} = \frac{\varepsilon_r + 1}{2} + \frac{\varepsilon_r - 1}{2}\left(1 + 12\,\frac{h}{W}\right)^{-1/2}.
$$

Notice its exact physical limits: as $W/h \to \infty$ (infinitely wide parallel plate with zero air fringing), $(1 + 12 h/W)^{-1/2} \to 1$ so $\varepsilon_{\mathrm{eff}} \to \varepsilon_r$; as $W/h \to 0$ (thin wire on a dielectric half-space), half the field sits in air and half in dielectric so $\varepsilon_{\mathrm{eff}} \to (\varepsilon_r + 1)/2$. Once $\varepsilon_{\mathrm{eff}}$ is known, guided phase velocity and guided wavelength follow immediately:

$$
v_p = \frac{c}{\sqrt{\varepsilon_{\mathrm{eff}}}}, \qquad \lambda_g = \frac{c}{f\,\sqrt{\varepsilon_{\mathrm{eff}}}}.
$$

### 2. Electromagnetic skin depth ($\delta_s$) and surface sheet resistance ($R_s$)

Inside a good conductor of conductivity $\sigma$ and permeability $\mu = \mu_0 \mu_r$ ($\sigma \gg \omega\varepsilon$), Ampère's law $\nabla \times \mathbf{H} = \sigma \mathbf{E}$ and Faraday's law $\nabla \times \mathbf{E} = -j\omega\mu \mathbf{H}$ combine into the magnetic/electric **eddy-current diffusion equation** $\nabla^2 \mathbf{E} = j\omega\mu\sigma\,\mathbf{E}$. For a wave penetrating normally along $+y$ into a metallic conductor surface, the complex propagation constant is $\gamma_c = \sqrt{j\omega\mu\sigma} = (1 + j)\sqrt{\pi f \mu \sigma}$, so current density decays exponentially with depth $y$:

$$
J_z(y) = J_0\,e^{-y/\delta_s}\,e^{-j y/\delta_s}, \qquad \delta_s = \frac{1}{\sqrt{\pi\,f\,\mu\,\sigma}}.
$$

The **skin depth $\delta_s$** is the depth at which RF current falls to $1/e \approx 36.8\%$ of its surface value! Notice two crucial scaling laws:
- $\delta_s \propto f^{-1/2}$: quadrupling frequency halves skin depth!
- $\delta_s \propto \mu_r^{-1/2} \sigma^{-1/2}$: ferromagnetic surface platings like **electroless nickel** ($\mu_r \gg 1$, low $\sigma$) under ENIG PCB finishes shrink $\delta_s$ drastically and force microwave currents to flow inside a thin high-resistance nickel layer, significantly worsening GHz insertion loss compared to immersion silver or bare copper!

Integrating total surface current $I_s = \int_0^\infty J_0 e^{-(1+j)y/\delta_s} dy = J_0 \delta_s / (1 + j)$ yields the complex surface impedance $Z_s = E_z(0) / I_s = (1 + j) R_s$, defining **surface sheet resistance $R_s$** (in $\Omega$ per square):

$$
R_s = \frac{1}{\sigma\,\delta_s} = \sqrt{\frac{\pi\,f\,\mu}{\sigma}} \propto \sqrt{f}.
$$

Because $1\ \mathrm{oz}$ PCB copper foil ($35\ \mu\mathrm{m}$ thick) already exceeds **16 skin depths** at $1.00\ \mathrm{GHz}$ ($\delta_s = 2.09\ \mu\mathrm{m}$), doubling copper thickness from $35\ \mu\mathrm{m}$ to $70\ \mu\mathrm{m}$ produces almost zero reduction in $1\ \mathrm{GHz}$ conductor loss—whereas copper surface roughness on the scale of $\delta_s$ *does* lengthen current paths and increase effective $R_s$!

### 3. Conductor attenuation ($\alpha_c$) versus dielectric attenuation ($\alpha_d$)

For a microstrip of width $W$ and characteristic impedance $Z_0$, uniform-strip current perturbation yields the leading conductor attenuation estimate $\alpha_c$, while integrating substrate dielectric dissipation $\tan\delta$ weighted by the filling factor $q = (\varepsilon_{\mathrm{eff}} - 1)/(\varepsilon_r - 1)$ yields dielectric attenuation $\alpha_d$:

$$
\alpha_c \approx \frac{R_s}{Z_0\,W} \propto \sqrt{f}, \qquad \alpha_d = \frac{\pi\,f\,\varepsilon_r\,(\varepsilon_{\mathrm{eff}} - 1)\,\tan\delta}{c\,\sqrt{\varepsilon_{\mathrm{eff}}}\,(\varepsilon_r - 1)} \propto f\,\tan\delta.
$$

Pause to compare those two frequency exponents! Because **$\alpha_d$ rises linearly with $f$** while **$\alpha_c$ rises only as $\sqrt{f}$**, dielectric dissipation inevitably overtakes copper loss at multi-GHz frequencies on lossy FR-4 ($\tan\delta \approx 0.020$). Switching from FR-4 to low-loss PTFE ($\tan\delta \approx 0.0009$) slashes $\alpha_d$ by more than $20\times$!

## Fully worked example

Evaluate copper skin depth, FR-4 microstrip $\varepsilon_{\mathrm{eff}}$ and $\lambda_g$, dielectric loss, and conductor loss using annealed copper $\sigma_{\mathrm{Cu}} = 5.80 \times 10^7\ \mathrm{S/m}$, $\mu_0 = 4\pi \times 10^{-7}\ \Omega\cdot\mathrm{s/m}$, and $c = 2.99792458 \times 10^8\ \mathrm{m/s}$.

1. **Copper skin depth $\delta_s$ across frequency ($1.00\ \mathrm{GHz}$, $100\ \mathrm{MHz}$, and $1/4/16\ \mathrm{MHz}$):**
   - At $f = 1{,}000{,}000\ \mathrm{kHz}$ ($1.00\ \mathrm{GHz}$):

$$
\delta_s = \frac{1}{\sqrt{\pi\,(1.00 \times 10^9)\,(4\pi \times 10^{-7})\,(5.80 \times 10^7)}} = 2.090 \times 10^{-6}\ \mathrm{m} = 2.090\ \mu\mathrm{m}.
$$

   - Lowering frequency $10\times$ to $100{,}000\ \mathrm{kHz}$ ($100\ \mathrm{MHz}$) multiplies $\delta_s$ by $\sqrt{10} = 3.162$, giving $\delta_s = 6.609\ \mu\mathrm{m}$.
   - Across the eddy-current graph benchmark ($1.0, 4.0, 16.0\ \mathrm{MHz}$), exact $f^{-1/2}$ scaling halves $\delta_s$ at each $4\times$ frequency step: $66.09\ \mu\mathrm{m} \to 33.04\ \mu\mathrm{m} \to 16.52\ \mu\mathrm{m}$!

2. **FR-4 microstrip effective permittivity and $2.40\ \mathrm{GHz}$ guided wavelength ($W = 3.20\ \mathrm{mm}$, $h = 1.60\ \mathrm{mm}$, $W/h = 2.00$, $\varepsilon_r = 4.40$):**

$$
\varepsilon_{\mathrm{eff}} = \frac{4.40 + 1}{2} + \frac{4.40 - 1}{2}\left(1 + \frac{12}{2.00}\right)^{-1/2} = 2.70 + \frac{1.70}{\sqrt{7}} = 2.70 + 0.6425 = 3.343.
$$

   - Guided wavelength at $f = 2{,}400{,}000\ \mathrm{kHz}$ ($2.40\ \mathrm{GHz}$, free-space $\lambda_0 = 124.91\ \mathrm{mm}$):

$$
\lambda_g = \frac{124.91\ \mathrm{mm}}{\sqrt{3.343}} = \frac{124.91}{1.8283} = 68.32\ \mathrm{mm}.
$$

3. **Multi-GHz dielectric loss versus copper conductor loss:**
   - FR-4 dielectric attenuation at $f = 3{,}000{,}000\ \mathrm{kHz}$ ($3.00\ \mathrm{GHz}$) with $\tan\delta = 0.020$:

$$
\alpha_d = \frac{\pi\,(3.00 \times 10^9)\,(4.40)\,(3.343 - 1)\,(0.020)}{(2.99792 \times 10^8)\,\sqrt{3.343}\,(4.40 - 1)} = 1.044\ \mathrm{m^{-1}} \quad (9.07\ \mathrm{dB/m}!).
$$

   - Compare copper conductor attenuation at $f = 4{,}000{,}000\ \mathrm{kHz}$ ($4.00\ \mathrm{GHz}$, $Z_0 = 50.0\ \Omega$, $W = 3.00\ \mathrm{mm}$): surface resistance is $R_s = \sqrt{\pi(4 \times 10^9)(4\pi \times 10^{-7})/(5.80 \times 10^7)} = 0.01650\ \Omega$, giving:

$$
\alpha_c \approx \frac{R_s}{Z_0\,W} = \frac{0.01650}{(50.0)\,(3.00 \times 10^{-3})} = 0.1100\ \mathrm{m^{-1}} \quad (0.955\ \mathrm{dB/m}).
$$

   Even at a higher $4\ \mathrm{GHz}$ frequency, copper loss ($0.110\ \mathrm{m^{-1}}$) is nearly **$10\times$ smaller** than $3\ \mathrm{GHz}$ FR-4 dielectric loss ($1.044\ \mathrm{m^{-1}}$)—proving why microwave front-ends above $2\ \mathrm{GHz}$ rapidly abandon FR-4!

## Regimes, assumptions, and non-regulatory scope boundaries

At millimeter-wave frequencies ($> 20\ \mathrm{GHz}$), microstrip dispersion makes $\varepsilon_{\mathrm{eff}}(f)$ climb slowly toward $\varepsilon_r$, copper foil roughness ($\sim 1$–$3\ \mu\mathrm{m}$ RMS) requires Hammerstad–Bekkadal roughness correction factors multiplying $R_s$, and open microstrip bends begin radiating surface waves (motivating grounded coplanar waveguide, GCPW, or hollow waveguides in Module 7). All microstrip and skin-depth examples in this personal hobby and learning open-source STEM module are `synthetic-original` AI-assisted educational exercises (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no FCC/ITU RF transmitter authorization, medical-MRI SAR safety clearance, CISPR/MIL-STD regulatory EMC certification, PE design stamp, university academic credit, or HR credentialing**.
