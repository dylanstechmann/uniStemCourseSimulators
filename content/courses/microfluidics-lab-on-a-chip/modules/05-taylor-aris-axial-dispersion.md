# Taylor-Aris Axial Dispersion & Residence-Time Broadening in Microchannels

## Learning aims

Inject a razor-sharp sample plug of dye or analyte into a pressure-driven microchannel and watch it travel downstream: the plug smears out axially orders of magnitude faster than pure molecular diffusion predicts. The culprit is **Taylor-Aris dispersion**—the coupling between a non-uniform parabolic Poiseuille velocity profile (which stretches the plug along the flow direction) and transverse molecular diffusion (which mixes molecules across fast centerline and slow near-wall streamlines). This module derives the Taylor-Aris effective axial diffusivity $D_{\mathrm{eff}}$ in both circular capillaries and wide rectangular slits, quantifies axial plug variance growth and chromatographic plate height, and shows why paradoxical *higher* molecular diffusivity can actually *reduce* axial smearing!

## Mechanism of shear-enhanced axial dispersion

In pressure-driven flow inside a circular tube of radius $R$, the centerline fluid moves at $2U$ while fluid adjacent to the wall is stationary ($u = 0$). Without transverse diffusion, a flat analyte band stretches linearly into a paraboloid whose axial tip-to-tail length grows as $2Ut$. However, transverse diffusion constantly shuttles molecules radially across streamlines over the radial equilibration time $\tau_R = R^2 / D$:
- A molecule near the fast centerline gets carried ahead of the mean front, creating a radial concentration gradient that drives it outward toward the slower wall.
- A molecule lagging near the wall diffuses inward toward the fast centerline and catches up.

For times $t \gg R^2 / D$ (long compared with radial equilibration), this random-walk switching between fast and slow streamlines acts mathematically like an enhanced axial Gaussian diffusion process centered on the moving frame $\xi = x - Ut$, with effective axial diffusivity $D_{\mathrm{eff}} > D$.

## Derivation: Taylor-Aris effective diffusivity in capillaries and parallel plates

Start from the axisymmetric advection-diffusion equation in a circular tube of radius $R$ with Poiseuille profile $u(r) = 2U(1 - r^2/R^2)$:

$$
\frac{\partial c}{\partial t} + 2U\left(1 - \frac{r^2}{R^2}\right)\frac{\partial c}{\partial x} = D\left(\frac{\partial^2 c}{\partial x^2} + \frac{1}{r}\frac{\partial}{\partial r}\left(r\frac{\partial c}{\partial r}\right)\right).
$$

Transform to the coordinate moving at mean velocity, $\xi = x - Ut$, and split concentration into its cross-sectional mean $\bar{c}(\xi, t)$ plus a small radial perturbation $c'(r, \xi, t)$ ($|c'| \ll \bar{c}$):

$$
u'(r) = u(r) - U = U\left(1 - \frac{2r^2}{R^2}\right).
$$

In the quasi-steady balance ($t \gg R^2/D$), radial diffusion balances shear advection of the mean axial gradient:

$$
\frac{D}{r}\frac{\partial}{\partial r}\left(r\frac{\partial c'}{\partial r}\right) \approx U\left(1 - \frac{2r^2}{R^2}\right)\frac{\partial \bar{c}}{\partial \xi}.
$$

Integrating twice with zero wall flux ($\partial c'/\partial r = 0$ at $r = R$) and zero cross-sectional mean ($\overline{c'} = 0$) yields the perturbation profile:

$$
c'(r, \xi, t) = \frac{U R^2}{4D}\frac{\partial \bar{c}}{\partial \xi}\left(\frac{r^2}{R^2} - \frac{r^4}{2R^4} - \frac{1}{3}\right).
$$

The net axial dispersive flux caused by velocity-concentration covariance is $J_{\mathrm{disp}} = \overline{u'(r) c'(r)}$. Evaluating the area average $\frac{2}{R^2}\int_0^R u'(r) c'(r) r\,dr$ gives

$$
\overline{u' c'} = -\frac{U^2 R^2}{48 D}\frac{\partial \bar{c}}{\partial \xi}.
$$

Adding pure axial molecular diffusion $-D\frac{\partial \bar{c}}{\partial \xi}$ yields the area-averaged 1D dispersion equation $\frac{\partial \bar{c}}{\partial t} = D_{\mathrm{eff}}\frac{\partial^2 \bar{c}}{\partial \xi^2}$, where Aris's exact expression for a **circular capillary** is

$$
D_{\mathrm{eff,circ}} = D\left(1 + \frac{Pe_R^2}{48}\right), \qquad Pe_R = \frac{U R}{D}.
$$

Carrying out the identical perturbation integration between **wide parallel plates** separated by height $h$ ($u'(z) = U(\frac{1}{2} - \frac{6z^2}{h^2})$ for $z \in [-h/2, h/2]$) yields

$$
D_{\mathrm{eff,slit}} = D\left(1 + \frac{Pe_h^2}{210}\right), \qquad Pe_h = \frac{U h}{D}.
$$

Notice the counterintuitive scaling when $Pe \gg 1$:

$$
D_{\mathrm{eff,circ}} \approx \frac{U^2 R^2}{48 D}, \qquad D_{\mathrm{eff,slit}} \approx \frac{U^2 h^2}{210 D}.
$$

Because $D$ sits in the *denominator*, slowly diffusing macromolecules (small $D$) stay trapped on fast or slow streamlines longer and suffer *vastly worse* axial plug broadening than fast-diffusing small ions!

After residence time $t = L/U$, an initially sharp impulse plug broadens to axial spatial variance $\sigma_x^2 = 2 D_{\mathrm{eff}} t$ and temporal residence-time variance $\sigma_t^2 = \sigma_x^2 / U^2$. In micro-chromatography and capillary separations, dispersion efficiency is expressed as the **height equivalent to a theoretical plate (HETP)** $H$:

$$
H = \frac{\sigma_x^2}{L} = \frac{2 D_{\mathrm{eff}}}{U} = \frac{2D}{U} + \frac{R^2}{24 D} U \quad (\text{circular tube}).
$$

This is the core physics of the **van Deemter curve**: at very low velocity $U$, pure axial diffusion ($2D/U$) widens bands; at high velocity, Taylor shear dispersion ($\propto U$) dominates; minimizing $dH/dU = 0$ defines the optimal separation velocity $U_{\mathrm{opt}} = \sqrt{48}\,D / R \approx 6.93\,D/R$ (where $Pe_R = \sqrt{48}$ and $H_{\min} = R / \sqrt{3}$).

## Fully worked example

Analyze a synthetic parallel-plate microchannel from Lab Table 3 (**run G3**): height $h = 50\ \mu\mathrm{m}$, width $w = 100\ \mu\mathrm{m}$ (using the wide-slit Taylor-Aris coefficient $1/210$ for teaching comparison), small-molecule diffusivity $D = 500\ \mu\mathrm{m^2/s} = 5.0 \times 10^{-10}\ \mathrm{m^2/s}$, mean velocity $U = 2.0\ \mathrm{mm/s}$, and channel length $L = 40\ \mathrm{mm}$.

1. **Check the Taylor-Aris asymptotic validity time:** Transverse equilibration across height $h$ requires $\tau_h = h^2 / D = (50\ \mu\mathrm{m})^2 / (500\ \mu\mathrm{m^2/s}) = 5.0\ \mathrm{s}$. The mean residence time over $L = 40\ \mathrm{mm}$ is $t_{\mathrm{res}} = L / U = 40 / 2.0 = 20.0\ \mathrm{s} = 4\tau_h$, confirming that the asymptotic dispersion regime is established.

2. **Height-based Péclet number and effective diffusivity:**
   $$
   Pe_h = \frac{U h}{D} = \frac{(2000\ \mu\mathrm{m/s})(50\ \mu\mathrm{m})}{500\ \mu\mathrm{m^2/s}} = 200.0.
   $$
   Therefore,
   $$
   D_{\mathrm{eff,slit}} = 500\left(1 + \frac{200^2}{210}\right) = 500(1 + 190.476) = 95{,}738\ \mu\mathrm{m^2/s} = 9.574 \times 10^{-8}\ \mathrm{m^2/s}.
   $$
   Shear amplifies effective axial diffusion by more than $191\times$!

3. **Outlet plug width (standard deviation $\sigma_x$ and $4\sigma_x$ band width):**
   $$
   \sigma_x = \sqrt{2 D_{\mathrm{eff}} t_{\mathrm{res}}} = \sqrt{2 (9.574 \times 10^{-8})(20.0)} = 1.957 \times 10^{-3}\ \mathrm{m} = 1.96\ \mathrm{mm}.
   $$
   The $4\sigma_x$ peak width spans $7.83\ \mathrm{mm}$—nearly $20\%$ of the $40\ \mathrm{mm}$ channel! By contrast, switching from pressure-driven Poiseuille flow to plug-like electro-osmotic flow (Lesson 9) eliminates the shear term entirely, shrinking $\sigma_x$ to $\sqrt{2(5.0 \times 10^{-10})(20.0)} = 0.141\ \mathrm{mm}$ ($13.8\times$ sharper).

## Regimes and model breakdown

Two critical failure modes limit the parallel-plate Taylor-Aris formula $1/210$. First, **short-time / ballistic regime**: when $t_{\mathrm{res}} \ll h^2/D$, molecules have not yet crossed the channel height, so dispersion is non-Gaussian and depends on initial injection geometry rather than $D_{\mathrm{eff}}$. Second, **sidewall dispersion in finite rectangular channels**: in a real shallow rectangular channel ($w \gg h$), velocity drops to zero at the *sidewalls* over width $w$ as well as at the top/bottom walls over height $h$. Because diffusion across the wider dimension $w$ takes much longer ($\tau_w = w^2/D \gg h^2/D$), sidewall shear adds a geometric prefactor $f(h/w)$ that can increase the dispersion coefficient up to $\sim 8\times$ above $1/210$ (from $1/210 \approx 0.00476$ toward $\approx 0.0379$ for $w \gg h$ once $t \gg w^2/D$, a classic result by Chatwin & Sullivan and Doshi et al.). Always check both $t \gg h^2/D$ and whether sidewall shear contributes before equating a rectangular chip's band broadening to the ideal 1D slit constant. All examples here are original synthetic educational calculations.
