# Ion Implantation Range/Straggle, Gaussian Thermal Diffusion & Etch Selectivity / Anisotropy

## Learning aims

Once photolithography opens windows in a protective mask layer, two complementary sets of microfabrication unit processes sculpt the physical silicon wafer: **doping** (introducing precisely metered boron, phosphorus, or arsenic atoms at controlled depths to build PN junctions, wells, and MOSFET channels) and **etching** (selectively carving away exposed dielectric, metal, or silicon without destroying the underlying substrate or the masking stencil). Modern fabs rely on energetic **ion implantation** followed by **rapid thermal annealing (RTA)** for sub-percent dopant dose precision, paired with wet chemical, crystallographic KOH, and plasma **reactive-ion etching (RIE / Bosch DRIE)** for pattern transfer. This lesson derives Gaussian ion-implantation depth profiles and junction depths $x_j$, quantifies Fickian thermal drive-in diffusion lengths $L_D = 2\sqrt{D t}$ and quadrature profile broadening $\sigma_{\mathrm{eff}}$, analyzes etch selectivity mask-loss budgets and anisotropy $A_f$, and contrasts isotropic wet etching, $\{111\}$-stopping KOH silicon etching, and time-multiplexed Bosch DRIE.

## Ion implantation physics, axial channeling, and thermal activation

In an ion implanter, dopant source gases are ionized, mass-separated through an analyzing magnet (selecting pure $^{11}\mathrm{B}^+$, $^{31}\mathrm{P}^+$, or $^{75}\mathrm{As}^+$), accelerated electrostatically to kinetic energies between $1\ \mathrm{keV}$ and $1\ \mathrm{MeV}$, and rastered uniformly across the silicon wafer. Integrating the electrical ion beam current directly inside a Faraday cup meters total implanted **dose** $Q_d$ (in $\mathrm{ions/cm^2}$) to better than $\pm 1\%$ precision—far tighter than historic high-temperature chemical predeposition furnaces.

As each energetic ion plunges into silicon, it loses energy through two mechanisms: inelastic **electronic stopping** (viscous drag against bound/valence electrons) and discrete **nuclear stopping** (billiard-ball elastic collisions with silicon nuclei that knock lattice atoms off their sites and scatter the ion laterally). Averaging millions of random collision trajectories produces a nearly **Gaussian depth profile** characterized by two stopping moments—mean **projected range** $R_p$ (peak depth, rising with implant energy and falling with heavier ion mass) and longitudinal **straggle** $\Delta R_p$ (standard deviation of stopping depth):

$$
N(x) = \frac{Q_d}{\sqrt{2\pi}\,\Delta R_p}\,\exp\!\left[-\frac{(x - R_p)^2}{2\,\Delta R_p^2}\right] = N_{\mathrm{peak}}\,\exp\!\left[-\frac{(x - R_p)^2}{2\,\Delta R_p^2}\right], \qquad N_{\mathrm{peak}} = \frac{Q_d}{\sqrt{2\pi}\,\Delta R_p}.
$$

Two critical physical steps accompany every ion implant:
1. **$7^\circ$ wafer tilt to prevent axial channeling:** Single-crystal silicon viewed straight down the $\langle 100 \rangle$ axis looks like open bowling alleys between atomic columns. Ions entering along these open crystallographic axes glide far deeper than $R_p$ via gentle glancing collisions, creating uncontrolled deep **channeling tails**. Tilting the wafer $\approx 7^\circ$ off-axis (with a modest twist angle) and often growing a thin sacrificial screen oxide randomizes impact angles so silicon appears amorphous to incoming ions.
2. **Post-implant rapid thermal annealing (RTA):** As-implanted dopants sit mostly in electrically inactive interstitial sites surrounded by heavy nuclear-stopping crystal damage (even an amorphous surface layer). Brief high-temperature annealing ($950\text{–}1050\ ^\circ\mathrm{C}$ for seconds in RTA) recrystallizes the silicon lattice by solid-phase epitaxy and moves dopants onto electrically active substitutional sites while minimizing unwanted thermal spreading.

## Derivation: junction depth, drive-in broadening, etch selectivity, and anisotropy

When an opposite-type dopant profile $N(x)$ is implanted into a uniformly doped background wafer of concentration $N_B$, the metallurgical **PN junction depth** $x_j > R_p$ forms where $N(x_j) = N_B$. Substituting into the Gaussian profile and solving algebraically for $x_j$ yields:

$$
\frac{N_B}{N_{\mathrm{peak}}} = \exp\!\left[-\frac{(x_j - R_p)^2}{2\,\Delta R_p^2}\right] \implies x_j = R_p + \Delta R_p\,\sqrt{2\ln\!\left(\frac{N_{\mathrm{peak}}}{N_B}\right)}.
$$

Notice the gentle square-root-logarithmic sensitivity to background doping: raising $N_{\mathrm{peak}} / N_B$ by an order of magnitude from $100$ to $1000$ increases the straggle multiplier only from $\sqrt{2\ln 100} = 3.035$ to $\sqrt{2\ln 1000} = 3.717$.

During any subsequent high-temperature furnace step or RTA of duration $t$ with temperature-activated dopant diffusivity $D(T) = D_0 \exp(-E_a / (k_B T))$, dopants evolve according to Fick's second law $\partial N / \partial t = D\,\partial^2 N / \partial x^2$. Convolving the initial Gaussian implant (variance $\Delta R_p^2$) with the Gaussian Green's function of 1D thermal diffusion (variance $2 D t$) preserves a Gaussian shape whose variances add strictly in **quadrature** (assuming reflective surface effects are small for $R_p \gg \Delta R_p$):

$$
\sigma_{\mathrm{eff}} = \sqrt{\Delta R_p^2 + 2 D t}, \qquad L_D = 2\sqrt{D t},
$$

where $L_D = 2\sqrt{D t}$ is the characteristic **thermal diffusion length** (which enters directly into the complementary error function $\mathrm{erfc}(x / L_D)$ for constant-surface-concentration predeposition and the Gaussian $\exp(-x^2 / L_D^2)$ for fixed-dose surface drive-in). Every high-temperature process step after implantation contributes to the cumulative **thermal budget** $\int D(T(t))\,\mathrm{d}t$, which is why modern CMOS flows execute high-temperature well drive-ins and field oxidations **first** and shallow source/drain implants and low-temperature metal depositions **last**.

Now turn to pattern transfer by **etching**. Two dimensionless metrics govern every wet or plasma etch recipe:
1. **Etch selectivity** $S = R_{\mathrm{film}} / R_{\mathrm{mask}}$ (or $R_{\mathrm{film}} / R_{\mathrm{stop}}$ against an underlying stop layer): Because thin-film thickness and etch rate vary slightly across a wafer, real etch processes include an **over-etch margin** $f_{\mathrm{oe}}$ (typically $10\text{–}30\%$) so the thickest spots clear completely. The total mask thickness $\Delta h_{\mathrm{mask}}$ consumed while clearing target film thickness $h_f$ with over-etch fraction $f_{\mathrm{oe}}$ is:
   $$
   \Delta h_{\mathrm{mask}} = \frac{h_f\,(1 + f_{\mathrm{oe}})}{S}.
   $$
   Poor selectivity ($S \approx 1\text{–}2$) consumes resist as fast as the film, forcing hard masks ($\mathrm{SiO_2}$, $\mathrm{Si_3N_4}$, or metal) for deep silicon etching.
2. **Degree of anisotropy** $A_f$, comparing vertical etch rate $R_v$ to lateral undercut rate $R_h$ beneath the mask edge:
   $$
   A_f = 1 - \frac{R_h}{R_v} \qquad \left(A_{f,\%} = 100\left(1 - \frac{R_h}{R_v}\right)\right).
   $$
   Purely chemical **isotropic wet etches** (such as hydrofluoric buffered oxide etch on amorphous $\mathrm{SiO_2}$) etch equally in every direction ($R_h = R_v \implies A_f = 0\%$), creating semicircular undercuts unsuitable for dense sub-micron CMOS gates. Two specialized methods overcome isotropic undercut:
   - **Crystallographic wet etching of silicon:** Aqueous potassium hydroxide ($\mathrm{KOH}$) or TMAH etches open $\{100\}$ silicon planes orders of magnitude faster than densely packed $\{111\}$ planes, terminating cleanly on self-limiting $54.74^\circ$ V-grooves and pyramidal pressure-sensor diaphragms!
   - **Plasma reactive-ion etching (RIE) and Bosch DRIE:** Directional ion bombardment across a plasma sheath vertically enhances chemical etching on trench floors while leaving vertical sidewalls unbombarded ($A_f \to 90\text{–}100\%$). For high-aspect-ratio MEMS ($20:1$ to $50:1$ vertical trenches), **Bosch deep RIE (DRIE)** alternates rapid isotropic $\mathrm{SF_6}$ silicon-etch pulses with conformal $\mathrm{C_4F_8}$ fluorocarbon sidewall passivation pulses; vertical ions clear polymer only off the trench floor each cycle, carving vertical silicon beams with nanometer-scale sidewall scallops.

## Fully worked example

Evaluate five doping and etching specifications for a synthetic planar microdevice process flow:

1. **As-implanted Gaussian junction depth:** An implant has $R_p = 120.0\ \mathrm{nm}$, straggle $\Delta R_p = 40.0\ \mathrm{nm}$, and peak-to-background ratio $N_{\mathrm{peak}} / N_B = 1000$. Computing $\sqrt{2\ln(1000)} = \sqrt{13.8155} = 3.7169$ gives:
   $$
   x_j = 120.0 + (40.0)(3.7169) = 120.0 + 148.68 = 268.68\ \mathrm{nm}.
   $$
   A deeper implant with $R_p = 150.0\ \mathrm{nm}$, $\Delta R_p = 50.0\ \mathrm{nm}$, and $N_{\mathrm{peak}} / N_B = 100$ ($\sqrt{2\ln 100} = 3.0349$) yields $x_j = 150.0 + 151.74 = 301.74\ \mathrm{nm}$.

2. **Thermal drive-in diffusion length and RTA quadrature broadening:** During a $1.00\ \mathrm{h}$ ($3600\ \mathrm{s}$) furnace anneal with $D = 2.00 \times 10^{-13}\ \mathrm{cm^2/s}$, $D t = 7.20 \times 10^{-10}\ \mathrm{cm}^2$, giving characteristic diffusion length:
   $$
   L_D = 2\sqrt{7.20 \times 10^{-10}\ \mathrm{cm}^2} = 5.367 \times 10^{-5}\ \mathrm{cm} = 536.7\ \mathrm{nm}.
   $$
   In contrast, a brief RTA keeping thermal spreading length $\sqrt{2 D t} = 30.0\ \mathrm{nm}$ broadens an implanted $\Delta R_p = 40.0\ \mathrm{nm}$ profile only modestly in quadrature:
   $$
   \sigma_{\mathrm{eff}} = \sqrt{(40.0)^2 + (30.0)^2} = \sqrt{1600 + 900} = 50.0\ \mathrm{nm}.
   $$

3. **Etch mask consumption with over-etch:** Plasma etching $h_f = 600\ \mathrm{nm}$ of $\mathrm{SiO_2}$ with $20\%$ over-etch ($720\ \mathrm{nm}$ equivalent oxide thickness) at oxide-to-resist selectivity $S = 6.00$ consumes:
   $$
   \Delta h_{\mathrm{mask}} = \frac{600 \times 1.20}{6.00} = 120.0\ \mathrm{nm}
   $$
   of photoresist, requiring at least $\sim 250\text{–}400\ \mathrm{nm}$ starting resist thickness for safety margin against faceting.

4. **Degree of etch anisotropy:** A synthetic RIE recipe measuring $R_v = 400\ \mathrm{nm/min}$ vertically and $R_h = 60\ \mathrm{nm/min}$ laterally achieves:
   $$
   A_{f,\%} = 100\left(1 - \frac{60}{400}\right) = 85.0\%.
   $$

## Regimes and model breakdown

Four advanced process phenomena depart from 1D Gaussian and constant-rate etch models:

- **Transient enhanced diffusion (TED):** Excess silicon interstitials knocked free during implantation temporarily accelerate boron diffusivity by orders of magnitude during early RTA seconds, requiring spike or millisecond laser anneals in ultra-shallow junctions.
- **Pearson IV skewness:** Real implant profiles are slightly asymmetric (skewed toward the surface for light boron ions and deeper for heavy arsenic ions), motivating four-moment Pearson IV distributions in TCAD.
- **RIE lag (aspect-ratio-dependent etching, ARDE):** Narrow high-aspect-ratio trenches etch noticeably slower than wide open trenches because neutral radicals and etch byproducts experience Knudsen transport conductance bottlenecks.
- **Microloading and plasma damage:** Large exposed etch areas deplete reactive plasma species globally (loading effect), while energetic ion charging can damage thin MOSFET gate oxides (antenna effect) unless protection diodes bleed charge during etching.

All implant, diffusion, and etch parameters here are `synthetic-original` teaching models from an AI-assisted personal hobby and learning STEM project; they are unreviewed, formative-only, and strictly non-operational, conferring **zero** cleanroom chemical-safety authorization (explicitly no hydrofluoric-acid HF, $\mathrm{KOH}$, $\mathrm{SF_6}$, or toxic arsine/phosphine/diborane gas-handling approval), zero foundry tape-out sign-off, and zero academic credit.
