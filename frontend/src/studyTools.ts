import type { StudyToolMeta } from "./studyToolCatalog";

export {
  studyToolCategories,
  studyToolCategoryForId,
  studyToolsForCourse,
} from "./studyToolCatalog";
export type {
  StudyToolCategory,
  StudyToolId,
  StudyToolMeta,
} from "./studyToolCatalog";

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

export type StudyTool = StudyToolMeta & {
  equation: string;
  equationTex: string;
  assumptions: string;
  fields: Field[];
  controls?: StudyToolControl[];
};

export const studyTools: StudyTool[] = [
  {
    id: "dilution",
    category: "foundational",
    title: "Dilution",
    description:
      "Find the stock and diluent volumes for a target concentration.",
    equation: "C₁V₁ = C₂V₂; V₁ = C₂V₂/C₁",
    equationTex: "C_1 V_1 = C_2 V_2, \\quad V_1 = \\frac{C_2 V_2}{C_1}",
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
    equationTex:
      "\\mathrm{pH} = \\mathrm{p}K_a + \\log_{10}\\!\\left(\\frac{[\\text{base}]}{[\\text{acid}]}\\right)",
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
    equationTex: "v = \\frac{V_{\\max}[S]}{K_m + [S]}",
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
    equationTex:
      "\\begin{gathered} \\tau = RC, \\quad \\frac{V_{\\text{charge}}}{V_{\\text{step}}} = 1 - e^{-t/\\tau} \\\\ \\frac{V_{\\text{discharge}}}{V_0} = e^{-t/\\tau}, \\quad \\frac{E}{E_0} = \\left(\\frac{V}{V_0}\\right)^2 \\end{gathered}",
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
    equationTex:
      "t_{\\text{scale}} = \\frac{L^2}{D}, \\quad \\langle r^2 \\rangle = 2 d D t",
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
    equationTex: "I = \\frac{V}{R}, \\quad P = VI",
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
    equationTex:
      "\\begin{gathered} d_{hkl} = \\frac{a}{\\sqrt{h^2 + k^2 + l^2}}, \\quad 2 d \\sin\\theta = \\lambda \\\\ 2\\theta = 2\\arcsin\\!\\left(\\frac{\\lambda}{2d}\\right) \\end{gathered}",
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
    equationTex:
      "\\begin{gathered} A_{\\text{in}} = F z_A, \\quad B_{\\text{formed}} = X A_{\\text{in}} \\\\ A_{\\text{out}} = A_{\\text{in}} - B_{\\text{formed}}, \\quad B_{\\text{product}} = R B_{\\text{formed}} \\end{gathered}",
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
    equationTex:
      "X_{\\text{nom}} = \\sum_{i} x_i, \\quad T_{\\text{WC}} = \\sum_{i} t_i, \\quad T_{\\text{RSS}} = \\sqrt{\\sum_{i} t_i^2}",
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
    equationTex:
      "C_p = \\frac{\\mathrm{USL} - \\mathrm{LSL}}{6s}, \\quad C_{pk} = \\frac{\\min(\\mathrm{USL} - \\bar{x},\\; \\bar{x} - \\mathrm{LSL})}{3s}",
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
    equationTex:
      "\\begin{gathered} \\mathrm{DLI} = \\frac{\\mathrm{PPFD} \\cdot h \\cdot 3600}{10^6}, \\quad E = \\frac{P \\cdot h}{1000} \\\\ W_{\\text{makeup}} = W_{\\text{demand}} - W_{\\text{recovered}} \\end{gathered}",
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
    equationTex:
      "\\begin{gathered} E_{\\text{demand}} = P_{\\text{load}}\\, t \\\\ E_{\\text{delivered}} = \\min\\!\\left(E_{\\text{usable}},\\; P_{\\text{load}}\\, t,\\; P_{\\max}\\, t\\right) \\end{gathered}",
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
    equationTex:
      "\\text{Overlap} = \\max\\!\\big(0,\\; \\min(e_A, e_B) - \\max(s_A, s_B)\\big)",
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
    equationTex:
      "\\begin{gathered} V_{\\text{avail}} = V_{\\text{open}} + V_{\\text{local}} + V_{\\text{rec}} \\\\ V_{\\text{deliv}} = \\min(V_{\\text{avail}},\\; V_{\\text{demand}}) \\end{gathered}",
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
    equationTex:
      "\\begin{gathered} S_1 = \\min\\!\\big(C,\\; \\max(0,\\, S_0 + G_1 - L_1)\\big), \\quad \\text{Spill}_1 = \\max(0,\\, S_0 + G_1 - L_1 - C) \\\\ \\text{Overlap} = \\max\\!\\big(0,\\; \\min(e_A, e_B) - \\max(s_A, s_B)\\big) \\end{gathered}",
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
    equationTex:
      "\\begin{gathered} F = \\frac{k_B T}{L_p}\\left[\\frac{1}{4(1 - z/L_c)^2} - \\frac{1}{4} + \\frac{z}{L_c}\\right] \\\\ k_{\\text{eff}} = \\frac{3 k_B T}{2 L_p L_c}, \\quad b = 2 L_p \\end{gathered}",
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
    equationTex:
      "\\begin{gathered} E_{\\text{ion}} = \\frac{RT}{F}\\ln\\!\\left(\\frac{[\\text{ion}]_o}{[\\text{ion}]_i}\\right) \\\\ V_m = \\frac{RT}{F}\\ln\\!\\left(\\frac{[\\mathrm{K}^+]_o + (P_{\\mathrm{Na}}/P_{\\mathrm{K}})[\\mathrm{Na}^+]_o}{[\\mathrm{K}^+]_i + (P_{\\mathrm{Na}}/P_{\\mathrm{K}})[\\mathrm{Na}^+]_i}\\right) \\end{gathered}",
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
    equationTex:
      "\\begin{gathered} \\kappa^{-1} = \\frac{0.304}{\\sqrt{I}}\\;\\text{nm}, \\quad U_{\\text{vdW}} = -\\frac{A_H R}{12 h} \\\\ U_{\\text{el}} = 2\\pi\\varepsilon_0\\varepsilon_r R \\psi_0^2 e^{-\\kappa h} \\end{gathered}",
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
    equationTex:
      "\\begin{gathered} E_0 = E_s(1 - \\phi)^2, \\quad E_{\\text{scaf}}(t) = E_0 e^{-k_d t} \\\\ E_{\\text{total}} = E_{\\text{scaf}}(t) + E_{\\text{tissue}}, \\quad v_D = \\frac{k_0 \\Delta P}{\\mu L} \\end{gathered}",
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
    equationTex:
      "\\begin{gathered} k_\\infty = \\eta f p \\varepsilon, \\quad k_{\\text{eff}} = k_\\infty P_F P_T \\\\ \\rho = \\frac{k_{\\text{eff}} - 1}{k_{\\text{eff}}}, \\quad \\rho(\\$) = \\frac{\\rho}{\\beta_{\\text{eff}}} \\end{gathered}",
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
    equationTex:
      "\\begin{gathered} I_{\\text{uncoll}} = I_0 e^{-\\mu x}, \\quad I_{\\text{buildup}} = B I_0 e^{-\\mu x} \\\\ \\mathrm{HVL} = \\frac{\\ln 2}{\\mu}, \\quad \\mathrm{TVL} = \\frac{\\ln 10}{\\mu} \\end{gathered}",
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
    equationTex:
      "\\begin{gathered} \\eta_{\\text{Carnot}} = 1 - \\frac{T_C}{T_H}, \\quad \\eta_{\\text{actual}} = f_{\\text{rev}}\\,\\eta_{\\text{Carnot}} \\\\ \\dot{W}_{\\text{net}} = \\eta_{\\text{actual}}\\,\\dot{Q}_H, \\quad \\dot{S}_{\\text{gen}} = \\frac{\\dot{Q}_C}{T_C} - \\frac{\\dot{Q}_H}{T_H} \\end{gathered}",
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
    equationTex:
      "\\begin{gathered} \\mathrm{Re} = \\frac{\\rho v D}{\\mu}, \\quad \\Delta P = f_D \\frac{L}{D} \\frac{\\rho v^2}{2} \\\\ Q = \\frac{\\pi D^2}{4} v, \\quad \\mathrm{Pe} = \\frac{v D}{D_m} \\end{gathered}",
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
    equationTex:
      "\\begin{gathered} I = \\frac{b h^3}{12}, \\quad \\sigma_{\\max} = \\frac{M_{\\max}(h/2)}{I} \\\\ \\text{Simple: } M = \\frac{PL}{4},\\; \\delta = \\frac{PL^3}{48EI} \\\\ \\text{Cantilever: } M = PL,\\; \\delta = \\frac{PL^3}{3EI} \\end{gathered}",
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
    equationTex:
      "\\begin{gathered} G(s) = \\frac{\\omega_n^2}{s^2 + 2\\zeta\\omega_n s + \\omega_n^2}, \\quad \\omega_d = \\omega_n\\sqrt{1 - \\zeta^2} \\\\ \\%\\mathrm{OS} = 100\\exp\\!\\left(-\\frac{\\pi\\zeta}{\\sqrt{1 - \\zeta^2}}\\right), \\quad t_s \\approx \\frac{4}{\\zeta\\omega_n} \\end{gathered}",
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
    equationTex:
      "\\begin{gathered} \\Delta = \\frac{V_{\\mathrm{FS}}}{2^N}, \\quad v_{q,\\mathrm{rms}} = \\frac{\\Delta}{\\sqrt{12}} \\\\ \\mathrm{SQNR} = 6.0206 N + 1.7609\\;\\text{dB}, \\quad t_{\\frac{1}{2}\\mathrm{LSB}} = \\tau (N + 1)\\ln 2 \\end{gathered}",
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
  {
    id: "dose-response-hill-binding",
    category: "regenerative",
    title: "Hill receptor–ligand binding",
    description:
      "Calculate equilibrium fractional occupancy, synthetic assay response, pKd affinity index, and EC90/EC10 dynamic-range span.",
    equation:
      "θ = [L]^n / (Kd^n + [L]^n); pKd = −log₁₀(Kd in M); EC90/EC10 = 81^(1/n)",
    equationTex:
      "\\begin{gathered} \\theta = \\frac{[L]^{n_H}}{K_d^{n_H} + [L]^{n_H}} \\\\ \\mathrm{p}K_d = -\\log_{10}(K_d\\;\\text{[M]}), \\quad \\frac{\\mathrm{EC}_{90}}{\\mathrm{EC}_{10}} = 81^{1/n_H} \\end{gathered}",
    assumptions:
      "Equilibrium reversible Hill–Langmuir receptor–ligand binding teaching model for synthetic in-vitro assays only. Excludes ligand depletion, receptor reserve, pharmacokinetics, toxicity, and human or clinical dosing.",
    fields: [
      {
        id: "ligand",
        label: "Ligand concentration [L] (nM)",
        initial: "100",
        minimum: 0,
      },
      {
        id: "kd",
        label: "Apparent dissociation constant Kd (nM)",
        initial: "50",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "hillN",
        label: "Hill coefficient nH",
        initial: "1",
        minimum: 0.1,
        maximum: 10,
      },
      {
        id: "eMax",
        label: "Maximal synthetic assay response Emax (%)",
        initial: "100",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 1000,
      },
    ],
    courseIds: [
      "pharmacology",
      "medicinal-chemistry",
      "drug-discovery-translation",
      "tissue-engineered-drug-discovery",
    ],
  },
  {
    id: "cell-population-doublings-passage",
    category: "regenerative",
    title: "Cell population doublings & split ratio",
    description:
      "Compute passage population doubling increment (ΔPDL), cumulative PDL, specific growth rate, doubling time, and next-passage split ratio.",
    equation:
      "ΔPDL = log₂(Nf/N₀); μ = ln(Nf/N₀)/Δt; td = ln(2)/μ; split = Nf/Nseed",
    equationTex:
      "\\begin{gathered} \\Delta\\mathrm{PDL} = \\log_2\\!\\left(\\frac{N_f}{N_0}\\right), \\quad \\mu = \\frac{\\ln(N_f / N_0)}{\\Delta t} \\\\ t_d = \\frac{\\ln 2}{\\mu}, \\quad \\text{split} = \\frac{N_f}{N_{\\text{seed}}} \\end{gathered}",
    assumptions:
      "Balanced exponential growth accounting over one synthetic passage interval; ignores lag phase, contact inhibition, apoptosis, and viability loss. Doubling time is omitted when Nf ≤ N0. Teaching bookkeeping only — not a laboratory release record or cell-bank certification.",
    fields: [
      {
        id: "initialCells",
        label: "Initial seeded cells N0 (×10⁵)",
        initial: "2",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "finalCells",
        label: "Harvested cells Nf (×10⁵)",
        initial: "16",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "elapsedHours",
        label: "Culture interval Δt (h)",
        initial: "72",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "priorPdl",
        label: "Prior cumulative PDL",
        initial: "10",
        minimum: 0,
      },
      {
        id: "targetSeed",
        label: "Next-passage target seed Nseed (×10⁵)",
        initial: "2",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
    courseIds: [
      "cell-culture-practice",
      "cell-culture-stem-cell-lab",
      "stem-cell-biology",
      "microbiology",
      "geroscience",
      "developmental-biology",
    ],
  },
  {
    id: "hardy-weinberg-chi-square",
    category: "regenerative",
    title: "Hardy–Weinberg & χ² equilibrium test",
    description:
      "Estimate biallelic allele frequencies, expected genotype counts, observed vs expected heterozygosity, and 1-df Pearson χ² statistic.",
    equation:
      "p = (2nAA + nAa)/(2N); q = 1 − p; E = (Np², 2Npq, Nq²); χ² = Σ(O − E)²/E",
    equationTex:
      "\\begin{gathered} p = \\frac{2 n_{AA} + n_{Aa}}{2N}, \\quad q = 1 - p \\\\ E = (N p^2,\\; 2 N p q,\\; N q^2), \\quad \\chi^2 = \\sum \\frac{(O - E)^2}{E} \\end{gathered}",
    assumptions:
      "Single biallelic autosomal locus with integer genotype counts summing to N > 0 under random mating without selection, drift, mutation, or migration. Pearson χ² (1 df) is omitted for monomorphic samples (p = 0 or 1); expected counts below 5 invalidate the asymptotic χ² approximation.",
    fields: [
      {
        id: "nAA",
        label: "Observed homozygotes nAA",
        initial: "45",
        minimum: 0,
      },
      {
        id: "nAa",
        label: "Observed heterozygotes nAa",
        initial: "40",
        minimum: 0,
      },
      {
        id: "naa",
        label: "Observed homozygotes naa",
        initial: "15",
        minimum: 0,
      },
    ],
    courseIds: ["genetics", "gene-therapy", "immunology"],
  },
  {
    id: "beer-lambert-lod-calibration",
    category: "foundational",
    title: "Beer–Lambert & calibration LOD/LOQ",
    description:
      "Convert absorbance to percent transmittance and concentration, and compute synthetic linear-calibration LOD and LOQ from blank scatter.",
    equation:
      "A = ε b c; T = 10^(−A) × 100%; LOD = 3.3 σ_blank / m; LOQ = 10 σ_blank / m",
    equationTex:
      "\\begin{gathered} A = \\varepsilon b c, \\quad T = 10^{-A} \\times 100\\% \\\\ \\mathrm{LOD} = \\frac{3.3\\,\\sigma_{\\text{blank}}}{m}, \\quad \\mathrm{LOQ} = \\frac{10\\,\\sigma_{\\text{blank}}}{m} \\end{gathered}",
    assumptions:
      "Dilute monochromatic Beer–Lambert regime (typically A < 1) with negligible stray light, turbidity, or chemical association. Linear calibration LOD/LOQ conventions are synthetic teaching estimates, not analytical method validation.",
    fields: [
      {
        id: "absorbance",
        label: "Measured net absorbance A",
        initial: "0.45",
        minimum: 0,
        maximum: 5,
      },
      {
        id: "epsilon",
        label: "Molar absorptivity ε (M⁻¹ cm⁻¹)",
        initial: "15000",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "pathLength",
        label: "Cuvette path length b (cm)",
        initial: "1",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "blankSd",
        label: "Blank absorbance SD σblank",
        initial: "0.002",
        minimum: 0,
      },
      {
        id: "slope",
        label: "Calibration slope m (abs/μM)",
        initial: "0.015",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
    courseIds: [
      "analytical-chemistry",
      "lab-measurement",
      "organic-chemistry-2",
      "biotherapeutic-manufacturing",
    ],
  },
  {
    id: "arrhenius-eyring-kinetics",
    category: "foundational",
    title: "Arrhenius kinetics & Q10 scaling",
    description:
      "Project a first-order rate constant and half-life to a new temperature using activation energy Ea and compute the local Q10 factor.",
    equation:
      "k₂/k₁ = exp[−(Ea/R)(1/T₂ − 1/T₁)]; t₁/₂ = ln(2)/k₂; Q₁₀ = exp[(Ea/R)(10/(T₁(T₁+10)))]",
    equationTex:
      "\\begin{gathered} \\frac{k_2}{k_1} = \\exp\\!\\left[-\\frac{E_a}{R}\\left(\\frac{1}{T_2} - \\frac{1}{T_1}\\right)\\right], \\quad t_{1/2} = \\frac{\\ln 2}{k_2} \\\\ Q_{10} = \\exp\\!\\left[\\frac{E_a}{R}\\cdot\\frac{10}{T_1(T_1 + 10)}\\right] \\end{gathered}",
    assumptions:
      "Single rate-limiting elementary first-order step with temperature-independent activation energy Ea (R = 8.314462618×10⁻³ kJ/(mol·K)). Excludes enzyme denaturation, solvent boiling/freezing, and competing pathways.",
    fields: [
      {
        id: "ea",
        label: "Activation energy Ea (kJ/mol)",
        initial: "60",
        minimum: 0,
      },
      {
        id: "t1",
        label: "Reference temperature T1 (K)",
        initial: "298.15",
        minimum: 100,
        maximum: 2000,
      },
      {
        id: "t2",
        label: "Target temperature T2 (K)",
        initial: "310.15",
        minimum: 100,
        maximum: 2000,
      },
      {
        id: "k1",
        label: "Reference rate constant k1 (1/s)",
        initial: "0.001",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
    courseIds: [
      "organic-chemistry",
      "organic-chemistry-2",
      "physical-chemistry",
      "medicinal-chemistry",
      "biotherapeutic-manufacturing",
    ],
  },
  {
    id: "rlc-impedance-resonance",
    category: "autonomous-labs",
    title: "Series RLC impedance & resonance",
    description:
      "Compute resonant frequency, inductive/capacitive reactances, total impedance magnitude and phase, quality factor Q, and −3 dB bandwidth.",
    equation:
      "f₀ = 1/(2π√(LC)); |Z| = √(R² + (ωL − 1/(ωC))²); Q = (1/R)√(L/C); BW = f₀/Q",
    equationTex:
      "\\begin{gathered} f_0 = \\frac{1}{2\\pi\\sqrt{LC}}, \\quad |Z| = \\sqrt{R^2 + \\left(\\omega L - \\frac{1}{\\omega C}\\right)^2} \\\\ Q = \\frac{1}{R}\\sqrt{\\frac{L}{C}}, \\quad \\mathrm{BW} = \\frac{f_0}{Q} \\end{gathered}",
    assumptions:
      "Ideal lumped linear time-invariant series R–L–C branch driven by a steady-state sinusoid; neglects inductor winding capacitance, core saturation, and capacitor ESR. Teaching calculation only.",
    fields: [
      {
        id: "resistance",
        label: "Series resistance R (Ω)",
        initial: "100",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "inductance",
        label: "Inductance L (mH)",
        initial: "10",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "capacitance",
        label: "Capacitance C (μF)",
        initial: "1",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "frequency",
        label: "Drive frequency f (Hz)",
        initial: "1591.55",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
    courseIds: ["circuits-1", "circuits-2", "analog-electronics", "physics-em"],
  },
  {
    id: "opamp-gain-gbw-margin",
    category: "autonomous-labs",
    title: "Op-amp gain, GBW & slew-rate limit",
    description:
      "Compare signal gain, noise gain, small-signal −3 dB bandwidth, and full-power slew-rate bandwidth for inverting and non-inverting op-amp stages.",
    equation: "1/β = 1 + Rf/Rin; f_−3dB = GBW/(1 + Rf/Rin); f_FP = SR/(2π Vpk)",
    equationTex:
      "\\begin{gathered} \\frac{1}{\\beta} = 1 + \\frac{R_f}{R_{\\text{in}}}, \\quad f_{-3\\text{dB}} = \\frac{\\mathrm{GBW}}{1 + R_f / R_{\\text{in}}} \\\\ f_{\\mathrm{FP}} = \\frac{\\mathrm{SR}}{2\\pi V_{\\text{pk}}} \\end{gathered}",
    assumptions:
      "Single-pole dominant-compensated ideal op-amp model omitting input bias current, DC offset voltage, rail headroom clipping, and capacitive-load phase-margin erosion. Both topologies share noise gain 1 + Rf/Rin for closed-loop bandwidth.",
    fields: [
      {
        id: "rin",
        label: "Input resistor Rin (kΩ)",
        initial: "10",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "rf",
        label: "Feedback resistor Rf (kΩ)",
        initial: "90",
        minimum: 0,
      },
      {
        id: "gbwMhz",
        label: "Gain-bandwidth product GBW (MHz)",
        initial: "10",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "slewRate",
        label: "Slew rate SR (V/μs)",
        initial: "5",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "vPeak",
        label: "Target output sine amplitude Vpk (V)",
        initial: "2",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
    controls: [
      {
        id: "topology",
        label: "Feedback topology",
        initial: "non-inverting",
        options: [
          {
            value: "non-inverting",
            label: "Non-inverting amplifier (ACL = 1 + Rf/Rin)",
            resultNote:
              "Non-inverting signal gain equals the noise gain 1 + Rf/Rin. Small-signal bandwidth is GBW / (1 + Rf/Rin).",
          },
          {
            value: "inverting",
            label: "Inverting amplifier (ACL = −Rf/Rin)",
            resultNote:
              "Inverting signal gain is −Rf/Rin, while closed-loop bandwidth is still governed by the noise gain 1 + Rf/Rin.",
          },
        ],
      },
    ],
    courseIds: [
      "analog-electronics",
      "circuits-2",
      "instrumentation-and-sensors",
      "biomedical-engineering-design",
    ],
  },
  {
    id: "digital-logic-timing-power",
    category: "autonomous-labs",
    title: "Digital timing slack & CMOS power",
    description:
      "Evaluate synchronous setup and hold timing slacks, maximum clock frequency, and dynamic CMOS switching power.",
    equation:
      "Tmin = tcq + tcomb,max + tsetup; Hold slack = tcq + tcomb,min − thold; Pdyn = α C VDD² f",
    equationTex:
      "\\begin{gathered} T_{\\min} = t_{cq} + t_{\\text{comb},\\max} + t_{\\text{setup}} \\\\ \\text{Hold slack} = t_{cq} + t_{\\text{comb},\\min} - t_{\\text{hold}}, \\quad P_{\\text{dyn}} = \\alpha C V_{DD}^2 f \\end{gathered}",
    assumptions:
      "Single synchronous register-to-register path with zero clock skew and jitter; dynamic CMOS power omits static leakage and crowbar current. Negative setup or hold slack indicates a timing violation. Teaching estimate only — not FPGA/ASIC sign-off.",
    fields: [
      {
        id: "clockPeriodNs",
        label: "Target clock period Tclk (ns)",
        initial: "10",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "tcqNs",
        label: "Clock-to-Q delay tcq (ns)",
        initial: "0.8",
        minimum: 0,
      },
      {
        id: "tCombMaxNs",
        label: "Max combinational delay tcomb,max (ns)",
        initial: "6.5",
        minimum: 0,
      },
      {
        id: "tCombMinNs",
        label: "Min combinational delay tcomb,min (ns)",
        initial: "0.4",
        minimum: 0,
      },
      {
        id: "tSetupNs",
        label: "Setup time tsetup (ns)",
        initial: "0.7",
        minimum: 0,
      },
      {
        id: "tHoldNs",
        label: "Hold time thold (ns)",
        initial: "0.5",
        minimum: 0,
      },
      {
        id: "capPf",
        label: "Switched capacitance C (pF)",
        initial: "50",
        minimum: 0,
      },
      {
        id: "vdd",
        label: "Supply voltage VDD (V)",
        initial: "1.8",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "activity",
        label: "Activity factor α (0–1)",
        initial: "0.2",
        minimum: 0,
        maximum: 1,
      },
    ],
    courseIds: [
      "digital-electronics",
      "computer-architecture-embedded-systems",
      "embedded-systems",
    ],
  },
  {
    id: "projectile-harmonic-dynamics",
    category: "foundational",
    title: "Damped spring–mass oscillator",
    description:
      "Compute natural frequency, period, critical damping, damping ratio, initial stored elastic energy, and damped frequency for a 1-DOF oscillator.",
    equation: "ωn = √(k/m); T₀ = 2π/ωn; cc = 2√(km); ζ = c/cc; E₀ = ½kx₀²",
    equationTex:
      "\\begin{gathered} \\omega_n = \\sqrt{\\frac{k}{m}}, \\quad T_0 = \\frac{2\\pi}{\\omega_n}, \\quad c_c = 2\\sqrt{km} \\\\ \\zeta = \\frac{c}{c_c}, \\quad E_0 = \\frac{1}{2}k x_0^2 \\end{gathered}",
    assumptions:
      "Linear 1-DOF translational mass–spring–damper with constant stiffness k > 0, viscous damping c ≥ 0, and initial release from rest at displacement x0. Damped frequency ωd is shown only when ζ < 1.",
    fields: [
      {
        id: "mass",
        label: "Mass m (kg)",
        initial: "2",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "stiffness",
        label: "Spring stiffness k (N/m)",
        initial: "200",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "damping",
        label: "Viscous damping c (N·s/m)",
        initial: "4",
        minimum: 0,
      },
      {
        id: "initialDisp",
        label: "Initial displacement x0 (m)",
        initial: "0.1",
        minimum: 0,
      },
    ],
    courseIds: [
      "physics-mechanics",
      "dynamics",
      "mechanical-design",
      "statics-materials",
    ],
  },
  {
    id: "matrix-2x2-eigen-condition",
    category: "foundational",
    title: "2×2 matrix eigenvalues & condition number",
    description:
      "Evaluate trace, determinant, Frobenius norm, real or complex-conjugate eigenvalues, singular values, and 2-norm condition number κ₂(A).",
    equation:
      "tr(A) = a + d; det(A) = ad − bc; λ = (tr ± √(tr² − 4det))/2; κ₂(A) = σmax/σmin",
    equationTex:
      "\\begin{gathered} \\operatorname{tr}(A) = a + d, \\quad \\det(A) = ad - bc \\\\ \\lambda = \\frac{\\operatorname{tr}(A) \\pm \\sqrt{\\operatorname{tr}(A)^2 - 4\\det(A)}}{2}, \\quad \\kappa_2(A) = \\frac{\\sigma_{\\max}}{\\sigma_{\\min}} \\end{gathered}",
    assumptions:
      "Exact closed-form invariants for a real 2×2 matrix [[a, b], [c, d]]. Singular values come from the eigenvalues of AᵀA; condition number κ₂ is omitted when the matrix is numerically singular (σmin ≈ 0).",
    fields: [
      { id: "a", label: "Entry a (row 1, col 1)", initial: "4" },
      { id: "b", label: "Entry b (row 1, col 2)", initial: "1" },
      { id: "c", label: "Entry c (row 2, col 1)", initial: "2" },
      { id: "d", label: "Entry d (row 2, col 2)", initial: "3" },
    ],
    courseIds: [
      "linear-algebra",
      "differential-equations",
      "numerical-methods",
      "programming",
      "calculus-3",
    ],
  },
  {
    id: "numerical-ode-stability-error",
    category: "foundational",
    title: "ODE Euler vs RK4 stability & error",
    description:
      "Compare Forward Euler and classical RK4 against the exact solution of Dahlquist’s test equation y' = −λy across N fixed steps.",
    equation: "y_exact = y₀e^(−λNh); y_FE = y₀(1 − hλ)^N; FE stable iff hλ ≤ 2",
    equationTex:
      "\\begin{gathered} y_{\\text{exact}} = y_0 e^{-\\lambda N h}, \\quad y_{\\text{FE}} = y_0 (1 - h\\lambda)^N \\\\ \\text{FE stable iff } h\\lambda \\le 2 \\end{gathered}",
    assumptions:
      "Scalar linear decay test problem y' = −λy (λ > 0) with constant step size h > 0 and integer step count N (1–500). Forward Euler amplifies oscillations whenever |1 − hλ| > 1 (hλ > 2); classical RK4 remains stable up to hλ ≈ 2.785.",
    fields: [
      {
        id: "lambda",
        label: "Decay rate λ (1/s)",
        initial: "2",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "stepH",
        label: "Step size h (s)",
        initial: "0.25",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "stepsN",
        label: "Number of steps N",
        initial: "4",
        minimum: 1,
        maximum: 500,
      },
      { id: "y0", label: "Initial value y0", initial: "1" },
    ],
    courseIds: [
      "differential-equations",
      "numerical-methods",
      "programming",
      "calculus-1",
      "calculus-2",
      "calculus-3",
    ],
  },
  {
    id: "sample-size-confidence-interval",
    category: "foundational",
    title: "Standard error, 95% CI & power sample size",
    description:
      "Compute standard error, large-sample 95% CI half-width, standardized effect size (Cohen’s d), and approximate two-arm sample size for 80% power.",
    equation:
      "SE = s/√n; HW95 = 1.96 SE; d = Δ/s; n/arm ≈ ⌈2(1.96 + 0.8416)²/d²⌉",
    equationTex:
      "\\begin{gathered} \\mathrm{SE} = \\frac{s}{\\sqrt{n}}, \\quad \\mathrm{HW}_{95} = 1.96\\,\\mathrm{SE}, \\quad d = \\frac{\\Delta}{s} \\\\ n_{\\text{arm}} \\approx \\left\\lceil \\frac{2(1.96 + 0.8416)^2}{d^2} \\right\\rceil \\end{gathered}",
    assumptions:
      "Normal large-sample z-approximation assuming independent equal-variance samples and two-sided α = 0.05 with 80% power. Small samples require Student-t quantiles, and real study protocols require prespecified multiplicity and attrition adjustments.",
    fields: [
      {
        id: "sd",
        label: "Sample standard deviation s",
        initial: "10",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "nCurrent",
        label: "Current sample size n (integer ≥ 2)",
        initial: "25",
        minimum: 2,
        maximum: 1000000,
      },
      {
        id: "targetDelta",
        label: "Target mean difference Δ",
        initial: "5",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
    courseIds: [
      "statistics",
      "engineering-design-experimental-methods",
      "biomedical-engineering-design",
      "drug-discovery-translation",
    ],
  },
  {
    id: "exponential-logistic-growth",
    category: "foundational",
    title: "Exponential vs logistic growth",
    description:
      "Compare unconstrained exponential growth with carrying-capacity logistic saturation, initial doubling time, inflection time, and instantaneous rate.",
    equation:
      "N_exp(t) = N₀e^(rt); N_log(t) = K/[1 + ((K − N₀)/N₀)e^(−rt)]; td = ln(2)/r",
    equationTex:
      "\\begin{gathered} N_{\\text{exp}}(t) = N_0 e^{rt}, \\quad t_d = \\frac{\\ln 2}{r} \\\\ N_{\\text{log}}(t) = \\frac{K}{1 + \\left(\\frac{K - N_0}{N_0}\\right)e^{-rt}} \\end{gathered}",
    assumptions:
      "Continuous autonomous single-species logistic equation dN/dt = rN(1 − N/K) with constant r > 0 and K > 0. Inflection time t* is shown only when N0 < K. Teaching model only — omits time delays, stochastic extinction, and resource depletion.",
    fields: [
      {
        id: "n0",
        label: "Initial quantity N0",
        initial: "10",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "carryingK",
        label: "Carrying capacity K",
        initial: "1000",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "rateR",
        label: "Intrinsic rate r (1/time)",
        initial: "0.2",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "timeT",
        label: "Elapsed time t",
        initial: "20",
        minimum: 0,
      },
    ],
    courseIds: [
      "precalculus",
      "calculus-1",
      "calculus-2",
      "differential-equations",
      "geroscience",
      "microbiology",
    ],
  },
  {
    id: "bolt-preload-shaft-torsion",
    category: "facilities-nuclear",
    title: "Shaft torsion, twist & von Mises stress",
    description:
      "Evaluate polar moment of area, maximum torsional shear, elastic twist angle, axial stress, von Mises equivalent stress, and yield margin for a solid circular shaft.",
    equation: "J = πd⁴/32; τmax = Td/(2J); θ = TL/(GJ); σvM = √(σa² + 3τmax²)",
    equationTex:
      "\\begin{gathered} J = \\frac{\\pi d^4}{32}, \\quad \\tau_{\\max} = \\frac{Td}{2J} \\\\ \\theta = \\frac{TL}{GJ}, \\quad \\sigma_{\\text{vM}} = \\sqrt{\\sigma_a^2 + 3\\tau_{\\max}^2} \\end{gathered}",
    assumptions:
      "Linear-elastic isotropic solid circular shaft under static uniform torque T and axial tension F; neglects keyway/fillet stress concentrations, bending, buckling, and fatigue. Yield factor is omitted at zero load. Teaching model only — not mechanical design sign-off.",
    fields: [
      {
        id: "torque",
        label: "Applied torque T (N·m)",
        initial: "200",
        minimum: 0,
      },
      {
        id: "axialForce",
        label: "Axial tensile force F (N)",
        initial: "10000",
        minimum: 0,
      },
      {
        id: "diameterMm",
        label: "Solid shaft diameter d (mm)",
        initial: "25",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "lengthM",
        label: "Shaft length L (m)",
        initial: "0.5",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "shearModGpa",
        label: "Shear modulus G (GPa)",
        initial: "79",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "yieldMpa",
        label: "Yield strength σy (MPa)",
        initial: "250",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
    courseIds: [
      "mechanical-design",
      "statics-materials",
      "mechanics-of-materials",
      "dynamics",
    ],
  },
  {
    id: "bioethics-dp-fdr-budget",
    category: "foundational",
    title: "Differential privacy & Bayesian FDR budget",
    description:
      "Track sequential differential-privacy composition ceilings alongside Bayesian positive predictive value (PPV) and false discovery rate (FDR).",
    equation:
      "ε_tot = k ε_q; P_max = e^(ε_tot)/(1 + e^(ε_tot)); PPV = π(1−β) / [π(1−β) + (1−π)α]",
    equationTex:
      "\\begin{gathered} \\varepsilon_{\\text{tot}} = k\\varepsilon_q, \\quad P_{\\max} = \\frac{e^{\\varepsilon_{\\text{tot}}}}{1 + e^{\\varepsilon_{\\text{tot}}}} \\\\ \\mathrm{PPV} = \\frac{\\pi(1 - \\beta)}{\\pi(1 - \\beta) + (1 - \\pi)\\alpha} \\end{gathered}",
    assumptions:
      "Basic sequential pure-DP composition starting from an uninformative 50% membership prior and a single-test two-sided Bayesian PPV/FDR calculation without publication bias or p-hacking inflation. Synthetic governance teaching model only — not legal, HIPAA, GDPR, or IRB compliance advice.",
    fields: [
      {
        id: "epsQuery",
        label: "Per-query privacy loss εq",
        initial: "0.35",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 10,
      },
      {
        id: "queries",
        label: "Sequential queries k",
        initial: "4",
        minimum: 1,
        maximum: 100,
      },
      {
        id: "prior",
        label: "Prior true-hypothesis prevalence π (0–1)",
        initial: "0.15",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 1,
      },
      {
        id: "power",
        label: "Statistical power 1 − β (0–1)",
        initial: "0.8",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 1,
      },
      {
        id: "alpha",
        label: "Significance threshold α (0–1)",
        initial: "0.05",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 1,
      },
    ],
    courseIds: ["bioethics", "statistics", "drug-discovery-translation"],
  },
  {
    id: "biosafety-ach-bigelow-clearance",
    category: "facilities-nuclear",
    title: "Room ACH clearance & Bigelow thermal decay",
    description:
      "Estimate well-mixed room airborne clearance times from air changes per hour (ACH) alongside isothermal Bigelow D-value log-reduction.",
    equation:
      "C(t)/C₀ = exp(−ACH·t/60); t_99 = 60 ln(100)/ACH; log₁₀(N/N₀) = −t_hold/D",
    equationTex:
      "\\begin{gathered} \\frac{C(t)}{C_0} = \\exp\\!\\left(-\\frac{\\mathrm{ACH}\\cdot t}{60}\\right), \\quad t_{99} = \\frac{60\\ln 100}{\\mathrm{ACH}} \\\\ \\log_{10}\\!\\left(\\frac{N}{N_0}\\right) = -\\frac{t_{\\text{hold}}}{D} \\end{gathered}",
    assumptions:
      "Assumes ideal instantaneous room mixing (mixing factor K = 1, no dead zones) and isothermal sterilization hold without cold-spot heat-up lag. Synthetic teaching model only — does not replace BMBL, OSHA, institutional biosafety training, or physical biological-indicator autoclave validation.",
    fields: [
      {
        id: "ach",
        label: "Room air changes per hour ACH (1/h)",
        initial: "12",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 200,
      },
      {
        id: "roomTimeMin",
        label: "Airborne clearance elapsed time (min)",
        initial: "20",
        minimum: 0,
        maximum: 600,
      },
      {
        id: "dValueMin",
        label: "Bigelow decimal reduction time D (min)",
        initial: "1.8",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 60,
      },
      {
        id: "holdTimeMin",
        label: "Isothermal sterilization hold time (min)",
        initial: "15",
        minimum: 0,
        maximum: 240,
      },
      {
        id: "initialLogN",
        label: "Initial bioburden log₁₀(N₀)",
        initial: "6",
        minimum: 0,
        maximum: 15,
      },
    ],
    courseIds: [
      "lab-biosafety",
      "microbiology",
      "biotherapeutic-manufacturing",
    ],
  },
  {
    id: "bateman-decay-counting",
    category: "facilities-nuclear",
    title: "Bateman two-member decay & counting",
    description:
      "Track parent and daughter activities through a synthetic A → B → stable chain and integrate the expected detector counts over a counting window.",
    equation:
      "A₁ = A₀e^(−λ₁t); A₂ = A₀λ₂(e^(−λ₁t) − e^(−λ₂t))/(λ₂ − λ₁); N = ε∫(A₁ + A₂)dt",
    equationTex:
      "\\begin{gathered} A_1(t) = A_0 e^{-\\lambda_1 t}, \\quad A_2(t) = \\frac{A_0 \\lambda_2}{\\lambda_2 - \\lambda_1}\\left(e^{-\\lambda_1 t} - e^{-\\lambda_2 t}\\right) \\\\ N_{\\text{counts}} = \\varepsilon \\int_t^{t+t_c}\\left(A_1(s) + A_2(s)\\right)ds \\end{gathered}",
    assumptions:
      "Closed two-member chain with pure parent at t = 0, constant detector efficiency, no branching, no pile-up and no dead time. Synthetic teaching calculation only — not source calibration, decay-heat, waste-classification or licensing evidence.",
    fields: [
      {
        id: "parentActivity",
        label: "Initial parent activity A₀ (Bq)",
        initial: "1000",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "parentHalfLife",
        label: "Parent half-life T₁ (h)",
        initial: "12",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "daughterHalfLife",
        label: "Daughter half-life T₂ (h)",
        initial: "2",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "elapsedTime",
        label: "Window start time t (h)",
        initial: "3",
        minimum: 0,
      },
      {
        id: "countTime",
        label: "Counting window tc (s)",
        initial: "600",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "efficiency",
        label: "Constant detector efficiency (0–1)",
        initial: "0.25",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 1,
      },
    ],
    courseIds: [
      "nuclear-engineering",
      "nuclear-thermal-hydraulics-materials",
      "radiation-detection-measurement",
    ],
  },
  {
    id: "one-group-inhour-prompt-jump",
    category: "facilities-nuclear",
    title: "One-group inhour & prompt jump",
    description:
      "Solve the one-delayed-group inhour equation for asymptotic reactor period, prompt-jump amplitude, reactivity in dollars and sub-prompt margin.",
    equation:
      "Λω² + (λΛ + βeff − ρ)ω − ρλ = 0; PJ = βeff/(βeff − ρ); ρ($) = ρ/βeff",
    equationTex:
      "\\begin{gathered} \\Lambda\\omega^2 + (\\lambda\\Lambda + \\beta_{\\text{eff}} - \\rho)\\omega - \\rho\\lambda = 0 \\ \\mathrm{PJ} = \\frac{\\beta_{\\text{eff}}}{\\beta_{\\text{eff}} - \\rho}, \\quad \\rho(\\$) = \\frac{\\rho}{\\beta_{\\text{eff}}} \\end{gathered}",
    assumptions:
      "Single effective delayed-neutron group, constant beta and decay constant, sub-prompt reactivity ρ < βeff, no feedback, no source term and no spatial kinetics. Synthetic teaching model only — never operational reactor physics or licensing analysis.",
    fields: [
      {
        id: "rhoPcm",
        label: "Reactivity ρ (pcm)",
        initial: "150",
        minimum: 0,
        maximum: 10000,
      },
      {
        id: "betaEff",
        label: "Effective delayed fraction βeff",
        initial: "0.0065",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 0.1,
      },
      {
        id: "lambda",
        label: "One-group precursor decay constant λ (1/s)",
        initial: "0.08",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 10,
      },
      {
        id: "promptGenTime",
        label: "Prompt neutron generation time Λ (s)",
        initial: "0.0001",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 1,
      },
    ],
    courseIds: ["nuclear-engineering", "nuclear-thermal-hydraulics-materials"],
  },
  {
    id: "counting-statistics-mda",
    category: "facilities-nuclear",
    title: "Counting statistics & Currie MDA",
    description:
      "Compute net count rate, Poisson uncertainty, signal-to-noise ratio, Currie decision/detection limits and efficiency-corrected MDA for a synthetic counting measurement.",
    equation:
      "mi = Ni/ti; ri = mi/(1 − miτ); r = rg − rb; σr = √(Ng/tg² + Nb/tb²); μb = rb tg; V = μb(1 + tg/tb); Lc = 1.645√V; Ld = 2.71 + 3.29√V; MDA = Ld/(tgεPγ)",
    equationTex:
      "\\begin{gathered} m_i = \\frac{N_i}{t_i}, \\quad r_i = \\frac{m_i}{1 - m_i\\tau}, \\quad r = r_g - r_b, \\quad \\sigma_r = \\sqrt{\\frac{N_g}{t_g^2} + \\frac{N_b}{t_b^2}} \\ \\mu_b = r_b t_g, \\quad V = \\mu_b\\left(1 + \\frac{t_g}{t_b}\\right), \\quad L_c = 1.645\\sqrt{V}, \\quad L_d = 2.71 + 3.29\\sqrt{V} \\ \\mathrm{MDA} = \\frac{L_d}{t_g \\varepsilon P_\\gamma} \\end{gathered}",
    assumptions:
      "Well-behaved Poisson counting with a separately acquired blank, constant efficiency/emission probability and a shared non-paralyzable dead time τ applied to gross and background rates before subtraction. Set τ = 0 for the ideal-counting limit. The paired-time Currie variance is V = μb(1 + tg/tb), which reduces to 2μb when tg = tb. Synthetic teaching calculation only — not a compliance or release determination.",
    fields: [
      {
        id: "grossCounts",
        label: "Gross counts Ng",
        initial: "1800",
        minimum: 0,
      },
      {
        id: "grossTime",
        label: "Gross counting time tg (s)",
        initial: "600",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "backgroundCounts",
        label: "Background counts Nb",
        initial: "600",
        minimum: 0,
      },
      {
        id: "backgroundTime",
        label: "Background counting time tb (s)",
        initial: "600",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "deadTimeUs",
        label: "Non-paralyzable dead time τ (μs)",
        initial: "0",
        minimum: 0,
      },
      {
        id: "efficiency",
        label: "Full-energy-peak efficiency ε (0–1)",
        initial: "0.25",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 1,
      },
      {
        id: "emissionProbability",
        label: "Gamma emission probability Pγ (0–1)",
        initial: "0.85",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 1,
      },
    ],
    courseIds: [
      "radiation-detection-measurement",
      "lab-measurement",
      "analytical-chemistry",
    ],
  },
  {
    id: "dnbr-quality-margin",
    category: "facilities-nuclear",
    title: "Quality-dependent DNBR margin",
    description:
      "Evaluate a local equilibrium-quality, uniform and Tong-corrected CHF proxy, local DNBR, allowable heat flux and margin to a synthetic screening bound for user-supplied cumulative power and local heat flux.",
    equation:
      "xe = xin + Q/(ṁhfg); q″CHF = q″CHF,0(1 − cx xe)(G/Gref)^0.35/Ftong; DNBR = q″CHF/q″local",
    equationTex:
      "\\begin{gathered} x_e = x_{\\text{in}} + \\frac{Q}{\\dot{m} h_{fg}}, \\quad q''_{\\text{CHF}} = \\frac{q''_{\\text{CHF},0}\\left(1 - c_x x_e\\right)\\left(G/G_{\\text{ref}}\\right)^{0.35}}{F_{\\text{Tong}}}, \\quad \\mathrm{DNBR} = \\frac{q''_{\\text{CHF}}}{q''_{\\text{local}}} \\end{gathered}",
    assumptions:
      "Local screening calculation with user-supplied cumulative power Q and local heat flux q″ at the state of interest. No axial profile, z position or cosine shape is inferred. The proxy omits spacer grids, cold-wall effects, transient stored heat, drift-flux void feedback and licensed CHF correlations. Teaching calculation only — never safety-analysis or licensing evidence.",
    fields: [
      {
        id: "qChf0",
        label: "Reference CHF proxy q″CHF,0 (MW/m²)",
        initial: "2.60",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "cx",
        label: "Quality sensitivity cx",
        initial: "1.80",
        minimum: 0,
        maximum: 5,
      },
      {
        id: "massFlux",
        label: "Mass flux G (kg/(m²·s))",
        initial: "2800",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "refMassFlux",
        label: "Reference mass flux Gref (kg/(m²·s))",
        initial: "2800",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "qualityIn",
        label: "Inlet equilibrium quality xin",
        initial: "-0.14",
        minimum: -1,
        maximum: 0.5,
      },
      {
        id: "massFlow",
        label: "Channel mass flow ṁ (kg/s)",
        initial: "0.320",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "hFg",
        label: "Latent heat hfg (MJ/kg)",
        initial: "1.150",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "powerAtZ",
        label: "Cumulative power to the local state Q (MW)",
        initial: "0.0840",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "qLocal",
        label: "Local heat flux q″ (MW/m²)",
        initial: "1.32",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "ftong",
        label: "Declared Tong factor FTong (≥1)",
        initial: "1.14",
        minimum: 1,
      },
      {
        id: "screen",
        label: "Synthetic MDNBR screening bound",
        initial: "1.40",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
    courseIds: ["nuclear-thermal-hydraulics-materials"],
  },
  {
    id: "natural-circulation-margin",
    category: "facilities-nuclear",
    title: "Closed-loop natural-circulation margin",
    description:
      "Estimate single-phase Boussinesq loop mass flow, core temperature rise, buoyancy head, hot-leg subcooling margin and passive decay-heat capacity.",
    equation:
      "ṁ = (2ρ₀²βgQ̇Δz/(cpRloop))^(1/3); ΔT = Q̇/(ṁcp); Δpbuoy = ρ₀βgΔTΔz",
    equationTex:
      "\\begin{gathered} \\dot{m} = \\left(\\frac{2\\rho_0^2\\beta_{\\text{th}} g \\dot{Q}\\Delta z_{\\text{th}}}{c_p R_{\\text{loop}}}\\right)^{1/3}, \\quad \\Delta T_{\\text{nc}} = \\frac{\\dot{Q}}{\\dot{m} c_p} \\ \\Delta p_{\\text{buoy}} = \\rho_0 \\beta_{\\text{th}} g \\Delta T_{\\text{nc}} \\Delta z_{\\text{th}} \\end{gathered}",
    assumptions:
      "Single-phase incompressible Boussinesq loop with constant lumped resistance, uniform core heating, elevated cooler and no flashing, geysering, gas binding or parallel-channel stagnation. Synthetic teaching model only — not passive-safety qualification or licensing evidence.",
    fields: [
      {
        id: "decayPower",
        label: "Decay-heat power Q̇ (MW)",
        initial: "10",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "dz",
        label: "Thermal-center separation Δzth (m)",
        initial: "8",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "rLoop",
        label: "Lumped loop resistance Rloop (m⁻⁴)",
        initial: "2500",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "rho0",
        label: "Reference density ρ₀ (kg/m³)",
        initial: "780",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "beta",
        label: "Thermal expansion βth (1/K)",
        initial: "0.0014",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 0.1,
      },
      {
        id: "cp",
        label: "Specific heat cp (J/(kg·K))",
        initial: "4500",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "gravity",
        label: "Gravitational acceleration g (m/s²)",
        initial: "9.81",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "tCold",
        label: "Core inlet temperature Tcold (°C)",
        initial: "250",
        minimum: -100,
        maximum: 1000,
      },
      {
        id: "tSat",
        label: "Saturation temperature at pressure Tsat (°C)",
        initial: "330",
        minimum: -100,
        maximum: 1000,
      },
    ],
    courseIds: ["nuclear-thermal-hydraulics-materials"],
  },

  {
    id: "decay-heat-shutdown-budget",
    category: "facilities-nuclear",
    title: "Decay-heat shutdown budget",
    description:
      "Estimate a single-exponential decay-heat proxy after shutdown, integrated removed energy, remaining energy and time to cross a declared screening threshold.",
    equation:
      "Q(t) = Q₀ f₀ exp(−t/τ); E(t) = Q₀ f₀ τ(1 − exp(−t/τ)); tthr = τ ln(Q₀ f₀/Qthr)",
    equationTex:
      "\\begin{gathered} Q(t) = Q_0 f_0 e^{-t/\\tau}, \\quad E(t) = Q_0 f_0 \\tau\\left(1-e^{-t/\\tau}\\right) \\\\ t_{\\text{thr}} = \\tau \\ln\\!\\left(\\frac{Q_0 f_0}{Q_{\\text{thr}}}\\right) \\end{gathered}",
    assumptions:
      "A single effective exponential is a screening surrogate for a multi-timescale decay-heat curve; it omits fission-product chains, actinide decay, shutdown-history corrections and feedback. It is not a reactor safety, licensing or emergency-planning calculation.",
    fields: [
      {
        id: "thermalPower",
        label: "Pre-shutdown thermal power Q₀ (MW)",
        initial: "3000",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "shutdownFraction",
        label: "Decay-heat fraction at shutdown f₀",
        initial: "0.065",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 1,
      },
      {
        id: "tauHours",
        label: "Effective decay-heat time constant τ (h)",
        initial: "2.5",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "elapsedHours",
        label: "Elapsed time after shutdown t (h)",
        initial: "1",
        minimum: 0,
      },
      {
        id: "thresholdMw",
        label: "Declared heat-removal screening threshold Qthr (MW)",
        initial: "10",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
    courseIds: [
      "nuclear-systems-integration-capstone",
      "nuclear-thermal-hydraulics-materials",
    ],
  },
  {
    id: "activation-saturation-activity",
    category: "facilities-nuclear",
    title: "Activation saturation & cooling activity",
    description:
      "Compute constant-flux activation production rate, saturation activity, build-up during irradiation and activity after a decay interval under a single-product model.",
    equation:
      "R = Nσφ; Asat = R; A(tirr) = Asat(1 − e^(−λtirr)); Acool = A(tirr)e^(−λtcool); λ = ln2/T₁/₂",
    equationTex:
      "\\begin{gathered} R = N\\sigma\\phi, \\quad A_{\\text{sat}} = R, \\quad A(t_{\\text{irr}}) = A_{\\text{sat}}\\left(1-e^{-\\lambda t_{\\text{irr}}}\\right) \\\\ A_{\\text{cool}} = A(t_{\\text{irr}})e^{-\\lambda t_{\\text{cool}}}, \\quad \\lambda = \\frac{\\ln 2}{T_{1/2}} \\end{gathered}",
    assumptions:
      "Constant flux and cross section, one target/product pair, no burn-up, self-shielding, competing reactions or branching, and activity measured at a well-defined cooling time. Synthetic teaching model only — not activation-analysis qualification, dosimetry, waste classification or licensing evidence.",
    fields: [
      {
        id: "targetAtomsE24",
        label: "Target atoms N (10²⁴ atoms)",
        initial: "1",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "crossSectionB",
        label: "Effective capture cross section σ (barns)",
        initial: "1",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "flux",
        label: "Constant particle flux φ (cm⁻²·s⁻¹)",
        initial: "1e13",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "halfLifeH",
        label: "Product half-life T₁/₂ (h)",
        initial: "2.7",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "irradiationH",
        label: "Irradiation time tirr (h)",
        initial: "2",
        minimum: 0,
      },
      {
        id: "coolingH",
        label: "Decay/cooling time tcool (h)",
        initial: "1",
        minimum: 0,
      },
    ],
    courseIds: [
      "nuclear-systems-integration-capstone",
      "radiation-detection-measurement",
    ],
  },
  {
    id: "fuel-pin-radial-conduction",
    category: "facilities-nuclear",
    title: "Fuel-pin radial conduction",
    description:
      "Estimate cylindrical fuel-pin volumetric heat generation, centerline temperature, mid-radius temperature, surface heat flux and margin to a declared centerline screening limit.",
    equation:
      "q''' = q′/(πR²); ΔT₀ = q′/(4πk); T(r) = Ts + q′(R² − r²)/(4πkR²); q″s = q′/(2πR)",
    equationTex:
      "\\begin{gathered} q''' = \\frac{q'}{\\pi R^2}, \\quad \\Delta T_0 = \\frac{q'}{4\\pi k}, \\quad T(r) = T_s + \\frac{q'}{4\\pi k}\\left(1-\\frac{r^2}{R^2}\\right) \\ q''_s = \\frac{q'}{2\\pi R} \\end{gathered}",
    assumptions:
      "Steady one-dimensional radial conduction in a solid cylindrical fuel region with uniform volumetric generation and constant conductivity; no gap, cladding, pellet cracking, redistribution, temperature-dependent k or restructuring. The centerline limit is a declared synthetic screening value, not a fuel-performance or safety limit.",
    fields: [
      {
        id: "linearPower",
        label: "Linear power q′ (kW/m)",
        initial: "18",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "fuelRadiusMm",
        label: "Fuel pellet radius R (mm)",
        initial: "4.5",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "conductivity",
        label: "Effective fuel conductivity k (W/(m·K))",
        initial: "3",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "surfaceTempC",
        label: "Fuel surface temperature Ts (°C)",
        initial: "400",
        minimum: -100,
        maximum: 3000,
      },
      {
        id: "screeningLimitC",
        label: "Declared centerline screening limit (°C)",
        initial: "1200",
        minimum: 0,
        maximum: 5000,
      },
    ],
    courseIds: [
      "nuclear-systems-integration-capstone",
      "nuclear-thermal-hydraulics-materials",
    ],
  },
  {
    id: "multilayer-shield-transmission",
    category: "facilities-nuclear",
    title: "Multilayer slab shield transmission",
    description:
      "Evaluate narrow-beam transmission through up to three slabs with layer thicknesses and linear attenuation coefficients, optional declared buildup factor, total optical depth and transmitted rate.",
    equation: "τtot = Σ μᵢxᵢ; T = B exp(−Σ μᵢxᵢ); Iout = I₀B exp(−Σ μᵢxᵢ)",
    equationTex:
      "\\begin{gathered} \\tau_{\\text{tot}} = \\sum_i \\mu_i x_i, \\quad T = B e^{-\\sum_i \\mu_i x_i} \\ I_{\\text{out}} = I_0 B e^{-\\sum_i \\mu_i x_i} \\end{gathered}",
    assumptions:
      "Narrow-beam exponential attenuation with one user-supplied effective buildup factor B for the whole stack; no material-specific buildup interpolation, oblique path, leakage, scattering albedo, streaming or source geometry. Synthetic teaching model only — not shield design, radiation protection or licensing evidence.",
    fields: [
      {
        id: "mu1",
        label: "Layer 1 linear attenuation μ₁ (cm⁻¹)",
        initial: "0.15",
        minimum: 0,
      },
      {
        id: "thickness1",
        label: "Layer 1 thickness x₁ (cm)",
        initial: "2",
        minimum: 0,
      },
      {
        id: "mu2",
        label: "Layer 2 linear attenuation μ₂ (cm⁻¹)",
        initial: "0.3",
        minimum: 0,
      },
      {
        id: "thickness2",
        label: "Layer 2 thickness x₂ (cm)",
        initial: "2",
        minimum: 0,
      },
      {
        id: "mu3",
        label: "Layer 3 linear attenuation μ₃ (cm⁻¹)",
        initial: "0.08",
        minimum: 0,
      },
      {
        id: "thickness3",
        label: "Layer 3 thickness x₃ (cm)",
        initial: "4",
        minimum: 0,
      },
      {
        id: "initialRate",
        label: "Incident rate I₀ (units/h)",
        initial: "1000",
        minimum: 0,
      },
      {
        id: "buildup",
        label: "Declared stack buildup factor B (≥1)",
        initial: "1.2",
        minimum: 1,
      },
    ],
    courseIds: [
      "nuclear-systems-integration-capstone",
      "radiation-detection-measurement",
    ],
  },

  {
    id: "qpcr-amplification-efficiency",
    category: "regenerative",
    title: "qPCR efficiency & ΔΔCt fold-change",
    description:
      "Compute PCR amplification efficiency from a standard-curve slope, idealized exponential copy number at cycle Ct, and relative fold-change from ΔΔCt.",
    equation: "E = 10^(−1/m) − 1; N(Ct) = N₀(1 + E)^Ct; FC = (1 + E)^(−ΔΔCt)",
    equationTex:
      "\\begin{gathered} E = 10^{-1/m} - 1, \\quad N(C_t) = N_0 (1 + E)^{C_t} \\\\ \\mathrm{FC} = (1 + E)^{-\\Delta\\Delta C_t} \\end{gathered}",
    assumptions:
      "Idealized constant-efficiency exponential amplification regime before reagent depletion or plateau phase, assuming matched primer efficiencies for ΔΔCt relative expression across a standard-curve slope m ∈ [−4.5, −2.5] (100% efficiency corresponds to m ≈ −3.3219). Synthetic teaching model only — not clinical diagnostics, assay validation, or viral-load release testing.",
    fields: [
      {
        id: "slope",
        label: "Standard-curve slope m (Ct per log₁₀ copies)",
        initial: "-3.32",
        minimum: -4.5,
        maximum: -2.5,
      },
      {
        id: "initialCopies",
        label: "Initial template copies N₀",
        initial: "1000",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "ct",
        label: "Evaluation cycle Ct",
        initial: "20",
        minimum: 0,
        maximum: 50,
      },
      {
        id: "deltaDeltaCt",
        label: "Relative ΔΔCt",
        initial: "-2.0",
        minimum: -40,
        maximum: 40,
      },
    ],
    courseIds: [
      "molecular-biology",
      "genetics",
      "gene-therapy",
      "biotherapeutic-manufacturing",
      "cell-culture-stem-cell-lab",
    ],
  },
  {
    id: "viral-vector-moi-poisson",
    category: "regenerative",
    title: "Viral-vector MOI & Poisson occupancy",
    description:
      "Evaluate synthetic Poisson transduction occupancy (zero-copy, transduced, single-copy, multi-copy, and exact k-copy fractions) from multiplicity of infection (MOI).",
    equation:
      "P(0) = e^(−MOI); P(≥1) = 1 − e^(−MOI); P(1) = MOI·e^(−MOI); P(≥2) = 1 − (1 + MOI)e^(−MOI); P(k) = MOI^k e^(−MOI)/k!",
    equationTex:
      "\\begin{gathered} P(0) = e^{-\\mathrm{MOI}}, \\quad P(\\ge 1) = 1 - e^{-\\mathrm{MOI}}, \\quad P(1) = \\mathrm{MOI}\\,e^{-\\mathrm{MOI}} \\\\ P(\\ge 2) = 1 - (1 + \\mathrm{MOI})e^{-\\mathrm{MOI}}, \\quad P(k) = \\frac{\\mathrm{MOI}^k e^{-\\mathrm{MOI}}}{k!} \\end{gathered}",
    assumptions:
      "Synthetic Poisson teaching model assuming independent, well-mixed, equally susceptible cells without receptor saturation, superinfection exclusion, or vector cytotoxicity. Strictly non-clinical and non-operational — does not supply gene-therapy dosing, clinical vector copy-number release limits, or biosafety protocols.",
    fields: [
      {
        id: "moi",
        label: "Multiplicity of infection (MOI)",
        initial: "1.5",
        minimum: 0,
        maximum: 100,
      },
      {
        id: "cellCount",
        label: "Cell count Ncells",
        initial: "1e6",
        minimum: 1,
      },
      {
        id: "targetK",
        label: "Target copy threshold k (integer ≥ 1)",
        initial: "1",
        minimum: 1,
        maximum: 100,
      },
    ],
    courseIds: [
      "gene-therapy",
      "immunology",
      "biotherapeutic-manufacturing",
      "stem-cell-biology",
      "regenerative-medicine",
    ],
  },
  {
    id: "nanocarrier-two-compartment-pk",
    category: "regenerative",
    title: "Nanocarrier 2-compartment PK & PEG brush",
    description:
      "Evaluate a synthetic bi-exponential two-compartment mass-balance curve, total exposure AUC, terminal half-life, and Flory-scaling PEG brush regime ratio.",
    equation:
      "C₁(t) = A e^(−αt) + B e^(−βt); AUC₀→∞ = A/α + B/β; t₁/₂,β = ln(2)/β; RF = a N^(3/5); Brush ratio = RF/D",
    equationTex:
      "\\begin{gathered} C_1(t) = A e^{-\\alpha t} + B e^{-\\beta t}, \\quad \\mathrm{AUC}_{0\\to\\infty} = \\frac{A}{\\alpha} + \\frac{B}{\\beta}, \\quad t_{1/2,\\beta} = \\frac{\\ln 2}{\\beta} \\\\ R_F = a N^{3/5}, \\quad \\text{Brush ratio} = \\frac{R_F}{D} \\end{gathered}",
    assumptions:
      "Strictly synthetic teaching two-compartment mass-balance and Flory good-solvent polymer scaling model (RF = a N^(3/5); RF/D > 1 indicates the brush regime in Flory scaling). Omits nonlinear clearance, tissue biodistribution, and biological variability — NOT clinical pharmacokinetics, human dosing, or therapeutic guidance.",
    fields: [
      {
        id: "ampA",
        label: "Distribution coefficient A (mg/L)",
        initial: "60",
        minimum: 0,
      },
      {
        id: "alpha",
        label: "Distribution rate α (1/h)",
        initial: "1.2",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "ampB",
        label: "Terminal coefficient B (mg/L)",
        initial: "40",
        minimum: 0,
      },
      {
        id: "beta",
        label: "Terminal elimination rate β (1/h)",
        initial: "0.15",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "timeH",
        label: "Evaluation time t (h)",
        initial: "4",
        minimum: 0,
      },
      {
        id: "monomerLength",
        label: "Monomer length a (nm)",
        initial: "0.35",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "degreeN",
        label: "Degree of polymerization N",
        initial: "45",
        minimum: 1,
      },
      {
        id: "graftSpacing",
        label: "Grafting spacing D (nm)",
        initial: "2.0",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
    courseIds: [
      "nanomedicine",
      "pharmacology",
      "drug-discovery-translation",
      "tissue-engineered-drug-discovery",
      "biomaterials",
    ],
  },
  {
    id: "planar-2link-kinematics-jacobian",
    category: "autonomous-labs",
    title: "Planar 2-link kinematics & Jacobian",
    description:
      "Compute planar 2-DOF forward kinematics, Jacobian determinant (manipulability), radial reach, and static joint torques from an applied end-effector force.",
    equation:
      "x = L₁cosθ₁ + L₂cos(θ₁+θ₂); y = L₁sinθ₁ + L₂sin(θ₁+θ₂); det(J) = L₁L₂sinθ₂; τ = JᵀF",
    equationTex:
      "\\begin{gathered} x = L_1\\cos\\theta_1 + L_2\\cos(\\theta_1 + \\theta_2), \\quad y = L_1\\sin\\theta_1 + L_2\\sin(\\theta_1 + \\theta_2) \\\\ \\det(J) = L_1 L_2 \\sin\\theta_2, \\quad \\boldsymbol{\\tau} = J^{\\top}\\mathbf{F} \\end{gathered}",
    assumptions:
      "Ideal rigid planar 2R serial manipulator with revolute joints in the horizontal plane (omits link gravity, inertia, Coriolis terms, joint friction, and actuator torque ceilings). Kinematic singularities occur at θ₂ = 0° (extended) and θ₂ = ±180° (folded), where det(J) = 0. Synthetic teaching model only — not robot controller sign-off or physical safety certification.",
    fields: [
      {
        id: "l1",
        label: "Link 1 length L₁ (m)",
        initial: "0.40",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "l2",
        label: "Link 2 length L₂ (m)",
        initial: "0.30",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "theta1Deg",
        label: "Shoulder angle θ₁ (°)",
        initial: "30",
        minimum: -360,
        maximum: 360,
      },
      {
        id: "theta2Deg",
        label: "Elbow angle θ₂ (°)",
        initial: "60",
        minimum: -180,
        maximum: 180,
      },
      { id: "fx", label: "Tip force Fx (N)", initial: "0" },
      { id: "fy", label: "Tip force Fy (N)", initial: "-10" },
    ],
    courseIds: [
      "robotics",
      "robotics-mechatronics",
      "autonomous-labs-automation",
      "mechanical-design",
      "dynamics",
    ],
  },
  {
    id: "cache-amat-amdahl-roofline",
    category: "autonomous-labs",
    title: "Cache AMAT, Amdahl & roofline",
    description:
      "Combine Amdahl parallel speedup, two-level cache Average Memory Access Time (AMAT), and roofline ridge-point throughput bounds.",
    equation:
      "S(p) = 1/[(1 − f) + f/p]; AMAT = t_hit + m₁(t_L2 + m₂ t_mem); I* = P_peak/B_mem; P = min(P_peak, I·B_mem)",
    equationTex:
      "\\begin{gathered} S(p) = \\frac{1}{(1 - f) + f/p}, \\quad \\mathrm{AMAT} = t_{\\text{hit}} + m_1\\left(t_{\\mathrm{L2}} + m_2\\, t_{\\text{mem}}\\right) \\\\ I^* = \\frac{P_{\\text{peak}}}{B_{\\text{mem}}}, \\quad P(I) = \\min\\!\\left(P_{\\text{peak}},\\; I\\cdot B_{\\text{mem}}\\right) \\end{gathered}",
    assumptions:
      "Idealized computer-architecture upper-bound models: Amdahl neglects synchronization and communication overheads, two-level AMAT assumes serial miss resolution without prefetching or memory-level parallelism, and the roofline uses a single peak compute and bandwidth ceiling. Synthetic teaching model only — not hardware benchmark certification or silicon sizing.",
    fields: [
      {
        id: "parallelFrac",
        label: "Parallel fraction f (0–1)",
        initial: "0.85",
        minimum: 0,
        maximum: 1,
      },
      {
        id: "workers",
        label: "Worker count p",
        initial: "8",
        minimum: 1,
      },
      {
        id: "l1HitNs",
        label: "L1 hit time thit (ns)",
        initial: "1",
        minimum: 0,
      },
      {
        id: "l1MissRate",
        label: "L1 miss rate m₁ (0–1)",
        initial: "0.05",
        minimum: 0,
        maximum: 1,
      },
      {
        id: "l2PenaltyNs",
        label: "L2 penalty tL2 (ns)",
        initial: "10",
        minimum: 0,
      },
      {
        id: "l2MissRate",
        label: "L2 miss rate m₂ (0–1)",
        initial: "0.20",
        minimum: 0,
        maximum: 1,
      },
      {
        id: "dramPenaltyNs",
        label: "DRAM penalty tmem (ns)",
        initial: "80",
        minimum: 0,
      },
      {
        id: "peakGflops",
        label: "Peak compute Ppeak (GFLOP/s)",
        initial: "200",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "memBwGbs",
        label: "Memory bandwidth Bmem (GB/s)",
        initial: "40",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "intensity",
        label: "Arithmetic intensity I (FLOP/B)",
        initial: "2.5",
        minimum: 0,
      },
    ],
    courseIds: [
      "computer-architecture-embedded-systems",
      "embedded-systems",
      "digital-electronics",
      "programming",
      "numerical-methods",
    ],
  },
  {
    id: "lumped-biot-heat-exchanger",
    category: "facilities-nuclear",
    title: "Lumped Biot transient & LMTD exchanger",
    description:
      "Evaluate the Biot number and lumped-capacitance thermal decay alongside counterflow log-mean temperature difference (LMTD) and heat duty.",
    equation:
      "Bi = h Lc / k; θ = exp(−Bi·Fo); ΔTlm = (ΔT₁ − ΔT₂)/ln(ΔT₁/ΔT₂); Q = U A ΔTlm",
    equationTex:
      "\\begin{gathered} \\mathrm{Bi} = \\frac{h L_c}{k}, \\quad \\theta(\\mathrm{Fo}) = e^{-\\mathrm{Bi}\\cdot\\mathrm{Fo}} \\\\ \\Delta T_{\\mathrm{lm}} = \\frac{\\Delta T_1 - \\Delta T_2}{\\ln(\\Delta T_1 / \\Delta T_2)}, \\quad Q = U A \\Delta T_{\\mathrm{lm}} \\end{gathered}",
    assumptions:
      "Lumped-capacitance transient analysis requires Bi < 0.1 for spatially uniform internal temperature; values Bi ≥ 0.1 incur internal conduction gradients. Counterflow LMTD assumes constant U, constant specific heats, negligible axial conduction, and no phase change (reduces continuously to ΔTlm = ΔT₁ when ΔT₁ = ΔT₂). Synthetic teaching model only — not thermal-hydraulic licensing or heat-exchanger fabrication design.",
    fields: [
      {
        id: "h",
        label: "Convection coefficient h (W/(m²·K))",
        initial: "50",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "lc",
        label: "Characteristic length Lc (m)",
        initial: "0.01",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "k",
        label: "Thermal conductivity k (W/(m·K))",
        initial: "15",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "fo",
        label: "Fourier number Fo",
        initial: "2.0",
        minimum: 0,
      },
      {
        id: "dt1",
        label: "Counterflow terminal ΔT₁ (K)",
        initial: "40",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "dt2",
        label: "Counterflow terminal ΔT₂ (K)",
        initial: "15",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "uCoeff",
        label: "Overall heat-transfer coefficient U (W/(m²·K))",
        initial: "400",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "area",
        label: "Heat-transfer area A (m²)",
        initial: "2.0",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
    courseIds: [
      "heat-mass-transfer",
      "thermodynamics",
      "transport",
      "chemical-engineering-foundations",
      "chemical-process-design-scale-up",
      "nuclear-thermal-hydraulics-materials",
    ],
  },
  {
    id: "euler-buckling-column-capacity",
    category: "facilities-nuclear",
    title: "Euler column buckling & yield capacity",
    description:
      "Compute radius of gyration, slenderness ratio, ideal Euler critical buckling load and stress, and governing yield-vs-buckling capacity.",
    equation:
      "rg = √(I/A); λ = KL/rg; Pcr = π²EI/(KL)²; σcr = Pcr/A; Pgov = min(Pcr, σy A)",
    equationTex:
      "\\begin{gathered} r_g = \\sqrt{\\frac{I}{A}}, \\quad \\lambda = \\frac{K L}{r_g}, \\quad P_{\\mathrm{cr}} = \\frac{\\pi^2 E I}{(K L)^2} \\\\ \\sigma_{\\mathrm{cr}} = \\frac{P_{\\mathrm{cr}}}{A}, \\quad P_{\\mathrm{gov}} = \\min\\!\\left(P_{\\mathrm{cr}},\\; \\sigma_y A\\right) \\end{gathered}",
    assumptions:
      "Ideal initially straight, concentrically loaded, elastic-perfectly-plastic prismatic column neglecting residual stresses, initial out-of-straightness, local flange/web buckling, and code resistance factors. Non-operational teaching model only — does NOT provide a structural PE stamp, AISC/Eurocode design capacity, or building-code safety rating.",
    fields: [
      {
        id: "modulusGpa",
        label: "Young’s modulus E (GPa)",
        initial: "200",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "areaM2",
        label: "Cross-sectional area A (m²)",
        initial: "0.002",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "inertiaM4",
        label: "Minimum second moment I (m⁴)",
        initial: "2.0e-6",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "lengthM",
        label: "Unsupported length L (m)",
        initial: "3.0",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "kFactor",
        label: "Effective-length factor K",
        initial: "1.0",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "yieldMpa",
        label: "Yield strength σy (MPa)",
        initial: "250",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
    courseIds: [
      "construction-engineering",
      "structural-design-site-systems",
      "mechanics-of-materials",
      "statics",
      "statics-materials",
    ],
  },
  {
    id: "boltzmann-partition-quantum-well",
    category: "foundational",
    title: "Quantum well & Boltzmann 2-level system",
    description:
      "Calculate 1D infinite square-well electron energy levels alongside canonical 2-level Boltzmann partition function, excited population, and Schottky heat capacity.",
    equation:
      "E₁ = h²/(8 mₑ L²); Eₙ = n² E₁; x = ΔE/(kBT); Z = 1 + g e^(−x); p₁ = g e^(−x)/Z; CV/kB = x² p₁(1 − p₁)",
    equationTex:
      "\\begin{gathered} E_1 = \\frac{h^2}{8 m_e L^2}, \\quad E_n = n^2 E_1, \\quad x = \\frac{\\Delta E}{k_B T} \\\\ Z = 1 + g e^{-x}, \\quad p_1 = \\frac{g e^{-x}}{Z}, \\quad \\frac{C_V}{k_B} = x^2 p_1 (1 - p_1) \\end{gathered}",
    assumptions:
      "Non-relativistic electron (me = 9.1093837015×10⁻³¹ kg, h = 6.62607015×10⁻³⁴ J·s) in a 1D infinite square well of width L paired with a canonical two-level system (non-degenerate ground state, upper degeneracy g, gap ΔE, kB = 8.617333262×10⁻⁵ eV/K). Synthetic statistical-quantum teaching model only — neglects finite-barrier tunneling, spin-orbit coupling, and inter-particle interactions.",
    fields: [
      {
        id: "wellWidthNm",
        label: "Well width L (nm)",
        initial: "1.0",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "quantumN",
        label: "Quantum level n (integer ≥ 1)",
        initial: "2",
        minimum: 1,
        maximum: 100,
      },
      {
        id: "gapEv",
        label: "Two-level energy gap ΔE (eV)",
        initial: "0.05",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "degeneracyG",
        label: "Upper-level degeneracy g",
        initial: "2",
        minimum: 1,
      },
      {
        id: "temperatureK",
        label: "Temperature T (K)",
        initial: "300",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
    courseIds: [
      "statistical-quantum-physics",
      "physical-chemistry",
      "general-chemistry-1",
      "biophysics",
      "materials-science",
    ],
  },
  {
    id: "optics-abbe-gaussian-snr",
    category: "foundational",
    title:
      "Microscope resolution (Abbe/Rayleigh), thin lens & fluorescence SNR",
    description:
      "Calculate diffraction-limited Abbe and Rayleigh lateral resolution, axial resolution proxy, Gaussian thin-lens image position and magnification, and fluorescence shot- plus read-noise SNR.",
    equation:
      "dAbbe = λ/(2 NA); dRayleigh = 0.61 λ/NA; dz = 2 n λ/NA²; 1/si = 1/f − 1/so; M = −si/so; SNR = Ns/√(Ns + Nbg + σr²)",
    equationTex:
      "\\begin{gathered} d_{\\mathrm{Abbe}} = \\frac{\\lambda}{2\\,\\mathrm{NA}}, \\quad d_{\\mathrm{Rayleigh}} = \\frac{0.61\\,\\lambda}{\\mathrm{NA}}, \\quad d_z = \\frac{2 n \\lambda}{\\mathrm{NA}^2} \\\\ \\frac{1}{s_i} = \\frac{1}{f} - \\frac{1}{s_o}, \\quad M = -\\frac{s_i}{s_o}, \\quad \\mathrm{SNR} = \\frac{N_s}{\\sqrt{N_s + N_{\\mathrm{bg}} + \\sigma_r^2}} \\end{gathered}",
    assumptions:
      "Ideal aberration-free, paraxial scalar diffraction with NA = n·sin θ ≤ n, thin-lens Gaussian optics (so ≠ f; positive si denotes a real image and negative si a virtual image), and unit-quantum-efficiency (QE = 1) Poisson photon shot noise plus uncorrelated Gaussian camera read noise. Limitations: omits dark current, EMCCD excess noise, spherical/chromatic aberrations, photobleaching, and tissue scattering. Synthetic optical teaching model only — non-operational, not clinical microscopy certification, laser-safety sign-off, or instrument calibration.",
    fields: [
      {
        id: "wavelengthNm",
        label: "Emission wavelength λ (nm)",
        initial: "520",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "na",
        label: "Objective numerical aperture NA",
        initial: "1.2",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "refractiveIndex",
        label: "Immersion refractive index n",
        initial: "1.33",
        minimum: 1,
      },
      {
        id: "focalLengthMm",
        label: "Thin-lens focal length f (mm)",
        initial: "50",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "objectDistMm",
        label: "Object distance so (mm)",
        initial: "75",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "signalPhotons",
        label: "Signal photons Ns (photons)",
        initial: "400",
        minimum: 0,
      },
      {
        id: "backgroundPhotons",
        label: "Background photons Nbg (photons)",
        initial: "40",
        minimum: 0,
      },
      {
        id: "readNoiseE",
        label: "Camera read noise σr (e⁻)",
        initial: "3.0",
        minimum: 0,
      },
    ],
    courseIds: [
      "optics-photonics-microscopy",
      "physics-em",
      "biophysics",
      "cell-biology",
    ],
  },
  {
    id: "microfluidic-poiseuille-peclet",
    category: "regenerative",
    title:
      "Microchannel Hagen–Poiseuille resistance, shear stress & Péclet mixing",
    description:
      "Compute wide-slit rectangular microchannel hydraulic resistance, Hagen–Poiseuille pressure drop, mean velocity, wall shear stress, Reynolds and Péclet numbers, and diffusive mixing length.",
    equation:
      "Rh = 12 μ L/(w h³); ΔP = Rh Q; U = Q/(w h); τw = 6 μ Q/(w h²); Re = ρ U Dh/μ; Pe = U w/D; Lmix = Pe·w",
    equationTex:
      "\\begin{gathered} R_h = \\frac{12\\mu L}{w h^3}, \\quad \\Delta P = R_h Q, \\quad U = \\frac{Q}{w h}, \\quad \\tau_w = \\frac{6\\mu Q}{w h^2} \\\\ D_h = \\frac{2 w h}{w + h}, \\quad \\mathrm{Re} = \\frac{\\rho U D_h}{\\mu}, \\quad \\mathrm{Pe} = \\frac{U w}{D}, \\quad L_{\\mathrm{mix}} = \\mathrm{Pe}\\,w \\end{gathered}",
    assumptions:
      "Steady, fully developed, incompressible, laminar Newtonian aqueous flow (ρ = 1000 kg/m³) in a rigid rectangular microchannel using the wide-slit parallel-plate resistance approximation (most accurate for shallow channels h ≪ w) and cross-width diffusive mixing scaling Lmix = (U w / D)·w for side-by-side co-flow. Limitations: neglects finite-aspect-ratio sidewall drag correction, PDMS elastic channel swelling, entrance/fitting losses, non-Newtonian shear thinning, and Taylor–Aris dispersion. Synthetic microfluidics teaching model only — non-operational, not medical-device fluidic qualification or cleanroom fabrication sign-off.",
    fields: [
      {
        id: "heightUm",
        label: "Channel height h (μm)",
        initial: "50",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "widthUm",
        label: "Channel width w (μm)",
        initial: "200",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "lengthMm",
        label: "Channel length L (mm)",
        initial: "20",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "flowRateUlMin",
        label: "Volumetric flow rate Q (μL/min)",
        initial: "10",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "viscosityMPaS",
        label: "Dynamic viscosity μ (mPa·s)",
        initial: "1.0",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "diffusivityUm2S",
        label: "Solute diffusivity D (μm²/s)",
        initial: "500",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
    courseIds: [
      "microfluidics-lab-on-a-chip",
      "fluid-mechanics",
      "bioreactors",
      "transport",
    ],
  },
  {
    id: "bioinformatics-fba-hill-fdr",
    category: "regenerative",
    title:
      "Gene-regulation Hill switch, sequence E-value & Benjamini–Hochberg FDR",
    description:
      "Evaluate cooperative Hill transcriptional activation, Karlin–Altschul sequence alignment E-value from bit-score and search space, and Benjamini–Hochberg false-discovery-rate p-value threshold.",
    equation:
      "θ = xⁿ/(Kⁿ + xⁿ); V = Vmax θ; s = n(1 − θ); log₂(EC₉₀/EC₁₀) = (log₂ 81)/n; E = (M·N)·2^(−S′); pBH = (k/m) α",
    equationTex:
      "\\begin{gathered} \\theta = \\frac{x^n}{K^n + x^n}, \\quad V = V_{\\max}\\,\\theta, \\quad s = n(1 - \\theta), \\quad \\log_2\\!\\left(\\frac{\\mathrm{EC}_{90}}{\\mathrm{EC}_{10}}\\right) = \\frac{\\log_2 81}{n} \\\\ E = (M N)\\,2^{-S'}, \\quad p_{\\mathrm{BH}} = \\frac{k}{m}\\,\\alpha \\end{gathered}",
    assumptions:
      "Equilibrium cooperative Hill activation without basal leak or transcription-factor depletion; Karlin–Altschul E-value uses effective search space M·N (entered in ×10⁶ residue-pairs) and alignment bit-score S′; Benjamini–Hochberg step-up threshold controls FDR at level α under independent or positively regression-dependent (PRDS) test statistics. Limitations: omits stochastic transcriptional bursting, chromatin accessibility, compositional sequence bias, and arbitrary multi-test dependence. Synthetic computational-biology teaching model only — non-operational, not clinical genomic variant calling or diagnostic reporting.",
    fields: [
      {
        id: "activatorNm",
        label: "Activator concentration x (nM)",
        initial: "60",
        minimum: 0,
      },
      {
        id: "kdNm",
        label: "Dissociation constant K (nM)",
        initial: "50",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "hillN",
        label: "Hill coefficient n",
        initial: "3",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 20,
      },
      {
        id: "vMax",
        label: "Max expression Vmax (a.u.)",
        initial: "100",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "searchSpaceM",
        label: "Database search space M·N (×10⁶ residues²)",
        initial: "100",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "bitScore",
        label: "Alignment bit-score S′ (bits)",
        initial: "36",
        minimum: 0,
        maximum: 900,
      },
      {
        id: "rankK",
        label: "Sorted p-value rank k (integer ≥ 1)",
        initial: "25",
        minimum: 1,
      },
      {
        id: "totalHypothesesM",
        label: "Total hypotheses m (integer ≥ k)",
        initial: "1000",
        minimum: 1,
      },
      {
        id: "fdrAlpha",
        label: "Target FDR α (0–1)",
        initial: "0.05",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 1,
      },
    ],
    courseIds: [
      "computational-biology-bioinformatics",
      "genetics",
      "molecular-biology",
      "statistics",
    ],
  },
  {
    id: "bayes-opt-gp-acquisition",
    category: "autonomous-labs",
    title:
      "Bayesian optimization UCB acquisition, F1/Dice metrics & ridge shrinkage",
    description:
      "Compute Gaussian-process Upper Confidence Bound (UCB) acquisition score and standardized improvement alongside binary F1, Dice-from-IoU equivalence, and 1D ridge shrinkage.",
    equation:
      "UCB = μ + κσ; z = (μ − fbest)/σ; F₁ = 2PR/(P + R); Dice = 2J/(1 + J); sridge = 1/(1 + λ/s²)",
    equationTex:
      "\\begin{gathered} \\mathrm{UCB} = \\mu + \\kappa\\sigma, \\quad z = \\frac{\\mu - f_{\\mathrm{best}}}{\\sigma}, \\quad F_1 = \\frac{2 P R}{P + R} \\\\ \\mathrm{Dice} = \\frac{2 J}{1 + J}, \\quad s_{\\mathrm{ridge}} = \\frac{1}{1 + \\lambda / s^2} \\end{gathered}",
    assumptions:
      "Single-point Gaussian-process predictive marginal (mean μ, std σ > 0, exploration weight κ ≥ 0), threshold-fixed binary precision/recall (F₁ = 0 when P = R = 0), exact Jaccard-to-Dice identity Dice = 2J/(1 + J), and 1D orthogonal singular-value ridge shrinkage 1/(1 + λ/s²) for normalized penalty ratio λ/s². Limitations: assumes well-calibrated Gaussian surrogate uncertainty without kernel misspecification, batch-acquisition correlation, or class-imbalance threshold tuning. Synthetic machine-learning teaching model only — non-operational, not autonomous closed-loop actuation, hardware safety gating, or clinical decision support.",
    fields: [
      {
        id: "gpMean",
        label: "GP posterior mean μ",
        initial: "0.78",
      },
      {
        id: "gpStd",
        label: "GP posterior std σ",
        initial: "0.12",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "kappa",
        label: "Exploration weight κ",
        initial: "2.0",
        minimum: 0,
      },
      {
        id: "fBest",
        label: "Incumbent best fbest",
        initial: "0.72",
      },
      {
        id: "precision",
        label: "Precision P (0–1)",
        initial: "0.85",
        minimum: 0,
        maximum: 1,
      },
      {
        id: "recall",
        label: "Recall R (0–1)",
        initial: "0.75",
        minimum: 0,
        maximum: 1,
      },
      {
        id: "iou",
        label: "True-positive IoU J (0–1)",
        initial: "0.65",
        minimum: 0,
        maximum: 1,
      },
      {
        id: "lambdaRatio",
        label: "Ridge penalty ratio λ/s² (≥ 0)",
        initial: "0.25",
        minimum: 0,
      },
    ],
    courseIds: [
      "machine-learning-autonomous-science",
      "autonomous-labs-automation",
      "numerical-methods",
      "statistics",
    ],
  },
  {
    id: "electrochem-nernst-butler-volmer",
    category: "facilities-nuclear",
    title:
      "Electrochemical Nernst potential, cell polarization & round-trip efficiency",
    description:
      "Evaluate Nernst open-circuit EMF, linearized ohmic plus Butler–Volmer polarization voltage drop, discharge power, ohmic heating, and coulombic-voltage round-trip energy efficiency.",
    equation:
      "E_oc = E° − (RT/(nF)) ln Q_rxn; η_tot = I(R_s + R_ct); V_d = E_oc − η_tot; P_d = V_d I; η_E = η_c (V_d / V_c); P_Ω = I² R_s",
    equationTex:
      "\\begin{gathered} E_{\\mathrm{oc}} = E^\\circ - \\frac{R T}{n F}\\ln Q_{\\mathrm{rxn}}, \\quad \\eta_{\\mathrm{tot}} = I(R_s + R_{\\mathrm{ct}}), \\quad V_d = E_{\\mathrm{oc}} - \\eta_{\\mathrm{tot}} \\\\ P_d = V_d I, \\quad \\eta_E = \\eta_c\\,\\frac{V_d}{V_c}, \\quad P_{\\Omega} = I^2 R_s \\end{gathered}",
    assumptions:
      "Isothermal single-step Nernst equilibrium (R = 8.314462618 J/(mol·K), F = 96485.33212 C/mol) with linearized low-overpotential Butler–Volmer charge-transfer resistance R_ct in series with ohmic resistance R_s (converted from mΩ to Ω) and constant mean charge terminal voltage V_c (physically valid cycling assumes V_c ≥ E_oc ≥ V_d). Limitations: neglects nonlinear Tafel/sinh activation kinetics at high current density, concentration/diffusion polarization, state-of-charge OCV hysteresis, self-heating feedback, and calendar/cycle aging. Synthetic electrochemical teaching model only — non-operational, not battery management system (BMS) protection, cell safety certification, or thermal-runaway qualification.",
    fields: [
      {
        id: "E0",
        label: "Standard cell EMF E° (V)",
        initial: "3.70",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "T",
        label: "Temperature T (K)",
        initial: "298.15",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "n",
        label: "Electrons transferred n (integer ≥ 1)",
        initial: "1",
        minimum: 1,
        maximum: 12,
      },
      {
        id: "qRxn",
        label: "Reaction quotient Q_rxn",
        initial: "2.0",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "I",
        label: "Discharge current I (A)",
        initial: "2.0",
        minimum: 0,
      },
      {
        id: "rS",
        label: "Ohmic series resistance R_s (mΩ)",
        initial: "250",
        minimum: 0,
      },
      {
        id: "rCt",
        label: "Charge-transfer resistance R_ct (mΩ)",
        initial: "150",
        minimum: 0,
      },
      {
        id: "etaC",
        label: "Coulombic efficiency η_c (%)",
        initial: "99",
        minimum: 0,
        maximum: 100,
      },
      {
        id: "vC",
        label: "Mean charge voltage V_c (V)",
        initial: "4.10",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
    courseIds: [
      "electrochemistry-batteries-energy-storage",
      "physical-chemistry",
      "general-chemistry-2",
      "power-systems-lab-energy",
    ],
  },
  {
    id: "manufacturing-taylor-mrr-abbe",
    category: "autonomous-labs",
    title:
      "CNC cutting speed (Taylor life), MRR, roughness & Abbe/thermal error",
    description:
      "Compute Taylor tool life, rectangular milling material removal rate, ideal geometric turning surface roughness, Abbe angular offset error, and linear thermal expansion drift.",
    equation:
      "T_life = (C/V)^(1/n); MRR = d·w·v_f / 1000; R_a = 1000·f_rev²/(32 r_nose); e_Abbe = 10⁻³ L_abbe θ; e_th = 10⁻³ L_abbe α ΔT; e_tot = e_Abbe + e_th",
    equationTex:
      "\\begin{gathered} T_{\\mathrm{life}} = \\left(\\frac{C}{V}\\right)^{1/n}, \\quad \\mathrm{MRR} = \\frac{d\\,w\\,v_f}{1000}, \\quad R_a = \\frac{1000\\,f_{\\mathrm{rev}}^2}{32\\,r_{\\mathrm{nose}}} \\\\ e_{\\mathrm{Abbe}} = 10^{-3} L_{\\mathrm{abbe}}\\,\\theta, \\quad e_{\\mathrm{th}} = 10^{-3} L_{\\mathrm{abbe}}\\,\\alpha\\,\\Delta T, \\quad e_{\\mathrm{tot}} = e_{\\mathrm{Abbe}} + e_{\\mathrm{th}} \\end{gathered}",
    assumptions:
      "Basic single-exponent Taylor wear relation V·Tⁿ = C (cutting speed V and constant C in m/min at 1 min), steady rectangular milling MRR = d·w·v_f/1000, ideal kinematic turning roughness R_a ≈ f_rev²/(32 r_nose) (for f_rev < 2 r_nose), small-angle Abbe error e_Abbe = L_abbe·θ, and uniform linear thermal expansion e_th = L_abbe·α·ΔT summed into a conservative worst-case linear error bound e_tot = e_Abbe + e_th without assuming statistical independence. Limitations: omits extended Taylor feed/depth exponents, spindle power and chatter stability lobes, tool runout, built-up edge, transient thermal gradients, and machine-tool geometric calibration maps. Synthetic precision-manufacturing teaching model only — non-operational, not CNC G-code certification, machining safety sign-off, or metrology inspection calibration.",
    fields: [
      {
        id: "V",
        label: "Cutting speed V (m/min)",
        initial: "150",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "cTaylor",
        label: "Taylor speed constant C (m/min)",
        initial: "300",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "nTaylor",
        label: "Taylor exponent n (0 < n ≤ 1)",
        initial: "0.25",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 1,
      },
      {
        id: "d",
        label: "Axial depth of cut d (mm)",
        initial: "2.0",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "w",
        label: "Radial width of cut w (mm)",
        initial: "10.0",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "vF",
        label: "Table feed rate v_f (mm/min)",
        initial: "400",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "fRev",
        label: "Feed per revolution f_rev (mm/rev)",
        initial: "0.12",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "rNose",
        label: "Tool nose radius r_nose (mm)",
        initial: "0.8",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "lAbbe",
        label: "Abbe offset arm L_abbe (mm)",
        initial: "120",
        minimum: 0,
      },
      {
        id: "thetaUrad",
        label: "Angular pitch error θ (μrad)",
        initial: "25",
        minimum: 0,
      },
      {
        id: "alphaPpm",
        label: "Thermal expansion CTE α (ppm/K)",
        initial: "11.7",
        minimum: 0,
      },
      {
        id: "dT",
        label: "Temperature shift ΔT (K)",
        initial: "2.0",
        minimum: 0,
      },
    ],
    courseIds: [
      "precision-manufacturing-open-hardware-fabrication",
      "materials-engineering-fabrication",
      "mechanical-design",
      "engineering-design-experimental-methods",
    ],
  },
  {
    id: "synbio-rbs-toggle-burden",
    category: "regenerative",
    title: "Genetic circuit Hill repression, fold-change & ribosomal burden",
    description:
      "Model cooperative Hill transcriptional repression with basal promoter leak, fold-repression dynamic range, and host ribosomal-burden growth attenuation.",
    equation:
      "Y_unburdened = V_max [f_leak + (1 − f_leak)/(1 + (R/K)ⁿ)]; FC = V_max / Y_unburdened; g_eff = g_0/(1 + b_load); Y_eff = Y_unburdened/(1 + b_load); Δg = 100·b_load/(1 + b_load)",
    equationTex:
      "\\begin{gathered} Y_{\\mathrm{unburdened}} = V_{\\max}\\!\\left(f_{\\mathrm{leak}} + \\frac{1 - f_{\\mathrm{leak}}}{1 + (R/K)^n}\\right), \\quad \\mathrm{FC} = \\frac{V_{\\max}}{Y_{\\mathrm{unburdened}}} \\\\ g_{\\mathrm{eff}} = \\frac{g_0}{1 + b_{\\mathrm{load}}}, \\quad Y_{\\mathrm{eff}} = \\frac{Y_{\\mathrm{unburdened}}}{1 + b_{\\mathrm{load}}}, \\quad \\Delta g_{\\%} = \\frac{100\\,b_{\\mathrm{load}}}{1 + b_{\\mathrm{load}}} \\end{gathered}",
    assumptions:
      "Steady-state cooperative Hill repression with constant basal leak fraction f_leak ∈ [0, 1] and lumped ribosomal-competition burden factor 1/(1 + b_load) attenuating both host growth rate g_0 and translational circuit output identically. Limitations: omits stochastic gene-expression noise, repressor dilution/degradation feedback, retroactivity from downstream load, plasmid copy-number variation, and multi-gene toggle bistability dynamics. Synthetic biological-circuit teaching model only — non-operational, not wet-lab strain design, biosafety risk assessment, or biomanufacturing release qualification.",
    fields: [
      {
        id: "R",
        label: "Repressor concentration R (nM)",
        initial: "80",
        minimum: 0,
      },
      {
        id: "K",
        label: "Dissociation constant K (nM)",
        initial: "40",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "n",
        label: "Hill coefficient n",
        initial: "2.0",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 20,
      },
      {
        id: "vMax",
        label: "Max promoter rate V_max (a.u./min)",
        initial: "100",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "fLeak",
        label: "Basal leak fraction f_leak (0–1)",
        initial: "0.05",
        minimum: 0,
        maximum: 1,
      },
      {
        id: "bLoad",
        label: "Ribosomal burden load b_load (≥ 0)",
        initial: "0.25",
        minimum: 0,
      },
      {
        id: "g0",
        label: "Baseline host growth rate g_0 (h⁻¹)",
        initial: "1.2",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
    courseIds: [
      "synthetic-biology-genetic-circuits",
      "molecular-biology",
      "computational-biology-bioinformatics",
      "bioreactors",
    ],
  },
  {
    id: "hvac-cleanroom-ach-psychrometrics",
    category: "facilities-nuclear",
    title: "Cleanroom particle decay (ACH/HEPA), envelope load & ERV recovery",
    description:
      "Compute HEPA-adjusted airborne particle decay rate, remaining particle fraction, 99% clean-up time, conductive envelope heat load, net sensible ventilation load, and energy-recovery ventilator (ERV) savings.",
    equation:
      "k_eff = ACH·(η_hepa/100); C(t)/C₀ = 100·exp(−k_eff·t/60); t_99 = 60 ln(100)/k_eff; Q_cond = U·A_env·ΔT/1000; Q_vent_net = (1 − ε_erv/100)·ρ c_p Q_vent ΔT; Q_saved = (ε_erv/100)·ρ c_p Q_vent ΔT",
    equationTex:
      "\\begin{gathered} k_{\\mathrm{eff}} = \\mathrm{ACH}\\,\\frac{\\eta_{\\mathrm{hepa}}}{100}, \\quad \\frac{C(t)}{C_0} = 100\\,\\exp\\!\\left(-k_{\\mathrm{eff}}\\frac{t}{60}\\right), \\quad t_{99} = \\frac{60\\ln 100}{k_{\\mathrm{eff}}} \\\\ Q_{\\mathrm{cond}} = \\frac{U A_{\\mathrm{env}} \\Delta T}{1000}, \\quad Q_{\\mathrm{vent,net}} = \\left(1 - \\frac{\\varepsilon_{\\mathrm{erv}}}{100}\\right)\\rho c_p Q_{\\mathrm{vent}}\\Delta T, \\quad Q_{\\mathrm{saved}} = \\frac{\\varepsilon_{\\mathrm{erv}}}{100}\\,\\rho c_p Q_{\\mathrm{vent}}\\Delta T \\end{gathered}",
    assumptions:
      "Well-mixed single-zone exponential airborne particle clearance with zero internal particle generation after t = 0 and uniform HEPA single-pass efficiency η_hepa; steady-state 1D conductive envelope heat transfer and dry-air sensible ventilation load using standard sea-level volumetric heat capacity ρ c_p = 1.206 kJ/(m³·K) (ρ = 1.2 kg/m³, c_p = 1.005 kJ/(kg·K)). Limitations: omits non-uniform airflow short-circuiting, continuous occupant particle shedding, latent dehumidification/psychrometric condensation enthalpy, solar/internal equipment gains, infiltration, and fan-power reheat. Synthetic cleanroom HVAC teaching model only — non-operational, not ISO 14644 cleanroom certification, ASHRAE compliance sign-off, or hospital/biosafety ventilation commissioning.",
    fields: [
      {
        id: "ACH",
        label: "Air changes per hour ACH (h⁻¹)",
        initial: "20",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "etaHepa",
        label: "HEPA filtration efficiency η_hepa (%)",
        initial: "99.97",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 100,
      },
      {
        id: "tMin",
        label: "Elapsed recovery time t_min (min)",
        initial: "10",
        minimum: 0,
      },
      {
        id: "aEnv",
        label: "Room envelope area A_env (m²)",
        initial: "120",
        minimum: 0,
      },
      {
        id: "U",
        label: "Composite U-value (W/(m²·K))",
        initial: "0.45",
        minimum: 0,
      },
      {
        id: "dT",
        label: "Indoor–outdoor ΔT (K)",
        initial: "15",
        minimum: 0,
      },
      {
        id: "epsErv",
        label: "ERV effectiveness ε_erv (%)",
        initial: "75",
        minimum: 0,
        maximum: 100,
      },
      {
        id: "qVent",
        label: "Ventilation flow Q_vent (m³/s)",
        initial: "0.5",
        minimum: 0,
      },
    ],
    courseIds: [
      "hvac-cleanrooms-environmental-control",
      "construction-engineering",
      "agriculture-construction-habitats",
      "lab-biosafety",
      "heat-mass-transfer",
    ],
  },
  {
    id: "semiconductor-pn-mosfet-lithography",
    category: "autonomous-labs",
    title: "MOSFET saturation transfer & Rayleigh lithography resolution",
    description:
      "Compute long-channel MOSFET saturation drain current and transconductance alongside Rayleigh photolithography minimum half-pitch and depth of focus.",
    equation:
      "V_ov = max(0, V_GS − V_th); I_D = ½ k_n V_ov²; g_m = k_n V_ov; R = k₁ λ / NA; DOF = k₂ λ / NA² (k₂ = 0.5)",
    equationTex:
      "\\begin{gathered} V_{\\mathrm{ov}} = \\max(0, V_{GS} - V_{\\mathrm{th}}), \\quad I_D = \\frac{1}{2} k_n V_{\\mathrm{ov}}^2, \\quad g_m = k_n V_{\\mathrm{ov}} \\\\ R = k_1 \\frac{\\lambda}{\\mathrm{NA}}, \\quad \\mathrm{DOF} = k_2 \\frac{\\lambda}{\\mathrm{NA}^2} \\quad (k_2 = 0.5) \\end{gathered}",
    assumptions:
      "Long-channel square-law n-MOSFET in saturation (V_DS ≥ V_GS − V_th, zero drain current in cutoff for V_GS ≤ V_th) with k_n = μ_n C_ox (W/L) in mA/V², paired with scalar Rayleigh photolithography half-pitch R = k₁λ/NA (single-exposure diffraction limit k₁ ≥ 0.25) and paraxial depth of focus DOF = k₂λ/NA² using k₂ = 0.5. Limitations: omits channel-length modulation, velocity saturation, subthreshold exponential leakage, mobility degradation, short-channel DIBL, high-NA vector polarization effects, and optical proximity correction (OPC). Synthetic semiconductor-device and microfabrication teaching model only — non-operational, not foundry PDK SPICE sign-off, cleanroom exposure recipe generation, or mask-tapeout qualification.",
    fields: [
      {
        id: "vGs",
        label: "Gate-source voltage V_GS (V)",
        initial: "1.8",
        minimum: 0,
      },
      {
        id: "vTh",
        label: "Threshold voltage V_th (V)",
        initial: "0.6",
        minimum: 0,
      },
      {
        id: "kN",
        label: "Transconductance parameter k_n (mA/V²)",
        initial: "2.0",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "wavelengthNm",
        label: "Exposure wavelength λ (nm)",
        initial: "193",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "na",
        label: "Projection numerical aperture NA",
        initial: "0.85",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 1.5,
      },
      {
        id: "k1",
        label: "Process factor k₁",
        initial: "0.40",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 2,
      },
    ],
    courseIds: [
      "semiconductor-devices-photonics-microfabrication",
      "analog-electronics",
      "digital-electronics",
      "optics-photonics-microscopy",
      "materials-science",
    ],
  },
  {
    id: "protein-folding-spr-library",
    category: "regenerative",
    title: "Protein thermal folding, SPR binding affinity & library coverage",
    description:
      "Compute two-state thermal folding stability and folded fraction alongside SPR dissociation constant, equilibrium ligand occupancy, and Poisson directed-evolution library coverage.",
    equation:
      "T_K = T + 273.15; T_m,K = T_m + 273.15; ΔG_fold(T) = −ΔH_m (1 − T_K / T_m,K); f_fold = 100 / (1 + exp(ΔG_fold / (R T_K))); K_D = (k_off / k_on) × 10⁹; θ = 100 [L] / (K_D + [L]); P_cov = 100 (1 − exp(−N / L))",
    equationTex:
      "\\begin{gathered} T_K = T + 273.15, \\quad T_{m,K} = T_m + 273.15, \\quad \\Delta G_{\\mathrm{fold}}(T) = -\\Delta H_m\\!\\left(1 - \\frac{T_K}{T_{m,K}}\\right) \\\\ f_{\\mathrm{fold}} = \\frac{100}{1 + \\exp\\!\\left(\\frac{\\Delta G_{\\mathrm{fold}}}{R T_K}\\right)}, \\quad K_D = \\frac{k_{\\mathrm{off}}}{k_{\\mathrm{on}}} \\times 10^9, \\quad \\theta = \\frac{100\\,[L]}{K_D + [L]}, \\quad P_{\\mathrm{cov}} = 100\\!\\left(1 - e^{-N/L}\\right) \\end{gathered}",
    assumptions:
      "Reversible two-state cooperative protein folding (U ⇌ F) with zero heat-capacity change (ΔC_p = 0) so ΔG_fold(T) = −ΔH_m(1 − T_K/T_m,K) is linear near T_m (R = 8.314462618 × 10⁻³ kJ/(mol·K), ΔH_m > 0 endothermic unfolding enthalpy); 1:1 Langmuir surface plasmon resonance (SPR) equilibrium binding K_D = (k_off/k_on) × 10⁹ nM without mass-transport limitation; and uniform-probability Poisson sampling with replacement for directed-evolution library coverage P_cov = 100(1 − exp(−N/L)). Limitations: neglects ΔC_p curvature and cold denaturation, irreversible aggregation or precipitation, folding intermediates, multivalent avidity or SPR baseline drift, and codon-degeneracy bias across variant libraries. Synthetic protein-engineering teaching model only — non-operational, not biotherapeutic stability release, clinical affinity assay certification, or wet-lab screening protocol sign-off.",
    fields: [
      {
        id: "tempC",
        label: "Assay temperature T (°C)",
        initial: "55",
        minimum: -50,
        maximum: 150,
      },
      {
        id: "tMeltC",
        label: "Melting temperature T_m (°C)",
        initial: "62",
        minimum: 0,
        maximum: 150,
      },
      {
        id: "dH",
        label: "Unfolding enthalpy ΔH_m at T_m (kJ/mol)",
        initial: "250",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "kOn",
        label: "SPR association rate k_on (M⁻¹s⁻¹)",
        initial: "100000",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "kOff",
        label: "SPR dissociation rate k_off (s⁻¹)",
        initial: "0.001",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "ligandNm",
        label: "Free ligand concentration [L] (nM)",
        initial: "25",
        minimum: 0,
      },
      {
        id: "screenedN",
        label: "Screened variants N",
        initial: "3000",
        minimum: 0,
      },
      {
        id: "libraryL",
        label: "Library diversity L",
        initial: "1000",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
    courseIds: [
      "protein-engineering-structural-bioinformatics",
      "biochemistry",
      "biophysics",
      "synthetic-biology-genetic-circuits",
      "medicinal-chemistry",
    ],
  },
  {
    id: "vision-stereo-depth-ransac",
    category: "autonomous-labs",
    title: "Stereo vision disparity, depth uncertainty & RANSAC trials",
    description:
      "Compute rectified stereo pixel disparity, quadratic standoff depth uncertainty, lateral pixel footprint, and minimum RANSAC iterations for a target confidence probability.",
    equation:
      "B = B_mm / 1000; d = f B / z; δz = 1000 z² δd / (f B); Δx = 1000 z / f; k = ⌈ln(1 − p) / ln(1 − wˢ)⌉ (k = 1 if w = 1)",
    equationTex:
      "\\begin{gathered} B = \\frac{B_{\\mathrm{mm}}}{1000}, \\quad d = \\frac{f B}{z}, \\quad \\delta z = \\frac{1000\\,z^2\\,\\delta d}{f B}, \\quad \\Delta x = \\frac{1000\\,z}{f} \\\\ k = \\left\\lceil \\frac{\\ln(1 - p)}{\\ln(1 - w^s)} \\right\\rceil \\quad (k = 1 \\text{ if } w = 1) \\end{gathered}",
    assumptions:
      "Ideal fronto-parallel rectified pinhole stereo pair with identical focal lengths f (px), baseline B = B_mm/1000 (m), first-order disparity error propagation δz ≈ 1000·z²δd/(fB) (mm), lateral pixel footprint Δx = 1000·z/f (mm/px), and independent random minimal-subset draws of integer size s with uniform inlier probability w for RANSAC (returning k = 1 when w = 1). Limitations: omits lens distortion, stereo rectification residual, finite-window block-matching bias, specular or textureless occlusion failures, finite-set sampling without replacement, and degenerate minimal configurations. Synthetic computer-vision and robotics perception teaching model only — non-operational, not autonomous-vehicle safety certification, collision-avoidance sign-off, or industrial metrology calibration.",
    fields: [
      {
        id: "focalPx",
        label: "Rectified focal length f (px)",
        initial: "800",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "baselineMm",
        label: "Stereo baseline B_mm (mm)",
        initial: "120",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "depthM",
        label: "Target standoff depth z (m)",
        initial: "2.0",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "dispErrPx",
        label: "Disparity uncertainty δd (px)",
        initial: "0.5",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "inlierFrac",
        label: "RANSAC inlier fraction w (0 < w ≤ 1)",
        initial: "0.6",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 1,
      },
      {
        id: "sampleSize",
        label: "Minimal model sample size s (integer 1–20)",
        initial: "4",
        minimum: 1,
        maximum: 20,
      },
      {
        id: "confProb",
        label: "Target RANSAC confidence p (0 < p < 1)",
        initial: "0.99",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 1,
      },
    ],
    courseIds: [
      "computer-vision-perception-autonomous-robotics",
      "robotics-mechatronics",
      "autonomous-labs-automation",
      "optics-photonics-microscopy",
      "machine-learning-autonomous-science",
    ],
  },
  {
    id: "water-ro-osmotic-uv-disinfection",
    category: "facilities-nuclear",
    title: "Reverse osmosis permeate flux & UV-C Chick–Watson disinfection",
    description:
      "Compute concentration-polarized membrane-wall osmotic pressure, net driving pressure, reverse osmosis permeate flux, and UV-C Chick–Watson log10 inactivation and percent reduction.",
    equation:
      "Π_wall = CP·Π_feed; NDP = max(0, ΔP − Π_wall); J_w = A_w·NDP; log₁₀(N₀/N) = k_UV F / ln(10); S = 100 exp(−k_UV F); R_UV = 100 (1 − exp(−k_UV F))",
    equationTex:
      "\\begin{gathered} \\Pi_{\\mathrm{wall}} = \\mathrm{CP}\\,\\Pi_{\\mathrm{feed}}, \\quad \\mathrm{NDP} = \\max(0, \\Delta P - \\Pi_{\\mathrm{wall}}), \\quad J_w = A_w\\,\\mathrm{NDP} \\\\ \\log_{10}\\!\\left(\\frac{N_0}{N}\\right) = \\frac{k_{\\mathrm{UV}} F}{\\ln 10}, \\quad S = 100\\,e^{-k_{\\mathrm{UV}} F}, \\quad R_{\\mathrm{UV}} = 100\\!\\left(1 - e^{-k_{\\mathrm{UV}} F}\\right) \\end{gathered}",
    assumptions:
      "Ideal solution-diffusion reverse osmosis (RO) membrane with negligible permeate osmotic pressure and zero hydraulic permeate backpressure, concentration-polarization wall osmotic pressure Π_wall = CP·Π_feed (CP ≥ 1), zero forward flux below Π_wall (NDP = max(0, ΔP − Π_wall)), and first-order single-population UV-C Chick–Watson disinfection kinetics in a well-mixed optically uniform fluence field (k_UV in natural-log basis cm²/mJ). Limitations: omits axial brine concentration increase along the vessel, salt passage and reflection-coefficient losses, membrane fouling or scaling decline, pump hydraulic efficiency, UV reactor fluence distribution and shadowing, turbidity transmittance attenuation, and microbial tailing or photoreactivation. Synthetic closed-loop water-treatment teaching model only — non-operational, not potable-water regulatory compliance, EPA/NSF UV validation, or membrane plant design sign-off.",
    fields: [
      {
        id: "feedBar",
        label: "Feed transmembrane pressure ΔP (bar)",
        initial: "55",
        minimum: 0,
      },
      {
        id: "osmoticBar",
        label: "Bulk feed osmotic pressure Π_feed (bar)",
        initial: "25",
        minimum: 0,
      },
      {
        id: "permCoeff",
        label: "Water permeability A_w (LMH (L/(m²·h))/bar)",
        initial: "1.2",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "cpModulus",
        label: "Concentration polarization modulus CP (≥ 1)",
        initial: "1.15",
        minimum: 1,
      },
      {
        id: "fluenceMjCm2",
        label: "UV-C fluence F (mJ/cm²)",
        initial: "40",
        minimum: 0,
      },
      {
        id: "kUv",
        label: "UV-C inactivation constant k_UV (cm²/mJ)",
        initial: "0.23",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
    courseIds: [
      "water-resources-closed-loop-environmental-engineering",
      "fluid-mechanics",
      "chemical-engineering-foundations",
      "hvac-cleanrooms-environmental-control",
      "agriculture-construction-habitats",
    ],
  },
];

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
    case "dose-response-hill-binding": {
      const theta =
        values.ligand === 0
          ? 0
          : values.ligand >= values.kd
            ? 1 / (1 + (values.kd / values.ligand) ** values.hillN)
            : (values.ligand / values.kd) ** values.hillN /
              (1 + (values.ligand / values.kd) ** values.hillN);
      const pKd = -Math.log10(values.kd * 1e-9);
      const spanRatio = 81 ** (1 / values.hillN);
      result = [
        {
          label: "Fractional receptor occupancy θ",
          value: theta * 100,
          unit: "%",
        },
        {
          label: "Synthetic assay response E",
          value: values.eMax * theta,
          unit: "%",
        },
        { label: "Affinity index pKd", value: pKd, unit: "" },
        { label: "Dynamic-range ratio EC90/EC10", value: spanRatio, unit: "" },
      ];
      break;
    }
    case "cell-population-doublings-passage": {
      const ratio = values.finalCells / values.initialCells;
      const deltaPdl = Math.log2(ratio);
      const mu = Math.log(ratio) / values.elapsedHours;
      const splitRatio = values.finalCells / values.targetSeed;
      result = [
        { label: "Population doublings ΔPDL", value: deltaPdl, unit: "" },
        {
          label: "Updated cumulative PDL",
          value: values.priorPdl + deltaPdl,
          unit: "",
        },
        { label: "Specific growth rate μ", value: mu, unit: "1/h" },
      ];
      if (values.finalCells > values.initialCells) {
        result.push({
          label: "Population doubling time td",
          value: values.elapsedHours / deltaPdl,
          unit: "h",
        });
      }
      result.push({
        label: "Next-passage split ratio Nf/Nseed",
        value: splitRatio,
        unit: "",
      });
      break;
    }
    case "hardy-weinberg-chi-square": {
      for (const id of ["nAA", "nAa", "naa"] as const) {
        if (!Number.isInteger(values[id])) {
          throw new Error(
            `${tool.fields.find((field) => field.id === id)!.label} must be an integer.`,
          );
        }
      }
      const total = values.nAA + values.nAa + values.naa;
      if (total <= 0) {
        throw new Error("Total observed individuals N must be greater than 0.");
      }
      const p = (2 * values.nAA + values.nAa) / (2 * total);
      const q = 1 - p;
      const eAA = total * p * p;
      const eAa = 2 * total * p * q;
      const eaa = total * q * q;
      result = [
        { label: "Major/reference allele frequency p", value: p, unit: "" },
        { label: "Alternate allele frequency q", value: q, unit: "" },
        { label: "Expected homozygotes E(AA)", value: eAA, unit: "" },
        { label: "Expected heterozygotes E(Aa)", value: eAa, unit: "" },
        { label: "Expected homozygotes E(aa)", value: eaa, unit: "" },
        {
          label: "Observed heterozygosity Hobs",
          value: values.nAa / total,
          unit: "",
        },
        { label: "Expected heterozygosity Hexp", value: 2 * p * q, unit: "" },
      ];
      if (p > 0 && q > 0) {
        const chiSq =
          (values.nAA - eAA) ** 2 / eAA +
          (values.nAa - eAa) ** 2 / eAa +
          (values.naa - eaa) ** 2 / eaa;
        result.push({
          label: "Pearson χ² statistic (1 df)",
          value: chiSq,
          unit: "",
        });
      }
      break;
    }
    case "beer-lambert-lod-calibration": {
      const transmittance = 10 ** -values.absorbance * 100;
      const concUm =
        (values.absorbance / (values.epsilon * values.pathLength)) * 1e6;
      const lodUm = (3.3 * values.blankSd) / values.slope;
      const loqUm = (10 * values.blankSd) / values.slope;
      result = [
        { label: "Percent transmittance T", value: transmittance, unit: "%" },
        { label: "Estimated concentration c", value: concUm, unit: "μM" },
        { label: "Calibration LOD (3.3σ/m)", value: lodUm, unit: "μM" },
        { label: "Calibration LOQ (10σ/m)", value: loqUm, unit: "μM" },
      ];
      break;
    }
    case "arrhenius-eyring-kinetics": {
      const rKj = 8.314462618e-3;
      const ratio = Math.exp(
        (-values.ea / rKj) * (1 / values.t2 - 1 / values.t1),
      );
      const k2 = values.k1 * ratio;
      const halfLife = Math.LN2 / k2;
      const q10 = Math.exp(
        (values.ea / rKj) * (10 / (values.t1 * (values.t1 + 10))),
      );
      result = [
        { label: "Rate constant ratio k2/k1", value: ratio, unit: "" },
        { label: "Target rate constant k2", value: k2, unit: "1/s" },
        { label: "First-order half-life at T2", value: halfLife, unit: "s" },
        { label: "Local Q10 factor around T1", value: q10, unit: "" },
        {
          label: "Activation energy Ea (kcal/mol)",
          value: values.ea / 4.184,
          unit: "kcal/mol",
        },
      ];
      break;
    }
    case "rlc-impedance-resonance": {
      const lH = values.inductance * 1e-3;
      const cF = values.capacitance * 1e-6;
      const f0 = 1 / (2 * Math.PI * Math.sqrt(lH * cF));
      const omega = 2 * Math.PI * values.frequency;
      const xL = omega * lH;
      const xC = 1 / (omega * cF);
      const netReactance = xL - xC;
      const zMag = Math.hypot(values.resistance, netReactance);
      const phaseDeg =
        (Math.atan2(netReactance, values.resistance) * 180) / Math.PI;
      const qFactor = (1 / values.resistance) * Math.sqrt(lH / cF);
      const bandwidth = f0 / qFactor;
      result = [
        { label: "Resonant frequency f0", value: f0, unit: "Hz" },
        { label: "Inductive reactance XL", value: xL, unit: "Ω" },
        { label: "Capacitive reactance XC", value: xC, unit: "Ω" },
        { label: "Impedance magnitude |Z|", value: zMag, unit: "Ω" },
        { label: "Impedance phase angle φ", value: phaseDeg, unit: "°" },
        { label: "Quality factor Q", value: qFactor, unit: "" },
        { label: "−3 dB resonance bandwidth", value: bandwidth, unit: "Hz" },
      ];
      break;
    }
    case "opamp-gain-gbw-margin": {
      const topology = input.topology ?? "non-inverting";
      if (!["non-inverting", "inverting"].includes(topology)) {
        throw new Error("Select a declared op-amp feedback topology.");
      }
      const noiseGain = 1 + values.rf / values.rin;
      const signalGain =
        topology === "inverting" ? -(values.rf / values.rin) : noiseGain;
      const bwKhz = (values.gbwMhz * 1000) / noiseGain;
      const fullPowerKhz =
        (values.slewRate * 1e6) / (2 * Math.PI * values.vPeak) / 1e3;
      result = [
        {
          label: "Ideal closed-loop signal gain ACL",
          value: signalGain,
          unit: "V/V",
        },
        { label: "Noise gain 1/β", value: noiseGain, unit: "V/V" },
        {
          label: "Small-signal −3 dB bandwidth",
          value: bwKhz,
          unit: "kHz",
        },
        {
          label: "Full-power slew-rate bandwidth",
          value: fullPowerKhz,
          unit: "kHz",
        },
      ];
      break;
    }
    case "digital-logic-timing-power": {
      const tMin = values.tcqNs + values.tCombMaxNs + values.tSetupNs;
      const setupSlack = values.clockPeriodNs - tMin;
      const holdSlack = values.tcqNs + values.tCombMinNs - values.tHoldNs;
      const fTargetHz = 1e9 / values.clockPeriodNs;
      const pDynMw =
        values.activity *
        (values.capPf * 1e-12) *
        values.vdd *
        values.vdd *
        fTargetHz *
        1e3;
      result = [
        { label: "Minimum clock period Tmin", value: tMin, unit: "ns" },
        { label: "Setup timing slack", value: setupSlack, unit: "ns" },
        { label: "Hold timing slack", value: holdSlack, unit: "ns" },
      ];
      if (tMin > 0) {
        result.push({
          label: "Maximum clock frequency fmax",
          value: 1000 / tMin,
          unit: "MHz",
        });
      }
      result.push({
        label: "Dynamic CMOS power Pdyn",
        value: pDynMw,
        unit: "mW",
      });
      break;
    }
    case "projectile-harmonic-dynamics": {
      const omegaN = Math.sqrt(values.stiffness / values.mass);
      const period = (2 * Math.PI) / omegaN;
      const cCrit = 2 * Math.sqrt(values.stiffness * values.mass);
      const zeta = values.damping / cCrit;
      const energy = 0.5 * values.stiffness * values.initialDisp ** 2;
      const aMax = omegaN * omegaN * values.initialDisp;
      result = [
        { label: "Natural frequency ωn", value: omegaN, unit: "rad/s" },
        { label: "Undamped period T0", value: period, unit: "s" },
        { label: "Critical damping cc", value: cCrit, unit: "N·s/m" },
        { label: "Damping ratio ζ", value: zeta, unit: "" },
        { label: "Initial elastic energy E0", value: energy, unit: "J" },
        { label: "Peak undamped acceleration amax", value: aMax, unit: "m/s²" },
      ];
      if (zeta < 1) {
        result.push({
          label: "Damped frequency ωd",
          value: omegaN * Math.sqrt(1 - zeta * zeta),
          unit: "rad/s",
        });
      }
      break;
    }
    case "matrix-2x2-eigen-condition": {
      const trace = values.a + values.d;
      const det = values.a * values.d - values.b * values.c;
      const frob = Math.hypot(values.a, values.b, values.c, values.d);
      const disc = trace * trace - 4 * det;
      const s1 =
        values.a * values.a +
        values.b * values.b +
        values.c * values.c +
        values.d * values.d;
      const rad = Math.sqrt(Math.max(0, s1 * s1 - 4 * det * det));
      const sigmaMax = Math.sqrt(0.5 * (s1 + rad));
      const sigmaMin = Math.sqrt(Math.max(0, 0.5 * (s1 - rad)));
      result = [
        { label: "Trace tr(A)", value: trace, unit: "" },
        { label: "Determinant det(A)", value: det, unit: "" },
        { label: "Frobenius norm ‖A‖F", value: frob, unit: "" },
      ];
      if (disc >= 0) {
        const root = Math.sqrt(disc);
        result.push(
          {
            label: "Real eigenvalue λ1",
            value: 0.5 * (trace + root),
            unit: "",
          },
          {
            label: "Real eigenvalue λ2",
            value: 0.5 * (trace - root),
            unit: "",
          },
        );
      } else {
        result.push(
          {
            label: "Complex eigenvalue real part",
            value: 0.5 * trace,
            unit: "",
          },
          {
            label: "Complex eigenvalue imaginary part (±)",
            value: 0.5 * Math.sqrt(-disc),
            unit: "",
          },
        );
      }
      result.push(
        { label: "Largest singular value σmax", value: sigmaMax, unit: "" },
        { label: "Smallest singular value σmin", value: sigmaMin, unit: "" },
      );
      if (sigmaMin > 1e-12 * Math.max(1, sigmaMax)) {
        result.push({
          label: "2-norm condition number κ2(A)",
          value: sigmaMax / sigmaMin,
          unit: "",
        });
      }
      break;
    }
    case "numerical-ode-stability-error": {
      if (!Number.isInteger(values.stepsN)) {
        throw new Error(
          "Number of steps N must be an integer between 1 and 500.",
        );
      }
      const z = values.lambda * values.stepH;
      const tEnd = values.stepsN * values.stepH;
      const yExact = values.y0 * Math.exp(-values.lambda * tEnd);
      const ampFe = Math.abs(1 - z);
      const yFe = values.y0 * (1 - z) ** values.stepsN;
      const gRk4 = 1 - z + (z * z) / 2 - (z * z * z) / 6 + z ** 4 / 24;
      const yRk4 = values.y0 * gRk4 ** values.stepsN;
      result = [
        { label: "Dimensionless step hλ", value: z, unit: "" },
        { label: "Forward Euler |1 − hλ|", value: ampFe, unit: "" },
        { label: "Exact solution y(Nh)", value: yExact, unit: "" },
        { label: "Forward Euler y_FE(Nh)", value: yFe, unit: "" },
        {
          label: "Forward Euler absolute error",
          value: Math.abs(yFe - yExact),
          unit: "",
        },
        { label: "Classical RK4 y_RK4(Nh)", value: yRk4, unit: "" },
        {
          label: "Classical RK4 absolute error",
          value: Math.abs(yRk4 - yExact),
          unit: "",
        },
      ];
      break;
    }
    case "sample-size-confidence-interval": {
      if (!Number.isInteger(values.nCurrent)) {
        throw new Error("Current sample size n must be an integer at least 2.");
      }
      const se = values.sd / Math.sqrt(values.nCurrent);
      const zAlpha = 1.959963984540054;
      const zBeta = 0.8416212335729143;
      const halfWidth95 = zAlpha * se;
      const cohensD = values.targetDelta / values.sd;
      const nPerArm = Math.ceil(
        (2 * (zAlpha + zBeta) ** 2) / (cohensD * cohensD),
      );
      result = [
        { label: "Standard error SE = s/√n", value: se, unit: "" },
        {
          label: "Large-sample 95% CI half-width",
          value: halfWidth95,
          unit: "",
        },
        {
          label: "Standardized effect size (Cohen’s d)",
          value: cohensD,
          unit: "",
        },
        {
          label: "Approximate n per arm (α=0.05, 80% power)",
          value: nPerArm,
          unit: "subjects/arm",
        },
      ];
      break;
    }
    case "exponential-logistic-growth": {
      const expProj = values.n0 * Math.exp(values.rateR * values.timeT);
      const ratio = (values.carryingK - values.n0) / values.n0;
      const logProj =
        values.carryingK / (1 + ratio * Math.exp(-values.rateR * values.timeT));
      const doubling = Math.LN2 / values.rateR;
      const instRate =
        values.rateR * logProj * (1 - logProj / values.carryingK);
      result = [
        { label: "Exponential projection Nexp(t)", value: expProj, unit: "" },
        { label: "Logistic projection Nlog(t)", value: logProj, unit: "" },
        { label: "Initial doubling time ln(2)/r", value: doubling, unit: "" },
        {
          label: "Instantaneous logistic rate dN/dt",
          value: instRate,
          unit: "1/time",
        },
      ];
      if (values.carryingK > values.n0) {
        result.push({
          label: "Inflection time t*",
          value: Math.log(ratio) / values.rateR,
          unit: "",
        });
      }
      break;
    }
    case "bolt-preload-shaft-torsion": {
      const dM = values.diameterMm * 1e-3;
      const area = (Math.PI * dM * dM) / 4;
      const polarJ = (Math.PI * dM ** 4) / 32;
      const sigmaAxialMpa = values.axialForce / area / 1e6;
      const tauMaxMpa = (values.torque * (dM / 2)) / polarJ / 1e6;
      const twistDeg =
        ((values.torque * values.lengthM) /
          (values.shearModGpa * 1e9 * polarJ)) *
        (180 / Math.PI);
      const vonMisesMpa = Math.hypot(sigmaAxialMpa, Math.sqrt(3) * tauMaxMpa);
      result = [
        { label: "Polar moment of area J", value: polarJ * 1e8, unit: "cm⁴" },
        { label: "Axial tensile stress σa", value: sigmaAxialMpa, unit: "MPa" },
        {
          label: "Maximum torsional shear τmax",
          value: tauMaxMpa,
          unit: "MPa",
        },
        { label: "Elastic twist angle θ", value: twistDeg, unit: "°" },
        {
          label: "von Mises equivalent stress σvM",
          value: vonMisesMpa,
          unit: "MPa",
        },
      ];
      if (vonMisesMpa > 0) {
        result.push({
          label: "Elastic yield factor σy/σvM",
          value: values.yieldMpa / vonMisesMpa,
          unit: "",
        });
      }
      break;
    }
    case "bioethics-dp-fdr-budget": {
      if (!Number.isInteger(values.queries)) {
        throw new Error(
          "Sequential queries k must be an integer between 1 and 100.",
        );
      }
      if (values.prior >= 1) {
        throw new Error(
          "Prior true-hypothesis prevalence π must be strictly less than 1.",
        );
      }
      const epsTotal = values.epsQuery * values.queries;
      const expEps = Math.exp(epsTotal);
      const pMaxPct = (expEps / (1 + expEps)) * 100;
      const tp = values.prior * values.power;
      const fp = (1 - values.prior) * values.alpha;
      const ppvPct = (tp / (tp + fp)) * 100;
      const fdrPct = 100 - ppvPct;
      result = [
        {
          label: "Total sequential privacy budget εtot",
          value: epsTotal,
          unit: "",
        },
        {
          label: "Worst-case DP membership bound Pmax (50% prior)",
          value: pMaxPct,
          unit: "%",
        },
        {
          label: "Bayesian positive predictive value PPV",
          value: ppvPct,
          unit: "%",
        },
        {
          label: "Bayesian false discovery rate FDR",
          value: fdrPct,
          unit: "%",
        },
      ];
      break;
    }
    case "biosafety-ach-bigelow-clearance": {
      const remainingPct =
        100 * Math.exp(-values.ach * (values.roomTimeMin / 60));
      const t99Min = (60 * Math.log(100)) / values.ach;
      const t999Min = (60 * Math.log(1000)) / values.ach;
      const logReduction = values.holdTimeMin / values.dValueMin;
      const finalLogN = values.initialLogN - logReduction;
      result = [
        {
          label: "Airborne concentration remaining C(t)/C₀",
          value: remainingPct,
          unit: "%",
        },
        {
          label: "Time to 99% room clearance (t₉₉)",
          value: t99Min,
          unit: "min",
        },
        {
          label: "Time to 99.9% room clearance (t₉₉.₉)",
          value: t999Min,
          unit: "min",
        },
        {
          label: "Isothermal Bigelow log₁₀ reduction",
          value: logReduction,
          unit: "log₁₀",
        },
        {
          label: "Post-hold log₁₀ survivors (synthetic)",
          value: finalLogN,
          unit: "log₁₀",
        },
      ];
      break;
    }
    case "bateman-decay-counting": {
      const l1 = Math.LN2 / values.parentHalfLife;
      const l2 = Math.LN2 / values.daughterHalfLife;
      const t = values.elapsedTime;
      const tcH = values.countTime / 3600;
      const e1 = Math.exp(-l1 * t);
      const e1e = Math.exp(-l1 * (t + tcH));
      const e2 = Math.exp(-l2 * t);
      const e2e = Math.exp(-l2 * (t + tcH));
      const A1 = values.parentActivity * e1;
      let A2: number;
      let int1 = (e1 - e1e) / l1;
      let int2: number;
      if (Math.abs(l2 - l1) <= 1e-8 * Math.max(l1, l2)) {
        A2 = values.parentActivity * l1 * t * e1;
        int2 =
          values.parentActivity *
          l1 *
          ((t / l1 + 1 / (l1 * l1)) * e1 -
            ((t + tcH) / l1 + 1 / (l1 * l1)) * e1e);
        int1 = values.parentActivity * int1;
      } else {
        const coef = (values.parentActivity * l2) / (l2 - l1);
        A2 = coef * (e1 - e2);
        int2 = coef * ((e1 - e1e) / l1 - (e2 - e2e) / l2);
        int1 = values.parentActivity * int1;
      }
      const counts = values.efficiency * (int1 + int2) * 3600;
      result = [
        { label: "Parent decay constant λ₁", value: l1, unit: "1/h" },
        { label: "Daughter decay constant λ₂", value: l2, unit: "1/h" },
        {
          label: "Parent activity at window start A₁(t)",
          value: A1,
          unit: "Bq",
        },
        {
          label: "Daughter activity at window start A₂(t)",
          value: A2,
          unit: "Bq",
        },
        { label: "Total activity at window start", value: A1 + A2, unit: "Bq" },
        {
          label: "Expected detector counts in window",
          value: counts,
          unit: "counts",
        },
      ];
      break;
    }
    case "one-group-inhour-prompt-jump": {
      const rho = values.rhoPcm * 1e-5;
      if (rho <= 0)
        throw new Error(
          "Reactivity ρ must be strictly positive for a stable-period calculation.",
        );
      if (rho >= values.betaEff)
        throw new Error(
          "This one-group prompt-jump model requires sub-prompt reactivity ρ < βeff.",
        );
      const a = values.promptGenTime;
      const b = values.lambda * a + values.betaEff - rho;
      const c = -rho * values.lambda;
      const omega = (-b + Math.sqrt(b * b - 4 * a * c)) / (2 * a);
      const period = 1 / omega;
      const promptJump = values.betaEff / (values.betaEff - rho);
      const dollars = rho / values.betaEff;
      const promptMarginPcm = (values.betaEff - rho) * 1e5;
      result = [
        { label: "Reactivity in dollars ρ/βeff", value: dollars, unit: "$" },
        {
          label: "Prompt-jump amplitude βeff/(βeff − ρ)",
          value: promptJump,
          unit: "",
        },
        { label: "Asymptotic growth rate ω", value: omega, unit: "1/s" },
        {
          label: "Asymptotic reactor period T = 1/ω",
          value: period,
          unit: "s",
        },
        {
          label: "Prompt-critical margin βeff − ρ",
          value: promptMarginPcm,
          unit: "pcm",
        },
      ];
      break;
    }
    case "counting-statistics-mda": {
      const tau = values.deadTimeUs * 1e-6;
      const grossObserved = values.grossCounts / values.grossTime;
      const backgroundObserved =
        values.backgroundCounts / values.backgroundTime;
      if (grossObserved * tau >= 1 || backgroundObserved * tau >= 1)
        throw new Error(
          "The non-paralyzable dead-time product mi*tau must be below 1 for both gross and background rates.",
        );
      const grossCorrected = grossObserved / (1 - grossObserved * tau);
      const backgroundCorrected =
        backgroundObserved / (1 - backgroundObserved * tau);
      const netRate = grossCorrected - backgroundCorrected;
      const sigmaRate = Math.sqrt(
        values.grossCounts / (values.grossTime * values.grossTime) +
          values.backgroundCounts /
            (values.backgroundTime * values.backgroundTime),
      );
      const bgExpectation = backgroundCorrected * values.grossTime;
      const currieVariance =
        bgExpectation * (1 + values.grossTime / values.backgroundTime);
      const lc = 1.645 * Math.sqrt(currieVariance);
      const ld = 2.71 + 3.29 * Math.sqrt(currieVariance);
      const mda =
        ld /
        (values.grossTime * values.efficiency * values.emissionProbability);
      const snr = netRate / sigmaRate;
      const detected = netRate * values.grossTime > lc ? 1 : 0;
      result = [
        {
          label: "Dead-time-corrected net rate",
          value: netRate,
          unit: "cps",
        },
        {
          label: "Net-rate standard uncertainty σr",
          value: sigmaRate,
          unit: "cps",
        },
        { label: "Signal-to-noise ratio r/σr", value: snr, unit: "" },
        {
          label: "Blank expectation μb for tg (corrected)",
          value: bgExpectation,
          unit: "counts",
        },
        {
          label: "Paired Currie variance V",
          value: currieVariance,
          unit: "counts²",
        },
        { label: "Currie decision limit Lc", value: lc, unit: "counts" },
        { label: "Currie detection limit Ld", value: ld, unit: "counts" },
        { label: "Efficiency-corrected MDA", value: mda, unit: "Bq" },
        {
          label: "Detection flag (corrected net counts > Lc)",
          value: detected,
          unit: "1=yes, 0=no",
        },
      ];
      break;
    }
    case "dnbr-quality-margin": {
      const xe =
        values.qualityIn + values.powerAtZ / (values.massFlow * values.hFg);
      const qualityFactor = 1 - values.cx * xe;
      if (qualityFactor <= 0)
        throw new Error(
          "Quality factor (1 − cx·xe) must remain positive for this synthetic CHF proxy.",
        );
      const fluxRatio = Math.pow(values.massFlux / values.refMassFlux, 0.35);
      const qChfUniform = values.qChf0 * qualityFactor * fluxRatio;
      const qChfNonuniform = qChfUniform / values.ftong;
      const dnbrUniform = qChfUniform / values.qLocal;
      const dnbrNonuniform = qChfNonuniform / values.qLocal;
      const allowableNonuniform = qChfNonuniform / values.screen;
      const marginPct = (dnbrNonuniform / values.screen - 1) * 100;
      result = [
        { label: "Local equilibrium quality xe(z)", value: xe, unit: "" },
        {
          label: "Uniform-flux CHF proxy q″CHF,u",
          value: qChfUniform,
          unit: "MW/m²",
        },
        {
          label: "Tong-corrected CHF proxy q″CHF,nu",
          value: qChfNonuniform,
          unit: "MW/m²",
        },
        { label: "Local uniform-flux DNBR", value: dnbrUniform, unit: "" },
        {
          label: "Local non-uniform DNBR (with FTong)",
          value: dnbrNonuniform,
          unit: "",
        },
        {
          label: "Allowable local heat flux at screening bound",
          value: allowableNonuniform,
          unit: "MW/m²",
        },
        {
          label: "DNBR margin above screening bound",
          value: marginPct,
          unit: "%",
        },
      ];
      break;
    }
    case "natural-circulation-margin": {
      if (values.tSat <= values.tCold)
        throw new Error(
          "Saturation temperature Tsat must exceed core inlet temperature Tcold.",
        );
      const qW = values.decayPower * 1e6;
      const mdot = Math.cbrt(
        (2 *
          values.rho0 *
          values.rho0 *
          values.beta *
          values.gravity *
          qW *
          values.dz) /
          (values.cp * values.rLoop),
      );
      const dT = qW / (mdot * values.cp);
      const pBuoy = values.rho0 * values.beta * values.gravity * dT * values.dz;
      const tHot = values.tCold + dT;
      const subcooling = values.tSat - tHot;
      const allowedRise = values.tSat - values.tCold;
      const qMax = values.decayPower * Math.pow(allowedRise / dT, 1.5);
      result = [
        { label: "Natural-circulation mass flow ṁ", value: mdot, unit: "kg/s" },
        { label: "Core temperature rise ΔTnc", value: dT, unit: "K" },
        {
          label: "Buoyancy driving pressure Δpbuoy",
          value: pBuoy / 1000,
          unit: "kPa",
        },
        { label: "Hot-leg outlet temperature Thot", value: tHot, unit: "°C" },
        {
          label: "Hot-leg subcooling margin Tsat − Thot",
          value: subcooling,
          unit: "K",
        },
        {
          label: "Decay power at zero subcooling Qmax",
          value: qMax,
          unit: "MW",
        },
        {
          label: "Passive heat-removal capacity ratio Qmax/Q",
          value: qMax / values.decayPower,
          unit: "",
        },
      ];
      break;
    }

    case "decay-heat-shutdown-budget": {
      const initialDecayMw = values.thermalPower * values.shutdownFraction;
      if (values.thresholdMw >= initialDecayMw) {
        throw new Error(
          "Declared screening threshold must be below decay power at shutdown.",
        );
      }
      const qMw =
        initialDecayMw * Math.exp(-values.elapsedHours / values.tauHours);
      const expo = Math.exp(-values.elapsedHours / values.tauHours);
      const removedMwh = initialDecayMw * values.tauHours * (1 - expo);
      const remainingMwh = initialDecayMw * values.tauHours * expo;
      const timeToThresholdH =
        values.tauHours * Math.log(initialDecayMw / values.thresholdMw);
      result = [
        {
          label: "Decay heat at shutdown Q₀f₀",
          value: initialDecayMw,
          unit: "MW",
        },
        { label: "Decay heat at elapsed time Q(t)", value: qMw, unit: "MW" },
        {
          label: "Fraction of shutdown decay heat remaining",
          value: 100 * expo,
          unit: "%",
        },
        {
          label: "Energy removed through elapsed time",
          value: removedMwh,
          unit: "MWh",
        },
        {
          label: "Energy remaining after elapsed time",
          value: remainingMwh,
          unit: "MWh",
        },
        {
          label: "Time to screening threshold",
          value: timeToThresholdH,
          unit: "h",
        },
      ];
      break;
    }

    case "activation-saturation-activity": {
      const production =
        values.targetAtomsE24 * values.crossSectionB * values.flux;
      if (!Number.isFinite(production)) {
        throw new Error(
          "Activation production rate exceeds the numeric range.",
        );
      }
      const lambda = Math.LN2 / values.halfLifeH;
      const saturationFraction = 1 - Math.exp(-lambda * values.irradiationH);
      const airr = production * saturationFraction;
      const acool = airr * Math.exp(-lambda * values.coolingH);
      if (!Number.isFinite(airr) || !Number.isFinite(acool)) {
        throw new Error("Activation activity exceeds the numeric range.");
      }
      result = [
        {
          label: "Saturated production/activity rate R",
          value: production / 1e12,
          unit: "TBq",
        },
        {
          label: "Saturation activity Asat",
          value: production / 1e12,
          unit: "TBq",
        },
        {
          label: "Saturation fraction after irradiation",
          value: 100 * saturationFraction,
          unit: "%",
        },
        {
          label: "Activity at end of irradiation",
          value: airr / 1e12,
          unit: "TBq",
        },
        {
          label: "Cooling reduction factor",
          value: Math.exp(-lambda * values.coolingH),
          unit: "",
        },
        {
          label: "Activity after cooling",
          value: acool / 1e12,
          unit: "TBq",
        },
      ];
      break;
    }

    case "fuel-pin-radial-conduction": {
      const radiusM = values.fuelRadiusMm * 1e-3;
      const qPrimeWm = values.linearPower * 1e3;
      const qVolMwm3 = qPrimeWm / (Math.PI * radiusM * radiusM) / 1e6;
      const deltaT = qPrimeWm / (4 * Math.PI * values.conductivity);
      const centerlineC = values.surfaceTempC + deltaT;
      const midRadiusC = values.surfaceTempC + 0.75 * deltaT;
      const surfaceFluxMwm2 = qPrimeWm / (2 * Math.PI * radiusM) / 1e6;
      result = [
        {
          label: "Volumetric heat generation q‴",
          value: qVolMwm3,
          unit: "MW/m³",
        },
        { label: "Centerline temperature rise ΔT₀", value: deltaT, unit: "K" },
        { label: "Centerline temperature T₀", value: centerlineC, unit: "°C" },
        {
          label: "Temperature at r = R/2",
          value: midRadiusC,
          unit: "°C",
        },
        {
          label: "Fuel surface heat flux q″s",
          value: surfaceFluxMwm2,
          unit: "MW/m²",
        },
        {
          label: "Centerline margin to screening limit",
          value: values.screeningLimitC - centerlineC,
          unit: "K",
        },
      ];
      break;
    }

    case "multilayer-shield-transmission": {
      const tau =
        values.mu1 * values.thickness1 +
        values.mu2 * values.thickness2 +
        values.mu3 * values.thickness3;
      if (!Number.isFinite(tau)) {
        throw new Error(
          "Total optical depth exceeds the calculator’s numeric range.",
        );
      }
      if (tau === 0 && values.buildup !== 1) {
        throw new Error(
          "At zero total optical depth, the buildup factor must be 1 so transmission remains bounded by the incident rate.",
        );
      }
      const trans = Math.exp(-tau);
      if (trans === 0) {
        throw new Error(
          "Total optical depth is so large that exp(−τ) underflows to zero in double precision. Use a smaller total optical depth.",
        );
      }
      const adjusted = values.buildup * trans;
      if (!Number.isFinite(adjusted) || adjusted <= 0) {
        throw new Error(
          "The buildup-adjusted transmission exceeds the calculator’s numeric range. Use smaller inputs.",
        );
      }
      const outRate = values.initialRate * adjusted;
      if (!Number.isFinite(outRate)) {
        throw new Error(
          "The transmitted rate exceeds the calculator’s numeric range. Use smaller inputs.",
        );
      }
      result = [
        {
          label: "Total slab thickness",
          value: values.thickness1 + values.thickness2 + values.thickness3,
          unit: "cm",
        },
        { label: "Total optical depth τtot", value: tau, unit: "" },
        {
          label: "Uncollided transmission exp(−τtot)",
          value: trans,
          unit: "",
        },
        {
          label: "Buildup-adjusted transmission B·exp(−τtot)",
          value: adjusted,
          unit: "",
        },
        { label: "Transmitted rate Iout", value: outRate, unit: "units/h" },
        { label: "Attenuation factor I₀/Iout", value: 1 / adjusted, unit: "" },
      ];
      break;
    }

    case "qpcr-amplification-efficiency": {
      const ampFactor = 10 ** (-1 / values.slope);
      const efficiency = ampFactor - 1;
      const log10Copies =
        Math.log10(values.initialCopies) + values.ct * (-1 / values.slope);
      if (!Number.isFinite(log10Copies) || log10Copies > 308) {
        throw new Error(
          "Projected copy number N(Ct) exceeds the calculator’s numeric range. Use smaller Ct or N₀ values.",
        );
      }
      const copiesAtCt = values.initialCopies * ampFactor ** values.ct;
      const foldChange = ampFactor ** -values.deltaDeltaCt;
      if (!Number.isFinite(copiesAtCt) || !Number.isFinite(foldChange)) {
        throw new Error(
          "These inputs exceed the calculator’s numeric range. Use smaller values.",
        );
      }
      result = [
        {
          label: "Amplification efficiency E (%)",
          value: efficiency * 100,
          unit: "%",
        },
        {
          label: "Amplification efficiency E (decimal)",
          value: efficiency,
          unit: "",
        },
        {
          label: "Per-cycle amplification factor (1 + E)",
          value: ampFactor,
          unit: "",
        },
        { label: "Copy number N(Ct)", value: copiesAtCt, unit: "copies" },
        {
          label: "Log₁₀ copy number log₁₀ N(Ct)",
          value: log10Copies,
          unit: "log₁₀ copies",
        },
        {
          label: "Relative fold-change (1 + E)^(−ΔΔCt)",
          value: foldChange,
          unit: "×",
        },
      ];
      break;
    }
    case "viral-vector-moi-poisson": {
      if (!Number.isInteger(values.targetK)) {
        throw new Error(
          "Target copy threshold k must be an integer between 1 and 100.",
        );
      }
      const p0 = Math.exp(-values.moi);
      const pTransduced = -Math.expm1(-values.moi);
      const p1 = values.moi * p0;
      const pMulti = Math.max(0, pTransduced - p1);
      let pK = 0;
      if (values.moi > 0) {
        let logFact = 0;
        for (let i = 2; i <= values.targetK; i += 1) {
          logFact += Math.log(i);
        }
        pK = Math.exp(
          values.targetK * Math.log(values.moi) - values.moi - logFact,
        );
      }
      result = [
        { label: "Zero-copy fraction P(0)", value: p0 * 100, unit: "%" },
        {
          label: "Transduced fraction 1 − e^(−MOI)",
          value: pTransduced * 100,
          unit: "%",
        },
        { label: "Single-copy fraction P(1)", value: p1 * 100, unit: "%" },
        {
          label: "Multi-copy fraction P(≥2)",
          value: pMulti * 100,
          unit: "%",
        },
        { label: "Exact k-copy fraction P(k)", value: pK * 100, unit: "%" },
        {
          label: "Expected transduced cells",
          value: values.cellCount * pTransduced,
          unit: "cells",
        },
        {
          label: "Expected multi-copy cells",
          value: values.cellCount * pMulti,
          unit: "cells",
        },
        {
          label: "Expected exact k-copy cells",
          value: values.cellCount * pK,
          unit: "cells",
        },
      ];
      break;
    }
    case "nanocarrier-two-compartment-pk": {
      const c1 =
        values.ampA * Math.exp(-values.alpha * values.timeH) +
        values.ampB * Math.exp(-values.beta * values.timeH);
      const auc = values.ampA / values.alpha + values.ampB / values.beta;
      const tHalfBeta = Math.LN2 / values.beta;
      const floryRadius = values.monomerLength * values.degreeN ** 0.6;
      const brushRatio = floryRadius / values.graftSpacing;
      result = [
        { label: "Synthetic concentration C₁(t)", value: c1, unit: "mg/L" },
        {
          label: "Total synthetic exposure AUC₀→∞",
          value: auc,
          unit: "mg·h/L",
        },
        { label: "Terminal half-life t₁/₂,β", value: tHalfBeta, unit: "h" },
        {
          label: "Flory radius RF = a N^(3/5)",
          value: floryRadius,
          unit: "nm",
        },
        {
          label: "PEG brush ratio RF/D (>1 brush)",
          value: brushRatio,
          unit: "",
        },
      ];
      break;
    }
    case "planar-2link-kinematics-jacobian": {
      const degToRad = Math.PI / 180;
      const t1 = values.theta1Deg * degToRad;
      const t2 = values.theta2Deg * degToRad;
      const t12 = t1 + t2;
      const c1 = Math.cos(t1);
      const s1 = Math.sin(t1);
      const c12 = Math.cos(t12);
      const s12 = Math.sin(t12);
      const rawX = values.l1 * c1 + values.l2 * c12;
      const rawY = values.l1 * s1 + values.l2 * s12;
      const lenScale = values.l1 + values.l2;
      const x = Math.abs(rawX) <= 1e-12 * lenScale ? 0 : rawX;
      const y = Math.abs(rawY) <= 1e-12 * lenScale ? 0 : rawY;
      const reach = Math.hypot(x, y);
      const rawDetJ = values.l1 * values.l2 * Math.sin(t2);
      const detJ =
        Math.abs(rawDetJ) <= 1e-12 * values.l1 * values.l2 ? 0 : rawDetJ;
      const j11 = -values.l1 * s1 - values.l2 * s12;
      const j12 = -values.l2 * s12;
      const j21 = values.l1 * c1 + values.l2 * c12;
      const j22 = values.l2 * c12;
      const rawTau1 = j11 * values.fx + j21 * values.fy;
      const rawTau2 = j12 * values.fx + j22 * values.fy;
      const torqueScale = Math.max(
        1,
        lenScale * Math.hypot(values.fx, values.fy),
      );
      const tau1 = Math.abs(rawTau1) <= 1e-12 * torqueScale ? 0 : rawTau1;
      const tau2 = Math.abs(rawTau2) <= 1e-12 * torqueScale ? 0 : rawTau2;
      result = [
        { label: "End-effector x", value: x, unit: "m" },
        { label: "End-effector y", value: y, unit: "m" },
        { label: "Radial reach r", value: reach, unit: "m" },
        { label: "Jacobian determinant det(J)", value: detJ, unit: "m²" },
        { label: "Static shoulder torque τ₁", value: tau1, unit: "N·m" },
        { label: "Static elbow torque τ₂", value: tau2, unit: "N·m" },
      ];
      break;
    }
    case "cache-amat-amdahl-roofline": {
      const speedup =
        1 / (1 - values.parallelFrac + values.parallelFrac / values.workers);
      const amat =
        values.l1HitNs +
        values.l1MissRate *
          (values.l2PenaltyNs + values.l2MissRate * values.dramPenaltyNs);
      const ridgeIntensity = values.peakGflops / values.memBwGbs;
      const attainableGflops = Math.min(
        values.peakGflops,
        values.intensity * values.memBwGbs,
      );
      const peakPct = (attainableGflops / values.peakGflops) * 100;
      result = [
        { label: "Amdahl speedup S(p)", value: speedup, unit: "×" },
        {
          label: "Average memory access time (AMAT)",
          value: amat,
          unit: "ns",
        },
        {
          label: "Ridge-point intensity I*",
          value: ridgeIntensity,
          unit: "FLOP/B",
        },
        {
          label: "Attainable throughput P(I)",
          value: attainableGflops,
          unit: "GFLOP/s",
        },
        { label: "Fraction of peak compute", value: peakPct, unit: "%" },
      ];
      break;
    }
    case "lumped-biot-heat-exchanger": {
      const bi = (values.h * values.lc) / values.k;
      const theta = Math.exp(-bi * values.fo);
      const dtLm =
        Math.abs(values.dt1 - values.dt2) <=
        1e-12 * Math.max(values.dt1, values.dt2)
          ? 0.5 * (values.dt1 + values.dt2)
          : (values.dt1 - values.dt2) / Math.log(values.dt1 / values.dt2);
      const heatDutyW = values.uCoeff * values.area * dtLm;
      result = [
        { label: "Biot number Bi = h Lc / k", value: bi, unit: "" },
        {
          label: "Lumped validity (1 = Bi < 0.1, 0 = Bi ≥ 0.1)",
          value: bi < 0.1 ? 1 : 0,
          unit: "",
        },
        {
          label: "Dimensionless temperature θ = exp(−Bi·Fo)",
          value: theta,
          unit: "",
        },
        {
          label: "Log-mean temperature difference ΔTlm",
          value: dtLm,
          unit: "K",
        },
        { label: "Heat exchanger duty Q", value: heatDutyW, unit: "W" },
        {
          label: "Heat exchanger duty Q (kW)",
          value: heatDutyW / 1000,
          unit: "kW",
        },
      ];
      break;
    }
    case "euler-buckling-column-capacity": {
      const rg = Math.sqrt(values.inertiaM4 / values.areaM2);
      const effectiveLen = values.kFactor * values.lengthM;
      const slenderness = effectiveLen / rg;
      const ePa = values.modulusGpa * 1e9;
      const pCrN =
        (Math.PI * Math.PI * ePa * values.inertiaM4) /
        (effectiveLen * effectiveLen);
      const pCrKn = pCrN / 1e3;
      const sigmaCrMpa = pCrN / values.areaM2 / 1e6;
      const pYieldKn = values.yieldMpa * values.areaM2 * 1e3;
      const pGovKn = Math.min(pCrKn, pYieldKn);
      result = [
        { label: "Radius of gyration rg", value: rg, unit: "m" },
        {
          label: "Slenderness ratio λ = KL/rg",
          value: slenderness,
          unit: "",
        },
        { label: "Euler critical load Pcr", value: pCrKn, unit: "kN" },
        { label: "Euler critical stress σcr", value: sigmaCrMpa, unit: "MPa" },
        {
          label: "Ideal squash yield load σy A",
          value: pYieldKn,
          unit: "kN",
        },
        {
          label: "Governing ideal capacity min(Pcr, σy A)",
          value: pGovKn,
          unit: "kN",
        },
      ];
      break;
    }
    case "boltzmann-partition-quantum-well": {
      if (!Number.isInteger(values.quantumN)) {
        throw new Error(
          "Quantum level n must be an integer between 1 and 100.",
        );
      }
      const planckH = 6.62607015e-34;
      const electronMass = 9.1093837015e-31;
      const evJ = 1.602176634e-19;
      const kbEvPerK = 1.380649e-23 / evJ;
      const lM = values.wellWidthNm * 1e-9;
      const e1Ev = (planckH * planckH) / (8 * electronMass * lM * lM) / evJ;
      const enEv = values.quantumN * values.quantumN * e1Ev;
      const x = values.gapEv / (kbEvPerK * values.temperatureK);
      const boltz = Math.exp(-x);
      const z = 1 + values.degeneracyG * boltz;
      const p1 = (values.degeneracyG * boltz) / z;
      const cvOverKb = p1 === 0 ? 0 : x * x * p1 * (1 - p1);
      result = [
        { label: "Ground-state well energy E₁", value: e1Ev, unit: "eV" },
        { label: "Level-n well energy Eₙ = n²E₁", value: enEv, unit: "eV" },
        { label: "Dimensionless gap x = ΔE/(kBT)", value: x, unit: "" },
        { label: "Canonical partition function Z", value: z, unit: "" },
        { label: "Excited-state population p₁", value: p1, unit: "" },
        { label: "Schottky heat capacity CV/kB", value: cvOverKb, unit: "" },
      ];
      break;
    }
    case "optics-abbe-gaussian-snr": {
      if (values.na > values.refractiveIndex) {
        throw new Error(
          "Objective numerical aperture NA cannot exceed the immersion refractive index n (NA = n·sin θ ≤ n).",
        );
      }
      if (
        Math.abs(values.objectDistMm - values.focalLengthMm) <=
        1e-12 * Math.max(values.objectDistMm, values.focalLengthMm)
      ) {
        throw new Error(
          "Object distance so equals focal length f; the thin-lens image forms at infinity (1/si = 0).",
        );
      }
      const noiseVar =
        values.signalPhotons +
        values.backgroundPhotons +
        values.readNoiseE * values.readNoiseE;
      if (!Number.isFinite(noiseVar) || noiseVar <= 0) {
        throw new Error(
          "At least one of signal photons, background photons, or camera read noise must be positive so the noise floor is non-zero.",
        );
      }
      const dAbbe = values.wavelengthNm / (2 * values.na);
      const dRayleigh = (0.61 * values.wavelengthNm) / values.na;
      const dAxial =
        (2 * values.refractiveIndex * values.wavelengthNm) /
        (values.na * values.na);
      const mag =
        -values.focalLengthMm / (values.objectDistMm - values.focalLengthMm);
      const si = -mag * values.objectDistMm;
      const snr = values.signalPhotons / Math.sqrt(noiseVar);
      result = [
        { label: "Abbe lateral resolution dAbbe", value: dAbbe, unit: "nm" },
        {
          label: "Rayleigh lateral resolution dRayleigh",
          value: dRayleigh,
          unit: "nm",
        },
        { label: "Axial resolution proxy dz", value: dAxial, unit: "nm" },
        { label: "Thin-lens image distance si", value: si, unit: "mm" },
        { label: "Lateral magnification M = −si/so", value: mag, unit: "×" },
        { label: "Fluorescence shot+read SNR", value: snr, unit: "" },
      ];
      break;
    }
    case "microfluidic-poiseuille-peclet": {
      const hM = values.heightUm * 1e-6;
      const wM = values.widthUm * 1e-6;
      const lM = values.lengthMm * 1e-3;
      const qM3S = (values.flowRateUlMin * 1e-9) / 60;
      const muPaS = values.viscosityMPaS * 1e-3;
      const dM2S = values.diffusivityUm2S * 1e-12;
      const rhSi = (12 * muPaS * lM) / (wM * hM * hM * hM);
      const rhKpaSPerUl = rhSi / 1e12;
      const deltaPKpa = (rhSi * qM3S) / 1000;
      const uMS = qM3S / (wM * hM);
      const uMmS = uMS * 1000;
      const tauWPa = (6 * muPaS * qM3S) / (wM * hM * hM);
      const dhM = (2 * wM * hM) / (wM + hM);
      const re = (1000 * uMS * dhM) / muPaS;
      const pe = (uMS * wM) / dM2S;
      const lMixMm = pe * values.widthUm * 1e-3;
      result = [
        {
          label: "Slit hydraulic resistance Rh",
          value: rhKpaSPerUl,
          unit: "kPa·s/μL",
        },
        { label: "Pressure drop ΔP", value: deltaPKpa, unit: "kPa" },
        { label: "Mean channel velocity U", value: uMmS, unit: "mm/s" },
        { label: "Wall shear stress τw", value: tauWPa, unit: "Pa" },
        { label: "Reynolds number Re (aqueous)", value: re, unit: "" },
        { label: "Péclet number Pe = U w/D", value: pe, unit: "" },
        {
          label: "Diffusive mixing length Lmix = Pe·w",
          value: lMixMm,
          unit: "mm",
        },
      ];
      break;
    }
    case "bioinformatics-fba-hill-fdr": {
      if (!Number.isInteger(values.rankK)) {
        throw new Error("Sorted p-value rank k must be an integer at least 1.");
      }
      if (!Number.isInteger(values.totalHypothesesM)) {
        throw new Error("Total hypotheses m must be an integer at least 1.");
      }
      if (values.rankK > values.totalHypothesesM) {
        throw new Error(
          "Sorted p-value rank k cannot exceed total hypotheses m.",
        );
      }
      let theta = 0;
      if (values.activatorNm > 0) {
        if (values.activatorNm >= values.kdNm) {
          theta = 1 / (1 + (values.kdNm / values.activatorNm) ** values.hillN);
        } else {
          const rn = (values.activatorNm / values.kdNm) ** values.hillN;
          theta = rn / (1 + rn);
        }
      }
      const exprV = values.vMax * theta;
      const sensitivity = values.hillN * (1 - theta);
      const switchSpanLog2 = Math.log2(81) / values.hillN;
      const eValue = values.searchSpaceM * 1e6 * 2 ** -values.bitScore;
      if (!Number.isFinite(eValue)) {
        throw new Error(
          "Karlin–Altschul E-value exceeds the calculator’s numeric range. Use a smaller search space.",
        );
      }
      if (eValue === 0) {
        throw new Error(
          "Karlin–Altschul E-value underflows to zero in double precision. Use a smaller bit-score or larger search space.",
        );
      }
      const pBh = (values.rankK / values.totalHypothesesM) * values.fdrAlpha;
      result = [
        { label: "Hill occupancy θ", value: theta * 100, unit: "%" },
        { label: "Predicted expression V", value: exprV, unit: "a.u." },
        {
          label: "Local Hill sensitivity n(1 − θ)",
          value: sensitivity,
          unit: "",
        },
        {
          label: "Switch span log₂(EC₉₀/EC₁₀)",
          value: switchSpanLog2,
          unit: "log₂-fold",
        },
        { label: "Karlin–Altschul E-value", value: eValue, unit: "" },
        {
          label: "Benjamini–Hochberg threshold pBH",
          value: pBh,
          unit: "",
        },
      ];
      break;
    }
    case "bayes-opt-gp-acquisition": {
      const ucb = values.gpMean + values.kappa * values.gpStd;
      const zScore = (values.gpMean - values.fBest) / values.gpStd;
      const f1 =
        values.precision + values.recall === 0
          ? 0
          : (2 * values.precision * values.recall) /
            (values.precision + values.recall);
      const dice = (2 * values.iou) / (1 + values.iou);
      const ridgeShrink = 1 / (1 + values.lambdaRatio);
      result = [
        {
          label: "Upper Confidence Bound UCB = μ + κσ",
          value: ucb,
          unit: "",
        },
        {
          label: "Standardized improvement z = (μ − fbest)/σ",
          value: zScore,
          unit: "",
        },
        { label: "Harmonic F₁ score", value: f1, unit: "" },
        {
          label: "Dice coefficient from IoU 2J/(1 + J)",
          value: dice,
          unit: "",
        },
        {
          label: "1D ridge shrinkage factor 1/(1 + λ/s²)",
          value: ridgeShrink,
          unit: "",
        },
      ];
      break;
    }
    case "electrochem-nernst-butler-volmer": {
      if (!Number.isInteger(values.n)) {
        throw new Error(
          "Electrons transferred n must be an integer between 1 and 12.",
        );
      }
      const rGas = 8.314462618;
      const faraday = 96485.33212;
      const eOc =
        values.E0 -
        ((rGas * values.T) / (values.n * faraday)) * Math.log(values.qRxn);
      if (!Number.isFinite(eOc) || eOc <= 0) {
        throw new Error(
          "Nernst open-circuit potential E_oc must be positive for galvanic discharge (reduce Q_rxn or increase E°).",
        );
      }
      if (values.vC < eOc) {
        throw new Error(
          "Mean charge voltage V_c must be at least Nernst open-circuit potential E_oc (V_c ≥ E_oc ≥ V_d).",
        );
      }
      const rSOhm = values.rS * 1e-3;
      const rCtOhm = values.rCt * 1e-3;
      const etaTot = values.I * (rSOhm + rCtOhm);
      if (!Number.isFinite(etaTot) || etaTot > eOc) {
        throw new Error(
          "Total polarization overpotential η_tot exceeds Nernst open-circuit potential E_oc (current exceeds short-circuit limit).",
        );
      }
      const rawVd = eOc - etaTot;
      const vD = rawVd <= 1e-12 * eOc ? 0 : rawVd;
      const pD = vD * values.I;
      const etaE = values.etaC * (vD / values.vC);
      const pOhm = values.I * values.I * rSOhm;
      result = [
        {
          label: "Nernst open-circuit potential E_oc",
          value: eOc,
          unit: "V",
        },
        { label: "Total overpotential η_tot", value: etaTot, unit: "V" },
        { label: "Loaded discharge voltage V_d", value: vD, unit: "V" },
        { label: "Discharge power P_d", value: pD, unit: "W" },
        {
          label: "Round-trip energy efficiency η_E",
          value: etaE,
          unit: "%",
        },
        { label: "Ohmic heating I²R_s", value: pOhm, unit: "W" },
      ];
      break;
    }
    case "manufacturing-taylor-mrr-abbe": {
      const tLife = (values.cTaylor / values.V) ** (1 / values.nTaylor);
      if (!Number.isFinite(tLife) || tLife <= 0) {
        throw new Error(
          "Taylor tool life exceeds the calculator’s numeric range. Adjust V, C, or n.",
        );
      }
      const mrr = (values.d * values.w * values.vF) / 1000;
      const rA = ((values.fRev * values.fRev) / (32 * values.rNose)) * 1000;
      const eAbbe = values.lAbbe * values.thetaUrad * 1e-3;
      const eTh = values.lAbbe * values.alphaPpm * values.dT * 1e-3;
      const eTot = eAbbe + eTh;
      result = [
        { label: "Taylor tool life T_life", value: tLife, unit: "min" },
        {
          label: "Material removal rate MRR",
          value: mrr,
          unit: "cm³/min",
        },
        { label: "Ideal surface roughness R_a", value: rA, unit: "μm" },
        { label: "Abbe offset error e_Abbe", value: eAbbe, unit: "μm" },
        { label: "Thermal drift e_th", value: eTh, unit: "μm" },
        {
          label: "Combined linear error bound e_tot",
          value: eTot,
          unit: "μm",
        },
      ];
      break;
    }
    case "synbio-rbs-toggle-burden": {
      let phi = 1;
      if (values.R > 0) {
        if (values.R >= values.K) {
          const inv = (values.K / values.R) ** values.n;
          phi = inv / (1 + inv);
        } else {
          phi = 1 / (1 + (values.R / values.K) ** values.n);
        }
      }
      const activityFrac = values.fLeak + (1 - values.fLeak) * phi;
      const yUnburdened = values.vMax * activityFrac;
      if (!Number.isFinite(activityFrac) || activityFrac <= 0) {
        throw new Error(
          "Fold-repression exceeds the calculator’s numeric range when basal leak f_leak = 0 and R/K is extreme.",
        );
      }
      const fc = 1 / activityFrac;
      const burdenDenom = 1 + values.bLoad;
      const gEff = values.g0 / burdenDenom;
      const yEff = yUnburdened / burdenDenom;
      const growthPenaltyPct = (values.bLoad / burdenDenom) * 100;
      result = [
        {
          label: "Repressed steady-state output Y_unburdened",
          value: yUnburdened,
          unit: "a.u./min",
        },
        { label: "Fold-repression FC", value: fc, unit: "×" },
        {
          label: "Burden-attenuated growth rate g_eff",
          value: gEff,
          unit: "h⁻¹",
        },
        {
          label: "Burden-adjusted circuit output Y_eff",
          value: yEff,
          unit: "a.u./min",
        },
        {
          label: "Fractional growth penalty",
          value: growthPenaltyPct,
          unit: "%",
        },
      ];
      break;
    }
    case "hvac-cleanroom-ach-psychrometrics": {
      const kEff = values.ACH * (values.etaHepa / 100);
      if (!Number.isFinite(kEff) || kEff <= 0) {
        throw new Error("Effective decay rate k_eff must be positive.");
      }
      const remPct = 100 * Math.exp((-kEff * values.tMin) / 60);
      const t99 = (60 * Math.log(100)) / kEff;
      const qCond = (values.U * values.aEnv * values.dT) / 1000;
      const rhoCpAir = 1.2 * 1.005;
      const qVentGross = rhoCpAir * values.qVent * values.dT;
      const ervFrac = values.epsErv / 100;
      const qSaved = ervFrac * qVentGross;
      const qVentNet = (1 - ervFrac) * qVentGross;
      result = [
        { label: "Effective decay rate k_eff", value: kEff, unit: "h⁻¹" },
        {
          label: "Remaining particle fraction C(t)/C0",
          value: remPct,
          unit: "%",
        },
        { label: "Time to 99% clean-up t_99", value: t99, unit: "min" },
        { label: "Conductive envelope load Q_cond", value: qCond, unit: "kW" },
        {
          label: "Unrecovered ventilation sensible load Q_vent_net",
          value: qVentNet,
          unit: "kW",
        },
        {
          label: "ERV sensible power saved Q_saved",
          value: qSaved,
          unit: "kW",
        },
      ];
      break;
    }
    case "semiconductor-pn-mosfet-lithography": {
      const vOv = Math.max(0, values.vGs - values.vTh);
      const iD = 0.5 * values.kN * vOv * vOv;
      const gM = values.kN * vOv;
      const halfPitchNm = (values.k1 * values.wavelengthNm) / values.na;
      const dofNm = (0.5 * values.wavelengthNm) / (values.na * values.na);
      result = [
        { label: "Gate overdrive voltage V_ov", value: vOv, unit: "V" },
        { label: "Saturation drain current I_D", value: iD, unit: "mA" },
        { label: "Transconductance g_m", value: gM, unit: "mS" },
        {
          label: "Rayleigh minimum half-pitch R",
          value: halfPitchNm,
          unit: "nm",
        },
        { label: "Depth of focus DOF (k₂ = 0.5)", value: dofNm, unit: "nm" },
      ];
      break;
    }
    case "protein-folding-spr-library": {
      const rKjPerMolK = 8.314462618e-3;
      const tK = values.tempC + 273.15;
      const tMeltK = values.tMeltC + 273.15;
      const dGFold = -values.dH * (1 - tK / tMeltK);
      const arg = dGFold / (rKjPerMolK * tK);
      const fFoldPct =
        arg > 700 ? 0 : arg < -700 ? 100 : 100 / (1 + Math.exp(arg));
      const kDNm = (values.kOff / values.kOn) * 1e9;
      if (!Number.isFinite(kDNm) || kDNm <= 0) {
        throw new Error(
          "SPR dissociation constant K_D exceeds the calculator’s numeric range. Adjust k_on or k_off.",
        );
      }
      let thetaPct = 0;
      if (values.ligandNm > 0) {
        if (values.ligandNm >= kDNm) {
          thetaPct = 100 / (1 + kDNm / values.ligandNm);
        } else {
          const ratio = values.ligandNm / kDNm;
          thetaPct = (100 * ratio) / (1 + ratio);
        }
      }
      const pCovPct = -Math.expm1(-values.screenedN / values.libraryL) * 100;
      result = [
        {
          label: "Two-state Gibbs folding energy ΔG_fold(T)",
          value: dGFold,
          unit: "kJ/mol",
        },
        { label: "Folded protein fraction f_fold", value: fFoldPct, unit: "%" },
        { label: "SPR dissociation constant K_D", value: kDNm, unit: "nM" },
        {
          label: "Equilibrium ligand occupancy θ",
          value: thetaPct,
          unit: "%",
        },
        {
          label: "Poisson library coverage P_cov",
          value: pCovPct,
          unit: "%",
        },
      ];
      break;
    }
    case "vision-stereo-depth-ransac": {
      if (!Number.isInteger(values.sampleSize)) {
        throw new Error(
          "Minimal model sample size s must be an integer between 1 and 20.",
        );
      }
      if (values.confProb >= 1) {
        throw new Error(
          "Target RANSAC confidence p must be strictly less than 1.",
        );
      }
      const baselineM = values.baselineMm / 1000;
      const fB = values.focalPx * baselineM;
      if (!Number.isFinite(fB) || fB <= 0) {
        throw new Error(
          "Focal-baseline product f·B exceeds the calculator’s numeric range.",
        );
      }
      const disparityPx = fB / values.depthM;
      const depthErrMm =
        (1000 * values.depthM * values.depthM * values.dispErrPx) / fB;
      const lateralMmPx = (1000 * values.depthM) / values.focalPx;
      let ransacTrials = 1;
      if (values.inlierFrac < 1) {
        const pAllInliers = values.inlierFrac ** values.sampleSize;
        if (!Number.isFinite(pAllInliers) || pAllInliers <= 0) {
          throw new Error(
            "RANSAC all-inlier probability w^s underflows to zero in double precision. Increase inlier fraction w or reduce sample size s.",
          );
        }
        const denom = Math.log1p(-pAllInliers);
        if (!Number.isFinite(denom) || denom >= 0) {
          throw new Error(
            "RANSAC trial count exceeds the calculator’s numeric range.",
          );
        }
        const kRaw = Math.log1p(-values.confProb) / denom;
        if (!Number.isFinite(kRaw)) {
          throw new Error(
            "RANSAC trial count exceeds the calculator’s numeric range.",
          );
        }
        ransacTrials = Math.max(1, Math.ceil(kRaw));
      }
      result = [
        { label: "Stereo pixel disparity d", value: disparityPx, unit: "px" },
        { label: "Depth uncertainty δz", value: depthErrMm, unit: "mm" },
        {
          label: "Lateral pixel footprint Δx",
          value: lateralMmPx,
          unit: "mm/px",
        },
        {
          label: "RANSAC minimum trials k",
          value: ransacTrials,
          unit: "trials",
        },
      ];
      break;
    }
    case "water-ro-osmotic-uv-disinfection": {
      const osmoticWall = values.cpModulus * values.osmoticBar;
      const ndp = Math.max(0, values.feedBar - osmoticWall);
      const fluxLmh = values.permCoeff * ndp;
      const doseProduct = values.kUv * values.fluenceMjCm2;
      const log10Inact = doseProduct / Math.LN10;
      const survivalPct = 100 * Math.exp(-doseProduct);
      const reductionPct = -Math.expm1(-doseProduct) * 100;
      result = [
        {
          label: "Membrane-wall osmotic pressure Π_wall",
          value: osmoticWall,
          unit: "bar",
        },
        { label: "Net driving pressure NDP", value: ndp, unit: "bar" },
        { label: "RO permeate flux J_w", value: fluxLmh, unit: "LMH" },
        {
          label: "UV-C Chick–Watson inactivation log₁₀(N₀/N)",
          value: log10Inact,
          unit: "log₁₀",
        },
        { label: "UV-C surviving fraction S", value: survivalPct, unit: "%" },
        {
          label: "UV-C percent reduction R_UV",
          value: reductionPct,
          unit: "%",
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
