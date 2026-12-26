import { buildFacilitiesCoreCurve } from "../studyToolCurves/facilitiesCoreCurves";
import { parseValues, type StudyToolCurve } from "../studyToolCurves/shared";
import type { FacilitiesSubmodule } from "./facilitiesMerge";
import {
  assertFiniteStudyToolResult,
  hydrateCategoryTools,
  parseStudyToolInput,
  type StudyTool,
  type StudyToolResult,
  type StudyToolSpec,
} from "./shared";

const categorySpecs: StudyToolSpec[] = [
  {
    id: "habitat-ledger",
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
    id: "pipe-reynolds-darcy",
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
    id: "lumped-biot-heat-exchanger",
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
    id: "hvac-cleanroom-ach-psychrometrics",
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
      throw new Error(`Unknown facilities-core study tool: ${tool.id}`);
  }
  return assertFiniteStudyToolResult(result);
}

export function buildCurve(
  tool: StudyTool,
  input: Record<string, string>,
): StudyToolCurve | null {
  const v = parseValues(tool, input);
  if (!v) return null;
  return buildFacilitiesCoreCurve(tool, v, input);
}

export const facilitiesCoreSubmodule: FacilitiesSubmodule = {
  specs,
  calculate,
  buildCurve,
};
