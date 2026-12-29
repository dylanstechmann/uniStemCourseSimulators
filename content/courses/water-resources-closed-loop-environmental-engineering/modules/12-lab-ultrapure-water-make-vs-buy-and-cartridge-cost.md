# Type-I/II Lab Ultrapure Water Make-vs.-Buy Lifecycle Cost & Cartridge Amortization

## Learning aims

Small independent workshops, university research labs, and multi-bench biotech suites face a recurring water-utility architecture decision: should the facility **buy** pre-packaged bottled Type-I/II reagent water, operate point-of-use **disposable mixed-bed DI cartridges** directly on municipal tap water, or invest capital in an on-site **RO + EDI/DI polishing skid**? Intuition frequently misleads buyers in both directions: low-volume benches ($< 500\ \mathrm{L/yr}$) that purchase an elaborate RO/EDI system end up paying ruinous per-liter amortized capital and calendar biofouling replacement costs, whereas busy labs ($> 10{,}000\ \mathrm{L/yr}$) buying bottled Type-I water or running tap water straight onto mixed-bed cartridges waste thousands of currency units annually on packaging or exhausted resin! This module develops rigorous lifecycle-cost engineering using **synthetic unitless currency ($\mathrm{CU}$)** so every economic calculation stays transparent and divorced from live vendor quotes: deriving the Capital Recovery Factor ($\mathrm{CRF}$), ionic-load versus calendar-capped cartridge replacement frequencies, Levelized Cost of Ultrapure Water ($\mathrm{LCOW}$), make-versus-buy breakeven annual demand $V_{\mathrm{BE}}$, and simple payback periods for upstream RO pretreatment.

## Fixed, variable, and calendar-limited cost structures in lab water systems

Laboratory ultrapure water systems combine three distinct economic cost layers:
1. **Annualized capital cost ($C_{\mathrm{cap,ann}}$):** Upfront equipment purchase and installation ($\mathrm{CAPEX}$, in $\mathrm{CU}$) amortized over asset service life $N$ (years) at real discount rate $r$ (per year).
2. **Volume-proportional variable costs ($c_{\mathrm{var}}$):** Feedwater purchase, brine sewer charge, pumping and EDI electricity ($\mathrm{SEC} \cdot p_{\mathrm{elec}}$), and **ionic-exhaustion cartridge replacements** proportional to total ion equivalents removed ($V_{\mathrm{yr}}\,C_{\mathrm{feed,eq}}$).
3. **Calendar-limited hygiene & maintenance costs:** Even if a lab draws only $50\ \mathrm{L/yr}$, stagnant polishing resin beds, UV-C lamps ($185/254\ \mathrm{nm}$), and $0.22\ \mu\mathrm{m}$ final capsule filters suffer bacterial biofilm colonization and lamp output decay, enforcing a **minimum annual calendar replacement floor** $n_{\mathrm{cal}}$ (typically $1$ to $2$ cartridge changes per year regardless of volume!). Ignoring calendar replacement caps produces artificially rosy unit costs for underutilized equipment.

## Derivation: Capital Recovery Factor, cartridge amortization, LCOW, and make-vs.-buy breakeven

### 1. Annualized capital amortization via the Capital Recovery Factor

An upfront investment $\mathrm{CAPEX}$ ($\mathrm{CU}$) paid at $t = 0$ is financially equivalent to $N$ uniform end-of-year payments $C_{\mathrm{cap,ann}}$ discounted at annual rate $r > 0$ when their present values match:

$$
\mathrm{CAPEX} = \sum_{k=1}^{N} \frac{C_{\mathrm{cap,ann}}}{(1 + r)^k} = C_{\mathrm{cap,ann}}\,\frac{1 - (1 + r)^{-N}}{r}.
$$

Inverting the finite geometric series defines the dimensionless **Capital Recovery Factor ($\mathrm{CRF}$)**:

$$
\mathrm{CRF}(r, N) = \frac{r\,(1 + r)^N}{(1 + r)^N - 1}, \qquad C_{\mathrm{cap,ann}} = \mathrm{CAPEX}\cdot\mathrm{CRF}(r, N).
$$

Notice that in the zero-discount limit ($r \to 0$), $\mathrm{CRF}(0, N) = 1/N$ reduces cleanly to straight-line depreciation; at $r = 6\%$ over $N = 8\ \mathrm{yr}$, $\mathrm{CRF} = 0.16104\ \mathrm{yr^{-1}}$ (compared with $0.125\ \mathrm{yr^{-1}}$ straight-line, reflecting the $28.8\%$ time-value-of-money carrying cost!).

### 2. Ionic-load versus calendar-limited cartridge amortization

From Module 7 ion-exchange stoichiometry, a polishing cartridge of operating capacity $q_{\mathrm{cart}}$ ($\mathrm{eq/cartridge}$) treating annual lab demand $V_{\mathrm{yr}}$ ($\mathrm{L/yr}$) at feed ionic normality $C_{\mathrm{feed,eq}}$ ($\mathrm{eq/L}$) experiences ionic exhaustion rate $n_{\mathrm{ion}} = V_{\mathrm{yr}}\,C_{\mathrm{feed,eq}} / q_{\mathrm{cart}}$ cartridges per year. Enforcing the minimum calendar sanitation floor $n_{\mathrm{cal}}$ gives true annual cartridge demand and cost (at unit cartridge price $p_{\mathrm{cart}}$ in $\mathrm{CU/cartridge}$):

$$
n_{\mathrm{cart,yr}} = \max\!\left(\frac{V_{\mathrm{yr}}\,C_{\mathrm{feed,eq}}}{q_{\mathrm{cart}}},\;n_{\mathrm{cal}}\right), \qquad C_{\mathrm{cart,yr}} = n_{\mathrm{cart,yr}}\,p_{\mathrm{cart}}.
$$

When $n_{\mathrm{ion}} > n_{\mathrm{cal}}$ (**ionic-limited regime**), cartridge cost scales linearly with demand at variable rate $c_{\mathrm{cart}} = (C_{\mathrm{feed,eq}} / q_{\mathrm{cart}})\,p_{\mathrm{cart}}$ ($\mathrm{CU/L}$). When $n_{\mathrm{ion}} < n_{\mathrm{cal}}$ (**calendar-limited regime**), cartridge cost behaves like a **fixed annual overhead** $n_{\mathrm{cal}}\,p_{\mathrm{cart}}$, causing unit water cost to skyrocket at low annual volume!

### 3. Levelized Cost of Ultrapure Water ($\mathrm{LCOW}$) and breakeven demand

Dividing total annualized system cost by annual delivered ultrapure volume $V_{\mathrm{yr}}$ defines the **Levelized Cost of Ultrapure Water ($\mathrm{LCOW}$, in $\mathrm{CU/L}$ or $\mathrm{CU/m^3}$)**:

$$
\mathrm{LCOW} = \frac{C_{\mathrm{cap,ann}} + C_{\mathrm{cart,yr}} + C_{\mathrm{elec,yr}} + C_{\mathrm{feed,yr}} + C_{\mathrm{maint,yr}}}{V_{\mathrm{yr}}}.
$$

Now compare buying bottled Type-I water at delivered price $p_{\mathrm{buy}}$ ($\mathrm{CU/L}$) against operating an on-site system having fixed annual overhead $C_{\mathrm{fixed,yr}}$ ($\mathrm{CU/yr}$) and constant marginal variable cost $c_{\mathrm{var}} < p_{\mathrm{buy}}$ ($\mathrm{CU/L}$). Setting total annual make cost equal to total annual buy cost ($C_{\mathrm{fixed,yr}} + c_{\mathrm{var}} V_{\mathrm{BE}} = p_{\mathrm{buy}} V_{\mathrm{BE}}$) yields the **make-versus-buy breakeven annual demand** $V_{\mathrm{BE}}$:

$$
V_{\mathrm{BE}} = \frac{C_{\mathrm{fixed,yr}}}{p_{\mathrm{buy}} - c_{\mathrm{var}}}.
$$

Whenever annual lab demand sits strictly below $V_{\mathrm{BE}}$, purchasing bottled Type-I water is strictly cheaper (and avoids maintenance labor!). Above $V_{\mathrm{BE}}$, on-site generation yields rapidly growing annual savings.

### 4. Simple payback period for RO pretreatment upgrades

Adding an RO pre-stage ($\Delta\mathrm{CAPEX}$) ahead of a tap-fed mixed-bed DI polisher slashes feed ionic normality $C_{\mathrm{feed,eq}}$ by $95\%$ to $99\%$, cutting annual cartridge expenditure dramatically while adding modest RO electricity and membrane maintenance. Defining net annual operating savings $\Delta C_{\mathrm{op,yr}} = C_{\mathrm{op,base}} - C_{\mathrm{op,RO}} > 0$, the **Simple Payback Period ($\mathrm{SPB}$, in years)** is

$$
\mathrm{SPB} = \frac{\Delta\mathrm{CAPEX}}{\Delta C_{\mathrm{op,yr}}}.
$$

## Fully worked example

Evaluate a synthetic university analytical-chemistry laboratory requiring $V_{\mathrm{yr}} = 12{,}000\ \mathrm{L/yr}$ ($12.0\ \mathrm{m^3/yr}$, about $48\ \mathrm{L}$ per working day) of Type-I ultrapure water using synthetic unitless currency ($\mathrm{CU}$). An on-site RO + DI polishing skid costs $\mathrm{CAPEX} = 18{,}000\ \mathrm{CU}$ ($r = 6.0\%$, life $N = 8\ \mathrm{yr}$), requires $C_{\mathrm{maint,yr}} = 600\ \mathrm{CU/yr}$ preventive service, $C_{\mathrm{elec,yr}} = 180\ \mathrm{CU/yr}$, and $C_{\mathrm{feed,yr}} = 120\ \mathrm{CU/yr}$ (combined utility variable cost $300 / 12{,}000 = 0.0250\ \mathrm{CU/L}$). The RO permeate feeds mixed-bed cartridges ($q_{\mathrm{cart}} = 2.00\ \mathrm{eq}$, $p_{\mathrm{cart}} = 450\ \mathrm{CU}$, calendar floor $n_{\mathrm{cal}} = 2.0\ \mathrm{cart/yr}$) at ionic normality $C_{\mathrm{feed,eq}} = 0.500\ \mathrm{meq/L} = 5.00 \times 10^{-4}\ \mathrm{eq/L}$.

1. **Capital Recovery Factor and annualized capital charge:**
   $$
   \mathrm{CRF}(0.06, 8) = \frac{0.06\,(1.06)^8}{(1.06)^8 - 1} = \frac{0.06 \times 1.59385}{0.59385} = 0.161036\ \mathrm{yr^{-1}},
   $$
   $$
   C_{\mathrm{cap,ann}} = 18{,}000 \times 0.161036 = 2898.65\ \mathrm{CU/yr}.
   $$

2. **Cartridge replacement frequency and annual cartridge cost:**
   - Ionic demand: $n_{\mathrm{ion}} = (12{,}000 \times 5.00 \times 10^{-4}) / 2.00 = 6.00 / 2.00 = 3.00\ \mathrm{cart/yr}$.
   - Comparing against calendar floor $n_{\mathrm{cal}} = 2.0\ \mathrm{cart/yr}$: $n_{\mathrm{cart,yr}} = \max(3.00, 2.00) = 3.00\ \mathrm{cart/yr}$ (ionic-limited!).
   - Annual cartridge cost: $C_{\mathrm{cart,yr}} = 3.00 \times 450 = 1350.0\ \mathrm{CU/yr}$ ($0.1125\ \mathrm{CU/L}$).

3. **Total annual cost and Levelized Cost of Ultrapure Water ($\mathrm{LCOW}$):**
   $$
   C_{\mathrm{tot,yr}} = 2898.65 + 1350.0 + 180.0 + 120.0 + 600.0 = 5148.65\ \mathrm{CU/yr},
   $$
   $$
   \mathrm{LCOW} = \frac{5148.65}{12{,}000} = 0.4291\ \mathrm{CU/L} \quad (429.1\ \mathrm{CU/m^3}).
   $$
   Notice the cost breakdown: capital amortization drives $56.3\%$, DI cartridges $26.2\%$, service $11.7\%$, and electricity + feedwater combined only $5.8\%$!

4. **Make-versus-buy breakeven demand against bottled Type-I water ($p_{\mathrm{buy}} = 2.50\ \mathrm{CU/L}$):**
   With $C_{\mathrm{fixed,yr}} = 2898.65 + 600.0 = 3498.65\ \mathrm{CU/yr}$ and ionic-limited $c_{\mathrm{var}} = 0.1125 + 0.0250 = 0.1375\ \mathrm{CU/L}$:
   $$
   V_{\mathrm{BE}} = \frac{3498.65}{2.50 - 0.1375} = \frac{3498.65}{2.3625} = 1480.9\ \mathrm{L/yr}.
   $$
   This first estimate ignores the calendar limit on cartridge life. At $V = 1481\ \mathrm{L/yr}$, ionic exhaustion is only $0.37\ \mathrm{cart/yr}$, so the $2.0\ \mathrm{cart/yr}$ calendar cap actually binds, adding $900\ \mathrm{CU/yr}$ to fixed cost ($C_{\mathrm{fixed,cal}} = 4398.65\ \mathrm{CU/yr}$, $c_{\mathrm{var}} = 0.0250\ \mathrm{CU/L}$) and lifting the true calendar-constrained breakeven to $4398.65 / (2.50 - 0.025) = 1777\ \mathrm{L/yr}$! At $12{,}000\ \mathrm{L/yr}$, making water on-site beats buying bottled water by more than $5.8\times$ ($5149$ vs. $30{,}000\ \mathrm{CU/yr}$)!

5. **Simple payback of adding an RO pre-stage ($\Delta\mathrm{CAPEX} = 6000\ \mathrm{CU}$):**
   Without RO pretreatment, municipal tap water at $C_{\mathrm{feed,eq}} = 2.00\ \mathrm{meq/L}$ ($4\times$ higher than RO permeate) consumes $12.0\ \mathrm{cart/yr} \times 450 = 5400\ \mathrm{CU/yr}$, compared with $1350\ \mathrm{CU/yr}$ cartridges plus $50\ \mathrm{CU/yr}$ extra RO power/membrane upkeep ($1400\ \mathrm{CU/yr}$) with RO. Net savings equal $5400 - 1400 = 4000\ \mathrm{CU/yr}$, giving
   $$
   \mathrm{SPB} = \frac{6000}{4000} = 1.50\ \mathrm{years}.
   $$

## Regimes, assumptions, and non-operational scope boundaries

Lifecycle amortization using synthetic unitless currency ($\mathrm{CU}$) excludes taxes, institutional overhead, space rent, operator validation time, plastic-bottle waste disposal logistics, and hazardous-waste fees for spent chemical regenerants. Furthermore, lab water quality specifications for clinical diagnostics, tissue culture, and pharmaceutical **Water for Injection (WFI)** mandate endotoxin, RNase/DNase, TOC, and microbial validation certifications that dominate lifecycle costs far beyond ionic cartridge counts. All economic figures in this personal hobby and learning open-source STEM module are AI-assisted original synthetic teaching models conferring **no potable-water regulatory certification, municipal permit approval, Professional Engineer (PE) stamp, clinical/pharmaceutical WFI release, academic credit, or HR credentialing**.
