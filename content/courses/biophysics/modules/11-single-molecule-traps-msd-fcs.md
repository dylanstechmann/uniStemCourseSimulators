# Single-Molecule Force & Fluctuation Spectroscopy: Optical Traps, MSD & FCS Autocorrelation

**Course:** Biophysics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or experimental protocol claims.

## 1. Anomalous Mean-Squared Displacement (MSD) Classification

Tracking single-particle trajectories $\mathbf{r}(t)$ in $d$ spatial dimensions yields the ensemble- or time-averaged mean-squared displacement (MSD):

$$\langle \Delta r^2(\tau) \rangle = 2 d K_\alpha \tau^\alpha,$$

where $K_\alpha$ is the generalized transport coefficient (reducing to diffusivity $D$ when $\alpha = 1$). On a $\log\langle\Delta r^2\rangle$ vs. $\log \tau$ plot, the local slope $\alpha$ diagnoses transport regimes:
- **$\alpha = 1$:** Pure Brownian diffusion ($2 d D \tau$).
- **$0 < \alpha < 1$:** Subdiffusion arising from viscoelastic crowding, transient binding traps, or spatial confinement (confined motion plateaus at $\langle\Delta r^2\rangle \to L_{\text{conf}}^2 / 6$ in 1D).
- **$1 < \alpha \le 2$:** Superdiffusion driven by active motor transport or directed drift; constant-speed drift $v$ obeys $\langle\Delta r^2\rangle = 2 d D \tau + v^2 \tau^2$ ($\alpha \to 2$ at long lags).

## 2. First-Principles Derivation: Optical Trap Equipartition, Lorentzian PSD & 3D Gaussian FCS

### 2.1 Harmonic Equipartition Calibration
A tightly focused Gaussian laser beam traps a dielectric microsphere of radius $a$ near its focus in an approximately harmonic 1D restoring potential $U(x) = \frac{1}{2} k_{\text{trap}} x^2$. At thermal equilibrium with the surrounding solvent bath at temperature $T$, bead position follows the canonical Boltzmann distribution:

$$P(x) = \frac{1}{Z} \exp\!\left(-\frac{k_{\text{trap}} x^2}{2 k_B T}\right) = \sqrt{\frac{k_{\text{trap}}}{2\pi k_B T}} \exp\!\left(-\frac{k_{\text{trap}} x^2}{2 k_B T}\right).$$

Evaluating the second moment of this zero-mean Gaussian immediately yields the **equipartition theorem** and variance-based trap stiffness $k_{\text{equip}}$:

$$\frac{1}{2} k_{\text{trap}} \langle x^2 \rangle = \frac{1}{2} k_B T \implies k_{\text{equip}} = \frac{k_B T}{\langle x^2 \rangle}.$$

### 2.2 Overdamped Ornstein–Uhlenbeck Langevin Equation and Lorentzian PSD
In the low-Reynolds-number aqueous bath ($\tau_p = m/\gamma \sim 10^{-7}\text{ s} \ll \tau_{\text{trap}}$), inertial acceleration is negligible and bead displacement obeys the overdamped **Ornstein–Uhlenbeck Langevin equation**:

$$\gamma \dot{x}(t) + k_{\text{trap}} x(t) = \xi(t), \qquad \langle \xi(t) \rangle = 0, \qquad \langle \xi(t)\xi(t') \rangle = 2\gamma k_B T\,\delta(t - t'),$$

where Stokes drag is $\gamma = 6\pi\eta a$ (in bulk). Over a finite observation window $T_{\text{obs}}$, define the Fourier transform $\tilde{x}(f) = \int_0^{T_{\text{obs}}} x(t) e^{i 2\pi f t}\,dt$. Transforming the Langevin ODE converts $\frac{d}{dt} \to -i 2\pi f$:

$$\left(-i 2\pi f \gamma + k_{\text{trap}}\right) \tilde{x}(f) = \tilde{\xi}(f) \implies |\tilde{x}(f)|^2 = \frac{|\tilde{\xi}(f)|^2}{k_{\text{trap}}^2 + (2\pi f \gamma)^2} = \frac{|\tilde{\xi}(f)|^2}{(2\pi \gamma)^2 \left(f_c^2 + f^2\right)},$$

where the **corner (roll-off) frequency** $f_c$ and trap relaxation time $\tau_{\text{trap}}$ are defined by:

$$f_c \equiv \frac{k_{\text{trap}}}{2\pi \gamma}, \qquad \tau_{\text{trap}} \equiv \frac{\gamma}{k_{\text{trap}}} = \frac{1}{2\pi f_c}.$$

By Wiener–Khinchin, white thermal noise carries constant two-sided spectral density $S_\xi^{(2)}(f) = \lim_{T_{\text{obs}}\to\infty}\frac{1}{T_{\text{obs}}}\langle|\tilde{\xi}(f)|^2\rangle = 2\gamma k_B T$. Folding negative frequencies onto positive frequencies ($f \ge 0$, factor of $2$) yields the **one-sided Lorentzian power spectral density**:

$$S_x(f) = 2 \cdot \frac{2\gamma k_B T}{(2\pi \gamma)^2 (f_c^2 + f^2)} = \frac{k_B T}{\pi^2 \gamma \left(f_c^2 + f^2\right)} = \frac{D}{\pi^2 \left(f_c^2 + f^2\right)}.$$

Checking Parseval's theorem confirms exact thermodynamic consistency between PSD and equipartition:

$$\langle x^2 \rangle = \int_0^\infty S_x(f)\,df = \frac{k_B T}{\pi^2 \gamma} \left[\frac{1}{f_c}\arctan\!\left(\frac{f}{f_c}\right)\right]_0^\infty = \frac{k_B T}{2\pi \gamma f_c} = \frac{k_B T}{k_{\text{trap}}}.$$

Moreover, $S_x(f)$ separates two diagnostic frequency regimes: a flat low-frequency plateau $S_x(0) = k_B T / (\pi^2 \gamma f_c^2) = 4\gamma k_B T / k_{\text{trap}}^2$ controlled by stiffness, and a $f^{-2}$ high-frequency free-diffusion tail $S_x(f) \approx D / (\pi^2 f^2)$ independent of $k_{\text{trap}}$—enabling independent calibration of detector volt-to-nanometer sensitivity! In the time domain, inverse-Fourier transforming $S_x(f)$ gives the exponential autocorrelation $\langle x(0) x(\tau) \rangle = \frac{k_B T}{k_{\text{trap}}} e^{-\tau/\tau_{\text{trap}}}$.

### 2.3 3D Gaussian Fluorescence Correlation Spectroscopy (FCS) Autocorrelation
In confocal FCS, freely diffusing fluorophores at mean bulk concentration $\bar{c}$ traverse an ellipsoidal 3D Gaussian observation profile $W(\mathbf{r}) = \exp\!\left(-\frac{2(x^2 + y^2)}{w_{xy}^2} - \frac{2 z^2}{w_z^2}\right)$ with structural aspect ratio $\omega \equiv w_z / w_{xy} > 1$ and effective focal volume $V_{\text{eff}} = \frac{(\int W\,d^3r)^2}{\int W^2\,d^3r} = \pi^{3/2} w_{xy}^2 w_z$. Intensity fluctuations $\delta I(t) = q \int W(\mathbf{r})\,\delta c(\mathbf{r}, t)\,d^3r$ correlate through the free 3D diffusion propagator $P(\mathbf{r}, \mathbf{r}', \tau) = (4\pi D \tau)^{-3/2}\exp\!\left(-\frac{|\mathbf{r}-\mathbf{r}'|^2}{4 D \tau}\right)$ via $\langle \delta c(\mathbf{r}, 0)\,\delta c(\mathbf{r}', \tau)\rangle = \bar{c}\,P(\mathbf{r}, \mathbf{r}', \tau)$.

Because both $W(\mathbf{r})$ and $P(\mathbf{r}, \mathbf{r}', \tau)$ factor across orthogonal Cartesian coordinates $(x, y, z)$, each 1D Gaussian convolution yields the factor $\left(1 + \frac{4 D \tau}{w_i^2}\right)^{-1/2}$. Multiplying two radial axes ($w_x = w_y = w_{xy}$) and one axial axis ($w_z = \omega w_{xy}$) and normalizing by $\langle I \rangle^2$ gives the exact **3D Gaussian FCS autocorrelation**:

$$G(\tau) \equiv \frac{\langle \delta I(0)\,\delta I(\tau)\rangle}{\langle I \rangle^2} = \frac{1}{\langle N \rangle}\left(1 + \frac{\tau}{\tau_D}\right)^{-1}\left(1 + \frac{\tau}{\omega^2 \tau_D}\right)^{-1/2}, \qquad \tau_D \equiv \frac{w_{xy}^2}{4 D}, \qquad \langle N \rangle = \bar{c}\,V_{\text{eff}}.$$

Zero-lag amplitude $G(0) = 1 / \langle N \rangle$ scales *inversely* with concentration (Poisson relative variance $1/\langle N \rangle$), while $\tau_D$ isolates diffusivity $D = w_{xy}^2 / (4 \tau_D)$.

## 3. Quantitative Scaling & Regime Comparison

| Spectroscopy / Calibration Method | Key Observable | Governing Relation | Diagnostic Sensitivity / Strength |
| --- | --- | --- | --- |
| Trap equipartition | Total variance $\langle x^2 \rangle$ | $k_{\text{equip}} = k_B T / \langle x^2 \rangle$ | Sensitive to low-$f$ drift and camera blur |
| Trap Lorentzian PSD | Corner frequency $f_c$ | $k_{\text{PSD}} = 2\pi\gamma f_c$, $S_x \propto (f_c^2 + f^2)^{-1}$ | Isolates narrowband noise; requires known $\gamma$ |
| High-$f$ PSD diffusion tail | $f \gg f_c$ slope ($f^{-2}$) | $S_x(f) \approx D / (\pi^2 f^2)$ | Calibrates detector gain independent of $k_{\text{trap}}$ |
| Brownian / anomalous MSD | Log–log slope $\alpha$ | $\langle\Delta r^2(\tau)\rangle = 2 d K_\alpha \tau^\alpha$ | $\alpha = 1$ normal; $< 1$ subdiffusive; $> 1$ active |
| FCS concentration readout | Zero-lag $G(0)$ | $G(0) = 1 / \langle N \rangle = (\bar{c}\,V_{\text{eff}})^{-1}$ | Works best at nanomolar ($\langle N \rangle \sim 0.5\text{–}50$) |
| FCS diffusivity readout | Characteristic lag $\tau_D$ | $D = w_{xy}^2 / (4\tau_D)$ | Resolves hydrodynamic radius without tracking |

## 4. Worked Example: Synthetic Optical Trap, MSD Exponent & FCS Calibration

Consider a synthetic spectroscopy benchmark `SynthSpec-11` at $T = 298.0\text{ K}$ ($k_B T = 4.114\text{ pN}\cdot\text{nm}$), aqueous viscosity $\eta = 0.890\text{ mPa}\cdot\text{s} = 8.90 \times 10^{-10}\text{ pN}\cdot\text{s/nm}^2$, and bead radius $a = 500.0\text{ nm}$.

1. **Stokes drag and dual trap calibration:** $\gamma = 6\pi(8.90 \times 10^{-10})(500.0) = 8.3881 \times 10^{-6}\text{ pN}\cdot\text{s/nm}$. With $\langle x^2 \rangle = 51.425\text{ nm}^2$ and $f_c = 1517.9\text{ Hz}$:
   $$k_{\text{equip}} = \frac{4.114}{51.425} = 0.0800\text{ pN/nm}, \qquad k_{\text{PSD}} = 2\pi(8.3881 \times 10^{-6})(1517.9) = 0.0800\text{ pN/nm},$$
   with trap relaxation time $\tau_{\text{trap}} = (2\pi \times 1517.9)^{-1} = 0.1049\text{ ms}$. Agreement confirms clean calibration.
2. **MSD exponent:** 2D MSD rising from $0.40\ \mu\text{m}^2$ at $0.10\text{ s}$ to $1.60\ \mu\text{m}^2$ at $1.00\text{ s}$ yields $\alpha = \log_{10}(4.0) = 0.602$ (subdiffusive).
3. **FCS parameters:** With $w_{xy} = 0.240\ \mu\text{m}$, $G(0) = 0.200$ gives $\langle N \rangle = 5.0$ molecules, and $\tau_D = 0.360\text{ ms}$ gives $D = 0.240^2 / (4 \times 3.60 \times 10^{-4}) = 40.0\ \mu\text{m}^2/\text{s}$.

## 5. Model Breakdown, Experimental Confounders, and Boundaries

### Model Breakdown & Experimental Confounders
- **Drift, camera motion blur, and detector aliasing:** Low-frequency stage drift inflates $\langle x^2 \rangle$ (making $k_{\text{equip}} < k_{\text{PSD}}$), whereas long camera exposure times $t_{\text{exp}} \gtrsim \tau_{\text{trap}}$ low-pass filter fluctuations, shrinking $\langle x^2 \rangle$ and artificially overestimating $k_{\text{equip}}$; finite photodiode bandwidth and Nyquist aliasing distort high-$f$ PSD tails.
- **Faxén surface drag and laser heating:** Trapping within a few radii of a glass coverslip elevates $\gamma$ via Faxén's hydrodynamic wall correction, while near-infrared laser absorption heats local water by $1\text{–}3\text{ K}$, lowering viscosity $\eta(T)$ and shifting $f_c$ upward.
- **MSD static localization error and finite-track variance:** Additive position noise $+2 d \sigma_{\text{err}}^2$ artificially flattens short-lag MSD (mimicking subdiffusion $\alpha < 1$), while long-lag time averages suffer severe statistical correlation noise once $\tau > 0.1\,T_{\text{track}}$.
- **FCS triplet blinking, photobleaching, and optical saturation:** Microsecond triplet-state dark intervals add a fast exponential shoulder above $1/\langle N \rangle$, photobleaching artificially shortens apparent $\tau_D$, and high excitation power widens effective $w_{xy}$ beyond the diffraction-limited waist.

All parameters are synthetic teaching data with no instrument calibration procedure or clinical test claims.
