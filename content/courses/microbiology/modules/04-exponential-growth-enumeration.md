# Exponential Growth Kinetics, Generation Times, and Viable Enumeration

**Course:** Microbiology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab pathogen-culturing claims.

## 1. Batch Growth Phases and Exponential Rate Equations

When a microbial inoculum enters fresh nutrient-replete medium, batch population trajectories pass through four canonical phases: lag (macromolecular adaptation and enzyme synthesis without net division), exponential (balanced growth where every cellular constituent doubles at identical rate), stationary (growth arrest as a limiting substrate depletes or inhibitory byproducts accumulate), and death (exponential or biphasic viability decline).

During balanced exponential growth, biomass $X(t)$ and viable cell concentration $N(t)$ obey first-order autocatalytic kinetics with constant specific growth rate $\mu$ ($\text{h}^{-1}$):

$$\frac{dX}{dt} = \mu\,X, \qquad X(t) = X_0\,e^{\mu(t - t_0)}, \qquad \mu = \frac{\ln(X_2 / X_1)}{t_2 - t_1}.$$

Setting $X(t_0 + t_d) = 2 X_0$ relates $\mu$ directly to the doubling (generation) time $t_d$:

$$t_d = \frac{\ln 2}{\mu} \approx \frac{0.69315}{\mu}.$$

Over an exponential interval $\Delta t = t_2 - t_1$, the number of doublings (generations) $n$ satisfies:

$$n = \frac{\Delta t}{t_d} = \log_2\!\left(\frac{X_2}{X_1}\right) = \frac{\ln(X_2 / X_1)}{\ln 2}.$$

## 2. Viable Plate Enumeration vs. Optical Density Proxy Limits

Viable colony-forming unit ($\text{CFU/mL}$) enumeration counts only cells capable of sustained division on solid agar. After serial tenfold dilutions to a cumulative dilution factor $d$ (e.g., $d = 10^{-6}$), plating a volume $V_{\text{plated}}$ ($\text{mL}$) yielding $C$ isolated colonies (ideally within the $30\text{–}300$ countable statistical window, where Poisson counting relative standard error is $1/\sqrt{C} \le 18\%$) estimates original culture titer:

$$\text{CFU/mL} = \frac{C}{d \cdot V_{\text{plated}}}.$$

Optical density at $600\text{ nm}$ ($\text{OD}_{600}$) provides rapid non-destructive turbidity tracking via light scattering, proportional to biomass concentration only within the single-scattering Beer-Lambert regime ($\text{OD}_{600} \lesssim 0.4\text{–}0.6$). Above $\text{OD}_{600} \approx 0.8\text{–}1.0$, multiple scattering causes measured absorbance to underestimate true biomass. Furthermore, $\text{OD}_{600}$ cannot distinguish live dividing cells from dead intact ghosts and depends strongly on cell size, shape, and intracellular inclusions.

## 3. Balanced vs. Unbalanced Shifts and Diauxic Growth

In mixed-substrate media (for example glucose plus lactose), microbes preferentially consume the substrate supporting faster growth while repressing catabolic operons for the secondary sugar (catabolite repression). Once glucose exhausts, growth pauses in a second lag phase (diauxie) while cells transcribe secondary transport and cleavage enzymes before resuming exponential growth at a lower $\mu$. Treating a diauxic curve as a single exponential phase produces spurious averaged $\mu$ estimates.

## 4. Worked Example: Growth Rate, Generations, and Serial-Dilution CFU Count

Suppose a synthetic batch culture exhibits exponential growth from $X_1 = 0.120\text{ g/L}$ at $t_1 = 1.00\text{ h}$ to $X_2 = 0.960\text{ g/L}$ at $t_2 = 4.00\text{ h}$:

1. **Specific growth rate and doubling time:**
   $$\mu = \frac{\ln(0.960 / 0.120)}{4.00 - 1.00} = \frac{\ln 8}{3.00} = 0.69315\text{ h}^{-1}, \qquad t_d = \frac{\ln 2}{0.69315} = 1.000\text{ h}.$$
2. **Generations elapsed:** $n = 3.00 / 1.000 = 3.00$ doublings ($2^3 = 8$-fold increase).
3. **Viable enumeration:** A sample taken at $t_2$ is diluted to $d = 10^{-6}$ and $V_{\text{plated}} = 0.100\text{ mL}$ produces $C = 185$ colonies:
   $$\text{CFU/mL} = \frac{185}{10^{-6} \times 0.100} = 1.85 \times 10^9\text{ CFU/mL}.$$

## 5. Model Assumptions and Scope Boundaries

Exponential growth equations assume balanced, substrate-unlimited physiology without cell clumping or lysis, and $\text{CFU/mL}$ assumes one colony arises per single viable cell rather than multicellular chains. All data and protocols are synthetic instructional models; physical plating, clinical specimen triage, and diagnostic threshold reporting are excluded.
