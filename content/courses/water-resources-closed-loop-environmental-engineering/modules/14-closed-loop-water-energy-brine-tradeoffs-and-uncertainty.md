# Closed-Loop Water-Energy-Brine Trade-Offs, Treatment Train Selection & Uncertainty Budgets

## Learning aims

Up to this point, we have designed individual water-treatment unit operations—carbonate stabilization, coagulation, settling, granular filtration, reverse osmosis, ion exchange, UV-C disinfection, and biological reactors—largely one module at a time. In an integrated closed-loop laboratory or campus water utility, however, **water recovery, electrical energy consumption, chemical dosing, and brine disposal lock together in tight nonlinear trade-offs**. Pushing reverse-osmosis recovery $Y$ upward shrinks waste brine volume dramatically, yet drives brine concentration factor $\mathrm{CF} = 1/(1 - Y)$ toward asymptotes where osmotic pressure, high-pressure pump power, and calcite/gypsum scaling explode. Furthermore, real flowmeters, pressure transducers, particle sizers, and bed-porosity assays all carry finite measurement uncertainties that propagate nonlinearly—sometimes magnifying a $3\%$ input uncertainty into a $14\%$ design error! This module synthesizes multi-constraint treatment-train selection, quantifies the **water-energy-brine Pareto frontier**, derives GUM quadrature uncertainty propagation and variance-share budgets for Stokes settling, Carman-Kozeny headloss, and RO specific energy, and identifies which sensors deserve calibration priority.

## Multi-constraint treatment train selection and the water-energy-brine nexus

Selecting an appropriate water-utility architecture requires mapping source-water quality against end-use purity targets and disposal constraints rather than defaulting to the most complex technology:
- **High turbidity, low TDS ($< 300\ \mathrm{mg/L}$), non-potable reuse:** Coagulation + inclined-plate settling + rapid granular filtration + UV-C disinfection ($\mathrm{SEC} \approx 0.15\text{ to }0.35\ \mathrm{kW\cdot h/m^3}$, minimal brine!). Adding RO unnecessarily wastes $20\%$ to $25\%$ of feedwater as reject concentrate and triples electricity draw.
- **Brackish feed or greywater reclamation ($1000\text{ to }5000\ \mathrm{mg/L\ TDS}$) feeding lab utilities:** Granular/UF pretreatment + acid/antiscalant conditioning + brackish RO with an isobaric energy-recovery device (ERD) + UV-C polishing ($\mathrm{SEC} \approx 0.9\text{ to }1.6\ \mathrm{kW\cdot h/m^3}$).
- **Type-I/II analytical lab ultrapure water ($> 1\text{ to }18.2\ \mathrm{M\Omega\cdot cm}$):** Municipal pretreatment + RO pre-stage + continuous EDI (for high flow $> 10\ \mathrm{m^3/yr}$) or mixed-bed DI cartridges + $185/254\ \mathrm{nm}$ TOC/germicidal UV + $0.22\ \mu\mathrm{m}$ terminal capsule filter.
- **High-strength organic laboratory or campus biowaste ($\mathrm{COD} > 3000\ \mathrm{mg/L}$):** Anaerobic digestion with biogas CHP + side-stream struvite phosphorus recovery ahead of aerobic polishing, turning an energy sink into a net energy-and-nutrient recovery node.

Across every membrane-based reuse train, recovery ratio $Y = Q_p / Q_f$ governs the central **water-energy-brine trade-off**:

$$
q_{\mathrm{brine}} = \frac{Q_b}{Q_p} = \frac{1 - Y}{Y}, \qquad \mathrm{CF} = \frac{1}{1 - Y}, \qquad \mathrm{SEC}_{\mathrm{RO}} = \frac{\Delta P_{f,\mathrm{MPa}}}{3.6\,\eta_p}\left(\frac{1 - \eta_{\mathrm{ERD}}\,(1 - Y)}{Y}\right).
$$

Watch how $q_{\mathrm{brine}}$ (cubic meters of waste brine discharged per cubic meter of purified permeate produced) and $\mathrm{CF}$ pull in opposite directions: raising $Y$ from $0.50$ to $0.80$ slashes specific brine volume $4\times$ (from $1.00$ down to $0.25\ \mathrm{m^3/m^3}$), cutting brine-hauling costs by $75\%$—yet simultaneously multiplies brine salinity and osmotic pressure by $2.5\times$ (from $\mathrm{CF} = 2.0$ to $5.0$), demanding higher feed pressure $\Delta P_f$ and stricter calcite/silica scaling prevention! Pushing further toward Zero Liquid Discharge (ZLD, $Y > 95\%$) via mechanical vapor recompression evaporators and crystallizers cuts liquid brine to near zero at a brutal electrical penalty of $15\text{ to }35\ \mathrm{kW\cdot h/m^3}$ of concentrate evaporated.

## Derivation: GUM quadrature uncertainty propagation and variance-share dominance

Suppose a calculated engineering performance metric $Z = f(x_1, x_2, \dots, x_k)$ depends on $k$ independent measured or estimated physical inputs $x_i$ carrying standard relative uncertainties $u_r(x_i) = u(x_i) / |x_i|$. Linearizing $\ln Z$ via first-order Taylor expansion defines the dimensionless **local logarithmic sensitivity exponent** $s_i$ for each input:

$$
s_i = \frac{\partial \ln Z}{\partial \ln x_i} = \frac{x_i}{Z}\frac{\partial Z}{\partial x_i}.
$$

Assuming uncorrelated input measurement errors, the Guide to the Expression of Uncertainty in Measurement (GUM) combines relative standard uncertainties in **quadrature**, and defines each variable's fractional **variance share** $w_i$ ($\sum w_i = 1$):

$$
u_r(Z) = \sqrt{\sum_{i=1}^{k} \left(s_i\,u_r(x_i)\right)^2}, \qquad w_i = \frac{\left(s_i\,u_r(x_i)\right)^2}{\left(u_r(Z)\right)^2}.
$$

Apply this general machinery to three flagship water-engineering equations—revealing dramatic nonlinear sensitivity amplification!

### 1. Stokes terminal settling velocity ($v_s \propto \Delta\rho\,d_p^2 / \mu$)

Differentiating $\ln v_s = \ln(g/18) + \ln(\Delta\rho) + 2\ln d_p - \ln\mu$ gives sensitivity exponents $s_{\Delta\rho} = +1$, $s_{d_p} = +2$, and $s_\mu = -1$:

$$
u_r(v_s) = \sqrt{u_r(\Delta\rho)^2 + \left(2\,u_r(d_p)\right)^2 + u_r(\mu)^2}.
$$

Because particle diameter enters squared, its uncertainty gets multiplied by **$2$** inside the amplitude and by **$4$** inside the variance share!

### 2. Carman-Kozeny clean-bed filtration headloss ($h_{L,0} \propto \frac{(1 - \varepsilon)^2}{\varepsilon^3}\,d_g^{-2}\,v_f$)

Differentiate $\ln h_{L,0}$ with respect to $\ln \varepsilon$ carefully via the chain rule:

$$
\frac{\partial \ln h_{L,0}}{\partial \varepsilon} = \frac{-2}{1 - \varepsilon} - \frac{3}{\varepsilon} = -\frac{3 - \varepsilon}{\varepsilon\,(1 - \varepsilon)} \implies s_\varepsilon = \varepsilon\,\frac{\partial \ln h_{L,0}}{\partial \varepsilon} = -\frac{3 - \varepsilon}{1 - \varepsilon}.
$$

Evaluate $|s_\varepsilon|$ at typical sand-filter porosity $\varepsilon = 0.42$:

$$
|s_\varepsilon| = \frac{3 - 0.42}{1 - 0.42} = \frac{2.58}{0.58} = 4.448!
$$

That sensitivity exponent of **$-4.45$** means bed porosity carries nearly **$20\times$ larger variance weight** ($4.448^2 = 19.79$) than a linear flowmeter error! Combining porosity, grain diameter ($s_{d_g} = -2$), and superficial velocity ($s_{v_f} = +1$) gives

$$
u_r(h_{L,0}) = \sqrt{\left(\frac{3 - \varepsilon}{1 - \varepsilon}\,u_r(\varepsilon)\right)^2 + \left(2\,u_r(d_g)\right)^2 + u_r(v_f)^2}.
$$

### 3. Reverse-osmosis pumping specific energy ($\mathrm{SEC}_{\mathrm{RO}} = \frac{\Delta P_f}{3.6\,\eta_p\,Y}$ without ERD)

All three factors enter linearly with unit magnitude exponents ($s_{\Delta P} = +1$, $s_{\eta_p} = -1$, $s_Y = -1$):

$$
u_r(\mathrm{SEC}_{\mathrm{RO}}) = \sqrt{u_r(\Delta P_f)^2 + u_r(\eta_p)^2 + u_r(Y)^2}.
$$

Because uncertainties add in quadrature rather than linearly, upgrading the *smallest* sensor uncertainty barely moves $u_r(Z)$—metrology budgets MUST target the single dominant variance driver (largest $w_i$)!

## Fully worked example

Conduct a combined water-energy-brine trade-off and quadrature uncertainty audit for a synthetic closed-loop laboratory desalination and pretreatment facility.

1. **Water-energy-brine recovery comparison ($Q_p = 2.00\ \mathrm{m^3/h}$, comparing $Y = 0.50$ vs. $Y = 0.80$):**
   - At $Y = 0.50$: $q_{\mathrm{brine}} = (1 - 0.50)/0.50 = 1.000\ \mathrm{m^3/m^3}$ ($2.00\ \mathrm{m^3/h}$ brine), $\mathrm{CF} = 2.00$.
   - At $Y = 0.80$: $q_{\mathrm{brine}} = (1 - 0.80)/0.80 = 0.250\ \mathrm{m^3/m^3}$ ($0.50\ \mathrm{m^3/h}$ brine, a $-75.0\%$ brine volume reduction!), while $\mathrm{CF} = 5.00$ ($2.50\times$ higher brine salinity and osmotic pressure!).
   - Compare RO pump SEC at $\Delta P_f = 1.80\ \mathrm{MPa}$, $\eta_p = 0.75$, $Y = 0.75$ without vs. with an $80\%$ ERD:
     $$
     \mathrm{SEC}_{\mathrm{no\,ERD}} = \frac{1.80}{3.6 \times 0.75 \times 0.75} = 0.8889\ \mathrm{kW\cdot h/m^3}, \qquad \mathrm{SEC}_{\mathrm{ERD}} = 0.8889\,[1 - 0.80(0.25)] = 0.7111\ \mathrm{kW\cdot h/m^3}.
     $$

2. **Quadrature uncertainty budget for Stokes settling velocity ($u_r(\Delta\rho) = 2.0\%$, $u_r(d_p) = 4.0\%$, $u_r(\mu) = 2.5\%$):**
   $$
   u_r(v_s) = \sqrt{(2.0)^2 + (2 \times 4.0)^2 + (2.5)^2} = \sqrt{4.00 + 64.00 + 6.25} = \sqrt{74.25} = 8.617\%.
   $$
   Variance share of particle diameter $d_p$:
   $$
   w_{d_p} = \frac{64.00}{74.25} = 0.8620 \quad (86.20\%!).
   $$
   Buying a $10\times$ more accurate viscometer ($u_r(\mu): 2.5\% \to 0.25\%$) would cut $u_r(v_s)$ barely from $8.62\%$ to $8.25\%$, whereas improving laser-diffraction particle sizing ($u_r(d_p): 4.0\% \to 2.0\%$) slashes $u_r(v_s)$ almost in half to $5.12\%$!

3. **Quadrature uncertainty budget for Carman-Kozeny headloss at $\varepsilon = 0.42$ ($|s_\varepsilon| = 4.4483$; $u_r(\varepsilon) = 3.0\%$, $u_r(d_g) = 2.5\%$, $u_r(v_f) = 2.0\%$):**
   - Porosity term: $4.4483 \times 3.0\% = 13.345\%$ (squared: $178.084$).
   - Grain-size term: $2 \times 2.5\% = 5.00\%$ (squared: $25.000$).
   - Velocity term: $1 \times 2.0\% = 2.00\%$ (squared: $4.000$).
   - Combined relative uncertainty and porosity variance share:
     $$
     u_r(h_{L,0}) = \sqrt{178.084 + 25.000 + 4.000} = \sqrt{207.084} = 14.39\%, \qquad w_\varepsilon = \frac{178.084}{207.084} = 86.00\%.
     $$

4. **RO SEC uncertainty budget ($u_r(\Delta P_f) = 2.0\%$, $u_r(\eta_p) = 3.0\%$, $u_r(Y) = 2.5\%$):**
   $$
   u_r(\mathrm{SEC}_{\mathrm{RO}}) = \sqrt{2.0^2 + 3.0^2 + 2.5^2} = \sqrt{19.25} = 4.387\%,
   $$
   with pump efficiency $\eta_p$ contributing the largest variance share ($9.00 / 19.25 = 46.75\%$).

## Regimes, assumptions, and non-operational scope boundaries

First-order GUM quadrature assumes small symmetric relative uncertainties ($|s_i u_r(x_i)| \lesssim 0.20$) and statistically independent measurement errors; when sensors share a common calibration bias (such as paired feed and permeate flowmeters calibrated on the same drifted Coriolis bench) or when recovery $Y \to 0.90$ approaches nonlinear scaling cliffs, Monte Carlo uncertainty propagation with explicit covariance terms is required. Furthermore, real municipal brine disposal permits, zero-liquid-discharge environmental impact reviews, and electrical utility tariff schedules involve statutory frameworks well outside educational sensitivity budgets. All trade-off tables and uncertainty budgets in this personal hobby and learning open-source STEM module are AI-assisted original synthetic educational exercises conferring **no potable-water regulatory certification, municipal permit approval, Professional Engineer (PE) stamp, clinical/pharmaceutical WFI release, academic credit, or HR credentialing**.
