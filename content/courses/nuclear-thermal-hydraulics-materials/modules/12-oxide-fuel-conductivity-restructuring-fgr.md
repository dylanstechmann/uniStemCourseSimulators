# Oxide Fuel Thermal Performance: Conductivity Integral, Restructuring, and Fission-Gas Release

**Course:** Nuclear Thermal-Hydraulics, Shielding & Fuel Materials (partial version 0.3.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no reactor licensing, operational startup, or regulatory qualification claims.

## 1. Ceramic Oxide Fuel Conductivity and Radial Pellet Physics

Sintered uranium-dioxide ($\text{UO}_2$) fuel pellets possess a very high melting temperature ($\sim 3120\text{ K}$ fresh, declining with burnup) and chemical stability with pressurized water, yet suffer from remarkably low ceramic thermal conductivity ($k_f \approx 2\text{–}6\text{ W/(m}\cdot\text{K)}$—more than an order of magnitude below metallic fuels). Consequently, a $9\text{ mm}$-diameter oxide pellet operating at linear heat rate $q' = 30\text{–}45\text{ kW/m}$ develops radial temperature gradients exceeding $200\text{ K/mm}$ between pellet outer surface $T_s$ and centerline $T_{cl}$.

Two physical transport channels govern $k_f(T)$ across temperature:
- **Lattice phonon conduction ($T \lesssim 2000\text{ K}$):** Heat is carried by acoustic lattice vibrations scattered by both temperature-independent point defects (burnup fission products, stoichiometry deviations, term $A$) and temperature-dependent three-phonon Umklapp collisions (term $B T$), giving thermal resistivity $1/k_{\text{ph}} = A + B T$. As-fabricated fabrication pores (volume fraction $p$, typically $4\text{–}6\%$) further impede heat flow via the **Maxwell–Eucken porosity factor** $f_p = \frac{1 - p}{1 + \beta_p p}$ (with $\beta_p \approx 1.5$ for spherical pores).
- **Electronic polaron and radiative transport ($T \gtrsim 2000\text{ K}$):** At extreme temperatures near the centerline, thermally excited small polarons and internal thermal radiation add a steeply rising $C T^3$ (or exponential polaron) channel that partially arrests the fall in conductivity:

$$k_f(T) = \frac{f_p}{A + B T} + C T^3, \qquad f_p = \frac{1 - p}{1 + 1.5 p}.$$

## 2. First-Principles Derivation

### 2.1 Exact Kirchhoff Thermal Conductivity Integral (Solid and Annular Pellets)

Consider steady axisymmetric radial heat conduction inside a solid cylindrical fuel pellet of outer radius $R_f$ generating uniform volumetric fission power $q''' = \frac{q'}{\pi R_f^2}$ ($\text{W/m}^3$), where $q'$ ($\text{W/m}$) is linear heat generation rate:

$$-\frac{1}{r}\frac{d}{dr}\!\left(r\,k_f(T)\frac{dT}{dr}\right) = q''', \qquad \left.\frac{dT}{dr}\right|_{r=0} = 0, \qquad T(R_f) = T_s.$$

Multiply by $r$ and integrate from the symmetry axis $r = 0$ to arbitrary radius $r$:

$$-r\,k_f(T)\frac{dT}{dr} = \frac{q''' r^2}{2} \implies -k_f(T)\frac{dT}{dr} = \frac{q''' r}{2}.$$

Separate variables ($-k_f(T)\,dT = \frac{q'''}{2} r\,dr$) and integrate from $r = 0$ ($T = T_{cl}$) to $r = R_f$ ($T = T_s$). Recognizing that $q''' R_f^2 = q' / \pi$ proves the **Kirchhoff thermal conductivity integral**:

$$\int_{T_s}^{T_{cl}} k_f(T)\,dT = \frac{q''' R_f^2}{4} = \frac{q'}{4\pi}.$$

Remarkably, **pellet outer radius $R_f$ cancels identically**! Two solid oxide pins with different diameters operating at identical linear heat rate $q'$ and surface temperature $T_s$ experience the exact same centerline temperature $T_{cl}$, making $q'$ (rather than surface heat flux $q''$) the natural thermal-limit variable for fuel melting.

Now extend the exact derivation to a restructured **annular pellet** containing a central cylindrical void of radius $R_v$ (fractional void radius $\zeta \equiv R_v / R_f \in (0, 1)$) with an adiabatic inner boundary $\left.\frac{dT}{dr}\right|_{r = R_v} = 0$ and uniform volumetric power $q''' = \frac{q'}{\pi(R_f^2 - R_v^2)}$ across the annular fuel ring $r \in [R_v, R_f]$. Integrating $-d(r k_f dT/dr) = q''' r\,dr$ from $R_v$ to $r$ gives:

$$-k_f(T)\frac{dT}{dr} = \frac{q'''}{2}\left(r - \frac{R_v^2}{r}\right).$$

Integrating from $r = R_v$ ($T = T_{cl}$) to $r = R_f$ ($T = T_s$) proves the **annular Kirchhoff integral**:

$$\int_{T_s}^{T_{cl}} k_f(T)\,dT = \frac{q'''}{2}\left[\frac{R_f^2 - R_v^2}{2} - R_v^2 \ln\!\left(\frac{R_f}{R_v}\right)\right] = \frac{q'}{4\pi}\underbrace{\left[1 - \frac{2\zeta^2}{1 - \zeta^2}\ln\!\left(\frac{1}{\zeta}\right)\right]}_{g(\zeta)}.$$

Because $g(\zeta) < 1$ for all $0 < \zeta < 1$ (e.g., $g(0.25) = 0.8152$), forming a central void substantially lowers peak fuel temperature at identical linear heat rate $q'$ by shortening the radial conduction path!

### 2.2 Closed-Form Phonon + Radiative Conductivity Solution

Substituting $k_f(T) = \frac{f_p}{A + B T} + C T^3$ into the Kirchhoff integral yields an exact algebraic relation between $(T_s, T_{cl})$ and $q'$:

$$\int_{T_s}^{T_{cl}} \left(\frac{f_p}{A + B T} + C T^3\right) dT = \frac{f_p}{B}\ln\!\left(\frac{A + B T_{cl}}{A + B T_s}\right) + \frac{C}{4}\left(T_{cl}^4 - T_s^4\right) = \frac{q'}{4\pi}\,g(\zeta),$$

where $g(0) = 1$ for a solid pellet. In the phonon-dominated regime ($C = 0$), exponentiating both sides gives the exact closed-form peak fuel temperature:

$$T_{cl} = \frac{(A + B T_s)\,\exp\!\left(\frac{B q'\,g(\zeta)}{4\pi f_p}\right) - A}{B}.$$

Notice the steep **exponential sensitivity** to linear heat rate and porosity degradation: lowering $f_p$ (higher porosity) or raising $A$ (fission-product burnup accumulation) amplifies $T_{cl}$ super-linearly.

### 2.3 Booth Spherical Grain Diffusion Model for Fission-Gas Release

Roughly $25\%$ of fission products are insoluble noble gases ($\text{Xe}, \text{Kr}$) that precipitate inside $\text{UO}_2$ grains of equivalent radius $a_{\text{gr}}$ ($\sim 5\text{–}15\,\mu\text{m}$) and diffuse thermally toward grain boundaries with effective Arrhenius diffusivity $D_{\text{eff}}(T) = D_0 e^{-Q_g/(R T)}$. Modeling each fuel grain as an isothermal sphere of radius $a_{\text{gr}}$ with constant volumetric gas generation rate $\dot{\beta}$ and zero-concentration grain-boundary sink ($C(a_{\text{gr}}, t) = 0$), spherical Fickian diffusion obeys:

$$\frac{\partial C}{\partial t} = \frac{D_{\text{eff}}}{r^2}\frac{\partial}{\partial r}\!\left(r^2\frac{\partial C}{\partial r}\right) + \dot{\beta}, \qquad C(r, 0) = 0, \qquad C(a_{\text{gr}}, t) = 0.$$

Introducing $u(r, t) = r C(r, t)$ converts the spherical operator into 1D Cartesian diffusion; solving by eigenfunction expansion in $\sin(n\pi r / a_{\text{gr}})$ and integrating total released gas against total generated gas ($\frac{4}{3}\pi a_{\text{gr}}^3 \dot{\beta} t$) yields the exact **Booth fractional fission-gas release** as a function of dimensionless diffusion time $\tau \equiv D_{\text{eff}} t / a_{\text{gr}}^2$:

$$F(\tau) = 1 - \frac{6}{90\tau}\left[1 - \frac{90}{\pi^4}\sum_{n=1}^{\infty}\frac{e^{-n^2 \pi^2 \tau}}{n^4}\right].$$

Expanding via Laplace transform for the practical **short-time regime** ($\tau \le 0.1$) produces the celebrated analytical **Booth short-time formula**:

$$F(\tau) = 4\sqrt{\frac{\tau}{\pi}} - \frac{3}{2}\tau, \qquad \tau = \frac{D_{\text{eff}}\,t}{a_{\text{gr}}^2}.$$

Because $\text{Xe}$ thermal conductivity ($\sim 0.01\text{ W/(m}\cdot\text{K)}$) is roughly $25\times$ lower than helium fill gas ($\sim 0.25\text{ W/(m}\cdot\text{K)}$), released fission gas dilutes the pellet–cladding gap, collapsing gap conductance $h_g$, raising pellet surface temperature $T_s = T_{\text{clad,in}} + q''/h_g$, elevating $T_{cl}$ exponentially via the Kirchhoff integral, and accelerating $D_{\text{eff}}(T)$—a classic **positive thermal feedback loop**.

## 3. Quantitative Scaling and Regime Comparison

| Pellet Radial Zone | Local Temperature Range | Microstructural Evolution | Thermal Conductivity Behavior | Fission-Gas Release Fraction |
| --- | --- | --- | --- | --- |
| High-burnup rim (outer $\sim 100\,\mu\text{m}$) | $650\text{–}900\text{ K}$ ($\text{Bu} > 50\text{ GWd/t}$) | Sub-micron grain subdivision & high porosity | Degraded locally by high $p$ and burnup $A$ | Athermal recoil/knockout ($< 1\text{–}2\%$) |
| Unrestructured outer annulus | $700\text{–}1500\text{ K}$ | Original sintered grains ($a_{\text{gr}} \approx 10\,\mu\text{m}$) | Phonon $f_p/(A + B T)$ dominates | Very low ($\tau \ll 10^{-4}$; $< 1\%$) |
| Equiaxed grain-growth zone | $1500\text{–}1950\text{ K}$ | Polyhedral grain coarsening ($a_{\text{gr}} \to 20\text{–}50\,\mu\text{m}$) | Phonon conductivity near minimum | Moderate ($10\text{–}40\%$ via Booth diffusion) |
| Columnar zone & central void | $> 2000\text{ K}$ | Lenticular pores migrate up $\nabla T$ to center | Polaron/radiative $C T^3$ offsets phonon drop | Near-total ($80\text{–}100\%$) swept out by pores |

## 4. Worked Example: Synthetic Conductivity Integral, Annular Relief, and Booth FGR

Consider a synthetic solid oxide pellet with $A = 0.0420\text{ m}\cdot\text{K/W}$, $B = 2.20 \times 10^{-4}\text{ m/W}$, porosity $p = 0.050$ ($f_p = 0.950 / 1.075 = 0.88372$), surface temperature $T_s = 680.0\text{ K}$, and linear heat rate $q' = 34{,}000\text{ W/m}$ ($C = 0$):

1. **Exact phonon centerline temperature (solid pellet, $\zeta = 0$):**
   $$\frac{B q'}{4\pi f_p} = \frac{(2.20 \times 10^{-4})(34{,}000)}{4\pi (0.88372)} = 0.67360,$$
   $$T_{cl} = \frac{(0.0420 + 2.20 \times 10^{-4} \times 680.0)\,e^{0.67360} - 0.0420}{2.20 \times 10^{-4}} = \frac{(0.19160)(1.96129) - 0.0420}{2.20 \times 10^{-4}} = 1517.2\text{ K}.$$
   If instead an annular central void of $\zeta = 0.200$ forms ($g(0.200) = 1 - \frac{0.08}{0.96}\ln 5 = 0.86588$), the exponent falls to $0.58322$, lowering peak fuel temperature to $1369.6\text{ K}$—a $148\text{ K}$ thermal margin gain at identical power!
2. **Booth fission-gas release:** For $D_{\text{eff}} = 3.00 \times 10^{-19}\text{ m}^2/\text{s}$, $t = 3.00 \times 10^7\text{ s}$, and grain radius $a_{\text{gr}} = 1.20 \times 10^{-5}\text{ m}$:
   $$\tau = \frac{(3.00 \times 10^{-19})(3.00 \times 10^7)}{(1.20 \times 10^{-5})^2} = 0.06250, \qquad F(\tau) = 4\sqrt{\frac{0.06250}{\pi}} - 1.5(0.06250) = 0.4704 = 47.04\%.$$

## 5. Model Breakdown and Engineering Confounders

- **Radial flux depression and plutonium rim peaking:** Epithermal ${}^{238}\text{U}$ resonance absorption breeds fissile ${}^{239}\text{Pu}$ preferentially at the pellet outer rim, skewing volumetric power $q'''(r)$ outward toward $r = R_f$ and reducing actual $T_{cl}$ below the uniform-$q'''$ Kirchhoff value via a radial flux-depression factor $f_{\text{dep}} < 1$.
- **Pellet thermal cracking, relocation, and PCMI:** Steep hoop tensile stresses fracture brittle $\text{UO}_2$ pellets radially during the very first power rise; outward fragment relocation partially closes the initial pellet–clad gap (improving $h_g$), while internal crack voids degrade effective radial conductivity and later drive pellet–cladding mechanical interaction (PCMI) during power ramps.
- **Burnup degradation of phonon conductivity:** Accumulated solid fission products and radiation damage increase the phonon defect term $A(\text{Bu})$ steadily with burnup, lifting $T_{cl}$ at fixed $q'$ even without gap degradation.
- **Intergranular gas saturation threshold (Vitanza curve) and athermal release:** Real fission gas does not vent immediately upon reaching grain boundaries; bubbles must first interlink above a temperature–burnup incubation threshold (Vitanza curve) before bulk tunneling release begins, while fission-fragment recoil drives a small temperature-independent athermal release floor at low $T$.

The Kirchhoff integral assumes axisymmetric radial conduction, uniform $q'''$, and constant-property boundaries. All material constants are synthetic pedagogical models without fuel-licensing or operational status.
