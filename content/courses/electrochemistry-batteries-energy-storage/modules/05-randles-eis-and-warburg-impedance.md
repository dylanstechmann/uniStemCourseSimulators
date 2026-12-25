# Electrochemical Impedance Spectroscopy (EIS): Randles Circuit & Warburg Diffusion

## Learning aims

A steady DC voltage measurement lumps every internal energy-loss mechanism of a battery or electrolyzer into a single apparent resistance, hiding whether degradation came from corroded busbars, sluggish interfacial charge transfer, or clogged porous-electrode diffusion. Electrochemical impedance spectroscopy (EIS) breaks this degeneracy by probing the cell across six or more decades of sinusoidal frequency—from $100\ \mathrm{kHz}$ down to millihertz—exploiting the vast separation between fast electronic/ionic conduction, intermediate double-layer kinetics, and slow Fickian diffusion. This lesson derives the complex impedance of the Randles equivalent circuit, extracts ohmic resistance, charge-transfer resistance, and double-layer capacitance from Nyquist plots, derives the semi-infinite Warburg $45^\circ$ diffusion tail, and establishes the Kramers-Kronig linearity and stationarity prerequisites for trustworthy impedance diagnostics.

## Small-signal sinusoidal perturbation and complex impedance

Suppose a cell rests at steady equilibrium potential $E_0$ (or steady DC bias) and a potentiostat superimposes a small sinusoidal voltage perturbation $\tilde{V}(t) = V_0 \sin(\omega t)$ with angular frequency $\omega = 2\pi f$ and small amplitude $V_0 \lesssim 5\text{–}10\ \mathrm{mV}$ ($\ll R T / F = 25.7\ \mathrm{mV}$). Because the perturbation stays inside the linear Butler-Volmer regime, the steady-state current response oscillates at the exact same frequency with phase shift $\phi$: $\tilde{I}(t) = I_0 \sin(\omega t - \phi)$.

Using phasor notation ($j = \sqrt{-1}$), the complex **electrochemical impedance** $Z(\omega)$ is defined as the voltage-to-current phasor ratio:

$$
Z(\omega) = \frac{\tilde{V}(\omega)}{\tilde{I}(\omega)} = Z'(\omega) + j Z''(\omega) = |Z(\omega)| \exp(j\phi),
$$

where $Z'$ is the real (resistive, energy-dissipating) component and $Z''$ is the imaginary (reactive, energy-storing) component. Because electrochemical interfaces are predominantly capacitive ($Z'' < 0$), electrochemists plot **Nyquist diagrams** with $-Z''$ on the vertical axis against $Z'$ on the horizontal axis using equal axis scaling so semicircular arcs remain geometrically circular. Frequency decreases from left to right along a Nyquist locus: fast ohmic processes appear at the leftmost high-frequency intercept, interfacial kinetics trace mid-frequency arcs, and slow mass transport dominates the rightmost low-frequency tail.

## Derivation: Randles circuit impedance, summit frequency, and Warburg tail

The canonical **Randles equivalent circuit** models a single Faradaic interface by placing the bulk electrolyte and contact series resistance $R_s$ in series with a parallel branch combining the electrical double-layer capacitance $C_{\mathrm{dl}}$ and the Faradaic impedance ($R_{\mathrm{ct}} + Z_W$):

$$
Z(\omega) = R_s + \frac{1}{j\omega C_{\mathrm{dl}} + \dfrac{1}{R_{\mathrm{ct}} + Z_W(\omega)}}.
$$

### 1. Kinetic-control limit ($Z_W \to 0$): exact Nyquist semicircle

At high-to-mid frequencies where concentration oscillations remain negligible ($|Z_W| \ll R_{\mathrm{ct}}$), the parallel $R_{\mathrm{ct}} \parallel C_{\mathrm{dl}}$ impedance simplifies by rationalizing its complex denominator with the characteristic kinetic time constant $\tau = R_{\mathrm{ct}} C_{\mathrm{dl}}$:

$$
Z(\omega) = R_s + \frac{R_{\mathrm{ct}}}{1 + j\omega R_{\mathrm{ct}} C_{\mathrm{dl}}} = \left(R_s + \frac{R_{\mathrm{ct}}}{1 + \omega^2 \tau^2}\right) - j \left(\frac{\omega R_{\mathrm{ct}} \tau}{1 + \omega^2 \tau^2}\right).
$$

Reading off $Z'(\omega)$ and $-Z''(\omega)$ exposes three immediately actionable diagnostic identities:

- **High-frequency intercept ($\omega \to \infty$):** The double-layer capacitor shorts out the Faradaic branch, so $Z'(\infty) = R_s$ and $-Z''(\infty) = 0$.
- **Low-frequency kinetic intercept ($\omega \to 0$, absent Warburg):** The capacitor opens, so $Z'(0) = R_s + R_{\mathrm{ct}}$ and $-Z''(0) = 0$. The semicircle diameter equals $R_{\mathrm{ct}}$ directly!
- **Exact circle identity and summit frequency:** Eliminating $\omega\tau$ between $Z'$ and $-Z''$ proves the locus is a semicircle centered on the real axis at $(R_s + R_{\mathrm{ct}}/2,\; 0)$ with radius $R_{\mathrm{ct}}/2$:

$$
\left(Z' - R_s - \frac{R_{\mathrm{ct}}}{2}\right)^2 + (-Z'')^2 = \left(\frac{R_{\mathrm{ct}}}{2}\right)^2.
$$

Maximizing $-Z''(\omega)$ with respect to $\omega$ sets $\omega^* \tau = 1$, giving the **characteristic summit frequency** $\omega^*$ (and $f^*$) at the top of the arc where $Z' = R_s + R_{\mathrm{ct}}/2$ and $-Z''_{\max} = R_{\mathrm{ct}}/2$:

$$
\omega^* = \frac{1}{R_{\mathrm{ct}} C_{\mathrm{dl}}}, \qquad f^* = \frac{1}{2\pi R_{\mathrm{ct}} C_{\mathrm{dl}}} \implies C_{\mathrm{dl}} = \frac{1}{2\pi f^* R_{\mathrm{ct}}}.
$$

### 2. Low-frequency semi-infinite diffusion limit: Warburg impedance

At sufficiently low frequencies, the oscillating Faradaic current builds up a damped sinusoidal concentration wave penetrating a diffusion penetration depth $\delta_{\mathrm{AC}} = \sqrt{2 D / \omega}$ into the electrolyte or electrode particle. Solving Fick's second law $\partial \tilde{C} / \partial t = D \partial^2 \tilde{C} / \partial x^2$ for a periodic surface flux $\tilde{N}_s \exp(j\omega t)$ yields a complex surface concentration lagging the flux by $45^\circ$ ($\sqrt{j} = (1 + j)/\sqrt{2}$). Linearizing the Nernst potential shift produces the **semi-infinite Warburg impedance**:

$$
Z_W(\omega) = \frac{\sigma_W}{\sqrt{\omega}}(1 - j), \qquad \sigma_W = \frac{R T}{n^2 F^2 A \sqrt{2}} \left(\frac{1}{C_{\mathrm{O}}\sqrt{D_{\mathrm{O}}}} + \frac{1}{C_{\mathrm{R}}\sqrt{D_{\mathrm{R}}}}\right),
$$

where $\sigma_W$ ($\Omega\cdot\mathrm{s}^{-1/2}$) is the Warburg coefficient. Because the real and negative-imaginary components of $Z_W(\omega)$ are identically equal ($\sigma_W \omega^{-1/2}$), semi-infinite diffusion traces a straight line rising at exactly $45^\circ$ ($\mathrm{d}(-Z'')/\mathrm{d}Z' = 1$) in the low-frequency Nyquist tail. Plotting either $Z'$ or $-Z''$ versus $\omega^{-1/2}$ in the diffusion regime yields parallel straight lines of slope $\sigma_W$, allowing direct extraction of solid-state or electrolyte diffusivity $D$!

## Constant-phase elements and Kramers-Kronig validity

Real porous battery electrodes rarely trace mathematically perfect semicircles; surface roughness, pore-size heterogeneity, and non-uniform current distribution flatten the arc into a **depressed semicircle** modeled by replacing ideal $C_{\mathrm{dl}}$ with a constant-phase element (CPE) $Z_{\mathrm{CPE}} = 1 / [Q_0 (j\omega)^\beta]$ with $0.75 \le \beta \le 1$. Even more importantly, EIS spectra are physically interpretable only when the measurement satisfies four linear-time-invariant (LTI) **Kramers-Kronig** conditions: **causality**, **linearity** (small AC amplitude so harmonics vanish), **stationarity** (cell SOC and temperature do not drift during a 20-minute millihertz sweep), and **finiteness** across frequency. If a cell self-discharges or cools significantly during a low-frequency sweep, Kramers-Kronig integral transforms fail—warning the analyst that equivalent-circuit parameters fitted to that spectrum are spurious artifacts.

## Fully worked example

Consider a synthetic lithium-ion cell tested by EIS at $298.15\ \mathrm{K}$ whose Randles parameters match our virtual-lab baseline: ohmic series resistance $R_s = 0.025\ \Omega$, charge-transfer resistance $R_{\mathrm{ct}} = 0.075\ \Omega$, double-layer capacitance $C_{\mathrm{dl}} = 0.020\ \mathrm{F}$, and low-frequency Warburg coefficient $\sigma_W = 0.040\ \Omega\cdot\mathrm{s}^{-1/2}$.

1. **Semicircle geometry and characteristic summit frequency:**
   - High-frequency real intercept: $Z'(\infty) = R_s = 0.0250\ \Omega$.
   - Kinetic low-frequency real intercept (before Warburg onset): $R_s + R_{\mathrm{ct}} = 0.1000\ \Omega$.
   - Apex coordinates: $Z'(f^*) = 0.0250 + 0.0750/2 = 0.0625\ \Omega$ and $-Z''_{\max} = 0.0375\ \Omega$.
   - Time constant $\tau = R_{\mathrm{ct}} C_{\mathrm{dl}} = (0.075)(0.020) = 1.50 \times 10^{-3}\ \mathrm{s}$, yielding
     $$
     \omega^* = \frac{1}{1.50 \times 10^{-3}} = 666.67\ \mathrm{rad/s}, \qquad f^* = \frac{666.67}{2\pi} = 106.10\ \mathrm{Hz}.
     $$

2. **Mid-frequency off-apex check at $f = 212.21\ \mathrm{Hz}$ ($\omega / \omega^* = 2.00$):**
   $$
   Z' = 0.0250 + \frac{0.0750}{1 + 2^2} = 0.04000\ \Omega, \qquad -Z'' = \frac{0.0750 \times 2}{1 + 2^2} = 0.03000\ \Omega.
   $$
   Checking the circle equation confirms $(0.04000 - 0.06250)^2 + (0.03000)^2 = (-0.0225)^2 + (0.0300)^2 = 0.001406 = (0.0375)^2$ exactly.

3. **Low-frequency Warburg tail at $f = 0.10\ \mathrm{Hz}$ ($\omega = 2\pi(0.10) = 0.62832\ \mathrm{rad/s}$):** Because $\omega \tau = 9.42 \times 10^{-4} \ll 1$, the double-layer branch carries almost no current, so the impedance reduces to $R_s + R_{\mathrm{ct}} + Z_W(\omega)$. Evaluating $\sigma_W / \sqrt{\omega} = 0.040 / \sqrt{0.62832} = 0.05046\ \Omega$ yields
   $$
   Z'(0.10\ \mathrm{Hz}) \approx 0.10000 + 0.05046 = 0.15046\ \Omega, \qquad -Z''(0.10\ \mathrm{Hz}) \approx 0.05053\ \Omega.
   $$
   A pure $R_s + (R_{\mathrm{ct}} \parallel C_{\mathrm{dl}})$ semicircle would have predicted $-Z'' = 0.00007\ \Omega$ here—missing the actual Warburg reactance by more than $700$-fold!

4. **Pythagorean diagnostic triad for quick Nyquist verification:** For a synthetic reference cell with $R_s = 0.020\ \Omega$ and $R_{\mathrm{ct}} = 0.080\ \Omega$ (center at $0.060\ \Omega$, radius $0.040\ \Omega$), probing at $\omega = 2\omega^*$, $\omega^*$, and $0.5\omega^*$ generates exact coordinates $(Z', -Z'') = (0.036, 0.032)\ \Omega$, $(0.060, 0.040)\ \Omega$, and $(0.084, 0.032)\ \Omega$ (or in milliohms: $(36, 32)$, $(60, 40)$, and $(84, 32)\ \mathrm{m\Omega}$).

## Regimes and model breakdown

Two critical traps afflict naive equivalent-circuit fitting. First, **circuit non-uniqueness**: distinct network topologies (for example, Voigt series-RC chains versus ladder Maxwell circuits) can produce mathematically indistinguishable $Z(\omega)$ curves across every frequency, so adding extra RC elements to force a better least-squares fit does not prove those physical interfaces exist! Second, at ultra-low frequencies inside bounded porous intercalation electrodes, the diffusion wave reaches the center of solid active particles ($r_p$), causing the $45^\circ$ semi-infinite Warburg line to bend sharply upward into a nearly vertical $90^\circ$ finite-space capacitive blocking tail (reflective bounded Warburg, $Z \propto \coth(\sqrt{j\omega\tau_D})/\sqrt{j\omega\tau_D}$). Conversely, at high frequencies above $10\ \mathrm{kHz}$, cable and wound-jellyroll inductive reactance ($+j\omega L_{\mathrm{stray}}$) pushes Nyquist points below the real axis ($-Z'' < 0$), which must not be misread as negative resistance. All synthetic EIS spectra in this course are teaching models and do not constitute commercial battery-screening or state-of-health certification criteria.
