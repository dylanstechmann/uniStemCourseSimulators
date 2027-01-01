import {
  buildAutonomousComputingCurve,
  computeTask2ExactRta,
} from "../studyToolCurves/autonomousComputingCurves";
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
    id: "adc-quantization-nyquist",
    equationTex:
      "\\begin{gathered} \\Delta = \\frac{V_{\\mathrm{FS}}}{2^N}, \\quad v_{q,\\mathrm{rms}} = \\frac{\\Delta}{\\sqrt{12}} \\\\ \\mathrm{SQNR} = 6.0206 N + 1.7609\\;\\text{dB}, \\quad t_{\\frac{1}{2}\\mathrm{LSB}} = \\tau (N + 1)\\ln 2 \\end{gathered}",
    assumptions:
      "Ideal uniform N-bit quantizer (integer 1–24) with full-scale sinusoid and uncorrelated quantization noise; excludes thermal noise, INL/DNL, aperture jitter, and anti-aliasing filter roll-off. A Nyquist ratio below 1 indicates aliasing of frequencies above fs/2. Teaching model only — not an instrument calibration certificate.",
    fields: [
      boundedField("bits", "ADC resolution N (bits)", "12", 1, 24),
      posField("fullScaleV", "Full-scale voltage range VFS (V)", "3.3"),
      posField("sampleRateHz", "Sampling frequency fs (Hz)", "10000"),
      posField("maxSignalHz", "Highest signal frequency fmax (Hz)", "1000"),
      nonNegField("sourceTauUs", "Sample-and-hold RC constant τ (μs)", "0.5"),
    ],
  },
  {
    id: "digital-logic-timing-power",
    equationTex:
      "\\begin{gathered} T_{\\min} = t_{cq} + t_{\\text{comb},\\max} + t_{\\text{setup}} \\\\ \\text{Hold slack} = t_{cq} + t_{\\text{comb},\\min} - t_{\\text{hold}}, \\quad P_{\\text{dyn}} = \\alpha C V_{DD}^2 f \\end{gathered}",
    assumptions:
      "Single synchronous register-to-register path with zero clock skew and jitter; dynamic CMOS power omits static leakage and crowbar current. Negative setup or hold slack indicates a timing violation. Teaching estimate only — not FPGA/ASIC sign-off.",
    fields: [
      posField("clockPeriodNs", "Target clock period Tclk (ns)", "10"),
      nonNegField("tcqNs", "Clock-to-Q delay tcq (ns)", "0.8"),
      nonNegField(
        "tCombMaxNs",
        "Max combinational delay tcomb,max (ns)",
        "6.5",
      ),
      nonNegField(
        "tCombMinNs",
        "Min combinational delay tcomb,min (ns)",
        "0.4",
      ),
      nonNegField("tSetupNs", "Setup time tsetup (ns)", "0.7"),
      nonNegField("tHoldNs", "Hold time thold (ns)", "0.5"),
      nonNegField("capPf", "Switched capacitance C (pF)", "50"),
      posField("vdd", "Supply voltage VDD (V)", "1.8"),
      nonNegField("activity", "Activity factor α (0–1)", "0.2", 1),
    ],
  },
  {
    id: "cache-amat-amdahl-roofline",
    equationTex:
      "\\begin{gathered} S(p) = \\frac{1}{(1 - f) + f/p}, \\quad \\mathrm{AMAT} = t_{\\text{hit}} + m_1\\left(t_{\\mathrm{L2}} + m_2\\, t_{\\text{mem}}\\right) \\\\ I^* = \\frac{P_{\\text{peak}}}{B_{\\text{mem}}}, \\quad P(I) = \\min\\!\\left(P_{\\text{peak}},\\; I\\cdot B_{\\text{mem}}\\right) \\end{gathered}",
    assumptions:
      "Idealized computer-architecture upper-bound models: Amdahl neglects synchronization and communication overheads, two-level AMAT assumes serial miss resolution without prefetching or memory-level parallelism, and the roofline uses a single peak compute and bandwidth ceiling. Synthetic teaching model only — not hardware benchmark certification or silicon sizing.",
    fields: [
      nonNegField("parallelFrac", "Parallel fraction f (0–1)", "0.85", 1),
      boundedField("workers", "Worker count p", "8", 1),
      nonNegField("l1HitNs", "L1 hit time thit (ns)", "1"),
      nonNegField("l1MissRate", "L1 miss rate m₁ (0–1)", "0.05", 1),
      nonNegField("l2PenaltyNs", "L2 penalty tL2 (ns)", "10"),
      nonNegField("l2MissRate", "L2 miss rate m₂ (0–1)", "0.20", 1),
      nonNegField("dramPenaltyNs", "DRAM penalty tmem (ns)", "80"),
      posField("peakGflops", "Peak compute Ppeak (GFLOP/s)", "200"),
      posField("memBwGbs", "Memory bandwidth Bmem (GB/s)", "40"),
      nonNegField("intensity", "Arithmetic intensity I (FLOP/B)", "2.5"),
    ],
  },
  {
    id: "bayes-opt-gp-acquisition",
    equationTex:
      "\\begin{gathered} \\mathrm{UCB} = \\mu + \\kappa\\sigma, \\quad z = \\frac{\\mu - f_{\\mathrm{best}}}{\\sigma}, \\quad F_1 = \\frac{2 P R}{P + R} \\\\ \\mathrm{Dice} = \\frac{2 J}{1 + J}, \\quad s_{\\mathrm{ridge}} = \\frac{1}{1 + \\lambda / s^2} \\end{gathered}",
    assumptions:
      "Single-point Gaussian-process predictive marginal (mean μ, std σ > 0, exploration weight κ ≥ 0), threshold-fixed binary precision/recall (F₁ = 0 when P = R = 0), exact Jaccard-to-Dice identity Dice = 2J/(1 + J), and 1D orthogonal singular-value ridge shrinkage 1/(1 + λ/s²) for normalized penalty ratio λ/s². Limitations: assumes well-calibrated Gaussian surrogate uncertainty without kernel misspecification, batch-acquisition correlation, or class-imbalance threshold tuning. Synthetic machine-learning teaching model only — non-operational, not autonomous closed-loop actuation, hardware safety gating, or clinical decision support.",
    fields: [
      numField("gpMean", "GP posterior mean μ", "0.78"),
      posField("gpStd", "GP posterior std σ", "0.12"),
      nonNegField("kappa", "Exploration weight κ", "2.0"),
      numField("fBest", "Incumbent best fbest", "0.72"),
      nonNegField("precision", "Precision P (0–1)", "0.85", 1),
      nonNegField("recall", "Recall R (0–1)", "0.75", 1),
      nonNegField("iou", "True-positive IoU J (0–1)", "0.65", 1),
      nonNegField("lambdaRatio", "Ridge penalty ratio λ/s² (≥ 0)", "0.25"),
    ],
  },
  {
    id: "semiconductor-pn-mosfet-lithography",
    equationTex:
      "\\begin{gathered} V_{\\mathrm{ov}} = \\max(0, V_{GS} - V_{\\mathrm{th}}), \\quad I_D = \\frac{1}{2} k_n V_{\\mathrm{ov}}^2, \\quad g_m = k_n V_{\\mathrm{ov}} \\\\ R = k_1 \\frac{\\lambda}{\\mathrm{NA}}, \\quad \\mathrm{DOF} = k_2 \\frac{\\lambda}{\\mathrm{NA}^2} \\quad (k_2 = 0.5) \\end{gathered}",
    assumptions:
      "Long-channel square-law n-MOSFET in saturation (V_DS ≥ V_GS − V_th, zero drain current in cutoff for V_GS ≤ V_th) with k_n = μ_n C_ox (W/L) in mA/V², paired with scalar Rayleigh photolithography half-pitch R = k₁λ/NA (single-exposure diffraction limit k₁ ≥ 0.25) and paraxial depth of focus DOF = k₂λ/NA² using k₂ = 0.5. Limitations: omits channel-length modulation, velocity saturation, subthreshold exponential leakage, mobility degradation, short-channel DIBL, high-NA vector polarization effects, and optical proximity correction (OPC). Synthetic semiconductor-device and microfabrication teaching model only — non-operational, not foundry PDK SPICE sign-off, cleanroom exposure recipe generation, or mask-tapeout qualification.",
    fields: [
      nonNegField("vGs", "Gate-source voltage V_GS (V)", "1.8"),
      nonNegField("vTh", "Threshold voltage V_th (V)", "0.6"),
      posField("kN", "Transconductance parameter k_n (mA/V²)", "2.0"),
      posField("wavelengthNm", "Exposure wavelength λ (nm)", "193"),
      posField("na", "Projection numerical aperture NA", "0.85", 1.5),
      posField("k1", "Process factor k₁", "0.40", 2),
    ],
  },
  {
    id: "vision-stereo-depth-ransac",
    equationTex:
      "\\begin{gathered} B = \\frac{B_{\\mathrm{mm}}}{1000}, \\quad d = \\frac{f B}{z}, \\quad \\delta z = \\frac{1000\\,z^2\\,\\delta d}{f B}, \\quad \\Delta x = \\frac{1000\\,z}{f} \\\\ k = \\left\\lceil \\frac{\\ln(1 - p)}{\\ln(1 - w^s)} \\right\\rceil \\quad (k = 1 \\text{ if } w = 1) \\end{gathered}",
    assumptions:
      "Ideal fronto-parallel rectified pinhole stereo pair with identical focal lengths f (px), baseline B = B_mm/1000 (m), first-order disparity error propagation δz ≈ 1000·z²δd/(fB) (mm), lateral pixel footprint Δx = 1000·z/f (mm/px), and independent random minimal-subset draws of integer size s with uniform inlier probability w for RANSAC (returning k = 1 when w = 1). Limitations: omits lens distortion, stereo rectification residual, finite-window block-matching bias, specular or textureless occlusion failures, finite-set sampling without replacement, and degenerate minimal configurations. Synthetic computer-vision and robotics perception teaching model only — non-operational, not autonomous-vehicle safety certification, collision-avoidance sign-off, or industrial metrology calibration.",
    fields: [
      posField("focalPx", "Rectified focal length f (px)", "800"),
      posField("baselineMm", "Stereo baseline B_mm (mm)", "120"),
      posField("depthM", "Target standoff depth z (m)", "2.0"),
      posField("dispErrPx", "Disparity uncertainty δd (px)", "0.5"),
      posField("inlierFrac", "RANSAC inlier fraction w (0 < w ≤ 1)", "0.6", 1),
      boundedField(
        "sampleSize",
        "Minimal model sample size s (integer 1–20)",
        "4",
        1,
        20,
      ),
      posField("confProb", "Target RANSAC confidence p (0 < p < 1)", "0.99", 1),
    ],
  },
  {
    id: "algo-complexity-amdahl-roofline-queue",
    equationTex:
      "\\begin{gathered} S(p) = \\frac{1}{(1 - f) + f/p}, \\quad P(I) = \\min\\!\\left(P_{\\mathrm{peak}},\\; I \\cdot B_{\\mathrm{mem}}\\right), \\quad I^* = \\frac{P_{\\mathrm{peak}}}{B_{\\mathrm{mem}}} \\\\ \\rho = \\frac{\\lambda}{\\mu} < 1, \\quad W = \\frac{1}{\\mu - \\lambda}, \\quad W_q = \\frac{\\rho}{\\mu - \\lambda}, \\quad L = \\frac{\\rho}{1 - \\rho} \\end{gathered}",
    assumptions:
      "Fixed-problem-size Amdahl parallel speedup without synchronization overhead, single-ceiling roofline bound min(P_peak, I·B_mem), and stationary Poisson-arrival exponential-service M/M/1 FIFO job queue requiring stability ρ = λ/μ < 1. Limitations: omits multi-server M/M/c pooling, heavy-tailed service distributions, priority preemption, cache-hierarchy latency, and load-dependent contention. Synthetic scientific-computing and autonomous-lab teaching model only — non-operational, not production HPC capacity sizing, SLA certification, or automated lab scheduling sign-off.",
    fields: [
      nonNegField("parallelFrac", "Parallelizable fraction f (0–1)", "0.80", 1),
      boundedField("workers", "Parallel workers p (integer ≥ 1)", "8", 1),
      posField("peakGflops", "Peak compute ceiling P_peak (GFLOP/s)", "400"),
      posField("memBwGbs", "Memory bandwidth B_mem (GB/s)", "80"),
      nonNegField("arithIntensity", "Arithmetic intensity I (FLOP/B)", "3.0"),
      nonNegField("arrivalRate", "Job arrival rate λ (jobs/h)", "6.0"),
      posField("serviceRate", "Mean service rate μ (jobs/h)", "10.0"),
    ],
  },
  {
    id: "rtos-rms-edf-schedulability-jitter",
    equationTex:
      "\\begin{gathered} U = \\sum_{i=1}^{3} \\frac{C_i}{T_i}, \\quad U_{\\mathrm{LL}}(n) = n\\!\\left(2^{1/n} - 1\\right), \\quad M_{\\mathrm{EDF}} = 1 - U \\\\ R_1 = C_1 + B_1, \\quad R_2 = C_2 + \\left\\lceil \\frac{R_2}{T_1} \\right\\rceil C_1, \\quad t_{\\mathrm{overrun}} = \\frac{N_{\\mathrm{buf}}}{\\lambda_{\\mathrm{burst}} - \\mu_{\\mathrm{drain}}} \\end{gathered}",
    assumptions:
      "Uniprocessor preemptive fixed-priority Rate-Monotonic Scheduling (RMS) and Earliest-Deadline-First (EDF) with implicit deadlines (D_i = T_i) ordered T₁ ≤ T₂ ≤ T₃, requiring C₁ < T₁ for finite Task-2 exact Response-Time Analysis (RTA). Task count n sets the Liu–Layland utilization bound n(2^(1/n) − 1) (n = 3 matches the three explicit periodic tasks; larger n illustrates the asymptotic ln 2 ≈ 69.3% ceiling). Ring-buffer time-to-overrun headroom is reported when producer burst rate λ_burst exceeds consumer drain rate μ_drain and omitted otherwise because the buffer does not overrun. Limitations: omits context-switch and ISR overhead, cache-related preemption delay (CRPD), multi-core partitioning, release jitter beyond B₁, priority-ceiling protocol chains on lower tasks, and stochastic burst arrivals. Synthetic real-time operating systems teaching model only — non-operational, not avionics, medical-device, or industrial safety-critical RTOS certification.",
    fields: [
      boundedField("taskCount", "RMS task count n (integer 1–64)", "3", 1, 64),
      posField("c1Ms", "Control-loop execution C₁ (ms)", "2.0"),
      posField("t1Ms", "Control-loop period T₁ (ms)", "10.0"),
      posField("c2Ms", "Telemetry execution C₂ (ms)", "6.0"),
      posField("t2Ms", "Telemetry period T₂ (ms)", "25.0"),
      nonNegField("c3Ms", "Background execution C₃ (ms)", "15.0"),
      posField("t3Ms", "Background period T₃ (ms)", "100.0"),
      nonNegField(
        "blockingB1Ms",
        "Max priority-inversion blocking B₁ (ms)",
        "1.0",
      ),
      posField("ringDepth", "Ring-buffer depth N_buf (frames)", "64"),
      nonNegField(
        "burstRateFps",
        "Producer burst rate λ_burst (frames/s)",
        "120",
      ),
      posField("drainRateFps", "Consumer drain rate μ_drain (frames/s)", "80"),
    ],
  },
];

const specs: StudyTool[] = hydrateCategoryTools(
  "autonomous-labs",
  categorySpecs,
);

function calculate(
  tool: StudyTool,
  input: Record<string, string>,
): StudyToolResult {
  const values = parseStudyToolInput(tool, input);
  let result: StudyToolResult;
  switch (tool.id) {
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
        resultRow("Quantization step Δ (1 LSB)", lsbMv, "mV"),
        resultRow("RMS quantization noise vq,rms", vqRmsMv, "mV"),
        resultRow("Ideal sinusoidal SQNR", sqnrDb, "dB"),
        resultRow("Nyquist ratio fs/(2 fmax)", nyquistRatio),
        resultRow("Half-LSB RC settling time", settlingUs, "μs"),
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
        resultRow("Minimum clock period Tmin", tMin, "ns"),
        resultRow("Setup timing slack", setupSlack, "ns"),
        resultRow("Hold timing slack", holdSlack, "ns"),
      ];
      if (tMin > 0) {
        result.push(
          resultRow("Maximum clock frequency fmax", 1000 / tMin, "MHz"),
        );
      }
      result.push(resultRow("Dynamic CMOS power Pdyn", pDynMw, "mW"));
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
        resultRow("Amdahl speedup S(p)", speedup, "×"),
        resultRow("Average memory access time (AMAT)", amat, "ns"),
        resultRow("Ridge-point intensity I*", ridgeIntensity, "FLOP/B"),
        resultRow("Attainable throughput P(I)", attainableGflops, "GFLOP/s"),
        resultRow("Fraction of peak compute", peakPct, "%"),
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
        resultRow("Upper Confidence Bound UCB = μ + κσ", ucb),
        resultRow("Standardized improvement z = (μ − fbest)/σ", zScore),
        resultRow("Harmonic F₁ score", f1),
        resultRow("Dice coefficient from IoU 2J/(1 + J)", dice),
        resultRow("1D ridge shrinkage factor 1/(1 + λ/s²)", ridgeShrink),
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
        resultRow("Gate overdrive voltage V_ov", vOv, "V"),
        resultRow("Saturation drain current I_D", iD, "mA"),
        resultRow("Transconductance g_m", gM, "mS"),
        resultRow("Rayleigh minimum half-pitch R", halfPitchNm, "nm"),
        resultRow("Depth of focus DOF (k₂ = 0.5)", dofNm, "nm"),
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
        resultRow("Stereo pixel disparity d", disparityPx, "px"),
        resultRow("Depth uncertainty δz", depthErrMm, "mm"),
        resultRow("Lateral pixel footprint Δx", lateralMmPx, "mm/px"),
        resultRow("RANSAC minimum trials k", ransacTrials, "trials"),
      ];
      break;
    }
    case "algo-complexity-amdahl-roofline-queue": {
      if (!Number.isInteger(values.workers)) {
        throw new Error("Parallel workers p must be an integer at least 1.");
      }
      if (values.arrivalRate >= values.serviceRate) {
        throw new Error(
          "M/M/1 queue is unstable when arrival rate λ ≥ service rate μ (utilization ρ ≥ 1).",
        );
      }
      const slack = values.serviceRate - values.arrivalRate;
      const rho = values.arrivalRate / values.serviceRate;
      if (
        !Number.isFinite(slack) ||
        slack <= 0 ||
        !Number.isFinite(rho) ||
        rho >= 1
      ) {
        throw new Error(
          "M/M/1 queue utilization approaches 1; mean response time diverges.",
        );
      }
      const speedup =
        1 / (1 - values.parallelFrac + values.parallelFrac / values.workers);
      const efficiencyPct = (speedup / values.workers) * 100;
      const ridgeI = values.peakGflops / values.memBwGbs;
      const bwCeiling = values.arithIntensity * values.memBwGbs;
      const attainable = Math.min(values.peakGflops, bwCeiling);
      const meanResponseH = 1 / slack;
      const meanWaitH = rho / slack;
      const meanJobsL = values.arrivalRate / slack;
      result = [
        resultRow("Amdahl parallel speedup S(p)", speedup, "×"),
        resultRow("Parallel efficiency S(p)/p", efficiencyPct, "%"),
        resultRow("Roofline ridge intensity I*", ridgeI, "FLOP/B"),
        resultRow("Attainable throughput P(I)", attainable, "GFLOP/s"),
        resultRow("M/M/1 server utilization ρ = λ/μ", rho),
        resultRow("Mean response time W = 1/(μ − λ)", meanResponseH, "h"),
        resultRow("Mean queueing wait W_q = ρ/(μ − λ)", meanWaitH, "h"),
        resultRow("Mean jobs in system L = ρ/(1 − ρ)", meanJobsL, "jobs"),
      ];
      break;
    }
    case "rtos-rms-edf-schedulability-jitter": {
      if (!Number.isInteger(values.taskCount)) {
        throw new Error(
          "RMS task count n must be an integer between 1 and 64.",
        );
      }
      if (values.t1Ms > values.t2Ms || values.t2Ms > values.t3Ms) {
        throw new Error(
          "Periods must follow Rate-Monotonic priority order: T₁ ≤ T₂ ≤ T₃.",
        );
      }
      if (values.c1Ms >= values.t1Ms) {
        throw new Error(
          "Control-loop execution C₁ must be strictly less than period T₁ for finite Task-2 exact RTA.",
        );
      }
      const totalU =
        values.c1Ms / values.t1Ms +
        values.c2Ms / values.t2Ms +
        values.c3Ms / values.t3Ms;
      const totalUPct = totalU * 100;
      const rmsBoundPct =
        values.taskCount * Math.expm1(Math.LN2 / values.taskCount) * 100;
      const edfMarginPct = (1 - totalU) * 100;
      const r1Ms = values.c1Ms + values.blockingB1Ms;
      const r2Ms = computeTask2ExactRta(values.c1Ms, values.t1Ms, values.c2Ms);
      if (!Number.isFinite(r2Ms)) {
        throw new Error(
          "Task-2 exact RTA response time exceeds the calculator’s numeric range. Reduce C₁/T₁ utilization.",
        );
      }
      const netFillRate = values.burstRateFps - values.drainRateFps;
      result = [
        resultRow("Total CPU utilization U", totalUPct, "%"),
        resultRow("Liu–Layland RMS bound n(2^(1/n) − 1)", rmsBoundPct, "%"),
        resultRow("EDF schedulability margin (1 − U)", edfMarginPct, "%"),
        resultRow("Task-1 worst-case response time R₁ = C₁ + B₁", r1Ms, "ms"),
        resultRow("Task-2 exact RTA response time R₂", r2Ms, "ms"),
        resultRow("Ring-buffer net fill rate", netFillRate, "frames/s"),
      ];
      if (netFillRate > 0) {
        const headroomS = values.ringDepth / netFillRate;
        result.push(
          resultRow("Ring-buffer time-to-overrun headroom", headroomS, "s"),
        );
      }
      break;
    }
    default:
      throw new Error(`Unknown autonomous-computing study tool: ${tool.id}`);
  }
  return assertFiniteStudyToolResult(result);
}

function buildCurve(
  tool: StudyTool,
  input: Record<string, string>,
): StudyToolCurve | null {
  const v = parseValues(tool, input);
  if (!v) return null;
  return buildAutonomousComputingCurve(tool, v);
}

export const autonomousComputingSubmodule: StudyToolCategoryModule = {
  category: "autonomous-labs",
  specs,
  calculate,
  buildCurve,
};
