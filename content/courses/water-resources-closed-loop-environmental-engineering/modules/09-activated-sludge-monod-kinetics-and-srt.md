# Activated-Sludge Monod BOD/COD Removal, Biomass Yield & Solids Retention Time (SRT)

## Learning aims

Physical-chemical coagulation, filtration, and membrane separation remove suspended solids and dissolved salts effectively, yet municipal wastewater and biodegradable organic laboratory wash streams require **biological oxidation** to destroy dissolved organic carbon (measured as Biochemical Oxygen Demand, $\mathrm{BOD_5}$, or Chemical Oxygen Demand, $\mathrm{COD}$) without consuming vast quantities of chemical oxidants. The workhorse aerobic process is the **completely-mixed activated-sludge (CMAS)** bioreactor paired with a secondary clarifier that settles dense flocculent bacterial biomass (Mixed Liquor Volatile Suspended Solids, $\mathrm{MLVSS}$) and recycles concentrated return activated sludge (RAS) back to the aeration tank. That biomass recycle decouples the **Solids Retention Time ($\mathrm{SRT}$, $\theta_c$)**—the mean residence time of living cells in the system—from the much shorter **Hydraulic Retention Time ($\mathrm{HRT}$, $\tau$)** of the water itself! This module derives Monod microbial growth and endogenous decay kinetics, proves why steady effluent soluble substrate $S_e$ depends solely on $\theta_c$, calculates the washout boundary $\theta_{c,\min}$, determines observed biomass yield $Y_{\mathrm{obs}}$, MLVSS concentration $X$, daily sludge wasting $P_X$, and stoichiometric aeration oxygen demand $\dot{M}_{\mathrm{O_2}}$.

## Decoupling hydraulic retention time from solids retention time

Consider an aerobic completely-mixed bioreactor of liquid volume $V$ ($\mathrm{m^3}$) receiving wastewater flow $Q$ ($\mathrm{m^3/d}$) with influent biodegradable soluble substrate concentration $S_0$ ($\mathrm{mg/L} = \mathrm{g/m^3}$) and negligible influent active biomass ($X_0 \approx 0$). Effluent exits the secondary clarifier at substrate $S_e$ and trace escaped solids $X_e \approx 0$, while a deliberate **waste activated sludge (WAS)** stream removes active biomass at steady rate $P_X$ ($\mathrm{kg\ VSS/d}$ or $\mathrm{g/d}$) to hold reactor MLVSS concentration $X$ ($\mathrm{mg/L}$) constant. Two distinct timescales govern reactor operation:

$$
\tau = \frac{V}{Q}\quad (\text{Hydraulic Retention Time, HRT}), \qquad \theta_c = \frac{V\,X}{P_X}\quad (\text{Solids Retention Time, SRT}).
$$

In an unrecycled chemostat, biomass leaves at the same rate as water so $\theta_c = \tau$. By settling and recycling biomass from the secondary clarifier back into the aeration tank, activated-sludge plants maintain $\tau \approx 4\text{ to }8\ \mathrm{h}$ ($0.17\text{ to }0.33\ \mathrm{d}$) while holding $\theta_c \approx 5\text{ to }15\ \mathrm{d}$—a $20\times$ to $60\times$ amplification that concentrates active biomass to $X \approx 2000\text{ to }4000\ \mathrm{mg/L}$ inside a compact tank!

## Derivation: Monod growth kinetics, SRT control of effluent substrate, sludge production, and oxygen demand

### 1. Monod specific growth rate and biomass balance

Heterotrophic bacteria consume soluble biodegradable substrate $S$ to synthesize new cell mass (true synthesis yield $Y$, in $\mathrm{g\ VSS / g\ BOD}$ or $\mathrm{g\ VSS / g\ COD}$) while simultaneously undergoing basal maintenance respiration and cell lysis at first-order endogenous decay rate $k_d$ ($\mathrm{d^{-1}}$). Under **Monod saturation kinetics**, net specific biomass growth rate $\mu_{\mathrm{net}}$ ($\mathrm{d^{-1}}$) is

$$
\mu_{\mathrm{net}} = \frac{1}{X}\left(\frac{dX}{dt}\right)_{\mathrm{rxn}} = \frac{\mu_{\max}\,S}{K_s + S} - k_d,
$$

where $\mu_{\max}$ ($\mathrm{d^{-1}}$) is maximum specific growth rate and $K_s$ ($\mathrm{mg/L}$) is the half-saturation substrate concentration at which gross growth reaches $\mu_{\max}/2$. Performing a steady-state biomass mass balance around the combined aeration-tank-plus-clarifier envelope (influent $X_0 \approx 0$, accumulation $= 0$) equates net biological synthesis to total sludge wasted:

$$
0 = V\,X\left(\frac{\mu_{\max}\,S_e}{K_s + S_e} - k_d\right) - P_X \implies \frac{P_X}{V\,X} = \frac{1}{\theta_c} = \frac{\mu_{\max}\,S_e}{K_s + S_e} - k_d.
$$

Solve directly for steady-state effluent soluble substrate $S_e$:

$$
\frac{1}{\theta_c} + k_d = \frac{\mu_{\max}\,S_e}{K_s + S_e} \implies S_e = \frac{K_s\,(1 + k_d\,\theta_c)}{\theta_c\,(\mu_{\max} - k_d) - 1}.
$$

Pause and appreciate this extraordinary result of biological process engineering! In an ideal CMAS system, steady effluent soluble substrate $S_e$ is **completely independent of influent concentration $S_0$ and hydraulic retention time $\tau$**—it is controlled *exclusively* by the operator's chosen Solids Retention Time $\theta_c$ and microbial kinetics $(\mu_{\max}, K_s, k_d)$! Setting $S_e = S_0$ gives the exact **minimum washout SRT** ($\theta_{c,\min}$) below which cells are wasted faster than they can reproduce and biological treatment collapses completely:

$$
\theta_{c,\min} = \frac{K_s + S_0}{\mu_{\max}\,S_0 - k_d\,(K_s + S_0)} \approx \frac{1}{\mu_{\max} - k_d} \quad (S_0 \gg K_s).
$$

Practical plants apply a safety factor $\mathrm{SF} = \theta_c / \theta_{c,\min}$ of $5$ to $20$ (and even longer $\theta_c \ge 10\text{ to }15\ \mathrm{d}$ when slow-growing autotrophic nitrifiers must convert ammonia $\mathrm{NH_4^+}$ to nitrate $\mathrm{NO_3^-}$).

### 2. Observed biomass yield, MLVSS concentration, and daily sludge production

Perform a steady-state soluble substrate balance around the bioreactor, linking specific substrate utilization rate $r_S = -\frac{\mu_{\max} S_e X}{Y(K_s + S_e)}$ to the biomass balance $\frac{\mu_{\max} S_e}{K_s + S_e} = \frac{1}{\theta_c} + k_d$:

$$
Q\,(S_0 - S_e) = V\,\frac{X}{Y}\left(\frac{1}{\theta_c} + k_d\right) = \frac{V\,X}{\theta_c}\left(\frac{1 + k_d\,\theta_c}{Y}\right).
$$

Dividing both sides by $\frac{1 + k_d\,\theta_c}{Y}$ yields both the **observed net biomass yield** $Y_{\mathrm{obs}}$, the **steady MLVSS concentration** $X$, and the **daily waste activated sludge mass** $P_X$:

$$
Y_{\mathrm{obs}} = \frac{Y}{1 + k_d\,\theta_c}, \qquad X = \frac{\theta_c}{\tau}\,Y_{\mathrm{obs}}\,(S_0 - S_e), \qquad P_X = \frac{V\,X}{\theta_c} = Q\,Y_{\mathrm{obs}}\,(S_0 - S_e).
$$

Observe the fundamental SRT trade-off: operating at longer $\theta_c$ lowers $Y_{\mathrm{obs}}$ (bacteria respire more of their own cell mass endogenously, reducing sludge disposal tonnage $P_X$), yet raises MLVSS inventory $X$ and **increases** aeration oxygen consumption! Engineers also monitor the **Food-to-Microorganism ratio** $\mathrm{F/M} = \frac{Q S_0}{V X} = \frac{S_0}{\tau X}$ ($\mathrm{d^{-1}}$), which stays low ($0.15\text{ to }0.40\ \mathrm{d^{-1}}$) in stable floc-forming conventional systems.

### 3. Stoichiometric aeration oxygen demand

Every kilogram of ultimate carbonaceous $\mathrm{BOD_u}$ (or biodegradable $\mathrm{COD}$) removed from wastewater splits cleanly into two conservation pathways: electrons transferred to dissolved $\mathrm{O_2}$ via aerobic respiration, and electrons retained inside newly synthesized waste biomass $P_X$. Approximating dry bacterial biomass by the classic empirical formula $\mathrm{C_5H_7O_2N}$ ($M = 113.1\ \mathrm{g/mol}$), complete oxidation requires $5\ \mathrm{mol\ O_2}$ ($160.0\ \mathrm{g\ O_2}$) per mole of cells:

$$
\mathrm{C_5H_7O_2N} + 5\,\mathrm{O_2} \longrightarrow 5\,\mathrm{CO_2} + 2\,\mathrm{H_2O} + \mathrm{NH_3} \implies \frac{160.0}{113.1} = 1.42\ \mathrm{g\ COD / g\ VSS}.
$$

Subtracting the COD exported inside waste sludge ($1.42\,P_X$) from total removed substrate COD yields the exact **stoichiometric carbonaceous oxygen demand** $\dot{M}_{\mathrm{O_2}}$ ($\mathrm{kg\ O_2/d}$):

$$
\dot{M}_{\mathrm{O_2}} = Q\,(S_0 - S_e) - 1.42\,P_X = Q\,(S_0 - S_e)\left(1 - 1.42\,Y_{\mathrm{obs}}\right).
$$

Because blower aeration accounts for $45\%$ to $65\%$ of total electricity in conventional aerobic wastewater plants, balancing sludge disposal cost against oxygen transfer energy sits at the center of closed-loop biological utility design.

## Fully worked example

Design and audit a synthetic CMAS biological treatment basin receiving $Q = 1000\ \mathrm{m^3/d}$ of biodegradable organic wastewater ($S_0 = 250.0\ \mathrm{mg/L}$ ultimate biodegradable $\mathrm{COD}$) with Monod kinetics $\mu_{\max} = 3.00\ \mathrm{d^{-1}}$, $K_s = 60.0\ \mathrm{mg/L}$, $k_d = 0.060\ \mathrm{d^{-1}}$, and true yield $Y = 0.500\ \mathrm{g\ VSS / g\ COD}$. The reactor operates at hydraulic retention time $\tau = 0.250\ \mathrm{d}$ ($6.00\ \mathrm{h}$, volume $V = 250.0\ \mathrm{m^3}$) and solids retention time $\theta_c = 8.00\ \mathrm{d}$.

1. **Minimum washout SRT and safety factor:**
   $$
   \theta_{c,\min} = \frac{60.0 + 250.0}{3.00(250.0) - 0.060(310.0)} = \frac{310.0}{750.0 - 18.6} = 0.4238\ \mathrm{d}.
   $$
   Operating at $\theta_c = 8.00\ \mathrm{d}$ gives a robust safety factor $\mathrm{SF} = 8.00 / 0.4238 = 18.9$ against biological washout.

2. **Steady-state effluent soluble substrate $S_e$ and removal efficiency:**
   $$
   S_e = \frac{60.0\,(1 + 0.060 \times 8.00)}{8.00\,(3.00 - 0.060) - 1} = \frac{60.0 \times 1.480}{23.52 - 1} = \frac{88.80}{22.52} = 3.943\ \mathrm{mg/L}.
   $$
   Soluble COD removal reaches $(250.0 - 3.943)/250.0 = 98.42\%$.

3. **Observed yield, MLVSS concentration, and F/M ratio:**
   $$
   Y_{\mathrm{obs}} = \frac{0.500}{1 + 0.060 \times 8.00} = \frac{0.500}{1.480} = 0.3378\ \mathrm{g\ VSS / g\ COD}.
   $$
   $$
   X = \frac{8.00}{0.250}\,(0.3378)\,(250.0 - 3.943) = 32.0 \times 0.33784 \times 246.057 = 2660.1\ \mathrm{mg/L}.
   $$
   Food-to-microorganism ratio: $\mathrm{F/M} = 250.0 / (0.250 \times 2660.1) = 0.3759\ \mathrm{d^{-1}}$, solidly inside the well-settling floc range.

4. **Daily waste sludge mass and stoichiometric oxygen demand:**
   - Removed substrate mass: $Q(S_0 - S_e) = 1000\ \mathrm{m^3/d} \times 0.24606\ \mathrm{kg/m^3} = 246.06\ \mathrm{kg\ COD/d}$.
   - Waste biomass: $P_X = 0.33784 \times 246.06 = 83.13\ \mathrm{kg\ VSS/d}$ (check: $V X / \theta_c = 250 \times 2.6601 / 8.00 = 83.13\ \mathrm{kg/d}$!).
   - Stoichiometric carbonaceous oxygen demand:
     $$
     \dot{M}_{\mathrm{O_2}} = 246.06 - 1.42\,(83.13) = 246.06 - 118.04 = 128.02\ \mathrm{kg\ O_2/d}.
     $$
   Notice the closed electron balance: $48.0\%$ of removed organic electrons exit inside waste sludge (recoverable as biogas via Module 10 anaerobic digestion!), while $52.0\%$ are oxidized by aeration blowers.

## Regimes, assumptions, and non-operational scope boundaries

The steady single-substrate CMAS Monod model ignores four operational realities: (i) **secondary clarifier solids-flux limits**, where raising $X$ above $4000\text{ to }5000\ \mathrm{mg/L}$ without membrane bioreactors (MBRs) triggers filamentous bulking or hindered settling blanket washout; (ii) **nitrification oxygen demand**, which adds $4.57\ \mathrm{g\ O_2}$ per $\mathrm{g\ NH_4^+-N}$ oxidized to nitrate whenever $\theta_c$ supports *Nitrosomonas* and *Nitrobacter*; (iii) **diurnal load surges and inhibitory laboratory solvents** (heavy metals, antimicrobials, acetone spikes) that violate steady Monod kinetics; and (iv) **oxygen transfer efficiency ($\mathrm{SOTE}/\alpha$-factor)** governing actual blower kW per $\mathrm{kg\ O_2}$ dissolved. All parameters and bioreactor calculations in this personal hobby and learning open-source STEM module are AI-assisted original synthetic educational models conferring **no potable-water regulatory certification, municipal permit approval, Professional Engineer (PE) stamp, clinical/pharmaceutical WFI release, academic credit, or HR credentialing**.
