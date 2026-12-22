# Comparative fabrication routes, joining and DFM/DFA process-plan logic

**Status:** Original reading in partial Materials Engineering for Fabrication 0.4.0; unreviewed and formative-only. Every route, part, cost, and yield quantity is fictional and synthetic. This is strictly non-operational design-review instruction: no feeds/speeds, CNC toolpaths, weld parameters, cure schedules, mold settings, machine setups, standard-specific compliance checklists, or production release are included.

## Learning objectives

1. Compare machining, casting, forming, molding, additive, powder-sintering, welding, and adhesive joining routes using physical constraints, defect signatures, and inspection accessibility.
2. Derive multi-stage serial yield cascades, cumulative scrap-adjusted unit costs, input-mass inflation, and tooling break-even crossovers without prescribing machine parameters.
3. Construct non-operational DFM/DFA process-plan evidence chains naming datum preservation, joining qualification, and nonconformance holds.

## 1. Compare process mechanisms before vendor labels

Each fabrication family imposes distinct geometric freedoms, microstructural histories, secondary-operation dependencies, and inspection burdens. **Subtractive machining** removes stock from wrought billets or near-net blanks, offering repeatable datum control and smooth accessible surfaces, yet high buy-to-fly scrap ratios, tool-reach limits, thin-wall chatter, burrs, and machining residual stress govern feasibility. **Casting** pours molten metal into sand, ceramic, or permanent molds, enabling complex internal passages and integrated ribs, while directional solidification shrinkage, gas or shrinkage porosity, draft angles, parting lines, and finish machining of datum faces drive downstream cost and inspection.

**Sheet and bulk forming** plastically reshapes ductile stock at high throughput and favorable grain flow, but elastic springback, corner thinning, work-hardening anisotropy, and die tooling expense dominate tolerances and volume economics. **Polymer and composite molding** shapes thermoplastic or thermoset matrices under pressure and temperature, introducing gate-to-vent flow lengths, weld lines, fiber-orientation tensors, cure shrinkage, and demolding warpage. **Additive fabrication** builds layers selectively, enabling part consolidation and internal channels unattainable by straight-line cutters, while anisotropic build-axis properties, trapped unfused powder or support stubs, staircase surface roughness, inaccessible internal surfaces, and lot-qualification overhead constrain production use. **Powder-sintering routes** compact and thermally sinter powder preforms, creating compaction density gradients, sintering shrinkage, and closed or open residual porosity requiring density and mechanical evidence.

**Joining is architectural, not an afterthought.** Fusion welding creates monolithic metallic continuity while introducing local melting, solidification shrinkage, distortion, residual stress, and heat-affected zones (HAZ) requiring access for both joining and nondestructive evaluation (NDE). Adhesive bonding joins dissimilar materials and distributes shear over wider footprints while demanding rigorous surface preparation, bondline thickness control, cure verification, environmental aging evidence, and peel-stress relief. Mechanical fastening enables disassembly and controlled preload at the penalty of added part count, hole stress concentrations, and sealing interfaces.

## 2. First-principles derivations: route yield, scrap-cost cascade, and crossover economics

### A. Serial multi-stage yield cascade and upstream material input

Consider a sequential fabrication route of $k$ operations (for example: rough casting, heat treatment, finish machining) with stage first-pass yields $Y_1, Y_2, \dots, Y_k \in (0, 1]$. Under a declared model in which stage defect events act independently on the same unit population without hidden rework loops, the probability that an incoming unit survives every stage is the multiplicative **rolled throughput yield**:

$$Y_{\text{tot}} = \prod_{j=1}^{k} Y_j.$$

Never average stage yields: three $0.90$ stages yield $0.90^3 = 0.729$ ($72.9\%$), not $90\%$. To deliver a target finished mass $m_{\text{out}}$ through a powder or stock route with overall mass utilization yield $Y_m$, conservation of surviving output requires starting input mass:

$$m_{\text{in}} = \frac{m_{\text{out}}}{Y_m}.$$

Multiplying $m_{\text{out}}$ by $Y_m$ violates mass balance by shrinking the required feedstock whenever scrap increases.

### B. Why late-stage scrap is exponentially costlier: cumulative scrap-adjusted unit cost

Suppose each unit entering stage $j$ consumes direct variable processing cost $v_j$ (energy, consumables, cycle labor, inspection) and scrapped parts carry zero salvage value. To produce $N_{\text{good}}$ finished conforming parts exiting stage $k$, how many units $N_j$ must enter stage $j$? Working backward from the exit, units entering stage $j$ must survive stages $j, j+1, \dots, k$:

$$N_j = \frac{N_{\text{good}}}{\prod_{m=j}^{k} Y_m}, \qquad j = 1, 2, \dots, k.$$

Summing stage expenditures $\sum_{j=1}^k N_j v_j$ and dividing by $N_{\text{good}}$ yields the exact **scrap-adjusted effective variable cost per good finished part**:

$$c_{\text{var,eff}} = \sum_{j=1}^{k} \frac{v_j}{\prod_{m=j}^{k} Y_m}.$$

For a two-stage route ($k = 2$), this expands directly to:

$$c_{\text{var,eff}} = \frac{v_1}{Y_1 Y_2} + \frac{v_2}{Y_2}.$$

Inspect the denominator on $v_1$: a defect occurring at Stage 2 ($Y_2 < 1$) inflates not only Stage 2 cost ($v_2 / Y_2$) but *also* wastes all Stage 1 value already invested in that scrapped unit ($v_1 / (Y_1 Y_2)$). Computing $v_1 / Y_1 + v_2 / Y_2$ erroneously omits downstream scrap amplification of upstream value. This identity provides the quantitative rationale for **early in-process defect screening** (catching defective castings or blanks before expensive finish machining or joining).

### C. Fixed-plus-variable route cost crossover and DFA efficiency index

Compare Route A (higher fixed tooling $F_A$, lower effective variable cost $c_A$) against Route B (lower fixed tooling $F_B < F_A$, higher variable cost $c_B > c_A$) over production volume $N$:

$$C_A(N) = F_A + c_A N, \qquad C_B(N) = F_B + c_B N.$$

Setting $C_A(N^*) = C_B(N^*)$ gives the idealized **break-even crossover volume**:

$$N^* = \frac{F_A - F_B}{c_B - c_A}.$$

For $N < N^*$, Route B yields lower total declared model cost; for $N > N^*$, amortizing $F_A$ makes Route A lower cost. Notice that adding $c_B + c_A$ in the denominator destroys unit-rate difference logic.

In Design for Assembly (DFA), Boothroyd–Dewhurst review compares total estimated assembly time $t_{\text{total}}$ against the theoretical minimum part count $N_{\min}$ (parts requiring relative motion, distinct material properties, or maintenance disassembly) multiplied by an ideal handling/insertion time $t_{\min}$:

$$E_{\text{DFA}} = \frac{N_{\min}\, t_{\min}}{t_{\text{total}}}.$$

Consolidating parts raises $E_{\text{DFA}}$ only if the consolidated geometry does not trigger severe fabrication yield loss ($Y_j \downarrow$) or make internal surfaces uninspectable.

## 3. Quantitative fabrication route and DFM/DFA regime comparison

| Process Family | Fixed Tooling Scale | Typical Material Utilization | Characteristic Defect Signatures | Secondary / Inspection Evidence Burden |
| --- | --- | --- | --- | --- |
| Subtractive CNC machining | Low–moderate (fixtures) | Low–moderate (chips) | Burrs, chatter marks, thin-wall distortion, tensile surface burns | Direct tactile/CMM datum access; watch residual bow |
| Sand / investment casting | Moderate–high (patterns/dies) | High (risers remelted) | Shrinkage porosity, gas voids, hot tears, misruns | Volumetric NDE (RT/CT); datum finish machining |
| Sheet / bulk forming | High (hard dies) | High | Springback, necking/thinning, edge cracks, texture | Optical contour/shape scan; residual-stress audit |
| Polymer / composite molding | High (molds/autoclave) | High | Weld lines, voids, fiber waviness, cure warpage | Calorimetric cure, ultrasonic C-scan, flatness |
| Powder metallurgy / sintering | Moderate–high (compaction) | Very high | Density gradients, open porosity, sintering distortion | Archimedes density, metallography, dimensional check |
| Additive (PBF / extrusion) | Very low (no hard dies) | Moderate–high | Anisotropy, lack-of-fusion, staircase roughness, trapped powder | Witness coupons, CT for internal passages, post-machining |

## 4. Worked synthetic examples

1. **Rolled yield, powder input, and break-even crossover:** For three independent fictional stages with yields $Y_1 = 0.98$, $Y_2 = 0.95$, and $Y_3 = 0.90$, overall route yield is $Y_{\text{tot}} = 0.98 \times 0.95 \times 0.90 = 0.8379$, or $83.79\%$ (not the arithmetic average $94.33\%$). To finish $100\text{ kg}$ of sintered parts at declared mass yield $Y_m = 0.92$, required powder input is $100 / 0.92 = 108.70\text{ kg}$ (multiplying gives $92\text{ kg}$, which cannot produce $100\text{ kg}$). Comparing Route A ($F_A = 15{,}000$, $c_A = 5$) with Route B ($F_B = 5{,}000$, $c_B = 8$) yields $N^* = (15{,}000 - 5{,}000) / (8 - 5) = 3{,}333.33$ parts.
2. **Two-stage scrap-adjusted unit cost:** Suppose Stage 1 (near-net roughing) costs $v_1 = 27$ cost units per entered part at yield $Y_1 = 0.90$, followed by Stage 2 (precision finishing) costing $v_2 = 16$ cost units per entered part at yield $Y_2 = 0.80$, with zero salvage value. Entering units per good output are $1 / (0.90 \times 0.80) = 1 / 0.72$ at Stage 1 and $1 / 0.80$ at Stage 2, giving:
   $$c_{\text{var,eff}} = \frac{27}{0.90 \times 0.80} + \frac{16}{0.80} = 37.5 + 20.0 = 57.5\text{ cost units/good part}.$$
   Erroneously computing $27/0.90 + 16/0.80 = 50.0$ cost units understates real cost by $7.5$ cost units/part because it ignores the Stage 1 investment destroyed by Stage 2 rejects.

## 5. Fabrication failure modes and model-boundary limits

1. **Prototype-to-production transfer fallacy:** Qualifying geometry with an additive or machined prototype proves fit only for that route; switching to casting or injection molding alters grain structure, shrinkage anisotropy, draft, and defect populations, invalidating earlier mechanical evidence.
2. **Datum destruction across operations:** A process plan that machines or welds over an upstream primary locating surface destroys traceability between operations and multiplies stack error.
3. **Correlated stage failures and hidden rework:** The product rule $Y_{\text{tot}} = \prod Y_j$ fails when upstream variability (such as oversized castings) drives downstream machining rejects, or when undocumented rework loops mask true first-pass yield and introduce thermal or mechanical fatigue damage.
4. **Non-operational boundary:** A DFM/DFA process-plan logic chain documents stage dependencies, datum handoffs, inspection gates, and nonconformance holds—never CNC toolpaths, weld schedules, procurement directives, or named authorized human release.

## 6. Scope and sources

The [MIT 2.008 Spring 2025 calendar](https://ocw.mit.edu/courses/2-008-design-and-manufacturing-ii-spring-2025/pages/calendar/) spans molding, machining, assembly/joining, forming, casting, additive processes, quality, and manufacturing systems; this single reading is deliberately selective and omits laboratory and CAD/CAM delivery. The owner's [open-construction-equipment](https://github.com/dylanstechmann/open-construction-equipment) project is linked only as a personal hobby and learning application context. No repository design, parameter, code, or validation claim is imported, and this package remains partial, unreviewed, and formative-only.
