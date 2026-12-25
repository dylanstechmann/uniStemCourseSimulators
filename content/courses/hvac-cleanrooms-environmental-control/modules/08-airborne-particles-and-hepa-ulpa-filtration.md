# Airborne Particle Size Distributions, Single-Fiber Mechanics & HEPA/ULPA MPPS Filtration

## Learning aims

Ordinary HVAC comfort filters (MERV 8–13) protect heating coils from lint and large pollen grains, whereas semiconductor, optics, and sterile-research cleanrooms must strip sub-micrometer aerosols down to fewer than a few thousand particles per cubic meter. Surprisingly, fibrous High-Efficiency Particulate Air (**HEPA**) and Ultra-Low Penetration Air (**ULPA**) filters do **not** act like kitchen sieves whose pores are smaller than the particles they trap; in fact, their inter-fiber gaps are often $5\times$ to $50\times$ wider than a $0.1\ \mu\mathrm{m}$ particle, and they actually capture *very small* nanoparticles better than $0.2\ \mu\mathrm{m}$ particles! This module develops airborne particle size distributions, derives the four single-fiber capture mechanisms that create the **Most Penetrating Particle Size (MPPS)** dip, derives exponential fibrous-media penetration and filter **Figure of Merit (FOM)**, evaluates multi-stage series filtration, and proves mathematically why a minuscule $0.1\%$ gasket bypass leak destroys a $99.995\%$ HEPA filter.

## Airborne particle size distributions and cleanroom reference scaling

Ambient urban outdoor air typically holds $10^7$ to $10^8$ particles per cubic meter with diameter $d \ge 0.5\ \mu\mathrm{m}$ and orders of magnitude more ultrafine combustion aerosols below $0.1\ \mu\mathrm{m}$. Across the accumulation-to-coarse range ($0.1\ \mu\mathrm{m} \le d \le 5.0\ \mu\mathrm{m}$), cumulative airborne particle concentrations $C_n(d)$ ($\mathrm{particles/m^3}$ of diameter $\ge d$) follow a steep inverse power law. As an illustrative educational reference model inspired by cleanroom classification scaling (not a certification standard!), cumulative concentration scales with integer class index $N$ as

$$
C_n(d) = 10^N \left(\frac{0.1}{d_{\mu\mathrm{m}}}\right)^{2.08}.
$$

Evaluating this synthetic reference scaling at $d = 0.5\ \mu\mathrm{m}$ gives $(0.1/0.5)^{2.08} = 0.03517$:
- For illustrative index $N = 5$ (ISO-Class-5-like regime): $C_n(0.5\ \mu\mathrm{m}) \approx 3{,}517\ \mathrm{particles/m^3}$ (conventionally rounded to $3{,}520\ \mathrm{m^{-3}}$).
- For $N = 6$: $35{,}200\ \mathrm{m^{-3}}$; for $N = 7$: $352{,}000\ \mathrm{m^{-3}}$; for $N = 8$: $3{,}520{,}000\ \mathrm{m^{-3}}$.
Each step of one class index represents exactly a $10\times$ reduction in allowable particle concentration, while moving from $0.5\ \mu\mathrm{m}$ down to $0.1\ \mu\mathrm{m}$ multiplies particle counts by $28.4\times$.

## Derivation: single-fiber mechanics, exponential media penetration, FOM, and bypass leaks

### 1. Single-fiber capture mechanisms and the MPPS minimum

Air flows around cylindrical glass microfibers (diameter $d_f \approx 0.5\text{ to }3\ \mu\mathrm{m}$) inside a pleated HEPA mat at very low **media face velocity** ($U_0 \approx 0.02\text{ to }0.05\ \mathrm{m/s}$, achieved by packing $15\text{ to }30\ \mathrm{m^2}$ of pleated paper into a $0.6\ \mathrm{m} \times 0.6\ \mathrm{m}$ frame!). Once a sub-micrometer particle touches a fiber, van der Waals adhesion locks it permanently in place. Three mechanical transport modes drive particles onto fibers (plus electrostatic attraction in electret filters):

1. **Brownian diffusion ($d < 0.1\ \mu\mathrm{m}$):** Random molecular bombardment makes tiny nanoparticles wander erratically across streamlines onto nearby fibers. Single-fiber diffusive efficiency scales inversely with the fiber Péclet number $Pe_f = U_0 d_f / D_p$:
   $$
   \eta_D \propto Pe_f^{-2/3} \propto \left(\frac{D_p}{U_0 d_f}\right)^{2/3}.
   $$
   Because particle diffusivity $D_p \propto 1/d$ (and even faster in the Cunningham slip regime), diffusive capture **increases sharply as particles get smaller** and as air velocity $U_0$ decreases!

2. **Direct interception ($0.1\text{ to }1.0\ \mu\mathrm{m}$):** A finite-sized particle following a streamline that passes within one particle radius $d/2$ of the fiber surface grazes the fiber and sticks. Efficiency scales with interception parameter $R = d / d_f$ roughly as $\eta_R \propto R^2 / (1 + R)$.

3. **Inertial impaction ($d > 0.5\ \mu\mathrm{m}$):** Massive particles cannot follow sharp streamline curvature around a fiber and slam into it. Efficiency grows with the Stokes number $Stk = \rho_p d^2 C_c U_0 / (18 \mu d_f)$.

Because Brownian diffusion falls with increasing $d$ while interception and impaction rise with $d$, their combined single-fiber efficiency $\eta_\Sigma \approx 1 - (1 - \eta_D)(1 - \eta_R)(1 - \eta_I)$ exhibits a distinct **valley**—the **Most Penetrating Particle Size (MPPS)**, typically located between $0.12\ \mu\mathrm{m}$ and $0.30\ \mu\mathrm{m}$ for HEPA/ULPA glass-fiber media! Rating HEPA filters strictly at their MPPS guarantees equal or higher efficiency for *both* smaller viruses/nanoparticles and larger bacteria/skin flakes.

### 2. Macroscopic penetration and filter Figure of Merit (FOM)

Integrating particle removal across differential filter mat thickness $dz$ with fiber solid-volume fraction (solidity) $\alpha$, fiber diameter $d_f$, and combined single-fiber efficiency $\eta_\Sigma$ gives a first-order spatial decay:

$$
\frac{dC}{dz} = -\frac{4 \alpha \eta_\Sigma}{\pi d_f (1 - \alpha)}\,C.
$$

Integrating from $z = 0$ to total mat thickness $Z$ yields the macroscopic **penetration** $P = C_{\mathrm{out}} / C_{\mathrm{in}}$ and filtration **efficiency** $\eta = 1 - P$:

$$
P = \exp\!\left(-\frac{4 \alpha \eta_\Sigma Z}{\pi d_f (1 - \alpha)}\right), \qquad \eta = 1 - P.
$$

Typical cleanroom grades evaluated at MPPS include H13 HEPA ($\eta \ge 99.95\%$, $P \le 0.0005$), H14 HEPA ($\eta \ge 99.995\%$, $P \le 0.00005$), and U15 ULPA ($\eta \ge 99.9995\%$, $P \le 0.000005$). Because thickening the mat $Z$ reduces penetration exponentially while raising viscous pressure drop $\Delta P$ linearly, media designers compare competing filter papers using the **Figure of Merit** (also called quality factor, in $\mathrm{Pa^{-1}}$):

$$
\mathrm{FOM} = \frac{-\ln P}{\Delta P}.
$$

A filter medium with higher $\mathrm{FOM}$ delivers lower particle penetration per Pascal of fan pressure drop!

### 3. Multi-stage series filtration and catastrophic gasket bypass leaks

When $k$ independent filters operate in series (for instance, a MERV-13 prefilter protecting a final H14 HEPA filter from premature dust loading), particles escaping stage 1 enter stage 2, so total penetration multiplies:

$$
P_{\mathrm{tot}} = \prod_{k=1}^{m} P_k = \prod_{k=1}^{m} (1 - \eta_k), \qquad \eta_{\mathrm{tot}} = 1 - P_{\mathrm{tot}}.
$$

Now consider the opposite configuration—a **parallel bypass leak** around a damaged frame gasket or media pinhole carrying fraction $f_{\mathrm{bypass}}$ of total airflow unfiltered ($P_{\mathrm{leak}} = 1$) while fraction $(1 - f_{\mathrm{bypass}})$ passes through intact media ($P_{\mathrm{media}} = 1 - \eta_{\mathrm{media}}$):

$$
P_{\mathrm{eff}} = (1 - f_{\mathrm{bypass}})\,P_{\mathrm{media}} + f_{\mathrm{bypass}}, \qquad \eta_{\mathrm{eff}} = 1 - P_{\mathrm{eff}}.
$$

Look at the brutal arithmetic: if an H14 HEPA filter ($P_{\mathrm{media}} = 0.00005$, $\eta = 99.995\%$) suffers just a **$0.1\%$ gasket bypass leak** ($f_{\mathrm{bypass}} = 0.001$), its effective penetration explodes by a factor of $21\times$ to $P_{\mathrm{eff}} = 0.999(0.00005) + 0.001 = 0.001050$ ($\eta_{\mathrm{eff}} = 99.895\%$)—downgrading an expensive H14 filter below even H13 performance! That is why installed HEPA housings require perimeter seal integrity and in-place aerosol leak scanning rather than trusting factory paper certificates alone.

## Fully worked example

Analyze a synthetic cleanroom terminal filter assembly comprising a MERV-13 prefilter ($\eta_1 = 0.85$ at $0.3\ \mu\mathrm{m}$, $\Delta P_1 = 90\ \mathrm{Pa}$) followed by an H14 HEPA filter ($\eta_2 = 0.99995$ at MPPS, media thickness $Z = 0.50\ \mathrm{mm}$, solidity $\alpha = 0.08$, fiber diameter $d_f = 1.2\ \mu\mathrm{m}$, $\Delta P_2 = 220\ \mathrm{Pa}$).

1. **Single-fiber efficiency implied by H14 penetration ($P_2 = 0.00005$):**
   Taking $-\ln(0.00005) = 9.9035$ and solving $\frac{4 \alpha \eta_\Sigma Z}{\pi d_f (1 - \alpha)} = 9.9035$:
   $$
   \eta_\Sigma = \frac{9.9035\,\pi\,(1.2 \times 10^{-6})(1 - 0.08)}{4(0.08)(5.0 \times 10^{-4})} = \frac{3.435 \times 10^{-5}}{1.60 \times 10^{-4}} = 0.2147.
   $$
   Each individual glass fiber intercepts only $21.5\%$ of approaching MPPS particles, yet hundreds of stacked fiber layers compound exponentially to $99.995\%$ overall capture!

2. **Filter Figure of Merit ($\mathrm{FOM}$):**
   $$
   \mathrm{FOM}_2 = \frac{-\ln(0.00005)}{220\ \mathrm{Pa}} = \frac{9.9035}{220} = 0.04502\ \mathrm{Pa^{-1}}.
   $$
   Compare an alternative high-resistance ULPA medium ($P = 0.000005$, $-\ln P = 12.206$, $\Delta P = 340\ \mathrm{Pa}$): $\mathrm{FOM} = 0.03590\ \mathrm{Pa^{-1}}$—tighter efficiency at a steeper fan-power cost per decade of removal.

3. **Series combination (MERV-13 + intact H14 HEPA):**
   $$
   P_{\mathrm{tot}} = (1 - 0.85)(1 - 0.99995) = 0.15 \times 0.00005 = 7.5 \times 10^{-6} \implies \eta_{\mathrm{tot}} = 99.99925\%.
   $$
   The prefilter removes $85\%$ of coarse dust mass before it ever reaches the HEPA pleats, extending HEPA service life by roughly $5\times$ to $8\times$.

4. **Impact of a $0.20\%$ frame gasket bypass leak ($f_{\mathrm{bypass}} = 0.0020$) on the H14 HEPA alone:**
   $$
   P_{\mathrm{eff}} = (1 - 0.0020)(0.00005) + 0.0020 = 0.0020499 \implies \eta_{\mathrm{eff}} = 99.795\%.
   $$
   Penetration increases by a factor of $41.0\times$!

## Regimes, failure modes, and scope boundaries

Fibrous filtration theory fails or requires modification when: (i) **electret (electrostatically charged) filter media** degrade upon exposure to alcohol vapor, oily aerosols, or high humidity, dropping efficiency sharply without changing $\Delta P$; (ii) **dust-cake loading** raises $\Delta P$ over service life while actually *increasing* efficiency until pinhole rupture occurs; (iii) **excessive face velocity** shifts the MPPS downward and degrades Brownian diffusion; and (iv) **gaseous chemical vapors (VOCs, acid fumes)** pass right through particulate HEPA filters at $0\%$ capture, requiring activated carbon or chemisorbent beds instead. All filtration metrics here are synthetic educational models and do not constitute ISO 14644 cleanroom certification, IEST-RP-CC001 filter qualification, or biosafety cabinet field testing.
