# Open-Hardware Make-vs.-Buy BOM Amortization & Fixture Cost Reduction for Research Labs

## Learning aims

Academic laboratories, student design teams, and distributed citizen-science workshops routinely face a recurring fabrication dilemma: pay $1000\text{ to }3000$ currency units for a proprietary commercial translation stage, syringe-pump carriage, or optical sample holder—or fabricate an open-hardware design in-house using desktop CNC mills, resin/FDM printers, laser-cut brackets, and commercial off-the-shelf (COTS) metric fasteners and precision linear rails. Naive "hobbyist math" tallies only raw aluminum billet and bolt costs while ignoring non-recurring CAD/CAM engineering time, custom workholding fixtures, fabrication scrap yield, and assembly/calibration hours—making projects appear ten times cheaper on paper than they actually are. Conversely, disciplined open-hardware amortization shows exactly when sharing documented CAD and modular fixtures across a $10$- to $25$-unit lab cohort slashes instrumentation cost by $3\times\text{ to }6\times$. This lesson derives yield-adjusted make-versus-buy cost models, break-even batch counts, modular fixture payback thresholds, and open-hardware reproducibility audits.

## Open-hardware BOM architecture and COTS substitution

High-leverage open-hardware mechanical design rests on **hybrid COTS substitution**: never machine standard precision components that global factories already mass-produce to micrometer tolerances for pennies. Precision ground stainless dowel pins, MGN linear guide rails, metric socket head cap screws, flanged bronze sleeve bushings, standard V-belt pulleys, and NEMA stepper motors all deliver higher geometric precision and lower cost than custom-turned equivalents. Custom fabrication effort—and tight GD&T tolerances—should be concentrated strictly on the few structural plates, monolithic flexure blocks, or kinematic mounting brackets that adapt COTS hardware to the experiment's specific optical or mechanical envelope.

A rigorous **open-hardware bill of materials (BOM)** separates every build cost into four auditable buckets (expressed here in arbitrary synthetic unitless currency units, $\mathrm{CU}$, to separate engineering economics cleanly from volatile vendor catalogs):

1. **Non-Recurring Engineering ($C_{\mathrm{NRE}}$):** Parametric CAD modeling, tolerance stack-up checks, CAM toolpath generation, prototype revision iterations, and documentation writing (neutral STEP/DXF exports, drawing tolerance callouts, assembly checklist).
2. **Dedicated Workholding & Metrology Tooling ($C_{\mathrm{fix}}$):** Custom machined aluminum soft jaws, modular dowel-pin datum pallets, drill bushings, or GO/NO-GO inspection check fixtures.
3. **Per-Unit Direct Variable Cost ($c_{\mathrm{var}}$):** Sum of purchased COTS hardware and raw billet stock ($C_{\mathrm{BOM}}$), CNC/printer machine time ($t_{\mathrm{fab}} r_{\mathrm{mach}}$), and skilled technician assembly plus bench alignment labor ($t_{\mathrm{assy}} r_{\mathrm{lab}}$):
   $$
   c_{\mathrm{var}} = C_{\mathrm{BOM}} + t_{\mathrm{fab}}\, r_{\mathrm{mach}} + t_{\mathrm{assy}}\, r_{\mathrm{lab}}.
   $$
4. **Fabrication Yield Penalty ($Y \in (0, 1]$):** First-pass fraction of fabricated assemblies that pass dimensional and functional checks without scrapping stock or re-machining. If one part in ten suffers a broken tap, chatter gouge, or out-of-spec dowel bore ($Y = 0.90$), delivering $N$ good units requires starting $N / Y$ builds—dividing variable cost cleanly by $Y$!

## Derivation: yield-adjusted unit cost, break-even quantity, and fixture payback

### 1. Yield-adjusted make-vs.-buy amortization

Summing fixed upfront investments ($C_{\mathrm{fixed}} = C_{\mathrm{NRE}} + C_{\mathrm{fix}}$) plus yield-adjusted variable build costs across a cohort of $N$ finished passing units gives total in-house fabrication expenditure $C_{\mathrm{make}}(N)$ and **amortized unit cost** $c_{\mathrm{unit}}(N)$:

$$
C_{\mathrm{make}}(N) = C_{\mathrm{NRE}} + C_{\mathrm{fix}} + \frac{N\, c_{\mathrm{var}}}{Y}, \qquad c_{\mathrm{unit}}(N) = \frac{C_{\mathrm{NRE}} + C_{\mathrm{fix}}}{N} + \frac{c_{\mathrm{var}}}{Y}.
$$

Compare $c_{\mathrm{unit}}(N)$ against purchasing an equivalent commercial instrument at unit price $P_{\mathrm{buy}}$. Define the **open-hardware cost-reduction factor** $F_{\mathrm{cost}}(N)$ and solve $C_{\mathrm{make}}(N_{\mathrm{BE}}) = N_{\mathrm{BE}} P_{\mathrm{buy}}$ for the **make-versus-buy break-even unit count** $N_{\mathrm{BE}}$:

$$
F_{\mathrm{cost}}(N) = \frac{P_{\mathrm{buy}}}{c_{\mathrm{unit}}(N)}, \qquad N_{\mathrm{BE}} = \frac{C_{\mathrm{NRE}} + C_{\mathrm{fix}}}{P_{\mathrm{buy}} - c_{\mathrm{var}} / Y} \qquad \left(P_{\mathrm{buy}} > \frac{c_{\mathrm{var}}}{Y}\right).
$$

Notice two sharp insights immediately revealed by this derivation:
- **Positive marginal-savings gate:** Whenever poor yield or excessive shop labor drives $c_{\mathrm{var}} / Y \ge P_{\mathrm{buy}}$, no batch size $N$ can *ever* break even economically! Open-hardware builds make financial sense only if variable build cost stays substantially below commercial purchase price (or if open customizability and zero vendor lock-in justify the build independently of unit cost).
- **The open-source community multiplier:** When an open-hardware design is published with clean parametric CAD, STEP geometry, verified CAM setup notes, and standard metric BOMs, downstream adopting labs inherit $C_{\mathrm{NRE}} \approx 0$ (paying only modest verification/setup time). Amortizing one design across twenty adopting laboratories reduces effective $C_{\mathrm{NRE}}$ per unit by twenty-fold—which is the economic engine of open scientific hardware!

### 2. Modular fixture payback threshold

When machining multiple identical parts on a 3-axis CNC mill, tramming a raw plate, locating edge zeros, flipping parts manually, and re-probing every setup often consumes more clock time than actual metal cutting. Suppose building a dedicated **modular dowel-pin pallet or soft-jaw fixture** costs $C_{\mathrm{fix}}$ upfront (stock plus machining time) and cuts setup-plus-cycle time per finished part by $\Delta t$ hours at combined shop-and-operator rate $r_{\mathrm{shop}}$ ($\mathrm{CU/h}$). Each part saves $\Delta c = \Delta t \cdot r_{\mathrm{shop}}$, so the fixture pays for itself at the **fixture payback batch size**:

$$
N_{\mathrm{fix}} = \frac{C_{\mathrm{fix}}}{\Delta t \cdot r_{\mathrm{shop}}}.
$$

For batches smaller than $N_{\mathrm{fix}}$, universal vise stops and edge finders beat dedicated tooling; above $N_{\mathrm{fix}}$, a repeatable kinematic or dowel-pin fixture simultaneously cuts labor cost and reduces setup-to-setup datum scatter (directly improving $C_{pk}$!).

## Fully worked example

A university photonics teaching lab needs $N = 12$ monolithic precision optical translation stages. A commercial stage with similar stroke costs $P_{\mathrm{buy}} = 1200.0\ \mathrm{CU}$ per unit ($14{,}400\ \mathrm{CU}$ total). The lab audits an in-house open-hardware CNC route using synthetic currency units:

- Fixed engineering and documentation: $C_{\mathrm{NRE}} = 840.0\ \mathrm{CU}$.
- Dedicated aluminum soft-jaw and dowel-pin pallet fixture: $C_{\mathrm{fix}} = 360.0\ \mathrm{CU}$ (total fixed investment $C_{\mathrm{fixed}} = 1200.0\ \mathrm{CU}$).
- Per-unit variable cost: COTS micrometer head, springs, dowel pins, fasteners, and 6061-T6 billet $C_{\mathrm{BOM}} = 85.0\ \mathrm{CU}$; CNC machine time $1.50\ \mathrm{h}$ at $40.0\ \mathrm{CU/h}$ ($60.0\ \mathrm{CU}$); deburring, assembly, and dial-indicator check $1.00\ \mathrm{h}$ at $35.0\ \mathrm{CU/h}$ ($35.0\ \mathrm{CU}$), summing to $c_{\mathrm{var}} = 180.0\ \mathrm{CU}$.
- Historical shop first-pass yield: $Y = 0.90$.

1. **Yield-adjusted unit cost and cost-reduction factor for $N = 12$:**
   $$
   \frac{c_{\mathrm{var}}}{Y} = \frac{180.0}{0.90} = 200.0\ \mathrm{CU/unit},
   $$
   $$
   c_{\mathrm{unit}}(12) = \frac{1200.0}{12} + 200.0 = 100.0 + 200.0 = 300.0\ \mathrm{CU/unit}, \qquad F_{\mathrm{cost}}(12) = \frac{1200.0}{300.0} = 4.00\ \text{fold}.
   $$
   Total lab expenditure drops from $14{,}400\ \mathrm{CU}$ to $3600\ \mathrm{CU}$—saving $10{,}800\ \mathrm{CU}$!

2. **Make-vs.-buy break-even count and modular fixture payback:**
   $$
   N_{\mathrm{BE}} = \frac{1200.0}{1200.0 - 200.0} = 1.20\ \text{units} \quad (\text{breaks even at } N \ge 2\ \text{stages}).
   $$
   If the $360.0\ \mathrm{CU}$ dowel-pin pallet fixture trims $0.45\ \mathrm{h}$ ($27\ \mathrm{min}$) of tramming and probing per part at $r_{\mathrm{shop}} = 40.0\ \mathrm{CU/h}$ ($18.0\ \mathrm{CU/part}$), its standalone payback count is
   $$
   N_{\mathrm{fix}} = \frac{360.0}{0.45 \times 40.0} = 20.0\ \text{parts}.
   $$
   At $N = 12$ parts, the fixture has not yet paid back strictly on direct labor alone ($12 \times 18 = 216\ \mathrm{CU} < 360\ \mathrm{CU}$), so justifying it requires either anticipating a future second cohort of $8+$ units or quantifying the scrap-yield improvement it delivers (preventing just one scrapped stage saves $200\ \mathrm{CU}$!).

3. **Sensitivity to poor documentation and scrap collapse:**
   If ambiguous drawings without datum callouts drop first-pass yield from $Y = 0.90$ to $Y = 0.50$, yield-adjusted variable cost jumps from $200.0$ to $360.0\ \mathrm{CU}$ and $c_{\mathrm{unit}}(12)$ swells $+53.3\%$ to $460.0\ \mathrm{CU}$, eroding $F_{\mathrm{cost}}$ from $4.00\ \text{fold}$ down to $2.61\ \text{fold}$.

## Regimes and model breakdown

Linear make-versus-buy spreadsheets omit hidden **lifecycle maintenance, warranty, and calibration liabilities**: a commercial stage ships with an inspected flatness report and manufacturer replacement support, whereas an open-hardware lab instrument depends on local student continuity and version-controlled repair logs. Additionally, university machine shops often subsidize overhead ($r_{\mathrm{mach}}$ excludes machine depreciation and facility power), which can understate true fully burdened cost when transferring a research prototype to an external job shop. All economic values in this course use synthetic unitless currency ($\mathrm{CU}$) and provide no vendor pricing, procurement advice, or production release approval.
