# Manufacturing Process Taxonomy, Economic Batch Scaling & Ashby Process Selection

## Learning aims

Selecting how to fabricate an engineering component is never an afterthought to solid modeling; the manufacturing route dictates achievable dimensional tolerances, residual stresses, surface roughness, material microstructure, lead time, and total unit cost across several orders of magnitude. A precision optical mount that costs fifty currency units when machined from 6061-T6 aluminum plate in a batch of ten units would waste thousands of currency units if forced into hard steel die-casting tooling, yet that exact same machining route becomes economically prohibitive at ten thousand units per year. This lesson builds the quantitative foundations of manufacturing process selection: a physics-based taxonomy separating subtractive, additive, formative, and joining operations; economic batch cost scaling and break-even crossover equations; billet buy-to-fly material utilization; and Ashby material merit indices that couple structural stiffness, strength, and thermal stability directly to manufacturable alloy and polymer families.

## Manufacturing process taxonomy and capability envelopes

Every discrete mechanical fabrication operation modifies material geometry through one of four primary physical mechanisms:

1. **Subtractive processes** (CNC milling, turning, drilling, surface grinding, wire electrical discharge machining) start from bulk bar, plate, or forged stock and remove material mechanically or thermally. Subtractive machining achieves tight bilateral tolerances ($\pm 0.010\text{ to }\pm 0.050\ \mathrm{mm}$ on standard 3-axis CNC mills; $\pm 0.002\text{ to }\pm 0.005\ \mathrm{mm}$ on precision grinders) and smooth surface finishes ($R_a = 0.4\text{ to }1.6\ \mu\mathrm{m}$) with negligible upfront hard tooling, making them ideal for prototypes and low-to-medium research batches. Their penalties are high chip scrap on deep-pocketed parts and geometric restrictions imposed by tool access, cutter corner radii, and overhang stiffness.
2. **Additive processes** (fused deposition modeling, stereolithography, selective laser sintering, laser powder-bed fusion) build geometry layer by layer directly from digital toolpaths. Dedicated tooling cost approaches zero regardless of internal lattice or conformal-channel complexity, so unit cost stays nearly flat with batch size. However, layer staircase artifacts, anisotropic interlayer bonding, thermal residual warping, and wider dimensional tolerances ($\pm 0.10\text{ to }\pm 0.30\ \mathrm{mm}$ for polymer FDM) typically require post-machining on precision bearing or datum surfaces.
3. **Formative processes** (sand casting, investment casting, high-pressure die casting, plastic injection molding, sheet-metal stamping and bending, forging) shape molten, powdered, or ductile stock inside a cavity or die. Because cycle times drop to seconds once tooling exists, variable cost per part becomes very small, while capital tooling cost scales sharply with geometric complexity and cavity alloy hardness. Formative routes also impose draft angles, uniform wall thicknesses, fillet radii, and thermal shrinkage allowances.
4. **Joining and finishing processes** (fastening, welding, brazing, adhesive bonding, anodizing, lapping, shot peening) assemble subcomponents into kinematic or structural loops and tailor surface hardness, corrosion resistance, or wear life.

Before writing a single CAM toolpath or CAD tolerance callout, an engineer screens candidate routes across four hard feasibility gates: material compatibility (for instance, 7075-T6 aluminum machines cleanly yet suffers hot-cracking in fusion welding and cannot be die-cast), minimum section thickness, required dimensional tolerance and surface finish $R_a$, and production volume $N$.

## Economic batch scaling and material utilization

In open-hardware research laboratories and industrial production alike, total manufacturing cost per part separates into three physically distinct terms: direct material cost $C_m$, amortized non-recurring tooling and setup cost $C_t / N$, and time-dependent machine/labor processing cost $\dot{C}_h / \dot{n}$ (where $\dot{C}_h$ is the hourly machine-plus-operator rate and $\dot{n}$ is the production throughput in parts per hour):

$$
C_{\mathrm{unit}}(N) = C_m + \frac{C_t}{N} + \frac{\dot{C}_h}{\dot{n}} = c_v + \frac{C_t}{N}.
$$

Here $c_v = C_m + \dot{C}_h / \dot{n}$ consolidates all per-part variable costs—raw billet stock, consumables, machine cycle time, deburring, and routine inspection—while $C_t$ captures one-time setup investments such as CAM programming, custom soft jaws, drill jigs, casting patterns, or hardened steel injection molds. Notice the asymptotic behavior: as batch size $N \to 1$, fixed setup dominates ($C_{\mathrm{unit}} \approx C_t + c_v$), whereas as $N \to \infty$, fixed tooling amortizes away and unit cost approaches the variable floor $c_v$.

Material utilization adds a subtle cost and sustainability multiplier in subtractive fabrication. Define the **buy-to-fly ratio** $B_{\mathrm{fly}}$ as the ratio of starting billet or blank mass $m_{\mathrm{billet}}$ to finished component mass $m_{\mathrm{part}}$, and the **scrap fraction** $f_{\mathrm{scrap}}$ as the fraction of raw stock converted to chips or runners:

$$
B_{\mathrm{fly}} = \frac{m_{\mathrm{billet}}}{m_{\mathrm{part}}}, \qquad f_{\mathrm{scrap}} = 1 - \frac{1}{B_{\mathrm{fly}}} = \frac{m_{\mathrm{billet}} - m_{\mathrm{part}}}{m_{\mathrm{billet}}}.
$$

Deeply pocketed aerospace frames and open-hardware optical breadboards milled from solid plate routinely reach $B_{\mathrm{fly}} = 4\text{ to }10$, meaning $75\%\text{ to }90\%$ of the purchased alloy becomes swarf. Even when aluminum chips are recycled, cutting time scales linearly with the removed volume $V_{\mathrm{removed}} = (B_{\mathrm{fly}} - 1) V_{\mathrm{part}}$, directly inflating $\dot{C}_h / \dot{n}$ unless near-net-shape extrusions, waterjet-cut blanks, or bolted multi-piece assemblies reduce stock removal.

## Derivation: break-even batch crossover and Ashby material merit indices

### 1. Break-even batch crossover between two competing routes

Suppose Route 1 (for example, 3-axis CNC milling with modular vise jaws) carries low fixed setup cost $C_{t,1}$ and high per-part variable cost $c_{v,1}$, whereas Route 2 (for example, high-pressure die casting or injection molding) requires heavy fixed tooling $C_{t,2} > C_{t,1}$ to achieve a much lower variable cost $c_{v,2} < c_{v,1}$. Equating the unit cost functions of both routes locates the exact economic crossover batch size $N^*$:

$$
c_{v,1} + \frac{C_{t,1}}{N^*} = c_{v,2} + \frac{C_{t,2}}{N^*} \implies (c_{v,1} - c_{v,2}) = \frac{C_{t,2} - C_{t,1}}{N^*}.
$$

Solving for $N^*$ yields

$$
N^* = \frac{C_{t,2} - C_{t,1}}{c_{v,1} - c_{v,2}}.
$$

Whenever the planned lifetime quantity satisfies $N < N^*$, Route 1 yields lower total cost; for $N > N^*$, Route 2 wins—provided secondary machining on cast or molded datum faces is explicitly included inside $c_{v,2}$ and tooling maintenance is accounted for when $N$ exceeds mold life.

### 2. Ashby merit indices for stiffness-limited and thermally stable machine structures

Now derive how material properties govern mass and thermal precision independently of geometry. Consider a light, stiff square-section structural beam of fixed span $L$ carrying central load $F$ with maximum allowable bending deflection $\delta_{\mathrm{max}}$. The beam mass is $m = \rho A L$, while Euler-Bernoulli bending stiffness requires

$$
\delta = \frac{F L^3}{48 E I} \le \delta_{\mathrm{max}}, \qquad I = \frac{A^2}{12} \quad (\text{square section } A = b^2).
$$

Eliminating the free cross-sectional area $A = \left(\frac{F L^3}{4 E \delta_{\mathrm{max}}}\right)^{1/2}$ from the mass equation separates functional requirements, geometric span, and material properties cleanly:

$$
m = \left(\frac{F}{4 \delta_{\mathrm{max}}}\right)^{1/2} L^{5/2} \left(\frac{\rho}{E^{1/2}}\right).
$$

Minimizing structural mass at fixed bending stiffness therefore maximizes the **Ashby stiffness-limited beam index**:

$$
M_1 = \frac{E^{1/2}}{\rho}.
$$

By contrast, for a precision optical breadboard or CNC gantry subjected to steady localized heat input $\dot{q}$ (such as a warm stepper motor or spindle bearing), Fourier's law sets the steady temperature difference across distance $L$ as $\Delta T \propto \dot{q} L / k$, while linear thermal expansion causes distortion $\Delta \ell = \alpha L \Delta T \propto (\alpha / k) \dot{q} L^2$. Minimizing thermally induced geometric distortion therefore maximizes the **Ashby thermal-distortion resistance index**:

$$
M_{\mathrm{th}} = \frac{k}{\alpha},
$$

where $k$ is thermal conductivity ($\mathrm{W/(m\cdot K)}$) and $\alpha$ is the linear coefficient of thermal expansion ($\mathrm{K}^{-1}$). Materials with high $M_{\mathrm{th}}$—such as copper, aluminum 6061-T6, silicon carbide, and ultra-low-CTE Invar 36—suppress thermal gradients or expansion far more effectively than austenitic stainless steel (low $k$, high $\alpha$), which exhibits severe localized thermal bowing during both machining and precision operation.

## Fully worked example

An open-hardware research laboratory plans to fabricate a ribbed aluminum optical baseplate (finished mass $m_{\mathrm{part}} = 162\ \mathrm{g}$, billet dimensions $120\ \mathrm{mm} \times 80\ \mathrm{mm} \times 25\ \mathrm{mm}$ in 6061-T6 aluminum with density $\rho = 2700\ \mathrm{kg/m^3}$) and compares two synthetic routes using unitless currency units ($\mathrm{CU}$):

- **Route 1 (3-axis CNC milling from plate):** Fixed CAM and soft-jaw setup $C_{t,1} = 300.0\ \mathrm{CU}$, variable stock plus machining cost $c_{v,1} = 45.0\ \mathrm{CU/part}$.
- **Route 2 (Aluminum die casting plus finish CNC datum skimming):** Hard steel die plus fixture tooling $C_{t,2} = 18{,}300.0\ \mathrm{CU}$, variable cast-plus-finish cost $c_{v,2} = 9.0\ \mathrm{CU/part}$.

1. **Billet buy-to-fly ratio and scrap fraction:** The starting plate volume is $V_{\mathrm{billet}} = 12.0 \times 8.0 \times 2.5 = 240.0\ \mathrm{cm^3}$, giving billet mass $m_{\mathrm{billet}} = 2.70 \times 240.0 = 648.0\ \mathrm{g}$. Hence
   $$
   B_{\mathrm{fly}} = \frac{648.0}{162.0} = 4.00, \qquad f_{\mathrm{scrap}} = 1 - \frac{1}{4.00} = 0.750 \quad (75.0\%\ \text{converted to chips}).
   $$

2. **Economic crossover batch size and unit cost comparison:**
   $$
   N^* = \frac{18{,}300.0 - 300.0}{45.0 - 9.0} = \frac{18{,}000.0}{36.0} = 500\ \text{parts}.
   $$
   For a laboratory run of $N = 20$ stages, Route 1 costs $C_{\mathrm{unit},1}(20) = 45.0 + 300.0/20 = 60.0\ \mathrm{CU/part}$, whereas Route 2 would cost $C_{\mathrm{unit},2}(20) = 9.0 + 18{,}300.0/20 = 924.0\ \mathrm{CU/part}$—more than fifteen times more expensive. At $N = 1000$ parts, however, Route 2 drops to $27.3\ \mathrm{CU/part}$ versus $45.3\ \mathrm{CU/part}$ for Route 1.

3. **Ashby stiffness and thermal-stability material screening:** Compare 6061-T6 aluminum ($E = 69.0\ \mathrm{GPa}$, $\rho = 2.70\ \mathrm{g/cm^3}$, $k = 167\ \mathrm{W/(m\cdot K)}$, $\alpha = 23.6 \times 10^{-6}\ \mathrm{K}^{-1}$), 1018 carbon steel ($E = 205\ \mathrm{GPa}$, $\rho = 7.87\ \mathrm{g/cm^3}$, $k = 51.9\ \mathrm{W/(m\cdot K)}$, $\alpha = 11.5 \times 10^{-6}\ \mathrm{K}^{-1}$), and 304 stainless steel ($E = 193\ \mathrm{GPa}$, $\rho = 8.00\ \mathrm{g/cm^3}$, $k = 16.2\ \mathrm{W/(m\cdot K)}$, $\alpha = 17.3 \times 10^{-6}\ \mathrm{K}^{-1}$):
   - Bending stiffness index $M_1 = \sqrt{E[\mathrm{MPa}]} / \rho[\mathrm{g/cm^3}]$: 6061-T6 achieves $\sqrt{69{,}000}/2.70 = 97.3$, outperforming 1018 steel ($57.5$) and 304 stainless ($54.9$) by roughly $1.7\times$ for equal mass.
   - Thermal-distortion resistance $M_{\mathrm{th}} = k / \alpha$: 6061-T6 reaches $167 / (23.6 \times 10^{-6}) = 7.08\ \mathrm{MW/m}$ and 1018 steel reaches $4.51\ \mathrm{MW/m}$, whereas 304 stainless falls to $0.936\ \mathrm{MW/m}$—more than seven times more prone to localized thermal bowing than 6061-T6.

## Regimes and model breakdown

Linear batch cost equations assume constant scrap yield, single-shift machine availability, and zero tooling refurbishment cost. In real production, die-casting molds experience thermal fatigue cracking after roughly $50{,}000\text{ to }100{,}000$ aluminum shots, introducing step jumps in $C_t(N)$, while CNC cycle time depends nonlinearly on pocket depth, thin-wall chatter suppression, and multi-axis re-fixturing setups. Similarly, Ashby indices rank single-objective ideals; real precision assemblies must simultaneously weigh damping capacity (gray cast iron and epoxy granite dampen chatter far better than aluminum), galvanic corrosion, vacuum outgassing, and machinability. All cost and material comparisons in this course use synthetic teaching parameters and provide no commercial procurement quotes, production release approval, or structural sign-off.
