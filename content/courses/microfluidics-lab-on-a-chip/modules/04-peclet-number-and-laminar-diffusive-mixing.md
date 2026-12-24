# Péclet Number, Laminar Co-Flow & Diffusive Mixing Length

## Learning aims

In macroscopic vessels, turbulent eddies fold fluid filaments rapidly until molecular diffusion erases concentration gradients over milliseconds. In microfluidic channels ($Re \ll 1$), turbulence does not exist: two parallel reagent streams entering a Y-junction or T-sensor flow side by side with a razor-sharp interface, exchanging solute solely by molecular diffusion across the channel width. This lesson derives the dimensionless Péclet number $Pe$, calculates transverse diffusive mixing time and axial mixing length $L_{\mathrm{mix}}$, demonstrates why simple Y-channels require impractically long channels at high flow speeds, and quantifies multi-lamination and chaotic-advection mixing acceleration.

## Advection versus diffusion: the Péclet number

Dilute solute transport in an incompressible steady velocity field $\mathbf{u}$ obeys the advection-diffusion equation:

$$
\mathbf{u} \cdot \nabla c = D \nabla^2 c,
$$

where $c$ is solute concentration ($\mathrm{mol/m^3}$) and $D$ is molecular diffusivity ($\mathrm{m^2/s}$). Consider a microchannel of width $w$ carrying mean axial velocity $U$. Scaling axial distance by channel length $L$ and transverse distance by width $w$ compares two characteristic time scales:
- **Convective transit time** over a distance equal to channel width $w$: $\tau_{\mathrm{adv}} = w / U$.
- **Transverse diffusive time** across the channel width: $\tau_{\mathrm{diff}} \sim w^2 / D$.

Their ratio defines the dimensionless **Péclet number**:

$$
Pe = \frac{\tau_{\mathrm{diff}}}{\tau_{\mathrm{adv}}} = \frac{U w}{D}.
$$

When $Pe \ll 1$, diffusion outpaces convection and concentration profiles smooth out within a single channel width. When $Pe \gg 1$—the typical microfluidic regime for small molecules ($D \sim 10^{-10}\text{–}10^{-9}\ \mathrm{m^2/s}$) and even more strongly for proteins ($D \sim 10^{-11}\ \mathrm{m^2/s}$)—convection sweeps fluid downstream far faster than solute can diffuse laterally, creating long unmixed laminar interfaces.

## Derivation: laminar co-flow mixing length and multi-lamination scaling

Consider a symmetric Y-junction co-flow mixer of total width $w$ in which two equal-flow streams (buffer on $0 < y < w/2$ and solute at concentration $c_0$ on $w/2 < y < w$) travel axially at plug-approximated mean speed $U$. At the inlet ($x = 0$), the step concentration profile must diffuse across a characteristic half-width distance $w_{\mathrm{diff}} = w/2$ to reach near-uniformity across the cross-section.

From Einstein's one-dimensional random-walk relation, the mean-square displacement of molecules after time $t$ is $\langle \Delta y^2 \rangle = 2Dt$. Setting the root-mean-square diffusion distance equal to the stream half-width $w_{\mathrm{diff}} = w/2$ gives the characteristic diffusive mixing time:

$$
t_{\mathrm{mix}} = \frac{w_{\mathrm{diff}}^2}{2D} = \frac{(w/2)^2}{2D} = \frac{w^2}{8D}.
$$

During this time $t_{\mathrm{mix}}$, the fluid advances axially by the **diffusive mixing length** $L_{\mathrm{mix}} = U t_{\mathrm{mix}}$:

$$
L_{\mathrm{mix}} = U\,\frac{w_{\mathrm{diff}}^2}{2D} = \frac{U w^2}{8D} = \frac{1}{8}\,Pe\,w.
$$

(Note: Different textbooks define the completeness criterion using the full channel width $w_{\mathrm{diff}} = w$, giving $L_{\mathrm{mix,full}} = U w^2 / (2D) = \tfrac{1}{2} Pe\,w$, or the first Fourier mode decay $c \sim e^{-\pi^2 D t / w^2}$, giving $L_{90\%} \approx \frac{\ln 10}{\pi^2} Pe\,w \approx 0.233\,Pe\,w$. Always declare the exact convention—half-width $w_{\mathrm{diff}} = w/2$, full-width $w$, or $90\%$ Fourier variance decay—before quoting a mixing length!)

In this course's quantitative benchmarks, we adopt the symmetric Y-channel half-width convention $w_{\mathrm{diff}} = w/(2N)$ for an $N$-lamella interdigitated co-flow stream, so that:

$$
t_{\mathrm{mix}} = \frac{w_{\mathrm{diff}}^2}{2D} = \frac{w^2}{8 N^2 D}, \qquad L_{\mathrm{mix}} = U t_{\mathrm{mix}} = \frac{U w^2}{8 N^2 D} = \frac{Pe\,w}{8 N^2}.
$$

This equation exposes the dramatic power of **hydrodynamic multi-lamination** (splitting the two reagents into $N$ alternating parallel sheets across the same total width $w$):
- Splitting into $N = 2$ pairs ($4$ thin sheets, $w_{\mathrm{diff}} = w/4$) cuts the required mixing length by $N^2 = 4$ (relative to $N=1$)!
- Splitting into $N = 4$ pairs ($w_{\mathrm{diff}} = w/8$) cuts mixing length by $N^2 = 16$!
- Splitting into $N = 10$ pairs cuts mixing length by $100\times$ without changing flow rate or Reynolds number.

An alternative strategy, **staggered herringbone passive chaotic advection** (Stroock-type floor grooves), folds streamlines exponentially so striation thickness shrinks as $\ell_s(x) \sim w e^{-x/\lambda_{\mathrm{fold}}}$, reducing the mixing length from linear $L_{\mathrm{mix}} \propto Pe$ down to logarithmic scaling $L_{\mathrm{mix}} \propto \ln(Pe)$.

## Fully worked example

An aqueous Y-channel mixer ($N = 1$, $w = 100\ \mu\mathrm{m}$, $h = 50\ \mu\mathrm{m}$) carries two symmetric streams at mean velocity $U = 2.0\ \mathrm{mm/s}$ ($Q = Uwh = 2.0 \times 10^{-3} \times 1.0 \times 10^{-4} \times 5.0 \times 10^{-5} = 1.0 \times 10^{-11}\ \mathrm{m^3/s} = 0.60\ \mu\mathrm{L/min}$).

1. **Small-molecule dye ($D = 500\ \mu\mathrm{m^2/s} = 5.0 \times 10^{-10}\ \mathrm{m^2/s}$):**
   $$
   Pe = \frac{U w}{D} = \frac{(2.0 \times 10^{-3})(1.0 \times 10^{-4})}{5.0 \times 10^{-10}} = 400.0.
   $$
   With half-width $w_{\mathrm{diff}} = w/2 = 50\ \mu\mathrm{m}$, the diffusive mixing time is
   $$
   t_{\mathrm{mix}} = \frac{(50\ \mu\mathrm{m})^2}{2(500\ \mu\mathrm{m^2/s})} = 2.50\ \mathrm{s},
   $$
   and the required axial mixing length is
   $$
   L_{\mathrm{mix}} = U t_{\mathrm{mix}} = (2.0\ \mathrm{mm/s})(2.50\ \mathrm{s}) = 5.00\ \mathrm{mm} = \frac{400 \times 0.10\ \mathrm{mm}}{8}.
   $$

2. **Globular protein ($D = 50\ \mu\mathrm{m^2/s} = 5.0 \times 10^{-11}\ \mathrm{m^2/s}$):** Because diffusivity is $10\times$ smaller, $Pe = 4000$, $t_{\mathrm{mix}} = 25.0\ \mathrm{s}$, and $L_{\mathrm{mix}} = 50.0\ \mathrm{mm}$—requiring a $5\ \mathrm{cm}$ serpentine track just to mix a $100\ \mu\mathrm{m}$ channel!

3. **Effect of $N = 5$ multi-lamination on the protein stream:** Splitting the same $100\ \mu\mathrm{m}$ width into $N = 5$ alternating lamella pairs shrinks $w_{\mathrm{diff}} = 100 / 10 = 10\ \mu\mathrm{m}$, cutting the protein mixing length by $5^2 = 25\times$ from $50.0\ \mathrm{mm}$ down to $2.00\ \mathrm{mm}$.

## Regimes and model breakdown

The plug-velocity mixing length $L_{\mathrm{mix}} = U w_{\mathrm{diff}}^2 / (2D)$ treats axial speed as uniform across the cross-section. Near the top and bottom walls of a pressure-driven Poiseuille channel, velocity drops toward zero, so solutes near the walls spend much longer inside the channel and diffuse farther laterally than centerline fluid—creating the characteristic "butterfly" broadening profile observed by fluorescence microscopy (where the near-wall interdiffusion zone scales as $x^{1/3}$ rather than $x^{1/2}$!). Moreover, at high $Pe$ inside curved serpentine mixers, secondary Dean vortices alter mixing beyond pure diffusion once the Dean number $De = Re\sqrt{D_h / (2R_{\mathrm{curve}})}$ exceeds roughly $10$. Conversely, when $Pe \lesssim 1$, axial diffusion along $x$ can no longer be neglected relative to advection. All calculations here are synthetic educational models and do not constitute validated chemical or clinical assay protocols.
