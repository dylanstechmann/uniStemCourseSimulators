# Aqueous Solution Thermodynamics, Freezing-Point Depression, Unfrozen Fraction & CPA Phase Diagrams

## Learning aims

Living cells are roughly $70\text{–}85\%$ liquid water by mass, meaning every subzero preservation protocol—whether equilibrium slow freezing, directional solidification, or ice-free vitrification—is governed at root by the thermodynamics of aqueous solutions. When pure water cools below $273.15\ \mathrm{K}$ ($0.00^\circ\mathrm{C}$), hexagonal ice ($\mathrm{I}_h$) excludes nearly all dissolved ions, buffers, and cryoprotective agents (CPAs) from its tetrahedral hydrogen-bonded crystal lattice. That single structural fact triggers **freeze concentration**: as extracellular ice grows, every excluded salt and cryoprotectant packs into shrinking liquid veins between ice dendrites, driving osmolality from physiological $0.30\ \mathrm{mol/kg}$ up past $5\text{–}10\ \mathrm{mol/kg}$ and depressing the remaining unfrozen liquid's freezing point continuously along the equilibrium liquidus curve.

This opening module constructs the rigorous thermodynamic machinery behind subzero aqueous phase equilibria: Gibbs–Helmholtz chemical potential differences between supercooled liquid water and hexagonal ice, equilibrium water activity $a_w(T)$, ideal colligative freezing-point depression $\Delta T_f = K_f m_{\mathrm{osm}}$, Mazur's lever-rule unfrozen liquid water fraction $U(\Delta T)$, van 't Hoff osmotic pressure $\Pi = C R T$, ternary water–salt–CPA phase diagrams, and the thermodynamic boundaries where non-ideal hydration and virial effects break dilute solution approximations.

Every solution property, phase-diagram anchor, and numerical benchmark in this module is a `synthetic-original` computational teaching model authored for a personal hobby and learning open-source STEM project developed with substantial AI assistance. It is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical: it makes zero clinical preservation claims, zero human organ transplant or blood/tissue-banking instructions, and zero FDA or AATB regulatory certification claims.

## Chemical potential, water activity, and why solutes depress the freezing point

Phase equilibrium between pure crystalline ice $\mathrm{I}_h$ and liquid water inside an aqueous solution requires equality of the molar chemical potential of water in both phases at temperature $T$ and pressure $P$:

$$
\mu_w^{\mathrm{ice}}(T, P) = \mu_w^{\mathrm{liq}}(T, P) = \mu_w^{*,\mathrm{liq}}(T, P) + R T \ln a_w,
$$

where $\mu_w^{*,\mathrm{liq}}(T, P)$ denotes the chemical potential of pure liquid water (possibly supercooled below $T_m = 273.15\ \mathrm{K}$), $R = 8.31446\ \mathrm{J/(mol\cdot K)}$ is the universal gas constant, and $a_w \in (0, 1]$ is the thermodynamic **water activity** of the solution. Dissolving non-volatile ions or cryoprotectants (such as dimethyl sulfoxide, ethylene glycol, glycerol, or sucrose) lowers water mole fraction $x_w < 1$ and introduces entropy of mixing, reducing $\mu_w^{\mathrm{liq}}$ below $\mu_w^{*,\mathrm{liq}}$. Because solid ice refuses to incorporate solutes into its lattice, $\mu_w^{\mathrm{ice}}(T)$ remains unchanged at pure-ice level. Restoring chemical-potential balance therefore forces the equilibrium freezing temperature downward to a lower value $T < T_m$ where the steeper entropy slope of liquid water ($S_w^{\mathrm{liq}} > S_w^{\mathrm{ice}}$) lifts $\mu_w^{\mathrm{liq}}$ back up to meet $\mu_w^{\mathrm{ice}}$.

Physically, the difference $\Delta \mu(T) = \mu_w^{*,\mathrm{liq}}(T) - \mu_w^{\mathrm{ice}}(T)$ measures the thermodynamic **driving force for crystallization** in pure supercooled water. At $T = T_m$, $\Delta \mu = 0$; below $T_m$, $\Delta \mu > 0$, making pure liquid water metastable with respect to hexagonal ice and powering both nucleation barriers (Module 5) and osmotic water transport across cell membranes during extracellular freezing (Modules 2 and 6).

## Derivation: Gibbs–Helmholtz liquidus, freezing-point depression, and unfrozen fraction

Start from the Gibbs–Helmholtz relation applied to the fusion reaction $\mathrm{ice} \to \mathrm{liquid\ water}$ with molar enthalpy of fusion $\Delta H_f = 6008\ \mathrm{J/mol}$ at $T_m = 273.15\ \mathrm{K}$:

$$
\frac{\partial}{\partial T}\!\left(\frac{\mu_w^{\mathrm{ice}} - \mu_w^{*,\mathrm{liq}}}{T}\right)_P = \frac{\Delta H_f(T)}{T^2}.
$$

Near $T_m$ (neglecting the heat-capacity difference $\Delta C_p = C_p^{\mathrm{liq}} - C_p^{\mathrm{ice}} \approx 38\ \mathrm{J/(mol\cdot K)}$ as a first-order benchmark), $\Delta H_f$ is approximately constant. Integrating from the equilibrium melting point $T_m$ (where $\mu_w^{\mathrm{ice}} = \mu_w^{*,\mathrm{liq}}$) to subzero temperature $T$ yields the molar driving force for pure ice formation:

$$
\Delta\mu(T) = \mu_w^{*,\mathrm{liq}}(T) - \mu_w^{\mathrm{ice}}(T) \approx \Delta H_f\left(1 - \frac{T}{T_m}\right) = \Delta H_f\,\frac{\Delta T}{T_m},
$$

where $\Delta T \equiv T_m - T > 0$ is the degree of supercooling or freezing-point depression in kelvins. Substituting equilibrium $\mu_w^{\mathrm{ice}} - \mu_w^{*,\mathrm{liq}} = R T \ln a_w$ into the exact integrated Gibbs–Helmholtz form produces the **equilibrium water activity along the ice liquidus**:

$$
\ln a_w(T) = -\frac{\Delta H_f}{R}\left(\frac{1}{T} - \frac{1}{T_m}\right) \implies a_w(T) = \exp\!\left[-\frac{\Delta H_f}{R}\left(\frac{1}{T} - \frac{1}{T_m}\right)\right].
$$

Notice a remarkable universal consequence of this relation: **every aqueous solution in equilibrium with pure hexagonal ice at temperature $T$ has the exact same water activity $a_w(T)$**, completely independent of which salts or CPAs are dissolved! Whether the extracellular medium contains NaCl, sucrose, glycerol, or DMSO, maintaining ice equilibrium at $-10^\circ\mathrm{C}$ pins $a_w$ strictly to the pure-ice value, thereby fixing the total equilibrium osmolality of the remaining liquid channels.

For a dilute ideal aqueous solution of total osmolality $m_{\mathrm{osm}}$ ($\mathrm{mol\ solute / kg\ water}$, where water molar mass is $M_w = 0.018015\ \mathrm{kg/mol}$), water mole fraction obeys $-\ln a_w \approx -\ln x_w \approx M_w m_{\mathrm{osm}}$. Equating this to the Gibbs–Helmholtz expression and approximating $T T_m \approx T_m^2$ yields the **cryoscopic freezing-point depression law**:

$$
\Delta T_f = \left(\frac{R T_m^2 M_w}{\Delta H_f}\right) m_{\mathrm{osm}} = K_f\,m_{\mathrm{osm}}, \qquad K_f = \frac{(8.31446)(273.15)^2(0.018015)}{6008} = 1.86\ \mathrm{K\cdot kg/mol}.
$$

Now apply mass conservation of excluded solutes—the **lever rule** across the two-phase ice-plus-liquid region! Suppose $1\ \mathrm{kg}$ of initial unfrozen water holds $m_0$ moles of total osmolytes (for isotonic synthetic saline, $m_0 \approx 0.300\ \mathrm{mol/kg}$). When cooled slowly below its initial freezing point ($T_f = T_m - K_f m_0$) to subzero depression $\Delta T = T_m - T > K_f m_0$, pure ice freezes out until the residual liquid water fraction $U(\Delta T) = m_{\mathrm{unfrozen}} / m_{\mathrm{total\ water}}$ concentrates the solute up to the exact liquidus osmolality $m_{\mathrm{eq}}(\Delta T) = \Delta T / K_f$:

$$
m_0 = U(\Delta T)\,m_{\mathrm{eq}}(\Delta T) \implies U(\Delta T) = \frac{m_0}{m_{\mathrm{eq}}(\Delta T)} = \frac{K_f\,m_0}{\Delta T}.
$$

Pause to appreciate the biophysical impact of adding a permeating cryoprotectant! Suppose we add $m_{\mathrm{CPA}} = 1.50\ \mathrm{mol/kg}$ of DMSO on top of $0.300\ \mathrm{mol/kg}$ NaCl ($m_0 = 1.80\ \mathrm{mol/kg}$ total). At $-10^\circ\mathrm{C}$ ($\Delta T = 10.0\ \mathrm{K}$), total equilibrium osmolality is still pinned at $m_{\mathrm{eq}} = 10.0 / 1.86 = 5.38\ \mathrm{mol/kg}$, yet the **unfrozen channel fraction jumps sixfold** from $5.58\%$ (saline alone) to $33.5\%$, AND the toxic electrolyte NaCl fraction inside those unfrozen veins is diluted sixfold ($0.90\ \mathrm{mol/kg}$ instead of $5.38\ \mathrm{mol/kg}$)! That colligative dilution of damaging salts inside unfrozen liquid channels is the foundational mechanism by which CPAs mitigate **solution-effects injury** during slow freezing.

Finally, connecting water activity to hydrostatic equilibrium across a semipermeable membrane (water molar volume $\bar{V}_w \approx 1.80 \times 10^{-5}\ \mathrm{m^3/mol}$) gives the **van 't Hoff osmotic pressure** for dilute molar concentration $C$ ($\mathrm{mol/L} = \mathrm{kmol/m^3}$):

$$
\Pi = -\frac{R T}{\bar{V}_w}\ln a_w \approx C\,R\,T.
$$

With $C$ in $\mathrm{mol/L}$ and $R = 8.31446\ \mathrm{J/(mol\cdot K)}$, multiplying $C R T / 1000$ converts cleanly into megapascals ($\mathrm{MPa}$): $1.00\ \mathrm{M}$ ideal solute at $293.15\ \mathrm{K}$ exerts $2.437\ \mathrm{MPa}$ ($\approx 24\ \mathrm{atm}$), illustrating why abrupt osmotic excursions apply immense mechanical loads to cell membranes.

## Fully worked example

Evaluate five benchmark aqueous-thermodynamic quantities for a synthetic cryobiology buffer ($K_f = 1.86\ \mathrm{K\cdot kg/mol}$, $\Delta H_f = 6008\ \mathrm{J/mol}$, $T_m = 273.15\ \mathrm{K}$):

1. **Freezing-point depression of CPA-supplemented buffer ($m_{\mathrm{osm}} = 1.50\ \mathrm{mol/kg}$ vs. $2.50\ \mathrm{mol/kg}$):**
   $$
   \Delta T_f(1.50) = (1.86\ \mathrm{K\cdot kg/mol})(1.50\ \mathrm{mol/kg}) = 2.790\ \mathrm{K} \quad (T_f = 270.36\ \mathrm{K} = -2.79^\circ\mathrm{C}).
   $$
   Increasing total osmolality to $2.50\ \mathrm{mol/kg}$ extends ideal depression linearly to $\Delta T_f(2.50) = (1.86)(2.50) = 4.650\ \mathrm{K}$.

2. **Unfrozen water fraction in isotonic synthetic saline ($m_0 = 0.300\ \mathrm{mol/kg}$) at $-10.0^\circ\mathrm{C}$ ($\Delta T = 10.0\ \mathrm{K}$):**
   Equilibrium liquidus osmolality is $m_{\mathrm{eq}} = 10.0 / 1.86 = 5.376\ \mathrm{mol/kg}$ (an $17.9\times$ salt concentration spike!). Applying the lever rule gives:
   $$
   U(10.0\ \mathrm{K}) = 100\,\frac{(1.86)(0.300)}{10.0} = 5.580\%.
   $$
   Over $94.4\%$ of extracellular water has converted to ice, trapping cells inside narrow high-salt veins.

3. **Molar crystallization driving force at $T = 253.15\ \mathrm{K}$ ($-20.0^\circ\mathrm{C}$, $\Delta T = 20.0\ \mathrm{K}$):**
   $$
   \Delta\mu = (6008\ \mathrm{J/mol})\left(1 - \frac{253.15}{273.15}\right) = (6008)(0.073220) = 439.9\ \mathrm{J/mol}.
   $$

4. **Equilibrium water activity along the ice liquidus at $T = 268.15\ \mathrm{K}$ ($-5.0^\circ\mathrm{C}$):**
   $$
   \frac{\Delta H_f}{R}\left(\frac{1}{268.15} - \frac{1}{273.15}\right) = (722.60)\bigl(6.8266 \times 10^{-5}\bigr) = 0.049329,
   $$
   $$
   a_w(268.15\ \mathrm{K}) = 100\,\exp(-0.049329) = 95.19\%.
   $$

5. **Freeze-concentration audit at $T = 258.15\ \mathrm{K}$ ($\Delta T = 15.0\ \mathrm{K}$):**
   Liquidus osmolality reaches $m_{\mathrm{eq}} = 15.0 / 1.86 = 8.065\ \mathrm{mol/kg}$—nearly $26.9\times$ isotonic $0.300\ \mathrm{mol/kg}$ saline—explaining why unfrozen-channel salt toxicity escalates steeply between $-5^\circ\mathrm{C}$ and $-20^\circ\mathrm{C}$.

## Regimes and model breakdown

Ideal dilute cryoscopy and constant-$\Delta H_f$ liquidus approximations lose accuracy across three important cryobiological regimes:

- **Concentrated non-ideal vitrification solutions ($C > 2\text{–}3\ \mathrm{M}$):** Strong hydrogen-bond hydration shells around DMSO, glycerol, and trehalose bind free water molecules tightly, causing second and third osmotic virial terms ($B_2 m^2 + B_3 m^3$) to make *true* freezing-point depressions dramatically steeper than linear $K_f m_{\mathrm{osm}}$ predicts. A $6\ \mathrm{M}$ DMSO solution depresses freezing near $-40^\circ\mathrm{C}$ rather than the naive ideal estimate of $-11^\circ\mathrm{C}$!
- **Eutectic salt precipitation ($T \le T_{\mathrm{eut}}$):** Binary NaCl–water hits its eutectic point at $-21.1^\circ\mathrm{C}$ ($252.0\ \mathrm{K}$, $23.3\ \mathrm{wt\%}$ NaCl), where hydrohalite ($\mathrm{NaCl\cdot 2H_2O}$) co-crystallizes alongside ice. In multi-buffer saline, selective precipitation of sodium versus potassium phosphate salts can swing unfrozen channel $\mathrm{pH}$ by $2\text{–}3$ units unless buffered thoughtfully.
- **Kinetic vitrification bypassing equilibrium ($T \to T_g'$):** Below roughly $-40^\circ\mathrm{C}$ in concentrated CPA mixtures, rapidly rising viscosity freezes out equilibrium ice growth entirely, trapping a maximally freeze-concentrated amorphous glass at glass-transition temperature $T_g'$ rather than following the equilibrium eutectic crystal boundary.

All equations, phase benchmarks, and buffer parameters in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical preservation, human organ transplant, or FDA/AATB certification claims.
