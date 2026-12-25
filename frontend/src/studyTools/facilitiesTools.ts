import { buildFacilitiesCurve } from "../studyToolCurves/facilitiesCurves";
import { parseValues, type StudyToolCurve } from "../studyToolCurves/shared";
import {
  assertFiniteStudyToolResult,
  hydrateCategoryTools,
  parseStudyToolInput,
  type StudyTool,
  type StudyToolCategoryModule,
  type StudyToolResult,
  type StudyToolSpec,
} from "./shared";

const categorySpecs: StudyToolSpec[] = [
  {
    id: "habitat-ledger",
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
  },
  {
    id: "habitat-outage",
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
  },
  {
    id: "water-storage-interval",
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
  },
  {
    id: "storage-vs-generation-dispatch",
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
  },
  {
    id: "reactor-six-factor",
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
  },
  {
    id: "gamma-shielding-attenuation",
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
  },
  {
    id: "carnot-rankine-cycle",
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
  },
  {
    id: "pipe-reynolds-darcy",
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
  },
  {
    id: "beam-bending-deflection",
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
  },
  {
    id: "bolt-preload-shaft-torsion",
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
  },
  {
    id: "biosafety-ach-bigelow-clearance",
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
  },
  {
    id: "bateman-decay-counting",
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
  },
  {
    id: "one-group-inhour-prompt-jump",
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
  },
  {
    id: "counting-statistics-mda",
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
  },
  {
    id: "dnbr-quality-margin",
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
  },
  {
    id: "natural-circulation-margin",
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
  },
  {
    id: "decay-heat-shutdown-budget",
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
  },
  {
    id: "activation-saturation-activity",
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
  },
  {
    id: "fuel-pin-radial-conduction",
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
  },
  {
    id: "multilayer-shield-transmission",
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
  },
  {
    id: "lumped-biot-heat-exchanger",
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
  },
  {
    id: "euler-buckling-column-capacity",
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
  },
  {
    id: "electrochem-nernst-butler-volmer",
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
  },
  {
    id: "hvac-cleanroom-ach-psychrometrics",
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
  },
  {
    id: "water-ro-osmotic-uv-disinfection",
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
  },
  {
    id: "catalysis-thiele-effectiveness-breakthrough",
    equation:
      "φ = R√(k/D_eff); η = (3/φ²)(φ coth φ − 1); Φ_WP = r_obs R²/(D_eff C_s); t_void = L/u; t_st = (L/u)(1 + β)",
    equationTex:
      "\\begin{gathered} \\phi = R\\sqrt{\\frac{k}{D_{\\mathrm{eff}}}}, \\quad \\eta = \\frac{3}{\\phi^2}\\left(\\phi\\coth\\phi - 1\\right), \\quad \\Phi_{\\mathrm{WP}} = \\frac{r_{\\mathrm{obs}} R^2}{D_{\\mathrm{eff}} C_s} \\\\ t_{\\mathrm{void}} = \\frac{L}{u}, \\quad t_{\\mathrm{st}} = \\frac{L}{u}(1 + \\beta) \\end{gathered}",
    assumptions:
      "Isothermal, steady-state, irreversible first-order reaction in a uniform spherical porous catalyst pellet of radius R with constant effective diffusivity D_eff and negligible external film mass-transfer resistance, paired with an ideal plug-flow local-equilibrium shock-wave fixed-bed adsorption breakthrough time t_st = (L/u)(1 + β) using dimensionless sorption capacity ratio β = ((1 − ε)/ε)(q_eq/C₀). Limitations: neglects intra-pellet exothermicity (Prater/Arrhenius non-isothermal runaway), external boundary-layer resistance, catalyst fouling or sintering, axial dispersion and mass-transfer-zone broadening in real packed beds, and competitive multicomponent isotherms. Synthetic reaction-engineering teaching model only — non-operational, not reactor runaway hazard analysis, catalyst-bed mechanical design, or industrial separation-column sizing.",
    fields: [
      {
        id: "radiusMm",
        label: "Spherical pellet radius R (mm)",
        initial: "2.0",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "kFirstS",
        label: "First-order intrinsic rate constant k (s⁻¹)",
        initial: "0.5",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "dEffCm2S",
        label: "Effective pore diffusivity D_eff (cm²/s)",
        initial: "0.01",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "cSurfMolM3",
        label: "External pellet surface concentration C_s (mol/m³)",
        initial: "10",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "obsRateMolM3S",
        label: "Observed volumetric reaction rate r_obs (mol/(m³·s))",
        initial: "2.5",
        minimum: 0,
      },
      {
        id: "bedLengthM",
        label: "Packed adsorption bed length L (m)",
        initial: "1.5",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "velocityMS",
        label: "Interstitial fluid velocity u (m/s)",
        initial: "0.05",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "capacityRatio",
        label: "Dimensionless bed sorption capacity ratio β",
        initial: "20",
        minimum: 0,
      },
    ],
  },
];

export const specs: StudyTool[] = hydrateCategoryTools(
  "facilities-nuclear",
  categorySpecs,
);

export function calculate(
  tool: StudyTool,
  input: Record<string, string>,
): StudyToolResult {
  const values = parseStudyToolInput(tool, input);
  let result: StudyToolResult;
  switch (tool.id) {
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
    case "catalysis-thiele-effectiveness-breakthrough": {
      const kOverD = values.kFirstS / values.dEffCm2S;
      const phi = 0.1 * values.radiusMm * Math.sqrt(kOverD);
      if (!Number.isFinite(phi) || phi <= 0) {
        throw new Error(
          "Thiele modulus φ underflows or exceeds the calculator’s numeric range. Adjust R, k, or D_eff.",
        );
      }
      const eta =
        phi < 1e-3
          ? 1 - (phi * phi) / 15 + (2 * phi ** 4) / 315
          : phi > 30
            ? (3 * (phi - 1)) / (phi * phi)
            : (3 / (phi * phi)) * (phi / Math.tanh(phi) - 1);
      const rSqOverD =
        (0.01 * values.radiusMm * values.radiusMm) / values.dEffCm2S;
      const phiWp = (values.obsRateMolM3S * rSqOverD) / values.cSurfMolM3;
      const tVoidS = values.bedLengthM / values.velocityMS;
      const tStS = tVoidS * (1 + values.capacityRatio);
      const tStMin = tStS / 60;
      result = [
        { label: "Spherical Thiele modulus φ", value: phi, unit: "" },
        { label: "Internal effectiveness factor η", value: eta, unit: "" },
        {
          label: "Observable Weisz–Prater parameter Φ_WP",
          value: phiWp,
          unit: "",
        },
        {
          label: "Bed void residence time t_void = L/u",
          value: tVoidS,
          unit: "s",
        },
        {
          label: "Stoichiometric breakthrough time t_st",
          value: tStS,
          unit: "s",
        },
        {
          label: "Stoichiometric breakthrough time",
          value: tStMin,
          unit: "min",
        },
      ];
      break;
    }
    default:
      throw new Error(`Unknown facilities-nuclear study tool: ${tool.id}`);
  }
  return assertFiniteStudyToolResult(result);
}

export function buildCurve(
  tool: StudyTool,
  input: Record<string, string>,
): StudyToolCurve | null {
  const v = parseValues(tool, input);
  if (!v) return null;
  return buildFacilitiesCurve(tool, v, input);
}

export const facilitiesCategoryModule: StudyToolCategoryModule = {
  category: "facilities-nuclear",
  specs,
  calculate,
  buildCurve,
};
