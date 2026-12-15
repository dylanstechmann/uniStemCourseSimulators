export type StudyToolId =
  | "dilution"
  | "buffer"
  | "enzyme"
  | "rc"
  | "diffusion"
  | "ohm"
  | "habitat-ledger"
  | "habitat-outage"
  | "workspace-overlap"
  | "water-storage-interval"
  | "storage-vs-generation-dispatch"
  | "crystal-diffraction"
  | "stream-balance"
  | "tolerance-stack"
  | "process-capability"
  | "wlc-polymer-force"
  | "nernst-ghk-membrane"
  | "dlvo-colloid-stability"
  | "scaffold-porosity-modulus"
  | "reactor-six-factor"
  | "gamma-shielding-attenuation"
  | "carnot-rankine-cycle"
  | "pipe-reynolds-darcy"
  | "beam-bending-deflection"
  | "second-order-control-response"
  | "adc-quantization-nyquist";

export type StudyToolCategory =
  "foundational" | "regenerative" | "autonomous-labs" | "facilities-nuclear";

export const studyToolCategories: { id: StudyToolCategory; label: string }[] = [
  { id: "foundational", label: "Foundational STEM & Core" },
  { id: "regenerative", label: "Regenerative & Bioengineering" },
  { id: "autonomous-labs", label: "Autonomous Labs & Robotics" },
  { id: "facilities-nuclear", label: "Facilities, Energy & Nuclear" },
];

type Field = {
  id: string;
  label: string;
  initial: string;
  minimum?: number;
  exclusiveMinimum?: boolean;
  maximum?: number;
};

type StudyToolControl = {
  id: string;
  label: string;
  initial: string;
  options: {
    value: string;
    label: string;
    resultNote: string;
  }[];
};

export type StudyTool = {
  id: StudyToolId;
  category: StudyToolCategory;
  title: string;
  description: string;
  equation: string;
  assumptions: string;
  fields: Field[];
  controls?: StudyToolControl[];
  courseIds: string[];
};

export const studyTools: StudyTool[] = [
  {
    id: "dilution",
    category: "foundational",
    title: "Dilution",
    description:
      "Find the stock and diluent volumes for a target concentration.",
    equation: "C₁V₁ = C₂V₂; V₁ = C₂V₂/C₁",
    assumptions:
      "Uses the same concentration unit for stock and target and assumes additive volumes. The target cannot exceed the stock concentration.",
    fields: [
      {
        id: "stock",
        label: "Stock concentration (mM)",
        initial: "100",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "target",
        label: "Target concentration (mM)",
        initial: "2",
        minimum: 0,
      },
      {
        id: "volume",
        label: "Final volume (mL)",
        initial: "25",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
    courseIds: ["cell-biology", "general-chemistry-1", "bioreactors"],
  },
  {
    id: "buffer",
    category: "foundational",
    title: "Buffer pH",
    description:
      "Explore the Henderson–Hasselbalch concentration approximation.",
    equation: "pH = pKa + log₁₀([base]/[acid])",
    assumptions:
      "Assumes both conjugate forms are present and concentration ratios approximate activity ratios. Account for any strong acid or base reaction before entering the remaining concentrations.",
    fields: [
      { id: "pka", label: "pKa", initial: "7.2" },
      {
        id: "base",
        label: "Conjugate-base concentration (mM)",
        initial: "10",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "acid",
        label: "Conjugate-acid concentration (mM)",
        initial: "1",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
    courseIds: ["general-chemistry-2", "cell-biology"],
  },
  {
    id: "enzyme",
    category: "foundational",
    title: "Enzyme kinetics",
    description: "Calculate a rate in the simple Michaelis–Menten model.",
    equation: "v = Vmax[S]/(Km + [S])",
    assumptions:
      "Assumes initial-rate, steady-state Michaelis–Menten behavior, with no inhibitor or cooperativity. Km and substrate concentration use the same unit.",
    fields: [
      { id: "vmax", label: "Vmax (μM/min)", initial: "100", minimum: 0 },
      {
        id: "km",
        label: "Km (μM)",
        initial: "5",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "substrate",
        label: "Substrate concentration (μM)",
        initial: "10",
        minimum: 0,
      },
    ],
    courseIds: ["cell-biology", "biochemistry"],
  },
  {
    id: "rc",
    category: "foundational",
    title: "RC charging and discharging",
    description:
      "Compare voltage during charging with voltage and stored energy during discharge through the same resistor.",
    equation:
      "τ = RC; charging V/Vstep = 1 − exp(−t/τ); discharge V/V₀ = exp(−t/τ); E/E₀ = (V/V₀)²",
    assumptions:
      "One ideal capacitor starts at zero volts and charges toward a constant source voltage. A second, initially charged capacitor discharges through the same resistance with the source removed. With 100 kΩ and 10 μF, enter 0.693147 s. The discharging capacitor then retains about 50% of its initial voltage and 25% of its initial energy because stored energy is proportional to voltage squared.",
    fields: [
      {
        id: "resistance",
        label: "Resistance (kΩ)",
        initial: "100",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "capacitance",
        label: "Capacitance (μF)",
        initial: "10",
        minimum: 0,
        exclusiveMinimum: true,
      },
      { id: "time", label: "Time (s)", initial: "1", minimum: 0 },
    ],
    courseIds: ["circuits", "physics-em"],
  },
  {
    id: "diffusion",
    category: "foundational",
    title: "Diffusion timescale",
    description:
      "Compare a characteristic diffusion time with the ensemble time for a cloud to spread in free space along a line or across a plane.",
    equation: "tscale = L²/D; ⟨r²⟩ = 2dDt",
    assumptions:
      "Assumes free-space, isotropic diffusion with no advection, boundaries, or reactions. The characteristic time is L²/D; the RMS times set ⟨r²⟩ = 2dDt. They describe ensemble spreading, not first-passage or target-arrival times, which also depend on starting position and boundary conditions.",
    fields: [
      {
        id: "length",
        label: "Diffusion distance (μm)",
        initial: "100",
        minimum: 0,
      },
      {
        id: "diffusivity",
        label: "Diffusivity (m²/s)",
        initial: "1e-9",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
    courseIds: ["transport", "cell-biology"],
  },
  {
    id: "ohm",
    category: "foundational",
    title: "Ohm’s law",
    description: "Calculate current and dissipated power for a resistive load.",
    equation: "I = V/R; P = VI",
    assumptions:
      "Assumes a positive, constant ohmic resistance. The voltage sign sets the current direction; dissipated power is nonnegative.",
    fields: [
      { id: "voltage", label: "Voltage (V)", initial: "5" },
      {
        id: "resistance",
        label: "Resistance (kΩ)",
        initial: "10",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
    courseIds: ["circuits", "physics-em"],
  },
  {
    id: "crystal-diffraction",
    category: "foundational",
    title: "Cubic crystal diffraction",
    description:
      "Calculate cubic interplanar spacing and a first-order Bragg angle for a synthetic reflection.",
    equation: "dₕₖₗ = a/√(h² + k² + l²); 2d sin(θ) = λ; 2θ = 2asin[λ/(2d)]",
    assumptions:
      "Cubic, first-order toy model only. Lattice parameter and wavelength must use the same length unit (nm here); h, k and l are nonnegative integers and cannot all be zero. This is not phase identification, crystallographic refinement, an instrument procedure or a source of instrument settings.",
    fields: [
      {
        id: "a",
        label: "Cubic lattice parameter a (nm)",
        initial: "0.4",
        minimum: 0,
        exclusiveMinimum: true,
      },
      { id: "h", label: "Miller index h", initial: "1", minimum: 0 },
      { id: "k", label: "Miller index k", initial: "0", minimum: 0 },
      { id: "l", label: "Miller index l", initial: "0", minimum: 0 },
      {
        id: "wavelength",
        label: "Wavelength λ (nm)",
        initial: "0.154",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
    courseIds: ["materials-science"],
  },
  {
    id: "stream-balance",
    category: "foundational",
    title: "Reactive stream balance",
    description:
      "Close a steady synthetic reactor/separator balance for generic species A and B.",
    equation:
      "A in = FzA; B formed = X(A in); A out = A in − B formed; B product = R(B formed)",
    assumptions:
      "Steady synthetic arithmetic for exactly 1 mol A → 1 mol B, with no other reaction and no invented recycle, bypass or accumulation. Feed flow is total mol/h, zA is feed A mole fraction, X is fractional conversion of feed A and R is fractional recovery of formed B into product. B unrecovered is formed B minus product B. Closure residual is A in − A out − B formed. Missing data are not zero; this is not a plant recipe, operating target or safety assessment.",
    fields: [
      {
        id: "feed",
        label: "Total feed flow (mol/h)",
        initial: "100",
        minimum: 0,
      },
      {
        id: "feedFraction",
        label: "Feed A mole fraction",
        initial: "0.8",
        minimum: 0,
        maximum: 1,
      },
      {
        id: "conversion",
        label: "A conversion fraction",
        initial: "0.5",
        minimum: 0,
        maximum: 1,
      },
      {
        id: "recovery",
        label: "B recovery fraction",
        initial: "0.9",
        minimum: 0,
        maximum: 1,
      },
    ],
    courseIds: ["chemical-engineering-foundations"],
  },
  {
    id: "tolerance-stack",
    category: "foundational",
    title: "Tolerance stack",
    description:
      "Compare a three-term arithmetic worst-case stack with a conditional independent RSS model.",
    equation:
      "Nominal total = Σxᵢ; worst-case tolerance = Σtᵢ; conditional RSS = √(Σtᵢ²)",
    assumptions:
      "Adds three signed nominal dimensions in one declared linear direction; each symmetric tolerance is ±tᵢ. Worst case is the arithmetic sum. RSS is shown only after explicitly declaring independent variation; it is a conditional statistical model, not a guaranteed limit. This does not establish GD&T compliance, inspection acceptance, assembly conformity or design release.",
    fields: [
      { id: "x1", label: "Nominal dimension 1 (mm)", initial: "10" },
      { id: "x2", label: "Nominal dimension 2 (mm)", initial: "20" },
      { id: "x3", label: "Nominal dimension 3 (mm)", initial: "30" },
      {
        id: "t1",
        label: "Symmetric tolerance 1 (±mm)",
        initial: "0.1",
        minimum: 0,
      },
      {
        id: "t2",
        label: "Symmetric tolerance 2 (±mm)",
        initial: "0.2",
        minimum: 0,
      },
      {
        id: "t3",
        label: "Symmetric tolerance 3 (±mm)",
        initial: "0.3",
        minimum: 0,
      },
    ],
    controls: [
      {
        id: "variationModel",
        label: "RSS variation model",
        initial: "not-declared",
        options: [
          {
            value: "not-declared",
            label: "Independence not declared — omit RSS",
            resultNote:
              "RSS is omitted because independent variation has not been declared. The nominal total and worst-case sum do not require that statistical assumption.",
          },
          {
            value: "independent",
            label: "Declare independent variation for conditional RSS",
            resultNote:
              "RSS is conditional on the declared independent-variation model. Dependence or shared causes would require a different model; this arithmetic is not GD&T compliance or acceptance evidence.",
          },
        ],
      },
    ],
    courseIds: ["materials-engineering-fabrication"],
  },
  {
    id: "process-capability",
    category: "foundational",
    title: "Process capability indices",
    description:
      "Calculate Cp and Cpk only for an explicitly declared stable synthetic process.",
    equation: "Cp = (USL − LSL)/(6s); Cpk = min(USL − mean, mean − LSL)/(3s)",
    assumptions:
      "Uses the entered sample standard deviation s and consistent units. Cp/Cpk are omitted for unknown or unstable process states and require LSL < USL and s > 0 even for those states. A stable declaration does not prove normality, appropriate subgrouping/pooling, measurement adequacy or future performance. Arithmetic alone never means capable, accepted, conforming, validated or release-approved.",
    fields: [
      { id: "mean", label: "Sample mean", initial: "50" },
      {
        id: "sd",
        label: "Sample standard deviation s",
        initial: "2",
        minimum: 0,
        exclusiveMinimum: true,
      },
      { id: "lsl", label: "Lower specification limit (LSL)", initial: "40" },
      { id: "usl", label: "Upper specification limit (USL)", initial: "60" },
    ],
    controls: [
      {
        id: "processState",
        label: "Declared process state",
        initial: "unknown",
        options: [
          {
            value: "unknown",
            label: "Unknown — omit Cp and Cpk",
            resultNote:
              "Cp and Cpk are omitted because process stability is unknown. Establish stability with appropriate evidence before interpreting capability indices.",
          },
          {
            value: "unstable",
            label: "Unstable — omit Cp and Cpk",
            resultNote:
              "Cp and Cpk are omitted because the process is declared unstable. Investigate the process rather than interpreting capability indices.",
          },
          {
            value: "stable",
            label: "Stable — show arithmetic Cp and Cpk",
            resultNote:
              "Cp and Cpk are arithmetic for the declared stable state only. They do not establish capability, acceptance, validation or release approval.",
          },
        ],
      },
    ],
    courseIds: [
      "materials-engineering-fabrication",
      "chemical-process-design-scale-up",
    ],
  },
  {
    id: "habitat-ledger",
    category: "facilities-nuclear",
    title: "Habitat ledger",
    description:
      "Estimate daily light, equipment-energy and water accounting for a habitat model.",
    equation:
      "DLI = PPFD × hours × 3600/10⁶; energy = power × hours/1000; makeup = demand − recovered",
    assumptions:
      "Daily accounting only: other equipment runs for 24 hours, and reservoir endurance is reservoir volume divided by positive daily makeup. This is not crop yield, HVAC, nutrient prescription, or life-support certification. Recovery percentage is omitted at zero demand, and endurance is omitted at full recovery.",
    fields: [
      { id: "ppfd", label: "PPFD (μmol/m²/s)", initial: "200", minimum: 0 },
      {
        id: "photoperiod",
        label: "Photoperiod (h/day)",
        initial: "16",
        minimum: 0,
        maximum: 24,
      },
      {
        id: "lighting",
        label: "Lighting power (W)",
        initial: "120",
        minimum: 0,
      },
      {
        id: "other",
        label: "Other continuous equipment (W)",
        initial: "80",
        minimum: 0,
      },
      {
        id: "demand",
        label: "Water demand (L/day)",
        initial: "40",
        minimum: 0,
      },
      {
        id: "recovered",
        label: "Recovered water (L/day)",
        initial: "30",
        minimum: 0,
      },
      {
        id: "reservoir",
        label: "Reservoir volume (L)",
        initial: "120",
        minimum: 0,
      },
    ],
    courseIds: [
      "agriculture-construction-habitats",
      "biochemistry",
      "circuits",
    ],
  },
  {
    id: "habitat-outage",
    category: "facilities-nuclear",
    title: "Habitat outage budget",
    description:
      "Check whether a backup source can supply a constant electrical load throughout a synthetic outage.",
    equation:
      "Demand = load × time. Delivered energy = min(usable energy, load × time, power limit × time).",
    assumptions:
      "Use power and stored energy available at the load after reserves and losses. The demand is constant, partial service is allowed, and the store receives no recharge during the interval. These results cover electricity only.",
    fields: [
      { id: "load", label: "Critical load (kW)", initial: "0.35", minimum: 0 },
      { id: "hours", label: "Outage duration (h)", initial: "8", minimum: 0 },
      {
        id: "power",
        label: "Backup power limit (kW)",
        initial: "0.25",
        minimum: 0,
      },
      {
        id: "energy",
        label: "Usable stored energy (kWh)",
        initial: "3",
        minimum: 0,
      },
    ],
    courseIds: ["agriculture-construction-habitats", "circuits"],
  },
  {
    id: "workspace-overlap",
    category: "autonomous-labs",
    title: "Shared workspace timing",
    description:
      "Check whether two tasks reserve the same exclusive zone at overlapping times.",
    equation: "Overlap = max(0, min(end A, end B) − max(start A, start B)).",
    assumptions:
      "Both tasks use one exclusive zone in an invented 480-minute shift. Intervals include their start and exclude their end, so adjacent bookings can touch. Checklist completion and physical clearance require their own evidence.",
    fields: [
      {
        id: "startA",
        label: "Task A start (min)",
        initial: "60",
        minimum: 0,
        maximum: 480,
      },
      {
        id: "durationA",
        label: "Task A duration (min)",
        initial: "60",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 480,
      },
      {
        id: "startB",
        label: "Task B start (min)",
        initial: "105",
        minimum: 0,
        maximum: 480,
      },
      {
        id: "durationB",
        label: "Task B duration (min)",
        initial: "30",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 480,
      },
    ],
    courseIds: ["robotics", "agriculture-construction-habitats"],
  },
  {
    id: "water-storage-interval",
    category: "facilities-nuclear",
    title: "Water storage interval",
    description:
      "Account for an agricultural water withdrawal, a shortfall, and any water left for the next interval.",
    equation:
      "Available = opening stock + local supply + recovered supply. Delivered = min(available, demand).",
    assumptions:
      "Enter volumes in litres for one interval. Include only inflows available by the withdrawal. Assign later treatment or delivery to a later interval. The store can pass supply directly to demand. Its capacity limits what remains after withdrawal. Carry closing stock into the next interval.",
    fields: [
      { id: "opening", label: "Opening stock (L)", initial: "5", minimum: 0 },
      { id: "local", label: "Local supply (L)", initial: "2", minimum: 0 },
      {
        id: "recovery",
        label: "Recovered supply received (L)",
        initial: "4",
        minimum: 0,
      },
      {
        id: "demand",
        label: "Requested withdrawal (L)",
        initial: "9",
        minimum: 0,
      },
      {
        id: "capacity",
        label: "Storage capacity (L)",
        initial: "8",
        minimum: 0,
      },
    ],
    courseIds: [
      "agriculture-construction-habitats",
      "chemical-engineering-foundations",
    ],
  },
  {
    id: "storage-vs-generation-dispatch",
    category: "facilities-nuclear",
    title: "Storage vs generation & booking custody",
    description:
      "Compare cyclic generation and storage capacity across two intervals, then check whether an inert task fits spilled energy, half-open zone timing and custody handoff rules.",
    equation:
      "Carry = min(cap, max(0, open + gen1 − load1)); spill1 = max(0, open + gen1 − load1 − cap); overlap = max(0, min(endA, endB) − max(startA, startB)).",
    assumptions:
      "Two synthetic intervals with no storage losses, followed by a 480-minute exclusive zone check using half-open intervals [start, end). Two bookings that look compatible under separate crew shifts still conflict whenever their intervals overlap in the same exclusive zone. Custody requires an explicit acquire → release → human-review sequence; this is bookkeeping only and makes zero physical actuation, safety certification or sustainability claims.",
    fields: [
      {
        id: "opening",
        label: "Opening storage (kWh)",
        initial: "2",
        minimum: 0,
      },
      {
        id: "capacity",
        label: "Storage capacity (kWh)",
        initial: "4",
        minimum: 0,
      },
      {
        id: "gen1",
        label: "Interval 1 generation (kWh)",
        initial: "12",
        minimum: 0,
      },
      {
        id: "load1",
        label: "Interval 1 core load (kWh)",
        initial: "5",
        minimum: 0,
      },
      {
        id: "gen2",
        label: "Interval 2 generation (kWh)",
        initial: "1",
        minimum: 0,
      },
      {
        id: "load2",
        label: "Interval 2 core load (kWh)",
        initial: "7",
        minimum: 0,
      },
      {
        id: "inertEnergy",
        label: "Inert task energy (kWh)",
        initial: "3",
        minimum: 0,
      },
      {
        id: "inertStart",
        label: "Inert task start (min)",
        initial: "60",
        minimum: 0,
        maximum: 480,
      },
      {
        id: "inertDuration",
        label: "Inert task duration (min)",
        initial: "60",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 480,
      },
      {
        id: "zoneStart",
        label: "Existing zone booking start (min)",
        initial: "105",
        minimum: 0,
        maximum: 480,
      },
      {
        id: "zoneDuration",
        label: "Existing zone booking duration (min)",
        initial: "60",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 480,
      },
    ],
    controls: [
      {
        id: "custodySequence",
        label: "Custody handoff sequence",
        initial: "pending-human-review",
        options: [
          {
            value: "pending-human-review",
            label: "Acquire → release (human review pending)",
            resultNote:
              "Custody sequence is incomplete because human review has not been recorded. Bookkeeping release stays blocked (0); no physical actuation is authorized.",
          },
          {
            value: "acquire-without-release",
            label: "Acquire only (prior release missing)",
            resultNote:
              "Custody sequence is broken because the prior holder has not recorded release. Bookkeeping release stays blocked (0); no physical actuation is authorized.",
          },
          {
            value: "acquire-release-human-review",
            label: "Acquire → release → human review recorded",
            resultNote:
              "Custody sequence is complete for synthetic bookkeeping only. Release still requires non-negative spill margin and zero same-zone overlap, and never constitutes physical actuation or safety certification.",
          },
        ],
      },
    ],
    courseIds: ["agriculture-construction-habitats", "robotics"],
  },
  {
    id: "wlc-polymer-force",
    category: "regenerative",
    title: "Worm-like chain (WLC) force",
    description:
      "Compute Marko–Siggia entropic stretching force, thermal energy scale, and low-force spring stiffness for a semiflexible biopolymer.",
    equation:
      "F = (kBT/Lp)[1/(4(1 − z/Lc)²) − 1/4 + z/Lc]; keff = 3kBT/(2LpLc); b = 2Lp",
    assumptions:
      "Inextensible Marko–Siggia interpolation model requiring 0 ≤ z < Lc. Uses kB = 0.01380649 pN·nm/K. Excludes enthalpic backbone stretch, strand melting, salt-dependent electrostatic stiffening, and experimental force-spectroscopy calibration.",
    fields: [
      {
        id: "temperature",
        label: "Temperature T (K)",
        initial: "300",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 1000,
      },
      {
        id: "persistenceLength",
        label: "Persistence length Lp (nm)",
        initial: "50",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "contourLength",
        label: "Contour length Lc (nm)",
        initial: "1000",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "extension",
        label: "End-to-end extension z (nm)",
        initial: "500",
        minimum: 0,
      },
    ],
    courseIds: [
      "biophysics",
      "cellular-biomechanics",
      "statistical-quantum-physics",
    ],
  },
  {
    id: "nernst-ghk-membrane",
    category: "regenerative",
    title: "Nernst & GHK membrane potential",
    description:
      "Compare K⁺ and Na⁺ Nernst equilibrium potentials with the two-ion Goldman–Hodgkin–Katz steady-state membrane potential.",
    equation:
      "E_ion = (RT/F) ln([ion]_o/[ion]_i); V_m = (RT/F) ln(([K⁺]_o + (P_Na/P_K)[Na⁺]_o)/([K⁺]_i + (P_Na/P_K)[Na⁺]_i))",
    assumptions:
      "Monovalent constant-field teaching model for K⁺ and Na⁺ only; omits Cl⁻, divalent ions, electrogenic pump currents, and activity corrections. Synthetic biophysical calculation only — not clinical electrophysiology or drug dosing.",
    fields: [
      {
        id: "temperature",
        label: "Temperature T (K)",
        initial: "310.15",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 400,
      },
      {
        id: "kOut",
        label: "Extracellular [K⁺]o (mM)",
        initial: "5",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "kIn",
        label: "Intracellular [K⁺]i (mM)",
        initial: "140",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "naOut",
        label: "Extracellular [Na⁺]o (mM)",
        initial: "145",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "naIn",
        label: "Intracellular [Na⁺]i (mM)",
        initial: "12",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "pNaRatio",
        label: "Relative permeability PNa/PK",
        initial: "0.04",
        minimum: 0,
      },
    ],
    courseIds: ["biophysics", "physiology", "molecular-biology"],
  },
  {
    id: "dlvo-colloid-stability",
    category: "regenerative",
    title: "DLVO colloidal interaction potential",
    description:
      "Compare electrostatic double-layer repulsion and van der Waals attraction between identical synthetic nanoparticles in aqueous 1:1 electrolyte.",
    equation:
      "κ⁻¹ = 0.304/√I (nm); U_vdW = −A_H R/(12 h); U_el = 2πε₀ε_r R ψ₀² exp(−κh)",
    assumptions:
      "Derjaguin and linear Debye–Hückel aqueous 298.15 K (εr = 78.4) teaching model for identical spheres with h ≪ R and moderate surface potential. Omits steric PEG brushes, hydration forces, multivalent counterions, and protein corona effects. Teaching model only — not formulation stability, therapeutic delivery, or human-dosing guidance.",
    fields: [
      {
        id: "radius",
        label: "Particle radius R (nm)",
        initial: "50",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "separation",
        label: "Surface-to-surface separation h (nm)",
        initial: "2",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "ionicStrength",
        label: "1:1 electrolyte ionic strength I (M)",
        initial: "0.01",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "zetaPotential",
        label: "Surface / zeta potential ψ₀ (mV)",
        initial: "-30",
        minimum: -200,
        maximum: 200,
      },
      {
        id: "hamaker",
        label: "Hamaker constant AH (×10⁻²⁰ J)",
        initial: "1",
        minimum: 0,
      },
    ],
    courseIds: ["nanomedicine", "physical-chemistry", "biomaterials"],
  },
  {
    id: "scaffold-porosity-modulus",
    category: "regenerative",
    title: "Scaffold porosity, degradation & Darcy flow",
    description:
      "Estimate open-cell scaffold modulus scaling, first-order hydrolytic stiffness decay with parallel tissue sharing, and creeping-flow Darcy perfusion velocity.",
    equation:
      "E₀ = E_s(1 − φ)²; E_scaf(t) = E₀ exp(−k_d t); E_total = E_scaf(t) + E_tissue; v_D = k₀ ΔP/(μ L)",
    assumptions:
      "Open-cell Gibson–Ashby bending scaling (prefactor 1), first-order bulk stiffness decay, Voigt parallel tissue sharing, and creeping-flow Darcy perfusion. Half-life is omitted when kd = 0. Synthetic teaching model only — not an implant specification, fabrication protocol, or clinical performance claim.",
    fields: [
      {
        id: "solidModulus",
        label: "Solid strut modulus Es (MPa)",
        initial: "100",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "porosity",
        label: "Scaffold porosity φ (0 to <1)",
        initial: "0.8",
        minimum: 0,
        maximum: 0.999,
      },
      {
        id: "decayRate",
        label: "First-order degradation rate kd (1/day)",
        initial: "0.02",
        minimum: 0,
      },
      {
        id: "timeDays",
        label: "Elapsed degradation time t (days)",
        initial: "28",
        minimum: 0,
      },
      {
        id: "tissueModulus",
        label: "Ingrown tissue modulus Etissue (MPa)",
        initial: "1.5",
        minimum: 0,
      },
      {
        id: "permeability",
        label: "Darcy permeability k0 (×10⁻¹² m²)",
        initial: "5",
        minimum: 0,
      },
      {
        id: "pressureDrop",
        label: "Trans-scaffold pressure drop ΔP (Pa)",
        initial: "200",
        minimum: 0,
      },
      {
        id: "viscosity",
        label: "Fluid viscosity μ (mPa·s)",
        initial: "1",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "thickness",
        label: "Scaffold thickness L (mm)",
        initial: "2",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
    courseIds: ["biomaterials", "materials-science", "regenerative-medicine"],
  },
  {
    id: "reactor-six-factor",
    category: "facilities-nuclear",
    title: "Six-factor neutron multiplication",
    description:
      "Evaluate infinite and effective multiplication factors, reactivity in pcm and dollars, and prompt-critical margin for a synthetic lumped core.",
    equation:
      "k∞ = η f p ε; keff = k∞ P_F P_T; ρ = (keff − 1)/keff; ρ($) = ρ/βeff",
    assumptions:
      "Zero-dimensional lumped six-factor neutronics bookkeeping only; ignores spatial flux distribution, thermal-hydraulic feedback, xenon transients, and depletion. Synthetic teaching calculation only — never operational reactor physics, criticality safety analysis, or licensing evidence.",
    fields: [
      {
        id: "eta",
        label: "Reproduction factor η",
        initial: "1.65",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "f",
        label: "Thermal utilization f (0–1)",
        initial: "0.82",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 1,
      },
      {
        id: "p",
        label: "Resonance escape probability p (0–1)",
        initial: "0.88",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 1,
      },
      {
        id: "epsilon",
        label: "Fast fission factor ε (≥1)",
        initial: "1.03",
        minimum: 1,
      },
      {
        id: "pFast",
        label: "Fast non-leakage probability PF (0–1)",
        initial: "0.85",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 1,
      },
      {
        id: "pThermal",
        label: "Thermal non-leakage probability PT (0–1)",
        initial: "0.96",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 1,
      },
      {
        id: "betaEff",
        label: "Effective delayed neutron fraction βeff",
        initial: "0.0065",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 0.1,
      },
    ],
    courseIds: ["nuclear-engineering", "statistical-quantum-physics"],
  },
  {
    id: "gamma-shielding-attenuation",
    category: "facilities-nuclear",
    title: "Gamma attenuation & buildup",
    description:
      "Compare narrow-beam exponential attenuation with a buildup-adjusted synthetic transmission rate, half-value layer, and tenth-value layer.",
    equation:
      "I_uncoll = I₀ exp(−μx); I_buildup = B I₀ exp(−μx); HVL = ln(2)/μ; TVL = ln(10)/μ",
    assumptions:
      "Monoenergetic point-kernel teaching estimate using a user-supplied buildup factor B ≥ 1. Omits polyenergetic spectra, geometric 1/r² spreading, streaming gaps, and secondary radiation. Synthetic teaching calculation only — not radiation-protection engineering, dose compliance, or facility licensing.",
    fields: [
      {
        id: "initialRate",
        label: "Unshielded synthetic rate I₀ (units/h)",
        initial: "100",
        minimum: 0,
      },
      {
        id: "mu",
        label: "Linear attenuation coefficient μ (1/cm)",
        initial: "0.77",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "thickness",
        label: "Shield thickness x (cm)",
        initial: "3",
        minimum: 0,
      },
      {
        id: "buildup",
        label: "Declared buildup factor B (≥1)",
        initial: "1.5",
        minimum: 1,
      },
    ],
    courseIds: ["nuclear-engineering", "nuclear-thermal-hydraulics-materials"],
  },
  {
    id: "carnot-rankine-cycle",
    category: "facilities-nuclear",
    title: "Carnot limit & cycle entropy balance",
    description:
      "Compare the reversible Carnot ceiling against an irreversible heat-engine cycle, tracking net power, rejected heat, and entropy generation.",
    equation:
      "η_Carnot = 1 − T_C/T_H; η_actual = f_rev η_Carnot; Ẇ_net = η_actual Q̇_H; Ṡ_gen = Q̇_C/T_C − Q̇_H/T_H",
    assumptions:
      "Steady closed cycle operating between constant hot and cold reservoir temperatures with TC < TH. Real Rankine and Brayton plants also incur finite heat-exchanger pinch differences, turbomachinery losses, and parasitic loads. Teaching energy balance only.",
    fields: [
      {
        id: "tHot",
        label: "Hot reservoir temperature TH (K)",
        initial: "900",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "tCold",
        label: "Cold sink temperature TC (K)",
        initial: "300",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "qHot",
        label: "Heat input rate Q̇H (kW)",
        initial: "1000",
        minimum: 0,
      },
      {
        id: "fractionCarnot",
        label: "Fraction of Carnot efficiency (0–1)",
        initial: "0.6",
        minimum: 0,
        maximum: 1,
      },
    ],
    courseIds: [
      "thermodynamics",
      "power-systems-lab-energy",
      "heat-mass-transfer",
    ],
  },
  {
    id: "pipe-reynolds-darcy",
    category: "facilities-nuclear",
    title: "Pipe Reynolds & Darcy–Weisbach drop",
    description:
      "Evaluate pipe Reynolds number, laminar vs declared turbulent Darcy–Weisbach pressure drop, volumetric flow, hydraulic power, and Péclet number.",
    equation: "Re = ρvD/μ; ΔP = f_D(L/D)(ρv²/2); Q = (πD²/4)v; Pe = vD/D_m",
    assumptions:
      "Steady incompressible Newtonian flow in a straight circular pipe without minor fitting losses, elevation head, or pump efficiency losses. Uses exact laminar fD = 64/Re for 0 < Re < 2300 and the declared turbulent fD for Re ≥ 2300. Teaching calculation only — not piping-code sizing or pressure-system authorization.",
    fields: [
      {
        id: "density",
        label: "Fluid density ρ (kg/m³)",
        initial: "1000",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "velocity",
        label: "Mean flow velocity v (m/s)",
        initial: "0.5",
        minimum: 0,
      },
      {
        id: "diameter",
        label: "Pipe inner diameter D (mm)",
        initial: "10",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "viscosity",
        label: "Dynamic viscosity μ (mPa·s)",
        initial: "1",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "length",
        label: "Pipe length L (m)",
        initial: "5",
        minimum: 0,
      },
      {
        id: "frictionFactor",
        label: "Declared turbulent Darcy fD (Re ≥ 2300)",
        initial: "0.03",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "diffusivity",
        label: "Solute diffusivity Dm (m²/s)",
        initial: "1e-9",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
    courseIds: ["fluid-mechanics", "heat-mass-transfer", "bioreactors"],
  },
  {
    id: "beam-bending-deflection",
    category: "facilities-nuclear",
    title: "Beam bending stress & deflection",
    description:
      "Calculate second moment of area, maximum bending stress, deflection, and elastic yield margin for a rectangular beam under a point load.",
    equation:
      "I = bh³/12; σ_max = M_max(h/2)/I; simply supported: M = PL/4, δ = PL³/(48EI); cantilever: M = PL, δ = PL³/(3EI)",
    assumptions:
      "Euler–Bernoulli linear-elastic small-deflection bending of a prismatic solid rectangular beam; neglects beam self-weight, transverse shear deformation, buckling, stress concentrations, and building-code load factors. Span-to-deflection and yield ratios are omitted at zero load. Teaching model only — not structural certification.",
    fields: [
      {
        id: "load",
        label: "Point load P (N)",
        initial: "1000",
        minimum: 0,
      },
      {
        id: "span",
        label: "Beam span L (m)",
        initial: "2",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "width",
        label: "Section width b (mm)",
        initial: "50",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "height",
        label: "Section depth h (mm)",
        initial: "100",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "modulus",
        label: "Elastic modulus E (GPa)",
        initial: "200",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "yieldStrength",
        label: "Yield strength σy (MPa)",
        initial: "250",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
    controls: [
      {
        id: "supportType",
        label: "Support & loading boundary",
        initial: "simply-supported",
        options: [
          {
            value: "simply-supported",
            label: "Simply supported (midspan point load)",
            resultNote:
              "Midspan point load on pin-roller supports: Mmax = PL/4 and δmax = PL³/(48EI). Synthetic elastic check only; not a building-code calculation.",
          },
          {
            value: "cantilever",
            label: "Cantilever (tip point load)",
            resultNote:
              "Tip point load on a fixed-free cantilever: Mmax = PL and δmax = PL³/(3EI) (4× moment and 16× deflection compared with midspan simple support). Synthetic elastic check only.",
          },
        ],
      },
    ],
    courseIds: [
      "statics",
      "mechanics-of-materials",
      "construction-engineering",
      "structural-design-site-systems",
    ],
  },
  {
    id: "second-order-control-response",
    category: "autonomous-labs",
    title: "Second-order step & frequency response",
    description:
      "Compute damped oscillation frequency, percent overshoot, peak time, 2% settling estimate, and resonant peak for a canonical second-order system.",
    equation:
      "G(s) = ωn²/(s² + 2ζωns + ωn²); ωd = ωn√(1 − ζ²); %OS = 100 exp(−πζ/√(1 − ζ²)); ts ≈ 4/(ζωn)",
    assumptions:
      "Unit-DC-gain LTI second-order plant with no finite zeros, transport delay, actuator saturation, or sampling aliasing. For ζ ≥ 1, overshoot is 0% and settling uses the slower real pole σdom = ωn(ζ − √(ζ² − 1)). Resonant peak Mr is shown only for ζ < 1/√2. Teaching model only — not closed-loop hardware commissioning.",
    fields: [
      {
        id: "omegaN",
        label: "Natural frequency ωn (rad/s)",
        initial: "10",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "zeta",
        label: "Damping ratio ζ",
        initial: "0.5",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 10,
      },
    ],
    courseIds: [
      "signals-and-systems",
      "feedback-control",
      "robotics-mechatronics",
      "signals-control",
    ],
  },
  {
    id: "adc-quantization-nyquist",
    category: "autonomous-labs",
    title: "ADC quantization, Nyquist & RC settling",
    description:
      "Calculate ideal LSB step size, RMS quantization noise, sinusoidal SQNR, Nyquist oversampling ratio, and half-LSB sample-and-hold RC settling time.",
    equation:
      "Δ = V_FS/2^N; v_q,rms = Δ/√12; SQNR = 6.0206N + 1.7609 dB; t_1/2LSB = τ(N + 1)ln(2)",
    assumptions:
      "Ideal uniform N-bit quantizer (integer 1–24) with full-scale sinusoid and uncorrelated quantization noise; excludes thermal noise, INL/DNL, aperture jitter, and anti-aliasing filter roll-off. A Nyquist ratio below 1 indicates aliasing of frequencies above fs/2. Teaching model only — not an instrument calibration certificate.",
    fields: [
      {
        id: "bits",
        label: "ADC resolution N (bits)",
        initial: "12",
        minimum: 1,
        maximum: 24,
      },
      {
        id: "fullScaleV",
        label: "Full-scale voltage range VFS (V)",
        initial: "3.3",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "sampleRateHz",
        label: "Sampling frequency fs (Hz)",
        initial: "10000",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "maxSignalHz",
        label: "Highest signal frequency fmax (Hz)",
        initial: "1000",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "sourceTauUs",
        label: "Sample-and-hold RC constant τ (μs)",
        initial: "0.5",
        minimum: 0,
      },
    ],
    courseIds: [
      "embedded-systems",
      "instrumentation-and-sensors",
      "computer-architecture-embedded-systems",
      "autonomous-labs-automation",
    ],
  },
];

export function studyToolsForCourse(courseId: string): StudyTool[] {
  return studyTools.filter((tool) => tool.courseIds.includes(courseId));
}

export type StudyToolResult = {
  label: string;
  value: number;
  unit: string;
}[];

export function calculateStudyTool(
  tool: StudyTool,
  input: Record<string, string>,
): StudyToolResult {
  const values: Record<string, number> = {};
  for (const field of tool.fields) {
    const raw = input[field.id]?.trim();
    const value = Number(raw);
    if (!raw || !Number.isFinite(value)) {
      throw new Error(`Enter a finite number for ${field.label}.`);
    }
    if (
      field.minimum !== undefined &&
      (field.exclusiveMinimum ? value <= field.minimum : value < field.minimum)
    ) {
      throw new Error(
        `${field.label} must be ${field.exclusiveMinimum ? "greater than" : "at least"} ${field.minimum}.`,
      );
    }
    if (field.maximum !== undefined && value > field.maximum) {
      throw new Error(`${field.label} must be at most ${field.maximum}.`);
    }
    values[field.id] = value;
  }
  let result: StudyToolResult;
  switch (tool.id) {
    case "dilution": {
      if (values.target > values.stock)
        throw new Error(
          "The target concentration cannot exceed the stock concentration by dilution.",
        );
      const stockVolume = (values.target / values.stock) * values.volume;
      result = [
        { label: "Stock volume", value: stockVolume, unit: "mL" },
        {
          label: "Diluent volume",
          value: values.volume - stockVolume,
          unit: "mL",
        },
      ];
      break;
    }
    case "buffer":
      result = [
        {
          label: "Approximate pH",
          value: values.pka + Math.log10(values.base) - Math.log10(values.acid),
          unit: "",
        },
      ];
      break;
    case "enzyme": {
      const ratio = values.substrate / values.km;
      const fraction =
        values.substrate >= values.km
          ? 1 / (1 + values.km / values.substrate)
          : ratio / (1 + ratio);
      result = [
        {
          label: "Initial rate",
          value: values.vmax * fraction,
          unit: "μM/min",
        },
        { label: "Fraction of Vmax", value: fraction * 100, unit: "%" },
      ];
      break;
    }
    case "rc": {
      const tau = values.resistance * values.capacitance * 1e-3;
      if (!Number.isFinite(tau) || tau <= 0)
        throw new Error(
          "These inputs exceed the calculator’s numeric range. Use smaller or larger values.",
        );
      const elapsed = values.time / tau;
      const remaining = Math.exp(-elapsed);
      result = [
        { label: "Time constant", value: tau, unit: "s" },
        {
          label: "Voltage step reached",
          value: -Math.expm1(-elapsed) * 100,
          unit: "%",
        },
        {
          label: "Initial voltage remaining during discharge",
          value: remaining * 100,
          unit: "%",
        },
        {
          label: "Initial energy remaining during discharge",
          value: remaining ** 2 * 100,
          unit: "%",
        },
      ];
      break;
    }
    case "diffusion": {
      const scale = (values.length * 1e-6) ** 2 / values.diffusivity;
      result = [
        { label: "Characteristic diffusion time", value: scale, unit: "s" },
        {
          label: "Time to RMS distance on a line",
          value: scale / 2,
          unit: "s",
        },
        {
          label: "Time to RMS distance in a plane",
          value: scale / 4,
          unit: "s",
        },
      ];
      break;
    }
    case "ohm": {
      const current = values.voltage / values.resistance;
      result = [
        { label: "Current", value: current, unit: "mA" },
        {
          label: "Dissipated power",
          value: values.voltage * current,
          unit: "mW",
        },
      ];
      break;
    }
    case "crystal-diffraction": {
      for (const index of ["h", "k", "l"] as const) {
        if (!Number.isInteger(values[index]))
          throw new Error(
            `${tool.fields.find((field) => field.id === index)!.label} must be an integer.`,
          );
      }
      if (values.h === 0 && values.k === 0 && values.l === 0)
        throw new Error("Miller indices h, k and l cannot all be zero.");
      const norm = Math.hypot(values.h, values.k, values.l);
      const spacing = values.a / norm;
      if (!Number.isFinite(norm) || !Number.isFinite(spacing) || spacing <= 0)
        throw new Error(
          "These inputs exceed the calculator’s numeric range. Use smaller or larger values.",
        );
      const scaledWavelength = values.wavelength / spacing;
      if (!Number.isFinite(scaledWavelength) || scaledWavelength > 2)
        throw new Error(
          "Wavelength cannot exceed 2d for a first-order Bragg reflection.",
        );
      const theta = Math.asin(scaledWavelength / 2) * (180 / Math.PI);
      result = [
        { label: "Cubic interplanar spacing d", value: spacing, unit: "nm" },
        { label: "Bragg angle θ", value: theta, unit: "°" },
        { label: "Diffraction angle 2θ", value: 2 * theta, unit: "°" },
      ];
      break;
    }
    case "stream-balance": {
      const aIn = values.feed * values.feedFraction;
      const bFormed = aIn * values.conversion;
      const aOut = aIn - bFormed;
      const bProduct = bFormed * values.recovery;
      result = [
        { label: "A in", value: aIn, unit: "mol/h" },
        { label: "A out", value: aOut, unit: "mol/h" },
        { label: "B formed", value: bFormed, unit: "mol/h" },
        { label: "B product", value: bProduct, unit: "mol/h" },
        {
          label: "B unrecovered",
          value: bFormed - bProduct,
          unit: "mol/h",
        },
        {
          label: "A balance closure residual",
          value: aIn - aOut - bFormed,
          unit: "mol/h",
        },
      ];
      break;
    }
    case "tolerance-stack": {
      const model = input.variationModel ?? "not-declared";
      if (!["not-declared", "independent"].includes(model))
        throw new Error("Select a declared RSS variation model.");
      result = [
        {
          label: "Nominal total",
          value: values.x1 + values.x2 + values.x3,
          unit: "mm",
        },
        {
          label: "Worst-case tolerance (±)",
          value: values.t1 + values.t2 + values.t3,
          unit: "mm",
        },
      ];
      if (model === "independent")
        result.push({
          label: "Conditional independent RSS tolerance (±)",
          value: Math.hypot(values.t1, values.t2, values.t3),
          unit: "mm",
        });
      break;
    }
    case "process-capability": {
      const state = input.processState ?? "unknown";
      if (!["unknown", "unstable", "stable"].includes(state))
        throw new Error("Select a declared process state.");
      if (values.lsl >= values.usl)
        throw new Error("Lower specification limit must be less than USL.");
      result = [];
      if (state === "stable") {
        const width = values.usl - values.lsl;
        const upperDistance = values.usl - values.mean;
        const lowerDistance = values.mean - values.lsl;
        const cpDenominator = 6 * values.sd;
        const cpkDenominator = 3 * values.sd;
        if (
          ![width, upperDistance, lowerDistance].every(Number.isFinite) ||
          !Number.isFinite(cpDenominator) ||
          !Number.isFinite(cpkDenominator) ||
          cpDenominator <= 0 ||
          cpkDenominator <= 0
        )
          throw new Error(
            "These inputs exceed the calculator’s numeric range. Use smaller or larger values.",
          );
        const cp = width / cpDenominator;
        const cpk = Math.min(upperDistance, lowerDistance) / cpkDenominator;
        result = [
          { label: "Cp (declared stable process)", value: cp, unit: "" },
          { label: "Cpk (declared stable process)", value: cpk, unit: "" },
        ];
      }
      break;
    }
    case "storage-vs-generation-dispatch": {
      const custody = input.custodySequence ?? "pending-human-review";
      if (
        ![
          "pending-human-review",
          "acquire-without-release",
          "acquire-release-human-review",
        ].includes(custody)
      ) {
        throw new Error("Select a declared custody handoff sequence.");
      }
      if (values.opening > values.capacity) {
        throw new Error("Opening storage cannot exceed storage capacity.");
      }
      const inertEnd = values.inertStart + values.inertDuration;
      const zoneEnd = values.zoneStart + values.zoneDuration;
      if (Math.max(inertEnd, zoneEnd) > 480) {
        throw new Error(
          "Both zone bookings must finish within the 480-minute shift.",
        );
      }
      const available1 = values.opening + values.gen1;
      const delivered1 = Math.min(available1, values.load1);
      const rawUnmet1 = values.load1 - delivered1;
      const unmet1 = rawUnmet1 <= 1e-12 * values.load1 ? 0 : rawUnmet1;
      const post1 = available1 - delivered1;
      const stored1 = Math.min(post1, values.capacity);
      const spilled1 = post1 - stored1;

      const available2 = stored1 + values.gen2;
      const delivered2 = Math.min(available2, values.load2);
      const rawUnmet2 = values.load2 - delivered2;
      const unmet2 = rawUnmet2 <= 1e-12 * values.load2 ? 0 : rawUnmet2;
      const post2 = available2 - delivered2;
      const closing = Math.min(post2, values.capacity);
      const spilled2 = post2 - closing;

      const rawSpillMargin = spilled1 - values.inertEnergy;
      const spillMargin =
        Math.abs(rawSpillMargin) <=
        1e-12 * Math.max(1, spilled1, values.inertEnergy)
          ? 0
          : rawSpillMargin;
      const overlap = Math.max(
        0,
        Math.min(inertEnd, zoneEnd) -
          Math.max(values.inertStart, values.zoneStart),
      );
      const custodyPass = custody === "acquire-release-human-review" ? 1 : 0;
      const inertSpillFit = spillMargin >= 0 ? 1 : 0;
      const releaseAdmissible =
        inertSpillFit === 1 && overlap === 0 && custodyPass === 1 ? 1 : 0;

      result = [
        { label: "Interval 1 unmet load", value: unmet1, unit: "kWh" },
        { label: "Interval 1 carry into storage", value: stored1, unit: "kWh" },
        { label: "Interval 1 spilled energy", value: spilled1, unit: "kWh" },
        { label: "Interval 2 delivered load", value: delivered2, unit: "kWh" },
        { label: "Interval 2 unmet load", value: unmet2, unit: "kWh" },
        { label: "Interval 2 closing storage", value: closing, unit: "kWh" },
        { label: "Interval 2 spilled energy", value: spilled2, unit: "kWh" },
        { label: "Inert task spill margin", value: spillMargin, unit: "kWh" },
        { label: "Same-zone booking overlap", value: overlap, unit: "min" },
        {
          label: "Custody sequence complete (1=yes, 0=no)",
          value: custodyPass,
          unit: "",
        },
        {
          label: "Bookkeeping release admissible (1=yes, 0=no)",
          value: releaseAdmissible,
          unit: "",
        },
      ];
      break;
    }
    case "water-storage-interval": {
      if (values.opening > values.capacity)
        throw new Error("Opening stock cannot exceed storage capacity.");
      const supply = values.local + values.recovery;
      const available = values.opening + supply;
      const delivered = Math.min(available, values.demand);
      const remaining = available - delivered;
      const closing = Math.min(remaining, values.capacity);
      const shortfall = values.demand - delivered;
      // Match the habitat ledger's relative tolerance for floating-point shortfalls.
      const unmet = shortfall <= 1e-12 * values.demand ? 0 : shortfall;
      result = [
        { label: "Delivered withdrawal", value: delivered, unit: "L" },
        { label: "Unmet withdrawal", value: unmet, unit: "L" },
        { label: "Overflow", value: remaining - closing, unit: "L" },
        { label: "Closing stock", value: closing, unit: "L" },
      ];
      break;
    }
    case "workspace-overlap": {
      const endA = values.startA + values.durationA;
      const endB = values.startB + values.durationB;
      if (Math.max(endA, endB) > 480) {
        throw new Error("Both tasks must finish within the 480-minute shift.");
      }
      result = [
        { label: "Task A ends", value: endA, unit: "min" },
        { label: "Task B ends", value: endB, unit: "min" },
        {
          label: "Same-zone overlap",
          value: Math.max(
            0,
            Math.min(endA, endB) - Math.max(values.startA, values.startB),
          ),
          unit: "min",
        },
      ];
      break;
    }
    case "habitat-outage": {
      const demand = values.load * values.hours;
      const deliverablePower = Math.min(values.load, values.power);
      const delivered = Math.min(
        values.energy,
        deliverablePower * values.hours,
      );
      result = [
        { label: "Energy required", value: demand, unit: "kWh" },
        { label: "Energy delivered", value: delivered, unit: "kWh" },
        { label: "Unserved energy", value: demand - delivered, unit: "kWh" },
        {
          label: "Stored energy remaining",
          value: values.energy - delivered,
          unit: "kWh",
        },
      ];
      break;
    }
    case "habitat-ledger": {
      if (values.recovered > values.demand)
        throw new Error("Recovered water cannot exceed water demand.");
      const makeup = values.demand - values.recovered;
      const lightingEnergy = (values.lighting * values.photoperiod) / 1000;
      const otherEnergy = (values.other * 24) / 1000;
      result = [
        {
          label: "Daily light integral (DLI)",
          value: (values.ppfd * values.photoperiod * 3600) / 1e6,
          unit: "mol/m²/day",
        },
        { label: "Lighting energy", value: lightingEnergy, unit: "kWh/day" },
        {
          label: "Total equipment energy",
          value: lightingEnergy + otherEnergy,
          unit: "kWh/day",
        },
        { label: "Water makeup", value: makeup, unit: "L/day" },
      ];
      if (values.demand > 0)
        result.push({
          label: "Water recovery",
          value: (values.recovered / values.demand) * 100,
          unit: "%",
        });
      if (makeup > 0)
        result.push({
          label: "Reservoir endurance",
          value: values.reservoir / makeup,
          unit: "days",
        });
      break;
    }
    case "wlc-polymer-force": {
      if (values.extension >= values.contourLength) {
        throw new Error(
          "Extension z must be strictly less than contour length Lc in the inextensible WLC model.",
        );
      }
      const kbt = 0.01380649 * values.temperature;
      const x = values.extension / values.contourLength;
      const oneMinusX = 1 - x;
      const force =
        (kbt / values.persistenceLength) *
        (1 / (4 * oneMinusX * oneMinusX) - 0.25 + x);
      const kEff =
        (3 * kbt) / (2 * values.persistenceLength * values.contourLength);
      result = [
        { label: "Thermal energy scale kBT", value: kbt, unit: "pN·nm" },
        { label: "Fractional extension z/Lc", value: x, unit: "" },
        { label: "Entropic stretching force F", value: force, unit: "pN" },
        {
          label: "Low-force entropic stiffness keff",
          value: kEff,
          unit: "pN/nm",
        },
        {
          label: "Kuhn length b",
          value: 2 * values.persistenceLength,
          unit: "nm",
        },
      ];
      break;
    }
    case "nernst-ghk-membrane": {
      const rtOverF = (8.314462618 * values.temperature * 1000) / 96485.33212;
      const eK = rtOverF * Math.log(values.kOut / values.kIn);
      const eNa = rtOverF * Math.log(values.naOut / values.naIn);
      const vGhk =
        rtOverF *
        Math.log(
          (values.kOut + values.pNaRatio * values.naOut) /
            (values.kIn + values.pNaRatio * values.naIn),
        );
      result = [
        { label: "Thermal voltage scale RT/F", value: rtOverF, unit: "mV" },
        { label: "Potassium Nernst potential EK", value: eK, unit: "mV" },
        { label: "Sodium Nernst potential ENa", value: eNa, unit: "mV" },
        {
          label: "GHK steady-state membrane potential Vm",
          value: vGhk,
          unit: "mV",
        },
      ];
      break;
    }
    case "dlvo-colloid-stability": {
      const kbtJ = 1.380649e-23 * 298.15;
      const eps0 = 8.8541878128e-12;
      const epsR = 78.4;
      const debyeNm = 0.304 / Math.sqrt(values.ionicStrength);
      const radiusM = values.radius * 1e-9;
      const psiV = values.zetaPotential * 1e-3;
      const uElKbt =
        (2 *
          Math.PI *
          eps0 *
          epsR *
          radiusM *
          psiV *
          psiV *
          Math.exp(-values.separation / debyeNm)) /
        kbtJ;
      const uVdwKbt =
        (-values.hamaker * 1e-20 * values.radius) /
        (12 * values.separation * kbtJ);
      result = [
        { label: "Aqueous Debye length κ⁻¹", value: debyeNm, unit: "nm" },
        {
          label: "Electrostatic repulsion Uel",
          value: uElKbt,
          unit: "kBT",
        },
        {
          label: "van der Waals attraction UvdW",
          value: uVdwKbt,
          unit: "kBT",
        },
        {
          label: "Net DLVO potential Unet",
          value: uElKbt + uVdwKbt,
          unit: "kBT",
        },
      ];
      break;
    }
    case "scaffold-porosity-modulus": {
      if (values.porosity >= 1) {
        throw new Error("Scaffold porosity φ must be strictly less than 1.");
      }
      const e0 = values.solidModulus * (1 - values.porosity) ** 2;
      const eScaf = e0 * Math.exp(-values.decayRate * values.timeDays);
      const eTotal = eScaf + values.tissueModulus;
      const darcyVelocityMmS =
        ((values.permeability * 1e-12 * values.pressureDrop) /
          (values.viscosity * 1e-3 * values.thickness * 1e-3)) *
        1e3;
      result = [
        { label: "Initial scaffold modulus E0", value: e0, unit: "MPa" },
        {
          label: "Degraded scaffold modulus Escaf(t)",
          value: eScaf,
          unit: "MPa",
        },
        {
          label: "Parallel composite modulus Etotal",
          value: eTotal,
          unit: "MPa",
        },
        {
          label: "Darcy superficial velocity vD",
          value: darcyVelocityMmS,
          unit: "mm/s",
        },
      ];
      if (values.decayRate > 0) {
        result.push({
          label: "Scaffold modulus half-life",
          value: Math.LN2 / values.decayRate,
          unit: "days",
        });
      }
      break;
    }
    case "reactor-six-factor": {
      const kInf = values.eta * values.f * values.p * values.epsilon;
      const kEff = kInf * values.pFast * values.pThermal;
      const rho = (kEff - 1) / kEff;
      const rhoPcm = rho * 1e5;
      const rhoDollars = rho / values.betaEff;
      const promptMarginPcm = (values.betaEff - rho) * 1e5;
      result = [
        { label: "Infinite multiplication factor k∞", value: kInf, unit: "" },
        {
          label: "Effective multiplication factor keff",
          value: kEff,
          unit: "",
        },
        { label: "Reactivity ρ", value: rhoPcm, unit: "pcm" },
        { label: "Reactivity in dollars ρ/βeff", value: rhoDollars, unit: "$" },
        {
          label: "Prompt-critical margin βeff − ρ",
          value: promptMarginPcm,
          unit: "pcm",
        },
      ];
      break;
    }
    case "gamma-shielding-attenuation": {
      const mfp = values.mu * values.thickness;
      const hvl = Math.LN2 / values.mu;
      const tvl = Math.LN10 / values.mu;
      const uncollided = values.initialRate * Math.exp(-mfp);
      const buildupAdjusted = values.buildup * uncollided;
      const transmissionPct = values.buildup * Math.exp(-mfp) * 100;
      result = [
        { label: "Optical thickness μx", value: mfp, unit: "mfp" },
        { label: "Half-value layer (HVL)", value: hvl, unit: "cm" },
        { label: "Tenth-value layer (TVL)", value: tvl, unit: "cm" },
        {
          label: "Uncollided rate Iuncoll",
          value: uncollided,
          unit: "units/h",
        },
        {
          label: "Buildup-adjusted rate Ibuildup",
          value: buildupAdjusted,
          unit: "units/h",
        },
        {
          label: "Buildup-adjusted transmission",
          value: transmissionPct,
          unit: "%",
        },
      ];
      break;
    }
    case "carnot-rankine-cycle": {
      if (values.tCold >= values.tHot) {
        throw new Error(
          "Cold sink temperature TC must be strictly less than hot reservoir temperature TH.",
        );
      }
      const etaCarnot = 1 - values.tCold / values.tHot;
      const etaActual = values.fractionCarnot * etaCarnot;
      const wNet = etaActual * values.qHot;
      const qCold = values.qHot - wNet;
      const rawSGen = qCold / values.tCold - values.qHot / values.tHot;
      const sGen =
        Math.abs(rawSGen) <= 1e-12 * Math.max(1, values.qHot / values.tCold)
          ? 0
          : rawSGen;
      result = [
        {
          label: "Carnot efficiency ceiling",
          value: etaCarnot * 100,
          unit: "%",
        },
        {
          label: "Actual cycle thermal efficiency",
          value: etaActual * 100,
          unit: "%",
        },
        { label: "Net mechanical power output Ẇnet", value: wNet, unit: "kW" },
        { label: "Heat rejection rate Q̇C", value: qCold, unit: "kW" },
        { label: "Entropy generation rate Ṡgen", value: sGen, unit: "kW/K" },
      ];
      break;
    }
    case "pipe-reynolds-darcy": {
      const dMeters = values.diameter * 1e-3;
      const muPaS = values.viscosity * 1e-3;
      const re = (values.density * values.velocity * dMeters) / muPaS;
      const effectiveFd =
        re === 0 ? 0 : re < 2300 ? 64 / re : values.frictionFactor;
      const deltaP =
        effectiveFd *
        (values.length / dMeters) *
        0.5 *
        values.density *
        values.velocity ** 2;
      const flowM3S = Math.PI * dMeters * dMeters * 0.25 * values.velocity;
      const flowLMin = flowM3S * 60000;
      const hydraulicPower = deltaP * flowM3S;
      const peclet = (values.velocity * dMeters) / values.diffusivity;
      result = [
        { label: "Reynolds number Re", value: re, unit: "" },
        {
          label: "Applied Darcy friction factor fD",
          value: effectiveFd,
          unit: "",
        },
        { label: "Darcy–Weisbach pressure drop ΔP", value: deltaP, unit: "Pa" },
        { label: "Volumetric flow rate Q", value: flowLMin, unit: "L/min" },
        {
          label: "Ideal hydraulic power Phyd",
          value: hydraulicPower,
          unit: "W",
        },
        { label: "Mass-transfer Péclet number Pe", value: peclet, unit: "" },
      ];
      break;
    }
    case "beam-bending-deflection": {
      const supportType = input.supportType ?? "simply-supported";
      if (!["simply-supported", "cantilever"].includes(supportType)) {
        throw new Error("Select a declared beam support boundary.");
      }
      const bM = values.width * 1e-3;
      const hM = values.height * 1e-3;
      const momentOfInertia = (bM * hM ** 3) / 12;
      const mMax =
        supportType === "cantilever"
          ? values.load * values.span
          : (values.load * values.span) / 4;
      const sigmaMaxMpa = (mMax * (hM / 2)) / momentOfInertia / 1e6;
      const ePa = values.modulus * 1e9;
      const deltaM =
        supportType === "cantilever"
          ? (values.load * values.span ** 3) / (3 * ePa * momentOfInertia)
          : (values.load * values.span ** 3) / (48 * ePa * momentOfInertia);
      result = [
        {
          label: "Second moment of area I",
          value: momentOfInertia * 1e8,
          unit: "cm⁴",
        },
        { label: "Maximum bending moment Mmax", value: mMax, unit: "N·m" },
        {
          label: "Maximum bending stress σmax",
          value: sigmaMaxMpa,
          unit: "MPa",
        },
        { label: "Maximum deflection δmax", value: deltaM * 1e3, unit: "mm" },
      ];
      if (deltaM > 0) {
        result.push({
          label: "Span-to-deflection ratio L/δmax",
          value: values.span / deltaM,
          unit: "",
        });
      }
      if (sigmaMaxMpa > 0) {
        result.push({
          label: "Elastic yield factor σy/σmax",
          value: values.yieldStrength / sigmaMaxMpa,
          unit: "",
        });
      }
      break;
    }
    case "second-order-control-response": {
      if (values.zeta < 1) {
        const root = Math.sqrt(1 - values.zeta * values.zeta);
        const omegaD = values.omegaN * root;
        const percentOs = 100 * Math.exp((-Math.PI * values.zeta) / root);
        const tp = Math.PI / omegaD;
        const ts = 4 / (values.zeta * values.omegaN);
        result = [
          { label: "Damped frequency ωd", value: omegaD, unit: "rad/s" },
          { label: "Percent overshoot (%OS)", value: percentOs, unit: "%" },
          { label: "Peak time tp", value: tp, unit: "s" },
          { label: "2% settling estimate ts", value: ts, unit: "s" },
        ];
        if (values.zeta < Math.SQRT1_2) {
          result.push({
            label: "Resonant peak magnitude Mr",
            value: 1 / (2 * values.zeta * root),
            unit: "",
          });
        }
      } else {
        const sigmaDom =
          values.omegaN *
          (values.zeta - Math.sqrt(Math.max(0, values.zeta * values.zeta - 1)));
        result = [
          {
            label: "Dominant pole decay rate σdom",
            value: sigmaDom,
            unit: "1/s",
          },
          { label: "Percent overshoot (%OS)", value: 0, unit: "%" },
          {
            label: "Dominant-pole 2% settling estimate",
            value: 4 / sigmaDom,
            unit: "s",
          },
        ];
      }
      break;
    }
    case "adc-quantization-nyquist": {
      if (!Number.isInteger(values.bits)) {
        throw new Error(
          "ADC resolution N (bits) must be an integer between 1 and 24.",
        );
      }
      const levels = 2 ** values.bits;
      const lsbMv = (values.fullScaleV / levels) * 1e3;
      const vqRmsMv = lsbMv / Math.sqrt(12);
      const sqnrDb =
        20 * Math.LOG10E * Math.LN2 * values.bits + 10 * Math.log10(1.5);
      const nyquistRatio = values.sampleRateHz / (2 * values.maxSignalHz);
      const settlingUs = values.sourceTauUs * (values.bits + 1) * Math.LN2;
      result = [
        { label: "Quantization step Δ (1 LSB)", value: lsbMv, unit: "mV" },
        {
          label: "RMS quantization noise vq,rms",
          value: vqRmsMv,
          unit: "mV",
        },
        { label: "Ideal sinusoidal SQNR", value: sqnrDb, unit: "dB" },
        {
          label: "Nyquist ratio fs/(2 fmax)",
          value: nyquistRatio,
          unit: "",
        },
        {
          label: "Half-LSB RC settling time",
          value: settlingUs,
          unit: "μs",
        },
      ];
      break;
    }
  }
  if (result.some((item) => !Number.isFinite(item.value)))
    throw new Error(
      "These inputs exceed the calculator’s numeric range. Use smaller values.",
    );
  return result;
}
