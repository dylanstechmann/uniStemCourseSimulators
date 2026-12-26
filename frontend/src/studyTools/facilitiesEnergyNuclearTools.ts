import { buildFacilitiesEnergyNuclearCurve } from "../studyToolCurves/facilitiesEnergyNuclearCurves";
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
    id: "reactor-six-factor",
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
    id: "bateman-decay-counting",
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
    id: "electrochem-nernst-butler-volmer",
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
    id: "plasma-lawson-vacuum-conductance",
    equationTex:
      "\\begin{gathered} \\lambda_D = \\sqrt{\\frac{\\varepsilon_0 k_B T_e}{n_e e^2}}, \\quad n T \\tau_E \\ge 3.0 \\times 10^{21}\\,\\mathrm{keV\\cdot s/m^3} \\\\ S_{\\mathrm{eff}} = \\frac{S_p C}{S_p + C}, \\quad P(t) = P_\\infty + (P_0 - P_\\infty)e^{-(S_{\\mathrm{eff}}/V)t}, \\quad P_\\infty = \\frac{Q_{\\mathrm{gas}}}{S_{\\mathrm{eff}}} \\end{gathered}",
    assumptions:
      "Quasi-neutral weakly coupled Maxwellian electron plasma Debye screening (CODATA ε₀, e), zero-dimensional D–T Lawson triple-product comparison against the canonical 3.0×10²¹ keV·s/m³ ignition benchmark near 15 keV, and lumped isothermal constant-conductance UHV chamber pump-down with steady outgassing throughput Q_gas. Limitations: omits radial plasma profiles, impurity bremsstrahlung dilution, Knudsen regime transitions in variable duct conductance, and time-decaying wall desorption. Synthetic plasma-vacuum teaching model only — non-operational, not fusion reactor licensing, ASME vacuum-vessel stamping, or cryogenic ODH safety clearance.",
    fields: [
      {
        id: "densityE20",
        label: "Electron density n_e (×10²⁰ m⁻³)",
        initial: "1.0",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "tempKev",
        label: "Plasma temperature T (keV)",
        initial: "15",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "tauES",
        label: "Energy confinement time τ_E (s)",
        initial: "3.0",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "pumpSpeedLs",
        label: "Nominal pump speed S_p (L/s)",
        initial: "500",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "conductanceLs",
        label: "Duct conductance C (L/s)",
        initial: "250",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "volumeL",
        label: "Chamber volume V (L)",
        initial: "200",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "pInitPa",
        label: "Initial chamber pressure P₀ (Pa)",
        initial: "1.0",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "outgasPaLs",
        label: "Outgassing throughput Q_gas (Pa·L/s)",
        initial: "0.0001",
        minimum: 0,
      },
      {
        id: "pumpTimeS",
        label: "Elapsed pump-down time t (s)",
        initial: "10",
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
    case "plasma-lawson-vacuum-conductance": {
      const eps0 = 8.8541878128e-12;
      const elemCharge = 1.602176634e-19;
      const lawsonRefE21 = 3.0;
      const neM3 = values.densityE20 * 1e20;
      const debyeArg = (eps0 * values.tempKev * 1000) / (neM3 * elemCharge);
      if (!Number.isFinite(debyeArg) || debyeArg <= 0) {
        throw new Error(
          "Debye length argument ε₀ k_B T_e / (n_e e²) underflows or exceeds the calculator’s numeric range.",
        );
      }
      const debyeUm = Math.sqrt(debyeArg) * 1e6;
      const tripleE21 = 0.1 * values.densityE20 * values.tempKev * values.tauES;
      const ignitionRatio = tripleE21 / lawsonRefE21;
      const sEff =
        values.pumpSpeedLs >= values.conductanceLs
          ? values.conductanceLs /
            (1 + values.conductanceLs / values.pumpSpeedLs)
          : values.pumpSpeedLs /
            (1 + values.pumpSpeedLs / values.conductanceLs);
      const tauP = values.volumeL / sEff;
      if (!Number.isFinite(tauP) || tauP <= 0) {
        throw new Error(
          "Pump-down time constant V/S_eff underflows or exceeds the calculator’s numeric range.",
        );
      }
      const pInf = values.outgasPaLs / sEff;
      const pAtT =
        pInf + (values.pInitPa - pInf) * Math.exp(-values.pumpTimeS / tauP);
      result = [
        { label: "Electron Debye length λ_D", value: debyeUm, unit: "μm" },
        {
          label: "Lawson triple product nTτ_E",
          value: tripleE21,
          unit: "×10²¹ keV·s/m³",
        },
        {
          label: "D–T ignition ratio (ref 3.0×10²¹)",
          value: ignitionRatio,
          unit: "×",
        },
        { label: "Effective pumping speed S_eff", value: sEff, unit: "L/s" },
        { label: "Pump-down time constant τ_p", value: tauP, unit: "s" },
        { label: "Outgassing base pressure P_∞", value: pInf, unit: "Pa" },
        { label: "Chamber pressure P(t)", value: pAtT, unit: "Pa" },
      ];
      break;
    }
    default:
      throw new Error(
        `Unknown facilities-energy-nuclear study tool: ${tool.id}`,
      );
  }
  return assertFiniteStudyToolResult(result);
}

export function buildCurve(
  tool: StudyTool,
  input: Record<string, string>,
): StudyToolCurve | null {
  const v = parseValues(tool, input);
  if (!v) return null;
  return buildFacilitiesEnergyNuclearCurve(tool, v);
}

export const facilitiesEnergyNuclearSubmodule: FacilitiesSubmodule = {
  specs,
  calculate,
  buildCurve,
};
