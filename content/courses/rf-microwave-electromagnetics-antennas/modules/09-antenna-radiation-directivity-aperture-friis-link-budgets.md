# Antenna Radiation Integrals, Directivity, Aperture Area & Friis Free-Space Link Budgets

## Learning aims

Up through Module 8, electromagnetic waves remained confined inside coaxial cables, PCB microstrips, hollow metallic waveguides, and closed cavities. An **antenna** is the reciprocal spatial impedance transformer that launches guided RF currents cleanly into unbounded free-space spherical waves—and reciprocally captures passing plane waves back into a $50\ \Omega$ receiver port! Yet antenna textbooks are full of misconceptions: students routinely wonder whether a high-gain parabolic dish "amplifies" RF power, or why the Friis free-space link equation drops as $1 / f^2$ even though empty vacuum absorbs zero RF energy! This module answers both questions rigorously from Maxwell's retarded magnetic vector potential: deriving far-field **radiation integrals** and the **Fraunhofer boundary** ($R_{\mathrm{ff}} = 2D^2 / \lambda$), relating **radiation resistance** ($R_r$), **ohmic efficiency** ($\eta_{\mathrm{rad}}$), **directivity** ($D$), and **gain** ($G$), proving the universal reciprocity identity connecting **effective capture aperture** to gain ($A_e = G \lambda^2 / (4\pi)$), evaluating **polarization loss factors**, and constructing exact **Friis free-space transmission budgets** alongside far-field Poynting electric fields.

## Retarded vector potential, far-field Fraunhofer zone, and directivity versus gain

Given a time-harmonic current density $\mathbf{J}(\mathbf{r}')$ distributed across an antenna structure of maximum linear dimension $D$, Maxwell's Helmholtz equation in Lorentz gauge yields the exact retarded magnetic vector potential $\mathbf{A}(\mathbf{r})$ at observation point $\mathbf{r}$:

$$
\mathbf{A}(\mathbf{r}) = \frac{\mu_0}{4\pi}\iiint_{V'} \mathbf{J}(\mathbf{r}')\,\frac{e^{-j k_0 |\mathbf{r} - \mathbf{r}'|}}{|\mathbf{r} - \mathbf{r}'|}\,dV', \qquad k_0 = \frac{2\pi}{\lambda}.
$$

In the **far-field (Fraunhofer) zone**, expanding $|\mathbf{r} - \mathbf{r}'| \approx r - \hat{\mathbf{r}} \cdot \mathbf{r}'$ keeps quadratic phase error across the entire aperture below $\pi / 8$ ($22.5^\circ$) whenever three simultaneous inequalities hold:

$$
R \ge R_{\mathrm{ff}} \equiv \frac{2\,D^2}{\lambda}, \qquad R \gg D, \qquad R \gg \lambda.
$$

Inside the Fraunhofer zone, radial field components vanish, $\mathbf{E}$ and $\mathbf{H}$ become mutually perpendicular transverse spherical waves satisfying $\mathbf{H} = (\hat{\mathbf{r}} \times \mathbf{E}) / \eta_0$ ($\eta_0 = 376.73\ \Omega$), and the time-averaged radial **Poynting power density** $S_r$ (in $\mathrm{W/m^2}$) falls off strictly as inverse-square distance $1 / R^2$:

$$
S_r(\theta, \phi) = \frac{E_{\mathrm{rms}}^2}{\eta_0} = \frac{|E_{\mathrm{peak}}|^2}{2\,\eta_0} \quad \implies \quad E_{\mathrm{rms}} = \sqrt{\eta_0\,S_r}.
$$

Define radiation intensity $U(\theta, \phi) = R^2 S_r(\theta, \phi)$ ($\mathrm{W/sr}$), which is strictly independent of range $R$. **Directivity $D$** is the ratio of peak radiation intensity to an ideal isotropic radiator emitting the same total radiated power $P_{\mathrm{rad}}$:

$$
D \equiv \frac{4\pi\,U_{\max}}{P_{\mathrm{rad}}} = \frac{4\pi}{\Omega_A}, \qquad \Omega_A = \iint_{4\pi} \frac{U(\theta, \phi)}{U_{\max}}\,d\Omega.
$$

Notice immediately that passive directivity NEVER creates energy out of nothing—it simply concentrates fixed radiated power into a narrower beam solid angle $\Omega_A = 4\pi / D$! Canonical linear directivities include the electrically short **Hertzian dipole** ($L \ll \lambda$, $D = 1.50$ or $1.76\ \mathrm{dBi}$), the resonant **half-wave dipole** ($L = \lambda / 2$, $D = 1.64$ or $2.15\ \mathrm{dBi}$, input impedance $Z_{\mathrm{in}} \approx 73.1 + j42.5\ \Omega$), and uniformly illuminated large circular parabolic dishes ($D \approx \eta_{\mathrm{ap}}(\pi D_{\mathrm{dish}} / \lambda)^2$).

Because real antennas carry finite copper and feed ohmic resistance $R_{\mathrm{loss}}$ in series with **radiation resistance** $R_r$, **radiation efficiency $\eta_{\mathrm{rad}}$** and **antenna gain $G$** obey:

$$
\eta_{\mathrm{rad}} = \frac{R_r}{R_r + R_{\mathrm{loss}}}, \qquad G = \eta_{\mathrm{rad}}\,D.
$$

Now examine why **electrically small wire antennas** ($L \ll \lambda / 10$) are famously inefficient and narrowband: for a short uniform-current dipole, radiation resistance collapses quadratically as $R_r \approx 20\pi^2 (L/\lambda)^2$ (e.g., only $0.20\ \Omega$ at $L = \lambda / 30$!), allowing tiny conductor ohmic resistances to eat most of the input power while huge stored reactive near-field energy forces high radiation $Q$ (the **Chu–Harrington fundamental limit**).

## Derivation: effective capture aperture, Friis free-space link equation, and polarization loss

### 1. Universal aperture-to-gain identity ($A_e = G \lambda^2 / (4\pi)$)

By **Lorentz reciprocity** (and thermodynamic equilibrium of an antenna inside a blackbody cavity), every passive antenna shares the EXACT same directional gain pattern in transmit and receive modes, AND its ratio of **effective capture aperture $A_e$** (the area over which an incident plane wave's Poynting flux equals available received port power $P_r = S_r A_e$) to linear gain $G$ is a universal wavelength constant independent of antenna geometry:

$$
\frac{A_e(\theta, \phi)}{G(\theta, \phi)} = \frac{\lambda^2}{4\pi} \quad \implies \quad A_e = \frac{G\,\lambda^2}{4\pi}.
$$

Verify this startling fact: even a razor-thin half-wave dipole wire with almost zero physical cross-sectional area captures energy over an effective electromagnetic aperture of $A_e = 1.64\,\lambda^2 / (4\pi) = 0.130\,\lambda^2$!

### 2. Friis free-space transmission equation and the $1/f^2$ myth

Place a transmit antenna of gain $G_t$ radiating accepted power $P_t$ at range $R \ge R_{\mathrm{ff}}$ from a polarization-matched receive antenna of gain $G_r$ and effective aperture $A_e = G_r \lambda^2 / (4\pi)$. The transmitter establishes **Effective Isotropic Radiated Power** $\mathrm{EIRP} = P_t G_t$, creating incident power density $S_r = P_t G_t / (4\pi R^2)$ at range $R$. Multiplying $S_r$ by the receive capture area $A_e$ yields the celebrated **Friis free-space transmission equation**:

$$
S_r = \frac{P_t\,G_t}{4\pi\,R^2}, \qquad P_r = S_r\,A_e = P_t\,G_t\,G_r\left(\frac{\lambda}{4\pi\,R}\right)^2.
$$

Look closely at the factor $(\lambda / (4\pi R))^2 = (c / (4\pi f R))^2$ (the reciprocal of **Free-Space Path Loss**, $\mathrm{FSPL} = (4\pi R / \lambda)^2$)! **Empty vacuum does NOT absorb higher frequencies!** Why does $P_r$ drop $4\times$ when frequency $f$ doubles at fixed $G_t$ and $G_r$? Because holding receive gain $G_r$ fixed forces the receive antenna's effective capture area $A_e = G_r \lambda^2 / (4\pi)$ to shrink $4\times$! Conversely, if you hold **physical dish areas** $A_{e,t}$ and $A_{e,r}$ constant ($G_t = 4\pi A_{e,t}/\lambda^2$, $G_r = 4\pi A_{e,r}/\lambda^2$), substituting into Friis gives $P_r = P_t A_{e,t} A_{e,r} / (\lambda R)^2 \propto f^2$—higher carrier frequencies actually deliver *more* received power between fixed-size dishes because the transmit beam narrows quadratically!

### 3. Polarization Loss Factor ($\mathrm{PLF}$)

Electromagnetic waves carry vector polarization (linear horizontal/vertical or right/left-hand circular). When incident electric field unit polarization vector $\hat{\boldsymbol{\rho}}_w$ meets a receive antenna polarized along $\hat{\boldsymbol{\rho}}_a$, available power is multiplied by $\mathrm{PLF} = |\hat{\boldsymbol{\rho}}_w \cdot \hat{\boldsymbol{\rho}}_a^*|^2$:
- Co-polarized antennas: $\mathrm{PLF} = 1.00$ ($0\ \mathrm{dB}$ loss).
- Orthogonal linear antennas ($90^\circ$ rotation) or opposite-handed circular polarizations (RHCP vs. LHCP): $\mathrm{PLF} = 0.00$ (total signal extinction!).
- Linear antenna receiving a circularly polarized wave (or vice versa): $\mathrm{PLF} = 0.50$ ($-3.01\ \mathrm{dB}$ loss, invariant to linear rotation angle—widely exploited in mobile telemetry!).

## Fully worked example

Evaluate dipole radiation efficiency, Fraunhofer far-field distance, effective capture aperture, Friis link power, inverse-square power density, and far-field electric field strength ($c = 2.99792458 \times 10^8\ \mathrm{m/s}$, $\eta_0 = 376.73\ \Omega$).

1. **Half-wave dipole radiation efficiency ($R_r = 73.1\ \Omega$, $R_{\mathrm{loss}} = 16.9\ \Omega$):**

$$
\eta_{\mathrm{rad}} = 100\,\frac{73.1}{73.1 + 16.9} = 100\,\frac{73.1}{90.0} = 81.22\%.
$$

   With $D = 1.64$, realized antenna gain is $G = 0.8122 \times 1.64 = 1.332$ ($1.25\ \mathrm{dBi}$).

2. **Fraunhofer far-field boundary for a $D = 1.20\ \mathrm{m}$ S-band dish at $f = 3{,}000{,}000\ \mathrm{kHz}$ ($\lambda = 0.099931\ \mathrm{m}$):**

$$
R_{\mathrm{ff}} = \frac{2\,D^2}{\lambda} = \frac{2\,(1.20)^2}{0.099931} = 28.82\ \mathrm{m}.
$$

   Pattern measurements closer than $28.8\ \mathrm{m}$ suffer Fresnel near-field phase distortion (raising apparent sidelobes and filling pattern nulls!).

3. **S-band receive effective aperture ($f = 3{,}000{,}000\ \mathrm{kHz}$, $\lambda = 9.9931\ \mathrm{cm}$, $G_r = 12.0$ vs. $20.0$):**

$$
A_e = \frac{12.0\,(9.9931\ \mathrm{cm})^2}{4\pi} = \frac{1198.3}{12.5664} = 95.36\ \mathrm{cm^2}.
$$

   *(Upgrading antenna gain to $G_r = 20.0$ expands capture area proportionally to $(20/12) \times 95.36 = 158.9\ \mathrm{cm^2}$.)*

4. **Open-range Friis received power ($R = 100.0\ \mathrm{m}$, $P_t = 10.0\ \mathrm{W}$, $G_t = 10.0$, $G_r = 10.0$, $\lambda = 0.099931\ \mathrm{m}$):**

$$
\frac{\lambda}{4\pi\,R} = \frac{0.099931}{1256.64} = 7.9523 \times 10^{-5}, \qquad P_r = (10.0)(10.0)(10.0)(7.9523 \times 10^{-5})^2 = 6.324 \times 10^{-6}\ \mathrm{W} = 6.324\ \mu\mathrm{J/s}.
$$

5. **Inverse-square power density graph and far-field $E_{\mathrm{rms}}$:**
   - With $\mathrm{EIRP} = 502.65\ \mathrm{W}$ ($4\pi \times 40\ \mathrm{W}$), $S_r = 40.0 / R_{\mathrm{km}}^2\ \mu\mathrm{W/m^2}$, dropping cleanly as $40.0 \to 10.0 \to 2.50\ \mu\mathrm{W/m^2}$ across $R = 1.0, 2.0, 4.0\ \mathrm{km}$.
   - At $S_r = 1.00\ \mu\mathrm{J/(s\cdot m^2)} = 1.00 \times 10^{-6}\ \mathrm{W/m^2}$, the RMS electric field is:

$$
E_{\mathrm{rms}} = \sqrt{(376.73)\,(1.00 \times 10^{-6})} = 0.01941\ \mathrm{V/m} = 19.41\ \mathrm{mV/m}.
$$

## Regimes, assumptions, and non-regulatory scope boundaries

The Friis free-space equation assumes unobstructed line-of-sight propagation in vacuum with zero ground reflection multipath, zero diffraction, zero rain or oxygen/water-vapor absorption (which spikes at $22\ \mathrm{GHz}$ and $60\ \mathrm{GHz}$), and matched feed ports (mismatch adds factor $(1 - |\Gamma_t|^2)(1 - |\Gamma_r|^2)$). All antenna ranges and link budgets in this personal hobby and learning open-source STEM module are `synthetic-original` AI-assisted educational models (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no FCC/ITU RF transmitter authorization, OET-65/ICNIRP RF exposure safety clearance, medical-MRI SAR approval, CISPR/MIL-STD EMC certification, PE design stamp, university academic credit, or HR credentialing**.
