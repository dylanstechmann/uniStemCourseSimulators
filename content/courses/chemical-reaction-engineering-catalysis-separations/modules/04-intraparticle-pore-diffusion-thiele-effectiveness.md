# Intraparticle Pore Diffusion (Knudsen vs. Molecular), Thiele Modulus & Spherical Effectiveness Factor

## Learning aims

Most high-surface-area heterogeneous catalysts place more than $99\%$ of their active sites inside internal nanometer-to-micrometer pore networks rather than on the exterior pellet shell. To reach those interior sites, reactant molecules must diffuse inward through tortuous, constricted pores while simultaneously reacting along the pore walls. When internal reaction outpaces pore diffusion, reactant concentration plunges sharply toward the pellet core, leaving the inner catalyst volume starved and underutilized. This module models coupled intraparticle diffusion and reaction from first principles: contrasting bulk molecular diffusion against wall-dominated **Knudsen diffusion** via the Bosanquet resistance formula, incorporating porous-solid voidage ($\varepsilon_p$), tortuosity ($\tau_p$), and constriction ($\sigma_c$) into the effective diffusivity $D_e$, solving the spherical steady-state reaction–diffusion boundary-value problem to obtain the **Thiele modulus ($\phi$)** and exact **spherical effectiveness factor ($\eta$)**, and unifying slab, cylinder, and sphere geometries through the Aris generalized modulus.

## Pore diffusion mechanisms and effective diffusivity $D_e$

Inside a catalyst pellet with average cylindrical pore diameter $d_{\mathrm{pore}}$, the transport regime depends on the **Knudsen number** $\mathrm{Kn} = \lambda_{\mathrm{mfp}} / d_{\mathrm{pore}}$, the ratio of gas molecular mean free path $\lambda_{\mathrm{mfp}}$ to pore diameter:

1. **Bulk molecular diffusion ($\mathrm{Kn} \ll 1$, macropores $d_{\mathrm{pore}} > 50\ \mathrm{nm}$ at atmospheric or elevated pressure):** Molecule–molecule collisions dominate; binary diffusivity scales as $D_{AB} \propto T^{3/2} / P$.
2. **Knudsen diffusion ($\mathrm{Kn} \gg 1$, mesopores $2$–$50\ \mathrm{nm}$ at low-to-moderate gas pressure):** Molecules collide with pore walls far more frequently than with one another. Kinetic theory of gases yields the exact SI **Knudsen diffusivity** directly proportional to pore diameter and mean molecular speed $\bar{v} = \sqrt{8 R_g T / (\pi M_A)}$:
   $$
   D_K = \frac{d_{\mathrm{pore}}}{3}\sqrt{\frac{8\,R_g\,T}{\pi\,M_A}},
   $$
   where $d_{\mathrm{pore}}$ is in $\mathrm{m}$, $R_g = 8.3145\ \mathrm{J/(mol\cdot K)}$, $T$ is absolute temperature ($\mathrm{K}$), and $M_A$ is molar mass in $\mathrm{kg/mol}$. Notice that $D_K$ is completely **independent of total pressure $P$** and scales weakly as $T^{1/2}$!
3. **Transition regime ($\mathrm{Kn} \sim 1$):** Molecular and wall collisions act as additive momentum resistances in series, combined by the **Bosanquet interpolation formula**:
   $$
   \frac{1}{D_{\mathrm{pore}}} = \frac{1}{D_{AB}} + \frac{1}{D_K} \implies D_{\mathrm{pore}} = \frac{D_{AB}\,D_K}{D_{AB} + D_K}.
   $$

Because diffusion occurs only through open pore cross-sections (porosity $\varepsilon_p < 1$), follows winding non-straight channels (tortuosity factor $\tau_p > 1$, typically $2$ to $6$), and narrows at pore throats (constriction factor $\sigma_c \le 1$), the macroscopic pellet-averaged **effective diffusivity** $D_e$ is substantially smaller than $D_{\mathrm{pore}}$:

$$
D_e = \frac{\varepsilon_p\,\sigma_c}{\tau_p}\,D_{\mathrm{pore}}.
$$

For liquid-filled pores, molecular mean free paths are sub-nanometer so Knudsen diffusion vanishes, yet hindered steric drag arises whenever solute molecular diameter approaches $d_{\mathrm{pore}}$ ($D_e \approx 10^{-10}$ to $10^{-9}\ \mathrm{m^2/s}$, four orders of magnitude slower than gas-phase pore diffusion!).

## Derivation: spherical reaction–diffusion ODE, Thiele modulus, and effectiveness factor

Consider an isothermal spherical catalyst pellet of radius $R_p$ with uniform effective diffusivity $D_e$ catalyzing an irreversible first-order reaction with volumetric intrinsic rate $(-r_v) = k_v C_A$ ($\mathrm{mol/(m^3_{pellet}\cdot s)}$, where $k_v = k_m \rho_p$ links mass-based $k_m$ and pellet density $\rho_p$). Performing a steady-state molar shell balance across a concentric spherical shell from radius $r$ to $r + \Delta r$ equates net inward Fickian diffusive flux to local reaction consumption:

$$
\left.\left(-4\pi r^2 D_e \frac{dC_A}{dr}\right)\right|_r - \left.\left(-4\pi r^2 D_e \frac{dC_A}{dr}\right)\right|_{r+\Delta r} - 4\pi r^2 \Delta r\,k_v C_A = 0.
$$

Dividing by $4\pi \Delta r$ and letting $\Delta r \to 0$ yields the second-order spherical reaction–diffusion boundary-value problem:

$$
\frac{1}{r^2}\frac{d}{dr}\!\left(r^2 \frac{dC_A}{dr}\right) - \frac{k_v}{D_e} C_A = 0, \qquad \left.\frac{dC_A}{dr}\right|_{r=0} = 0, \qquad C_A(R_p) = C_{As}.
$$

Introduce dimensionless concentration $\psi = C_A / C_{As}$, dimensionless radial coordinate $\xi = r / R_p$ ($0 \le \xi \le 1$), and the dimensionless **Thiele modulus** $\phi$:

$$
\phi = R_p \sqrt{\frac{k_v}{D_e}} \implies \frac{1}{\xi^2}\frac{d}{d\xi}\!\left(\xi^2 \frac{d\psi}{d\xi}\right) - \phi^2 \psi = 0.
$$

Physically, $\phi^2 = (k_v R_p^2) / D_e = \tau_{\mathrm{diff}} / \tau_{\mathrm{rxn}}$ is the ratio of characteristic intraparticle diffusion time ($R_p^2 / D_e$) to intrinsic reaction time ($1/k_v$). Applying the standard spherical substitution $u(\xi) = \xi\,\psi(\xi)$ transforms the ODE into the constant-coefficient equation $u'' - \phi^2 u = 0$, whose general solution is $u(\xi) = A_1 \sinh(\phi \xi) + A_2 \cosh(\phi \xi)$. Finiteness of $\psi(0) = u(0)/0$ forces $A_2 = 0$, and the exterior surface condition $\psi(1) = 1$ sets $A_1 = 1/\sinh\phi$, yielding the exact radial concentration profile inside the sphere:

$$
\frac{C_A(r)}{C_{As}} = \frac{R_p}{r}\,\frac{\sinh(\phi\,r/R_p)}{\sinh\phi}.
$$

Now define the **internal effectiveness factor** $\eta$ as the ratio of the actual total molar reaction rate inside the pellet to the hypothetical rate if the entire pellet interior were bathed uniformly at exterior surface concentration $C_{As}$. At steady state, total internal consumption equals the molar diffusive uptake crossing the outer spherical boundary $r = R_p$:

$$
\eta = \frac{4\pi R_p^2 D_e \left.(dC_A/dr)\right|_{r=R_p}}{\frac{4}{3}\pi R_p^3 k_v C_{As}} = \frac{3}{\phi^2}\left.\frac{d\psi}{d\xi}\right|_{\xi=1}.
$$

Differentiating $\psi(\xi) = \sinh(\phi\xi)/(\xi\sinh\phi)$ at $\xi = 1$ gives $\psi'(1) = \phi\coth\phi - 1$, producing the celebrated **exact spherical effectiveness factor**:

$$
\eta(\phi) = \frac{3}{\phi^2}\left(\phi\coth\phi - 1\right).
$$

Inspect the two asymptotic limits:
- **Kinetics-controlled limit ($\phi \ll 1$):** Using the Taylor series $\coth\phi = \frac{1}{\phi} + \frac{\phi}{3} - \frac{\phi^3}{45} + \cdots$, we obtain $\eta \approx 1 - \frac{\phi^2}{15} \to 1$. Diffusion supplies the entire core effortlessly.
- **Strong intraparticle pore-diffusion limit ($\phi \gg 1$):** Because $\coth\phi \to 1$, $\eta \approx \frac{3}{\phi}\left(1 - \frac{1}{\phi}\right) \to \frac{3}{\phi}$. Reaction occurs only inside a thin outer shell of thickness $\delta \sim R_p / \phi$, so observed rate scales inversely with pellet radius ($r_{\mathrm{obs}} = \eta k_v C_{As} \approx \frac{3}{R_p}\sqrt{k_v D_e}\,C_{As}$)!

For arbitrary pellet shapes (flat slab of half-thickness $L$, infinite cylinder of radius $R$, or sphere of radius $R_p$), Rutherford Aris proved that replacing $R_p$ with the volume-to-external-area characteristic length $L_c = V_p / S_p$ defines the **generalized Thiele modulus** $\Phi = L_c \sqrt{k_v / D_e}$ ($L_c = R_p / 3$ for a sphere, $R/2$ for a cylinder, $L$ for a slab) so that *every* geometry collapses onto the single strong-diffusion asymptote $\eta \to 1/\Phi$!

## Fully worked example

Analyze a synthetic porous mesoporous alumina-supported catalyst pellet ($R_p = 2.00\ \mathrm{mm} = 0.200\ \mathrm{cm}$, pore diameter $d_{\mathrm{pore}} = 20.0\ \mathrm{nm}$, porosity $\varepsilon_p = 0.450$, tortuosity $\tau_p = 3.00$, constriction $\sigma_c = 1.00$) running a benign first-order gas reaction ($k_v = 1.35\ \mathrm{s^{-1}}$) at $T = 500.0\ \mathrm{K}$ with benign gas surrogate molar mass $M_A = 0.04401\ \mathrm{kg/mol}$.

1. **Knudsen pore diffusivity $D_K$ at $500\ \mathrm{K}$:**
   Mean molecular speed is
   $$
   \bar{v} = \sqrt{\frac{8 \times 8.3145 \times 500.0}{\pi \times 0.04401}} = \sqrt{240{,}558} = 490.47\ \mathrm{m/s}.
   $$
   Multiplying by $d_{\mathrm{pore}}/3 = (2.00 \times 10^{-8}\ \mathrm{m})/3$ gives
   $$
   D_K = \frac{2.00 \times 10^{-8}}{3} \times 490.47 = 3.2698 \times 10^{-6}\ \mathrm{m^2/s} = 0.03270\ \mathrm{cm^2/s}.
   $$

2. **Bosanquet combined and effective diffusivity $D_e$:**
   Suppose a sibling catalyst batch has bulk molecular diffusivity $D_{AB} = 0.200\ \mathrm{cm^2/s}$ and Knudsen diffusivity $D_K = 0.0500\ \mathrm{cm^2/s}$:
   $$
   D_{\mathrm{pore}} = \left(\frac{1}{0.200} + \frac{1}{0.0500}\right)^{-1} = \frac{1}{25.0} = 0.0400\ \mathrm{cm^2/s},
   $$
   $$
   D_e = \frac{\varepsilon_p \sigma_c}{\tau_p} D_{\mathrm{pore}} = \frac{0.450 \times 1.00}{3.00} \times 0.0400 = 0.00600\ \mathrm{cm^2/s}\ (6.00 \times 10^{-7}\ \mathrm{m^2/s}).
   $$

3. **Spherical Thiele modulus and exact effectiveness factor:**
   $$
   \phi = R_p \sqrt{\frac{k_v}{D_e}} = 0.200\ \mathrm{cm} \times \sqrt{\frac{1.35\ \mathrm{s^{-1}}}{0.00600\ \mathrm{cm^2/s}}} = 0.200 \times \sqrt{225.0} = 3.000.
   $$
   With $\tanh(3.000) = 0.995055$ ($\coth(3.000) = 1.004970$), the exact spherical effectiveness factor is
   $$
   \eta(3.000) = \frac{3}{3.000^2}\left(3.000 \times 1.004970 - 1\right) = \frac{1}{3}(2.01491) = 0.6716.
   $$
   Nearly one-third ($32.8\%$) of the catalyst interior is underutilized due to pore diffusion! Notice that the simple large-$\phi$ asymptote $3/\phi = 1.000$ would drastically overpredict $\eta$ at $\phi = 3.0$ (error $+48.9\%$); the asymptote becomes accurate within $5\%$ only above $\phi \approx 20$.

4. **Pellet crushing test (halving radius to $R_p = 1.00\ \mathrm{mm}$):**
   Crushing the pellets in half leaves $k_v$ and $D_e$ unchanged while halving $\phi$ from $3.000$ to $1.500$:
   $$
   \eta(1.500) = \frac{3}{2.250}\left(1.500 \coth(1.500) - 1\right) = 1.3333\,(1.6572 - 1) = 0.8763.
   $$
   Observed volumetric reaction rate jumps by $(0.8763 - 0.6716)/0.6716 = +30.5\%$—confirming intraparticle diffusion resistance directly!

## Regimes, assumptions, and non-operational scope boundaries

The analytical spherical effectiveness factor $\eta(\phi) = (3/\phi^2)(\phi\coth\phi - 1)$ assumes strictly isothermal pellets, constant-molar first-order kinetics, unimodal uniform porosity, and zero external film resistance. Real industrial pellets frequently exhibit **bimodal pore distributions** (microporous zeolite crystallites embedded inside a macroporous binder requiring dual-scale effectiveness factors $\eta_{\mathrm{macro}} \times \eta_{\mathrm{micro}}$), non-linear LHHW kinetics (where strong self-inhibition can produce local $\eta > 1$ even isothermally because lower interior $C_A$ relieves denominator site blocking!), or volume-change convective Stefan flux when $\delta \neq 0$. Moreover, crushing pellets to boost $\eta$ triggers steep Ergun packed-bed pressure-drop escalation ($\Delta P \propto d_p^{-2}$ in viscous flow, Module 7), making pellet diameter a fundamental reaction–hydraulics optimization variable. All porous-catalyst models in this personal hobby and learning open-source STEM module are `synthetic-original` AI-assisted educational materials (`unreviewed`, `formative-only`) conferring **no industrial catalyst specification, reactor operating clearance, hazardous synthesis procedure, PE stamp, academic credit, or HR credentialing**.
