# Exponential Growth Kinetics, Generation Times, and Viable Enumeration

**Course:** Microbiology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab pathogen-culturing claims.

## 1. Batch Growth Phases and Exponential Rate Equations

When a microbial inoculum enters fresh nutrient-replete batch medium, population trajectories pass through four canonical phases: **lag** (macromolecular adaptation, ribosome biogenesis, and catabolic enzyme synthesis without net cell division), **exponential** (balanced growth in which biomass, cell number, DNA, RNA, and protein all double at the same constant specific rate), **stationary** (net growth arrest as the limiting nutrient depletes or inhibitory metabolic byproducts accumulate), and **death** (exponential or biphasic viability decline as lysis and maintenance starvation overtake residual replication).

During balanced exponential growth, biomass concentration $X(t)$ ($\text{g/L}$) and viable cell number $N(t)$ ($\text{cells/mL}$) obey first-order autocatalytic kinetics with constant specific growth rate $\mu$ ($\text{h}^{-1}$):

$$\frac{dX}{dt} = \mu\,X, \qquad X(t) = X_0\,e^{\mu(t - t_0)}, \qquad \mu = \frac{\ln(X_2 / X_1)}{t_2 - t_1}.$$

Setting $X(t_0 + t_d) = 2 X_0$ links $\mu$ directly to the doubling (generation) time $t_d$:

$$t_d = \frac{\ln 2}{\mu} \approx \frac{0.69315}{\mu}.$$

Over any balanced exponential window $\Delta t = t_2 - t_1$, the number of doublings (generations) $n$ satisfies:

$$n = \frac{\Delta t}{t_d} = \log_2\!\left(\frac{X_2}{X_1}\right) = \frac{\ln(X_2 / X_1)}{\ln 2}.$$

## 2. First-Principles Derivation: Logistic Carrying Capacity, Lag Bias, and Poisson Plate Enumeration

### 2.1 Deriving the Verhulst Logistic Batch Curve and Inflection Peak

Real batch cultures cannot grow exponentially forever because a finite pool of limiting substrate $S_0$ bounds maximum attainable biomass at carrying capacity $K \approx X_0 + Y_{X/S} S_0$. Replacing constant $\mu$ with a linear resource-depletion feedback $\mu(X) = \mu_{\max}(1 - X/K)$ gives the Verhulst logistic ODE:

$$\frac{dX}{dt} = \mu_{\max}\,X\!\left(1 - \frac{X}{K}\right).$$

Separate variables and apply partial fractions:

$$\left(\frac{1}{X} + \frac{1}{K - X}\right)dX = \mu_{\max}\,dt.$$

Integrating from $(0, X_0)$ to $(t, X)$ yields:

$$\ln\!\left(\frac{X}{K - X}\right) - \ln\!\left(\frac{X_0}{K - X_0}\right) = \mu_{\max}\,t \quad \Longrightarrow \quad \frac{K - X}{X} = \left(\frac{K - X_0}{X_0}\right)e^{-\mu_{\max} t}.$$

Solving explicitly for $X(t)$ produces the exact closed-form logistic growth curve, and inverting for time $t$ yields the elapsed duration to reach any target biomass $X \in (X_0, K)$:

$$X(t) = \frac{K}{1 + \left(\frac{K - X_0}{X_0}\right)e^{-\mu_{\max} t}}, \qquad t(X) = \frac{1}{\mu_{\max}}\ln\!\left(\frac{X\,(K - X_0)}{X_0\,(K - X)}\right).$$

Differentiating the volumetric rate $R(X) = dX/dt = \mu_{\max} X (1 - X/K)$ with respect to $X$ gives $\frac{dR}{dX} = \mu_{\max}(1 - 2X/K) = 0$ at $X_{\text{inf}} = K/2$, where peak volumetric biomass formation reaches $(dX/dt)_{\max} = \mu_{\max} K / 4$. Notice the critical distinction: the *volumetric* growth rate peaks at $X = K/2$, whereas the *specific* growth rate $\frac{1}{X}\frac{dX}{dt} = \mu_{\max}(1 - X/K)$ is already cut in half at $X = K/2$! Fitting a straight line to $\ln X(t)$ across the inflection region therefore severely underestimates true $\mu_{\max}$.

### 2.2 Lag-Phase Bias in Two-Point Growth Estimates

Suppose an inoculum remains dormant for a lag duration $t_{\text{lag}}$ before entering balanced exponential growth, so $X(t) = X_0$ for $0 \le t \le t_{\text{lag}}$ and $X(t) = X_0 e^{\mu(t - t_{\text{lag}})}$ for $t > t_{\text{lag}}$. If an analyst naively computes an apparent two-point rate from $t = 0$ to $t = t_2 > t_{\text{lag}}$ without inspecting a semilogarithmic plot:

$$\mu_{\text{app}} = \frac{\ln(X(t_2)/X_0)}{t_2} = \mu\!\left(1 - \frac{t_{\text{lag}}}{t_2}\right) < \mu.$$

Even a $1.0\text{ h}$ lag inside a $4.0\text{ h}$ endpoint assay depresses $\mu_{\text{app}}$ by $25\%$. Valid exponential parameter extraction therefore requires regressing $\ln X(t)$ strictly across time points verified to lie on a linear semilog segment after lag completion and well before $X/K$ exceeds $\sim 0.1$.

### 2.3 Poisson Counting Error and Spatial Colony-Overlap Bounds

Viable colony-forming unit ($\text{CFU/mL}$) enumeration counts only cells capable of sustained division into macroscopic colonies on solid agar. After serial tenfold dilutions to cumulative dilution factor $d$ (for instance $d = 10^{-6}$), plating volume $V_{\text{plated}}$ ($\text{mL}$) yielding $C$ isolated colonies estimates original titer:

$$\text{CFU/mL} = \frac{C}{d \cdot V_{\text{plated}}}.$$

Why do standard quantitative guidelines restrict countable plates to $C \in [30, 300]$? Both bounds arise directly from spatial Poisson statistics:

1. **Lower bound (sampling shot noise):** When well-mixed viable cells are pipetted independently onto agar, colony count $C$ follows a Poisson distribution with mean $\lambda$ and variance $\sigma_C^2 = \lambda$. The relative standard error ($\text{RSE}$) of a single plate count is therefore:
   $$\text{RSE} = \frac{\sqrt{C}}{C} = \frac{1}{\sqrt{C}}.$$
   At $C = 30$, $\text{RSE} = 1/\sqrt{30} = 18.3\%$; dropping to $C = 5$ inflates pure Poisson noise to $44.7\%$, drowning out modest biological differences.
2. **Upper bound (spatial crowding and coincidence merging):** On an agar plate of area $A_p$ (e.g., $A_p \approx 57\text{ cm}^2$ for an $8.5\text{ cm}$ inner-diameter Petri dish), if two viable cells land within a merger exclusion area $a_c$ (for example $a_c \approx 3\text{ mm}^2 = 0.03\text{ cm}^2$ for $1\text{ mm}$ radius colonies), they fuse into a single indistinguishable colony. Under random Poisson placement of $N_{\text{true}}$ cells, the probability that a given cell has no neighbor inside area $a_c$ is $\exp(-N_{\text{true}} a_c / A_p)$, so expected resolved colonies drop as:
   $$E[C_{\text{obs}}] \approx N_{\text{true}}\,\exp\!\left(-\frac{N_{\text{true}}\,a_c}{A_p}\right).$$
   At $N_{\text{true}} = 300$, $N_{\text{true}} a_c / A_p \approx 0.158$, already producing $\sim 15\%$ undercounting before nutrient depletion across crowded lawns suppresses colony emergence even further.

## 3. Optical Density Proxy Limits and Diauxic Shifts

Optical density at $600\text{ nm}$ ($\text{OD}_{600}$) provides rapid non-destructive turbidity monitoring via forward light scattering rather than true pigment absorption. Within the single-scattering Beer-Lambert regime ($\text{OD}_{600} \lesssim 0.4\text{–}0.6$), measured $\text{OD}_{600}$ scales linearly with dry biomass concentration $X$. Above $\text{OD}_{600} \approx 0.8\text{–}1.0$, photons scatter multiple times and partially re-enter the narrow detector cone, curving the response downward and causing raw readings to systematically underestimate true biomass unless samples are diluted back into the linear window prior to measurement. Furthermore, $\text{OD}_{600}$ counts dead intact cell ghosts identically to viable cells and depends on cell volume, aspect ratio, refractive index, and spectrophotometer path-length geometry.

In mixed-substrate media (for example glucose plus lactose), bacteria preferentially metabolize the carbon source supporting faster growth while repressing transcription of secondary-sugar operons (**catabolite repression**). Once glucose exhausts, balanced growth halts in an intermediate diauxic lag phase while secondary transporters and cleavage enzymes accumulate, after which exponential growth resumes at a lower specific rate $\mu_2 < \mu_1$. Fitting one exponential curve across a diauxic trace yields a meaningless average rate that corresponds to neither physiological state.

## 4. Quantitative Scaling and Regime Comparison

The table compares five microbial enumeration and biomass tracking modalities across operating regimes, viability resolution, and dominant error mechanisms:

| Measurement Modality | Linear Dynamic Range | Live / Dead Resolution | Primary Noise or Bias Mechanism | Typical Precision Scaling |
| --- | --- | --- | --- | --- |
| Viable plate count ($\text{CFU/mL}$) | $30\text{–}300$ colonies/plate (wide via dilution) | Live, culturable cells only | Poisson shot noise ($C < 30$), colony merging ($C > 300$), clumping | $\text{RSE} \ge 1/\sqrt{C}$ plus dilution error |
| Spectrophotometric $\text{OD}_{600}$ | $\approx 0.05\text{–}0.60$ raw $\text{OD}$ | None (all intact particles scatter) | Multiple scattering ($> 0.8$), cell-size shift across growth rate | High repeatability ($\sim 1\text{–}3\%$), calibration-dependent |
| Direct microscopic chamber count | $10^6\text{–}10^9\text{ cells/mL}$ | None without differential staining | Small sampled volume, motility blur, debris misclassification | Poisson $1/\sqrt{N_{\text{counted}}}$ |
| Dry cell weight ($\text{DCW}$, $\text{g/L}$) | $\ge 0.2\text{ g/L}$ (mass-balance floor) | Total insoluble biomass (live + dead) | Salt/medium carryover, filter wash loss, EPS retention | Gravimetric balance floor |
| Conceptual fluorescence flow count | $10^3\text{–}10^7\text{ events/mL}$ | Membrane-integrity dye dependent | Coincidence doublets at high flow, incomplete dye uptake | High event count ($1/\sqrt{N} < 1\%$) |

## 5. Worked Example: Exponential Rate, Logistic Timing, and Serial-Dilution Enumeration

Suppose a synthetic batch culture grows exponentially from $X_1 = 0.120\text{ g/L}$ at $t_1 = 1.00\text{ h}$ to $X_2 = 0.960\text{ g/L}$ at $t_2 = 4.00\text{ h}$:

1. **Specific growth rate and doubling time:**
   $$\mu = \frac{\ln(0.960 / 0.120)}{4.00 - 1.00} = \frac{\ln 8}{3.00} = 0.69315\text{ h}^{-1}, \qquad t_d = \frac{\ln 2}{0.69315} = 1.000\text{ h}.$$
2. **Generations elapsed:** $n = 3.00 / 1.000 = 3.00$ doublings ($2^3 = 8$-fold increase).
3. **Viable enumeration and Poisson precision:** A sample taken at $t_2$ is diluted to $d = 10^{-6}$ and $V_{\text{plated}} = 0.100\text{ mL}$ yields $C = 185$ colonies (comfortably inside $30\text{–}300$):
   $$\text{CFU/mL} = \frac{185}{10^{-6} \times 0.100} = 1.85 \times 10^9\text{ CFU/mL}, \qquad \text{RSE}_{\text{Poisson}} = \frac{1}{\sqrt{185}} = 7.35\%.$$
4. **Logistic transition check:** If the same intrinsic rate $\mu_{\max} = 0.69315\text{ h}^{-1}$ faces a carrying capacity $K = 4.00\text{ g/L}$ starting from $X_0 = 0.120\text{ g/L}$ at $t = 0$, reaching $X = 2.00\text{ g/L}$ ($K/2$, peak volumetric rate $(dX/dt)_{\max} = 0.69315\text{ g/(L}\cdot\text{h)}$) requires $t = \frac{1}{0.69315}\ln\!\left(\frac{2.00 \times 3.88}{0.120 \times 2.00}\right) = \frac{\ln(32.333)}{0.69315} = 5.015\text{ h}$.

## 6. Model Breakdown and Experimental Confounders

Both batch kinetic equations and viable enumeration formulas break down under five recurring biological and experimental confounders:

- **Schaechter–Maaløe–Kjeldgaard cell-size scaling:** Fast-growing bacteria contain larger cell volumes and higher ribosome/DNA content per cell than slow-growing cells of the identical strain. Consequently, the conversion factor between $\text{OD}_{600}$, dry biomass ($\text{g/L}$), and viable $\text{CFU/mL}$ shifts continuously as a batch culture transitions from exponential to stationary phase.
- **Multicellular chaining and flocculation:** Diplococci, filamentous chains, and aggregated flocs produce one colony per multicellular cluster rather than one colony per cell, making $\text{CFU/mL}$ a lower bound on true viable cell number that depends sensitively on vortexing shear.
- **Viable-but-non-culturable (VBNC) subpopulations:** Stressed cells may maintain intact membranes and respiratory potential yet fail to divide on rich solid agar due to oxidative shock on plates, producing large divergence between total microscopic/$\text{OD}$ biomass and $\text{CFU/mL}$.
- **Compound serial-dilution error propagation:** Six sequential $1:10$ pipetting steps with a $2\%$ random volume error per step accumulate a compounded relative variance of $\sqrt{6 \times 0.02^2} \approx 4.9\%$ (and systematic calibration bias multiplies as $1.02^6 - 1 = 12.6\%$), often rivaling or exceeding Poisson plate shot noise.
- **Stochastic diauxic bet-hedging:** Single-cell studies show that during nutrient shifts, clonal populations frequently split into non-growing persister-like subpopulations and rapidly adapting responders, smoothing macroscopic transition curves in ways single-state deterministic lag models cannot capture.

## 7. Scope Boundaries

All growth curves, carrying capacities, optical-density ranges, and colony counts above are synthetic instructional constructs. Physical agar plating recipes, clinical specimen colony thresholds, pathogen enumeration workflows, and diagnostic microbiology reporting are strictly excluded from this course.
