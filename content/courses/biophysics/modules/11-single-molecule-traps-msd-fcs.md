# Single-Molecule Force & Fluctuation Spectroscopy: Optical Traps, MSD & FCS Autocorrelation

**Course:** Biophysics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or experimental protocol claims.

## 1. Optical Trap Calibration: Equipartition vs. Lorentzian Power Spectrum

A focused Gaussian laser beam creates an approximately harmonic 1D restoring potential $U(x) = \frac{1}{2} k_{\text{trap}} x^2$ near the trap center for a dielectric microsphere of radius $a$. How is trap stiffness $k_{\text{trap}}$ calibrated? Two independent physical methods should agree in a clean measurement:

1. **Equipartition theorem:** In thermal equilibrium at temperature $T$, each quadratic degree of freedom carries mean potential energy $\frac{1}{2} k_{\text{trap}} \langle \Delta x^2 \rangle = \frac{1}{2} k_B T$, yielding:
   $$k_{\text{equip}} = \frac{k_B T}{\langle \Delta x^2 \rangle}.$$
   Because variance $\langle \Delta x^2 \rangle$ sums power across *all* frequencies, low-frequency stage drift, acoustic vibration, or camera motion blur artificially biases $k_{\text{equip}}$ (drift inflates $\langle \Delta x^2 \rangle$, underestimating $k_{\text{equip}}$; camera integration time averaging shrinks apparent variance, overestimating $k_{\text{equip}}$).

2. **Power spectral density (PSD) corner frequency:** Solving the overdamped Langevin equation $\gamma \dot{x} + k_{\text{trap}} x = \xi(t)$ ($\langle \xi(t)\xi(t') \rangle = 2\gamma k_B T \delta(t - t')$) yields a one-sided Lorentzian PSD:
   $$S_x(f) = \frac{k_B T}{\pi^2 \gamma \left(f_c^2 + f^2\right)}, \qquad f_c = \frac{k_{\text{trap}}}{2\pi \gamma},$$
   where $\gamma = 6\pi \eta a$ (corrected by Faxén's factor near a coverslip). Extracting the corner frequency $f_c$ gives $k_{\text{PSD}} = 2\pi \gamma f_c$, which isolates Lorentzian bead dynamics from narrowband mechanical resonances. Discrepancy between $k_{\text{equip}}$ and $k_{\text{PSD}}$ is a red flag for drift, tether compliance, or miscalibrated detector gain.

## 2. Anomalous Mean-Squared Displacement (MSD) Classification

Tracking single-particle trajectories $\mathbf{r}(t)$ in $d$ dimensions yields the time-averaged or ensemble-averaged MSD:

$$\langle \Delta r^2(\tau) \rangle = 2 d K_\alpha \tau^\alpha,$$

where $K_\alpha$ is the generalized transport coefficient (reducing to diffusivity $D$ when $\alpha = 1$). On a $\log\langle\Delta r^2\rangle$ vs. $\log \tau$ plot, the slope $\alpha$ diagnoses transport regimes:
- **$\alpha = 1$:** Pure Brownian diffusion ($2 d D \tau$).
- **$0 < \alpha < 1$:** Subdiffusion caused by viscoelastic crowding, transient binding traps, or spatial confinement (note: confined diffusion plateaus at $\langle \Delta r^2 \rangle \to L_{\text{conf}}^2/6$).
- **$1 < \alpha \le 2$:** Superdiffusion driven by active motor transport or advective drift; pure constant-speed drift $v$ gives $\langle \Delta r^2 \rangle = 2 d D \tau + v^2 \tau^2$ ($\alpha \to 2$ at long $\tau$).

## 3. Fluorescence Correlation Spectroscopy (FCS)

When fluorescently labeled molecules diffuse through a tiny confocal detection volume of radial waist $w_{xy}$ and axial half-height $w_z$ ($\omega = w_z / w_{xy} > 1$), spontaneous number fluctuations produce intensity autocorrelation $G(\tau) = \frac{\langle \delta I(t)\,\delta I(t+\tau) \rangle}{\langle I(t) \rangle^2}$. For a single freely diffusing species in a 3D Gaussian illumination profile:

$$G(\tau) = \frac{1}{\langle N \rangle} \left(1 + \frac{\tau}{\tau_D}\right)^{-1} \left(1 + \frac{\tau}{\omega^2 \tau_D}\right)^{-1/2}, \qquad \tau_D = \frac{w_{xy}^2}{4 D}.$$

Two key observables decouple cleanly: the zero-lag intercept $G(0) = 1 / \langle N \rangle$ yields the mean number of molecules in the confocal volume (inversely proportional to concentration!), whereas the characteristic lag $\tau_D$ measures diffusivity $D = w_{xy}^2 / (4 \tau_D)$. Note that $G(0)$ drops as concentration *rises* because relative Poisson fluctuations $\sigma_N / \langle N \rangle = 1/\sqrt{\langle N \rangle}$ shrink in larger ensembles.

## 4. Worked Example: Synthetic Optical Trap, MSD Exponent, and FCS Calibration

Consider a synthetic bead-trap and FCS comparison `SynthSpec-11` at $T = 298.0\text{ K}$ ($k_B T = 4.114\text{ pN}\cdot\text{nm}$), aqueous viscosity $\eta = 0.890\text{ mPa}\cdot\text{s} = 8.90 \times 10^{-10}\text{ pN}\cdot\text{s/nm}^2$, bead radius $a = 500.0\text{ nm}$.

1. **Stokes drag and trap consistency:** $\gamma = 6\pi (8.90 \times 10^{-10})(500.0) = 8.3881 \times 10^{-6}\text{ pN}\cdot\text{s/nm}$. If thermal position variance is $\langle \Delta x^2 \rangle = 51.425\text{ nm}^2$ and Lorentzian corner frequency is $f_c = 1517.9\text{ Hz}$:
   $$k_{\text{equip}} = \frac{4.114}{51.425} = 0.0800\text{ pN/nm}, \qquad k_{\text{PSD}} = 2\pi (8.3881 \times 10^{-6})(1517.9) = 0.0800\text{ pN/nm}.$$
   Exact agreement ($k_{\text{equip}} \approx k_{\text{PSD}}$) confirms clean calibration in the synthetic model.
2. **MSD scaling:** If 2D MSD increases from $0.40\ \mu\text{m}^2$ at $\tau = 0.10\text{ s}$ to $1.60\ \mu\text{m}^2$ at $\tau = 1.00\text{ s}$, the scaling exponent is $\alpha = \frac{\log(1.60/0.40)}{\log(1.00/0.10)} = \log_{10}(4.0) = 0.602$ (subdiffusive regime).
3. **FCS diffusivity:** With confocal waist $w_{xy} = 240\text{ nm} = 0.240\ \mu\text{m}$, $G(0) = 0.200$ implies $\langle N \rangle = 5.0$ molecules, and $\tau_D = 0.360\text{ ms} = 3.60 \times 10^{-4}\text{ s}$ yields $D = \frac{0.240^2}{4 \times 3.60 \times 10^{-4}} = 40.0\ \mu\text{m}^2/\text{s}$.

## 5. Model Assumptions and Boundaries

Trap equipartition assumes zero external drift and infinite sampling bandwidth; FCS assumes photostable, non-aggregating fluorophores in an exact 3D Gaussian focal volume with negligible triplet-state blinking or saturation. Single-trajectory MSD estimates suffer high statistical variance at large lags $\tau$ unless ensemble-averaged. All parameters are synthetic teaching data with no instrument calibration procedure or clinical test claims.
