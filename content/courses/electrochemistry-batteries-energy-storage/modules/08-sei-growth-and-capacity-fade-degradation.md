# SEI Growth Kinetics, Calendar vs. Cycle Aging & Capacity-Fade Models

## Learning aims

A brand-new stationary battery bank may pass every acceptance screen on day one, yet facility storage economics hinge on surviving ten to fifteen years and thousands of daily charge–discharge cycles before reaching end-of-life (commonly defined as $80\%$ state of health, SOH). Unlike catastrophic short circuits, gradual capacity fade and impedance rise are governed by slow parasitic electrochemistry—principally continuous growth of the solid-electrolyte interphase (SEI) on negative electrodes, coupled with mechanical electrode cracking and cold-charging lithium plating. This lesson derives the parabolic $\sqrt{t}$ diffusion-limited SEI thickening law, formulates Arrhenius calendar-aging acceleration and $\sqrt{N}$ cycle-fade correlations, demonstrates the extreme sensitivity of cycle life to Coulombic efficiency $\eta_C^N$, and distinguishes loss of lithium inventory (LLI), loss of active material (LAM), and knee-point lithium plating.

## Thermodynamics of SEI formation and aging modes

Lithiated graphite operates near $0.05\text{–}0.20\ \mathrm{V}$ vs. $\mathrm{Li/Li^+}$, well below the thermodynamic reduction stability limit of organic carbonate electrolytes ($\sim 0.8\text{–}1.2\ \mathrm{V}$ vs. $\mathrm{Li/Li^+}$). During the initial formation cycle, solvent molecules and $\mathrm{LiPF_6}$ salt reduce irreversibly at the graphite surface, consuming cyclable lithium to precipitate an inorganic/organic composite passivation layer—the **solid-electrolyte interphase (SEI)** (typically $10\text{–}50\ \mathrm{nm}$ thick). An ideal SEI conducts $\mathrm{Li}^+$ ions rapidly while blocking electrons completely so electrolyte reduction halts.

In reality, slight electronic leakage or solvent diffusion through pores in the SEI allows the film to keep thickening slowly throughout the cell's life, permanently locking away active lithium. Battery degradation engineers classify capacity loss into three distinct physical modes:

1. **Loss of Lithium Inventory (LLI):** Cyclable $\mathrm{Li}^+$ ions are consumed irreversibly by SEI growth, electrolyte reduction, or dead metallic lithium plating—reducing the charge shuttle available between electrodes even when host crystals remain intact.
2. **Loss of Active Material (LAM):** Active cathode or anode particles crack, lose electrical contact with the binder/carbon matrix, dissolve transition metals ($\mathrm{Mn}^{2+}, \mathrm{Fe}^{2+}$), or undergo structural phase collapse—shrinking host storage capacity.
3. **Impedance Growth (Resistance Rise):** Thickening SEI layers, electrolyte dry-out, and micro-cracking increase $R_s$ and $R_{\mathrm{ct}}$, forcing early cutoff-voltage trips under load even before thermodynamic capacity vanishes.

## Derivation: parabolic SEI growth, Arrhenius calendar aging, and Coulombic compounding

### 1. Diffusion-limited parabolic SEI thickening ($\sqrt{t}$ law)

Suppose SEI thickening is rate-limited by steady Fickian diffusion of reactive electrolyte solvent molecules (bulk concentration $c_s$, effective diffusivity $D_s$ across the existing SEI layer of thickness $\delta_{\mathrm{SEI}}$) down to the electron-rich graphite surface where they reduce instantaneously ($c(0) \approx 0$). Letting $V_{\mathrm{SEI}}$ ($\mathrm{m^3/mol}$) denote the volume of solid SEI formed per mole of diffusing solvent, the film growth rate is inversely proportional to its current thickness:

$$
\frac{\mathrm{d}\delta_{\mathrm{SEI}}}{\mathrm{d}t} = V_{\mathrm{SEI}} \, J_s = \frac{D_s c_s V_{\mathrm{SEI}}}{\delta_{\mathrm{SEI}}}.
$$

Separating variables and integrating from $\delta_{\mathrm{SEI}}(0) \approx 0$ yields the exact **parabolic (Deal-Grove / square-root-of-time) SEI law**:

$$
\delta_{\mathrm{SEI}}\,\mathrm{d}\delta_{\mathrm{SEI}} = D_s c_s V_{\mathrm{SEI}}\,\mathrm{d}t \implies \delta_{\mathrm{SEI}}(t) = \sqrt{2 D_s c_s V_{\mathrm{SEI}}\,t}.
$$

Because lost cyclable lithium is directly proportional to SEI thickness and electrode surface area $A_{\mathrm{BET}}$, fractional calendar capacity fade inherits the exact same $\sqrt{t}$ scaling:

$$
Q_{\mathrm{loss,cal}}(t, T) = k_{\mathrm{cal}}(T) \sqrt{t}, \qquad \mathrm{SOH}_{\mathrm{cal}}(t, T) = 100\% - Q_{\mathrm{loss,cal}}(t, T).
$$

Notice the profound kinetic consequence: SEI passivation is **self-decelerating**—the first $5\%$ capacity fade occurs rapidly, whereas losing the next $5\%$ ($10\%$ total) requires four times as long ($2^2 = 4\times$)!

### 2. Arrhenius temperature acceleration

Solvent diffusivity $D_s$ and side-reaction kinetics rise exponentially with absolute temperature $T$ according to an Arrhenius law with activation energy $E_a$ (typically $35\text{–}60\ \mathrm{kJ/mol}$ for carbonate SEI aging). Relative to a reference temperature $T_{\mathrm{ref}}$, the **Arrhenius rate-acceleration factor** $\alpha_T$ is

$$
\alpha_T = \frac{k_{\mathrm{cal}}(T)}{k_{\mathrm{cal}}(T_{\mathrm{ref}})} = \exp\!\left[-\frac{E_a}{R}\left(\frac{1}{T} - \frac{1}{T_{\mathrm{ref}}}\right)\right].
$$

Because $Q_{\mathrm{loss}} = k_{\mathrm{cal}}(T)\sqrt{t}$, reaching a fixed end-of-life fade threshold $Q_{\mathrm{EOL}}$ (such as $20\%$ loss at $80\%$ SOH) takes time $t_{\mathrm{EOL}} = (Q_{\mathrm{EOL}} / k_{\mathrm{cal}}(T))^2 \propto \alpha_T^{-2}$! Doubling the rate constant cuts calendar lifetime by a factor of four! High storage SOC also accelerates calendar fade by lowering anode potential closer to $0\ \mathrm{V}$ vs. $\mathrm{Li/Li^+}$, steepening the electrochemical driving force for carbonate reduction.

### 3. Parabolic cycle fade and Coulombic-efficiency retention compounding

During cycling, breathing strains in graphite crack the SEI microscopically each cycle, exposing fresh surface area and producing an analogous empirical cycle-fade law $Q_{\mathrm{loss,cyc}}(N) = k_{\mathrm{cyc}} N^z$ (commonly $z = 0.50$, so $\mathrm{SOH}(N) = 100 - k_{\mathrm{cyc}}\sqrt{N}$). Conversely, if each cycle permanently loses a fixed small fraction $(1 - \eta_C)$ of remaining capacity (constant Coulombic efficiency $\eta_C$), capacity decays geometrically after $N$ cycles:

$$
\frac{Q_N}{Q_0} = \eta_C^N \implies N_{80} = \frac{\ln(0.80)}{\ln(\eta_C)} \approx \frac{0.22314}{1 - \eta_C}.
$$

This simple formula explains why high-precision coulometry ($10\text{-ppm}$ resolution) is one of the most powerful diagnostic tools in battery research: moving $\eta_C$ from $0.9990$ ("three nines") to $0.9998$ looks tiny on paper, yet it shrinks per-cycle lithium loss five-fold and extends $80\%$ SOH cycle life from $223$ cycles to $1116$ cycles!

## Knee-point degradation and cold-charging lithium plating

Healthy diffusion-limited SEI aging decelerates gracefully ($\mathrm{d}^2 Q_{\mathrm{loss}}/\mathrm{d}N^2 < 0$). When a capacity-retention curve abruptly bends downward into accelerating collapse ($\mathrm{d}^2 Q_{\mathrm{loss}}/\mathrm{d}N^2 > 0$), engineers call the inflection a **degradation knee**. The most dangerous cause of sudden knee points in facility battery packs is **metallic lithium plating** on the graphite anode: whenever cold temperatures (sluggish solid diffusivity $D_s$ and high electrolyte impedance) coincide with high charging C-rates or high SOC, local anode surface potential drops below $0.00\ \mathrm{V}$ vs. $\mathrm{Li/Li^+}$. Instead of intercalating into $\mathrm{C}_6$, $\mathrm{Li}^+$ plates onto the surface as mossy or dendritic metallic lithium, which reacts violently with electrolyte, clogs separator pores, accelerates LLI catastrophically, and raises internal short-circuit risk.

## Fully worked example

Analyze capacity retention for a synthetic $100.0\ \mathrm{A\cdot h}$ stationary LFP cell obeying parabolic cycle fade $Q_{\mathrm{loss,cyc}}(N) = k_{\mathrm{cyc}}\sqrt{N}$ with $k_{\mathrm{cyc}} = 0.250\ \%/\sqrt{\mathrm{cycle}}$ at $T_{\mathrm{ref}} = 298.15\ \mathrm{K}$ and calendar Arrhenius activation energy $E_a = 45.0\ \mathrm{kJ/mol}$.

1. **Parabolic cycle fade at $N = 1600$ cycles and $80\%$ SOH cycle life:**
   $$
   Q_{\mathrm{loss}}(1600) = 0.250\sqrt{1600} = 0.250 \times 40.0 = 10.00\% \implies \mathrm{SOH}(1600) = 90.00\% \ (90.0\ \mathrm{A\cdot h}).
   $$
   Solving $0.250\sqrt{N_{80}} = 20.0\%$ for $80\%$ SOH gives
   $$
   N_{80} = \left(\frac{20.0}{0.250}\right)^2 = 80^2 = 6400\ \text{cycles}.
   $$
   Notice that the cell loses its first $10\%$ capacity in $1600$ cycles, yet takes an additional $4800$ cycles to lose the next $10\%$—assuming no knee-point plating intervenes.

2. **Arrhenius calendar acceleration from $298.15\ \mathrm{K}$ ($25\ ^\circ\mathrm{C}$) to $318.15\ \mathrm{K}$ ($45\ ^\circ\mathrm{C}$):**
   $$
   \frac{1}{T_2} - \frac{1}{T_1} = \frac{1}{318.15} - \frac{1}{298.15} = 3.14317 \times 10^{-3} - 3.35402 \times 10^{-3} = -2.1085 \times 10^{-4}\ \mathrm{K}^{-1}.
   $$
   Multiplying by $-E_a / R = -45{,}000 / 8.31446 = -5412.26\ \mathrm{K}$ gives exponent $+1.1412$, so
   $$
   \alpha_T = \exp(1.1412) = 3.130.
   $$
   Raising cabinet temperature by $20\ \mathrm{K}$ triples the parabolic rate coefficient $k_{\mathrm{cal}}$ and slashes calendar lifetime to $80\%$ SOH by $\alpha_T^2 = (3.130)^2 = 9.80\times$! A bank designed for $15.0\ \mathrm{years}$ at $298.15\ \mathrm{K}$ collapses to just $1.53\ \mathrm{years}$ if left baking continuously at $318.15\ \mathrm{K}$.

3. **Coulombic-efficiency compounding comparison:**
   - At $\eta_C = 0.9990$: $N_{80} = \ln(0.80) / \ln(0.9990) = -0.22314 / (-0.0010005) = 223.0\ \text{cycles}$.
   - At $\eta_C = 0.9998$: $N_{80} = \ln(0.80) / \ln(0.9998) = -0.22314 / (-0.00020002) = 1115.6\ \text{cycles}$.

4. **Knee-point diagnostic check (preview of Lab 2 row `C6`):** At $N = 3600$ cycles under benign $298.15\ \mathrm{K}$, $0.5\mathrm{C}$ cycling, parabolic SEI predicts $\mathrm{SOH} = 100 - 0.250(60) = 85.00\%$. If instead the cell is charged at $2\mathrm{C}$ in a cold $268.15\ \mathrm{K}$ room and measured SOH plunges to $74.00\%$ ($11.0$ percentage points below the parabolic curve), the residual immediately flags a non-parabolic lithium-plating knee.

## Regimes and model breakdown

Superimposing simple calendar ($\sqrt{t}$) and cycle ($\sqrt{N}$) power laws works well during benign early-to-mid life ($100\% \to 85\%$ SOH), yet breaks down completely once coupled nonlinear degradation feedbacks ignite. Loss of anode active material ($\mathrm{LAM_{NE}}$) reduces the local N/P ratio over life until the cell crosses $r_{\mathrm{NP}} = 1.0$, triggering late-life lithium plating even at room temperature. Similarly, electrolyte solvent consumption eventually causes dry-out, spiking internal resistance and Joule heating in a self-amplifying thermal-aging loop. Finally, empirical capacity-fade laws never identify *which* physical mode (LLI vs. LAM vs. resistance rise) caused a scalar capacity drop—separating those modes requires differential voltage ($\mathrm{d}V/\mathrm{d}Q$), incremental capacity ($\mathrm{d}Q/\mathrm{d}V$), or three-electrode reference diagnostics explored in Module 17. All fade constants and lifetime curves above are synthetic-original educational models and do not guarantee battery warranty life, thermal-runaway margins, or UL safety certification.
