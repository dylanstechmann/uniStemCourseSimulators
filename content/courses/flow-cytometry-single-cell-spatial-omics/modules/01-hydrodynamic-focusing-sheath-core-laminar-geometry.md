# Hydrodynamic Focusing, Sheath-Core Laminar Geometry & Transit-Time Width

## Learning aims

Quantitative flow cytometry achieves reproducible single-cell fluorescence and light-scattering metrology at rates exceeding $10^{4}\ \mathrm{events/s}$ only because every cell is guided along nearly the exact same streamline through the center of a tightly focused laser waist. If suspended cells wandered randomly across a $200\ \mu\mathrm{m}$ quartz flow cell, two biochemically identical lymphocytes would encounter vastly different laser irradiances, spend different residence times inside the illumination beam, and register completely different integrated pulse areas. Hydrodynamic focusing solves this optical uniformity challenge through laminar coaxial fluid mechanics: a pressurized sample suspension injected through a narrow axial needle is enveloped and radially compressed by a fast-moving concentric sheath buffer (typically buffered isotonic saline) inside a tapered conical nozzle feeding the interrogation cuvette.

This opening module derives the continuum fluid mechanics governing cytometer fluidics from first principles: the Hagen–Poiseuille parabolic velocity profile in circular ducts, the dimensionless Reynolds number verifying strictly laminar non-mixing flow, the exact analytical core-stream radius $r_c$ as a function of the sample-to-total volumetric flow ratio $Q_s / Q_{\mathrm{tot}}$, centerline transit-time pulse width $\Delta t$ across a focused laser beam waist, and wall shear stress $\tau_w$ experienced near nozzle constrictions. Understanding these scaling laws exposes why cranking up sample differential pressure to finish an acquisition faster inevitably widens the core diameter, increases velocity dispersion across the core edge, inflates fluorescence coefficients of variation (CVs), and elevates optical coincidence.

Every flow geometry, pressure regime, and numerical benchmark in this reading is a `synthetic-original` computational teaching model authored for a personal hobby and learning open-source STEM project developed with substantial AI assistance. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical: it provides zero clinical hematology or diagnostic immunophenotyping workflows, zero human-subject diagnostic protocols, zero wet-lab instrument maintenance or biosafety SOPs, and zero CLIA, CAP, FDA, IVD, IRB, or academic credentialing claims.

## Coaxial laminar fluidics and why non-mixing sheath compression works

At the sub-millimeter length scales of a flow-cell cuvette ($D \approx 150\text{–}250\ \mu\mathrm{m}$) and aqueous physiological buffer viscosity ($\mu \approx 1.00 \times 10^{-3}\ \mathrm{Pa\cdot s}$, density $\rho \approx 1000\ \mathrm{kg/m^3}$), viscous momentum diffusion dampens eddies across the channel radius faster than convective inertia can amplify perturbations. The dimensionless **Reynolds number**,

$$
\mathrm{Re} = \frac{\rho\,\bar{v}\,D}{\mu},
$$

quantifies the ratio of inertial to viscous forces using mean axial velocity $\bar{v} = Q_{\mathrm{tot}} / (\pi R^2)$ and inner channel diameter $D = 2R$. In smooth circular pipes, steady flow remains strictly laminar below the classic transition threshold $\mathrm{Re} \approx 2300$, and cytometer cuvettes normally operate near $\mathrm{Re} \approx 500\text{–}1500$.

Because convective mixing vanishes in steady laminar flow and molecular or cellular Brownian diffusion across tens of micrometers takes seconds—orders of magnitude longer than the millisecond transit through the cuvette—the sample fluid remains confined inside a sharply bounded cylindrical core of radius $r_c$ centered on the channel axis ($r = 0$). Increasing the differential pressure between the sample tube and sheath reservoir raises $Q_s$ while holding sheath pressure nearly fixed. Rather than accelerating the centerline speed dramatically, raising $Q_s$ pushes the coaxial core boundary outward to a larger $r_c$, admitting cells into off-axis streamlines where both local flow velocity and transverse Gaussian laser intensity drop below centerline values.

## Derivation: Poiseuille velocity, exact core radius, transit pulse width & wall shear stress

### 1. Fully developed Hagen–Poiseuille velocity profile

Consider steady, axisymmetric, incompressible Newtonian flow through a straight cylindrical interrogation channel of inner radius $R$ driven by a constant axial pressure gradient $dp/dz < 0$. Balancing pressure forces against viscous shear stress on a fluid cylinder of radius $r$ gives the Stokes momentum equation:

$$
\frac{1}{r}\frac{d}{dr}\!\left(r \mu \frac{dv_z}{dr}\right) = \frac{dp}{dz}.
$$

Integrating twice with finite centerline velocity ($dv_z/dr = 0$ at $r = 0$) and the no-slip wall condition ($v_z(R) = 0$) yields the parabolic Hagen–Poiseuille profile:

$$
v(r) = v_{\max}\!\left(1 - \frac{r^2}{R^2}\right), \qquad v_{\max} = -\frac{R^2}{4\mu}\frac{dp}{dz}.
$$

Integrating $v(r)$ across the circular cross section $A = \pi R^2$ produces total volumetric flow rate $Q_{\mathrm{tot}}$:

$$
Q_{\mathrm{tot}} = \int_0^R 2\pi r\,v_{\max}\!\left(1 - \frac{r^2}{R^2}\right)dr = \frac{1}{2}\pi R^2 v_{\max} = A\,\bar{v}.
$$

Consequently, for fully developed circular Poiseuille flow, the centerline interrogation speed is exactly twice the area-averaged velocity:

$$
\bar{v} = \frac{Q_{\mathrm{tot}}}{\pi R^2}, \qquad v_{\max} = 2\bar{v} = \frac{2 Q_{\mathrm{tot}}}{\pi R^2}.
$$

### 2. Exact sheath-core radius from volumetric flux conservation

Because the sample stream occupies $0 \le r \le r_c$ without turbulent mixing into the surrounding sheath, conservation of volumetric flow rate demands that the integral of $v(r)$ from $r = 0$ to $r = r_c$ equals $Q_s$:

$$
Q_s = \int_0^{r_c} 2\pi r\,v_{\max}\!\left(1 - \frac{r^2}{R^2}\right)dr = 2\pi v_{\max}\!\left(\frac{r_c^2}{2} - \frac{r_c^4}{4 R^2}\right).
$$

Substituting $Q_{\mathrm{tot}} = \frac{1}{2}\pi R^2 v_{\max}$ isolates the dimensionless flow ratio $f_Q = Q_s / Q_{\mathrm{tot}}$ as a quadratic equation in $(r_c / R)^2$:

$$
f_Q = \frac{Q_s}{Q_{\mathrm{tot}}} = 2\left(\frac{r_c}{R}\right)^2 - \left(\frac{r_c}{R}\right)^4 \implies \left(\frac{r_c}{R}\right)^4 - 2\left(\frac{r_c}{R}\right)^2 + f_Q = 0.
$$

Selecting the physical branch $0 \le r_c / R \le 1$ yields the **exact coaxial core radius** for fully developed circular flow:

$$
r_c = R\sqrt{1 - \sqrt{1 - \frac{Q_s}{Q_{\mathrm{tot}}}}}.
$$

Expanding $\sqrt{1 - f_Q} \approx 1 - \frac{1}{2}f_Q - \frac{1}{8}f_Q^2$ for small sample-to-total ratios ($f_Q \ll 1$) gives the classic cytometer scaling law $r_c \approx R\sqrt{Q_s / (2 Q_{\mathrm{tot}})}$, proving that quadrupling the sample flow rate roughly doubles the core diameter and expands the illuminated cross-sectional area fourfold. Note the factor of $2$ inside the denominator: because the core rides near the fast Poiseuille centerline ($v \approx 2\bar{v}$), the same volumetric flux fits inside half the area it would occupy in uniform plug flow!

### 3. Laser transit-time pulse width and wall shear stress

When a spherical cell of diameter $d_{\mathrm{cell}}$ traveling at local axial velocity $v(r)$ crosses a focused laser beam whose vertical intensity waist spans height $w_b$, the optical pulse begins as the leading cell membrane enters the beam edge and ends as the trailing membrane exits. The characteristic optical **transit-time pulse width** is therefore:

$$
\Delta t(r) = \frac{w_b + d_{\mathrm{cell}}}{v(r)}.
$$

At the core edge $r = r_c$, velocity drops to $v(r_c) = v_{\max}[1 - (r_c/R)^2]$, elongating transit time by the inverse factor $[1 - (r_c/R)^2]^{-1}$. Meanwhile, the **wall shear stress** at $r = R$ (relevant when estimating hydrodynamic stress inside narrow sorter nozzles or sample injection capillaries) follows directly from the radial velocity gradient:

$$
\tau_w = -\mu\left.\frac{dv}{dr}\right|_{r=R} = \frac{2\mu v_{\max}}{R} = \frac{4\mu Q_{\mathrm{tot}}}{\pi R^3}.
$$

Notice the cubic radius sensitivity $\tau_w \propto R^{-3}$ at fixed flow rate: shrinking a circular nozzle radius by half raises wall shear stress eightfold, a central engineering constraint when sorting fragile large mammalian cells or organoid progenitors.

## Fully worked example

Evaluate five coupled fluidic benchmarks for a synthetic cylindrical quartz interrogation channel of inner diameter $D = 200.0\ \mu\mathrm{m}$ ($R = 100.0\ \mu\mathrm{m} = 1.000 \times 10^{-4}\ \mathrm{m}$) operating with aqueous isotonic sheath ($\rho = 1000\ \mathrm{kg/m^3}$, $\mu = 0.00100\ \mathrm{Pa\cdot s}$) at total flow rate $Q_{\mathrm{tot}} = 10.0\ \mathrm{mL/min}$ ($1.66667 \times 10^{-7}\ \mathrm{m^3/s}$):

1. **Mean velocity $\bar{v}$, centerline speed $v_{\max}$, and Reynolds number $\mathrm{Re}$:**
   Cross-sectional area equals $A = \pi R^2 = \pi (1.000 \times 10^{-4}\ \mathrm{m})^2 = 3.14159 \times 10^{-8}\ \mathrm{m^2}$. Hence:
   $$
   \bar{v} = \frac{1.66667 \times 10^{-7}\ \mathrm{m^3/s}}{3.14159 \times 10^{-8}\ \mathrm{m^2}} = 5.3052\ \mathrm{m/s}, \qquad v_{\max} = 2\bar{v} = 10.610\ \mathrm{m/s}.
   $$
   Checking laminarity:
   $$
   \mathrm{Re} = \frac{(1000)(5.3052)(2.000 \times 10^{-4})}{0.00100} = 1061.0,
   $$
   confirming strictly laminar non-turbulent flow ($\mathrm{Re} < 2300$).

2. **Exact core radius at low sample rate ($Q_s = 60.0\ \mu\mathrm{L/min}$) vs. high sample rate ($Q_s = 240.0\ \mu\mathrm{L/min}$):**
   At $Q_s = 60.0\ \mu\mathrm{L/min} = 0.0600\ \mathrm{mL/min}$, the flow ratio is $f_Q = 0.0600 / 10.0 = 0.00600$:
   $$
   r_c = 100.0\ \mu\mathrm{m}\,\sqrt{1 - \sqrt{1 - 0.00600}} = 100.0\sqrt{0.0030045} = 5.4813\ \mu\mathrm{m},
   $$
   giving a tight $10.96\ \mu\mathrm{m}$ core diameter that forces single-file alignment of $10\ \mu\mathrm{m}$ lymphocytes! Boosting sample flow fourfold to $Q_s = 240.0\ \mu\mathrm{L/min}$ ($f_Q = 0.0240$) widens the core radius to:
   $$
   r_c = 100.0\ \mu\mathrm{m}\,\sqrt{1 - \sqrt{1 - 0.0240}} = 100.0\sqrt{0.012073} = 10.988\ \mu\mathrm{m},
   $$
   allowing two cells to travel abreast across a $22.0\ \mu\mathrm{m}$ core and broadening fluorescence CVs.

3. **Optical transit-time pulse width ($\Delta t$):**
   For a $d_{\mathrm{cell}} = 10.0\ \mu\mathrm{m}$ lymphocyte crossing a $w_b = 15.0\ \mu\mathrm{m}$ beam waist at $v_{\max} = 10.0\ \mathrm{m/s}$ ($10.0\ \mu\mathrm{m/\mu s}$):
   $$
   \Delta t = \frac{15.0\ \mu\mathrm{m} + 10.0\ \mu\mathrm{m}}{10.0\ \mu\mathrm{m/\mu s}} = 2.500\ \mu\mathrm{s}.
   $$

4. **Nozzle wall shear stress ($\tau_w$):**
   At $Q_{\mathrm{tot}} = 1.66667 \times 10^{-7}\ \mathrm{m^3/s}$ and $R = 1.000 \times 10^{-4}\ \mathrm{m}$:
   $$
   \tau_w = \frac{4(0.00100)(1.66667 \times 10^{-7})}{\pi (1.000 \times 10^{-4})^3} = 212.21\ \mathrm{Pa}.
   $$

5. **Off-axis velocity drop at widened core edge ($r_c = 20.0\ \mu\mathrm{m}$, $R = 100.0\ \mu\mathrm{m}$):**
   $$
   \frac{v(r_c)}{v_{\max}} = 1 - \left(\frac{20.0}{100.0}\right)^2 = 1 - 0.0400 = 0.9600\ (96.00\%),
   $$
   meaning a cell drifting to the edge of a $40\ \mu\mathrm{m}$ core moves $4.0\%$ slower than a centerline cell, stretching its pulse width and simultaneously sampling the wings of the Gaussian laser beam.

## Regimes and model breakdown

The idealized circular Hagen–Poiseuille core model provides tight quantitative guidance, yet real flow-cytometry fluidics deviate in four well-characterized regimes:

- **Developing entrance flow in short square cuvettes:** Many modern analyzers use square ($180 \times 180\ \mu\mathrm{m}$ or $250 \times 250\ \mu\mathrm{m}$) quartz cuvettes located only millimeters downstream of the conical contraction. Because the hydrodynamic entrance length $L_e \approx 0.05\,\mathrm{Re}\,D$ reaches $\sim 10\ \mathrm{mm}$ at $\mathrm{Re} = 1000$, the actual interrogation velocity profile is flatter (blunted plug-like boundary layer) than fully developed Poiseuille flow, reducing the centerline-to-mean speed ratio below $2.0$ and shifting core diameter slightly above the parabolic prediction.
- **Finite-particle inertial migration (Segrè–Silberberg and shear-induced lift):** When cell diameter $d_{\mathrm{cell}}$ is not negligible compared with core diameter $2 r_c$, velocity-gradient shear lift and wall-repulsion lift alter radial equilibrium positions and rotate nonspherical cells (erythrocytes, rod-shaped bacteria, sperm heads), introducing orientation-dependent scatter and fluorescence variance.
- **Clogged tubing, trapped microbubbles, and pulsatile pressure drift:** Even a microscopic air bubble trapped inside the fluidic manifold introduces compliance oscillations that perturb $Q_s / Q_{\mathrm{tot}}$ and $v_{\max}$ on millisecond timescales—creating characteristic intermittent dropouts visible on a Time-versus-Fluorescence QC plot.
- **Acoustic focusing hybrid architectures:** Ultrasonic standing-wave acoustic cytometers apply radiation force toward the channel centerline prior to hydrodynamic pinching, decoupling sample throughput ($Q_s$ up to $1\ \mathrm{mL/min}$) from core widening while preserving narrow CVs even at high volumetric delivery rates.

All fluidic dimensions, velocities, and stress benchmarks in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical hematology, diagnostic assay, or wet-lab operational claims.
