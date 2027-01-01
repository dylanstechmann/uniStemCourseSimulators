import { buildFacilitiesNuclearReactorCurve } from "../studyToolCurves/facilitiesNuclearReactorCurves";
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
];
const specs: StudyTool[] = hydrateCategoryTools(
  "facilities-nuclear",
  categorySpecs,
);

function calculate(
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

    default:
      throw new Error(
        `Unknown facilities-nuclear-reactor study tool: ${tool.id}`,
      );
  }
  return assertFiniteStudyToolResult(result);
}

function buildCurve(
  tool: StudyTool,
  input: Record<string, string>,
): StudyToolCurve | null {
  const v = parseValues(tool, input);
  if (!v) return null;
  return buildFacilitiesNuclearReactorCurve(tool, v);
}

export const facilitiesNuclearReactorSubmodule: StudyToolCategoryModule = {
  category: "facilities-nuclear",
  specs,
  calculate,
  buildCurve,
};
