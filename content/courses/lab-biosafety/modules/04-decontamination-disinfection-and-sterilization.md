# Decontamination, disinfection and sterilization

Everything that touches infectious material, from benchtops and pipettes to cultures and waste, has to be made safe before it leaves the laboratory or is reused. The words for doing this are often used loosely, but they mean different things and promise different results. This lesson follows Appendix B of BMBL, 6th edition (CDC and NIH, 2020), a US federal work adapted here with attribution. It covers the definitions, what makes disinfection succeed or fail, how to choose and dilute a chemical disinfectant, and how steam sterilization is verified.

## Learning objectives

By the end of this lesson, you should be able to:

1. Define cleaning, disinfection, sterilization and decontamination, and state what each does and does not guarantee.
2. Rank classes of microorganisms by their resistance to chemical disinfectants, and list the factors that determine whether disinfection works.
3. Choose a disinfectant by activity level and prepare a sodium hypochlorite solution of a target concentration from household bleach.
4. Use D-values to relate exposure time to log reduction and sterility assurance, and describe how autoclave cycles are monitored and validated.

## Four words, four promises

- **Cleaning** physically removes gross contamination (blood, tissue, medium) so that later processing can work. It may have no antimicrobial effect, but it is often a prerequisite: organic matter protects microorganisms and uses up disinfectant.
- **Disinfection** eliminates nearly all recognized pathogens, but not necessarily all microbial forms. It may leave bacterial spores, and it has no sterility margin.
- **Sterilization** makes an item free of all living microorganisms, including spores and viruses. Because a single survivor can never be ruled out, sterilization is defined operationally: a process after which the probability of any microorganism surviving on an item is less than one in a million, a **sterility assurance level (SAL)** of 10⁻⁶.
- **Decontamination** makes an item, area or material safe to handle, reasonably free of risk of disease transmission. In a laboratory, waste and used materials are often decontaminated by a sterilization process such as steam autoclaving.

## What makes disinfection work

BMBL lists five factors that determine the result:

1. the nature and number of contaminating organisms, especially bacterial spores;
2. the amount of organic matter (soil, blood, medium);
3. the type and condition of the surfaces or items;
4. temperature;
5. contact (exposure) time.

Organisms differ widely in resistance. BMBL ranks them, from most to least resistant to disinfectant chemicals:

1. prions;
2. bacterial spores;
3. mycobacteria;
4. non-enveloped or small viruses;
5. fungi;
6. vegetative bacteria;
7. enveloped or medium-size viruses, which include HBV, HCV and HIV.

There are exceptions. Bacteria in biofilms, for example, can approach the resistance of spores. A disinfectant that kills the agent you work with, at the concentration and contact time on its label, is the one to use. For routine work BMBL recommends a broad-spectrum product with a tuberculocidal (mycobactericidal) claim. In the United States, surface disinfectants are EPA-registered products and must be used according to their labels.

## Choosing a liquid disinfectant

BMBL tabulates the activity levels of generic chemical disinfectants, including:

| Chemical | Concentration | Activity level |
| --- | --- | --- |
| Hypochlorites (bleach) | 500–6000 mg/L free available chlorine | intermediate to high-level disinfection |
| Alcohols (ethyl, isopropyl) | 70% | intermediate-level disinfection |
| Hydrogen peroxide | 3–6% | intermediate to high-level disinfection |
| Phenolics | 0.5–3% | low to intermediate |
| Iodophors | 30–50 mg/L free iodine | low to intermediate |
| Quaternary ammonium compounds | variable | low-level disinfection |

Seventy percent ethanol evaporates quickly and does not reliably kill spores. It is useful for wiping cabinet surfaces and items entering a cabinet, but the surface has to stay wet for the contact time. Bleach is broad-spectrum, cheap and corrosive, so stainless steel needs a sterile-water wipe afterwards, as the [cabinet lesson](03-biological-safety-cabinets.md) notes.

**Diluting bleach.** For dilute aqueous solutions, a percentage of sodium hypochlorite converts to parts per million by multiplying by 10,000: household bleach labelled 6.0% holds about 60,000 ppm. Using C₁V₁ = C₂V₂ from the [laboratory-measurement package](../../lab-measurement/modules/02-dilutions-and-dilution-series.md), 1.00 L of 5,000 ppm needs 1.00 × 5,000/60,000 = 0.0833 L, or 83.3 mL of bleach made up to 1 L. A tenfold dilution of 6.0% bleach gives 6,000 ppm, the top of BMBL's range. Diluted bleach loses available chlorine over time, so laboratories set how often it must be remade.

## Steam sterilization and its verification

Moist heat under pressure is the workhorse for media, glassware and waste. BMBL gives an example: a steam cycle for **pre-cleaned** items can be 20 minutes at 121 °C. Waste with a high bioburden and no pre-cleaning needs longer cycles, verified and validated for the typical load, because organisms can be shielded from steam and the centre of a dense load heats slowly.

**D-values.** Heat kills microorganisms roughly exponentially. The D-value is the time at a stated temperature to reduce a population tenfold, so after time t,

  N = N₀ × 10^(−t/D).

Biological indicators (BIs) carry a known population of resistant spores, commonly *Geobacillus stearothermophilus* for steam. In a synthetic example with N₀ = 10⁶ spores and D₁₂₁ = 2.0 min, reducing the BI to one expected survivor takes 6 × 2.0 = 12 min. Reaching a SAL of 10⁻⁶, twelve log reductions in all, takes 24 min at temperature. That exposure begins only when the slowest-heating point of the load reaches 121 °C.

**Monitoring and validation.** BMBL describes two levels.

- **Routine verification.** Record each cycle's time, pressure and temperature, and place BIs within loads.
- **Validation.** For a typical waste load, use thermocouples and BIs placed throughout the load to show that steam penetrates and the required exposure is reached everywhere.

Chemical indicator tape shows that an item was exposed to heat, not that the load was sterilized.

Validating a waste cycle is practised in the [autoclave validation simulation](#/bench/autoclave-waste-load-validation), where the heating lag and the indicator lot change from run to run.

Practical points for waste in autoclave bags: close bags loosely so steam can enter, and carry them in a leak-proof tray or pan. Decide by testing whether water must be added. Never overload the chamber.

## First-principles derivation

Chemical disinfection and moist-heat sterilization both obey first-order inactivation kinetics modified by solution chemistry (hypochlorous acid speciation) and temperature-dependent lethality (Bigelow $D$- and $z$-values). The parameter values below are synthetic teaching illustrations, not validated institutional cycle settings.

### 1. Chick–Watson chemical disinfection kinetics

In the idealized **Chick–Watson model**, the rate of microbial inactivation is proportional to surviving population $N(t)$ and a power $n$ of active disinfectant concentration $C$:

$$
\frac{dN}{dt} = -k\,C^n\,N \implies \ln\!\left(\frac{N(t)}{N_0}\right) = -k\,C^n\,t
$$

Converting to base-10 log reductions gives

$$
\log_{10}\!\left(\frac{N_0}{N(t)}\right) = \frac{k\,C^n\,t}{\ln 10}
$$

When the dilution coefficient $n \approx 1$, killing depends directly on the concentration–time product $C \cdot t$: halving active concentration doubles the required wet contact time, and evaporating ethanol ($t \to 0$) or organic soil that chemically consumes $C(t)$ over time collapses the effective $\int C(t)\,dt$ exposure before target log reduction is reached.

### 2. Hypochlorous acid ($\text{HOCl}$ / $\text{OCl}^-$) pH speciation

Sodium hypochlorite ($\text{NaOCl}$) dissociates in water into a weak-acid equilibrium between neutral **hypochlorous acid** ($\text{HOCl}$) and the **hypochlorite anion** ($\text{OCl}^-$), with $\text{p}K_a \approx 7.53$ at $25\,^\circ\text{C}$:

$$
\text{HOCl} \rightleftharpoons \text{H}^+ + \text{OCl}^-, \qquad K_a = \frac{[\text{H}^+][\text{OCl}^-]}{[\text{HOCl}]} = 10^{-7.53}
$$

By mass balance on total free available chlorine $C_{\text{FAC}} = [\text{HOCl}] + [\text{OCl}^-]$, the fraction present as neutral $\text{HOCl}$ is

$$
f_{\text{HOCl}} = \frac{[\text{HOCl}]}{[\text{HOCl}] + [\text{OCl}^-]} = \frac{1}{1 + 10^{\text{pH} - \text{p}K_a}}
$$

Because neutral $\text{HOCl}$ penetrates negatively charged microbial membranes far more readily than anionic $\text{OCl}^-$, $f_{\text{HOCl}}$ governs microbicidal speed. Commercial bleach is stabilized at $\text{pH} \approx 11.5$ ($f_{\text{HOCl}} \approx 0.01\%$) so it stores slowly without degrading; diluting it in water shifts pH down toward $7.5\text{--}8.5$, raising active $\text{HOCl}$ by hundreds- to thousands-fold (e.g., $50.0\%$ at $\text{pH} = 7.53$ versus $9.7\%$ at $\text{pH} = 8.50$). Crucially, lowering pH below $\sim 4$ drives the separate equilibrium $\text{HOCl} + \text{H}^+ + \text{Cl}^- \rightleftharpoons \text{Cl}_2(\text{g}) + \text{H}_2\text{O}$, releasing toxic chlorine gas—the exact chemical reason bleach is **never** mixed with acids or acidic cleaners.

### 3. Bigelow thermal death kinetics ($D$-value, $z$-value, and $F_0$ with lag)

In moist-heat sterilization at constant temperature $T$, first-order spore inactivation is parameterized by the decimal reduction time $D(T)$:

$$
N(t) = N_0\,10^{-t / D(T)}
$$

Because thermal denaturation accelerates exponentially with temperature, the **Bigelow $z$-value** is defined as the temperature change (typically $z \approx 10\,^\circ\text{C}$ for *Geobacillus stearothermophilus* spores) that shifts $D(T)$ by a factor of $10$:

$$
D(T) = D_{\text{ref}}\,10^{(T_{\text{ref}} - T)/z}
$$

When load temperature $T(t)$ rises slowly during a cycle, cumulative lethality is expressed as equivalent minutes at reference temperature $T_{\text{ref}} = 121.1\,^\circ\text{C}$ ($F_0$):

$$
F_0 = \int_0^{t_{\text{cycle}}} 10^{(T(t) - T_{\text{ref}})/z}\,dt
$$

For a conservative design ignoring sub-plateau heating credit while accounting for core heat-up lag $t_{\text{lag}}$, reaching a target sterility assurance level $\text{SAL}$ from initial spore load $N_0$ requires chamber dwell time

$$
t_{\text{chamber}} \ge t_{\text{lag}} + D(T_{\text{core}})\,\log_{10}\!\left(\frac{N_0}{\text{SAL}}\right)
$$

Even a modest $4\,^\circ\text{C}$ cold spot ($117\,^\circ\text{C}$ instead of $121\,^\circ\text{C}$ with $z = 10\,^\circ\text{C}$) multiplies $D$ by $10^{0.4} = 2.51\times$, extending a $24\text{ min}$ twelve-log kill to $60.3\text{ min}$—proving mathematically why air-pocket removal and core thermocouple validation are essential for waste autoclaving.

## Quantitative scaling and regime comparison

The table below compares hypochlorite pH speciation ($\text{p}K_a = 7.53$) and Bigelow thermal kill times ($D_{121} = 2.0\text{ min}$, $z = 10\,^\circ\text{C}$, $12$-log target from $N_0 = 10^6$ to $\text{SAL} = 10^{-6}$):

| Regime (synthetic model) | Key state ($\text{pH}$ or $T$) | Active fraction $f_{\text{HOCl}}$ or $D(T)$ | $12$-log hold time or reactivity | Bench operational implication |
| --- | --- | --- | --- | --- |
| Undiluted commercial bleach | $\text{pH} = 11.5$ | $f_{\text{HOCl}} = 0.01\%$ | Stable stock; slow at high pH | Dilute fresh before use; never mix with acid |
| Mildly alkaline working bleach | $\text{pH} = 8.5$ | $f_{\text{HOCl}} = 9.7\%$ | Active disinfectant; lower corrosion | Common tap-water dilution regime |
| Near-neutral working bleach | $\text{pH} = 7.53$ | $f_{\text{HOCl}} = 50.0\%$ | Fast kill; degrades rapidly | Remake frequently per SOP |
| Severe autoclave air-pocket cold spot | $T = 115\,^\circ\text{C}$ | $D = 7.96\text{ min}$ | $95.5\text{ min}$ | Standard $30\text{--}45\text{ min}$ cycle fails validation |
| Nominal steam plateau | $T = 121\,^\circ\text{C}$ | $D = 2.00\text{ min}$ | $24.0\text{ min}$ (+ core lag) | Validated baseline for waste cycles |
| Elevated steam cycle | $T = 134\,^\circ\text{C}$ | $D = 0.10\text{ min}$ | $1.20\text{ min}$ (+ core lag) | Rapid sterilization for heat-tolerant hard goods |

## Model breakdown and operational confounders

- **Organic soil demand and biofilm shielding.** Blood, serum, and dense broth react immediately with $\text{HOCl}$ via oxidation and chloramine formation, slashing free available chlorine $C(t)$ before organisms are killed; absorbing spills and pre-cleaning gross soil are prerequisites for Chick–Watson kinetics to hold.
- **Trapped air and non-condensable gases in autoclaves.** At a given chamber gauge pressure, an air–steam mixture has a lower water-vapor partial pressure—and therefore a lower condensation temperature—than pure saturated steam, while air blankets also block latent-heat transfer into dense bags. Tightly sealed autoclave bags trap air and create persistent cold spots invisible to the chamber drain sensor.
- **Tailing and biphasic survival curves.** Real microbial populations often deviate from pure log-linear death at low survivor counts due to clumping, surface crevices, or spore heterogeneity, which is why biological indicator validation supersedes calculation alone.
- **Educational scope boundary.** All $D$-values, $z$-values, and $f_{\text{HOCl}}$ figures are teaching models; real disinfectant dilutions, EPA-registered contact times, and autoclave waste cycles must follow institutional SOPs and validated biological-indicator protocols.

## Common mistakes

- Spraying 70% ethanol and wiping it off at once, before any contact time.
- Disinfecting a surface still covered in spilled medium, without first absorbing and cleaning it.
- Using an old bleach dilution, or diluting by eye.
- Assuming a cycle on the autoclave display sterilized the centre of a dense waste bag.
- Reading autoclave tape as proof of sterility.
- Using a low-level quaternary ammonium product against spores or non-enveloped viruses.

## Worked example

**Problem.** A laboratory decontaminates spills of a BSL-2 culture with 5,000 ppm hypochlorite and validates its waste cycle. (a) How do you make 500 mL of 5,000 ppm from bleach labelled 8.25%? (b) A thermocouple at the centre of a typical waste load reaches 121 °C 18 min after the chamber does. With BIs of 10⁶ spores and D₁₂₁ = 2.0 min, what minimum chamber time at 121 °C gives a SAL of 10⁻⁶ at the centre?

**Step (a).** 8.25% is about 82,500 ppm. V₁ = 500 × 5,000/82,500 = 30.3 mL of bleach, made up to 500 mL.

**Step (b).** The centre needs 12 × 2.0 = 24 min at temperature, and gets there 18 min after the chamber, so the chamber needs at least 18 + 24 = 42 min at 121 °C. The cycle is then confirmed with BIs placed at the centre of real loads.

## Limits of this lesson

The D-value, lag time and bleach concentrations in examples are synthetic or typical values for illustration. Real disinfectant choice follows the product label, the agent and your institution's SOPs. Space decontamination with formaldehyde, hydrogen peroxide vapour or chlorine dioxide, the inactivation of prions, and the validated inactivation procedures of BMBL Appendix K are only mentioned.
