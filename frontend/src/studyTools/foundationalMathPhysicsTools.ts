import { buildFoundationalMathPhysicsCurve } from "../studyToolCurves/foundationalMathPhysicsCurves";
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
    id: "rc",
    equationTex:
      "\\begin{gathered} \\tau = RC, \\quad \\frac{V_{\\text{charge}}}{V_{\\text{step}}} = 1 - e^{-t/\\tau} \\\\ \\frac{V_{\\text{discharge}}}{V_0} = e^{-t/\\tau}, \\quad \\frac{E}{E_0} = \\left(\\frac{V}{V_0}\\right)^2 \\end{gathered}",
    assumptions:
      "One ideal capacitor starts at zero volts and charges toward a constant source voltage. A second, initially charged capacitor discharges through the same resistance with the source removed. With 100 kΩ and 10 μF, enter 0.693147 s. The discharging capacitor then retains about 50% of its initial voltage and 25% of its initial energy because stored energy is proportional to voltage squared.",
    fields: [
      posField("resistance", "Resistance (kΩ)", "100"),
      posField("capacitance", "Capacitance (μF)", "10"),
      nonNegField("time", "Time (s)", "1"),
    ],
  },
  {
    id: "ohm",
    equationTex: "I = \\frac{V}{R}, \\quad P = VI",
    assumptions:
      "Assumes a positive, constant ohmic resistance. The voltage sign sets the current direction; dissipated power is nonnegative.",
    fields: [
      numField("voltage", "Voltage (V)", "5"),
      posField("resistance", "Resistance (kΩ)", "10"),
    ],
  },
  {
    id: "projectile-harmonic-dynamics",
    equationTex:
      "\\begin{gathered} \\omega_n = \\sqrt{\\frac{k}{m}}, \\quad T_0 = \\frac{2\\pi}{\\omega_n}, \\quad c_c = 2\\sqrt{km} \\\\ \\zeta = \\frac{c}{c_c}, \\quad E_0 = \\frac{1}{2}k x_0^2 \\end{gathered}",
    assumptions:
      "Linear 1-DOF translational mass–spring–damper with constant stiffness k > 0, viscous damping c ≥ 0, and initial release from rest at displacement x0. Damped frequency ωd is shown only when ζ < 1.",
    fields: [
      posField("mass", "Mass m (kg)", "2"),
      posField("stiffness", "Spring stiffness k (N/m)", "200"),
      nonNegField("damping", "Viscous damping c (N·s/m)", "4"),
      nonNegField("initialDisp", "Initial displacement x0 (m)", "0.1"),
    ],
  },
  {
    id: "matrix-2x2-eigen-condition",
    equationTex:
      "\\begin{gathered} \\operatorname{tr}(A) = a + d, \\quad \\det(A) = ad - bc \\\\ \\lambda = \\frac{\\operatorname{tr}(A) \\pm \\sqrt{\\operatorname{tr}(A)^2 - 4\\det(A)}}{2}, \\quad \\kappa_2(A) = \\frac{\\sigma_{\\max}}{\\sigma_{\\min}} \\end{gathered}",
    assumptions:
      "Exact closed-form invariants for a real 2×2 matrix [[a, b], [c, d]]. Singular values come from the eigenvalues of AᵀA; condition number κ₂ is omitted when the matrix is numerically singular (σmin ≈ 0).",
    fields: [
      numField("a", "Entry a (row 1, col 1)", "4"),
      numField("b", "Entry b (row 1, col 2)", "1"),
      numField("c", "Entry c (row 2, col 1)", "2"),
      numField("d", "Entry d (row 2, col 2)", "3"),
    ],
  },
  {
    id: "numerical-ode-stability-error",
    equationTex:
      "\\begin{gathered} y_{\\text{exact}} = y_0 e^{-\\lambda N h}, \\quad y_{\\text{FE}} = y_0 (1 - h\\lambda)^N \\\\ \\text{FE stable iff } h\\lambda \\le 2 \\end{gathered}",
    assumptions:
      "Scalar linear decay test problem y' = −λy (λ > 0) with constant step size h > 0 and integer step count N (1–500). Forward Euler amplifies oscillations whenever |1 − hλ| > 1 (hλ > 2); classical RK4 remains stable up to hλ ≈ 2.785.",
    fields: [
      posField("lambda", "Decay rate λ (1/s)", "2"),
      posField("stepH", "Step size h (s)", "0.25"),
      boundedField("stepsN", "Number of steps N", "4", 1, 500),
      numField("y0", "Initial value y0", "1"),
    ],
  },
  {
    id: "sample-size-confidence-interval",
    equationTex:
      "\\begin{gathered} \\mathrm{SE} = \\frac{s}{\\sqrt{n}}, \\quad \\mathrm{HW}_{95} = 1.96\\,\\mathrm{SE}, \\quad d = \\frac{\\Delta}{s} \\\\ n_{\\text{arm}} \\approx \\left\\lceil \\frac{2(1.96 + 0.8416)^2}{d^2} \\right\\rceil \\end{gathered}",
    assumptions:
      "Normal large-sample z-approximation assuming independent equal-variance samples and two-sided α = 0.05 with 80% power. Small samples require Student-t quantiles, and real study protocols require prespecified multiplicity and attrition adjustments.",
    fields: [
      posField("sd", "Sample standard deviation s", "10"),
      boundedField(
        "nCurrent",
        "Current sample size n (integer ≥ 2)",
        "25",
        2,
        1000000,
      ),
      posField("targetDelta", "Target mean difference Δ", "5"),
    ],
  },
  {
    id: "exponential-logistic-growth",
    equationTex:
      "\\begin{gathered} N_{\\text{exp}}(t) = N_0 e^{rt}, \\quad t_d = \\frac{\\ln 2}{r} \\\\ N_{\\text{log}}(t) = \\frac{K}{1 + \\left(\\frac{K - N_0}{N_0}\\right)e^{-rt}} \\end{gathered}",
    assumptions:
      "Continuous autonomous single-species logistic equation dN/dt = rN(1 − N/K) with constant r > 0 and K > 0. Inflection time t* is shown only when N0 < K. Teaching model only — omits time delays, stochastic extinction, and resource depletion.",
    fields: [
      posField("n0", "Initial quantity N0", "10"),
      posField("carryingK", "Carrying capacity K", "1000"),
      posField("rateR", "Intrinsic rate r (1/time)", "0.2"),
      nonNegField("timeT", "Elapsed time t", "20"),
    ],
  },
  {
    id: "boltzmann-partition-quantum-well",
    equationTex:
      "\\begin{gathered} E_1 = \\frac{h^2}{8 m_e L^2}, \\quad E_n = n^2 E_1, \\quad x = \\frac{\\Delta E}{k_B T} \\\\ Z = 1 + g e^{-x}, \\quad p_1 = \\frac{g e^{-x}}{Z}, \\quad \\frac{C_V}{k_B} = x^2 p_1 (1 - p_1) \\end{gathered}",
    assumptions:
      "Non-relativistic electron (me = 9.1093837015×10⁻³¹ kg, h = 6.62607015×10⁻³⁴ J·s) in a 1D infinite square well of width L paired with a canonical two-level system (non-degenerate ground state, upper degeneracy g, gap ΔE, kB = 8.617333262×10⁻⁵ eV/K). Synthetic statistical-quantum teaching model only — neglects finite-barrier tunneling, spin-orbit coupling, and inter-particle interactions.",
    fields: [
      posField("wellWidthNm", "Well width L (nm)", "1.0"),
      boundedField("quantumN", "Quantum level n (integer ≥ 1)", "2", 1, 100),
      posField("gapEv", "Two-level energy gap ΔE (eV)", "0.05"),
      boundedField("degeneracyG", "Upper-level degeneracy g", "2", 1),
      posField("temperatureK", "Temperature T (K)", "300"),
    ],
  },
  {
    id: "optics-abbe-gaussian-snr",
    equationTex:
      "\\begin{gathered} d_{\\mathrm{Abbe}} = \\frac{\\lambda}{2\\,\\mathrm{NA}}, \\quad d_{\\mathrm{Rayleigh}} = \\frac{0.61\\,\\lambda}{\\mathrm{NA}}, \\quad d_z = \\frac{2 n \\lambda}{\\mathrm{NA}^2} \\\\ \\frac{1}{s_i} = \\frac{1}{f} - \\frac{1}{s_o}, \\quad M = -\\frac{s_i}{s_o}, \\quad \\mathrm{SNR} = \\frac{N_s}{\\sqrt{N_s + N_{\\mathrm{bg}} + \\sigma_r^2}} \\end{gathered}",
    assumptions:
      "Ideal aberration-free, paraxial scalar diffraction with NA = n·sin θ ≤ n, thin-lens Gaussian optics (so ≠ f; positive si denotes a real image and negative si a virtual image), and unit-quantum-efficiency (QE = 1) Poisson photon shot noise plus uncorrelated Gaussian camera read noise. Limitations: omits dark current, EMCCD excess noise, spherical/chromatic aberrations, photobleaching, and tissue scattering. Synthetic optical teaching model only — non-operational, not clinical microscopy certification, laser-safety sign-off, or instrument calibration.",
    fields: [
      posField("wavelengthNm", "Emission wavelength λ (nm)", "520"),
      posField("na", "Objective numerical aperture NA", "1.2"),
      boundedField(
        "refractiveIndex",
        "Immersion refractive index n",
        "1.33",
        1,
      ),
      posField("focalLengthMm", "Thin-lens focal length f (mm)", "50"),
      posField("objectDistMm", "Object distance so (mm)", "75"),
      nonNegField("signalPhotons", "Signal photons Ns (photons)", "400"),
      nonNegField(
        "backgroundPhotons",
        "Background photons Nbg (photons)",
        "40",
      ),
      nonNegField("readNoiseE", "Camera read noise σr (e⁻)", "3.0"),
    ],
  },
  {
    id: "rf-smith-vswr-friis-link-budget",
    equationTex:
      "\\begin{gathered} |\\Gamma| = \\left|\\frac{Z_L - Z_0}{Z_L + Z_0}\\right|, \\quad \\mathrm{VSWR} = \\frac{1 + |\\Gamma|}{1 - |\\Gamma|}, \\quad \\mathrm{RL} = -20\\log_{10}|\\Gamma| \\\\ \\eta_{\\mathrm{tx}} = (1 - |\\Gamma|^2)\\times 100\\%, \\quad F_{\\mathrm{tot}} = F_1 + \\frac{F_2 - 1}{G_1}, \\quad \\mathrm{NF}_{\\mathrm{tot}} = 10\\log_{10} F_{\\mathrm{tot}} \\end{gathered}",
    assumptions:
      "Lossless uniform transmission line with real characteristic impedance Z₀ > 0 and lumped passive load Z_L = R_L + jX_L (R_L ≥ 0), paired with a room-temperature matched two-stage Friis noise cascade (F_i = 10^(NF_i/10), G₁ = 10^(G₁,dB/10)). Return loss is omitted at exact match (|Γ| = 0), and purely reactive or extreme mismatch (|Γ| → 1) triggers a VSWR singularity error. Limitations: omits line attenuation, frequency dispersion, connector parasitics, noise-match circles (Γ_opt), nonlinear intermodulation (IIP3), and antenna near-field coupling. Synthetic RF/microwave teaching model only — non-operational, not FCC/CE regulatory compliance, RF exposure safety sign-off, or MRI coil/link hardware certification.",
    fields: [
      posField("z0Ohm", "Characteristic impedance Z₀ (Ω)", "50"),
      nonNegField("rLoadOhm", "Load resistance R_L (Ω)", "75"),
      numField("xLoadOhm", "Load reactance X_L (Ω)", "25"),
      nonNegField("nf1Db", "Stage 1 noise figure NF₁ (dB)", "1.5", 100),
      boundedField(
        "gain1Db",
        "Stage 1 available gain G₁ (dB)",
        "20",
        -100,
        100,
      ),
      nonNegField("nf2Db", "Stage 2 noise figure NF₂ (dB)", "6.0", 100),
    ],
  },
  {
    id: "fea-cfd-mesh-gci-cfl-peclet",
    equationTex:
      "\\begin{gathered} e_{21} = \\left|\\frac{\\phi_1 - \\phi_2}{\\phi_1}\\right|, \\quad \\mathrm{GCI}_{21} = \\frac{F_s\\,e_{21}}{r^p - 1}\\times 100\\%, \\quad \\phi_{\\mathrm{ext}} = \\phi_1 + \\frac{\\phi_1 - \\phi_2}{r^p - 1} \\\\ \\mathrm{CFL} = \\frac{u\\,\\Delta t}{\\Delta x}, \\quad \\mathrm{Pe}_c = \\frac{u\\,\\Delta x}{\\alpha} \\end{gathered}",
    assumptions:
      "Asymptotic monotonic Richardson extrapolation for a non-zero scalar functional φ₁ (requiring refinement ratio r > 1, formal/observed order p > 0, safety factor F_s ≥ 1) paired with explicit 1D advective CFL stability (CFL ≤ 1) and central-difference convection–diffusion cell Péclet threshold (Pe_c ≤ 2). Explicit Δt_max is omitted when advection speed u = 0. Limitations: omits oscillatory or pre-asymptotic mesh convergence, three-grid observed-order extraction, multidimensional anisotropic CFL stencils, parabolic diffusion step limits (αΔt/Δx²), and upwind/TVD flux limiters. Synthetic computational-mechanics teaching model only — non-operational, not ASME V&V 20 certification, structural FEA sign-off, or safety-critical CFD qualification.",
    fields: [
      numField("phiFine", "Fine-grid solution φ₁ (φ₁ ≠ 0)", "100.0"),
      numField("phiMedium", "Medium-grid solution φ₂", "98.5"),
      posField("refinementRatio", "Grid refinement ratio r (r > 1)", "2.0"),
      posField("orderP", "Convergence order p", "2.0", 10),
      boundedField(
        "safetyFactor",
        "GCI safety factor F_s (≥ 1)",
        "1.25",
        1,
        10,
      ),
      nonNegField("velocityMs", "Advection speed u (m/s)", "1.5"),
      posField("timeStepS", "Time step Δt (s)", "0.004"),
      posField("cellDxM", "Cell spacing Δx (m)", "0.01"),
      posField("diffusivityM2S", "Diffusivity α (m²/s)", "0.01"),
    ],
  },
  {
    id: "uncertainty-propagation-sigfigs",
    equationTex:
      "\\begin{gathered} q = A^{n} B^{m}, \\quad \\frac{u_q}{q} = \\sqrt{\\left(\\frac{n\\,u_A}{A}\\right)^{2} + \\left(\\frac{m\\,u_B}{B}\\right)^{2}} \\\\ u_q = \\left|q\\right|\\frac{u_q}{q}, \\quad U = k\\,u_q \\end{gathered}",
    assumptions:
      "First-order GUM propagation for independent, uncorrelated inputs of the power-law product q = A^n B^m, with both exponents treated as exact constants and each input represented by one standard uncertainty. Limitations: no covariance term, no Monte Carlo treatment of strongly non-Gaussian or asymmetric distributions, and no significant-figure rounding beyond the reported combined and expanded uncertainties. Synthetic metrology teaching model only — non-operational, not a calibration certificate, accreditation uncertainty budget, or measurement-release decision.",
    fields: [
      posField("valueA", "Input value A", "34.2"),
      nonNegField("absUncA", "Standard uncertainty u_A", "0.3"),
      numField("exponentA", "Exponent n on A", "2"),
      posField("valueB", "Input value B", "1.8"),
      nonNegField("absUncB", "Standard uncertainty u_B", "0.05"),
      numField("exponentB", "Exponent m on B", "0.5"),
      posField("coverageFactor", "Coverage factor k", "2"),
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
    case "rc": {
      const tau = values.resistance * values.capacitance * 1e-3;
      if (!Number.isFinite(tau) || tau <= 0)
        throw new Error(
          "These inputs exceed the calculator’s numeric range. Use smaller or larger values.",
        );
      const elapsed = values.time / tau;
      const remaining = Math.exp(-elapsed);
      result = [
        resultRow("Time constant", tau, "s"),
        resultRow("Voltage step reached", -Math.expm1(-elapsed) * 100, "%"),
        resultRow(
          "Initial voltage remaining during discharge",
          remaining * 100,
          "%",
        ),
        resultRow(
          "Initial energy remaining during discharge",
          remaining ** 2 * 100,
          "%",
        ),
      ];
      break;
    }
    case "ohm": {
      const current = values.voltage / values.resistance;
      result = [
        resultRow("Current", current, "mA"),
        resultRow("Dissipated power", values.voltage * current, "mW"),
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
        resultRow("Natural frequency ωn", omegaN, "rad/s"),
        resultRow("Undamped period T0", period, "s"),
        resultRow("Critical damping cc", cCrit, "N·s/m"),
        resultRow("Damping ratio ζ", zeta),
        resultRow("Initial elastic energy E0", energy, "J"),
        resultRow("Peak undamped acceleration amax", aMax, "m/s²"),
      ];
      if (zeta < 1) {
        result.push(
          resultRow(
            "Damped frequency ωd",
            omegaN * Math.sqrt(1 - zeta * zeta),
            "rad/s",
          ),
        );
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
        resultRow("Trace tr(A)", trace),
        resultRow("Determinant det(A)", det),
        resultRow("Frobenius norm ‖A‖F", frob),
      ];
      if (disc >= 0) {
        const root = Math.sqrt(disc);
        result.push(
          resultRow("Real eigenvalue λ1", 0.5 * (trace + root)),
          resultRow("Real eigenvalue λ2", 0.5 * (trace - root)),
        );
      } else {
        result.push(
          resultRow("Complex eigenvalue real part", 0.5 * trace),
          resultRow(
            "Complex eigenvalue imaginary part (±)",
            0.5 * Math.sqrt(-disc),
          ),
        );
      }
      result.push(
        resultRow("Largest singular value σmax", sigmaMax),
        resultRow("Smallest singular value σmin", sigmaMin),
      );
      if (sigmaMin > 1e-12 * Math.max(1, sigmaMax)) {
        result.push(
          resultRow("2-norm condition number κ2(A)", sigmaMax / sigmaMin),
        );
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
        resultRow("Dimensionless step hλ", z),
        resultRow("Forward Euler |1 − hλ|", ampFe),
        resultRow("Exact solution y(Nh)", yExact),
        resultRow("Forward Euler y_FE(Nh)", yFe),
        resultRow("Forward Euler absolute error", Math.abs(yFe - yExact)),
        resultRow("Classical RK4 y_RK4(Nh)", yRk4),
        resultRow("Classical RK4 absolute error", Math.abs(yRk4 - yExact)),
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
        resultRow("Standard error SE = s/√n", se),
        resultRow("Large-sample 95% CI half-width", halfWidth95),
        resultRow("Standardized effect size (Cohen’s d)", cohensD),
        resultRow(
          "Approximate n per arm (α=0.05, 80% power)",
          nPerArm,
          "subjects/arm",
        ),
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
        resultRow("Exponential projection Nexp(t)", expProj),
        resultRow("Logistic projection Nlog(t)", logProj),
        resultRow("Initial doubling time ln(2)/r", doubling),
        resultRow("Instantaneous logistic rate dN/dt", instRate, "1/time"),
      ];
      if (values.carryingK > values.n0) {
        result.push(
          resultRow("Inflection time t*", Math.log(ratio) / values.rateR),
        );
      }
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
        resultRow("Ground-state well energy E₁", e1Ev, "eV"),
        resultRow("Level-n well energy Eₙ = n²E₁", enEv, "eV"),
        resultRow("Dimensionless gap x = ΔE/(kBT)", x),
        resultRow("Canonical partition function Z", z),
        resultRow("Excited-state population p₁", p1),
        resultRow("Schottky heat capacity CV/kB", cvOverKb),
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
        resultRow("Abbe lateral resolution dAbbe", dAbbe, "nm"),
        resultRow("Rayleigh lateral resolution dRayleigh", dRayleigh, "nm"),
        resultRow("Axial resolution proxy dz", dAxial, "nm"),
        resultRow("Thin-lens image distance si", si, "mm"),
        resultRow("Lateral magnification M = −si/so", mag, "×"),
        resultRow("Fluorescence shot+read SNR", snr),
      ];
      break;
    }
    case "rf-smith-vswr-friis-link-budget": {
      const scale = Math.max(
        values.z0Ohm,
        values.rLoadOhm,
        Math.abs(values.xLoadOhm),
      );
      const r = values.rLoadOhm / scale;
      const x = values.xLoadOhm / scale;
      const z0 = values.z0Ohm / scale;
      const num = Math.hypot(r - z0, x);
      const den = Math.hypot(r + z0, x);
      if (!Number.isFinite(den) || den <= 0) {
        throw new Error(
          "Load impedance ratio exceeds the calculator’s numeric range.",
        );
      }
      const gammaMag = num / den;
      const transFrac = (4 * r * z0) / (den * den);
      const oneMinusGamma = transFrac / (1 + gammaMag);
      if (!Number.isFinite(oneMinusGamma) || oneMinusGamma <= 1e-12) {
        throw new Error(
          "Reflection magnitude |Γ| approaches 1 (purely reactive or extreme mismatch); VSWR diverges to infinity.",
        );
      }
      const vswr = (1 + gammaMag) / oneMinusGamma;
      const f1 = 10 ** (values.nf1Db / 10);
      const g1 = 10 ** (values.gain1Db / 10);
      const f2 = 10 ** (values.nf2Db / 10);
      const fTot = f1 + (f2 - 1) / g1;
      if (!Number.isFinite(fTot) || fTot <= 0) {
        throw new Error(
          "Cascaded Friis noise factor exceeds the calculator’s numeric range.",
        );
      }
      const nfTotDb = 10 * Math.log10(fTot);
      result = [
        resultRow("Reflection coefficient magnitude |Γ|", gammaMag),
        resultRow("Voltage standing wave ratio (VSWR)", vswr),
      ];
      if (gammaMag > 0) {
        result.push(
          resultRow("Return loss RL", -20 * Math.log10(gammaMag), "dB"),
        );
      }
      result.push(
        resultRow(
          "Mismatch transmission efficiency (1 − |Γ|²)",
          transFrac * 100,
          "%",
        ),
        resultRow("Cascaded Friis noise factor F_tot", fTot),
        resultRow("Cascaded noise figure NF_tot", nfTotDb, "dB"),
      );
      break;
    }
    case "fea-cfd-mesh-gci-cfl-peclet": {
      if (values.phiFine === 0) {
        throw new Error(
          "Fine-grid solution φ₁ must be non-zero to compute relative error e₂₁ and GCI₂₁.",
        );
      }
      if (values.refinementRatio <= 1) {
        throw new Error(
          "Grid refinement ratio r must be strictly greater than 1 for Richardson extrapolation.",
        );
      }
      const pLogR = values.orderP * Math.log(values.refinementRatio);
      const rpMinus1 = Math.expm1(pLogR);
      if (!Number.isFinite(rpMinus1) || rpMinus1 <= 0) {
        throw new Error(
          "Richardson denominator r^p − 1 underflows or exceeds the calculator’s numeric range.",
        );
      }
      const deltaPhi = values.phiFine - values.phiMedium;
      const e21 = Math.abs(deltaPhi / values.phiFine);
      const gci21Pct = ((values.safetyFactor * e21) / rpMinus1) * 100;
      const phiExt = values.phiFine + deltaPhi / rpMinus1;
      const cfl = (values.velocityMs * values.timeStepS) / values.cellDxM;
      const pecletCell =
        (values.velocityMs * values.cellDxM) / values.diffusivityM2S;
      result = [
        resultRow("Fine-to-medium relative difference e₂₁", e21 * 100, "%"),
        resultRow("Grid Convergence Index GCI₂₁", gci21Pct, "%"),
        resultRow("Richardson extrapolated estimate φ_ext", phiExt),
        resultRow("Advective CFL number uΔt/Δx", cfl),
        resultRow("Cell Péclet number Pe_c = uΔx/α", pecletCell),
      ];
      if (values.velocityMs > 0) {
        result.push(
          resultRow(
            "Explicit CFL = 1 max step Δt_max",
            values.cellDxM / values.velocityMs,
            "s",
          ),
        );
      }
      break;
    }
    case "uncertainty-propagation-sigfigs": {
      const q =
        values.valueA ** values.exponentA * values.valueB ** values.exponentB;
      const relSqA = ((values.exponentA * values.absUncA) / values.valueA) ** 2;
      const relSqB = ((values.exponentB * values.absUncB) / values.valueB) ** 2;
      const relSq = relSqA + relSqB;
      if (!Number.isFinite(q) || q <= 0 || !Number.isFinite(relSq)) {
        throw new Error(
          "The power-law product q exceeds the calculator’s numeric range; reduce the input values or exponents.",
        );
      }
      const rel = Math.sqrt(relSq);
      const absUnc = q * rel;
      result = [
        resultRow("Derived quantity q", q),
        resultRow("Relative standard uncertainty u_q/q", rel * 100, "%"),
        resultRow("Absolute standard uncertainty u_q", absUnc),
        resultRow(
          "Expanded uncertainty U = k·u_q",
          values.coverageFactor * absUnc,
        ),
        resultRow(
          "Input A variance share",
          relSq > 0 ? (relSqA / relSq) * 100 : 0,
          "%",
        ),
        resultRow(
          "Input B variance share",
          relSq > 0 ? (relSqB / relSq) * 100 : 0,
          "%",
        ),
      ];
      break;
    }
    default:
      throw new Error(
        `Unknown foundational-math-physics study tool: ${tool.id}`,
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
  return buildFoundationalMathPhysicsCurve(tool, v);
}

export const foundationalMathPhysicsSubmodule: StudyToolCategoryModule = {
  category: "foundational",
  specs,
  calculate,
  buildCurve,
};
