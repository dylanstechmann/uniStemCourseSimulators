# Microwave Cavity Resonators, Unloaded/Loaded Q, Coupling & NMR/MRI RF Coil & Plasma Coupler Principles

## Learning aims

Short-circuit both ends of a metallic waveguide section separated by an integer multiple of half a guide wavelength ($\ell = p\lambda_g / 2$), and traveling waves trap themselves into a standing-wave **microwave cavity resonator** capable of achieving unloaded quality factors $Q_0$ from $3{,}000$ (room-temperature copper) to $10^{10}$ (superconducting niobium accelerator cavities)! At lower RF frequencies ($10$–$500\ \mathrm{MHz}$), the same resonant field-storage physics governs **NMR and MRI RF transmit/receive coils** (tuned to the proton Larmor frequency $f_L = (\gamma/2\pi) B_0$) and **inductively coupled plasma (ICP) RF couplers** ($13.56\ \mathrm{MHz}$). Connecting ANY resonator to an external $50\ \Omega$ feedline via a coupling iris, loop, or tap capacitor loads its internal storage with external circuit dissipation, lowering quality factor from $Q_0$ to **loaded $Q_L = Q_0 / (1 + \beta_c)$**, widening its 3 dB bandwidth $\Delta f = f_0 / Q_L$, and creating a classic Smith-chart diagnostic puzzle where undercoupling ($\beta_c < 1$) and overcoupling ($\beta_c > 1$) produce identical scalar $|\Gamma_0|$! This module derives **unloaded, external, and loaded $Q$**, **critical coupling** ($\beta_c = 1$), **energy ring-down time** ($\tau_E$), **Smith-chart phase encirclement**, **proton Larmor tuning and sample-loading coil efficiency**, and **dynamic RF plasma coupler detuning**.

## Resonant cavity modes, quality factors, and external coupling

Close a rectangular waveguide of dimensions $(a, b)$ with metal end walls at $z = 0$ and $z = d$. Standing waves along all three axes quantize the resonant frequency of any $\mathrm{TE}_{mnp}$ or $\mathrm{TM}_{mnp}$ cavity mode inside an air-filled cavity:

$$
f_{mnp} = \frac{c}{2}\sqrt{\left(\frac{m}{a}\right)^2 + \left(\frac{n}{b}\right)^2 + \left(\frac{p}{d}\right)^2}.
$$

For $a > d > b$, the lowest-frequency mode is **$\mathrm{TE}_{101}$**. Near an isolated resonance $\omega_0 = 2\pi f_0$, energy oscillates twice per cycle between stored electric energy $W_e$ and stored magnetic energy $W_m$ ($W_e = W_m = W_{\mathrm{stored}}/2$ at exact resonance). The resonator's intrinsic **unloaded quality factor $Q_0$** measures stored electromagnetic energy per radian divided by total internal power dissipated in metallic walls and dielectric filling ($P_0 = P_{\mathrm{wall}} + P_{\mathrm{diel}}$):

$$
Q_0 \equiv \omega_0\,\frac{W_{\mathrm{stored}}}{P_0}, \qquad \frac{1}{Q_0} = \frac{1}{Q_c} + \frac{1}{Q_d} = \frac{1}{Q_c} + \tan\delta.
$$

Because $W_{\mathrm{stored}}$ scales with cavity volume $V$ while wall loss $P_{\mathrm{wall}}$ scales with surface area $S$ times skin-depth resistance $R_s$, metallic cavities follow the scaling law $Q_c \sim V / (S\,\delta_s)$—which is why bulky 3D metal cavities achieve $Q_0 \sim 4000$–$20{,}000$, far surpassing planar microstrip resonators ($Q_0 \sim 100$–$300$).

## Derivation: loaded $Q_L$, coupling coefficient $\beta_c$, Smith-chart phase encirclement, and RF coil efficiency

### 1. External coupling $\beta_c$, loaded $Q_L$, bandwidth, and ring-down time

Coupling a one-port cavity to a $Z_0$ feedline through an iris or inductive loop introduces external power radiation $P_e$ into the matched feedline, defining **external quality factor $Q_e = \omega_0 W_{\mathrm{stored}} / P_e$** and dimensionless **coupling coefficient $\beta_c$**:

$$
\beta_c \equiv \frac{Q_0}{Q_e} = \frac{P_e}{P_0}.
$$

Because total power loss is $P_{\mathrm{tot}} = P_0 + P_e$, inverse quality factors add directly (parallel dissipation channels!), yielding **loaded quality factor $Q_L$**, half-power ($3\ \mathrm{dB}$) bandwidth $\Delta f$, and exponential stored-energy ring-down time constant $\tau_E$ after shutting off drive power ($W(t) = W_0 e^{-t/\tau_E}$):

$$
\frac{1}{Q_L} = \frac{1}{Q_0} + \frac{1}{Q_e} = \frac{1 + \beta_c}{Q_0} \implies Q_L = \frac{Q_0}{1 + \beta_c}, \qquad \Delta f = \frac{f_0}{Q_L}, \qquad \tau_E = \frac{Q_L}{\omega_0} = \frac{1}{2\pi\,\Delta f}.
$$

Notice the exact time–frequency trade-off $\Delta f \cdot \tau_E = 1/(2\pi)$: doubling $Q_L$ traps resonant fields twice as long while slicing passband bandwidth in half!

### 2. Critical coupling and why scalar $|\Gamma_0|$ hides overcoupling vs. undercoupling

At the detuned-short reference plane, a one-port resonator near $\omega_0$ behaves as a normalized parallel RLC admittance $y(\omega) = \frac{1}{\beta_c}\left(1 + j\,2 Q_0 \frac{\omega - \omega_0}{\omega_0}\right)$. Evaluating exact resonance ($\omega = \omega_0$, $y_0 = 1 / \beta_c$, $z_0 = \beta_c$) yields the on-resonance reflection coefficient:

$$
\Gamma_0 = \frac{\beta_c - 1}{\beta_c + 1}, \qquad |\Gamma_0| = \frac{|\beta_c - 1|}{\beta_c + 1}.
$$

Three distinct coupling regimes emerge immediately:
1. **Critical coupling ($\beta_c = 1$):** $Q_e = Q_0$, $\Gamma_0 = 0$ (exact $50\ \Omega$ match, $100\%$ power transferred into the cavity!), and $Q_L = Q_0 / 2$.
2. **Undercoupling ($0 < \beta_c < 1$):** $\Gamma_0 < 0$ (negative real). On the detuned-short Smith chart, the circular resonance locus stays **strictly outside the chart origin** ($\Gamma = 0$), and reflection phase swings less than $180^\circ$ before snapping back!
3. **Overcoupling ($\beta_c > 1$):** $\Gamma_0 > 0$ (positive real). The resonance circle **encloses the Smith chart origin**, so reflection phase sweeps a full **$360^\circ$** across resonance!

Pause to verify an essential VNA metrology lesson: $\beta_c = 2.00$ and $\beta_c = 0.500$ BOTH give $|\Gamma_0| = 1/3 = 0.3333$ ($\mathrm{RL} = 9.54\ \mathrm{dB}$)! Looking at a scalar return-loss trace alone NEVER distinguishes overcoupling from undercoupling—you MUST inspect complex phase encirclement on the Smith chart!

### 3. NMR/MRI RF coils (Larmor tuning, sample-loading $Q$, $B_1^+$ reciprocity) and plasma couplers

In Nuclear Magnetic Resonance (NMR) and Magnetic Resonance Imaging (MRI), a resonant RF coil (solenoid, saddle, surface loop, or multi-rung birdcage resonator) generates a transverse circularly polarized magnetic field $B_1^+$ oscillating at the nuclear **Larmor precession frequency**:

$$
f_L = \left(\frac{\gamma}{2\pi}\right)\,B_0, \qquad \left(\frac{\gamma}{2\pi}\right)_{^1\mathrm{H}} = 42{,}577.48\ \mathrm{kHz/T}\ (42.577\ \mathrm{MHz/T}).
$$

During reception, tiny nuclear magnetization induces microvolt EMF in the same coil while total thermal noise stems from coil copper resistance $R_{\mathrm{coil}}$ plus conductive sample eddy-current loading $R_{\mathrm{sample}}$ ($R_{\mathrm{tot}} = R_{\mathrm{coil}} + R_{\mathrm{sample}}$). By **Lorentz reciprocity**, receive signal-to-noise ratio scales directly with transmit magnetic efficiency $B_1^+ / \sqrt{P}$—meaning maximizing $B_1^+$ per square-root watt simultaneously maximizes receive SNR! Measuring unloaded $Q$ empty ($Q_{\mathrm{empty}} = \omega_L L / R_{\mathrm{coil}}$) versus loaded with a conductive phantom ($Q_{\mathrm{sample}} = \omega_L L / (R_{\mathrm{coil}} + R_{\mathrm{sample}})$) quantifies the exact **sample-loading power coupling fraction**:

$$
\frac{Q_{\mathrm{empty}}}{Q_{\mathrm{sample}}} = \frac{R_{\mathrm{coil}} + R_{\mathrm{sample}}}{R_{\mathrm{coil}}} \quad \implies \quad \eta_{\mathrm{sample}} = \frac{R_{\mathrm{sample}}}{R_{\mathrm{coil}} + R_{\mathrm{sample}}} = 1 - \frac{Q_{\mathrm{sample}}}{Q_{\mathrm{empty}}}.
$$

In clinical/research RF coils, engineers want **sample-noise dominance** ($Q_{\mathrm{empty}} / Q_{\mathrm{sample}} \ge 4$, i.e., $\eta_{\mathrm{sample}} \ge 75\%$) so copper coil thermal noise contributes minimally to the noise floor! By exact analogy, an **inductively coupled plasma (ICP) RF coupler** at $13.56\ \mathrm{MHz}$ drives eddy currents inside a glowing discharge—but unlike a static phantom, plasma ignition abruptly increases series load resistance and lowers effective coil inductance via plasma diamagnetism, forcing fast automated motorized vacuum-capacitor L-networks (Module 4) to track dynamic impedance shifts!

## Fully worked example

Evaluate cavity loaded $Q_L$, S-band passband width, overcoupled reflection, proton MRI Larmor resonance, and coil sample-loading efficiency.

1. **S-band cavity loaded $Q_L$ and bandwidth ($f_0 = 3{,}000{,}000\ \mathrm{kHz}$, $Q_0 = 4000$):**
   - Critical coupling ($\beta_c = 1.00$):

$$
Q_L = \frac{4000}{1 + 1.00} = 2000, \qquad \Delta f = \frac{3{,}000{,}000\ \mathrm{kHz}}{2000} = 1500\ \mathrm{kHz}\ (1.50\ \mathrm{MHz}).
$$

   - *(Compare overcoupling $\beta_c = 3.00$: $Q_L = 4000 / 4.00 = 1000$, doubling passband width to $\Delta f = 3000\ \mathrm{kHz}$ while halving energy ring-down time $\tau_E$.)*

2. **Overcoupled on-resonance reflection magnitude ($\beta_c = 2.00$):**

$$
|\Gamma_0| = \frac{|2.00 - 1.00|}{2.00 + 1.00} = \frac{1}{3} = 0.3333 \qquad (\mathrm{VSWR} = 2.00).
$$

   On a VNA Smith chart, its impedance circle encloses the origin ($\Gamma = 0$) with a $360^\circ$ phase swing, cleanly separating it from undercoupled $\beta_c = 0.50$.

3. **Proton ($^1\mathrm{H}$) Larmor tuning in a $B_0 = 1.50\ \mathrm{T}$ magnet:**

$$
f_L = 42{,}577.48\ \mathrm{kHz/T} \times 1.50\ \mathrm{T} = 63{,}866\ \mathrm{kHz}\ (63.87\ \mathrm{MHz}).
$$

   *(At $3.00\ \mathrm{T}$, Larmor frequency doubles to $127.73\ \mathrm{MHz}$, where human-scale wavelengths shrink inside high-permittivity tissue and standing-wave $B_1^+$ inhomogeneity becomes significant.)*

4. **NMR/MRI RF coil sample-loading power fraction ($Q_{\mathrm{empty}} = 300$, $Q_{\mathrm{sample}} = 75.0$):**

$$
\eta_{\mathrm{sample}} = 100\left(1 - \frac{75.0}{300}\right) = 75.0\%.
$$

   Three-quarters of RF loss occurs in the sample rather than coil copper, confirming efficient sample-dominated coupling.

## Regimes, assumptions, and non-regulatory scope boundaries

High-power cavity resonators and NMR/MRI RF coils store large reactive energies that multiply peak electric fields by $\sqrt{Q_L}$ across tuning capacitors and coupling gaps, risking dielectric breakdown or localized tissue RF heating (**Specific Absorption Rate, SAR**). Real human-subject MRI coils require full 3D heterogeneous electromagnetic + bio-heat thermal validation and hardware power-monitoring interlocks under **IEC 60601-2-33** and **FDA** medical-device governance—strictly outside this course! All cavity, RF coil, and plasma-coupler calculations in this personal hobby and learning open-source STEM module are `synthetic-original` AI-assisted educational models (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no medical-MRI SAR safety clearance, FDA/IEC 60601 approval, FCC/ITU RF transmitter authorization, CISPR/MIL-STD EMC certification, PE design stamp, university academic credit, or HR credentialing**.
