# System Boundary, Mission Sizing & Interface Ledgers

An integration capstone begins before any equation is solved. The first technical decision is where the system boundary sits, which quantities cross it, and what the study refuses to claim. A boundary that is too wide turns every calculation into an unconstrained facility study; a boundary that is too narrow hides the interfaces that dominate real behavior. This reading builds a disciplined boundary and unit-ledger method for a synthetic nuclear system, then sizes a mission heat load, coolant flow, and interface budget. The system is fictional and the numbers are teaching values, not design data.

## Defining the boundary

Write the boundary as a closed statement with four parts: the plant or experiment being modeled; the interfaces that cross the boundary; the conserved quantities tracked at each interface; and the claims excluded from the study. For a reactor-like heat source, a useful boundary encloses the fuel, coolant loop, primary shielding, and a defined heat sink. It does not silently include a fuel-cycle facility, a repository, a licensing process, or an emergency-planning organization. Those are separate systems with their own inventories, time constants, and evidence standards.

The boundary must also declare its time window. A steady-state power balance answers a different question from a startup transient, a seven-day decay-heat interval, or a multi-year burnup study. Every ledger row should therefore carry a state label such as `steady`, `shutdown-day-1`, or `cycle-average`. Mixing states is the most common integration error: a coolant flow computed at full power is not automatically valid during natural circulation, and a burnup-averaged reactivity is not a startup reactivity.

Interfaces are where units and responsibility change. A thermal interface might be a coolant pipe carrying enthalpy at a stated temperature and pressure. A neutron interface might be a detector count rate outside a shield. A material interface might be a cladding surface exposed to a chemical environment. Each interface gets an owner, an input variable, an output variable, and an uncertainty. If an interface has no owner or no uncertainty, the boundary is incomplete.

## The unit ledger

The unit ledger is a table with one row per transported quantity and columns for symbol, value, unit, source, state, and uncertainty. Convert every input to base SI units before arithmetic, but keep the engineering unit in the display so a reader can sanity-check the magnitude. A heat rate of 120 MW becomes $1.20\times10^8$ W in the calculation and returns as 120 MW in the narrative. This prevents the classic failure in which megawatts, kilowatts, and watts are mixed inside one equation.

Dimensional checking is not cosmetic. A neutron flux has units of particles per area per time; a reaction rate density has units of reactions per volume per time; a total reaction rate adds a volume integral. A heat flux has units of power per area, while a linear heat rate has units of power per length. The same fuel pin can be described by either, but the conversion requires a circumference, not an arbitrary constant. The ledger forces that circumference into the open.

Keep a separate ledger for dimensionless quantities such as efficiency, multiplication factor, reactivity, and transmission. Dimensionless does not mean uncertain-free. An efficiency of 0.25 with a stated range of 0.22 to 0.28 is a different input from a fixed 0.25, even though both look like bare numbers. The capstone treats every dimensionless input as a distribution or an interval when it performs sensitivity analysis.

## Mission sizing

Mission sizing converts a demand into a heat rate, a mass flow, and an inventory. For a thermal system delivering a useful power $P_{\text{useful}}$ at efficiency $\eta$, the required thermal power is

$$P_{\text{th}}=\frac{P_{\text{useful}}}{\eta}.$$

The mission energy over a duration $\Delta t$ is $E=P_{\text{th}}\Delta t$ if the power is constant. In practice, use a piecewise table of power intervals so that a reduced-power segment does not get averaged into a peak segment. The capstone asks for both a total energy and a peak heat rate because they stress different parts of the system.

Coolant flow follows from an enthalpy balance. For a single-phase coolant with mass flow $\dot m$, specific heat $c_p$, and temperature rise $\Delta T$,

$$\dot m=\frac{P_{\text{th}}}{c_p\Delta T}.$$

This relation is a screening estimate. It assumes no phase change, no heat loss through the boundary, and a constant specific heat evaluated at a representative temperature. If any of those assumptions fails, the flow is a first estimate, not a design value. The same caution applies to the heat flux at a fuel-pin surface,

$$q''=\frac{q'}{\pi D},$$

where $q'$ is the linear heat rate and $D$ is the pin diameter. The factor $\pi D$ is a circumference, so the units are consistent only when $q'$ and $D$ use matching length units.

## Interface budgets

An interface budget allocates a shared resource. The primary coolant temperature rise is shared by the fuel, cladding, gap, and film. The neutron budget is shared by absorption, leakage, and multiplication. The fuel-cycle mass budget is shared by product, tails, and losses. In each case, the sum of the allocated terms must close to the input within a declared tolerance. A non-closing budget is not a rounding nuisance; it is evidence that a term is missing or double-counted.

For an energy interface, write

$$P_{\text{in}}=P_{\text{coolant}}+P_{\text{loss}}+P_{\text{stored}}.$$

At steady state, $P_{\text{stored}}=0$. During a transient, stored heat can be a significant fraction of the imbalance. The capstone's steady-state week assumes zero storage, while the shutdown week explicitly tracks decay heat and stored energy. The ledger records which assumption is active.

## Exclusions and claims

The boundary statement must separate a computational result from an operational claim. A synthetic screen can say that a candidate passes a stated algebraic threshold. It cannot say that the candidate is safe, licensed, compliant, or ready to operate. Those words invoke institutions, codes, and evidence that are outside the model. The capstone uses the phrases "screening result" and "model-consistent interpretation" to keep the distinction visible.

Excluded topics include source acquisition, real shielding construction, reactor operating procedures, licensing, waste classification, human dosimetry, and weapons-related material. The fuel-cycle strand is restricted to feed/product/tails mass balance, burnup, decay heat, and activity or waste proxies. It does not design an enrichment cascade, provide a reprocessing recipe, or evaluate safeguards. This is not a limitation added at the end; it is part of the boundary that makes the exercise defensible.

## Derivation

Start with a steady-state energy balance on the primary coolant control volume. The rate of enthalpy entering at the cold leg is $\dot m c_p T_c$, and the rate leaving at the hot leg is $\dot m c_p T_h$. With no phase change, no shaft work, and negligible kinetic and potential terms, the heat added by the fuel is

$$P_{\text{th}}=\dot m c_p (T_h-T_c).$$

Divide both sides by $c_p\Delta T$ to obtain the flow relation used in the ledger. The derivation makes the assumptions explicit: constant $c_p$, single phase, steady state, and adiabatic boundary. If the coolant boils, the enthalpy balance must include latent heat and the mass flow is no longer determined by a simple temperature rise. If the boundary loses heat, a loss term appears on the left. The algebra is simple because the control volume is simple, and the capstone rewards that simplicity only when the assumptions are stated.

For the pin surface, consider a cylindrical fuel pin of diameter $D$ generating $q'$ watts per metre. The lateral surface area per metre is $\pi D$, so the average surface heat flux is $q''=q'/(\pi D)$. This is an azimuthal average. It does not resolve a hot spot, a spacer grid, or an axial power peak. Those refinements belong to a higher-fidelity model, not to the first ledger.

## Fully worked example

A synthetic mission requires 48 MWe of useful electrical output at a declared conversion efficiency of 0.40. The required thermal power is $48/0.40=120$ MWt. Over 30 days, the thermal energy is

$$E=120\times10^6\ \text{W}\times30\times86400\ \text{s}=3.1104\times10^{14}\ \text{J}=311.04\ \text{TJ}.$$

The coolant is a single-phase liquid with $c_p=5.5$ kJ/(kg·K) and a design temperature rise of 35 K. The screening mass flow is

$$\dot m=\frac{1.20\times10^8}{5500\times35}=623.4\ \text{kg/s}.$$

A representative fuel pin has a linear heat rate of 18 kW/m and a diameter of 9.5 mm. Its average surface heat flux is

$$q''=\frac{18000}{\pi\times0.0095}=6.03\times10^5\ \text{W/m}^2=0.603\ \text{MW/m}^2.$$

The ledger records 120 MWt, 311.04 TJ, 623.4 kg/s, and 0.603 MW/m², each with its state label and uncertainty entry. The boundary excludes the turbine, the fuel-cycle facility, and any licensing claim. A reader can now check every later result against the same ledger rather than against a vague narrative.

## Limits and review questions

The flow estimate is not a pump specification. It ignores pressure drop, cavitation, and control-valve authority. The energy estimate ignores part-load operation and availability. The heat-flux estimate ignores peaking and fouling. A reviewer should ask which of these omissions could change the conclusion, not merely whether the arithmetic is correct. If a conclusion is robust to a wide range of an omitted effect, the omission is tolerable for a screening study. If the conclusion flips when the effect is included, the study must say so.

A good boundary statement is short enough to fit on one page and specific enough that another analyst could reproduce the ledger. It names the system, the interfaces, the conserved quantities, the time window, and the exclusions. It does not promise more than the model can deliver, and it does not hide a missing term behind a rounded number.

## References

Link-only references and comparators; no source prose, figures, problems or data are imported:

- `nsic-mit-ocw-22-02` — MIT OCW 22.02 — Introduction to Applied Nuclear Physics, Massachusetts Institute of Technology OpenCourseWare. https://ocw.mit.edu/courses/22-02-introduction-to-applied-nuclear-physics-spring-2012/
- `nsic-nrc-reactor-concepts` — NRC Students — Nuclear Reactor Concepts, U.S. Nuclear Regulatory Commission. https://www.nrc.gov/reading-rm/basic-ref/students.html
- `nsic-iaea-nuclear-energy` — IAEA — What is Nuclear Energy? The Fundamentals of Nuclear Power, International Atomic Energy Agency. https://www.iaea.org/newscenter/news/what-is-nuclear-energy-the-fundamentals-of-nuclear-power
