# Mechanobiological Conditioning in Bioreactors: Shear, Cyclic Strain & Viscoelastic Remodeling

**Course:** Regenerative Medicine (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or experimental protocol claims.

## 1. Mechanical Cues as Quantitative Remodeling Drivers

Parenchymal and stromal cells sense force continuously through integrin focal adhesions, stretch-activated Piezo channels, and endothelial glycocalyx drag. In bioreactor conditioning models, mechanical loading is not a qualitative adjective ("gentle perfusion" or "dynamic stretch"); it is specified by **wall shear stress $\tau_w$**, **cyclic strain amplitude $\varepsilon_0$ and frequency $f$**, and **viscoelastic relaxation timescale $\tau_{\text{rel}}$** relative to the loading period $T_{\text{load}} = 1/f$.

## 2. Laminar Perfusion Shear Stress in Cylindrical and Parallel-Plate Channels

For steady, fully developed, incompressible Newtonian flow of dynamic viscosity $\mu$ through a cylindrical construct lumen of radius $R$ at volumetric flow rate $Q$, Hagen–Poiseuille velocity is parabolic $u(r) = u_{\text{max}}(1 - r^2/R^2)$ with $u_{\text{max}} = 2 Q / (\pi R^2)$. Evaluating $\tau_w = -\mu (du/dr)|_{r=R}$ gives:

$$\tau_{w,\text{cyl}} = \frac{4 \mu Q}{\pi R^3}.$$

For a rectangular parallel-plate perfusion chamber of gap height $h$ and width $w \gg h$, the wall shear stress becomes:

$$\tau_{w,\text{plate}} = \frac{6 \mu Q}{w h^2}.$$

Both formulas demand strict dimensional hygiene and entrance-length verification ($\text{Re} = \frac{2 \rho Q}{\pi \mu R} \ll 2100$ for laminar flow). Notice the extreme geometric sensitivity: halving channel radius $R$ at fixed $Q$ raises wall shear stress $8$-fold ($2^3$), whereas halving parallel-plate height $h$ raises shear $4$-fold ($2^2$).

## 3. Cyclic Strain Adaptation and Stress Fiber Alignment

Consider a cylindrical vascular or tendon-like construct subjected to cyclic radial or uniaxial strain $\varepsilon(t) = \varepsilon_0 (1 - \cos(2\pi f t))/2$. Cells convert strain amplitude into anisotropic collagen deposition when peak strain exceeds a mechanosensing threshold $\varepsilon_{\text{th}}$ without exceeding matrix micro-damage $\varepsilon_{\text{dmg}}$. Using a bounded Hill-type remodeling rate $k_{\text{rem}}(\varepsilon_0)$:

$$k_{\text{rem}}(\varepsilon_0) = k_{\text{max}} \frac{\varepsilon_0^m}{\varepsilon_{50}^m + \varepsilon_0^m},$$

a synthetic collagen alignment index increases until reaching steady-state balance against basal turnover. Meanwhile, viscoelastic ECM matrices respond differently depending on the **Deborah number** $\text{De} = \tau_{\text{rel}} / T_{\text{load}} = f \tau_{\text{rel}}$:
- At $\text{De} \ll 1$, viscous relaxation completes within each cycle, dissipating energy and minimizing peak elastic stress.
- At $\text{De} \gg 1$, the matrix cannot relax between cycles and behaves like a stiff glassy/elastic solid with elevated peak stress.

## 4. Standard Linear Solid (SLS) Viscoelastic Conditioning Model

In a Kelvin-type Standard Linear Solid (an equilibrium spring $E_\infty$ in parallel with a Maxwell arm containing spring $E_1$ and dashpot $\eta$), the stress relaxation modulus after a step strain $\varepsilon_0$ is:

$$E(t) = E_\infty + E_1 \exp\!\left(-\frac{t}{\tau_{\text{rel}}}\right), \qquad \tau_{\text{rel}} = \frac{\eta}{E_1}.$$

Instantaneous modulus at $t = 0^+$ is $E_0 = E_\infty + E_1$, whereas long-time relaxed modulus is $E_\infty$. Under harmonic strain at angular frequency $\omega = 2\pi f$, the storage modulus $E'(\omega)$ and loss modulus $E''(\omega)$ follow:

$$E'(\omega) = E_\infty + E_1 \frac{\omega^2 \tau_{\text{rel}}^2}{1 + \omega^2 \tau_{\text{rel}}^2}, \qquad E''(\omega) = E_1 \frac{\omega \tau_{\text{rel}}}{1 + \omega^2 \tau_{\text{rel}}^2}.$$

Loss tangent $\tan\delta = E'' / E'$ peaks near $\omega \tau_{\text{rel}} = \sqrt{E_0 / E_\infty}$.

## 5. Worked Example: Bioreactor Shear, Reynolds Check, and SLS Deborah Regime

Suppose medium of viscosity $\mu = 0.85\text{ mPa}\cdot\text{s}$ ($8.5 \times 10^{-4}\text{ Pa}\cdot\text{s}$) and density $\rho = 1000\text{ kg/m}^3$ flows at $Q = 6.00\text{ mm}^3/\text{s}$ ($6.00 \times 10^{-9}\text{ m}^3/\text{s}$) through a circular channel of radius $R = 0.250\text{ mm}$ ($2.50 \times 10^{-4}\text{ m}$).

1. **Wall shear stress:**
   $$\tau_w = \frac{4 \times 8.5 \times 10^{-4} \times 6.00 \times 10^{-9}}{\pi (2.50 \times 10^{-4})^3} = \frac{2.04 \times 10^{-11}}{4.9087 \times 10^{-11}} = 0.4156\text{ Pa}.$$
2. **Reynolds number check:**
   $$\text{Re} = \frac{2 \times 1000 \times 6.00 \times 10^{-9}}{\pi \times 8.5 \times 10^{-4} \times 2.50 \times 10^{-4}} = \frac{1.20 \times 10^{-5}}{6.6759 \times 10^{-7}} = 17.98 \ll 2100,$$
   confirming laminar Poiseuille flow.
3. **SLS conditioning frequency:** For a synthetic hydrogel with $E_\infty = 20.0\text{ kPa}$, $E_1 = 30.0\text{ kPa}$, and dashpot $\eta = 15.0\text{ kPa}\cdot\text{s}$, the relaxation time is $\tau_{\text{rel}} = 15.0 / 30.0 = 0.500\text{ s}$. At cyclic frequency $f = 1.00\text{ Hz}$ ($\omega = 2\pi \text{ rad/s}$), $\omega \tau_{\text{rel}} = \pi = 3.1416$ and $\text{De} = 0.500$. Thus:
   $$E' = 20.0 + 30.0 \frac{\pi^2}{1 + \pi^2} = 20.0 + 30.0 (0.9080) = 47.24\text{ kPa}, \qquad E'' = 30.0 \frac{\pi}{1 + \pi^2} = 8.670\text{ kPa}.$$

## 6. Model Boundaries

Real bioreactor channels experience pulsatile entry effects, non-uniform wall porosity (Starling transmural flux), cell-layer remodeling of lumen diameter over time, and finite-strain poroelasticity rather than small-strain SLS linearity. This module provides mathematical conditioning relations only and defines no bioreactor control recipes or clinical graft release tests.
