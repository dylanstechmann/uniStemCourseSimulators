import { buildFoundationalChemAnalyticalCurve } from "../studyToolCurves/foundationalChemAnalyticalCurves";
import { parseValues, type StudyToolCurve } from "../studyToolCurves/shared";
import {
  assertFiniteStudyToolResult,
  boundedField,
  hydrateCategoryTools,
  nonNegField,
  numField,
  parseStudyToolInput,
  posField,
  resultRow,
  type StudyTool,
  type StudyToolCategoryModule,
  type StudyToolResult,
  type StudyToolSpec,
} from "./shared";

const categorySpecs: StudyToolSpec[] = [
  {
    id: "dilution",
    equationTex: "C_1 V_1 = C_2 V_2, \\quad V_1 = \\frac{C_2 V_2}{C_1}",
    assumptions:
      "Uses the same concentration unit for stock and target and assumes additive volumes. The target cannot exceed the stock concentration.",
    fields: [
      posField("stock", "Stock concentration (mM)", "100"),
      nonNegField("target", "Target concentration (mM)", "2"),
      posField("volume", "Final volume (mL)", "25"),
    ],
  },
  {
    id: "buffer",
    equationTex:
      "\\mathrm{pH} = \\mathrm{p}K_a + \\log_{10}\\!\\left(\\frac{[\\text{base}]}{[\\text{acid}]}\\right)",
    assumptions:
      "Assumes both conjugate forms are present and concentration ratios approximate activity ratios. Account for any strong acid or base reaction before entering the remaining concentrations.",
    fields: [
      numField("pka", "pKa", "7.2"),
      posField("base", "Conjugate-base concentration (mM)", "10"),
      posField("acid", "Conjugate-acid concentration (mM)", "1"),
    ],
  },
  {
    id: "enzyme",
    equationTex: "v = \\frac{V_{\\max}[S]}{K_m + [S]}",
    assumptions:
      "Assumes initial-rate, steady-state Michaelis–Menten behavior, with no inhibitor or cooperativity. Km and substrate concentration use the same unit.",
    fields: [
      nonNegField("vmax", "Vmax (μM/min)", "100"),
      posField("km", "Km (μM)", "5"),
      nonNegField("substrate", "Substrate concentration (μM)", "10"),
    ],
  },
  {
    id: "diffusion",
    equationTex:
      "t_{\\text{scale}} = \\frac{L^2}{D}, \\quad \\langle r^2 \\rangle = 2 d D t",
    assumptions:
      "Assumes free-space, isotropic diffusion with no advection, boundaries, or reactions. The characteristic time is L²/D; the RMS times set ⟨r²⟩ = 2dDt. They describe ensemble spreading, not first-passage or target-arrival times, which also depend on starting position and boundary conditions.",
    fields: [
      nonNegField("length", "Diffusion distance (μm)", "100"),
      posField("diffusivity", "Diffusivity (m²/s)", "1e-9"),
    ],
  },
  {
    id: "crystal-diffraction",
    equationTex:
      "\\begin{gathered} d_{hkl} = \\frac{a}{\\sqrt{h^2 + k^2 + l^2}}, \\quad 2 d \\sin\\theta = \\lambda \\\\ 2\\theta = 2\\arcsin\\!\\left(\\frac{\\lambda}{2d}\\right) \\end{gathered}",
    assumptions:
      "Cubic, first-order toy model only. Lattice parameter and wavelength must use the same length unit (nm here); h, k and l are nonnegative integers and cannot all be zero. This is not phase identification, crystallographic refinement, an instrument procedure or a source of instrument settings.",
    fields: [
      posField("a", "Cubic lattice parameter a (nm)", "0.4"),
      nonNegField("h", "Miller index h", "1"),
      nonNegField("k", "Miller index k", "0"),
      nonNegField("l", "Miller index l", "0"),
      posField("wavelength", "Wavelength λ (nm)", "0.154"),
    ],
  },
  {
    id: "stream-balance",
    equationTex:
      "\\begin{gathered} A_{\\text{in}} = F z_A, \\quad B_{\\text{formed}} = X A_{\\text{in}} \\\\ A_{\\text{out}} = A_{\\text{in}} - B_{\\text{formed}}, \\quad B_{\\text{product}} = R B_{\\text{formed}} \\end{gathered}",
    assumptions:
      "Steady synthetic arithmetic for exactly 1 mol A → 1 mol B, with no other reaction and no invented recycle, bypass or accumulation. Feed flow is total mol/h, zA is feed A mole fraction, X is fractional conversion of feed A and R is fractional recovery of formed B into product. B unrecovered is formed B minus product B. Closure residual is A in − A out − B formed. Missing data are not zero; this is not a plant recipe, operating target or safety assessment.",
    fields: [
      nonNegField("feed", "Total feed flow (mol/h)", "100"),
      nonNegField("feedFraction", "Feed A mole fraction", "0.8", 1),
      nonNegField("conversion", "A conversion fraction", "0.5", 1),
      nonNegField("recovery", "B recovery fraction", "0.9", 1),
    ],
  },
  {
    id: "tolerance-stack",
    equationTex:
      "X_{\\text{nom}} = \\sum_{i} x_i, \\quad T_{\\text{WC}} = \\sum_{i} t_i, \\quad T_{\\text{RSS}} = \\sqrt{\\sum_{i} t_i^2}",
    assumptions:
      "Adds three signed nominal dimensions in one declared linear direction; each symmetric tolerance is ±tᵢ. Worst case is the arithmetic sum. RSS is shown only after explicitly declaring independent variation; it is a conditional statistical model, not a guaranteed limit. This does not establish GD&T compliance, inspection acceptance, assembly conformity or design release.",
    fields: [
      numField("x1", "Nominal dimension 1 (mm)", "10"),
      numField("x2", "Nominal dimension 2 (mm)", "20"),
      numField("x3", "Nominal dimension 3 (mm)", "30"),
      nonNegField("t1", "Symmetric tolerance 1 (±mm)", "0.1"),
      nonNegField("t2", "Symmetric tolerance 2 (±mm)", "0.2"),
      nonNegField("t3", "Symmetric tolerance 3 (±mm)", "0.3"),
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
  },
  {
    id: "process-capability",
    equationTex:
      "C_p = \\frac{\\mathrm{USL} - \\mathrm{LSL}}{6s}, \\quad C_{pk} = \\frac{\\min(\\mathrm{USL} - \\bar{x},\\; \\bar{x} - \\mathrm{LSL})}{3s}",
    assumptions:
      "Uses the entered sample standard deviation s and consistent units. Cp/Cpk are omitted for unknown or unstable process states and require LSL < USL and s > 0 even for those states. A stable declaration does not prove normality, appropriate subgrouping/pooling, measurement adequacy or future performance. Arithmetic alone never means capable, accepted, conforming, validated or release-approved.",
    fields: [
      numField("mean", "Sample mean", "50"),
      posField("sd", "Sample standard deviation s", "2"),
      numField("lsl", "Lower specification limit (LSL)", "40"),
      numField("usl", "Upper specification limit (USL)", "60"),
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
  },
  {
    id: "beer-lambert-lod-calibration",
    equationTex:
      "\\begin{gathered} A = \\varepsilon b c, \\quad T = 10^{-A} \\times 100\\% \\\\ \\mathrm{LOD} = \\frac{3.3\\,\\sigma_{\\text{blank}}}{m}, \\quad \\mathrm{LOQ} = \\frac{10\\,\\sigma_{\\text{blank}}}{m} \\end{gathered}",
    assumptions:
      "Dilute monochromatic Beer–Lambert regime (typically A < 1) with negligible stray light, turbidity, or chemical association. Linear calibration LOD/LOQ conventions are synthetic teaching estimates, not analytical method validation.",
    fields: [
      nonNegField("absorbance", "Measured net absorbance A", "0.45", 5),
      posField("epsilon", "Molar absorptivity ε (M⁻¹ cm⁻¹)", "15000"),
      posField("pathLength", "Cuvette path length b (cm)", "1"),
      nonNegField("blankSd", "Blank absorbance SD σblank", "0.002"),
      posField("slope", "Calibration slope m (abs/μM)", "0.015"),
    ],
  },
  {
    id: "arrhenius-eyring-kinetics",
    equationTex:
      "\\begin{gathered} \\frac{k_2}{k_1} = \\exp\\!\\left[-\\frac{E_a}{R}\\left(\\frac{1}{T_2} - \\frac{1}{T_1}\\right)\\right], \\quad t_{1/2} = \\frac{\\ln 2}{k_2} \\\\ Q_{10} = \\exp\\!\\left[\\frac{E_a}{R}\\cdot\\frac{10}{T_1(T_1 + 10)}\\right] \\end{gathered}",
    assumptions:
      "Single rate-limiting elementary first-order step with temperature-independent activation energy Ea (R = 8.314462618×10⁻³ kJ/(mol·K)). Excludes enzyme denaturation, solvent boiling/freezing, and competing pathways.",
    fields: [
      nonNegField("ea", "Activation energy Ea (kJ/mol)", "60"),
      boundedField("t1", "Reference temperature T1 (K)", "298.15", 100, 2000),
      boundedField("t2", "Target temperature T2 (K)", "310.15", 100, 2000),
      posField("k1", "Reference rate constant k1 (1/s)", "0.001"),
    ],
  },
  {
    id: "bioethics-dp-fdr-budget",
    equationTex:
      "\\begin{gathered} \\varepsilon_{\\text{tot}} = k\\varepsilon_q, \\quad P_{\\max} = \\frac{e^{\\varepsilon_{\\text{tot}}}}{1 + e^{\\varepsilon_{\\text{tot}}}} \\\\ \\mathrm{PPV} = \\frac{\\pi(1 - \\beta)}{\\pi(1 - \\beta) + (1 - \\pi)\\alpha} \\end{gathered}",
    assumptions:
      "Basic sequential pure-DP composition starting from an uninformative 50% membership prior and a single-test two-sided Bayesian PPV/FDR calculation without publication bias or p-hacking inflation. Synthetic governance teaching model only — not legal, HIPAA, GDPR, or IRB compliance advice.",
    fields: [
      posField("epsQuery", "Per-query privacy loss εq", "0.35", 10),
      boundedField("queries", "Sequential queries k", "4", 1, 100),
      posField("prior", "Prior true-hypothesis prevalence π (0–1)", "0.15", 1),
      posField("power", "Statistical power 1 − β (0–1)", "0.8", 1),
      posField("alpha", "Significance threshold α (0–1)", "0.05", 1),
    ],
  },
  {
    id: "mass-spec-quadrupole-tof-resolution",
    equationTex:
      "\\begin{gathered} t = L\\sqrt{\\frac{m}{2 z e V}}, \\quad q = \\frac{4 z e V_{\\mathrm{rf}}}{m r_0^2 \\Omega^2} \\; (\\Omega = 2\\pi f_{\\mathrm{rf}}) \\\\ R = \\frac{m}{\\Delta m}, \\quad \\delta_{\\mathrm{ppm}} = \\frac{m_{\\mathrm{obs}} - m_{\\mathrm{true}}}{m_{\\mathrm{true}}} \\times 10^6 \\end{gathered}",
    assumptions:
      "Ideal collision-free linear time-of-flight drift (CODATA u = 1.660539×10⁻²⁷ kg, e = 1.602177×10⁻¹⁹ C) paired with an ideal hyperbolic RF-only quadrupole stability check (a = 0, RF-only low-mass cutoff at Mathieu q = 0.908), FWHM resolving power R = m/Δm, and signed ppm mass accuracy. Limitations: neglects initial spatial/kinetic energy spread, reflectron turnaround, fringing fields, space charge, and isotopic fine structure. Synthetic bioanalytical teaching model only — non-operational, not clinical proteomics validation, analytical method certification, or instrument calibration.",
    fields: [
      posField("massDa", "Ion mass m (Da)", "1000"),
      boundedField("chargeZ", "Ion charge state z (integer ≥ 1)", "2", 1, 100),
      posField("flightLenM", "TOF field-free drift length L (m)", "1.5"),
      posField("accelVoltV", "TOF accelerating voltage V (V)", "20000"),
      posField("rfVoltV", "Quadrupole RF zero-to-peak voltage V_rf (V)", "400"),
      posField("rodRadiusMm", "Quadrupole field radius r₀ (mm)", "4.0"),
      posField("rfFreqMhz", "Quadrupole RF drive frequency f_rf (MHz)", "1.0"),
      posField("peakWidthDa", "Peak width FWHM Δm (Da)", "0.05"),
      numField("massErrorMda", "Signed mass error m_obs − m_true (mDa)", "2.0"),
    ],
  },
];

const specs: StudyTool[] = hydrateCategoryTools("foundational", categorySpecs);

function calculate(
  tool: StudyTool,
  input: Record<string, string>,
): StudyToolResult {
  const values = parseStudyToolInput(tool, input);
  let result: StudyToolResult;
  switch (tool.id) {
    case "dilution": {
      if (values.target > values.stock)
        throw new Error(
          "The target concentration cannot exceed the stock concentration by dilution.",
        );
      const stockVolume = (values.target / values.stock) * values.volume;
      result = [
        resultRow("Stock volume", stockVolume, "mL"),
        resultRow("Diluent volume", values.volume - stockVolume, "mL"),
      ];
      break;
    }
    case "buffer":
      result = [
        resultRow(
          "Approximate pH",
          values.pka + Math.log10(values.base) - Math.log10(values.acid),
        ),
      ];
      break;
    case "enzyme": {
      const ratio = values.substrate / values.km;
      const fraction =
        values.substrate >= values.km
          ? 1 / (1 + values.km / values.substrate)
          : ratio / (1 + ratio);
      result = [
        resultRow("Initial rate", values.vmax * fraction, "μM/min"),
        resultRow("Fraction of Vmax", fraction * 100, "%"),
      ];
      break;
    }
    case "diffusion": {
      const scale = (values.length * 1e-6) ** 2 / values.diffusivity;
      result = [
        resultRow("Characteristic diffusion time", scale, "s"),
        resultRow("Time to RMS distance on a line", scale / 2, "s"),
        resultRow("Time to RMS distance in a plane", scale / 4, "s"),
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
        resultRow("Cubic interplanar spacing d", spacing, "nm"),
        resultRow("Bragg angle θ", theta, "°"),
        resultRow("Diffraction angle 2θ", 2 * theta, "°"),
      ];
      break;
    }
    case "stream-balance": {
      const aIn = values.feed * values.feedFraction;
      const bFormed = aIn * values.conversion;
      const aOut = aIn - bFormed;
      const bProduct = bFormed * values.recovery;
      result = [
        resultRow("A in", aIn, "mol/h"),
        resultRow("A out", aOut, "mol/h"),
        resultRow("B formed", bFormed, "mol/h"),
        resultRow("B product", bProduct, "mol/h"),
        resultRow("B unrecovered", bFormed - bProduct, "mol/h"),
        resultRow("A balance closure residual", aIn - aOut - bFormed, "mol/h"),
      ];
      break;
    }
    case "tolerance-stack": {
      const model = input.variationModel ?? "not-declared";
      if (!["not-declared", "independent"].includes(model))
        throw new Error("Select a declared RSS variation model.");
      result = [
        resultRow("Nominal total", values.x1 + values.x2 + values.x3, "mm"),
        resultRow(
          "Worst-case tolerance (±)",
          values.t1 + values.t2 + values.t3,
          "mm",
        ),
      ];
      if (model === "independent")
        result.push(
          resultRow(
            "Conditional independent RSS tolerance (±)",
            Math.hypot(values.t1, values.t2, values.t3),
            "mm",
          ),
        );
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
          resultRow("Cp (declared stable process)", cp),
          resultRow("Cpk (declared stable process)", cpk),
        ];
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
        resultRow("Percent transmittance T", transmittance, "%"),
        resultRow("Estimated concentration c", concUm, "μM"),
        resultRow("Calibration LOD (3.3σ/m)", lodUm, "μM"),
        resultRow("Calibration LOQ (10σ/m)", loqUm, "μM"),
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
        resultRow("Rate constant ratio k2/k1", ratio),
        resultRow("Target rate constant k2", k2, "1/s"),
        resultRow("First-order half-life at T2", halfLife, "s"),
        resultRow("Local Q10 factor around T1", q10),
        resultRow(
          "Activation energy Ea (kcal/mol)",
          values.ea / 4.184,
          "kcal/mol",
        ),
      ];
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
        resultRow("Total sequential privacy budget εtot", epsTotal),
        resultRow(
          "Worst-case DP membership bound Pmax (50% prior)",
          pMaxPct,
          "%",
        ),
        resultRow("Bayesian positive predictive value PPV", ppvPct, "%"),
        resultRow("Bayesian false discovery rate FDR", fdrPct, "%"),
      ];
      break;
    }
    case "mass-spec-quadrupole-tof-resolution": {
      if (!Number.isInteger(values.chargeZ)) {
        throw new Error(
          "Ion charge state z must be an integer between 1 and 100.",
        );
      }
      const uKg = 1.6605390666e-27;
      const elemCharge = 1.602176634e-19;
      const qLimit = 0.908;
      const mz = values.massDa / values.chargeZ;
      const mzKgPerC = (mz * uKg) / elemCharge;
      const tofArg = mzKgPerC / (2 * values.accelVoltV);
      if (!Number.isFinite(tofArg) || tofArg <= 0) {
        throw new Error(
          "TOF flight-time ratio m/(2 z e V) underflows or exceeds the calculator’s numeric range.",
        );
      }
      const tofUs = values.flightLenM * Math.sqrt(tofArg) * 1e6;
      const r0Omega =
        values.rodRadiusMm * 1e-3 * (2 * Math.PI * values.rfFreqMhz * 1e6);
      const r0OmegaSq = r0Omega * r0Omega;
      const qDenom = mzKgPerC * r0OmegaSq;
      if (!Number.isFinite(qDenom) || qDenom <= 0) {
        throw new Error(
          "Quadrupole Mathieu denominator m r₀² Ω² underflows or exceeds the calculator’s numeric range.",
        );
      }
      const mathieuQ = (4 * values.rfVoltV) / qDenom;
      const rfStable = mathieuQ < qLimit ? 1 : 0;
      const mzCutoff =
        (4 * values.rfVoltV * elemCharge) / (qLimit * uKg * r0OmegaSq);
      const resolvingPower = values.massDa / values.peakWidthDa;
      const ppmError = (1000 * values.massErrorMda) / values.massDa;
      result = [
        resultRow("Mass-to-charge ratio m/z", mz, "Th"),
        resultRow("Linear TOF drift time t", tofUs, "μs"),
        resultRow("Quadrupole Mathieu parameter q", mathieuQ),
        resultRow("RF-only stability (1 = q < 0.908, 0 = unstable)", rfStable),
        resultRow("RF-only low-mass cutoff (m/z)_min", mzCutoff, "Th"),
        resultRow("FWHM resolving power R = m/Δm", resolvingPower),
        resultRow("Relative mass error", ppmError, "ppm"),
      ];
      break;
    }
    default:
      throw new Error(
        `Unknown foundational-chem-analytical study tool: ${tool.id}`,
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
  return buildFoundationalChemAnalyticalCurve(tool, v, input);
}

export const foundationalChemAnalyticalSubmodule: StudyToolCategoryModule = {
  category: "foundational",
  specs,
  calculate,
  buildCurve,
};
