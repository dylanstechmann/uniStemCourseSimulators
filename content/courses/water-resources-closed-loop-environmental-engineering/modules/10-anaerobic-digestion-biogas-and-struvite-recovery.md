# Anaerobic Digestion, Methane Biogas Stoichiometry & Struvite Nutrient Recovery Mass Balances

## Learning aims

Aerobic activated sludge (Module 9) destroys dilute organic carbon reliably, yet it converts nearly half of the removed chemical energy into waste sludge while burning substantial blower electricity to push oxygen into water. For high-strength organic waste streams—such as waste activated sludge (WAS), food/fermentation residues, or concentrated biological laboratory media—**anaerobic digestion** flips the energy equation completely! In the strict absence of dissolved oxygen, syntrophic consortia of hydrolytic, acidogenic, acetogenic, and methanogenic microbes convert over $85\%$ of degraded COD directly into energy-rich **methane biogas** ($\mathrm{CH_4} + \mathrm{CO_2}$) while generating five-to-eight times less residual biomass than aerobic respiration. Furthermore, anaerobic digestion mineralizes organic nitrogen and phosphorus back into concentrated soluble ammonium ($\mathrm{NH_4^+}$) and orthophosphate ($\mathrm{PO_4^{3-}}$) in the dewatering liquor (centrate), creating a prime opportunity for closed-loop **struvite ($\mathrm{MgNH_4PO_4 \cdot 6H_2O}$)** mineral fertilizer recovery instead of nuisance pipe scaling or nutrient discharge. This module derives COD-to-methane gas stoichiometry, net anaerobic biomass yield corrections, biogas combined-heat-and-power (CHP) electrical budgets, and $1:1:1$ molar struvite precipitation mass balances.

## Four-stage anaerobic pathway and nutrient mobilization

Anaerobic conversion of complex particulate organics to methane proceeds through four coupled biochemical steps: (1) **hydrolysis** of insoluble polymers (proteins, lipids, carbohydrates) to soluble monomers; (2) **acidogenesis** to volatile fatty acids (VFAs), alcohols, $\mathrm{H_2}$, and $\mathrm{CO_2}$; (3) **acetogenesis** to acetate ($\mathrm{CH_3COO^-}$), $\mathrm{H_2}$, and $\mathrm{CO_2}$; and (4) **methanogenesis**, where acetoclastic and hydrogenotrophic archaea produce $\mathrm{CH_4}$ ($60\%$ to $70\%$ of biogas by volume, balance $\mathrm{CO_2}$ plus trace $\mathrm{H_2S}$ and water vapor). Because methanogens grow far more slowly than acidogenic bacteria ($\mu_{\max} \approx 0.2\text{ to }0.4\ \mathrm{d^{-1}}$ at mesophilic $35\ ^\circ\mathrm{C}$), digesters require long solids retention times ($\theta_c = 15\text{ to }30\ \mathrm{d}$) and stable bicarbonate alkalinity ($2000\text{ to }4000\ \mathrm{mg/L\ as\ CaCO_3}$) to prevent VFA accumulation from crashing pH below $6.5$ ("sour digester" failure).

Unlike aerobic oxidation—where biomass retains large fractions of nitrogen and phosphorus—anaerobic digestion's low biomass yield ($Y_{\mathrm{an}} \approx 0.06\text{ to }0.10\ \mathrm{g\ VSS / g\ COD}$) releases mineralized $\mathrm{NH_4^+}$ and $\mathrm{PO_4^{3-}}$ directly into the aqueous phase. Returning untreated digester centrate to the head of a water reclamation plant recycles up to $20\%$ to $30\%$ of the entire plant's nutrient load and causes unplanned crystalline **struvite** deposits inside pumps and heat exchangers! Controlled side-stream crystallization turns that scaling liability into a recoverable slow-release mineral product.

## Derivation: COD-to-methane stoichiometry, CHP power, and struvite precipitation balances

### 1. Exact COD equivalence of methane gas

Chemical Oxygen Demand measures the exact mass of molecular oxygen ($\mathrm{O_2}$, $M_{\mathrm{O_2}} = 32.00\ \mathrm{g/mol}$) needed to oxidize a reduced substance completely to $\mathrm{CO_2}$ and $\mathrm{H_2O}$. Writing complete combustion of methane:

$$
\mathrm{CH_4} + 2\,\mathrm{O_2} \longrightarrow \mathrm{CO_2} + 2\,\mathrm{H_2O}.
$$

One mole of $\mathrm{CH_4}$ consumes exactly $2\ \mathrm{mol\ O_2} = 64.00\ \mathrm{g\ COD}$! Because COD is strictly conserved in an anaerobic reactor (no external electron acceptor like $\mathrm{O_2}$ or $\mathrm{NO_3^-}$ enters), every gram of degraded feed COD that does not enter new anaerobic cell mass *must* leave in methane gas! Dividing the ideal-gas standard molar volume at STP ($273.15\ \mathrm{K}$, $101.325\ \mathrm{kPa}$, $V_m^{\mathrm{STP}} = 22.414\ \mathrm{NL/mol}$) by $64.00\ \mathrm{g\ COD / mol\ CH_4}$ yields the universal **theoretical methane yield per kilogram of COD converted**:

$$
Y_{\mathrm{CH_4,STP}} = \frac{22.414\ \mathrm{NL/mol}}{64.00\ \mathrm{g/mol}} = 0.35022\ \mathrm{Nm^3\ CH_4 / kg\ COD_{CH_4}}.
$$

At mesophilic reactor temperature $T = 35.0\ ^\circ\mathrm{C}$ ($308.15\ \mathrm{K}$) and $1\ \mathrm{atm}$, the ideal gas law scales actual volumetric yield to $0.35022 \times (308.15 / 273.15) = 0.3951\ \mathrm{m^3\ CH_4 / kg\ COD}$.

### 2. Net COD diverted to methane and CHP electrical output

Not $100\%$ of removed substrate $\Delta \mathrm{COD}_{\mathrm{rem}} = Q(\mathrm{COD}_{\mathrm{in}} - \mathrm{COD}_{\mathrm{out}})$ becomes methane; a small fraction synthesizes new anaerobic biomass at observed yield $Y_{\mathrm{an}}$ ($\mathrm{kg\ VSS / kg\ COD_{rem}}$), carrying $1.42\ \mathrm{kg\ COD / kg\ VSS}$ (Module 9). Subtracting biomass COD leaves exact methane-bound COD and daily standard methane volume $\dot{V}_{\mathrm{CH_4}}$ ($\mathrm{Nm^3/d}$):

$$
\Delta \mathrm{COD}_{\mathrm{CH_4}} = \Delta \mathrm{COD}_{\mathrm{rem}}\,(1 - 1.42\,Y_{\mathrm{an}}), \qquad \dot{V}_{\mathrm{CH_4}} = 0.35022\,\Delta \mathrm{COD}_{\mathrm{CH_4}}.
$$

Using the lower heating value of pure methane at STP, $\mathrm{LHV}_{\mathrm{CH_4}} = 35.80\ \mathrm{MJ/Nm^3} = 9.9444\ \mathrm{kW\cdot h/Nm^3}$, continuous biogas thermal power $P_{\mathrm{th}}$ ($\mathrm{kW}$) and combined-heat-and-power electrical output $P_{\mathrm{elec}}$ ($\mathrm{kW}$) at generator electrical efficiency $\eta_{\mathrm{CHP}}$ are

$$
P_{\mathrm{th}} = \frac{\dot{V}_{\mathrm{CH_4}}\,\mathrm{LHV}_{\mathrm{CH_4}}}{24\ \mathrm{h/d}}, \qquad P_{\mathrm{elec}} = \eta_{\mathrm{CHP}}\,P_{\mathrm{th}}.
$$

(Waste jacket and exhaust heat—roughly $45\%$ to $50\%$ of $P_{\mathrm{th}}$—typically heats the incoming sludge to $35\ ^\circ\mathrm{C}$, making mesophilic digestion thermally self-sustaining across moderate climates!)

### 3. Struvite precipitation stoichiometry and limiting-reagent mass balance

Struvite (magnesium ammonium phosphate hexahydrate, $\mathrm{MgNH_4PO_4 \cdot 6H_2O}$, molar mass $M_{\mathrm{struv}} = 245.41\ \mathrm{g/mol}$) crystallizes in a fluidized-bed reactor at slightly alkaline $\mathrm{pH} \approx 8.3\text{ to }8.8$ via equimolar reaction:

$$
\mathrm{Mg^{2+}} + \mathrm{NH_4^+} + \mathrm{PO_4^{3-}} + 6\,\mathrm{H_2O} \longrightarrow \mathrm{MgNH_4PO_4 \cdot 6H_2O}(s).
$$

Because one mole of struvite incorporates exactly **$1\ \mathrm{mol\ Mg}$ ($24.305\ \mathrm{g}$), $1\ \mathrm{mol\ N}$ ($14.007\ \mathrm{g}$), and $1\ \mathrm{mol\ P}$ ($30.974\ \mathrm{g}$)**, the mass yields per unit mass of phosphorus precipitated ($\Delta m_{\mathrm{P}} = \eta_{\mathrm{P}}\,Q_{\mathrm{cent}}\,C_{\mathrm{P,in}}$) are fixed stoichiometrically:

$$
\dot{n}_{\mathrm{struv}} = \frac{\Delta \dot{m}_{\mathrm{P}}}{M_{\mathrm{P}}}, \qquad \dot{m}_{\mathrm{struv}} = \dot{n}_{\mathrm{struv}}\,M_{\mathrm{struv}} = 7.923\,\Delta \dot{m}_{\mathrm{P}}, \qquad \Delta \dot{m}_{\mathrm{N}} = \dot{n}_{\mathrm{struv}}\,M_{\mathrm{N}} = 0.4522\,\Delta \dot{m}_{\mathrm{P}}.
$$

Note the critical **limiting-reagent stoichiometry**: digester centrate typically contains far higher molar ammonium than orthophosphate (molar $\mathrm{N:P}$ ratios of $5:1$ to $12:1$) and very little soluble magnesium! Therefore magnesium ($\mathrm{MgCl_2}$ or $\mathrm{Mg(OH)_2}$) is dosed deliberately at a slight molar excess (e.g., $\mathrm{Mg:P} = 1.20:1$) so orthophosphate acts as the target recovered reagent—recovering $85\%$ to $92\%$ of soluble phosphorus while removing only a modest $10\%$ to $20\%$ fraction of total ammonium nitrogen!

## Fully worked example

Audit a synthetic mesophilic anaerobic digester plus side-stream struvite crystallizer processing $Q_{\mathrm{dig}} = 50.0\ \mathrm{m^3/d}$ of high-strength organic waste ($\mathrm{COD}_{\mathrm{in}} = 8000\ \mathrm{mg/L} = 8.00\ \mathrm{kg/m^3}$, COD destruction efficiency $80.0\%$, anaerobic biomass yield $Y_{\mathrm{an}} = 0.080\ \mathrm{kg\ VSS/kg\ COD}$, CHP electrical efficiency $\eta_{\mathrm{CHP}} = 0.36$), coupled with a centrate struvite reactor ($Q_{\mathrm{cent}} = 20.0\ \mathrm{m^3/d}$, influent orthophosphate $C_{\mathrm{P,in}} = 180.0\ \mathrm{mg\ P/L}$, influent $\mathrm{NH_4^+-N} = 650\ \mathrm{mg\ N/L}$, target phosphorus recovery $\eta_{\mathrm{P}} = 90.0\%$, $\mathrm{MgCl_2}$ molar dosing ratio $\mathrm{Mg:P} = 1.20:1$).

1. **Removed COD and net methane-bound COD:**
   - Total COD degraded: $\Delta \mathrm{COD}_{\mathrm{rem}} = 50.0 \times 8.00 \times 0.800 = 320.0\ \mathrm{kg\ COD/d}$.
   - Biomass COD fraction: $1.42 \times 0.080 = 0.1136$ ($11.36\%$), leaving $88.64\%$ for methane:
     $$
     \Delta \mathrm{COD}_{\mathrm{CH_4}} = 320.0 \times (1 - 0.1136) = 283.65\ \mathrm{kg\ COD/d}.
     $$

2. **Standard methane gas production and CHP electrical output:**
   - Daily standard methane flow:
     $$
     \dot{V}_{\mathrm{CH_4}} = 283.648 \times \frac{22.414}{64.00} = 99.34\ \mathrm{Nm^3\ CH_4/d}.
     $$
     (At $65\%$ $\mathrm{CH_4}$ biogas composition, total raw biogas flow is $99.34 / 0.65 = 152.8\ \mathrm{Nm^3/d}$.)
   - Continuous thermal power and CHP electrical power ($\mathrm{LHV}_{\mathrm{CH_4}} = 9.9444\ \mathrm{kW\cdot h/Nm^3}$):
     $$
     P_{\mathrm{th}} = \frac{99.34 \times 9.9444}{24.0} = 41.16\ \mathrm{kW}, \qquad P_{\mathrm{elec}} = 0.36 \times 41.16 = 14.82\ \mathrm{kW} \quad (355.6\ \mathrm{kW\cdot h/d}).
     $$
   That $14.8\ \mathrm{kW}$ of continuous electrical power offsets a substantial share of the entire closed-loop water utility's RO and aeration demand!

3. **Struvite recovery mass balance and magnesium dosing:**
   - Influent soluble phosphorus load: $\dot{m}_{\mathrm{P,in}} = 20.0\ \mathrm{m^3/d} \times 0.180\ \mathrm{kg/m^3} = 3.600\ \mathrm{kg\ P/d} = 116.23\ \mathrm{mol\ P/d}$.
   - Influent ammonium molar load: $(20.0 \times 0.650 \times 1000) / 14.007 = 928.1\ \mathrm{mol\ N/d}$ (molar $\mathrm{N:P} = 8.0:1$, confirming abundant excess nitrogen!).
   - Recovered molar struvite rate at $\eta_{\mathrm{P}} = 90.0\%$: $\dot{n}_{\mathrm{struv}} = 0.900 \times 116.23 = 104.60\ \mathrm{mol/d}$.
   - Daily solid struvite crystal yield and co-captured nitrogen:
     $$
     \dot{m}_{\mathrm{struv}} = \frac{104.60 \times 245.41}{1000} = 25.67\ \mathrm{kg/d}, \qquad \Delta \dot{m}_{\mathrm{N}} = \frac{104.60 \times 14.007}{1000} = 1.465\ \mathrm{kg\ N/d}.
     $$
   - Required anhydrous $\mathrm{MgCl_2}$ ($M = 95.21\ \mathrm{g/mol}$) at $1.20:1$ molar feed ratio ($1.20 \times 116.23 = 139.47\ \mathrm{mol/d}$): $13.28\ \mathrm{kg\ MgCl_2/d}$.

## Regimes, assumptions, and non-operational scope boundaries

The steady COD-methane conservation balance assumes negligible sulfate reduction (every mole of dissolved $\mathrm{SO_4^{2-}}$ reduced to toxic, corrosive $\mathrm{H_2S}$ diverts $64\ \mathrm{g\ COD}$ away from methane!) and negligible dissolved $\mathrm{CH_4}$ loss in effluent liquid (which can represent $10\%$ to $25\%$ of total methane in dilute psychrophilic anaerobic reactors and poses potent greenhouse-gas fugitive emissions if not degassed). Biogas handling entails real explosion, asphyxiation, and $\mathrm{H_2S}$ toxicity hazards requiring certified hazardous-area engineering, gas scrubbing, and flare safety systems far outside algebraic stoichiometry. Likewise, agricultural land application or sale of recovered struvite requires heavy-metal, pathogen, and regulatory biosolids clearance. All models in this personal hobby and learning open-source STEM module are AI-assisted original synthetic educational exercises conferring **no potable-water regulatory certification, municipal permit approval, Professional Engineer (PE) stamp, clinical/pharmaceutical WFI release, academic credit, or HR credentialing**.
