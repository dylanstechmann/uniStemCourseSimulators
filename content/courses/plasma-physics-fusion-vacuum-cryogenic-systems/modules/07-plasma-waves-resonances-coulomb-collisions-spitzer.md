# Plasma Waves, Cold-Plasma Dispersion, Cyclotron/Hybrid Resonances, Coulomb Collisions & Spitzer Resistivity

## Learning aims

Electromagnetic waves in vacuum satisfy the simple dispersion relation $\omega = c k$ regardless of polarization or frequency. Inside a magnetized plasma, mobile electrons and ions respond dynamically to wave electric and magnetic fields—splitting every wave into distinct polarizations with sharp **cutoffs** (where wavelength diverges, $k \to 0$, reflecting waves cleanly off density layers) and **resonances** (where wavelength collapses, $k \to \infty$, transferring wave energy into plasma heating and current drive). Simultaneously, long-range small-angle Coulomb collisions govern electrical resistivity, ohmic heating, and collisional energy relaxation across orders of magnitude in temperature. Extending electromagnetic waves from `physics-em` and statistical scattering from `statistical-quantum-physics`, this module derives the **cold-plasma O-mode dispersion relation** and **cutoff electron density** ($n_c$), derives **upper hybrid** ($\omega_{UH}$) and **lower hybrid** ($\omega_{LH}$) electrostatic/electromagnetic resonances, evaluates the **Coulomb logarithm** ($\ln\Lambda$) and **Spitzer parallel resistivity** ($\eta_\parallel \propto Z_{\mathrm{eff}} T_e^{-3/2}$), and proves quantitatively why pure ohmic current heating inevitably stalls far short of thermonuclear ignition—mandating auxiliary RF and neutral-beam heating.

## Cutoffs, resonances, and RF heating/diagnostic windows

In a cold uniform magnetized plasma (thermal velocities negligible compared to wave phase velocity $\omega/k \gg v_{\mathrm{th}}$), linearizing the two-fluid equations coupled to Maxwell's curl equations yields the refractive index $N = c k / \omega$ as a function of wave frequency $\omega$, electron plasma frequency $\omega_{pe}$, cyclotron frequencies $\omega_{ce}, \omega_{ci}$, and propagation angle $\theta$ relative to $\mathbf{B}_0$. Two singular limits dominate fusion heating and microwave diagnostics:

1. **Cutoffs ($N^2 = c^2 k^2 / \omega^2 \to 0$):** Wave number $k \to 0$ and phase velocity diverges while group velocity vanishes ($v_g = d\omega / dk \to 0$). An incident wave reaching a cutoff density layer turns evanescent ($k^2 < 0$) and **reflects specularly**! Microwave **reflectometers** sweep launch frequency $f$ and measure round-trip phase delay off the O-mode cutoff layer to reconstruct radial electron density profiles $n_e(r)$ non-invasively; conversely, **ECRH gyrotrons** must launch waves above cutoff (or via second-harmonic X-mode) so heating power reaches the core rather than bouncing off the edge!
2. **Resonances ($N^2 \to \infty$):** Wave number $k \to \infty$ and phase velocity drops toward particle thermal speeds, where collisionless cyclotron damping, Landau damping, or mode conversion absorbs wave energy directly into plasma electrons or ions!

| Mode / resonance | Polarization & geometry | Exact cold-plasma condition | Fusion diagnostic or heating role |
|---|---|---|---|
| O-mode (ordinary) cutoff | $\mathbf{E}_1 \parallel \mathbf{B}_0$, $\mathbf{k} \perp \mathbf{B}_0$ | $\omega = \omega_{pe} \iff n_e = n_c(f)$ | Density reflectometry; ECRH accessibility cap |
| Upper hybrid resonance ($\omega_{UH}$) | $\mathbf{E}_1 \perp \mathbf{B}_0$, $\mathbf{k} \perp \mathbf{B}_0$ (X-mode) | $\omega_{UH}^2 = \omega_{pe}^2 + \omega_{ce}^2$ | X-mode / O–X–B electron heating & mode conversion |
| Lower hybrid resonance ($\omega_{LH}$) | Quasi-electrostatic, $\mathbf{k} \perp \mathbf{B}_0$ | $\omega_{LH}^{-2} = (\omega_{ce}\omega_{ci})^{-1} + \omega_{pi}^{-2}$ | Non-inductive lower-hybrid current drive (LHCD) |
| Ion cyclotron resonance (ICRH) | Fast magnetosonic wave ($\omega \approx \omega_{ci}$) | $\omega = n\,\omega_{ci}$ ($n = 1, 2$) | Core ion heating at $30$–$80\ \mathrm{MHz}$ |

## Derivation: cold-plasma O-mode dispersion, hybrid resonances, and Spitzer resistivity

### 1. O-mode electromagnetic dispersion and cutoff density ($n_c$)

Consider a linearly polarized electromagnetic wave with $\mathbf{E}_1 = E_1 \hat{\mathbf{z}}$ aligned strictly parallel to $\mathbf{B}_0 = B_0 \hat{\mathbf{z}}$ and propagating perpendicularly ($\mathbf{k} = k \hat{\mathbf{x}}$). Because $\mathbf{E}_1$ drives electrons solely along $\mathbf{B}_0$, the magnetic Lorentz force $\mathbf{v}_{1e} \times \mathbf{B}_0 = \mathbf{0}$ vanishes identically—so the O-mode behaves identically to an unmagnetized electromagnetic plasma wave! Neglecting heavy ion motion at microwave frequencies, linearized electron momentum $-i\omega m_e v_{1e} = -e E_1$ gives current density $J_{1z} = -e n_e v_{1e} = (i n_e e^2 / (m_e \omega)) E_1$. Inserting $J_{1z}$ into Maxwell's wave equation $\nabla^2 E_1 - c^{-2} \partial^2 E_1 / \partial t^2 = \mu_0 \partial J_{1z} / \partial t$ yields the **O-mode dispersion relation**:

$$
\omega^2 = \omega_{pe}^2 + c^2 k^2 \quad \implies \quad N_O^2 = \frac{c^2 k^2}{\omega^2} = 1 - \frac{\omega_{pe}^2}{\omega^2} = 1 - \frac{n_e}{n_c}.
$$

Setting $N_O^2 = 0$ ($\omega = \omega_{pe} = 2\pi f$) determines the exact **O-mode cutoff electron density** $n_c(f)$ above which a wave of frequency $f$ cannot penetrate:

$$
n_c(f) = \frac{4\pi^2\,\varepsilon_0\,m_e}{e^2}\,f^2 \approx 1.240 \times 10^{16}\,(f\ [\mathrm{GHz}])^2 \quad (\mathrm{m^{-3}}).
$$

Note that phase velocity $v_\phi = \omega / k = c / \sqrt{1 - \omega_{pe}^2 / \omega^2} > c$ exceeds the speed of light while information-carrying **group velocity** $v_g = d\omega / dk = c\sqrt{1 - \omega_{pe}^2 / \omega^2} < c$ satisfies causality cleanly ($v_\phi v_g = c^2$).

### 2. Upper hybrid ($\omega_{UH}$) and lower hybrid ($\omega_{LH}$) resonances

Now rotate wave polarization perpendicular to $\mathbf{B}_0$ ($\mathbf{E}_1 \perp \mathbf{B}_0$, $\mathbf{k} = k\hat{\mathbf{x}}$) for high-frequency electrostatic electron oscillations. Linearized electron motion $-i\omega m_e v_{ex} = -e(E_{1x} + v_{ey} B_0)$ and $-i\omega m_e v_{ey} = e v_{ex} B_0$ solves for $v_{ey} = (i\omega_{ce}/\omega) v_{ex}$, reducing the $x$-equation to $m_e(\omega^2 - \omega_{ce}^2) v_{ex} = -i\omega e E_{1x}$. Coupling electron continuity ($-i\omega n_{1e} + i k n_0 v_{ex} = 0$) with Poisson's law ($i k \varepsilon_0 E_{1x} = -e n_{1e}$) yields the **upper hybrid oscillation frequency**:

$$
\omega_{UH}^2 = \omega_{pe}^2 + \omega_{ce}^2 \quad \implies \quad f_{UH} = \sqrt{f_{pe}^2 + f_{ce}^2}.
$$

Physically, displaced electrons experience *both* the electrostatic space-charge restoring force ($\omega_{pe}^2$) AND the magnetic Lorentz restoring force ($\omega_{ce}^2$), pushing the hybrid resonance strictly above both $f_{pe}$ and $f_{ce}$! At lower frequencies where heavy ions respond while magnetized electrons undergo perpendicular polarization drift ($\omega_{ci} \ll \omega \ll \omega_{ce}$), balancing ion inertia against electron $\mathbf{E}\times\mathbf{B}$/polarization screening produces the **lower hybrid resonance**:

$$
\frac{1}{\omega_{LH}^2} = \frac{1}{\omega_{ce}\,\omega_{ci}} + \frac{1}{\omega_{pi}^2},
$$

which simplifies in dense fusion plasmas ($\omega_{pe} \gg \omega_{ce}$) to the geometric mean $\omega_{LH} \approx \sqrt{\omega_{ce}\omega_{ci}}$.

### 3. Cumulative small-angle Coulomb collisions and Spitzer parallel resistivity ($\eta_\parallel$)

Unlike billiard-ball neutral collisions, bare Rutherford scattering off a $1/r$ Coulomb potential diverges at large impact parameter $b$ unless cut off at the Debye shielding distance $b_{\max} = \lambda_D$ (Module 1)! Because many distant small-angle deflections accumulate faster in variance than rare $90^\circ$ head-on collisions ($b_{\min} = b_{90} = Z e^2 / (4\pi\varepsilon_0 m_e v^2)$), integrating Rutherford momentum transfer from $b_{\min}$ to $b_{\max}$ multiplies the $90^\circ$ collision cross section by the **Coulomb logarithm** $\ln\Lambda = \ln(\lambda_D / b_{90}) \approx 15$–$20$ (almost constant across fusion plasmas because $\Lambda \sim 9 N_D$ enters inside a logarithm!).

Because the Rutherford cross section scales inversely with fourth power of speed ($\sigma_{90} \propto v^{-4}$), the effective electron–ion momentum-transfer collision frequency drops precipitously with temperature as $\nu_{ei} \propto n_e Z_{\mathrm{eff}} \ln\Lambda / T_e^{3/2}$! Balancing electric acceleration $-e E_\parallel$ against collisional drag $m_e \nu_{ei} v_{de}$ yields **Spitzer parallel electrical resistivity** $\eta_\parallel = m_e \nu_{ei} / (n_e e^2)$ (incorporating Spitzer–Härm velocity-distribution skewing):

$$
\eta_\parallel \approx 5.20 \times 10^{-5}\,\frac{Z_{\mathrm{eff}}\,\ln\Lambda}{\left(T_{e,\mathrm{eV}}\right)^{3/2}} \quad (\Omega\cdot\mathrm{m}).
$$

Pause and marvel at two extraordinary physical consequences of Spitzer's formula!
1. **Density cancels out:** Because both charge-carrier density ($n_e$) and collision frequency ($\nu_{ei} \propto n_e$) scale linearly with $n_e$, Spitzer resistivity is **independent of electron density** (aside from the weak $\ln\Lambda$ dependence)!
2. **Super-copper conductivity and ohmic heating failure:** A $10\ \mathrm{keV}$ fusion plasma ($T_{e,\mathrm{eV}} = 10^4$) with $Z_{\mathrm{eff}} = 1.50$ and $\ln\Lambda = 17.0$ has resistivity $\eta_\parallel \approx 1.33\ \mathrm{n\Omega\cdot m}$—**over twelve times more conductive than room-temperature copper** ($17\ \mathrm{n\Omega\cdot m}$)! Because resistive ohmic heating power density $P_{\mathrm{OH}} = \eta_\parallel J^2 \propto T_e^{-3/2}$ plunges as plasma heats up (while Kruskal–Shafranov $q_{95} \ge 3$ caps maximum current density $J$), pure ohmic heating stalls around $2$–$3\ \mathrm{keV}$—proving mathematically why auxiliary RF (ECRH/ICRH) or neutral-beam heating is essential to reach the $10$–$15\ \mathrm{keV}$ D–T burn window (Module 8)!

## Fully worked example

Evaluate cold-plasma wave accessibility, hybrid resonance frequency, Spitzer resistivity, and ohmic heating decline across synthetic compact-tokamak parameters ($e = 1.60217663 \times 10^{-19}\ \mathrm{C}$, $\varepsilon_0 = 8.85418781 \times 10^{-12}\ \mathrm{F/m}$, $m_e = 9.1093837 \times 10^{-31}\ \mathrm{kg}$).

1. **O-mode cutoff density for $140.0\ \mathrm{GHz}$ ECRH gyrotron launch:**

$$
n_c(140.0\ \mathrm{GHz}) = \frac{4\pi^2\,(8.85419 \times 10^{-12})(9.10938 \times 10^{-31})}{(1.60218 \times 10^{-19})^2}\,(140.0 \times 10^9)^2 = 2.430 \times 10^{20}\ \mathrm{m^{-3}}.
$$

   In a compact tokamak core running at $n_e = 1.80 \times 10^{20}\ \mathrm{m^{-3}} < 2.430 \times 10^{20}\ \mathrm{m^{-3}}$, a $140.0\ \mathrm{GHz}$ O-mode beam penetrates cleanly to the core! Upgrading the gyrotron frequency to $170.0\ \mathrm{GHz}$ boosts cutoff density quadratically by $(170/140)^2 = 1.474\times$ to $n_c = 3.583 \times 10^{20}\ \mathrm{m^{-3}}$.

2. **Upper hybrid resonance frequency ($f_{pe} = 90.0\ \mathrm{GHz}$, $f_{ce} = 120.0\ \mathrm{GHz}$):**

$$
f_{UH} = \sqrt{(90.0)^2 + (120.0)^2} = \sqrt{8100 + 14{,}400} = \sqrt{22{,}500} = 150.0\ \mathrm{GHz}.
$$

3. **Spitzer parallel resistivity at $T_e = 10.0\ \mathrm{keV}$ ($Z_{\mathrm{eff}} = 1.50$, $\ln\Lambda = 17.0$):**
   - With $T_{e,\mathrm{eV}} = 10{,}000\ \mathrm{eV}$, $(T_{e,\mathrm{eV}})^{3/2} = (10^4)^{1.5} = 1.00 \times 10^6$:

$$
\eta_\parallel = 5.20 \times 10^{-5}\,\frac{(1.50)(17.0)}{1.00 \times 10^6} = 1.326 \times 10^{-9}\ \Omega\cdot\mathrm{m} = 1.326\ \mathrm{n\Omega\cdot m}.
$$

4. **Ohmic heating decline across temperature ramps:**
   - Heating a constant-current discharge from $T_e = 1.00\ \mathrm{keV}$ to $T_e = 10.0\ \mathrm{keV}$ at fixed $J$ and $Z_{\mathrm{eff}}\ln\Lambda$ drops ohmic heating power density $P_{\mathrm{OH}} = \eta_\parallel J^2$ by the exact factor

$$
\frac{P_{\mathrm{OH}}(1.00\ \mathrm{keV})}{P_{\mathrm{OH}}(10.0\ \mathrm{keV})} = \left(\frac{10.0}{1.00}\right)^{3/2} = 31.62.
$$

   - Likewise, auditing a plasma whose resistivity is $\eta_\parallel = 42.0\ \mathrm{n\Omega\cdot m}$ at $T_e = 1.00\ \mathrm{keV}$ after heating to $T_e = 4.00\ \mathrm{keV}$ yields $\eta_\parallel(4\ \mathrm{keV}) = 42.0 / 4^{3/2} = 42.0 / 8.00 = 5.250\ \mathrm{n\Omega\cdot m}$—an $8\times$ collapse in ohmic heating effectiveness from just a $4\times$ temperature rise!

## Regimes, assumptions, and non-operational scope boundaries

Cold-plasma dispersion neglects finite Larmor radius (FLR) Bernstein-wave mode conversion near harmonics of $\omega_{ce}$ and $\omega_{ci}$, relativistic electron mass shifts in ECRH absorption, and warm-plasma kinetic Landau damping. Similarly, classical Spitzer parallel resistivity neglects toroidal trapped-particle neoclassical enhancement (which multiplies $\eta_\parallel$ by $(1 - \sqrt{\epsilon})^{-2}$ because trapped banana electrons cannot carry continuous toroidal current!) as well as Dreicer runaway-electron generation whenever applied electric field exceeds a few percent of the critical Dreicer field $E_D$. All wave, resonance, and resistivity numbers in this personal hobby and learning open-source STEM module are `synthetic-original` unclassified educational calculations developed with substantial AI assistance (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no reactor licensing, high-power microwave/RF radiation safety authorization, electrical clearance, PE stamp, university academic credit, or HR credentialing**.
