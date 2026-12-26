import { buildAutonomousCurve } from "../studyToolCurves/autonomousCurves";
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
    id: "workspace-overlap",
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
  },
  {
    id: "second-order-control-response",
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
  },
  {
    id: "adc-quantization-nyquist",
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
  },
  {
    id: "rlc-impedance-resonance",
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
  },
  {
    id: "opamp-gain-gbw-margin",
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
  },
  {
    id: "digital-logic-timing-power",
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
  },
  {
    id: "planar-2link-kinematics-jacobian",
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
  },
  {
    id: "cache-amat-amdahl-roofline",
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
  },
  {
    id: "bayes-opt-gp-acquisition",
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
  },
  {
    id: "manufacturing-taylor-mrr-abbe",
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
  },
  {
    id: "semiconductor-pn-mosfet-lithography",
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
  },
  {
    id: "vision-stereo-depth-ransac",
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
  },
  {
    id: "power-buck-mosfet-bldc-drive",
    equationTex:
      "\\begin{gathered} D = \\frac{V_{\\mathrm{out}}}{V_{\\mathrm{in}}}, \\quad \\Delta I_L = \\frac{V_{\\mathrm{out}}(1 - D)}{L f_{\\mathrm{sw}}}, \\quad I_{\\mathrm{margin}} = I_{\\mathrm{out}} - \\frac{\\Delta I_L}{2} \\\\ P_{\\mathrm{cond}} = D I_{\\mathrm{out}}^2 R_{\\mathrm{DS(on)}}, \\quad P_{\\mathrm{sw}} = \\frac{1}{2} V_{\\mathrm{in}} I_{\\mathrm{out}} t_{\\mathrm{sw}} f_{\\mathrm{sw}}, \\quad T_J = T_{\\mathrm{amb}} + (P_{\\mathrm{cond}} + P_{\\mathrm{sw}}) R_{\\theta\\mathrm{JA}} \\end{gathered}",
    assumptions:
      "Ideal step-down buck converter (0 ≤ V_out ≤ V_in) with continuous-conduction duty cycle D = V_out/V_in, triangular inductor current ripple ΔI_L = V_out(1 − D)/(L f_sw), CCM/DCM boundary valley margin I_out − ΔI_L/2 (> 0 indicates CCM), small-ripple high-side MOSFET conduction loss P_cond = D I_out² R_DS(on), piecewise-linear overlap switching loss P_sw = (1/2) V_in I_out t_sw f_sw (requiring t_sw f_sw ≤ 1), and lumped steady-state thermal resistance T_J = T_amb + P_tot R_θJA with T_J,max > T_amb. Limitations: omits low-side MOSFET or freewheeling diode conduction and reverse-recovery losses, gate-drive charge loss, inductor core and winding DCR loss, temperature-dependent R_DS(on) thermal feedback, transient thermal impedance, and BLDC/FOC three-phase commutation harmonics. Synthetic power-electronics teaching model only — non-operational, not motor-drive safety certification, UL/IEC thermal qualification, or high-voltage hardware commissioning.",
    fields: [
      {
        id: "vinV",
        label: "Input bus voltage V_in (V)",
        initial: "24",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "voutV",
        label: "Output voltage V_out (V)",
        initial: "12",
        minimum: 0,
      },
      {
        id: "ioutA",
        label: "Load current I_out (A)",
        initial: "5",
        minimum: 0,
      },
      {
        id: "inductanceUh",
        label: "Inductance L (μH)",
        initial: "47",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "freqKhz",
        label: "Switching frequency f_sw (kHz)",
        initial: "100",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "rdsOnMohm",
        label: "MOSFET on-resistance R_DS(on) (mΩ)",
        initial: "25",
        minimum: 0,
      },
      {
        id: "tSwitchNs",
        label: "Combined switching transition time t_sw (ns)",
        initial: "40",
        minimum: 0,
      },
      {
        id: "rThetaJaCW",
        label: "Junction-to-ambient thermal resistance R_θJA (°C/W)",
        initial: "40",
        minimum: 0,
      },
      {
        id: "ambientC",
        label: "Ambient temperature T_amb (°C)",
        initial: "25",
        minimum: -50,
        maximum: 200,
      },
      {
        id: "tJMaxC",
        label: "Maximum junction temperature T_J,max (°C)",
        initial: "125",
        minimum: 0,
        maximum: 300,
      },
    ],
  },
  {
    id: "control-lqr-kalman-mpc-horizon",
    equationTex:
      "\\begin{gathered} S = Q + a^2 S - \\frac{a^2 b^2 S^2}{R + b^2 S}, \\quad K = \\frac{a b S}{R + b^2 S}, \\quad a_{\\mathrm{cl}} = a - b K \\\\ L = \\frac{c P^-}{c^2 P^- + V}, \\quad P^+ = (1 - L c) P^-, \\quad x_k = x_0 a_{\\mathrm{cl}}^k \\end{gathered}",
    assumptions:
      "Exact closed-form scalar discrete-time algebraic Riccati equation (DARE) for controllable (b ≠ 0) LQR state feedback and observable (c ≠ 0) steady-state Kalman filtering with independent white Gaussian process noise W ≥ 0 and measurement noise V > 0. Closed-loop horizon trajectory compares active Q/R tuning against 10× and 0.1× Q/R reference weights without actuator saturation. Limitations: excludes multi-input MIMO coupling, input/state constraints in constrained MPC, model mismatch, and time-delay phase loss. Synthetic optimal-control teaching model only — non-operational, not real-time safety-critical flight, medical, or robotic actuation certification.",
    fields: [
      {
        id: "plantA",
        label: "Discrete plant pole a",
        initial: "1.05",
        minimum: -10,
        maximum: 10,
      },
      {
        id: "inputB",
        label: "Input gain b (b ≠ 0)",
        initial: "0.5",
      },
      {
        id: "qWeight",
        label: "State cost weight Q",
        initial: "4",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "rWeight",
        label: "Control effort weight R",
        initial: "1",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "measC",
        label: "Measurement gain c (c ≠ 0)",
        initial: "1",
      },
      {
        id: "procVarW",
        label: "Process noise variance W",
        initial: "0.2",
        minimum: 0,
      },
      {
        id: "measVarV",
        label: "Measurement noise variance V",
        initial: "0.5",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "x0",
        label: "Initial state error x₀",
        initial: "2.0",
      },
      {
        id: "horizonN",
        label: "Preview horizon steps N (integer 4–60)",
        initial: "12",
        minimum: 4,
        maximum: 60,
      },
    ],
  },
];

export const specs: StudyTool[] = hydrateCategoryTools(
  "autonomous-labs",
  categorySpecs,
);

export function calculate(
  tool: StudyTool,
  input: Record<string, string>,
): StudyToolResult {
  const values = parseStudyToolInput(tool, input);
  let result: StudyToolResult;
  switch (tool.id) {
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
    case "power-buck-mosfet-bldc-drive": {
      if (values.voutV > values.vinV) {
        throw new Error(
          "Buck output voltage V_out cannot exceed input bus voltage V_in.",
        );
      }
      if (values.tJMaxC <= values.ambientC) {
        throw new Error(
          "Maximum junction temperature T_J,max must exceed ambient temperature T_amb.",
        );
      }
      const lF = values.inductanceUh * values.freqKhz * 1e-3;
      if (!Number.isFinite(lF) || lF <= 0) {
        throw new Error(
          "Inductance–frequency product L·f_sw exceeds the calculator’s numeric range.",
        );
      }
      const swDuty = values.tSwitchNs * values.freqKhz * 1e-6;
      if (!Number.isFinite(swDuty) || swDuty > 1) {
        throw new Error(
          "Combined switching transition time t_sw cannot exceed one switching period 1/f_sw.",
        );
      }
      const duty = values.voutV / values.vinV;
      const deltaIL = (values.voutV * (1 - duty)) / lF;
      const ccmMarginA = values.ioutA - 0.5 * deltaIL;
      const rdsOnOhm = values.rdsOnMohm * 1e-3;
      const pCond = duty * values.ioutA * values.ioutA * rdsOnOhm;
      const pSw = 0.5 * values.vinV * values.ioutA * swDuty;
      const pTot = pCond + pSw;
      const tJunction = values.ambientC + pTot * values.rThetaJaCW;
      const thermalMargin = values.tJMaxC - tJunction;
      result = [
        { label: "Ideal buck duty cycle D", value: duty, unit: "" },
        {
          label: "Inductor peak-to-peak ripple ΔI_L",
          value: deltaIL,
          unit: "A",
        },
        {
          label: "CCM/DCM valley current margin I_out − ΔI_L/2",
          value: ccmMarginA,
          unit: "A",
        },
        { label: "MOSFET conduction loss P_cond", value: pCond, unit: "W" },
        { label: "MOSFET switching loss P_sw", value: pSw, unit: "W" },
        { label: "Total high-side MOSFET loss P_tot", value: pTot, unit: "W" },
        { label: "Junction temperature T_J", value: tJunction, unit: "°C" },
        {
          label: "Thermal margin to T_J,max",
          value: thermalMargin,
          unit: "°C",
        },
      ];
      break;
    }
    case "control-lqr-kalman-mpc-horizon": {
      if (values.inputB === 0) {
        throw new Error(
          "Input gain b must be non-zero so the scalar plant is controllable.",
        );
      }
      if (values.measC === 0) {
        throw new Error(
          "Measurement gain c must be non-zero so the scalar plant is observable.",
        );
      }
      if (!Number.isInteger(values.horizonN)) {
        throw new Error(
          "Preview horizon steps N must be an integer between 4 and 60.",
        );
      }
      const solveDare = (a: number, g: number, q: number, r: number) => {
        const g2 = g * g;
        const beta = r * (1 - a * a) - q * g2;
        if (!Number.isFinite(g2) || g2 <= 0 || !Number.isFinite(beta)) {
          return Number.NaN;
        }
        if (q === 0) {
          return beta < 0 ? -beta / g2 : 0;
        }
        const disc = beta * beta + 4 * g2 * q * r;
        if (!Number.isFinite(disc) || disc < 0) return Number.NaN;
        const root = Math.sqrt(disc);
        return beta <= 0
          ? (-beta + root) / (2 * g2)
          : (2 * q * r) / (beta + root);
      };
      const sDare = solveDare(
        values.plantA,
        values.inputB,
        values.qWeight,
        values.rWeight,
      );
      const denomLqr = values.rWeight + values.inputB * values.inputB * sDare;
      if (
        !Number.isFinite(sDare) ||
        !Number.isFinite(denomLqr) ||
        denomLqr <= 0
      ) {
        throw new Error(
          "Scalar DARE LQR solution exceeds the calculator’s numeric range. Adjust a, b, Q, or R.",
        );
      }
      const kLqr = (values.plantA * values.inputB * sDare) / denomLqr;
      const aCl = (values.plantA * values.rWeight) / denomLqr;
      const jStar = sDare * values.x0 * values.x0;
      const xN = values.x0 * aCl ** values.horizonN;

      const pPrior = solveDare(
        values.plantA,
        values.measC,
        values.procVarW,
        values.measVarV,
      );
      const denomKal = values.measVarV + values.measC * values.measC * pPrior;
      if (
        !Number.isFinite(pPrior) ||
        !Number.isFinite(denomKal) ||
        denomKal <= 0
      ) {
        throw new Error(
          "Steady-state Kalman DARE solution exceeds the calculator’s numeric range. Adjust a, c, W, or V.",
        );
      }
      const lKal = (values.measC * pPrior) / denomKal;
      const pPost = (values.measVarV * pPrior) / denomKal;

      result = [
        { label: "DARE Riccati solution S", value: sDare, unit: "" },
        { label: "Steady-state LQR gain K", value: kLqr, unit: "" },
        { label: "Closed-loop LQR pole a − bK", value: aCl, unit: "" },
        {
          label: "Infinite-horizon LQR cost J* = S x₀²",
          value: jStar,
          unit: "",
        },
        { label: "Steady-state Kalman gain L", value: lKal, unit: "" },
        { label: "Posterior error variance P⁺", value: pPost, unit: "" },
        { label: "State error at horizon x_N", value: xN, unit: "" },
      ];
      break;
    }
    default:
      throw new Error(`Unknown autonomous-labs study tool: ${tool.id}`);
  }
  return assertFiniteStudyToolResult(result);
}

export function buildCurve(
  tool: StudyTool,
  input: Record<string, string>,
): StudyToolCurve | null {
  const v = parseValues(tool, input);
  if (!v) return null;
  return buildAutonomousCurve(tool, v, input);
}

export const autonomousCategoryModule: StudyToolCategoryModule = {
  category: "autonomous-labs",
  specs,
  calculate,
  buildCurve,
};
