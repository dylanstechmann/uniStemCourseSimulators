# Chemical hygiene, hazard communication and transport of infectious substances

Biological laboratories are also chemical laboratories: fixatives, solvents, acids, stains and disinfectants all carry their own hazards. Samples also travel between laboratories, and that is regulated too. This lesson covers three US federal sources, adapted with attribution: the OSHA Laboratory Standard (29 CFR 1910.1450), the OSHA Hazard Communication Standard (29 CFR 1910.1200) and Appendix C of BMBL, 6th edition, on transporting infectious substances.

## Learning objectives

By the end of this lesson, you should be able to:

1. State what a Chemical Hygiene Plan must contain under the OSHA Laboratory Standard, who is responsible for it, and how often it is reviewed.
2. Read a hazard-communication label, naming its six elements and the meaning of the two signal words.
3. Find information quickly on a 16-section safety data sheet.
4. Distinguish Category A and Category B infectious substances, and describe triple packaging and the training required before anyone ships one.

## The Chemical Hygiene Plan

Where hazardous chemicals are used in a laboratory, the OSHA Laboratory Standard requires the employer to develop and carry out a written **Chemical Hygiene Plan** (CHP) that protects employees from the health hazards of the chemicals they use. Among its required elements are:

- standard operating procedures for work with hazardous chemicals;
- criteria for using control measures such as fume hoods and PPE;
- a requirement that **fume hoods and other protective equipment function properly**, with specific measures to ensure it;
- provisions for employee information and training;
- the circumstances requiring prior approval before a procedure;
- provisions for medical consultation and examination;
- designation of the people responsible, including a **Chemical Hygiene Officer**;
- additional protection for particularly hazardous substances, such as select carcinogens, reproductive toxins and highly toxic chemicals.

The employer reviews the CHP's effectiveness **at least annually** and updates it as needed. Employees must have information and training at their **initial assignment** to a work area with hazardous chemicals and before assignments involving new exposures, and they must be told where reference material such as safety data sheets is kept. Labels on incoming containers must not be removed or defaced. Exposures to OSHA-regulated substances must not exceed their permissible exposure limits, and exposure is monitored where there is reason to believe it routinely exceeds the action level.

## Reading a label

Under the Hazard Communication Standard, a shipped container of a hazardous chemical carries six label elements:

1. product identifier;
2. **signal word**: "Danger" for the more severe hazards, "Warning" for the less severe;
3. hazard statement(s), describing the nature of the hazard;
4. pictogram(s);
5. precautionary statement(s), describing how to prevent or respond to exposure;
6. name, US address and telephone number of the manufacturer, importer or other responsible party.

The signal word, hazard statements and pictograms must appear together on the label. When you decant a chemical into a secondary container, your laboratory's labelling procedure applies. An unlabelled bottle of clear liquid is an incident waiting to happen.

## Using a safety data sheet

Employers must have a safety data sheet (SDS) for each hazardous chemical used. The standard fixes 16 sections in a set order, which makes an SDS fast to search once you know the layout:

| Section | Heading | Look here for |
| --- | --- | --- |
| 1 | Identification | product, supplier, emergency phone |
| 2 | Hazard(s) identification | classification, signal word, pictograms |
| 3 | Composition/information on ingredients | what is in a mixture |
| 4 | First-aid measures | what to do after exposure |
| 5 | Fire-fighting measures | suitable extinguishers |
| 6 | Accidental release measures | spill response |
| 7 | Handling and storage | incompatibilities, storage conditions |
| 8 | Exposure controls/personal protection | exposure limits, ventilation, gloves and eye protection |
| 9 | Physical and chemical properties | flash point, vapour pressure |
| 10 | Stability and reactivity | reactions to avoid |
| 11 | Toxicological information | health effects |
| 12–15 | Ecological, disposal, transport, regulatory | (OSHA does not enforce 12–15) |
| 16 | Other information | date of preparation or last revision |

Before using a chemical for the first time, read sections 2, 4, 7 and 8 at least, and check section 16 to see how current the sheet is.

## Shipping infectious substances

BMBL Appendix C explains that infectious substances are regulated as hazardous materials in transport, by the US Department of Transportation and, for air, under ICAO and the IATA Dangerous Goods Regulations. Shippers and carriers must be **trained** before they prepare a shipment.

- **Category A** (UN 2814, affecting humans; UN 2900, affecting animals only): substances transported in a form capable of causing permanent disability or life-threatening or fatal disease in otherwise healthy humans or animals if exposure occurs.
- **Category B** (UN 3373, "Biological substance, Category B"): infectious substances that do not meet the Category A criteria.

Both use **triple packaging**: a leak-proof (Category A: watertight) primary receptacle, leak-proof secondary packaging, and rigid outer packaging. For liquids, the secondary packaging holds enough absorbent material for the entire contents of all primary receptacles, and for Category A a list of contents is placed on or near the secondary packaging. Category A packages must pass drop and water-spray tests, withstand a pressure differential of at least 95 kPa and temperatures from −40 °C to +55 °C, and carry a Division 6.2 label with shipping papers and emergency response information. For air transport, Category B primary or secondary packaging must also withstand a 95 kPa pressure differential.

Classifying a material, choosing packaging and marking a package are tasks for trained, certified shippers working under their institution's procedures. This lesson explains what the categories and packaging layers are for. It does not make anyone qualified to ship.

## First-principles derivation

Two fundamental conservation balances underpin chemical hygiene at the wet bench: mass balance of volatile chemical vapors in ventilated rooms, and first-law calorimetry of exothermic acid or base dilution. Both models below are synthetic educational illustrations and never substitute for industrial-hygiene monitoring, safety data sheets, or institutional chemical hygiene plans.

### 1. Steady-state well-mixed vapor box model versus PEL and STEL

Consider an open vessel of volatile solvent or fixative releasing vapor at constant mass generation rate $G$ (in $\text{mg/min}$) into a room of volume $V$ supplied with clean ventilation air at volumetric exhaust rate $Q_{\text{vent}}$ (in $\text{m}^3/\text{min}$). Accounting for imperfect room mixing via a dimensionless **mixing factor** $K_{\text{mix}} \in (0.1, 1]$ (lower when airflow short-circuits past the breathing zone), vapor mass balance in the room is

$$
V\frac{dC}{dt} = G - Q_{\text{vent}}\,K_{\text{mix}}\,C
$$

At steady state ($dC/dt = 0$), the room vapor mass concentration settles at

$$
C_{\text{ss}} = \frac{G}{Q_{\text{vent}}\,K_{\text{mix}}}
$$

Because occupational exposure limits (such as OSHA Permissible Exposure Limits, PELs, and Short-Term Exposure Limits, STELs) are frequently expressed in volumetric parts per million ($\text{ppm}$), converting $C_{\text{ss}}$ (in $\text{mg/m}^3$) at $25\,^\circ\text{C}$ and $1\text{ atm}$ (ideal-gas molar volume $V_m = 24.45\text{ L/mol}$) for a chemical of molar mass $M$ (in $\text{g/mol}$) yields

$$
C_{\text{ppm}} = C_{\text{ss}}\cdot\frac{24.45}{M}
$$

Notice two critical hygiene lessons in this equation. First, poor room mixing ($K_{\text{mix}} = 0.25\text{--}0.50$) doubles to quadruples the breathing-zone concentration above the naive well-mixed value $G / Q_{\text{vent}}$. Second, because general room ventilation dilutes vapors *after* they enter the workspace, even modest open-bench evaporation ($G \sim 100\text{--}500\text{ mg/min}$) can exceed single-digit-ppm PEL or STEL thresholds—whereas capturing the source inside a certified **chemical fume hood** removes vapor locally before it mixes into room air.

### 2. Acid and base dilution heat-release temperature rise

Diluting concentrated strong acids (such as sulfuric acid) or dissolving strong bases (such as $\text{NaOH}$ pellets) releases substantial enthalpy of hydration/dilution $|\Delta H_{\text{dil}}|$ (in $\text{J/mol}$). Applying the first law of thermodynamics to an approximately adiabatic rapid mixing of $n$ moles of reagent into a local solution mass $m$ with specific heat capacity $c_p$ gives the temperature rise:

$$
q = |\Delta H_{\text{dil}}|\,n = m\,c_p\,\Delta T \implies \Delta T = \frac{|\Delta H_{\text{dil}}|\,n}{m\,c_p}
$$

Compare the two mixing orders for $n = 0.50\text{ mol}$ of concentrated $\text{H}_2\text{SO}_4$ (synthetic illustrative $|\Delta H_{\text{dil}}| \approx 75\text{ kJ/mol}$):

- **Acid added slowly to water.** Adding acid into $500\text{ g}$ of stirred water ($m \approx 550\text{ g}$, $c_p \approx 4.18\text{ J/(g}\cdot\text{K)}$) spreads $37.5\text{ kJ}$ across the entire water reservoir, giving a manageable bulk rise $\Delta T = 37500 / (550 \times 4.18) \approx 16.3\,^\circ\text{C}$.
- **Water poured onto concentrated acid.** Because less-dense water floats atop dense sulfuric acid ($1.84\text{ g/mL}$), heat release concentrates in a tiny interfacial layer ($m_{\text{local}} \sim 100\text{ g}$ with lower acid-rich $c_p \approx 2.5\text{ J/(g}\cdot\text{K)}$), driving a local spike $\Delta T \approx 37500 / (100 \times 2.5) = 150\,^\circ\text{C}$—far past the boiling point of water, causing violent flash boiling and corrosive spatter.

## Quantitative scaling and regime comparison

The table below compares steady-state room vapor levels ($M = 80.0\text{ g/mol}$, $G = 180\text{ mg/min}$, synthetic solvent) and exothermic dilution heating across laboratory regimes:

| Scenario (synthetic teaching model) | Flow / mass parameter | Mixing $K_{\text{mix}}$ or heat capacity $m c_p$ | Predicted $C_{\text{ppm}}$ or $\Delta T$ | Chemical-hygiene interpretation |
| --- | --- | --- | --- | --- |
| Ideal room dilution ($Q_{\text{vent}} = 12\text{ m}^3/\text{min}$) | $Q_{\text{vent}} = 12.0\text{ m}^3/\text{min}$ | $K_{\text{mix}} = 1.00$ | $4.58\text{ ppm}$ | Underestimates real breathing-zone concentration |
| Realistic lab mixing ($Q_{\text{vent}} = 12\text{ m}^3/\text{min}$) | $Q_{\text{vent}} = 12.0\text{ m}^3/\text{min}$ | $K_{\text{mix}} = 0.50$ | $9.17\text{ ppm}$ | Doubles concentration; poor-mixing pockets even higher |
| Poorly ventilated bench ($Q_{\text{vent}} = 4\text{ m}^3/\text{min}$) | $Q_{\text{vent}} = 4.0\text{ m}^3/\text{min}$ | $K_{\text{mix}} = 0.30$ | $45.8\text{ ppm}$ | High risk of exceeding PEL/STEL; local capture required |
| Acid slowly into bulk water ($0.50\text{ mol}$) | $m = 550\text{ g}$ | $m c_p = 2.30\text{ kJ/K}$ | $\Delta T \approx +16.3\,^\circ\text{C}$ | Controlled heating; cool before volumetric mark |
| Water poured onto dense acid (interfacial layer) | $m_{\text{local}} = 100\text{ g}$ | $m c_p = 0.25\text{ kJ/K}$ | $\Delta T \approx +150\,^\circ\text{C}$ | Exceeds boiling point; violent spatter hazard |

## Model breakdown and operational confounders

- **Near-field breathing-zone plumes.** Even when whole-room steady-state $C_{\text{ss}}$ appears well below an $8\text{ h}$ PEL, leaning directly over an open bottle places the worker's nose inside an undiluted near-field plume $10\text{--}100\times$ higher than $C_{\text{ss}}$, violating short-term and ceiling limits within seconds.
- **Temperature-dependent vapor pressure.** Evaporation rate $G$ scales roughly exponentially with liquid temperature (Clausius–Clapeyron); warming a fixative or solvent on a hotplate or inside an incubator can multiply $G$ severalfold over room-temperature estimates.
- **Chemical incompatibilities and secondary reactions.** Calorimetry of simple dilution does not capture reactive hazards—such as mixing oxidizers with organics, bleach with acids (chlorine gas), or sodium azide with heavy-metal plumbing (shock-sensitive metal azides); SDS Section 7 and Section 10 must always be checked before mixing reagents.
- **Educational scope boundary.** These simplified mass and energy balances explain the physics behind fume-hood capture and safe dilution order; real exposure monitoring, PEL/STEL compliance, chemical-hygiene plans, and dangerous-goods shipping remain governed by OSHA regulations, institutional safety officers, and certified shippers.

## Common mistakes

- Treating the CHP as a binder on a shelf rather than the procedures you follow.
- Using a fume hood without checking its flow indicator or certification sticker.
- Decanting a reagent into an unlabelled bottle.
- Reading only the pictogram and skipping the hazard and precautionary statements.
- Packing a frozen sample for courier pick-up without being trained and certified to ship.

## Worked example

**Problem.** You are about to make a 4% formaldehyde fixative from paraformaldehyde for the first time, and a collaborator asks you to send them some fixed tissue and some live virus-transduced cells. What do you check, and what do you hand off?

**Step 1: the chemical.** Read the SDS: section 2 for the hazards (formaldehyde is classified as a carcinogen), section 8 for ventilation and gloves, section 7 for storage, section 4 for first aid. Work in a chemical fume hood whose flow indicator reads normal. Follow the CHP's provisions for particularly hazardous substances, which may require prior approval.

**Step 2: the label.** Label the fixative bottle with its contents and hazards following your laboratory's procedure.

**Step 3: the shipment.** Live transduced human cells may be infectious substances and need classification by a trained shipper; adequately fixed tissue may be classified differently. Hand both to your institution's trained shipping personnel instead of packing them yourself.

## Limits of this lesson

The regulatory requirements are paraphrased for teaching; the regulation text, your employer's CHP and hazard-communication program, and certified shipping personnel govern real work. GHS hazard classification criteria, the pictogram set, exemptions in the transport regulations and requirements outside the United States are not covered.
