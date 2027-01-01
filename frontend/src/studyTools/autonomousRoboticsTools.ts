import {
  buildAutonomousRoboticsCurve,
  solveScalarDare,
} from "../studyToolCurves/autonomousRoboticsCurves";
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
    id: "workspace-overlap",
    equationTex:
      "\\text{Overlap} = \\max\\!\\big(0,\\; \\min(e_A, e_B) - \\max(s_A, s_B)\\big)",
    assumptions:
      "Both tasks use one exclusive zone in an invented 480-minute shift. Intervals include their start and exclude their end, so adjacent bookings can touch. Checklist completion and physical clearance require their own evidence.",
    fields: [
      nonNegField("startA", "Task A start (min)", "60", 480),
      posField("durationA", "Task A duration (min)", "60", 480),
      nonNegField("startB", "Task B start (min)", "105", 480),
      posField("durationB", "Task B duration (min)", "30", 480),
    ],
  },
  {
    id: "second-order-control-response",
    equationTex:
      "\\begin{gathered} G(s) = \\frac{\\omega_n^2}{s^2 + 2\\zeta\\omega_n s + \\omega_n^2}, \\quad \\omega_d = \\omega_n\\sqrt{1 - \\zeta^2} \\\\ \\%\\mathrm{OS} = 100\\exp\\!\\left(-\\frac{\\pi\\zeta}{\\sqrt{1 - \\zeta^2}}\\right), \\quad t_s \\approx \\frac{4}{\\zeta\\omega_n} \\end{gathered}",
    assumptions:
      "Unit-DC-gain LTI second-order plant with no finite zeros, transport delay, actuator saturation, or sampling aliasing. For ζ ≥ 1, overshoot is 0% and settling uses the slower real pole σdom = ωn(ζ − √(ζ² − 1)). Resonant peak Mr is shown only for ζ < 1/√2. Teaching model only — not closed-loop hardware commissioning.",
    fields: [
      posField("omegaN", "Natural frequency ωn (rad/s)", "10"),
      posField("zeta", "Damping ratio ζ", "0.5", 10),
    ],
  },
  {
    id: "rlc-impedance-resonance",
    equationTex:
      "\\begin{gathered} f_0 = \\frac{1}{2\\pi\\sqrt{LC}}, \\quad |Z| = \\sqrt{R^2 + \\left(\\omega L - \\frac{1}{\\omega C}\\right)^2} \\\\ Q = \\frac{1}{R}\\sqrt{\\frac{L}{C}}, \\quad \\mathrm{BW} = \\frac{f_0}{Q} \\end{gathered}",
    assumptions:
      "Ideal lumped linear time-invariant series R–L–C branch driven by a steady-state sinusoid; neglects inductor winding capacitance, core saturation, and capacitor ESR. Teaching calculation only.",
    fields: [
      posField("resistance", "Series resistance R (Ω)", "100"),
      posField("inductance", "Inductance L (mH)", "10"),
      posField("capacitance", "Capacitance C (μF)", "1"),
      posField("frequency", "Drive frequency f (Hz)", "1591.55"),
    ],
  },
  {
    id: "opamp-gain-gbw-margin",
    equationTex:
      "\\begin{gathered} \\frac{1}{\\beta} = 1 + \\frac{R_f}{R_{\\text{in}}}, \\quad f_{-3\\text{dB}} = \\frac{\\mathrm{GBW}}{1 + R_f / R_{\\text{in}}} \\\\ f_{\\mathrm{FP}} = \\frac{\\mathrm{SR}}{2\\pi V_{\\text{pk}}} \\end{gathered}",
    assumptions:
      "Single-pole dominant-compensated ideal op-amp model omitting input bias current, DC offset voltage, rail headroom clipping, and capacitive-load phase-margin erosion. Both topologies share noise gain 1 + Rf/Rin for closed-loop bandwidth.",
    fields: [
      posField("rin", "Input resistor Rin (kΩ)", "10"),
      nonNegField("rf", "Feedback resistor Rf (kΩ)", "90"),
      posField("gbwMhz", "Gain-bandwidth product GBW (MHz)", "10"),
      posField("slewRate", "Slew rate SR (V/μs)", "5"),
      posField("vPeak", "Target output sine amplitude Vpk (V)", "2"),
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
    id: "planar-2link-kinematics-jacobian",
    equationTex:
      "\\begin{gathered} x = L_1\\cos\\theta_1 + L_2\\cos(\\theta_1 + \\theta_2), \\quad y = L_1\\sin\\theta_1 + L_2\\sin(\\theta_1 + \\theta_2) \\\\ \\det(J) = L_1 L_2 \\sin\\theta_2, \\quad \\boldsymbol{\\tau} = J^{\\top}\\mathbf{F} \\end{gathered}",
    assumptions:
      "Ideal rigid planar 2R serial manipulator with revolute joints in the horizontal plane (omits link gravity, inertia, Coriolis terms, joint friction, and actuator torque ceilings). Kinematic singularities occur at θ₂ = 0° (extended) and θ₂ = ±180° (folded), where det(J) = 0. Synthetic teaching model only — not robot controller sign-off or physical safety certification.",
    fields: [
      posField("l1", "Link 1 length L₁ (m)", "0.40"),
      posField("l2", "Link 2 length L₂ (m)", "0.30"),
      boundedField("theta1Deg", "Shoulder angle θ₁ (°)", "30", -360, 360),
      boundedField("theta2Deg", "Elbow angle θ₂ (°)", "60", -180, 180),
      numField("fx", "Tip force Fx (N)", "0"),
      numField("fy", "Tip force Fy (N)", "-10"),
    ],
  },
  {
    id: "manufacturing-taylor-mrr-abbe",
    equationTex:
      "\\begin{gathered} T_{\\mathrm{life}} = \\left(\\frac{C}{V}\\right)^{1/n}, \\quad \\mathrm{MRR} = \\frac{d\\,w\\,v_f}{1000}, \\quad R_a = \\frac{1000\\,f_{\\mathrm{rev}}^2}{32\\,r_{\\mathrm{nose}}} \\\\ e_{\\mathrm{Abbe}} = 10^{-3} L_{\\mathrm{abbe}}\\,\\theta, \\quad e_{\\mathrm{th}} = 10^{-3} L_{\\mathrm{abbe}}\\,\\alpha\\,\\Delta T, \\quad e_{\\mathrm{tot}} = e_{\\mathrm{Abbe}} + e_{\\mathrm{th}} \\end{gathered}",
    assumptions:
      "Basic single-exponent Taylor wear relation V·Tⁿ = C (cutting speed V and constant C in m/min at 1 min), steady rectangular milling MRR = d·w·v_f/1000, ideal kinematic turning roughness R_a ≈ f_rev²/(32 r_nose) (for f_rev < 2 r_nose), small-angle Abbe error e_Abbe = L_abbe·θ, and uniform linear thermal expansion e_th = L_abbe·α·ΔT summed into a conservative worst-case linear error bound e_tot = e_Abbe + e_th without assuming statistical independence. Limitations: omits extended Taylor feed/depth exponents, spindle power and chatter stability lobes, tool runout, built-up edge, transient thermal gradients, and machine-tool geometric calibration maps. Synthetic precision-manufacturing teaching model only — non-operational, not CNC G-code certification, machining safety sign-off, or metrology inspection calibration.",
    fields: [
      posField("V", "Cutting speed V (m/min)", "150"),
      posField("cTaylor", "Taylor speed constant C (m/min)", "300"),
      posField("nTaylor", "Taylor exponent n (0 < n ≤ 1)", "0.25", 1),
      posField("d", "Axial depth of cut d (mm)", "2.0"),
      posField("w", "Radial width of cut w (mm)", "10.0"),
      posField("vF", "Table feed rate v_f (mm/min)", "400"),
      posField("fRev", "Feed per revolution f_rev (mm/rev)", "0.12"),
      posField("rNose", "Tool nose radius r_nose (mm)", "0.8"),
      nonNegField("lAbbe", "Abbe offset arm L_abbe (mm)", "120"),
      nonNegField("thetaUrad", "Angular pitch error θ (μrad)", "25"),
      nonNegField("alphaPpm", "Thermal expansion CTE α (ppm/K)", "11.7"),
      nonNegField("dT", "Temperature shift ΔT (K)", "2.0"),
    ],
  },
  {
    id: "power-buck-mosfet-bldc-drive",
    equationTex:
      "\\begin{gathered} D = \\frac{V_{\\mathrm{out}}}{V_{\\mathrm{in}}}, \\quad \\Delta I_L = \\frac{V_{\\mathrm{out}}(1 - D)}{L f_{\\mathrm{sw}}}, \\quad I_{\\mathrm{margin}} = I_{\\mathrm{out}} - \\frac{\\Delta I_L}{2} \\\\ P_{\\mathrm{cond}} = D I_{\\mathrm{out}}^2 R_{\\mathrm{DS(on)}}, \\quad P_{\\mathrm{sw}} = \\frac{1}{2} V_{\\mathrm{in}} I_{\\mathrm{out}} t_{\\mathrm{sw}} f_{\\mathrm{sw}}, \\quad T_J = T_{\\mathrm{amb}} + (P_{\\mathrm{cond}} + P_{\\mathrm{sw}}) R_{\\theta\\mathrm{JA}} \\end{gathered}",
    assumptions:
      "Ideal step-down buck converter (0 ≤ V_out ≤ V_in) with continuous-conduction duty cycle D = V_out/V_in, triangular inductor current ripple ΔI_L = V_out(1 − D)/(L f_sw), CCM/DCM boundary valley margin I_out − ΔI_L/2 (> 0 indicates CCM), small-ripple high-side MOSFET conduction loss P_cond = D I_out² R_DS(on), piecewise-linear overlap switching loss P_sw = (1/2) V_in I_out t_sw f_sw (requiring t_sw f_sw ≤ 1), and lumped steady-state thermal resistance T_J = T_amb + P_tot R_θJA with T_J,max > T_amb. Limitations: omits low-side MOSFET or freewheeling diode conduction and reverse-recovery losses, gate-drive charge loss, inductor core and winding DCR loss, temperature-dependent R_DS(on) thermal feedback, transient thermal impedance, and BLDC/FOC three-phase commutation harmonics. Synthetic power-electronics teaching model only — non-operational, not motor-drive safety certification, UL/IEC thermal qualification, or high-voltage hardware commissioning.",
    fields: [
      posField("vinV", "Input bus voltage V_in (V)", "24"),
      nonNegField("voutV", "Output voltage V_out (V)", "12"),
      nonNegField("ioutA", "Load current I_out (A)", "5"),
      posField("inductanceUh", "Inductance L (μH)", "47"),
      posField("freqKhz", "Switching frequency f_sw (kHz)", "100"),
      nonNegField("rdsOnMohm", "MOSFET on-resistance R_DS(on) (mΩ)", "25"),
      nonNegField(
        "tSwitchNs",
        "Combined switching transition time t_sw (ns)",
        "40",
      ),
      nonNegField(
        "rThetaJaCW",
        "Junction-to-ambient thermal resistance R_θJA (°C/W)",
        "40",
      ),
      boundedField(
        "ambientC",
        "Ambient temperature T_amb (°C)",
        "25",
        -50,
        200,
      ),
      nonNegField(
        "tJMaxC",
        "Maximum junction temperature T_J,max (°C)",
        "125",
        300,
      ),
    ],
  },
  {
    id: "control-lqr-kalman-mpc-horizon",
    equationTex:
      "\\begin{gathered} S = Q + a^2 S - \\frac{a^2 b^2 S^2}{R + b^2 S}, \\quad K = \\frac{a b S}{R + b^2 S}, \\quad a_{\\mathrm{cl}} = a - b K \\\\ L = \\frac{c P^-}{c^2 P^- + V}, \\quad P^+ = (1 - L c) P^-, \\quad x_k = x_0 a_{\\mathrm{cl}}^k \\end{gathered}",
    assumptions:
      "Exact closed-form scalar discrete-time algebraic Riccati equation (DARE) for controllable (b ≠ 0) LQR state feedback and observable (c ≠ 0) steady-state Kalman filtering with independent white Gaussian process noise W ≥ 0 and measurement noise V > 0. Closed-loop horizon trajectory compares active Q/R tuning against 10× and 0.1× Q/R reference weights without actuator saturation. Limitations: excludes multi-input MIMO coupling, input/state constraints in constrained MPC, model mismatch, and time-delay phase loss. Synthetic optimal-control teaching model only — non-operational, not real-time safety-critical flight, medical, or robotic actuation certification.",
    fields: [
      boundedField("plantA", "Discrete plant pole a", "1.05", -10, 10),
      numField("inputB", "Input gain b (b ≠ 0)", "0.5"),
      posField("qWeight", "State cost weight Q", "4"),
      posField("rWeight", "Control effort weight R", "1"),
      numField("measC", "Measurement gain c (c ≠ 0)", "1"),
      nonNegField("procVarW", "Process noise variance W", "0.2"),
      posField("measVarV", "Measurement noise variance V", "0.5"),
      numField("x0", "Initial state error x₀", "2.0"),
      boundedField(
        "horizonN",
        "Preview horizon steps N (integer 4–60)",
        "12",
        4,
        60,
      ),
    ],
  },
  {
    id: "servo-actuator-torque-inertia",
    equationTex:
      "\\begin{gathered} J_{\\mathrm{ref}} = \\frac{J_L}{N^{2}}, \\quad N_{\\mathrm{opt}} = \\sqrt{\\frac{J_L}{J_m}}, \\quad T_{\\mathrm{acc}} = \\frac{J_L\\alpha + T_L}{N\\eta} \\\\ T_{\\mathrm{rms}} = \\sqrt{\\frac{T_{\\mathrm{acc}}^{2} t_a + T_c^{2} t_c + T_{\\mathrm{dec}}^{2} t_a}{2 t_a + t_c + t_d}} \\end{gathered}",
    assumptions:
      "Rigid gearbox with constant efficiency η and lumped inertias driven through a trapezoidal velocity profile (accelerate, cruise, decelerate, dwell) against a constant load torque. Motor torque is referred through T_motor = T_load/(N η); the RMS torque is the cycle root-mean-square that sets continuous thermal loading. Limitations: ignores gear backlash, torsional compliance, speed-dependent friction, motor torque-speed saturation, drive peak-current limits and regeneration handling for a negative deceleration torque. Synthetic actuator-sizing teaching model only — non-operational, not machine-safety or ISO 10218 validation, motor-drive selection release, or a motion-safety sign-off.",
    fields: [
      posField("loadInertia", "Load inertia J_L (kg·m²)", "0.02"),
      posField("motorInertia", "Motor rotor inertia J_m (kg·m²)", "0.0002"),
      posField("gearRatio", "Gear ratio N", "50"),
      boundedField("gearEfficiency", "Gearbox efficiency η", "0.9", 0.05, 1),
      nonNegField("loadTorque", "Load torque T_L (N·m)", "2"),
      posField("maxSpeedRpm", "Load-side maximum speed (rpm)", "300"),
      posField("accelTime", "Acceleration time t_a (s)", "0.2"),
      nonNegField("cruiseTime", "Constant-velocity time t_c (s)", "0.8"),
      nonNegField("dwellTime", "Dwell time t_d (s)", "0.5"),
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
    case "workspace-overlap": {
      const endA = values.startA + values.durationA;
      const endB = values.startB + values.durationB;
      if (Math.max(endA, endB) > 480) {
        throw new Error("Both tasks must finish within the 480-minute shift.");
      }
      result = [
        resultRow("Task A ends", endA, "min"),
        resultRow("Task B ends", endB, "min"),
        resultRow(
          "Same-zone overlap",
          Math.max(
            0,
            Math.min(endA, endB) - Math.max(values.startA, values.startB),
          ),
          "min",
        ),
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
          resultRow("Damped frequency ωd", omegaD, "rad/s"),
          resultRow("Percent overshoot (%OS)", percentOs, "%"),
          resultRow("Peak time tp", tp, "s"),
          resultRow("2% settling estimate ts", ts, "s"),
        ];
        if (values.zeta < Math.SQRT1_2) {
          result.push(
            resultRow(
              "Resonant peak magnitude Mr",
              1 / (2 * values.zeta * root),
            ),
          );
        }
      } else {
        const sigmaDom =
          values.omegaN *
          (values.zeta - Math.sqrt(Math.max(0, values.zeta * values.zeta - 1)));
        result = [
          resultRow("Dominant pole decay rate σdom", sigmaDom, "1/s"),
          resultRow("Percent overshoot (%OS)", 0, "%"),
          resultRow("Dominant-pole 2% settling estimate", 4 / sigmaDom, "s"),
        ];
      }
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
        resultRow("Resonant frequency f0", f0, "Hz"),
        resultRow("Inductive reactance XL", xL, "Ω"),
        resultRow("Capacitive reactance XC", xC, "Ω"),
        resultRow("Impedance magnitude |Z|", zMag, "Ω"),
        resultRow("Impedance phase angle φ", phaseDeg, "°"),
        resultRow("Quality factor Q", qFactor),
        resultRow("−3 dB resonance bandwidth", bandwidth, "Hz"),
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
        resultRow("Ideal closed-loop signal gain ACL", signalGain, "V/V"),
        resultRow("Noise gain 1/β", noiseGain, "V/V"),
        resultRow("Small-signal −3 dB bandwidth", bwKhz, "kHz"),
        resultRow("Full-power slew-rate bandwidth", fullPowerKhz, "kHz"),
      ];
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
        resultRow("End-effector x", x, "m"),
        resultRow("End-effector y", y, "m"),
        resultRow("Radial reach r", reach, "m"),
        resultRow("Jacobian determinant det(J)", detJ, "m²"),
        resultRow("Static shoulder torque τ₁", tau1, "N·m"),
        resultRow("Static elbow torque τ₂", tau2, "N·m"),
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
        resultRow("Taylor tool life T_life", tLife, "min"),
        resultRow("Material removal rate MRR", mrr, "cm³/min"),
        resultRow("Ideal surface roughness R_a", rA, "μm"),
        resultRow("Abbe offset error e_Abbe", eAbbe, "μm"),
        resultRow("Thermal drift e_th", eTh, "μm"),
        resultRow("Combined linear error bound e_tot", eTot, "μm"),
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
        resultRow("Ideal buck duty cycle D", duty),
        resultRow("Inductor peak-to-peak ripple ΔI_L", deltaIL, "A"),
        resultRow(
          "CCM/DCM valley current margin I_out − ΔI_L/2",
          ccmMarginA,
          "A",
        ),
        resultRow("MOSFET conduction loss P_cond", pCond, "W"),
        resultRow("MOSFET switching loss P_sw", pSw, "W"),
        resultRow("Total high-side MOSFET loss P_tot", pTot, "W"),
        resultRow("Junction temperature T_J", tJunction, "°C"),
        resultRow("Thermal margin to T_J,max", thermalMargin, "°C"),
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
      const sDare = solveScalarDare(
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

      const pPrior = solveScalarDare(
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
        resultRow("DARE Riccati solution S", sDare),
        resultRow("Steady-state LQR gain K", kLqr),
        resultRow("Closed-loop LQR pole a − bK", aCl),
        resultRow("Infinite-horizon LQR cost J* = S x₀²", jStar),
        resultRow("Steady-state Kalman gain L", lKal),
        resultRow("Posterior error variance P⁺", pPost),
        resultRow("State error at horizon x_N", xN),
      ];
      break;
    }
    case "servo-actuator-torque-inertia": {
      const omega = (values.maxSpeedRpm * 2 * Math.PI) / 60;
      const alpha = omega / values.accelTime;
      const torqueScale = values.gearRatio * values.gearEfficiency;
      const tAcc =
        (values.loadInertia * alpha + values.loadTorque) / torqueScale;
      const tCruise = values.loadTorque / torqueScale;
      const tDec =
        (values.loadTorque - values.loadInertia * alpha) / torqueScale;
      const cycle = 2 * values.accelTime + values.cruiseTime + values.dwellTime;
      const meanSquare =
        (tAcc ** 2 * values.accelTime +
          tCruise ** 2 * values.cruiseTime +
          tDec ** 2 * values.accelTime) /
        cycle;
      const tRms = Math.sqrt(meanSquare);
      if (!Number.isFinite(tRms) || !Number.isFinite(alpha)) {
        throw new Error(
          "Sizing torques exceed the calculator’s numeric range; reduce the inertia, acceleration or speed.",
        );
      }
      result = [
        resultRow(
          "Reflected load inertia J_ref",
          values.loadInertia / values.gearRatio ** 2,
          "kg·m²",
        ),
        resultRow(
          "Inertia ratio J_ref/J_m",
          values.loadInertia / values.gearRatio ** 2 / values.motorInertia,
          "×",
        ),
        resultRow(
          "Inertia-matched gear ratio N_opt",
          Math.sqrt(values.loadInertia / values.motorInertia),
          "×",
        ),
        resultRow("Peak acceleration motor torque", tAcc, "N·m"),
        resultRow("Cruise motor torque", tCruise, "N·m"),
        resultRow("Deceleration motor torque", tDec, "N·m"),
        resultRow("RMS motor torque", tRms, "N·m"),
        resultRow(
          "Motor speed at maximum load speed",
          values.maxSpeedRpm * values.gearRatio,
          "rpm",
        ),
      ];
      break;
    }
    default:
      throw new Error(`Unknown autonomous-robotics study tool: ${tool.id}`);
  }
  return assertFiniteStudyToolResult(result);
}

function buildCurve(
  tool: StudyTool,
  input: Record<string, string>,
): StudyToolCurve | null {
  const v = parseValues(tool, input);
  if (!v) return null;
  return buildAutonomousRoboticsCurve(tool, v, input);
}

export const autonomousRoboticsSubmodule: StudyToolCategoryModule = {
  category: "autonomous-labs",
  specs,
  calculate,
  buildCurve,
};
