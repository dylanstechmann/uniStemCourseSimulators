# Surface Adsorption Thermodynamics: Langmuir & Dissociative Isotherms, BET Surface Area & Active-Site Counting

## Learning aims

Heterogeneous catalysis transforms chemical kinetics from a three-dimensional bulk collision problem into a two-dimensional surface-chemistry problem hosted inside the microscopic pore network of a porous solid. Before an inert-carrier reactant molecule $A$ can undergo catalytic bond rearrangement into benign product $B$, it must migrate to a catalytically active surface site, bind through specific orbital or electrostatic interactions, and later release its product so the site turns over cleanly. Unlike homogeneous liquid-phase reactions where catalyst concentration is a simple bulk molarity, heterogeneous catalytic rates scale with the density and thermodynamic accessibility of exposed surface sites rather than total solid mass. This module builds the thermodynamic foundation of surface catalysis from first principles: distinguishing weak van der Waals physisorption from bond-forming chemisorption, deriving non-dissociative, dissociative, and competitive Langmuir adsorption isotherms from dynamic equilibrium and statistical thermodynamics, linearizing the Brunauer–Emmett–Teller (BET) multilayer physisorption isotherm to extract specific surface area $S_{\mathrm{BET}}$, and combining chemisorption site titration with metal dispersion $D$ to compute intrinsic turnover frequencies ($\mathrm{TOF}$).

## Physisorption, chemisorption, and thermodynamic site bookkeeping

Gas and solute molecules interact with solid catalyst surfaces through two fundamentally distinct energy regimes:

1. **Physisorption (physical adsorption):** Driven by non-specific London dispersion and dipole-induced van der Waals forces with adsorption enthalpies typically between $-5$ and $-40\ \mathrm{kJ/mol}$. Physisorption has negligible activation barrier, reaches equilibrium rapidly even at cryogenic temperatures ($77\ \mathrm{K}$ for dinitrogen $\mathrm{N_2}$), and readily stacks into multiple adsorbed layers as pressure approaches the saturation vapor pressure $P_0$. Because physisorption coats both inert ceramic support walls (such as porous $\gamma$-alumina or silica) and dispersed metallic nanoparticles alike, it measures *total accessible surface area* rather than catalytically active sites.
2. **Chemisorption (chemical adsorption):** Driven by localized covalent or coordination bonding directly onto catalytically active surface atoms or acid-base framework sites, with enthalpies typically between $-40$ and $-250\ \mathrm{kJ/mol}$. Because chemical bonds saturate surface valences, chemisorption terminates strictly at a single monolayer ($\theta \le 1$) and may be either *molecular* (undissociated $A + * \rightleftharpoons A^*$) or *dissociative* ($A_2 + 2* \rightleftharpoons 2A^*$, where $*$ denotes a vacant active site). Selective chemisorption of a benign probe molecule at controlled temperature therefore counts *only* exposed active sites, separating metal surface area from total porous support area.

To compare catalyst formulations rigorously across different loadings and support geometries, catalytic engineers track three normalized quantities:
- **Fractional surface coverage ($\theta_i$):** The dimensionless ratio of sites occupied by species $i$ to total active sites, $\theta_i = C_{i*} / C_t$, constrained by the total site balance $\theta_* + \sum_i \theta_i = 1$, where $\theta_*$ is the vacant-site fraction.
- **Metal dispersion ($D$):** The fraction of total supported active atoms exposed on the exterior of nanoparticles rather than buried inside particle cores, $D = n_{\mathrm{surf}} / n_{\mathrm{tot}}$. Smaller crystallites exhibit higher surface-to-volume ratios; for spherical particles of diameter $d_c$, dispersion scales approximately as $D \propto 1/d_c$.
- **Turnover frequency ($\mathrm{TOF}$):** The number of catalytic reaction events occurring per exposed active site per unit time,
  $$
  \mathrm{TOF} = \frac{(-r_{\mathrm{obs}})}{C_{\mathrm{sites}}},
  $$
  where $(-r_{\mathrm{obs}})$ is the mass-specific observed reaction rate in $\mathrm{mol/(kg_{cat}\cdot s)}$ and $C_{\mathrm{sites}}$ is the exposed active-site concentration in $\mathrm{mol\ sites/kg_{cat}}$. Because $\mathrm{TOF}$ has SI units of $\mathrm{s^{-1}}$ and removes arbitrary loading or dilution differences, reporting $\mathrm{TOF}$ rather than raw mass-based rate exposes whether two catalysts differ in intrinsic per-site chemistry or merely in nanoparticle size.

## Derivation: Langmuir isotherms, dissociative equilibrium, and BET multilayer linearization

### 1. Non-dissociative and competitive Langmuir adsorption

Irving Langmuir modeled an idealized uniform surface consisting of $C_t$ energetically identical, non-interacting sites capable of holding at most one adsorbate each. For molecular adsorption $A + * \rightleftharpoons A^*$, the adsorption rate is proportional to gas partial pressure $P_A$ (or fluid concentration $C_A$) and vacant site fraction $\theta_*$, while the desorption rate is proportional to occupied fraction $\theta_A$:

$$
r_{\mathrm{ads}} = k_a P_A \theta_*, \qquad r_{\mathrm{des}} = k_d \theta_A.
$$

At thermodynamic adsorption equilibrium, $r_{\mathrm{ads}} = r_{\mathrm{des}}$. Defining the adsorption equilibrium constant $K_A = k_a / k_d = \exp(-\Delta G_{\mathrm{ads},A}^\circ / (R_g T))$ yields $\theta_A = K_A P_A \theta_*$. Enforcing single-species site conservation $\theta_* + \theta_A = 1$ gives $\theta_*(1 + K_A P_A) = 1$, hence the non-dissociative **Langmuir isotherm**:

$$
\theta_A = \frac{K_A P_A}{1 + K_A P_A}, \qquad \theta_* = \frac{1}{1 + K_A P_A}.
$$

At low pressure ($K_A P_A \ll 1$), coverage rises linearly in the Henry's-law limit ($\theta_A \approx K_A P_A$); at high pressure ($K_A P_A \gg 1$), the surface saturates toward monolayer completion ($\theta_A \to 1$). Because adsorption sacrifices translational entropy ($\Delta S_{\mathrm{ads}}^\circ < 0$), spontaneous adsorption requires exothermic enthalpy ($\Delta H_{\mathrm{ads}}^\circ < 0$); by the van 't Hoff equation $d\ln K_A / dT = \Delta H_{\mathrm{ads}}^\circ / (R_g T^2)$, raising reactor temperature lowers $K_A$ and drives molecules off the surface.

When a second benign species or inert spectator inhibitor $I$ competes reversibly for the same active sites ($I + * \rightleftharpoons I^*$, equilibrium constant $K_I$), site conservation becomes $\theta_* + \theta_A + \theta_I = 1$, yielding $\theta_*(1 + K_A P_A + K_I P_I) = 1$ and the **competitive Langmuir isotherm**:

$$
\theta_A = \frac{K_A P_A}{1 + K_A P_A + K_I P_I}, \qquad \theta_I = \frac{K_I P_I}{1 + K_A P_A + K_I P_I}.
$$

Even a chemically unreactive spectator that never participates in bond cleavage depresses reactant coverage dramatically whenever $K_I P_I$ becomes comparable to or larger than $1 + K_A P_A$.

### 2. Dissociative adsorption isotherm

When a homonuclear diatomic molecule $D_2$ cleaves upon binding across two adjacent vacant sites ($D_2 + 2* \rightleftharpoons 2D^*$), elementary mass-action kinetics require two vacant sites for adsorption and two adjacent occupied sites for associative desorption:

$$
r_{\mathrm{ads}} = k_a P_{D_2} \theta_*^2, \qquad r_{\mathrm{des}} = k_d \theta_D^2.
$$

Setting $r_{\mathrm{ads}} = r_{\mathrm{des}}$ with $K_D = k_a / k_d$ gives $\theta_D^2 = K_D P_{D_2} \theta_*^2$, so taking the positive square root yields $\theta_D = \sqrt{K_D P_{D_2}}\,\theta_*$. Combining with site conservation $\theta_* + \theta_D = 1$ produces the **dissociative Langmuir isotherm**:

$$
\theta_D = \frac{\sqrt{K_D P_{D_2}}}{1 + \sqrt{K_D P_{D_2}}}.
$$

Notice the unmistakable kinetic signature: in the low-coverage regime, dissociative adsorption scales as the half-power $P_{D_2}^{1/2}$ rather than linearly with pressure, approaching saturation far more gradually than molecular adsorption.

### 3. Brunauer–Emmett–Teller (BET) multilayer physisorption isotherm

To measure total specific surface area on porous supports using cryogenic inert gas ($\mathrm{N_2}$ at $77\ \mathrm{K}$), Brunauer, Emmett, and Teller extended Langmuir's kinetic balance to stacked vertical columns of $0, 1, 2, \dots, \infty$ adsorbed layers. The first layer binds to the bare solid with exothermic heat of adsorption $E_1$, whereas all upper layers ($j \ge 2$) condense onto already-adsorbed molecules with enthalpy equal to the bulk liquid heat of liquefaction $E_L$. Defining relative pressure $x = P / P_0$ ($0 < x < 1$) and the dimensionless affinity constant $c \approx \exp[(E_1 - E_L)/(R_g T)]$, summing the geometric series over all layer heights yields the BET equation:

$$
\frac{v}{v_m} = \frac{c\,x}{(1 - x)\,[1 + (c - 1)x]},
$$

where $v$ is the adsorbed gas volume per gram of solid at standard temperature and pressure ($\mathrm{cm^3(STP)/g}$) and $v_m$ is the volume required to form a complete single monolayer. Rearranging algebraically isolates a linear regression form across the standard BET window ($0.05 \le x \le 0.30$):

$$
\frac{x}{v\,(1 - x)} = \frac{1}{v_m c} + \frac{c - 1}{v_m c}\,x.
$$

Plotting $y_{\mathrm{BET}} = x / [v(1 - x)]$ against $x$ yields slope $s = (c - 1)/(v_m c)$ and intercept $i = 1/(v_m c)$. Adding slope and intercept cancels $c$ cleanly:

$$
s + i = \frac{c - 1 + 1}{v_m c} = \frac{1}{v_m} \implies v_m = \frac{1}{s + i}, \qquad c = 1 + \frac{s}{i}.
$$

Multiplying monolayer molar uptake $v_m / V_{\mathrm{STP}}$ ($V_{\mathrm{STP}} = 22{,}414\ \mathrm{cm^3/mol}$) by Avogadro's constant ($N_A = 6.02214 \times 10^{23}\ \mathrm{mol^{-1}}$) and the molecular cross-sectional area of nitrogen ($\sigma_{\mathrm{N_2}} = 0.162 \times 10^{-18}\ \mathrm{m^2}$) yields the **BET specific surface area**:

$$
S_{\mathrm{BET}} = \frac{v_m\,N_A\,\sigma_{\mathrm{N_2}}}{V_{\mathrm{STP}}} = 4.3526\,v_m \quad \left(\mathrm{m^2/g}\text{ for }v_m\text{ in }\mathrm{cm^3(STP)/g}\right).
$$

## Fully worked example

Characterize a synthetic benign supported porous catalyst sample containing $2.0\ \mathrm{wt\%}$ of a generic transition-metal surrogate ($M_M = 100.0\ \mathrm{g/mol}$) dispersed on an inert high-area porous alumina carrier.

1. **Non-dissociative and dissociative Langmuir coverage:**
   - Suppose reactant $A$ binds non-dissociatively with $K_A = 4.00\ \mathrm{MPa^{-1}}$ at partial pressure $P_A = 0.50\ \mathrm{MPa}$. Because $K_A P_A = 2.00$,
     $$
     \theta_A = \frac{2.00}{1 + 2.00} = 0.6667, \qquad \theta_* = 0.3333.
     $$
   - Suppose a benign diatomic probe $D_2$ adsorbs dissociatively with $K_D = 16.0\ \mathrm{MPa^{-1}}$ at $P_{D_2} = 0.25\ \mathrm{MPa}$. Here $\sqrt{K_D P_{D_2}} = \sqrt{4.00} = 2.00$, giving
     $$
     \theta_D = \frac{2.00}{1 + 2.00} = 0.6667.
     $$
   - If a competing inert spectator $I$ enters the gas stream with $K_I P_I = 3.00$ alongside $K_A P_A = 2.00$, the denominator expands from $3.00$ to $1 + 2.00 + 3.00 = 6.00$:
     $$
     \theta_{A,\mathrm{inh}} = \frac{2.00}{6.00} = 0.3333,
     $$
     cutting active reactant coverage exactly in half without altering total site count $C_t$.

2. **BET specific surface area from cryogenic $\mathrm{N_2}$ physisorption:**
   Linearizing synthetic $\mathrm{N_2}$ uptake data across $0.05 \le P/P_0 \le 0.30$ yields BET slope $s = 0.01960\ \mathrm{g/cm^3(STP)}$ and intercept $i = 0.00040\ \mathrm{g/cm^3(STP)}$.
   - Monolayer capacity and $c$-constant:
     $$
     v_m = \frac{1}{0.01960 + 0.00040} = \frac{1}{0.02000} = 50.00\ \mathrm{cm^3(STP)/g}, \qquad c = 1 + \frac{0.01960}{0.00040} = 50.0.
     $$
   - Specific surface area:
     $$
     S_{\mathrm{BET}} = 50.00 \times \frac{(6.02214 \times 10^{23})(0.162 \times 10^{-18})}{22{,}414} = 50.00 \times 4.3526 = 217.6\ \mathrm{m^2/g}.
     $$

3. **Active-site density and turnover frequency ($\mathrm{TOF}$):**
   One kilogram of catalyst contains $20.0\ \mathrm{g}$ of the generic metal surrogate, or $n_{\mathrm{tot}} = 20.0 / 100.0 = 0.200\ \mathrm{mol\ metal/kg_{cat}}$. Selective probe chemisorption measures dispersion $D = 0.250$ ($25.0\%$ surface-exposed atoms), establishing exposed active-site density
   $$
   C_{\mathrm{sites}} = D\,n_{\mathrm{tot}} = 0.250 \times 0.200 = 0.0500\ \mathrm{mol\ sites/kg_{cat}}.
   $$
   Under differential kinetics-controlled operation measuring $(-r_{\mathrm{obs}}) = 0.0150\ \mathrm{mol/(kg_{cat}\cdot s)}$, the intrinsic turnover frequency is
   $$
   \mathrm{TOF} = \frac{0.0150\ \mathrm{mol/(kg_{cat}\cdot s)}}{0.0500\ \mathrm{mol\ sites/kg_{cat}}} = 0.300\ \mathrm{s^{-1}}.
   $$
   Notice the physical takeaway: if thermal sintering later halves dispersion from $25.0\%$ to $12.5\%$ while leaving per-site $\mathrm{TOF}$ untouched, mass-based activity drops $50\%$ solely due to lost active-site surface area, even though BET total support area ($217.6\ \mathrm{m^2/g}$) may barely change!

## Regimes, assumptions, and non-operational scope boundaries

Both Langmuir and BET derivations rest on explicit physical idealizations that break down outside their diagnostic regimes. Langmuir assumes energetically uniform sites and zero lateral adsorbate–adsorbate interactions; on strongly heterogeneous surfaces where binding enthalpy decreases linearly with coverage, the **Temkin isotherm** applies, whereas exponential site-energy distributions yield the empirical **Freundlich isotherm** (revisited in Module 11 for fixed-bed liquid adsorption). Likewise, the BET linear transform holds strictly within $0.05 \le P/P_0 \le 0.30$ on non-microporous mesoporous solids: in narrow zeolitic micropores ($d_{\mathrm{pore}} < 2\ \mathrm{nm}$), capillary pore filling occurs below $P/P_0 = 0.05$ and can produce negative BET intercepts ($c < 0$) unless Rouquerol consistency criteria or $t$-plot/NLDFT pore analysis are applied. Finally, equating chemisorption uptake to active-site count requires an independently verified adsorption stoichiometry factor (such as $1:1$ linear versus $1:2$ bridged binding) and exclusion of support spillover. All species, catalysts, and numbers in this personal hobby and learning open-source STEM module are `synthetic-original` AI-assisted educational constructs (`unreviewed`, `formative-only`) conferring **no chemical synthesis protocol, hazardous-material handling instruction, industrial plant or pressure-vessel operating approval, PE stamp, academic credit, or HR credentialing**.
