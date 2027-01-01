import { buildFacilitiesRadiationEnergyCurve } from "../studyToolCurves/facilitiesRadiationEnergyCurves";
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
  {
    id: "pv-array-battery-autonomy",
    equationTex:
      "\\begin{gathered} E_{\\mathrm{day}} = P_{\\mathrm{kWp}} H_{\\mathrm{psh}} \\eta_d, \\quad E_{\\mathrm{usable}} = C_{\\mathrm{batt}} \\mathrm{DoD}\\,\\eta_{\\mathrm{rt}} \\\\ t_{\\mathrm{auto}} = \\frac{E_{\\mathrm{usable}}}{E_{\\mathrm{load}}}, \\quad \\mathrm{ARL} = \\frac{E_{\\mathrm{day}}}{E_{\\mathrm{load}}}, \\quad P_{\\mathrm{kWp,crit}} = \\frac{E_{\\mathrm{load}}}{H_{\\mathrm{psh}} \\eta_d} \\end{gathered}",
    assumptions:
      "Average-day energy-balance sizing with the peak-sun-hours method: array yield = kWp × peak sun hours × system derate, usable battery energy = capacity × depth of discharge × round-trip efficiency, autonomy = usable energy / daily load, and array-to-load ratio ARL = daily yield / daily load. Limitations: uses one design day rather than hourly solar and load profiles, and ignores temperature/irradiance derating detail, inverter clipping, battery calendar and throughput degradation, seasonal autonomy deficits and grid backup. Synthetic energy-sizing teaching model only — non-operational, not a grid-interconnection study, electrical-permit design, or battery-safety certification.",
    fields: [
      {
        id: "arrayKwp",
        label: "Array rating P_kWp (kWp)",
        initial: "5",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "peakSunHours",
        label: "Peak sun hours H_psh (h/day)",
        initial: "4.5",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 24,
      },
      {
        id: "derateFactor",
        label: "System derate factor η_d (0–1)",
        initial: "0.8",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 1,
      },
      {
        id: "dailyLoadKwh",
        label: "Daily load E_load (kWh/day)",
        initial: "12",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "batteryKwh",
        label: "Battery capacity C_batt (kWh)",
        initial: "20",
        minimum: 0,
      },
      {
        id: "depthOfDischarge",
        label: "Depth of discharge DoD (0–1)",
        initial: "0.8",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 1,
      },
      {
        id: "roundTripEfficiency",
        label: "Round-trip efficiency η_rt (0–1)",
        initial: "0.9",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 1,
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

    case "pv-array-battery-autonomy": {
      const dailyYield =
        values.arrayKwp * values.peakSunHours * values.derateFactor;
      const usable =
        values.batteryKwh *
        values.depthOfDischarge *
        values.roundTripEfficiency;
      result = [
        {
          label: "Daily array yield E_day",
          value: dailyYield,
          unit: "kWh/day",
        },
        {
          label: "Daily energy balance (yield − load)",
          value: dailyYield - values.dailyLoadKwh,
          unit: "kWh/day",
        },
        {
          label: "Usable battery energy E_usable",
          value: usable,
          unit: "kWh",
        },
        {
          label: "Battery-only autonomy",
          value: usable / values.dailyLoadKwh,
          unit: "days",
        },
        {
          label: "Array-to-load ratio ARL",
          value: dailyYield / values.dailyLoadKwh,
          unit: "×",
        },
        {
          label: "Array rating to close the daily load",
          value:
            values.dailyLoadKwh / (values.peakSunHours * values.derateFactor),
          unit: "kWp",
        },
        {
          label: "Annual array yield",
          value: dailyYield * 365,
          unit: "kWh/yr",
        },
      ];
      break;
    }
    default:
      throw new Error(
        `Unknown facilities-radiation-energy study tool: ${tool.id}`,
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
  return buildFacilitiesRadiationEnergyCurve(tool, v);
}

export const facilitiesRadiationEnergySubmodule: StudyToolCategoryModule = {
  category: "facilities-nuclear",
  specs,
  calculate,
  buildCurve,
};
