# Open-Source Modular Catalyst-Screening Rig & Solvent-Recovery Lifecycle Cost-Reduction Economics

## Learning aims

Technical feasibility alone never decides whether a small university research group, community teaching lab, or pilot chemical development team should build an in-house open-source modular catalyst-screening rig with closed-loop benign solvent recovery—or continue purchasing single-use commercial solvents and outsourcing screening runs. Rigorous engineering trade-off analysis couples physical transport and separation scaling laws with transparent annualized lifecycle economics and quantitative **GUM (Guide to the Expression of Uncertainty in Measurement) error propagation**. This module builds an educational lifecycle cost-reduction model in arbitrary **synthetic unitless currency ($\mathrm{CU}$)**: deriving the **Capital Recovery Factor ($\mathrm{CRF}$)**, evaluating **Levelized Cost of Recovered Solvent ($\mathrm{LCRS}$)**, computing make-versus-buy breakeven annual throughput and simple retrofit payback, comparing regenerable catalyst/adsorbent cycles against single-use throwaway beds, and deriving analytical **GUM quadrature uncertainty budgets** and fractional variance shares for the Thiele modulus ($\phi$) and viscous Ergun pressure drop ($\Delta P_{\mathrm{visc}}$).

## Lifecycle cost structure in synthetic unitless currency (CU)

To avoid tying open-source educational exercises to volatile regional vendor quotes or commercial tariffs, all capital, utility, catalyst, and solvent budgets use **synthetic unitless currency ($\mathrm{CU}$)**. Annualizing an upfront capital expenditure $C_{\mathrm{cap}}$ ($\mathrm{CU}$) over equipment economic life $N$ (years) at annual discount rate $r$ (fraction per year) applies the standard **Capital Recovery Factor ($\mathrm{CRF}$)**:

$$
\mathrm{CRF}(r, N) = \frac{r\,(1 + r)^N}{(1 + r)^N - 1}, \qquad C_{\mathrm{ann}} = C_{\mathrm{cap}}\,\mathrm{CRF}(r, N).
$$

For an open-source modular benchtop catalyst-screening and closed-loop benign ethanol–water pervaporation/adsorption recovery skid producing or recovering annual solvent mass $M_{\mathrm{rec}}$ ($\mathrm{kg/yr}$), total annual operating cost decomposes cleanly into **fixed annual charges** (annualized capital $C_{\mathrm{ann}}$ plus fixed calibration, preventive maintenance, and sensor upkeep $C_{\mathrm{maint}}$) and **volume-proportional variable charges** (electricity for heaters/vacuum condensers, consumable guard-bed media, and periodic catalyst charge amortization $c_{\mathrm{var}}$ in $\mathrm{CU/kg}$):

$$
\mathrm{LCRS} = \frac{C_{\mathrm{ann}} + C_{\mathrm{maint}}}{M_{\mathrm{rec}}} + c_{\mathrm{var}} \quad \left(\mathrm{CU/kg}\right).
$$

Compare $\mathrm{LCRS}$ directly against the full avoided cost $p_{\mathrm{buy}}$ ($\mathrm{CU/kg}$) of buying fresh high-purity benign solvent plus lawful spent-solvent disposal charges! Setting $\mathrm{LCRS} = p_{\mathrm{buy}}$ solves for the **make-versus-buy breakeven annual solvent throughput** $M_{\mathrm{BE}}$:

$$
M_{\mathrm{BE}} = \frac{C_{\mathrm{ann}} + C_{\mathrm{maint}}}{p_{\mathrm{buy}} - c_{\mathrm{var}}} \qquad (p_{\mathrm{buy}} > c_{\mathrm{var}}).
$$

Below $M_{\mathrm{BE}}$, fixed capital amortization dominates and buying fresh solvent costs less; above $M_{\mathrm{BE}}$, on-site closed-loop recovery saves $(p_{\mathrm{buy}} - c_{\mathrm{var}})$ per additional kilogram recovered—cutting both synthetic cost and waste generation sharply!

Similarly, evaluating whether an optional modular **pervaporation dehydration retrofit** (incremental capital $\Delta C_{\mathrm{cap}}$) justifies its investment compares annual net operating savings $\Delta S_{\mathrm{yr}}$ (avoided fresh solvent purchase minus added membrane replacement and vacuum power) via **simple payback time** $t_{\mathrm{PB}} = \Delta C_{\mathrm{cap}} / \Delta S_{\mathrm{yr}}$ (years), verifying that $t_{\mathrm{PB}}$ falls well below module service life $N$.

## Derivation: GUM quadrature uncertainty budgets and variance-share prioritization

Every reactor and separation design equation feeds uncertain physical measurements—pellet radius $R_p$, intrinsic kinetic constant $k_v$, effective pore diffusivity $D_e$, packed-bed void fraction $\varepsilon$, or adsorbent equilibrium loading $q_0$—into nonlinear power-law or rational formulas. For a general positive differentiable model $y = f(x_1, x_2, \dots, x_m)$ driven by independent zero-correlation input variables with relative standard uncertainties $u_{r,i} = u(x_i) / |x_i|$ (in $\%$ or fraction), define each variable's dimensionless **logarithmic sensitivity elasticity** $s_i$:

$$
s_i = \frac{\partial \ln y}{\partial \ln x_i} = \frac{x_i}{y}\,\frac{\partial y}{\partial x_i}.
$$

First-order GUM quadrature combines independent contributions in root-sum-square (RSS), and each input's **fractional variance share** $w_i$ identifies which single laboratory measurement dominates total design uncertainty:

$$
u_r(y) = \sqrt{\sum_{i=1}^m \left(s_i\,u_{r,i}\right)^2}, \qquad w_i\ (\%) = 100\,\frac{(s_i\,u_{r,i})^2}{\sum_{j=1}^m (s_j\,u_{r,j})^2}.
$$

### 1. Thiele modulus uncertainty budget ($\phi = R_p \sqrt{k_v / D_e}$)

Taking natural logarithms gives $\ln \phi = \ln R_p + \frac{1}{2}\ln k_v - \frac{1}{2}\ln D_e$. Differentiating yields exact constant elasticities:

$$
s_{R_p} = +1.0, \qquad s_{k_v} = +0.5, \qquad s_{D_e} = -0.5,
$$

$$
u_r(\phi) = \sqrt{u_r(R_p)^2 + \left[0.5\,u_r(k_v)\right]^2 + \left[0.5\,u_r(D_e)\right]^2}.
$$

Notice a classic experimental engineering insight: because $k_v$ and $D_e$ enter under a square root, their uncertainty multipliers are half as large as pellet radius $R_p$—yet because porous-solid tortuosity and Knudsen pore diffusivity $D_e$ are often uncertain by $8\%$ to $20\%$ while caliper measurements of $R_p$ are accurate to $2\%$ to $3\%$, **$D_e$ routinely dominates total Thiele variance!**

### 2. Viscous Ergun packed-bed pressure-drop uncertainty ($\Delta P_{\mathrm{visc}} \propto \frac{(1 - \varepsilon)^2}{\varepsilon^3 d_p^2}$)

Taking natural logarithms gives $\ln \Delta P_{\mathrm{visc}} = \text{const} + 2\ln(1 - \varepsilon) - 3\ln\varepsilon - 2\ln d_p + \ln u_s + \ln\mu$. Differentiating with respect to $\ln\varepsilon$ reveals why packed-bed voidage measurement is notoriously unforgiving:

$$
s_\varepsilon = \varepsilon\left(\frac{-2}{1 - \varepsilon} - \frac{3}{\varepsilon}\right) = -3 - \frac{2\varepsilon}{1 - \varepsilon} = -\frac{3 - \varepsilon}{1 - \varepsilon}, \qquad s_{d_p} = -2.0.
$$

At typical random sphere packing $\varepsilon = 0.400$, $|s_\varepsilon| = (3 - 0.400)/0.600 = 4.333$! A seemingly minor $\pm 2.0\%$ error in measuring bed voidage ($\varepsilon = 0.400 \pm 0.008$) inflates predicted viscous pressure drop by $\pm 8.67\%$ all by itself—over $4\times$ amplification!

## Fully worked example

Evaluate lifecycle economics and GUM quadrature uncertainty budgets for a synthetic open-source modular benchtop catalyst-screening and closed-loop benign ethanol–water recovery rig.

1. **Annualized capital charge via Capital Recovery Factor ($\mathrm{CRF}$):**
   Upfront open-hardware rig capital is $C_{\mathrm{cap}} = 24{,}000\ \mathrm{CU}$ amortized at $r = 0.060$ ($6.0\%/\mathrm{yr}$) over $N = 8\ \mathrm{yr}$:
   $$
   (1.060)^8 = 1.593848, \qquad \mathrm{CRF}(0.06, 8) = \frac{0.060 \times 1.593848}{1.593848 - 1} = 0.161036\ \mathrm{yr^{-1}},
   $$
   $$
   C_{\mathrm{ann}} = 24{,}000 \times 0.161036 = 3864.86\ \mathrm{CU/yr}.
   $$
   (An expanded $30{,}000\ \mathrm{CU}$ modular manifold amortized at $r = 0.050$ over $N = 10\ \mathrm{yr}$ gives $\mathrm{CRF} = 0.129505$ and $C_{\mathrm{ann}} = 3885.14\ \mathrm{CU/yr}$.)

2. **Levelized Cost of Recovered Solvent ($\mathrm{LCRS}$) and make-vs.-buy breakeven:**
   Adding fixed calibration and preventive upkeep $C_{\mathrm{maint}} = 1135.14\ \mathrm{CU/yr}$ gives total annual fixed cost $C_{\mathrm{fix}} = 3864.86 + 1135.14 = 5000.0\ \mathrm{CU/yr}$. With variable energy and membrane/guard-bed consumable cost $c_{\mathrm{var}} = 0.45\ \mathrm{CU/kg}$ across annual recovered volume $M_{\mathrm{rec}} = 4000\ \mathrm{kg/yr}$:
   $$
   \mathrm{LCRS} = \frac{5000.0}{4000.0} + 0.45 = 1.25 + 0.45 = 1.70\ \mathrm{CU/kg}.
   $$
   Compared against fresh solvent purchase plus disposal $p_{\mathrm{buy}} = 3.20\ \mathrm{CU/kg}$, the closed-loop rig cuts net solvent cost by $46.9\%$ ($6000\ \mathrm{CU/yr}$ net annual savings!). Breakeven annual throughput is
   $$
   M_{\mathrm{BE}} = \frac{5000.0}{3.20 - 0.45} = \frac{5000.0}{2.75} = 1818.2\ \mathrm{kg/yr}.
   $$
   If a $4500\ \mathrm{CU}$ regenerable molecular-sieve guard module trims variable consumable replacement by $1800\ \mathrm{CU/yr}$, its simple payback is $4500 / 1800 = 2.50\ \mathrm{yr}$ (well inside the $8\ \mathrm{yr}$ rig life).

3. **GUM quadrature uncertainty budget and variance share for Thiele modulus $\phi$:**
   Given independent relative standard uncertainties $u_r(R_p) = 3.0\%$, $u_r(k_v) = 6.0\%$, and $u_r(D_e) = 8.0\%$:
   - Weighted squared terms:
     - Pellet radius: $(1.0 \times 3.0)^2 = 9.00\ \%^2$.
     - Intrinsic rate constant: $(0.5 \times 6.0)^2 = 9.00\ \%^2$.
     - Effective pore diffusivity: $(-0.5 \times 8.0)^2 = 16.00\ \%^2$.
   - Combined relative uncertainty:
     $$
     u_r(\phi) = \sqrt{9.00 + 9.00 + 16.00} = \sqrt{34.00} = 5.831\%.
     $$
   - Fractional variance shares:
     $$
     w_{D_e} = 100\,\frac{16.00}{34.00} = 47.06\%, \qquad w_{R_p} = 26.47\%, \qquad w_{k_v} = 26.47\%.
     $$
   Even though $D_e$ enters under a square root, its $8.0\%$ uncertainty drives nearly half ($47.1\%$) of all Thiele modulus variance—proving that calibrating porous-pellet tortuosity and Knudsen diffusion pays far greater accuracy dividends than buying finer micrometers for $R_p$!

4. **Viscous Ergun pressure-drop uncertainty check at $\varepsilon = 0.400$:**
   With $|s_\varepsilon| = 4.333$, $|s_{d_p}| = 2.00$, $|s_{u_s}| = 1.00$ and independent uncertainties $u_r(\varepsilon) = 2.0\%$, $u_r(d_p) = 2.5\%$, $u_r(u_s) = 2.0\%$:
   $$
   u_r(\Delta P_{\mathrm{visc}}) = \sqrt{(4.333 \times 2.0)^2 + (2.00 \times 2.5)^2 + (1.00 \times 2.0)^2} = \sqrt{75.11 + 25.00 + 4.00} = 10.20\%,
   $$
   with bed voidage alone generating $72.1\%$ of total hydraulic pressure variance!

## Regimes, assumptions, and non-operational scope boundaries

First-order GUM quadrature assumes small independent symmetric errors and negligible parameter covariance; whenever two inputs share a common sensor bias (for example, $k_v$ and $D_e$ extracted simultaneously from one temperature sweep, or voidage $\varepsilon$ and bulk density $\rho_b = (1-\varepsilon)\rho_p$!), covariance terms $2 s_i s_j u_{ij}$ can either amplify or partially cancel true uncertainty. Likewise, synthetic unitless currency ($\mathrm{CU}$) lifecycle budgets intentionally omit local labor rates, hazardous-area electrical classification costs, building ventilation upgrades, and tax depreciation. All economic figures and modular rig concepts in this personal hobby and learning open-source STEM module are `synthetic-original` AI-assisted educational tools (`unreviewed`, `formative-only`) conferring **no financial investment advice, commercial plant feasibility sign-off, laboratory safety approval, PE stamp, academic credit, or HR credentialing**.
