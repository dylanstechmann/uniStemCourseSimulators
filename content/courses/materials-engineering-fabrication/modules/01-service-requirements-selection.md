# Service requirements and constraints-based material/process selection

**Status:** Original reading in partial Materials Engineering for Fabrication 0.4.0; unreviewed and formative-only. This advanced university/industry design-review survey uses fictional components and synthetic values. Fabrication readiness is a review objective, never an achieved claim. No supplier approval, production release, machine settings, feeds/speeds, or standard-specific compliance checklist is provided.

## Learning objectives

1. Translate loads, temperature, media, wear and lifecycle context into explicit hard constraints and evidence needs before comparing candidates.
2. Derive and apply Ashby structural material indices alongside scrap-adjusted cost, bottleneck throughput, and lifecycle energy models without allowing weighted scores to erase failed constraints.
3. Document evidence uncertainty, sensitivity, and unresolved engineering and safety review gates in a reproducible selection record.

## 1. Start with function, interfaces, and failure context

A material name or a preferred fabrication route is never a design requirement. Selection begins with the mechanical, thermal, chemical, and geometric functions a fictional component must perform, the mating interfaces it must hold, and the physical consequences of failure. Specify mechanical loads by mode (axial tension, bending, torsion, bearing contact), direction, duration, cycling spectrum, and plausible combinations, separating nominal operation from overload, transport, maintenance, and misuse.

Thermal requirements span ambient exposure and internal heat excursions, including ramp rates driving gradients across thick-to-thin junctions. Media exposure spans fluids, cleaning agents, humidity, particulates, and galvanic neighbors. Wear must be typed—abrasion, adhesion, fretting, or erosion—because specifying a harder alloy without identifying counterface, contact pressure, and debris pathways is an unsupported shortcut.

Convert this narrative into a traceable requirement table with measurable definitions, SI units, evidence sources, and confidence status. Generic datasheet ceilings do not prove that a specific fiber orientation, joint, coating, or lot will survive cyclic service. Load-path verification belongs to prerequisite mechanics; this module translates mechanics outputs into review constraints and keeps unverified inputs explicitly marked *unknown*.

## 2. Hard constraints before soft preferences

Hard constraints act as binary screening gates determining whether a candidate material–process pair stays eligible: minimum stiffness, temperature envelope, media compatibility evidence, joining feasibility, geometric access, inspection access, and lifecycle limits. Failing one hard constraint removes a candidate immediately regardless of attractive price or low mass.

Only among constraint-passing candidates may soft preferences—lower mass, scrap-adjusted cost, higher throughput, or lower embodied energy—rank options. Keep screening and ranking separate. Weighted decision matrices require declared weights, scales, and sensitivity bounds. Ordinal ratings are not physical ratio measurements (a corrosion rating of 4 does not mean twice the life of 2), and synthetic cost indices are not quotations. Sensitivity analysis perturbs one uncertain input or weight at a time; it never relaxes a hard constraint to rescue a favorite.

## 3. First-principles derivation: Ashby structural material indices

When a component must satisfy a mechanical constraint at minimum mass, geometry and material properties couple through the governing mechanics equation. Separating functional requirements ($F$), geometric specifications ($G$), and material properties ($M$) yields an exact **Ashby performance index** whose maximization minimizes mass without iterative guesswork.

### A. Stiffness-limited beam versus axial tie and bending plate

Consider a fictional slender structural beam of fixed length $L$, required bending stiffness $S = F / \delta$, and a free square cross-section of side $b$ (area $A = b^2$). For linear-elastic Euler–Bernoulli bending under a prescribed load and support configuration characterized by dimensionless constant $C_1$ (for example, $C_1 = 48$ for a simply supported center-loaded beam or $C_1 = 3$ for a tip-loaded cantilever), the second area moment is:

$$I = \frac{b^4}{12} = \frac{A^2}{12}.$$

Substituting $I$ into the bending stiffness constraint $S = \frac{C_1 E I}{L^3}$ relates the elastic modulus $E$ and free area $A$:

$$S = \frac{C_1 E A^2}{12 L^3} \implies A = \left(\frac{12 S L^3}{C_1 E}\right)^{1/2}.$$

Now substitute the eliminated free variable $A$ into the objective function for beam mass, $m = \rho A L$, where $\rho$ is material density:

$$m = \rho L \left(\frac{12 S L^3}{C_1 E}\right)^{1/2} = \left(\frac{12 S}{C_1}\right)^{1/2} L^{5/2} \left(\frac{\rho}{E^{1/2}}\right).$$

Because $S$, $C_1$, and $L$ are fixed by function and span, minimizing mass $m$ is mathematically identical to maximizing the **stiffness-limited beam index**:

$$M_{\text{beam}} = \frac{E^{1/2}}{\rho}.$$

Comparing two candidate materials A and B for the exact same span $L$ and required bending stiffness $S$, the functional and geometric prefactors cancel identically, leaving the exact required mass ratio:

$$\frac{m_B}{m_A} = \frac{\rho_B / E_B^{1/2}}{\rho_A / E_A^{1/2}} = \frac{M_A}{M_B}.$$

Notice how strongly loading geometry changes the exponent on $E$. Repeating the identical free-variable elimination for an axial tie of fixed length $L$ and axial stiffness $S_{\text{ax}} = E A / L$ gives $A = S_{\text{ax}} L / E$ and $m = S_{\text{ax}} L^2 (\rho / E)$, maximizing $M_{\text{tie}} = E / \rho$. For a wide flat panel of fixed width $w$, length $L$, and free thickness $h$ ($I = w h^3 / 12$), $h \propto E^{-1/3}$ and $m = \rho w L h \propto \rho / E^{1/3}$, maximizing $M_{\text{plate}} = E^{1/3} / \rho$. Similarly, for a strength-limited square beam with yield stress $\sigma_y$ and section modulus $Z = b^3 / 6 = A^{3/2} / 6$, eliminating $A$ from moment capacity $M_{\max} = \sigma_y Z$ gives $m \propto \rho / \sigma_y^{2/3}$, maximizing $M_{\sigma,\text{beam}} = \sigma_y^{2/3} / \rho$.

Applying the axial index $E / \rho$ to a bending-dominated bracket systematically overweights dense, stiff alloys (such as steel) relative to lower-density candidates (such as aluminum or polymer-matrix composites) because bending stiffness grows with $b^4$ while mass grows only with $b^2$.

### B. Declared cost, scrap-adjusted accounting, bottleneck throughput, and lifecycle energy

Selection trade-offs pair Ashby indices with explicit accounting boundaries. For annual demand $N$ parts with fixed allocation $C_{\text{fix}}$ and variable cost $c_{\text{var}}$ per part, annual cost is $C_{\text{annual}} = C_{\text{fix}} + N\,c_{\text{var}}$. With cumulative route yield $Y \in (0, 1]$ and zero scrap salvage, producing $N_{\text{good}}$ conforming units requires $N_{\text{good}} / Y$ starts, giving effective good-unit cost:

$$c_{\text{good}} = \frac{C_{\text{fix}}}{N_{\text{good}}} + \frac{c_{\text{var}}}{Y}.$$

Across $k$ serial stations with capacities $Q_1, \dots, Q_k$, good throughput is bounded by the bottleneck station, and cradle-to-grave batch energy over embodied ($e_{\text{mat}}$), use ($e_{\text{use}}$), and stipulated end-of-life ($e_{\text{eol}}$) terms is:

$$Q_{\text{good}} = Y \min_{i \in \{1,\dots,k\}} Q_i, \qquad E_{\text{LC}} = N_{\text{good}}\left(e_{\text{mat}} + e_{\text{use}} + e_{\text{eol}}\right).$$

Negative end-of-life credits are stipulated accounting assumptions, never proof of verified material recovery.

## 4. Quantitative scaling and selection regime comparison

| Structural / Selection Regime | Free Geometric Variable | Governing Ashby or Accounting Law | Mass / Performance Sensitivity | Primary Screening Failure Mode |
| --- | --- | --- | --- | --- |
| Stiffness-limited axial tie | Cross-section area $A$ | $M_{\text{tie}} = E / \rho$ | $m \propto \rho\,E^{-1}$ | Elastic buckling under load reversal |
| Stiffness-limited square beam | Side $b$ ($I = A^2/12$) | $M_{\text{beam}} = E^{1/2} / \rho$ | $m \propto \rho\,E^{-1/2}$ | Local web crippling or shear deflection |
| Stiffness-limited flat panel | Thickness $h$ ($I = w h^3/12$) | $M_{\text{plate}} = E^{1/3} / \rho$ | $m \propto \rho\,E^{-1/3}$ | Core delamination or thermal warpage |
| Strength-limited square beam | Side $b$ ($Z = A^{3/2}/6$) | $M_{\sigma,\text{beam}} = \sigma_y^{2/3} / \rho$ | $m \propto \rho\,\sigma_y^{-2/3}$ | Notch fatigue or brittle fracture ($K_{Ic}$) |
| Low-volume route ($N \ll N^*$) | Annual volume $N$ | $c_{\text{good}} = C_{\text{fix}}/N + c_{\text{var}}/Y$ | Fixed allocation $C_{\text{fix}}/N$ dominates | Unamortized hard-tooling lock-in |
| Bottleneck serial flow | Station capacities $Q_i$ | $Q_{\text{good}} = Y \min_i Q_i$ | Single slowest station caps output | Ignoring downtime, changeover, or inspection lag |

## 5. Worked synthetic examples

1. **Annual cost, bottleneck throughput, and lifecycle energy:** With fictional fixed allocation $C_{\text{fix}} = 12{,}000$ cost units, $N = 4{,}000$ parts, and $c_{\text{var}} = 3$ cost units/part, $C_{\text{annual}} = 12{,}000 + 4{,}000 \times 3 = 24{,}000$ cost units. If three route stations have capacities $80$, $60$, and $100\text{ units/day}$ with declared yield $Y = 0.95$, the bottleneck is $\min(80, 60, 100) = 60\text{ units/day}$ and $Q_{\text{good}} = 60 \times 0.95 = 57\text{ units/day}$ (picking $100$ ignores the bottleneck). For a fictional batch of $500$ good parts with $e_{\text{mat}} = 40$, $e_{\text{use}} = 12$, and $e_{\text{eol}} = -4\text{ MJ/part}$, $E_{\text{LC}} = 500 \times (40 + 12 - 4) = 24{,}000\text{ MJ}$.
2. **Ashby beam mass comparison:** Compare fictional Candidate A ($E_A = 64\text{ GPa}$, $\rho_A = 2.0\text{ g/cm}^3$) against Candidate B ($E_B = 196\text{ GPa}$, $\rho_B = 7.0\text{ g/cm}^3$) for a stiffness-limited square beam. Computing $M_A = \sqrt{64} / 2.0 = 4.0\text{ GPa}^{1/2}\cdot\text{cm}^3/\text{g}$ and $M_B = \sqrt{196} / 7.0 = 2.0\text{ GPa}^{1/2}\cdot\text{cm}^3/\text{g}$ gives exact mass ratio $m_B / m_A = M_A / M_B = 2.0$: Candidate B requires twice the mass of Candidate A at identical bending stiffness. By contrast, mistakenly applying the axial tie index $E / \rho$ gives $(64/2.0) / (196/7.0) = 32 / 28 \approx 1.143$, severely misstating the bending mass advantage.

## 6. Fabrication failure modes and model-boundary limits

1. **Shape-factor and buckling limits:** Solid-square Ashby indices omit hollow-section shape efficiency and assume Euler–Bernoulli slenderness ($L/b \gtrsim 10$); thin-walled light alloys can fail by local flange buckling or transverse shear well below nominal stiffness bounds.
2. **Process-induced property degradation:** Datasheet $E$ and $\sigma_y$ reflect reference coupons, not cast, welded, or additively built lots carrying porosity, anisotropy, or heat-affected softening.
3. **Hidden non-mechanical gates:** A candidate with top $E^{1/2}/\rho$ fails if it cannot be joined without galvanic attack, inspected reliably, or traced by lot.
4. **Accounting boundary omissions:** Fixed-plus-variable models omit inventory, escapes, changeovers, and downtime; arithmetic consistency never grants supplier approval or named authorized human release.

## 7. Scope and sources

The official [MIT 2.008 Design and Manufacturing II Spring 2025 calendar](https://ocw.mit.edu/courses/2-008-design-and-manufacturing-ii-spring-2025/pages/calendar/) and [MIT 3.032 Mechanical Behavior of Materials Fall 2007 syllabus](https://ocw.mit.edu/courses/3-032-mechanical-behavior-of-materials-fall-2007/pages/syllabus/) provide link-only manufacturing and mechanics comparators alongside existing prerequisite records. The owner's [open-construction-equipment](https://github.com/dylanstechmann/open-construction-equipment) repository is a personal hobby and learning project linked solely for application context; no CAD, code, or readiness claims are imported. All sources are link-only, and this package remains partial, unreviewed, and formative-only.
