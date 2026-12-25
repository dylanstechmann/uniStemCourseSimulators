# Multiphase Reactors: Fluidized-Bed Minimum Fluidization, Bubbling Two-Phase Transfer & Trickle-Bed Wetting

## Learning aims

When an exothermic catalytic reaction demands near-isothermal temperature control, rapid continuous catalyst regeneration (because coking occurs in seconds to minutes), or micron-scale pellets ($50$–$150\ \mathrm{\mu m}$) that would produce prohibitive Ergun pressure drop in a fixed bed, chemical engineers switch to **fluidized-bed reactors**. Conversely, when a gas-phase reactant must contact a non-volatile liquid-phase reactant over a stationary solid catalyst, engineers deploy three-phase **trickle-bed reactors** (cocurrent downflow gas and liquid trickling over packed pellets). Both multiphase configurations introduce transport bottlenecks absent in single-phase fixed beds: gas bypassing inside fast rising voids (**bubbles**) in fluidized beds, and incomplete external liquid **wetting** plus gas–liquid–solid series mass-transfer resistances in trickle beds. This module derives hydrostatic incipient-fluidization pressure balance $\Delta P_{mf}$ and Ergun/Wen–Yu minimum fluidization velocity $u_{mf}$, models bubbling two-phase gas–emulsion transfer via Kunii–Levenspiel transfer units $N_{be}$, and formulates overall three-phase trickle-bed series resistance incorporating external wetting efficiency $f_w$.

## Fluidization regimes and Geldart powder behavior

Passing an upward gas stream at increasing superficial velocity $u_s$ through a bed of fine solid catalyst particles traverses distinct hydrodynamic regimes:
1. **Fixed bed ($u_s < u_{mf}$):** Drag force is smaller than the buoyant weight of the solids; particles remain stationary and $\Delta P$ rises steadily following Ergun's equation (Module 7).
2. **Incipient (minimum) fluidization ($u_s = u_{mf}$):** Upward fluid drag exactly balances net gravitational weight of the entire solid inventory. Beyond $u_{mf}$, particles suspend freely, bed height expands smoothly, and total pressure drop plateaus nearly flat at $\Delta P_{mf}$ regardless of further increases in velocity!
3. **Bubbling fluidization ($u_{mf} < u_s < u_t$):** In gas-fluidized Geldart Group A (aeratable fine catalytic powders, $30$–$100\ \mathrm{\mu m}$) and Group B (sand-like $100$–$800\ \mathrm{\mu m}$) solids, excess gas above $u_{mf}$ coalesces into solid-lean rising **bubbles** while the surrounding **emulsion phase** stays near voidage $\varepsilon_{mf}$. Vigorous bubble-driven solid circulation gives fluidized beds extraordinary thermal uniformity (isothermal within a few Kelvin!) and enables continuous riser–regenerator circulation—at the severe price of **gas bypassing through rising bubbles** and catalyst attrition!
4. **Pneumatic transport / riser regime ($u_s > u_t$):** Once superficial velocity exceeds single-particle terminal settling velocity $u_t$, solids are entrained out of the vessel and returned via high-efficiency cyclones (circulating fluidized beds).

## Derivation: minimum fluidization, two-phase bubbling conversion, and trickle-bed resistances

### 1. Hydrostatic force balance and minimum fluidization velocity $u_{mf}$

At incipient fluidization ($u_s = u_{mf}$, bed height $L_{mf}$, voidage $\varepsilon_{mf}$), the upward net pressure force $\Delta P_{mf} A_c$ supports the buoyant weight of solid particles of volume $(1 - \varepsilon_{mf}) A_c L_{mf}$ and excess density $(\rho_p - \rho_g)$:

$$
\Delta P_{mf}\,A_c = (1 - \varepsilon_{mf})\,(\rho_p - \rho_g)\,g\,A_c\,L_{mf} \implies \Delta P_{mf} = (1 - \varepsilon_{mf})\,(\rho_p - \rho_g)\,g\,L_{mf}.
$$

Equating this hydrostatic gradient $\Delta P_{mf}/L_{mf}$ directly to the Ergun equation (Module 7) evaluated at $u_s = u_{mf}$ produces the exact dimensionless **Ergun–Archimedes incipient fluidization quadratic**:

$$
\frac{1.75}{\varepsilon_{mf}^3}\,Re_{mf}^2 + \frac{150\,(1 - \varepsilon_{mf})}{\varepsilon_{mf}^3}\,Re_{mf} = \mathrm{Ar}, \qquad \mathrm{Ar} = \frac{d_p^3\,\rho_g\,(\rho_p - \rho_g)\,g}{\mu^2},
$$

where $Re_{mf} = \rho_g u_{mf} d_p / \mu$. When $\varepsilon_{mf}$ is unknown, the empirical **Wen–Yu correlation** substitutes typical packed sphericity constants to obtain $Re_{mf} = \sqrt{33.7^2 + 0.0408\,\mathrm{Ar}} - 33.7$. For fine catalytic powders ($d_p \le 200\ \mathrm{\mu m}$ where $Re_{mf} < 20$), the inertial $Re_{mf}^2$ term is negligible, yielding a clean closed-form **viscous-regime minimum fluidization velocity**:

$$
u_{mf} = \frac{(\rho_p - \rho_g)\,g\,d_p^2\,\varepsilon_{mf}^3}{150\,\mu\,(1 - \varepsilon_{mf})} \qquad (Re_{mf} \ll 20).
$$

Observe that $u_{mf} \propto d_p^2 / \mu$—halving fine catalyst diameter cuts $u_{mf}$ by $4\times$, dramatically widening the operating window between fluidization and terminal elutriation!

### 2. Kunii–Levenspiel bubbling two-phase gas-bypass model

In a vigorously bubbling bed ($u_s \gg u_{mf}$), almost all net upward gas throughput travels inside rising bubbles (velocity $u_b$), while almost all catalytic solid resides in the dense emulsion phase! Therefore, a reactant molecule inside a bubble must first transfer across the bubble–cloud–emulsion interface (volumetric interchange coefficient $K_{be}$, $\mathrm{s^{-1}}$ per bubble volume) before reacting on emulsion catalyst sites (effective emulsion Damköhler group $\mathrm{Da}_e$).

Consider the classic series-resistance bubbling-bed reduction across bed height $H$ where bubble gas moves in plug flow with bubble residence time $\tau_b = H / u_b$, dimensionless **number of interphase mass-transfer units** $N_{be} = K_{be} H / u_b$, and local quasi-steady emulsion consumption rate balanced against transfer from bubbles:

$$
u_b \frac{dC_{Ab}}{dz} = -K_{be}\,(C_{Ab} - C_{Ae}), \qquad K_{be}\,(C_{Ab} - C_{Ae}) = k_{e,\mathrm{eff}}\,C_{Ae}.
$$

Eliminating emulsion concentration $C_{Ae} = \frac{K_{be}}{K_{be} + k_{e,\mathrm{eff}}} C_{Ab}$ and integrating from $z = 0$ to $z = H$ with $\mathrm{Da}_e = k_{e,\mathrm{eff}} H / u_b$ gives an exact harmonic series resistance for the **effective bubbling-bed number of reaction units** $N_{\mathrm{eff}}$:

$$
N_{\mathrm{eff}} = \frac{N_{be}\,\mathrm{Da}_e}{N_{be} + \mathrm{Da}_e} = \left(\frac{1}{N_{be}} + \frac{1}{\mathrm{Da}_e}\right)^{-1}, \qquad X_{\mathrm{FB}} = 1 - \exp(-N_{\mathrm{eff}}).
$$

Inspect the devastating bubble-bypass ceiling: even if you load an infinitely active catalyst into the emulsion ($\mathrm{Da}_e \to \infty$), conversion **never exceeds** $1 - \exp(-N_{be})$! When coarse bubbles grow large and rise rapidly (small $K_{be}$ and high $u_b$, so $N_{be} \approx 1$), more than $36\%$ of feed gas shoots straight through the reactor untouched!

### 3. Trickle-bed three-phase mass transfer and external wetting efficiency

In a catalytic **trickle-bed reactor** (benign liquid-phase catalytic hydrogenation/oxidation surrogates with dissolved gas reactant $A$ diffusing from gas phase into liquid film, then onto porous solid catalyst pellets), steady-state molar flux of sparingly soluble gas $A$ (liquid equilibrium solubility $C_A^* = P_A / H_A$) encounters three transport/reaction steps in series per unit reactor volume:
1. **Gas–liquid film transfer:** $r_v = k_L a_{GL}\,(C_A^* - C_{AL})$ (neglecting gas-side resistance for sparingly soluble gases).
2. **Liquid–solid external film transfer across wetted pellet area:** $r_v = k_{LS} a_{LS}\,(C_{AL} - C_{As})$.
3. **Intraparticle diffusion-reaction inside wetted solid fraction $f_w$:** $r_v = \eta\,k_v\,f_w\,C_{As}$ (where $0 < f_w \le 1$ is the external **wetting efficiency** representing the fraction of catalyst exterior irrigated by trickling liquid).

Summing the three linear concentration drops $(C_A^* - C_{AL}) + (C_{AL} - C_{As}) + C_{As} = C_A^*$ isolates the **overall three-phase effective rate constant** $k_{\mathrm{eff}}$ ($\mathrm{s^{-1}}$):

$$
\frac{1}{k_{\mathrm{eff}}} = \frac{1}{k_L a_{GL}} + \frac{1}{k_{LS} a_{LS}} + \frac{1}{\eta\,k_v\,f_w}, \qquad r_v = k_{\mathrm{eff}}\,C_A^*.
$$

The fractional contribution of gas–liquid transfer to total resistance is simply $f_{GL} = k_{\mathrm{eff}} / (k_L a_{GL})$, guiding engineers immediately on whether to boost liquid irrigation velocity (improving $k_L a_{GL}$ and $f_w$) or redesign the catalyst pores (improving $\eta k_v$)!

## Fully worked example

Evaluate fluidized-bed and trickle-bed multiphase metrics for benign synthetic porous alumina-silica catalyst particles.

1. **Fluidized-bed minimum fluidization pressure drop and velocity:**
   Fine catalyst powder ($d_p = 100\ \mathrm{\mu m} = 1.00 \times 10^{-4}\ \mathrm{m}$, particle density $\rho_p = 1800\ \mathrm{kg/m^3}$) forms an incipiently fluidized bed of height $L_{mf} = 1.50\ \mathrm{m}$ and voidage $\varepsilon_{mf} = 0.450$ fluidized by inert $\mathrm{N_2}$ gas ($\rho_g = 1.20\ \mathrm{kg/m^3}$, $\mu = 2.00 \times 10^{-5}\ \mathrm{Pa\cdot s}$, $g = 9.81\ \mathrm{m/s^2}$).
   - Hydrostatic pressure drop at minimum fluidization:
     $$
     \Delta P_{mf} = (1 - 0.450)(1800 - 1.20)(9.81)(1.50) = 0.550 \times 1798.8 \times 9.81 \times 1.50 = 14{,}558\ \mathrm{Pa}.
     $$
     (Increasing static bed height to $L_{mf} = 2.00\ \mathrm{m}$ scales $\Delta P_{mf}$ linearly to $19{,}411\ \mathrm{Pa}$.)
   - Viscous-regime minimum fluidization velocity:
     $$
     u_{mf} = \frac{(1800 - 1.20)(9.81)(1.00 \times 10^{-4})^2 (0.450)^3}{150\,(2.00 \times 10^{-5})(0.550)} = \frac{1.6080 \times 10^{-5}}{0.001650} = 0.009745\ \mathrm{m/s} = 9.75\ \mathrm{mm/s}.
     $$
     Checking Reynolds validity: $Re_{mf} = 1.20(0.009745)(10^{-4}) / (2.00 \times 10^{-5}) = 0.0585 \ll 20$, confirming pure viscous fluidization!

2. **Bubbling fluidized-bed gas-bypass conversion:**
   With interphase mass-transfer units $N_{be} = 2.00$ and fast emulsion kinetics $\mathrm{Da}_e = 8.00$:
   $$
   N_{\mathrm{eff}} = \frac{2.00 \times 8.00}{2.00 + 8.00} = 1.600, \qquad X_{\mathrm{FB}} = 100\left(1 - e^{-1.600}\right) = 79.81\%.
   $$
   If poor gas-distributor internals allow larger bubbles to coalesce, cutting $N_{be}$ from $2.00$ down to $0.80$ while emulsion kinetics stay at $\mathrm{Da}_e = 8.00$, then $N_{\mathrm{eff}} = (0.80 \times 8.00)/8.80 = 0.7273$ and conversion plunges from $79.81\%$ to
   $$
   X_{\mathrm{FB,bypass}} = 100\left(1 - e^{-0.7273}\right) = 51.68\%,
   $$
   losing $28.1$ percentage points solely from bubble bypass!

3. **Three-phase trickle-bed series resistance and bottleneck share:**
   Consider a benign liquid-phase catalytic trickle bed with $k_L a_{GL} = 0.250\ \mathrm{s^{-1}}$, $k_{LS} a_{LS} = 0.500\ \mathrm{s^{-1}}$, intrinsic pore-diffused catalyst term $\eta k_v = 0.200\ \mathrm{s^{-1}}$, and external liquid wetting efficiency $f_w = 0.800$:
   $$
   \frac{1}{k_{\mathrm{eff}}} = \frac{1}{0.250} + \frac{1}{0.500} + \frac{1}{0.200 \times 0.800} = 4.000 + 2.000 + 6.250 = 12.250\ \mathrm{s},
   $$
   $$
   k_{\mathrm{eff}} = \frac{1}{12.250} = 0.08163\ \mathrm{s^{-1}}.
   $$
   Fractional resistance shares are $4.00/12.25 = 32.65\%$ gas–liquid, $2.00/12.25 = 16.33\%$ liquid–solid, and $6.25/12.25 = 51.02\%$ wetted internal catalyst reaction—showing that both gas–liquid mass transfer and intraparticle catalyst activity contribute substantially!

## Regimes, assumptions, and non-operational scope boundaries

Both multiphase models capture first-order hydrodynamic limits rather than full three-dimensional Euler–Euler CFD dynamics. In real fluidized beds, bubble diameter grows continuously with height via coalescence ($K_{be}$ varies axially!), wall slugging occurs if bed height greatly exceeds vessel diameter ($H / D_t > 2$ in small columns), and fines carryover requires multi-stage cyclones. In real trickle beds, partial wetting ($f_w < 1$) can actually *accelerate* gas-limited reactions on dry external patches where gas $A$ enters catalyst pores directly without traversing a liquid film (if the non-volatile liquid reactant still reaches those pores by internal capillary wicking!), while high liquid/gas flow rates transition from trickle flow into pulsing or spray flow. All fluidized- and trickle-bed parameters in this personal hobby and learning open-source STEM module are strictly `synthetic-original` AI-assisted educational tools (`unreviewed`, `formative-only`) conferring **no industrial multiphase vessel sizing approval, hazardous gas/liquid reactor protocol, PE stamp, academic credit, or HR credentialing**.
