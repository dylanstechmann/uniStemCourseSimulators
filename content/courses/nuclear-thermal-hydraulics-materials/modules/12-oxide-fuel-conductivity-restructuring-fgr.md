# Oxide Fuel Thermal Performance: Conductivity Integral, Restructuring, and Fission-Gas Release

**Course:** Nuclear Thermal-Hydraulics, Shielding & Fuel Materials (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no reactor licensing, operational startup, or regulatory qualification claims.

## 1. Nonlinear Thermal Conductivity Integral and Porosity Degradation

Ceramic uranium-dioxide fuel exhibits strong temperature- and burnup-dependent thermal conductivity $k_f(T)$. At moderate temperatures ($T \lesssim 2000\text{ K}$), lattice phonon–phonon (Umklapp) scattering and dissolved fission-product point defects govern $k_f(T) = f_p\,(A + B T)^{-1}$, where $A = A_0 + A_{\text{bu}}\cdot\text{Bu}$ increases with burnup and the **Maxwell–Eucken porosity factor** $f_p = (1 - p)/(1 + \beta_p p)$ ($\beta_p \approx 1.5$) penalizes as-fabricated pore volume $p$. Above $\sim 2000\text{ K}$, electronic polarons and radiative transport add a cubic $C T^3$ contribution:

$$k_f(T) = \frac{f_p}{A + B T} + C T^3.$$

Integrating the radial heat-conduction equation $q''' = -\frac{1}{r}\frac{d}{dr}\left(r k_f(T)\frac{dT}{dr}\right)$ across a solid cylindrical pellet from outer surface $T_s$ to centerline $T_{cl}$ yields the **Kirchhoff thermal conductivity integral**, which depends solely on linear heat rate $q'$ and boundary temperatures—completely independent of pellet radius $R_f$:

$$\int_{T_s}^{T_{cl}} k_f(T)\,dT = \frac{q'}{4\pi} = \frac{f_p}{B}\ln\!\left(\frac{A + B T_{cl}}{A + B T_s}\right) + \frac{C}{4}\left(T_{cl}^4 - T_s^4\right).$$

In the phonon-dominated regime ($C = 0$), solving directly gives the exact centerline temperature:

$$T_{cl} = \frac{(A + B T_s)\,\exp\!\left(\frac{B q'}{4\pi f_p}\right) - A}{B}.$$

## 2. Radial Fuel Restructuring and Booth Fission-Gas Release

Steep radial thermal gradients restructure oxide pellets into concentric zones: unchanged outer rim ($T \lesssim 1500\text{ K}$), **equiaxed grain growth** ($\sim 1500\text{–}1950\text{ K}$), and **columnar grains** ($T \gtrsim 2000\text{ K}$) formed as lenticular fabrication pores migrate up the temperature gradient via evaporation–condensation toward the centerline, creating a central void.

Meanwhile, insoluble noble gases ($\text{Xe}, \text{Kr}$) diffuse through spherical fuel grains of radius $a_{\text{gr}}$ with Arrhenius diffusivity $D_{\text{eff}}(T)$. In the short-time **Booth diffusion** regime ($\tau = D_{\text{eff}} t / a_{\text{gr}}^2 \le 0.1$), fractional fission-gas release obeys:

$$f_{\text{FGR}} = 4\sqrt{\frac{\tau}{\pi}} - \frac{3}{2}\tau.$$

Released xenon and krypton dilute the high-conductivity helium fill gas in the pellet–clad gap, sharply lowering gap conductance $h_g$, raising pellet surface temperature $T_s$, and creating a **positive thermal feedback loop** that elevates $T_{cl}$ and accelerates further gas release.

## 3. Worked Example: Synthetic Conductivity Integral and Booth Fission-Gas Release

Consider a synthetic oxide pellet with $A = 0.0420\text{ m}\cdot\text{K/W}$, $B = 2.20 \times 10^{-4}\text{ m/W}$, porosity $p = 0.050$ ($\beta_p = 1.5 \implies f_p = 0.950/1.075 = 0.88372$), surface temperature $T_s = 680.0\text{ K}$, and linear heat rate $q' = 34{,}000\text{ W/m}$ ($C = 0$):

1. **Exact phonon centerline temperature:**
   $$\frac{B q'}{4\pi f_p} = \frac{(2.20 \times 10^{-4})(34{,}000)}{4\pi (0.88372)} = 0.67360,$$
   $$T_{cl} = \frac{(0.0420 + 2.20 \times 10^{-4} \times 680.0)\,e^{0.67360} - 0.0420}{2.20 \times 10^{-4}} = \frac{(0.19160)(1.96129) - 0.0420}{2.20 \times 10^{-4}} = 1517.2\text{ K}.$$
2. **Booth fission-gas release:** For $D_{\text{eff}} = 3.00 \times 10^{-19}\text{ m}^2/\text{s}$, $t = 3.00 \times 10^7\text{ s}$, and grain radius $a_{\text{gr}} = 1.20 \times 10^{-5}\text{ m}$:
   $$\tau = \frac{(3.00 \times 10^{-19})(3.00 \times 10^7)}{(1.20 \times 10^{-5})^2} = 0.06250,$$
   $$f_{\text{FGR}} = 4\sqrt{\frac{0.06250}{\pi}} - 1.5(0.06250) = 0.56419 - 0.09375 = 0.4704 = 47.04\%.$$

## 4. Assumptions and Boundaries

The constant-power Kirchhoff integral assumes axisymmetric radial conduction, uniform $q'''$ without rim self-shielding, and no central void restructuring correction to $4\pi$. All material constants are synthetic pedagogical models.
