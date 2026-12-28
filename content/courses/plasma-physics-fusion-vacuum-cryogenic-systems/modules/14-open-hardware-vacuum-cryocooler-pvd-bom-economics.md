# Open-Hardware Research Vacuum Chambers, Cryocooler Thermal Shields & Lab-Scale Plasma/PVD BOM Economics

## Learning aims

University plasma physics groups, thin-film optics labs, and open-hardware research collectives rarely build multi-billion-unit fusion power plants—yet they routinely confront high-stakes hardware trade-offs when assembling benchtop **ConFlat (CF) ultra-high-vacuum chambers**, RF/DC magnetron sputtering **physical vapor deposition (PVD)** rigs, and closed-cycle **Gifford–McMahon (GM) cryocooler** test stands! Should a teaching laboratory build an in-house open-hardware UHV/PVD chamber using standardized CF-150/CF-200 stainless flanges, a dry scroll backing pump, and a $300\ \mathrm{L/s}$ turbomolecular cart, or continue paying external cleanroom foundry fees per wafer run? Should a $20\ \mathrm{K}$ cryostat pay higher upfront capital for a closed-cycle cryocooler rather than buying recurring liquid-helium dewars? And which single physical sensor dominates uncertainty in toroidal beta ($\beta_t$) or UHV conductance ($C_{\mathrm{tube}}$)? This module builds rigorous annualized lifecycle economics in arbitrary **synthetic unitless currency ($\mathrm{CU}$)** using the **Capital Recovery Factor ($\mathrm{CRF}$)**, **Levelized Cost per Experimental Shot ($\mathrm{LCES}$)**, make-versus-buy breakeven throughput, and simple cryocooler payback, paired with analytical **GUM (Guide to the Expression of Uncertainty in Measurement) quadrature uncertainty budgets** and fractional variance-share prioritization.

## Open-hardware vacuum/cryogenic BOM structure and lifecycle amortization in synthetic CU

To keep open-source educational exercises independent of fluctuating vendor quotes, currency exchange rates, and institutional utility contracts, all capital and operating budgets use **synthetic unitless currency ($\mathrm{CU}$)**. Standardizing a modular benchtop UHV/plasma chamber around ISO/ConFlat (CF) knife-edge copper-gasket hardware cleanly separates upfront capital bill-of-materials (**BOM**: 316L vacuum bell/cross, CF viewports and feedthroughs, dry scroll + turbomolecular pumping cart, Bayard–Alpert + capacitance gauges, RF matching network, and data acquisition) from recurring fixed maintenance (annual gauge calibration, scroll tip-seal kits, replacement copper gaskets) and variable per-shot consumables (ultra-high-purity $\mathrm{Ar}/\mathrm{N_2}$ gas, sputter target wear, substrate holders, and electricity).

Annualizing upfront capital $C_{\mathrm{cap}}$ ($\mathrm{CU}$) over service life $N$ (years) at annual discount rate $r$ (fraction per year) applies the **Capital Recovery Factor ($\mathrm{CRF}$)**:

$$
\mathrm{CRF}(r, N) = \frac{r\,(1 + r)^N}{(1 + r)^N - 1}, \qquad C_{\mathrm{ann}} = C_{\mathrm{cap}}\,\mathrm{CRF}(r, N).
$$

Adding fixed annual maintenance and calibration charges $C_{\mathrm{maint}}$ yields total fixed annual cost $C_{\mathrm{fix}} = C_{\mathrm{ann}} + C_{\mathrm{maint}}$. Dividing $C_{\mathrm{fix}}$ across $N_{\mathrm{shots}}$ experimental runs per year and adding variable per-run consumable cost $c_{\mathrm{var}}$ ($\mathrm{CU/shot}$) yields the **Levelized Cost per Experimental Shot ($\mathrm{LCES}$)**:

$$
\mathrm{LCES} = \frac{C_{\mathrm{ann}} + C_{\mathrm{maint}}}{N_{\mathrm{shots}}} + c_{\mathrm{var}} \quad \left(\mathrm{CU/shot}\right).
$$

Comparing $\mathrm{LCES}$ against an external shared-facility foundry fee $p_{\mathrm{ext}}$ ($\mathrm{CU/shot}$, with $p_{\mathrm{ext}} > c_{\mathrm{var}}$) immediately determines the **make-versus-buy breakeven annual shot volume** $N_{\mathrm{BE}}$:

$$
N_{\mathrm{BE}} = \frac{C_{\mathrm{ann}} + C_{\mathrm{maint}}}{p_{\mathrm{ext}} - c_{\mathrm{var}}}.
$$

Below $N_{\mathrm{BE}}$, amortizing an idle vacuum rig costs more per experiment than outsourcing to a shared facility; above $N_{\mathrm{BE}}$, in-house open-hardware ownership drives marginal run cost down rapidly toward $c_{\mathrm{var}}$! Likewise, comparing a closed-cycle cryocooler capital increment $\Delta C_{\mathrm{cap}}$ against recurring avoided liquid-cryogen refill bills $\Delta S_{\mathrm{yr}}$ (avoided liquid cryogen minus compressor electricity and cold-head maintenance) yields **simple payback time** $t_{\mathrm{PB}} = \Delta C_{\mathrm{cap}} / \Delta S_{\mathrm{yr}}$, verifying payback well inside the cryocooler's $8$–$10\ \mathrm{yr}$ service horizon.

## Derivation: GUM quadrature uncertainty budgets and fractional variance shares

Engineering calculations combine measured inputs ($x_1, x_2, \dots, x_m$) carrying independent relative standard uncertainties $u_{r,i} = u(x_i) / |x_i|$ (in $\%$ or fraction) through nonlinear power-law formulas $y = K \prod_{i=1}^m x_i^{s_i}$. Taking natural logarithms $\ln y = \ln K + \sum_i s_i \ln x_i$ yields exact constant **logarithmic sensitivity elasticities** $s_i = \partial \ln y / \partial \ln x_i$. Under first-order GUM propagation for uncorrelated inputs, combined relative standard uncertainty $u_r(y)$ and each input's **fractional variance share** $w_i$ obey:

$$
u_r(y) = \sqrt{\sum_{i=1}^m \left(s_i\,u_{r,i}\right)^2}, \qquad w_i\ (\%) = 100\,\frac{\left(s_i\,u_{r,i}\right)^2}{\sum_{j=1}^m \left(s_j\,u_{r,j}\right)^2}.
$$

### 1. Toroidal plasma beta uncertainty budget ($\beta_t = 2\mu_0 (2 n_e k_B T) / B_0^2$)

Taking natural logarithms gives $\ln\beta_t = \text{const} + \ln n_e + \ln T - 2\ln B_0$, exposing exact elasticities:

$$
s_{n_e} = +1.0, \qquad s_T = +1.0, \qquad s_{B_0} = -2.0,
$$

$$
u_r(\beta_t) = \sqrt{u_r(n_e)^2 + u_r(T)^2 + \left[-2.0\,u_r(B_0)\right]^2}.
$$

Observe the calibration priority lesson: magnetic field $B_0$ enters squared ($|s_{B_0}| = 2.0$, giving $4\times$ variance amplification per percent!), yet Hall/NMR magnetometers typically measure $B_0$ to $\pm 1.5\%$ whereas Thomson-scattering electron temperature $T$ often carries $\pm 5.0\%$ uncertainty—making **$T$ the single dominant driver of $\beta_t$ variance**!

### 2. Free-molecular tube conductance and base-pressure uncertainty ($P_{\mathrm{base}} \propto q_{\mathrm{out}} A L / d^3$)

In a conductance-limited UHV manifold ($C_{\mathrm{tube}} \propto d^3 / L$, Module 10), taking logarithms of $C_{\mathrm{tube}}$ gives $\ln C_{\mathrm{tube}} = \text{const} + 3\ln d - \ln L + \frac{1}{2}\ln T - \frac{1}{2}\ln M$, yielding the unforgiving cubic **bore-diameter elasticity**:

$$
s_d = +3.0, \qquad s_L = -1.0, \qquad s_T = +0.5, \qquad s_M = -0.5.
$$

Because $|s_d| = 3.0$, every $\pm 2.0\%$ error in effective inner pipe/bellows diameter $d$ translates into a **$\pm 6.0\%$ error in free-molecular conductance** ($3^2 = 9\times$ variance weight per percent squared compared to length $L$!)—while wall outgassing flux $q_{\mathrm{out}}$ (often uncertain by $\pm 20\%$–$50\%$ unless measured in situ via rate-of-rise!) typically dominates absolute $P_{\mathrm{base}}$ prediction uncertainty!

## Fully worked example

Evaluate BOM amortization, shot breakeven, cryocooler payback, and GUM quadrature budgets for a synthetic open-hardware UHV/PVD plasma chamber and diagnostic suite.

1. **Annualized open-hardware UHV/PVD BOM capital charge ($C_{\mathrm{cap}} = 36{,}000\ \mathrm{CU}$, $r = 0.060$, $N = 8\ \mathrm{yr}$):**
   - Capital Recovery Factor:

$$
(1.060)^8 = 1.593848, \qquad \mathrm{CRF}(0.060, 8) = \frac{0.060 \times 1.593848}{1.593848 - 1} = 0.161036\ \mathrm{yr^{-1}}.
$$

   - Annualized capital charge:

$$
C_{\mathrm{ann}} = 36{,}000 \times 0.161036 = 5797.3\ \mathrm{CU/yr}.
$$

   *(Expanding to a $45{,}000\ \mathrm{CU}$ dual-chamber cryostat BOM amortized at $r = 0.050$ over $N = 10\ \mathrm{yr}$ yields $\mathrm{CRF}(0.050, 10) = 0.129505$ and $C_{\mathrm{ann}} = 5827.7\ \mathrm{CU/yr}$.)*

2. **Levelized Cost per Experimental Shot ($\mathrm{LCES}$), breakeven volume, and cryocooler payback:**
   - Adding annual preventive upkeep and gauge calibration $C_{\mathrm{maint}} = 1202.7\ \mathrm{CU/yr}$ gives $C_{\mathrm{fix}} = 7000.0\ \mathrm{CU/yr}$. With variable gas/target/gasket consumable cost $c_{\mathrm{var}} = 15.0\ \mathrm{CU/shot}$ across $N_{\mathrm{shots}} = 200\ \mathrm{shots/yr}$:

$$
\mathrm{LCES} = \frac{7000.0}{200.0} + 15.0 = 35.0 + 15.0 = 50.0\ \mathrm{CU/shot}.
$$

   - Against external shared-cleanroom fees of $p_{\mathrm{ext}} = 100.0\ \mathrm{CU/shot}$, the open-hardware rig cuts per-shot cost in half, breaking even at

$$
N_{\mathrm{BE}} = \frac{7000.0}{100.0 - 15.0} = 82.4\ \mathrm{shots/yr}.
$$

   - Adding a $\Delta C_{\mathrm{cap}} = 18{,}000\ \mathrm{CU}$ closed-cycle $20\ \mathrm{K}$ cryocooler retrofit that avoids $9000\ \mathrm{CU/yr}$ of liquid-cryogen refills minus $1500\ \mathrm{CU/yr}$ compressor electricity ($\Delta S_{\mathrm{yr}} = 7500\ \mathrm{CU/yr}$) achieves a simple payback of $t_{\mathrm{PB}} = 18{,}000 / 7500 = 2.40\ \mathrm{yr}$ (well inside an $8\ \mathrm{yr}$ cold-head life!).

3. **GUM quadrature uncertainty budget and temperature variance share for toroidal plasma beta ($\beta_t \propto n_e T / B_0^2$):**
   Given independent diagnostic uncertainties $u_r(n_e) = 3.0\%$ (interferometry), $u_r(T) = 5.0\%$ (Thomson scattering), and $u_r(B_0) = 1.5\%$ (pickup coils/NMR):
   - Weighted squared variance contributions:
     - Electron density: $(1.0 \times 3.0)^2 = 9.00\ \%^2$.
     - Plasma temperature: $(1.0 \times 5.0)^2 = 25.00\ \%^2$.
     - Toroidal field: $(-2.0 \times 1.5)^2 = 9.00\ \%^2$.
   - Combined relative standard uncertainty in $\beta_t$:

$$
u_r(\beta_t) = \sqrt{9.00 + 25.00 + 9.00} = \sqrt{43.00} = 6.557\%.
$$

   - Fractional variance shares:

$$
w_T = 100\,\frac{25.00}{43.00} = 58.14\%, \qquad w_{n_e} = 20.93\%, \qquad w_{B_0} = 20.93\%.
$$

   Even though $B_0$ enters squared, Thomson-scattering temperature $T$ alone generates **$58.1\%$** of total $\beta_t$ variance—proving that upgrading spectrometer throughput or laser pulse averaging improves beta precision nearly $3\times$ more effectively than purchasing tighter magnetometers!

## Regimes, assumptions, and non-operational scope boundaries

First-order GUM quadrature assumes small independent symmetric uncertainties; whenever plasma pressure is extracted directly from a diamagnetic loop (bypassing $n_e$ and $T$) or when $n_e$ and $T$ share correlated laser calibration drifts, explicit covariance terms $2 s_i s_j u_{ij}$ must be added. Likewise, synthetic unitless currency ($\mathrm{CU}$) BOM models intentionally exclude cleanroom HVAC construction, facility electrical breaker upgrades, hazardous-gas scrubbing, institutional overhead, and tax depreciation. All open-hardware chamber concepts, cryocooler budgets, and economic figures in this personal hobby and learning open-source STEM module are strictly `synthetic-original` AI-assisted educational exercises (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no financial investment advice, ASME vacuum-vessel buckling certification, high-voltage/RF/cryogen-ODH operational safety clearance, PE stamp, university academic credit, or HR credentialing**.
