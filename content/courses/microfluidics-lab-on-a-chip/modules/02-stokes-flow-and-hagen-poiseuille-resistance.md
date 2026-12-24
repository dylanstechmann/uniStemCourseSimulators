# Stokes Flow & Circular/Rectangular Hagen-Poiseuille Hydraulic Resistance

## Learning aims

Once inertia is negligible ($Re \ll 1$), the nonlinear Navier-Stokes equations collapse into the linear Stokes equations. Linearity has a decisive engineering consequence: volumetric flow rate $Q$ is strictly proportional to the driving pressure drop $\Delta P$, allowing every straight microchannel to be characterized by a single geometric-fluid scalar called hydraulic resistance $R_h$. This module derives the exact velocity profiles and hydraulic resistance formulas for circular capillaries, wide parallel-plate slits, and finite-aspect-ratio rectangular microchannels, and quantifies why microfabrication height tolerances dominate pressure-flow predictability.

## From Navier-Stokes to linear Stokes flow

In steady, incompressible, fully developed flow without body forces, dropping the convective acceleration term $\rho \mathbf{u}\cdot\nabla\mathbf{u}$ when $Re \ll 1$ reduces momentum conservation to the linear Stokes system paired with mass continuity:

$$
\mu \nabla^2 \mathbf{u} = \nabla P, \qquad \nabla \cdot \mathbf{u} = 0.
$$

Because $\mu \nabla^2 \mathbf{u} = \nabla P$ is linear and time-independent, two fundamental theorems follow immediately. First, **superposition** holds: if flow fields $\mathbf{u}_1$ and $\mathbf{u}_2$ solve Stokes flow for boundary pressures $P_1$ and $P_2$, then $\mathbf{u}_1 + \mathbf{u}_2$ solves Stokes flow for $P_1 + P_2$. Second, **kinematic reversibility** holds: reversing the sign of $\Delta P$ reverses every velocity vector identically, which explains why reciprocal pumping alone cannot stir viscous microfluidic reagents.

For any rigid prismatic duct of length $L$ with no-slip walls ($\mathbf{u} = \mathbf{0}$ on the boundary) and constant axial pressure gradient $\frac{dP}{dx} = -\frac{\Delta P}{L}$, the pressure drop and volumetric flow rate obey Hagen-Poiseuille's linear relation:

$$
\Delta P = R_h Q.
$$

Here $R_h$ carries SI units of $\mathrm{Pa\cdot s/m^3}$ (often reported in microfluidic practice as $\mathrm{Pa\cdot min/\mu L}$, where $1\ \mathrm{Pa\cdot min/\mu L} = 6.0 \times 10^{10}\ \mathrm{Pa\cdot s/m^3}$).

## Derivation: circular capillary, parallel-plate slit, and rectangular duct resistance

### 1. Circular capillary of radius $r$

In cylindrical coordinates $(r', \theta, x)$ with axial velocity $u_x(r')$ and constant pressure gradient $-\Delta P/L$, the axial Stokes equation becomes

$$
\frac{\mu}{r'}\frac{d}{dr'}\left(r'\frac{du_x}{dr'}\right) = -\frac{\Delta P}{L}.
$$

Integrating once and enforcing finite centerline shear ($du_x/dr' = 0$ at $r' = 0$) gives $\frac{du_x}{dr'} = -\frac{\Delta P}{2\mu L} r'$. Integrating a second time with the no-slip boundary condition $u_x(r) = 0$ produces the parabolic Poiseuille velocity profile:

$$
u_x(r') = \frac{\Delta P}{4\mu L}\left(r^2 - r'^2\right).
$$

Integrating across the circular cross-section yields the volumetric flow rate and hydraulic resistance:

$$
Q = \int_0^r u_x(r')\,2\pi r'\,dr' = \frac{\pi r^4 \Delta P}{8\mu L} \implies R_{h,\mathrm{circ}} = \frac{8\mu L}{\pi r^4} = \frac{128\mu L}{\pi D^4}.
$$

Notice the fourth-power sensitivity $R_{h,\mathrm{circ}} \propto r^{-4}$: halving a capillary's inner radius increases its hydraulic resistance by a factor of $16$.

### 2. Wide parallel-plate slit ($h \ll w$)

Most lithographically patterned microchannels are rectangular ducts of width $w$ and height $h$ (by convention $h \le w$). In the wide-slit limit ($h/w \to 0$), sidewall drag is negligible and $u_x = u_x(z)$ for $-h/2 \le z \le h/2$:

$$
\mu \frac{d^2 u_x}{dz^2} = -\frac{\Delta P}{L}, \qquad u_x(\pm h/2) = 0.
$$

Double integration gives the parabolic slit profile:

$$
u_x(z) = \frac{\Delta P}{2\mu L}\left(\frac{h^2}{4} - z^2\right), \qquad u_{\max} = \frac{\Delta P\, h^2}{8\mu L} = \frac{3}{2}U.
$$

Integrating over $z \in [-h/2, h/2]$ and multiplying by width $w$ yields

$$
Q = w \int_{-h/2}^{h/2} u_x(z)\,dz = \frac{w h^3 \Delta P}{12\mu L} \implies R_{h,\mathrm{slit}} = \frac{12\mu L}{w h^3}.
$$

### 3. Finite-aspect-ratio rectangular channel ($h \le w$)

When $h/w$ is not vanishingly small (for example, $h = 50\ \mu\mathrm{m}$ and $w = 100\ \mu\mathrm{m}$ so $h/w = 0.5$), no-slip drag on the vertical sidewalls slows the fluid and raises hydraulic resistance above the slit formula. Solving the 2D Poisson equation $\nabla^2 u_x = -\Delta P/(\mu L)$ by Fourier separation of variables gives the exact infinite series:

$$
Q = \frac{w h^3 \Delta P}{12\mu L}\left[ 1 - \frac{192}{\pi^5}\frac{h}{w} \sum_{n=1,3,5,\dots}^{\infty} \frac{1}{n^5}\tanh\!\left(\frac{n\pi w}{2h}\right) \right].
$$

Because $192/\pi^5 \approx 0.6274$ and $\tanh(n\pi w / (2h)) \approx 1$ for $w \ge h$, retaining the leading term provides the classic engineering approximation accurate to within $0.2\%$ for $h/w \le 0.5$ and within $13\%$ even for a square duct ($h/w = 1$):

$$
R_{h,\mathrm{rect}} \approx \frac{12\mu L}{w h^3 \left(1 - 0.630\,\frac{h}{w}\right)} \qquad (h \le w).
$$

For a square channel ($h = w$), the exact series evaluates to $R_{h,\mathrm{sq}} = 28.45\,\mu L / h^4$, whereas the $1 - 0.630$ approximation gives $32.43\,\mu L / h^4$ (overestimating by $14\%$); for $h/w \le 0.5$, the one-term correction is remarkably tight.

## Extreme sensitivity to channel height

Taking the logarithmic differential of $R_{h,\mathrm{slit}} = 12\mu L / (w h^3)$ reveals how manufacturing errors propagate:

$$
\frac{\delta R_h}{R_h} = \frac{\delta \mu}{\mu} + \frac{\delta L}{L} - \frac{\delta w}{w} - 3\,\frac{\delta h}{h}.
$$

A seemingly modest $+5\%$ overestimate in channel height ($h = 52.5\ \mu\mathrm{m}$ instead of nominal $50.0\ \mu\mathrm{m}$) reduces hydraulic resistance by approximately $15\%$ (exact factor $1.05^{-3} = 0.864$, a $-13.6\%$ change). Conversely, a $-10\%$ constriction from uncured resin or dust raises resistance by $0.90^{-3} - 1 = +37.2\%$. Height metrology is therefore the single most consequential dimensional measurement in microfluidic fabrication.

## Fully worked example

Calculate both the wide-slit and finite-aspect-ratio rectangular hydraulic resistances and pressure drops for baseline synthetic lab channel **M1**: $w = 200\ \mu\mathrm{m}$, $h = 50\ \mu\mathrm{m}$, $L = 20\ \mathrm{mm}$, water viscosity $\mu = 1.00 \times 10^{-3}\ \mathrm{Pa\cdot s}$, and volumetric flow rate $Q = 10.0\ \mu\mathrm{L/min} = 1.667 \times 10^{-10}\ \mathrm{m^3/s}$.

1. **Wide-slit approximation:**
   $$
   R_{h,\mathrm{slit}} = \frac{12 (1.00 \times 10^{-3})(2.0 \times 10^{-2})}{(2.0 \times 10^{-4})(5.0 \times 10^{-5})^3} = \frac{2.40 \times 10^{-4}}{2.50 \times 10^{-17}} = 9.60 \times 10^{12}\ \mathrm{Pa\cdot s/m^3}.
   $$
   In practical units, $R_{h,\mathrm{slit}} = 9.60 \times 10^{12} / (6.0 \times 10^{10}) = 160.0\ \mathrm{Pa\cdot min/\mu L}$, predicting $\Delta P_{\mathrm{slit}} = 160.0 \times 10.0 = 1600\ \mathrm{Pa}$.

2. **Finite-aspect-ratio rectangular correction:** Since $h/w = 50/200 = 0.25$, the sidewall factor is $1 - 0.630(0.25) = 0.8425$. Thus:
   $$
   R_{h,\mathrm{rect}} = \frac{9.60 \times 10^{12}}{0.8425} = 1.1395 \times 10^{13}\ \mathrm{Pa\cdot s/m^3} = 189.91\ \mathrm{Pa\cdot min/\mu L}.
   $$
   The corresponding pressure drop is
   $$
   \Delta P_{\mathrm{rect}} = R_{h,\mathrm{rect}} Q = 189.91 \times 10.0 = 1899.1\ \mathrm{Pa}.
   $$
   Ignoring the sidewall correction at $h/w = 0.25$ underestimates the required driving pressure by nearly $16\%$.

3. **Comparison with a circular capillary of equal cross-sectional area:** Matching $A = 1.0 \times 10^{-8}\ \mathrm{m^2}$ requires $r = \sqrt{A/\pi} = 56.42\ \mu\mathrm{m}$, yielding $R_{h,\mathrm{circ}} = 8(1.0 \times 10^{-3})(0.020) / (\pi (5.642 \times 10^{-5})^4) = 5.027 \times 10^{12}\ \mathrm{Pa\cdot s/m^3}$—less than half the rectangular resistance because a circle minimizes wetted perimeter for a given area.

## Regimes and model breakdown

Hagen-Poiseuille resistance fails whenever any of five assumptions breaks down: (i) **finite inertia** ($Re \gtrsim 10\text{–}100$, where entrance losses and nonlinear inertial drag raise $\Delta P$ above $R_h Q$); (ii) **compliant channel walls** (soft PDMS roofs bulge outward under elevated $\Delta P$, causing apparent resistance to drop nonlinearly with pressure); (iii) **non-Newtonian rheology** (shear-thinning fluids exhibit lower apparent viscosity at higher flow rates); (iv) **temperature-dependent viscosity** (water viscosity falls roughly $2.2\%$ per $^\circ\mathrm{C}$ near $20\ ^\circ\mathrm{C}$, shifting $R_h$ directly); and (v) **multiphase plugs or bubbles** (capillary pressure jumps and Bretherton film drag add nonlinear hydraulic impedance). Always verify $Re$, temperature stability, and linear $\Delta P$-vs.-$Q$ slope before trusting a rigid-Stokes resistance model. All values in this lesson are original synthetic teaching examples, not clinical or certified metrology calibration data.
