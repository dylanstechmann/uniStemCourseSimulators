import { buildFoundationalCurve } from "../studyToolCurves/foundationalCurves";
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
    id: "dilution",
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
  },
  {
    id: "buffer",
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
  },
  {
    id: "enzyme",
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
  },
  {
    id: "rc",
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
  },
  {
    id: "diffusion",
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
  },
  {
    id: "ohm",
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
  },
  {
    id: "crystal-diffraction",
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
  },
  {
    id: "stream-balance",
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
  },
  {
    id: "tolerance-stack",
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
  },
  {
    id: "process-capability",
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
  },
  {
    id: "beer-lambert-lod-calibration",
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
  },
  {
    id: "arrhenius-eyring-kinetics",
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
  },
  {
    id: "projectile-harmonic-dynamics",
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
  },
  {
    id: "matrix-2x2-eigen-condition",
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
  },
  {
    id: "numerical-ode-stability-error",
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
  },
  {
    id: "sample-size-confidence-interval",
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
  },
  {
    id: "exponential-logistic-growth",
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
  },
  {
    id: "bioethics-dp-fdr-budget",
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
  },
  {
    id: "boltzmann-partition-quantum-well",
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
  },
  {
    id: "optics-abbe-gaussian-snr",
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
  },
  {
    id: "mass-spec-quadrupole-tof-resolution",
    equationTex:
      "\\begin{gathered} t = L\\sqrt{\\frac{m}{2 z e V}}, \\quad q = \\frac{4 z e V_{\\mathrm{rf}}}{m r_0^2 \\Omega^2} \\; (\\Omega = 2\\pi f_{\\mathrm{rf}}) \\\\ R = \\frac{m}{\\Delta m}, \\quad \\delta_{\\mathrm{ppm}} = \\frac{m_{\\mathrm{obs}} - m_{\\mathrm{true}}}{m_{\\mathrm{true}}} \\times 10^6 \\end{gathered}",
    assumptions:
      "Ideal collision-free linear time-of-flight drift (CODATA u = 1.660539×10⁻²⁷ kg, e = 1.602177×10⁻¹⁹ C) paired with an ideal hyperbolic RF-only quadrupole stability check (a = 0, RF-only low-mass cutoff at Mathieu q = 0.908), FWHM resolving power R = m/Δm, and signed ppm mass accuracy. Limitations: neglects initial spatial/kinetic energy spread, reflectron turnaround, fringing fields, space charge, and isotopic fine structure. Synthetic bioanalytical teaching model only — non-operational, not clinical proteomics validation, analytical method certification, or instrument calibration.",
    fields: [
      {
        id: "massDa",
        label: "Ion mass m (Da)",
        initial: "1000",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "chargeZ",
        label: "Ion charge state z (integer ≥ 1)",
        initial: "2",
        minimum: 1,
        maximum: 100,
      },
      {
        id: "flightLenM",
        label: "TOF field-free drift length L (m)",
        initial: "1.5",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "accelVoltV",
        label: "TOF accelerating voltage V (V)",
        initial: "20000",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "rfVoltV",
        label: "Quadrupole RF zero-to-peak voltage V_rf (V)",
        initial: "400",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "rodRadiusMm",
        label: "Quadrupole field radius r₀ (mm)",
        initial: "4.0",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "rfFreqMhz",
        label: "Quadrupole RF drive frequency f_rf (MHz)",
        initial: "1.0",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "peakWidthDa",
        label: "Peak width FWHM Δm (Da)",
        initial: "0.05",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "massErrorMda",
        label: "Signed mass error m_obs − m_true (mDa)",
        initial: "2.0",
      },
    ],
  },
];

export const specs: StudyTool[] = hydrateCategoryTools(
  "foundational",
  categorySpecs,
);

export function calculate(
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
        { label: "Mass-to-charge ratio m/z", value: mz, unit: "Th" },
        { label: "Linear TOF drift time t", value: tofUs, unit: "μs" },
        { label: "Quadrupole Mathieu parameter q", value: mathieuQ, unit: "" },
        {
          label: "RF-only stability (1 = q < 0.908, 0 = unstable)",
          value: rfStable,
          unit: "",
        },
        {
          label: "RF-only low-mass cutoff (m/z)_min",
          value: mzCutoff,
          unit: "Th",
        },
        {
          label: "FWHM resolving power R = m/Δm",
          value: resolvingPower,
          unit: "",
        },
        { label: "Relative mass error", value: ppmError, unit: "ppm" },
      ];
      break;
    }
    default:
      throw new Error(`Unknown foundational study tool: ${tool.id}`);
  }
  return assertFiniteStudyToolResult(result);
}

export function buildCurve(
  tool: StudyTool,
  input: Record<string, string>,
): StudyToolCurve | null {
  const v = parseValues(tool, input);
  if (!v) return null;
  return buildFoundationalCurve(tool, v, input);
}

export const foundationalCategoryModule: StudyToolCategoryModule = {
  category: "foundational",
  specs,
  calculate,
  buildCurve,
};
