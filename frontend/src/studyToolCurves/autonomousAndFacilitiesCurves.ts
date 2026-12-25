import type { StudyTool } from "../studyTools";
import { fmt, fmtSci, sampleIndices } from "./shared";
import type {
  CurveMarker,
  CurvePoint,
  CurveSeries,
  StudyToolCurve,
} from "./shared";

export function buildAutonomousOrFacilitiesCurve(
  tool: StudyTool,
  v: Record<string, number>,
  input: Record<string, string>,
): StudyToolCurve | null {
  switch (tool.id) {
    case "second-order-control-response": {
      if (v.omegaN <= 0 || v.zeta <= 0) return null;
      const wn = v.omegaN;
      const z = v.zeta;
      const ts =
        z < 1
          ? 4 / (z * wn)
          : 4 / (wn * (z - Math.sqrt(Math.max(0, z * z - 1))));
      const tMax = Math.max(ts * 1.5, (2 * Math.PI) / wn);
      const n = 60;
      const stepPts: CurvePoint[] = [];
      const evalY = (t: number) => {
        if (z < 1) {
          const root = Math.sqrt(1 - z * z);
          const wd = wn * root;
          return (
            1 -
            Math.exp(-z * wn * t) *
              (Math.cos(wd * t) + (z / root) * Math.sin(wd * t))
          );
        }
        if (Math.abs(z - 1) < 1e-6) {
          return 1 - Math.exp(-wn * t) * (1 + wn * t);
        }
        const root = Math.sqrt(z * z - 1);
        const s1 = wn * (z - root);
        const s2 = wn * (z + root);
        return (
          1 - (s2 * Math.exp(-s1 * t) - s1 * Math.exp(-s2 * t)) / (s2 - s1)
        );
      };
      for (let i = 0; i <= n; i += 1) {
        const t = (i / n) * tMax;
        stepPts.push({ x: t, y: evalY(t) });
      }
      const refLine: CurvePoint[] = [
        { x: 0, y: 1 },
        { x: tMax, y: 1 },
      ];
      const yMax = Math.max(1.15, ...stepPts.map((p) => p.y)) * 1.08;
      const markers: CurveMarker[] = [
        {
          label: `2% settling ts ≈ ${fmt(ts)} s`,
          x: ts,
          y: evalY(ts),
          tone: "secondary",
        },
      ];
      if (z < 1) {
        const tp = Math.PI / (wn * Math.sqrt(1 - z * z));
        markers.unshift({
          label: `Peak tp = ${fmt(tp)} s`,
          x: tp,
          y: evalY(tp),
          tone: "accent",
        });
      }
      const idxs = sampleIndices(stepPts.length);
      return {
        title: "Unit-step response y(t)",
        caption:
          "Canonical unit-DC-gain second-order response comparing transient overshoot and settling speed against unity setpoint.",
        xLabel: "Time t (s)",
        yLabel: "Normalized output y(t)",
        xMin: 0,
        xMax: tMax,
        yMin: 0,
        yMax,
        series: [
          {
            label: "Step response y(t)",
            tone: "primary",
            style: "solid",
            points: stepPts,
          },
          {
            label: "Unit reference (1.0)",
            tone: "tertiary",
            style: "dashed",
            points: refLine,
          },
        ],
        markers,
        tableHeaders: ["Time t (s)", "Output y(t)"],
        tableRows: idxs.map((idx) => [
          fmt(stepPts[idx].x),
          fmt(stepPts[idx].y),
        ]),
      };
    }

    case "rlc-impedance-resonance": {
      if (
        v.resistance <= 0 ||
        v.inductance <= 0 ||
        v.capacitance <= 0 ||
        v.frequency <= 0
      )
        return null;
      const lH = v.inductance * 1e-3;
      const cF = v.capacitance * 1e-6;
      const f0 = 1 / (2 * Math.PI * Math.sqrt(lH * cF));
      const logF0 = Math.log10(f0);
      const logFAct = Math.log10(v.frequency);
      const logMin = Math.min(logF0 - 1, logFAct - 0.3);
      const logMax = Math.max(logF0 + 1, logFAct + 0.3);
      const n = 54;
      const zPts: CurvePoint[] = [];
      const evalZ = (f: number) => {
        const w = 2 * Math.PI * f;
        return Math.hypot(v.resistance, w * lH - 1 / (w * cF));
      };
      const zActive = evalZ(v.frequency);
      const cap = Math.max(v.resistance * 8, zActive * 1.4);
      for (let i = 0; i <= n; i += 1) {
        const lf = logMin + (i / n) * (logMax - logMin);
        zPts.push({ x: lf, y: Math.min(cap, evalZ(10 ** lf)) });
      }
      const idxs = sampleIndices(zPts.length);
      return {
        title: "Series RLC impedance magnitude vs frequency",
        caption:
          "Impedance |Z(f)| reaches its minimum R at resonance f0 where inductive and capacitive reactances cancel.",
        xLabel: "log₁₀(frequency f in Hz)",
        yLabel: "Impedance |Z| (Ω)",
        xMin: logMin,
        xMax: logMax,
        yMin: 0,
        yMax: cap * 1.05,
        series: [
          {
            label: "|Z(f)| (clipped at display cap)",
            tone: "primary",
            style: "solid",
            points: zPts,
          },
        ],
        markers: [
          {
            label: `Active f = ${fmt(v.frequency)} Hz`,
            x: logFAct,
            y: Math.min(cap, zActive),
            tone: "accent",
          },
          {
            label: `Resonance f0 = ${fmt(f0)} Hz`,
            x: logF0,
            y: v.resistance,
            tone: "secondary",
          },
        ],
        tableHeaders: ["log₁₀(f/Hz)", "f (Hz)", "|Z| (Ω)"],
        tableRows: idxs.map((idx) => [
          fmt(zPts[idx].x),
          fmt(10 ** zPts[idx].x),
          fmt(zPts[idx].y),
        ]),
      };
    }

    case "gamma-shielding-attenuation": {
      if (v.initialRate < 0 || v.mu <= 0 || v.thickness < 0 || v.buildup < 1)
        return null;
      const hvl = Math.LN2 / v.mu;
      const tvl = Math.LN10 / v.mu;
      const xMax = Math.max(v.thickness * 1.6, tvl * 1.4, 1);
      const n = 48;
      const uncoll: CurvePoint[] = [];
      const buildupPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const x = (i / n) * xMax;
        const u = v.initialRate * Math.exp(-v.mu * x);
        uncoll.push({ x, y: u });
        buildupPts.push({ x, y: v.buildup * u });
      }
      const yMax = Math.max(v.initialRate * v.buildup, 1) * 1.05;
      const activeBuildup =
        v.buildup * v.initialRate * Math.exp(-v.mu * v.thickness);
      const idxs = sampleIndices(uncoll.length);
      return {
        title: "Synthetic gamma attenuation vs shield thickness",
        caption:
          "Comparison of narrow-beam uncollided decay and buildup-adjusted transmission across slab thickness x.",
        xLabel: "Shield thickness x (cm)",
        yLabel: "Synthetic rate (units/h)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax,
        series: [
          {
            label: "Buildup-adjusted B·I₀e^(−μx)",
            tone: "primary",
            style: "solid",
            points: buildupPts,
          },
          {
            label: "Uncollided narrow-beam I₀e^(−μx)",
            tone: "secondary",
            style: "dashed",
            points: uncoll,
          },
        ],
        markers: [
          {
            label: `Active x = ${fmt(v.thickness)} cm`,
            x: v.thickness,
            y: activeBuildup,
            tone: "accent",
          },
          { label: `HVL = ${fmt(hvl)} cm`, x: hvl, tone: "secondary" },
          { label: `TVL = ${fmt(tvl)} cm`, x: tvl, tone: "primary" },
        ],
        tableHeaders: [
          "x (cm)",
          "Uncollided (units/h)",
          "With buildup (units/h)",
        ],
        tableRows: idxs.map((idx) => [
          fmt(uncoll[idx].x),
          fmt(uncoll[idx].y),
          fmt(buildupPts[idx].y),
        ]),
      };
    }

    case "beam-bending-deflection": {
      if (
        v.load < 0 ||
        v.span <= 0 ||
        v.width <= 0 ||
        v.height <= 0 ||
        v.modulus <= 0
      )
        return null;
      const supportType = input.supportType ?? "simply-supported";
      const bM = v.width * 1e-3;
      const hM = v.height * 1e-3;
      const momentI = (bM * hM ** 3) / 12;
      const ePa = v.modulus * 1e9;
      const n = 40;
      const pts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const u = i / n;
        const x = u * v.span;
        let deflMm: number;
        if (supportType === "cantilever") {
          // Tip load at x = L: delta(x) = P x^2 (3L - x) / (6 E I)
          deflMm =
            ((v.load * x * x * (3 * v.span - x)) / (6 * ePa * momentI)) * 1e3;
        } else {
          // Simply supported midspan load at L/2 (symmetric)
          const xs = u <= 0.5 ? x : v.span - x;
          deflMm =
            ((v.load * xs * (3 * v.span * v.span - 4 * xs * xs)) /
              (48 * ePa * momentI)) *
            1e3;
        }
        pts.push({ x, y: -deflMm });
      }
      const minY = Math.min(-0.05, ...pts.map((p) => p.y)) * 1.15;
      const idxs = sampleIndices(pts.length);
      return {
        title:
          supportType === "cantilever"
            ? "Cantilever elastic deflection profile"
            : "Simply-supported elastic deflection profile",
        caption:
          "Downward Euler–Bernoulli transverse deflection δ(x) along the beam span L under the entered point load.",
        xLabel: "Position along span x (m)",
        yLabel: "Vertical deflection (mm)",
        xMin: 0,
        xMax: v.span,
        yMin: minY,
        yMax: Math.abs(minY) * 0.15,
        zeroLineY: true,
        series: [
          {
            label: "Elastic beam centerline",
            tone: "primary",
            style: "solid",
            points: pts,
          },
        ],
        markers: [
          {
            label:
              supportType === "cantilever"
                ? "Max tip deflection"
                : "Max midspan deflection",
            x: supportType === "cantilever" ? v.span : v.span / 2,
            y:
              supportType === "cantilever"
                ? pts[pts.length - 1].y
                : pts[n / 2].y,
            tone: "accent",
          },
        ],
        tableHeaders: ["Position x (m)", "Deflection δ (mm)"],
        tableRows: idxs.map((idx) => [fmt(pts[idx].x), fmt(pts[idx].y)]),
      };
    }

    case "biosafety-ach-bigelow-clearance": {
      if (
        v.ach <= 0 ||
        v.roomTimeMin < 0 ||
        v.dValueMin <= 0 ||
        v.holdTimeMin < 0
      )
        return null;
      const t99 = (60 * Math.log(100)) / v.ach;
      const t999 = (60 * Math.log(1000)) / v.ach;
      const xMax = Math.max(t999 * 1.05, v.roomTimeMin * 1.2, 10);
      const n = 48;
      const decayPts: CurvePoint[] = [];
      const ref1Pct: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const t = (i / n) * xMax;
        decayPts.push({ x: t, y: 100 * Math.exp((-v.ach * t) / 60) });
        ref1Pct.push({ x: t, y: 1 });
      }
      const remActive = 100 * Math.exp((-v.ach * v.roomTimeMin) / 60);
      const logRed = v.holdTimeMin / v.dValueMin;
      const idxs = sampleIndices(decayPts.length);
      return {
        title: "Well-mixed room airborne clearance decay",
        caption: `Ideal single-zone airborne fraction remaining at ${fmt(v.ach)} ACH (t₉₉ = ${fmt(t99)} min); paired isothermal Bigelow hold yields ${fmt(logRed)} log₁₀ reduction.`,
        xLabel: "Elapsed clearance time t (min)",
        yLabel: "Airborne fraction C(t)/C₀ (%)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax: 105,
        series: [
          {
            label: "Well-mixed clearance 100·exp(−ACH·t/60)",
            tone: "primary",
            style: "solid",
            points: decayPts,
          },
          {
            label: "1% remaining (99% clearance)",
            tone: "secondary",
            style: "dashed",
            points: ref1Pct,
          },
        ],
        markers: [
          {
            label: `Active t = ${fmt(v.roomTimeMin)} min (${fmt(remActive)}%)`,
            x: v.roomTimeMin,
            y: remActive,
            tone: "accent",
          },
          {
            label: `t₉₉ = ${fmt(t99)} min`,
            x: t99,
            y: 1,
            tone: "tertiary",
          },
        ],
        tableHeaders: ["Time t (min)", "Remaining C(t)/C₀ (%)"],
        tableRows: idxs.map((idx) => [
          fmt(decayPts[idx].x),
          fmt(decayPts[idx].y),
        ]),
      };
    }

    case "carnot-rankine-cycle": {
      if (
        v.tHot <= v.tCold ||
        v.tCold <= 0 ||
        v.fractionCarnot < 0 ||
        v.fractionCarnot > 1
      )
        return null;
      const xMin = v.tCold * 1.1;
      const xMax = Math.max(v.tHot * 1.5, v.tCold * 4);
      const n = 48;
      const carnotPts: CurvePoint[] = [];
      const actualPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const th = xMin + (i / n) * (xMax - xMin);
        const etaC = (1 - v.tCold / th) * 100;
        carnotPts.push({ x: th, y: etaC });
        actualPts.push({ x: th, y: etaC * v.fractionCarnot });
      }
      const etaActive = (1 - v.tCold / v.tHot) * 100 * v.fractionCarnot;
      const idxs = sampleIndices(carnotPts.length);
      return {
        title: "Carnot ceiling vs. irreversible thermal efficiency",
        caption: `Diminishing returns in 1 − TC/TH as hot-reservoir temperature TH increases above cold sink TC = ${fmt(v.tCold)} K.`,
        xLabel: "Hot reservoir temperature TH (K)",
        yLabel: "Thermal efficiency η (%)",
        xMin,
        xMax,
        yMin: 0,
        yMax: 100,
        series: [
          {
            label: "Reversible Carnot ceiling 1 − TC/TH",
            tone: "primary",
            style: "solid",
            points: carnotPts,
          },
          {
            label: `Actual cycle (${fmt(v.fractionCarnot * 100)}% of Carnot)`,
            tone: "secondary",
            style: "dashed",
            points: actualPts,
          },
        ],
        markers: [
          {
            label: `Active TH = ${fmt(v.tHot)} K (η = ${fmt(etaActive)}%)`,
            x: v.tHot,
            y: etaActive,
            tone: "accent",
          },
        ],
        tableHeaders: ["TH (K)", "Carnot η (%)", "Actual η (%)"],
        tableRows: idxs.map((idx) => [
          fmt(carnotPts[idx].x),
          fmt(carnotPts[idx].y),
          fmt(actualPts[idx].y),
        ]),
      };
    }

    case "pipe-reynolds-darcy": {
      if (
        v.density <= 0 ||
        v.velocity < 0 ||
        v.diameter <= 0 ||
        v.viscosity <= 0 ||
        v.length < 0 ||
        v.frictionFactor <= 0
      )
        return null;
      const dM = v.diameter * 1e-3;
      const mu = v.viscosity * 1e-3;
      const vCrit = (2300 * mu) / (v.density * dM);
      const xMax = Math.max(v.velocity * 1.8, vCrit * 2.2, 0.2);
      const n = 48;
      const dpPts: CurvePoint[] = [];
      const lamPts: CurvePoint[] = [];
      const evalDpKpa = (vel: number, forceLaminar: boolean) => {
        if (vel <= 0) return 0;
        const re = (v.density * vel * dM) / mu;
        const fd = forceLaminar || re < 2300 ? 64 / re : v.frictionFactor;
        return (fd * (v.length / dM) * (0.5 * v.density * vel * vel)) / 1000;
      };
      for (let i = 0; i <= n; i += 1) {
        const vel = (i / n) * xMax;
        dpPts.push({ x: vel, y: evalDpKpa(vel, false) });
        lamPts.push({ x: vel, y: evalDpKpa(vel, true) });
      }
      const dpActive = evalDpKpa(v.velocity, false);
      const yMax = Math.max(0.1, ...dpPts.map((p) => p.y)) * 1.1;
      const idxs = sampleIndices(dpPts.length);
      return {
        title: "Pipe Darcy–Weisbach pressure drop across flow regimes",
        caption: `Linear Hagen–Poiseuille scaling below Re = 2300 (vcrit = ${fmt(vCrit)} m/s) transitions to quadratic turbulent pressure drop above transition.`,
        xLabel: "Mean flow velocity v (m/s)",
        yLabel: "Pressure drop ΔP (kPa)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax,
        series: [
          {
            label: "Piecewise laminar / turbulent ΔP(v)",
            tone: "primary",
            style: "solid",
            points: dpPts,
          },
          {
            label: "Laminar extrapolation (64/Re)",
            tone: "secondary",
            style: "dashed",
            points: lamPts,
          },
        ],
        markers: [
          {
            label: `Active v = ${fmt(v.velocity)} m/s (ΔP = ${fmt(dpActive)} kPa)`,
            x: v.velocity,
            y: dpActive,
            tone: "accent",
          },
          {
            label: `Re = 2300 transition (${fmt(vCrit)} m/s)`,
            x: vCrit,
            y: evalDpKpa(vCrit, true),
            tone: "tertiary",
          },
        ],
        tableHeaders: [
          "Velocity v (m/s)",
          "ΔP actual (kPa)",
          "ΔP laminar (kPa)",
        ],
        tableRows: idxs.map((idx) => [
          fmt(dpPts[idx].x),
          fmt(dpPts[idx].y),
          fmt(lamPts[idx].y),
        ]),
      };
    }

    case "bolt-preload-shaft-torsion": {
      if (
        v.torque < 0 ||
        v.axialForce < 0 ||
        v.diameterMm <= 0 ||
        v.yieldMpa <= 0
      )
        return null;
      const dM = v.diameterMm * 1e-3;
      const area = (Math.PI * dM * dM) / 4;
      const polarJ = (Math.PI * Math.pow(dM, 4)) / 32;
      const sigmaAxial = v.axialForce / area / 1e6;
      const xMax = Math.max(v.torque * 1.8, 100);
      const n = 48;
      const vmPts: CurvePoint[] = [];
      const torsPts: CurvePoint[] = [];
      const yieldPts: CurvePoint[] = [];
      const evalVm = (tq: number) => {
        const tau = (tq * (dM / 2)) / polarJ / 1e6;
        return Math.hypot(sigmaAxial, Math.sqrt(3) * tau);
      };
      for (let i = 0; i <= n; i += 1) {
        const tq = (i / n) * xMax;
        const tau = (tq * (dM / 2)) / polarJ / 1e6;
        vmPts.push({ x: tq, y: evalVm(tq) });
        torsPts.push({ x: tq, y: Math.sqrt(3) * tau });
        yieldPts.push({ x: tq, y: v.yieldMpa });
      }
      const vmActive = evalVm(v.torque);
      const yMax = Math.max(v.yieldMpa * 1.15, vmPts[vmPts.length - 1].y * 1.1);
      const idxs = sampleIndices(vmPts.length);
      return {
        title: "Combined axial + torsional von Mises shaft stress",
        caption: `Axial preload σa = ${fmt(sigmaAxial)} MPa shifts σvM above the pure-torsion line √3·τmax relative to yield σy = ${fmt(v.yieldMpa)} MPa.`,
        xLabel: "Applied torque T (N·m)",
        yLabel: "Equivalent stress (MPa)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax,
        series: [
          {
            label: "Combined von Mises σvM(T)",
            tone: "primary",
            style: "solid",
            points: vmPts,
          },
          {
            label: "Pure torsion √3·τmax(T)",
            tone: "secondary",
            style: "dashed",
            points: torsPts,
          },
          {
            label: "Yield strength σy",
            tone: "tertiary",
            style: "dotted",
            points: yieldPts,
          },
        ],
        markers: [
          {
            label: `Active T = ${fmt(v.torque)} N·m (σvM = ${fmt(vmActive)} MPa)`,
            x: v.torque,
            y: vmActive,
            tone: "accent",
          },
        ],
        tableHeaders: ["Torque T (N·m)", "σvM (MPa)", "√3·τmax (MPa)"],
        tableRows: idxs.map((idx) => [
          fmt(vmPts[idx].x),
          fmt(vmPts[idx].y),
          fmt(torsPts[idx].y),
        ]),
      };
    }

    case "adc-quantization-nyquist": {
      if (
        !Number.isInteger(v.bits) ||
        v.bits < 1 ||
        v.bits > 24 ||
        v.sampleRateHz <= 0 ||
        v.maxSignalHz <= 0 ||
        v.sourceTauUs < 0
      )
        return null;
      const nyquistRatio = v.sampleRateHz / (2 * v.maxSignalHz);
      if (v.sourceTauUs > 0) {
        const tHalfLsb = v.sourceTauUs * (v.bits + 1) * Math.LN2;
        const xMax = tHalfLsb * 1.35;
        const n = 48;
        const errPts: CurvePoint[] = [];
        const halfPts: CurvePoint[] = [];
        const lsbScale = Math.pow(2, v.bits);
        // Plot log10 residual error in LSBs so 12..24-bit decays stay legible
        const minLog = -1.5;
        const maxLog = Math.log10(lsbScale);
        for (let i = 0; i <= n; i += 1) {
          const tUs = (i / n) * xMax;
          const errLsb = lsbScale * Math.exp(-tUs / v.sourceTauUs);
          errPts.push({
            x: tUs,
            y: Math.max(minLog, Math.log10(Math.max(errLsb, 1e-12))),
          });
          halfPts.push({ x: tUs, y: Math.log10(0.5) });
        }
        const idxs = sampleIndices(errPts.length);
        return {
          title: "ADC sample-and-hold RC settling error (log₁₀ LSB)",
          caption: `Residual RC step error drops below 0.5 LSB (−0.30 log₁₀) at t₁/₂LSB = ${fmt(tHalfLsb)} μs for N = ${v.bits} bits (Nyquist margin fs/(2fmax) = ${fmt(nyquistRatio)}×).`,
          xLabel: "Acquisition time t (μs)",
          yLabel: "log₁₀(Settling error / LSB)",
          xMin: 0,
          xMax,
          yMin: minLog,
          yMax: maxLog * 1.05,
          zeroLineY: true,
          series: [
            {
              label: "S&H settling error log₁₀(2^N·e^(−t/τ))",
              tone: "primary",
              style: "solid",
              points: errPts,
            },
            {
              label: "0.5 LSB target (−0.301)",
              tone: "secondary",
              style: "dashed",
              points: halfPts,
            },
          ],
          markers: [
            {
              label: `t₁/₂LSB = ${fmt(tHalfLsb)} μs`,
              x: tHalfLsb,
              y: Math.log10(0.5),
              tone: "accent",
            },
          ],
          tableHeaders: ["Time t (μs)", "log₁₀(Error/LSB)", "Error (LSB)"],
          tableRows: idxs.map((idx) => [
            fmt(errPts[idx].x),
            fmt(errPts[idx].y),
            fmt(Math.pow(10, errPts[idx].y)),
          ]),
        };
      }
      // Fallback when τ = 0: plot SQNR vs resolution N = 4..24 bits
      const sqnrPts: CurvePoint[] = [];
      for (let bits = 4; bits <= 24; bits += 1) {
        sqnrPts.push({ x: bits, y: 6.0206 * bits + 1.7609 });
      }
      const sqnrActive = 6.0206 * v.bits + 1.7609;
      const idxs = sampleIndices(sqnrPts.length);
      return {
        title: "Ideal ADC sinusoidal SQNR vs. bit resolution",
        caption: `Each additional bit increases ideal quantization SQNR by 6.02 dB (Nyquist ratio = ${fmt(nyquistRatio)}×).`,
        xLabel: "ADC resolution N (bits)",
        yLabel: "Ideal SQNR (dB)",
        xMin: 4,
        xMax: 24,
        yMin: 20,
        yMax: 155,
        series: [
          {
            label: "Ideal SQNR = 6.02N + 1.76 dB",
            tone: "primary",
            style: "solid",
            points: sqnrPts,
          },
        ],
        markers: [
          {
            label: `Active N = ${v.bits} bits (${fmt(sqnrActive)} dB)`,
            x: v.bits,
            y: sqnrActive,
            tone: "accent",
          },
        ],
        tableHeaders: ["Bits N", "Ideal SQNR (dB)"],
        tableRows: idxs.map((idx) => [
          fmt(sqnrPts[idx].x),
          fmt(sqnrPts[idx].y),
        ]),
      };
    }

    case "opamp-gain-gbw-margin": {
      if (
        v.rin <= 0 ||
        v.rf < 0 ||
        v.gbwMhz <= 0 ||
        v.slewRate <= 0 ||
        v.vPeak <= 0
      )
        return null;
      const topology = input.topology || "non-inverting";
      const noiseGain = 1 + v.rf / v.rin;
      const signalGain =
        topology === "inverting" ? Math.max(v.rf / v.rin, 1e-6) : noiseGain;
      const gbwKhz = v.gbwMhz * 1000;
      const f3dbKhz = gbwKhz / noiseGain;
      const fFpKhz = (v.slewRate * 1000) / (2 * Math.PI * v.vPeak);
      const logMin = Math.log10(Math.max(f3dbKhz / 100, 0.1));
      const logMax = Math.log10(Math.max(gbwKhz * 1.4, fFpKhz * 1.4));
      const n = 48;
      const clPts: CurvePoint[] = [];
      const olPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const lx = logMin + (i / n) * (logMax - logMin);
        const fKhz = Math.pow(10, lx);
        const magCl = signalGain / Math.hypot(1, fKhz / f3dbKhz);
        const magOl = gbwKhz / fKhz;
        clPts.push({ x: lx, y: 20 * Math.log10(Math.max(magCl, 1e-6)) });
        olPts.push({ x: lx, y: 20 * Math.log10(Math.max(magOl, 1e-6)) });
      }
      const gain0Db = 20 * Math.log10(signalGain);
      const yMin = Math.min(-10, ...clPts.map((p) => p.y)) - 5;
      const yMax = Math.max(gain0Db + 12, 30);
      const clippedOl = olPts.filter((p) => p.y <= yMax && p.y >= yMin);
      const idxs = sampleIndices(clPts.length);
      const markers: CurveMarker[] = [
        {
          label: `f−3dB = ${fmt(f3dbKhz)} kHz`,
          x: Math.log10(f3dbKhz),
          y: gain0Db - 3.01,
          tone: "accent",
        },
      ];
      const logFp = Math.log10(fFpKhz);
      if (logFp >= logMin && logFp <= logMax) {
        const magAtFp =
          20 * Math.log10(signalGain / Math.hypot(1, fFpKhz / f3dbKhz));
        markers.push({
          label: `Slew-rate fFP = ${fmt(fFpKhz)} kHz`,
          x: logFp,
          y: magAtFp,
          tone: "tertiary",
        });
      }
      const series: CurveSeries[] = [
        {
          label: "Closed-loop |ACL(f)| (dB)",
          tone: "primary",
          style: "solid",
          points: clPts,
        },
        ...(clippedOl.length >= 2
          ? [
              {
                label: "Open-loop GBW ceiling (dB)",
                tone: "secondary" as const,
                style: "dashed" as const,
                points: clippedOl,
              },
            ]
          : []),
      ];
      return {
        title: `Op-amp closed-loop Bode magnitude (${topology})`,
        caption: `Dominant-pole closed-loop gain rolls off at −20 dB/dec above f−3dB = GBW/(1 + Rf/Rin) = ${fmt(f3dbKhz)} kHz; full-power slew limit sits at ${fmt(fFpKhz)} kHz.`,
        xLabel: "log₁₀(Frequency / kHz)",
        yLabel: "Magnitude |ACL| (dB)",
        xMin: logMin,
        xMax: logMax,
        yMin,
        yMax,
        zeroLineY: true,
        series,
        markers,
        tableHeaders: ["Frequency (kHz)", "|ACL| (dB)", "Linear gain (V/V)"],
        tableRows: idxs.map((idx) => {
          const fKhz = Math.pow(10, clPts[idx].x);
          const db = clPts[idx].y;
          return [fmt(fKhz), fmt(db), fmt(Math.pow(10, db / 20))];
        }),
      };
    }

    case "digital-logic-timing-power": {
      if (
        v.clockPeriodNs <= 0 ||
        v.tcqNs < 0 ||
        v.tCombMaxNs < 0 ||
        v.tCombMinNs < 0 ||
        v.tSetupNs < 0 ||
        v.tHoldNs < 0 ||
        v.capPf < 0 ||
        v.vdd <= 0 ||
        v.activity < 0 ||
        v.activity > 1
      )
        return null;
      const tMin = v.tcqNs + v.tCombMaxNs + v.tSetupNs;
      if (tMin <= 0 || !Number.isFinite(tMin)) return null;
      const fClkMhz = 1000 / v.clockPeriodNs;
      const fMaxMhz = 1000 / tMin;
      const setupSlack = v.clockPeriodNs - tMin;
      const holdSlack = v.tcqNs + v.tCombMinNs - v.tHoldNs;
      const pMw = (fMhz: number) =>
        v.activity * (v.capPf * 1e-12) * v.vdd * v.vdd * (fMhz * 1e6) * 1e3;
      const xMax = Math.max(fMaxMhz * 1.25, fClkMhz * 1.2, 10);
      const pSweepMax = pMw(xMax);
      const yMax = Math.max(pSweepMax * 1.15, 1);
      if (
        !Number.isFinite(fClkMhz) ||
        !Number.isFinite(fMaxMhz) ||
        !Number.isFinite(xMax) ||
        !Number.isFinite(yMax)
      )
        return null;
      const n = 40;
      const pPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const f = (i / n) * xMax;
        pPts.push({ x: f, y: pMw(f) });
      }
      const pClk = pMw(fClkMhz);
      const pMaxClean = pMw(fMaxMhz);
      const violations: string[] = [];
      if (setupSlack < 0)
        violations.push(`setup violation (slack ${fmt(setupSlack)} ns)`);
      if (holdSlack < 0)
        violations.push(`hold violation (slack ${fmt(holdSlack)} ns)`);
      const timingNote =
        violations.length > 0
          ? `Timing violation flagged: ${violations.join(" and ")}.`
          : `Clean timing margins (setup slack ${fmt(setupSlack)} ns, hold slack ${fmt(holdSlack)} ns).`;
      const idxs = sampleIndices(pPts.length);
      return {
        title: "Dynamic CMOS switching power vs. clock frequency",
        caption: `Linear α·C·VDD²·f dynamic power scaling up to synchronous timing ceiling fmax = ${fmt(fMaxMhz)} MHz. ${timingNote}`,
        xLabel: "Clock frequency f (MHz)",
        yLabel: "Dynamic power Pdyn (mW)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax,
        series: [
          {
            label: "Dynamic power Pdyn(f) (mW)",
            tone: "primary",
            style: "solid",
            points: pPts,
          },
        ],
        markers: [
          {
            label: `Active target fclk = ${fmt(fClkMhz)} MHz (${fmt(pClk)} mW)`,
            x: fClkMhz,
            y: pClk,
            tone: "accent",
          },
          {
            label: `Max timing-clean fmax = ${fmt(fMaxMhz)} MHz (${fmt(pMaxClean)} mW)`,
            x: fMaxMhz,
            y: pMaxClean,
            tone: "secondary",
          },
        ],
        tableHeaders: [
          "Clock frequency f (MHz)",
          "Dynamic power Pdyn (mW)",
          "% of fmax",
        ],
        tableRows: idxs.map((idx) => [
          fmt(pPts[idx].x),
          fmt(pPts[idx].y),
          fmt((pPts[idx].x / fMaxMhz) * 100),
        ]),
      };
    }

    case "workspace-overlap": {
      if (
        v.startA < 0 ||
        v.startA > 480 ||
        v.durationA <= 0 ||
        v.startA + v.durationA > 480 ||
        v.startB < 0 ||
        v.startB > 480 ||
        v.durationB <= 0 ||
        v.startB + v.durationB > 480
      )
        return null;
      const endA = v.startA + v.durationA;
      const endB = v.startB + v.durationB;
      const ovStart = Math.max(v.startA, v.startB);
      const ovEnd = Math.min(endA, endB);
      const overlap = Math.max(0, ovEnd - ovStart);

      const occA = (t: number) => (t >= v.startA && t < endA ? 1 : 0);
      const occB = (t: number) => (t >= v.startB && t < endB ? 1 : 0);
      const occBoth = (t: number) => (occA(t) && occB(t) ? 1 : 0);

      const coreBreaks = Array.from(
        new Set([0, v.startA, endA, v.startB, endB, 480]),
      ).sort((a, b) => a - b);
      let minGap = 480;
      for (let i = 1; i < coreBreaks.length; i += 1) {
        const gap = coreBreaks[i] - coreBreaks[i - 1];
        if (gap > 0 && gap < minGap) minGap = gap;
      }
      const eps = Math.min(0.01, minGap * 0.25);

      const tSet = new Set<number>();
      for (const b of coreBreaks) {
        tSet.add(b);
        if (b > 0) tSet.add(b - eps);
      }
      for (let k = 0; k <= 12; k += 1) {
        const gridT = k * 40;
        if (coreBreaks.every((b) => Math.abs(gridT - b) > eps * 0.5)) {
          tSet.add(gridT);
        }
      }
      const ts = Array.from(tSet).sort((a, b) => a - b);

      const taskAPts: CurvePoint[] = ts.map((t) => ({ x: t, y: occA(t) }));
      const taskBPts: CurvePoint[] = ts.map((t) => ({
        x: t,
        y: occB(t) * 0.85,
      }));
      const conflictPts: CurvePoint[] = ts.map((t) => ({
        x: t,
        y: occBoth(t) * 2,
      }));

      const markers: CurveMarker[] = [
        {
          label: `Task A start = ${fmt(v.startA)} min`,
          x: v.startA,
          y: 1,
          tone: "primary",
        },
        {
          label: `Task B start = ${fmt(v.startB)} min`,
          x: v.startB,
          y: 0.85,
          tone: "tertiary",
        },
      ];
      if (overlap > 0) {
        const ovMid = (ovStart + ovEnd) / 2;
        markers.push({
          label: `Conflict midpoint = ${fmt(ovMid)} min (${fmt(overlap)} min)`,
          x: ovMid,
          y: 2,
          tone: "accent",
        });
      }

      const tableTimeSet = new Set<number>(coreBreaks);
      if (tableTimeSet.size < 4) {
        for (const fallback of [120, 240, 360]) {
          tableTimeSet.add(fallback);
        }
      }
      const tableTimes = Array.from(tableTimeSet).sort((a, b) => a - b);

      return {
        title: "Exclusive-zone shift occupancy & conflict timeline",
        caption:
          overlap > 0
            ? `Half-open [start, end) bookings conflict for ${fmt(overlap)} min across [${fmt(ovStart)}, ${fmt(ovEnd)}) within the 480-minute shift.`
            : "No simultaneous exclusive-zone conflict across the 480-minute shift; touching half-open [start, end) bookings stay disjoint.",
        xLabel: "Shift time t (min)",
        yLabel: "Zone occupancy state",
        xMin: 0,
        xMax: 480,
        yMin: 0,
        yMax: 2.3,
        series: [
          {
            label: "Task A occupancy (0/1)",
            tone: "primary",
            style: "solid",
            points: taskAPts,
          },
          {
            label: "Task B occupancy (0/0.85)",
            tone: "tertiary",
            style: "dashed",
            points: taskBPts,
          },
          {
            label: "Simultaneous conflict (0/2)",
            tone: "secondary",
            style: "dotted",
            points: conflictPts,
          },
        ],
        markers,
        tableHeaders: [
          "Shift time t (min)",
          "Task A (0/1)",
          "Task B (0/1)",
          "Conflict (0/1)",
        ],
        tableRows: tableTimes.map((t) => [
          fmt(t),
          fmt(occA(t)),
          fmt(occB(t)),
          fmt(occBoth(t)),
        ]),
      };
    }

    case "reactor-six-factor": {
      if (
        v.eta <= 0 ||
        v.f <= 0 ||
        v.f > 1 ||
        v.p <= 0 ||
        v.p > 1 ||
        v.epsilon < 1 ||
        v.pFast <= 0 ||
        v.pFast > 1 ||
        v.pThermal <= 0 ||
        v.pThermal > 1 ||
        v.betaEff <= 0 ||
        v.betaEff > 0.1
      )
        return null;
      const scale = v.eta * v.p * v.epsilon * v.pFast * v.pThermal;
      const kEffActive = scale * v.f;
      const kPromptCrit = 1 / (1 - v.betaEff);
      if (
        !Number.isFinite(scale) ||
        !Number.isFinite(kEffActive) ||
        kEffActive <= 0
      )
        return null;
      const rho = (kEffActive - 1) / kEffActive;
      const rhoDollars = rho / v.betaEff;
      const xMin = Math.min(0.4, Math.max(0.01, v.f * 0.8));
      const xMax = 1.0;
      const n = 48;
      const kPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const fVal = xMin + (i / n) * (xMax - xMin);
        kPts.push({ x: fVal, y: scale * fVal });
      }
      const critLine: CurvePoint[] = [
        { x: xMin, y: 1 },
        { x: xMax, y: 1 },
      ];
      const promptLine: CurvePoint[] = [
        { x: xMin, y: kPromptCrit },
        { x: xMax, y: kPromptCrit },
      ];
      const yVals = [...kPts.map((p) => p.y), 1, kPromptCrit];
      const yMin = Math.max(0, Math.min(...yVals) * 0.9);
      const yMax = Math.max(...yVals) * 1.08 + 0.05;
      if (!Number.isFinite(yMin) || !Number.isFinite(yMax) || yMax <= yMin)
        return null;
      const regime =
        kEffActive >= kPromptCrit
          ? "prompt-critical or prompt-supercritical"
          : kEffActive > 1
            ? "delayed-supercritical"
            : kEffActive < 1
              ? "subcritical"
              : "critical";
      const markers: CurveMarker[] = [
        {
          label: `Active f = ${fmt(v.f)} (keff = ${fmt(kEffActive)})`,
          x: v.f,
          y: kEffActive,
          tone: "accent",
        },
      ];
      const fCrit = 1 / scale;
      if (fCrit >= xMin && fCrit <= xMax) {
        markers.push({
          label: `Critical f = ${fmt(fCrit)} (keff = 1)`,
          x: fCrit,
          y: 1,
          tone: "secondary",
        });
      }
      const idxs = sampleIndices(kPts.length);
      return {
        title: "Six-factor keff vs. thermal utilization f",
        caption: `Lumped six-factor keff sweeps linearly with thermal utilization f; active state is ${regime} with reactivity ρ = ${fmt(rhoDollars)} dollars (${fmt(rho * 1e5)} pcm at βeff = ${fmt(v.betaEff)}). Synthetic zero-dimensional teaching bookkeeping only.`,
        xLabel: "Thermal utilization f",
        yLabel: "Effective multiplication factor keff",
        xMin,
        xMax,
        yMin,
        yMax,
        series: [
          {
            label: "Effective multiplication keff(f)",
            tone: "primary",
            style: "solid",
            points: kPts,
          },
          {
            label: "Critical line (keff = 1.0)",
            tone: "secondary",
            style: "dashed",
            points: critLine,
          },
          {
            label: `Prompt-critical ceiling (1/(1−βeff) = ${fmt(kPromptCrit)})`,
            tone: "tertiary",
            style: "dotted",
            points: promptLine,
          },
        ],
        markers,
        tableHeaders: ["Thermal utilization f", "keff", "Reactivity ρ ($)"],
        tableRows: idxs.map((idx) => {
          const kf = kPts[idx].y;
          const rDol = (kf - 1) / kf / v.betaEff;
          return [fmt(kPts[idx].x), fmt(kf), fmt(rDol)];
        }),
      };
    }

    case "habitat-ledger": {
      if (
        v.ppfd < 0 ||
        v.photoperiod < 0 ||
        v.photoperiod > 24 ||
        v.lighting < 0 ||
        v.other < 0 ||
        v.demand < 0 ||
        v.recovered < 0 ||
        v.recovered > v.demand ||
        v.reservoir < 0
      )
        return null;
      const n = 48;
      const dliPts: CurvePoint[] = [];
      const energyPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const h = (i / n) * 24;
        const dli = (v.ppfd * h * 3600) / 1e6;
        const energy = (v.lighting * h + v.other * 24) / 1000;
        dliPts.push({ x: h, y: dli });
        energyPts.push({ x: h, y: energy });
      }
      const dliActive = (v.ppfd * v.photoperiod * 3600) / 1e6;
      const lightingEnergy = (v.lighting * v.photoperiod) / 1000;
      const otherEnergy = (v.other * 24) / 1000;
      const totalEnergy = lightingEnergy + otherEnergy;
      const makeup = v.demand - v.recovered;
      const maxDli = dliPts[dliPts.length - 1].y;
      const maxE = energyPts[energyPts.length - 1].y;
      const yMax = Math.max(1, maxDli, maxE) * 1.1;
      if (
        !Number.isFinite(maxDli) ||
        !Number.isFinite(maxE) ||
        !Number.isFinite(yMax)
      )
        return null;
      const idxs = sampleIndices(dliPts.length);
      return {
        title: "Habitat daily light integral & electrical load vs. photoperiod",
        caption: `Extending photoperiod raises DLI and lighting demand above continuous base load (${fmt(otherEnergy)} kWh/day); active schedule uses ${fmt(totalEnergy)} kWh/day (${fmt(lightingEnergy)} lighting + ${fmt(otherEnergy)} continuous) and requires ${fmt(makeup)} L/day water makeup.`,
        xLabel: "Photoperiod h (h/day)",
        yLabel: "DLI (mol/m²/day) & energy (kWh/day)",
        xMin: 0,
        xMax: 24,
        yMin: 0,
        yMax,
        series: [
          {
            label: "Daily light integral DLI (mol/m²/day)",
            tone: "primary",
            style: "solid",
            points: dliPts,
          },
          {
            label: "Total electrical energy E(h) (kWh/day)",
            tone: "secondary",
            style: "dashed",
            points: energyPts,
          },
        ],
        markers: [
          {
            label: `Active photoperiod = ${fmt(v.photoperiod)} h/day (DLI = ${fmt(dliActive)})`,
            x: v.photoperiod,
            y: dliActive,
            tone: "accent",
          },
        ],
        tableHeaders: [
          "Photoperiod (h/day)",
          "DLI (mol/m²/day)",
          "Total energy (kWh/day)",
        ],
        tableRows: idxs.map((idx) => [
          fmt(dliPts[idx].x),
          fmt(dliPts[idx].y),
          fmt(energyPts[idx].y),
        ]),
      };
    }

    case "habitat-outage": {
      if (v.load < 0 || v.hours < 0 || v.power < 0 || v.energy < 0) return null;
      const xMax = Math.max(v.hours * 1.35, 1);
      const n = 48;
      const demandPts: CurvePoint[] = [];
      const deliveredPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const t = (i / n) * xMax;
        const req = v.load * t;
        const deliv = Math.min(v.energy, req, v.power * t);
        demandPts.push({ x: t, y: req });
        deliveredPts.push({ x: t, y: deliv });
      }
      const ceilingPts: CurvePoint[] = [
        { x: 0, y: v.energy },
        { x: xMax, y: v.energy },
      ];
      const maxDemand = demandPts[demandPts.length - 1].y;
      const yMax = Math.max(1, maxDemand, v.energy) * 1.1;
      if (!Number.isFinite(xMax) || !Number.isFinite(yMax)) return null;
      const demandActive = v.load * v.hours;
      const deliveredActive = Math.min(
        v.energy,
        demandActive,
        v.power * v.hours,
      );
      const unservedActive = Math.max(0, demandActive - deliveredActive);
      const powerCapAtHours = v.power * v.hours;
      let regimeCaption: string;
      if (unservedActive <= 1e-12 * Math.max(1, demandActive)) {
        regimeCaption = `Fully served regime: backup power and usable storage cover all ${fmt(demandActive)} kWh required across ${fmt(v.hours)} h, retaining ${fmt(Math.max(0, v.energy - deliveredActive))} kWh reserve.`;
      } else if (v.power < v.load && powerCapAtHours <= v.energy) {
        regimeCaption = `Power-limited regime: backup power limit (${fmt(v.power)} kW < ${fmt(v.load)} kW load) caps delivery at ${fmt(deliveredActive)} kWh, leaving ${fmt(unservedActive)} kWh unserved while ${fmt(Math.max(0, v.energy - deliveredActive))} kWh remains stored.`;
      } else if (v.power < v.load) {
        regimeCaption = `Power- and energy-limited regime: both the ${fmt(v.power)} kW power cap and ${fmt(v.energy)} kWh usable storage ceiling limit delivery to ${fmt(deliveredActive)} kWh (${fmt(unservedActive)} kWh unserved).`;
      } else {
        regimeCaption = `Energy-limited regime: usable storage (${fmt(v.energy)} kWh) depletes before the ${fmt(v.hours)} h outage ends, leaving ${fmt(unservedActive)} kWh unserved.`;
      }
      const idxs = sampleIndices(demandPts.length);
      return {
        title: "Backup outage energy delivery vs. outage duration",
        caption: regimeCaption,
        xLabel: "Outage duration t (h)",
        yLabel: "Cumulative electrical energy (kWh)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax,
        series: [
          {
            label: "Cumulative load demand (kWh)",
            tone: "primary",
            style: "solid",
            points: demandPts,
          },
          {
            label: "Deliverable backup energy (kWh)",
            tone: "secondary",
            style: "dashed",
            points: deliveredPts,
          },
          {
            label: "Usable stored energy ceiling (kWh)",
            tone: "tertiary",
            style: "dotted",
            points: ceilingPts,
          },
        ],
        markers: [
          {
            label: `Active outage t = ${fmt(v.hours)} h (delivered ${fmt(deliveredActive)} kWh)`,
            x: v.hours,
            y: deliveredActive,
            tone: "accent",
          },
        ],
        tableHeaders: [
          "Duration t (h)",
          "Demand (kWh)",
          "Delivered (kWh)",
          "Unserved (kWh)",
        ],
        tableRows: idxs.map((idx) => [
          fmt(demandPts[idx].x),
          fmt(demandPts[idx].y),
          fmt(deliveredPts[idx].y),
          fmt(Math.max(0, demandPts[idx].y - deliveredPts[idx].y)),
        ]),
      };
    }

    case "water-storage-interval": {
      if (
        v.opening < 0 ||
        v.local < 0 ||
        v.recovery < 0 ||
        v.demand < 0 ||
        v.capacity < 0 ||
        v.opening > v.capacity
      )
        return null;
      const available = v.opening + v.local + v.recovery;
      const xMax = Math.max(available * 1.35, v.demand * 1.35, 1);
      const n = 48;
      const closingPts: CurvePoint[] = [];
      const shortfallPts: CurvePoint[] = [];
      const deliveredPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const d = (i / n) * xMax;
        closingPts.push({
          x: d,
          y: Math.min(v.capacity, Math.max(0, available - d)),
        });
        shortfallPts.push({ x: d, y: Math.max(0, d - available) });
        deliveredPts.push({ x: d, y: Math.min(available, d) });
      }
      const closingActive = Math.min(
        v.capacity,
        Math.max(0, available - v.demand),
      );
      const deliveredActive = Math.min(available, v.demand);
      const shortfallActive = Math.max(0, v.demand - available);
      const overflowActive = Math.max(
        0,
        available - deliveredActive - closingActive,
      );
      const yMax =
        Math.max(
          1,
          available,
          v.capacity,
          shortfallPts[shortfallPts.length - 1].y,
        ) * 1.1;
      if (
        !Number.isFinite(available) ||
        !Number.isFinite(xMax) ||
        !Number.isFinite(yMax)
      )
        return null;
      const idxs = sampleIndices(closingPts.length);
      return {
        title: "Interval water storage balance vs. requested withdrawal",
        caption: `Total available water is ${fmt(available)} L against ${fmt(v.capacity)} L storage capacity; active withdrawal delivers ${fmt(deliveredActive)} L with ${fmt(closingActive)} L closing stock, ${fmt(shortfallActive)} L shortfall, and ${fmt(overflowActive)} L overflow.`,
        xLabel: "Requested withdrawal d (L)",
        yLabel: "Water volume (L)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax,
        series: [
          {
            label: "Closing stock (L)",
            tone: "primary",
            style: "solid",
            points: closingPts,
          },
          {
            label: "Unmet withdrawal shortfall (L)",
            tone: "secondary",
            style: "dashed",
            points: shortfallPts,
          },
          {
            label: "Delivered withdrawal (L)",
            tone: "tertiary",
            style: "dotted",
            points: deliveredPts,
          },
        ],
        markers: [
          {
            label: `Active demand = ${fmt(v.demand)} L (closing ${fmt(closingActive)} L)`,
            x: v.demand,
            y: closingActive,
            tone: "accent",
          },
          {
            label: `Available supply = ${fmt(available)} L`,
            x: available,
            tone: "secondary",
          },
        ],
        tableHeaders: [
          "Demand d (L)",
          "Closing stock (L)",
          "Shortfall (L)",
          "Delivered (L)",
        ],
        tableRows: idxs.map((idx) => [
          fmt(closingPts[idx].x),
          fmt(closingPts[idx].y),
          fmt(shortfallPts[idx].y),
          fmt(deliveredPts[idx].y),
        ]),
      };
    }

    case "storage-vs-generation-dispatch": {
      if (
        v.opening < 0 ||
        v.capacity < 0 ||
        v.opening > v.capacity ||
        v.gen1 < 0 ||
        v.load1 < 0 ||
        v.gen2 < 0 ||
        v.load2 < 0 ||
        v.inertEnergy < 0 ||
        v.inertStart < 0 ||
        v.inertDuration <= 0 ||
        v.inertStart + v.inertDuration > 480 ||
        v.zoneStart < 0 ||
        v.zoneDuration <= 0 ||
        v.zoneStart + v.zoneDuration > 480
      )
        return null;
      const net1 = v.opening + v.gen1 - v.load1;
      const carry1 = Math.min(v.capacity, Math.max(0, net1));
      const spill1 = Math.max(0, net1 - v.capacity);
      const rawUnmet1 = Math.max(0, -net1);
      const unmet1 = rawUnmet1 <= 1e-12 * v.load1 ? 0 : rawUnmet1;

      const net2 = carry1 + v.gen2 - v.load2;
      const carry2 = Math.min(v.capacity, Math.max(0, net2));
      const spill2 = Math.max(0, net2 - v.capacity);
      const rawUnmet2 = Math.max(0, -net2);
      const unmet2 = rawUnmet2 <= 1e-12 * v.load2 ? 0 : rawUnmet2;
      const cumUnmet2 = unmet1 + unmet2;

      const yMax =
        Math.max(1, v.capacity, v.opening, carry1, carry2, cumUnmet2) * 1.15;
      if (
        !Number.isFinite(net1) ||
        !Number.isFinite(net2) ||
        !Number.isFinite(yMax)
      )
        return null;

      const inertEnd = v.inertStart + v.inertDuration;
      const zoneEnd = v.zoneStart + v.zoneDuration;
      const overlap = Math.max(
        0,
        Math.min(inertEnd, zoneEnd) - Math.max(v.inertStart, v.zoneStart),
      );
      const custody = input.custodySequence ?? "pending-human-review";
      const custodyComplete = custody === "acquire-release-human-review";
      const spillFit =
        spill1 - v.inertEnergy >= -1e-12 * Math.max(1, spill1, v.inertEnergy);
      const admissible = custodyComplete && spillFit && overlap === 0;
      const custodyNote = custodyComplete
        ? "Custody sequence (acquire → release → human review) is complete for synthetic bookkeeping only"
        : "Custody sequence is incomplete (human review / prior release required)";
      const releaseNote = admissible
        ? "bookkeeping release checks pass"
        : "bookkeeping release stays blocked";

      const socPts: CurvePoint[] = [
        { x: 0, y: v.opening },
        { x: 1, y: carry1 },
        { x: 2, y: carry2 },
      ];
      const unmetPts: CurvePoint[] = [
        { x: 0, y: 0 },
        { x: 1, y: unmet1 },
        { x: 2, y: cumUnmet2 },
      ];
      const capPts: CurvePoint[] = [
        { x: 0, y: v.capacity },
        { x: 1, y: v.capacity },
        { x: 2, y: v.capacity },
      ];

      const tableRows: string[][] = [
        [fmt(0), fmt(v.opening), fmt(0), fmt(v.capacity)],
        [
          fmt(0.5),
          fmt((v.opening + carry1) / 2),
          fmt(unmet1 / 2),
          fmt(v.capacity),
        ],
        [fmt(1), fmt(carry1), fmt(unmet1), fmt(v.capacity)],
        [
          fmt(1.5),
          fmt((carry1 + carry2) / 2),
          fmt(unmet1 + unmet2 / 2),
          fmt(v.capacity),
        ],
        [fmt(2), fmt(carry2), fmt(cumUnmet2), fmt(v.capacity)],
      ];

      return {
        title: "Two-interval storage state of charge & cumulative unmet load",
        caption: `Interval 1 spill is ${fmt(spill1)} kWh vs ${fmt(v.inertEnergy)} kWh inert-task demand (Interval 2 spill ${fmt(spill2)} kWh); same-zone overlap is ${fmt(overlap)} min. ${custodyNote} — ${releaseNote} with zero physical actuation or safety certification.`,
        xLabel:
          "Interval checkpoint (0 = Opening, 1 = End Int 1, 2 = End Int 2)",
        yLabel: "Energy (kWh)",
        xMin: 0,
        xMax: 2,
        yMin: 0,
        yMax,
        series: [
          {
            label: "Storage state of charge (kWh)",
            tone: "primary",
            style: "solid",
            points: socPts,
          },
          {
            label: "Cumulative unmet load (kWh)",
            tone: "secondary",
            style: "dashed",
            points: unmetPts,
          },
          {
            label: "Storage capacity ceiling (kWh)",
            tone: "tertiary",
            style: "dotted",
            points: capPts,
          },
        ],
        markers: [
          {
            label: `End Int 1: SoC ${fmt(carry1)} kWh (spill ${fmt(spill1)} kWh)`,
            x: 1,
            y: carry1,
            tone: "accent",
          },
          {
            label: `End Int 2: SoC ${fmt(carry2)} kWh (cum. unmet ${fmt(cumUnmet2)} kWh)`,
            x: 2,
            y: carry2,
            tone: "secondary",
          },
        ],
        tableHeaders: [
          "Interval index",
          "Storage SoC (kWh)",
          "Cumulative unmet (kWh)",
          "Capacity ceiling (kWh)",
        ],
        tableRows,
      };
    }

    case "bateman-decay-counting": {
      if (
        v.parentActivity <= 0 ||
        v.parentHalfLife <= 0 ||
        v.daughterHalfLife <= 0 ||
        v.elapsedTime < 0 ||
        v.countTime <= 0 ||
        v.efficiency <= 0 ||
        v.efficiency > 1
      )
        return null;
      const l1 = Math.LN2 / v.parentHalfLife;
      const l2 = Math.LN2 / v.daughterHalfLife;
      const tMax = Math.max(
        6 * v.parentHalfLife,
        6 * v.daughterHalfLife,
        v.elapsedTime * 1.5,
        1,
      );
      const n = 60;
      const parentPts: CurvePoint[] = [];
      const daughterPts: CurvePoint[] = [];
      const totalPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const x = (i / n) * tMax;
        const a1 = v.parentActivity * Math.exp(-l1 * x);
        const a2 =
          Math.abs(l2 - l1) <= 1e-8 * Math.max(l1, l2)
            ? v.parentActivity * l1 * x * Math.exp(-l1 * x)
            : ((v.parentActivity * l2) / (l2 - l1)) *
              (Math.exp(-l1 * x) - Math.exp(-l2 * x));
        parentPts.push({ x, y: a1 });
        daughterPts.push({ x, y: a2 });
        totalPts.push({ x, y: a1 + a2 });
      }
      const a1Now = v.parentActivity * Math.exp(-l1 * v.elapsedTime);
      const a2Now =
        Math.abs(l2 - l1) <= 1e-8 * Math.max(l1, l2)
          ? v.parentActivity *
            l1 *
            v.elapsedTime *
            Math.exp(-l1 * v.elapsedTime)
          : ((v.parentActivity * l2) / (l2 - l1)) *
            (Math.exp(-l1 * v.elapsedTime) - Math.exp(-l2 * v.elapsedTime));
      const yMax =
        Math.max(v.parentActivity, ...totalPts.map((pt) => pt.y)) * 1.06;
      const idxs = sampleIndices(parentPts.length);
      return {
        title: "Synthetic two-member Bateman chain",
        caption:
          "Parent decay, in-grown daughter activity and total activity for a closed A → B → stable chain; the marker locates the counting window start.",
        xLabel: "Time t (h)",
        yLabel: "Activity (Bq)",
        xMin: 0,
        xMax: tMax,
        yMin: 0,
        yMax,
        series: [
          {
            label: "Parent A₁(t)",
            tone: "primary",
            style: "solid",
            points: parentPts,
          },
          {
            label: "Daughter A₂(t)",
            tone: "secondary",
            style: "solid",
            points: daughterPts,
          },
          {
            label: "Total A₁ + A₂",
            tone: "tertiary",
            style: "dashed",
            points: totalPts,
          },
        ],
        markers: [
          {
            label: `Window start t = ${fmt(v.elapsedTime)} h`,
            x: v.elapsedTime,
            y: a1Now + a2Now,
            tone: "accent",
          },
        ],
        tableHeaders: [
          "Time t (h)",
          "Parent A₁ (Bq)",
          "Daughter A₂ (Bq)",
          "Total (Bq)",
        ],
        tableRows: idxs.map((idx) => [
          fmt(parentPts[idx].x),
          fmt(parentPts[idx].y),
          fmt(daughterPts[idx].y),
          fmt(totalPts[idx].y),
        ]),
      };
    }
    case "one-group-inhour-prompt-jump": {
      const rhoNow = v.rhoPcm * 1e-5;
      if (
        rhoNow <= 0 ||
        v.betaEff <= 0 ||
        rhoNow >= v.betaEff ||
        v.lambda <= 0 ||
        v.promptGenTime <= 0
      )
        return null;
      const betaPcm = v.betaEff * 1e5;
      const xMin = Math.min(1, v.rhoPcm * 0.9);
      const xMax = Math.max(betaPcm * 0.999, v.rhoPcm * 1.001);
      const n = 80;
      const periodPts: CurvePoint[] = [];
      const logPts: CurvePoint[] = [];
      const solvePeriod = (rhoPcm: number) => {
        const rho = rhoPcm * 1e-5;
        const a = v.promptGenTime;
        const b = v.lambda * a + v.betaEff - rho;
        const c = -rho * v.lambda;
        const omega = (-b + Math.sqrt(b * b - 4 * a * c)) / (2 * a);
        return omega > 0 ? 1 / omega : NaN;
      };
      for (let i = 0; i <= n; i += 1) {
        const x = xMin + (i / n) * (xMax - xMin);
        const y = solvePeriod(x);
        if (!Number.isFinite(y) || y <= 0) continue;
        periodPts.push({ x, y });
        logPts.push({ x, y: Math.log10(y) });
      }
      if (logPts.length < 2) return null;
      const pNow = solvePeriod(v.rhoPcm);
      const jumpNow = v.betaEff / (v.betaEff - rhoNow);
      const logNow = Math.log10(pNow);
      const yMin = Math.min(...logPts.map((pt) => pt.y), logNow) - 0.15;
      const yMax = Math.max(...logPts.map((pt) => pt.y), logNow) + 0.15;
      const idxs = sampleIndices(periodPts.length);
      return {
        title: "One-group inhour period vs reactivity",
        caption:
          "Asymptotic stable period from the one-delayed-group inhour equation on a base-10 logarithmic axis, so the full positive sub-prompt range remains visible; the marker locates the active reactivity.",
        xLabel: "Reactivity ρ (pcm)",
        yLabel: "log₁₀(T / s)",
        xMin,
        xMax,
        yMin,
        yMax,
        series: [
          {
            label: "log₁₀ stable period",
            tone: "primary",
            style: "solid",
            points: logPts,
          },
        ],
        markers: [
          {
            label: `Active ρ = ${fmt(v.rhoPcm)} pcm (T ≈ ${fmt(pNow)} s, PJ ≈ ${fmt(jumpNow)})`,
            x: v.rhoPcm,
            y: logNow,
            tone: "accent",
          },
        ],
        tableHeaders: [
          "Reactivity ρ (pcm)",
          "Stable period T (s)",
          "Prompt jump PJ",
        ],
        tableRows: idxs.map((idx) => [
          fmt(periodPts[idx].x),
          fmt(periodPts[idx].y),
          fmt(v.betaEff / (v.betaEff - periodPts[idx].x * 1e-5)),
        ]),
      };
    }
    case "counting-statistics-mda": {
      if (
        v.grossCounts < 0 ||
        v.grossTime <= 0 ||
        v.backgroundCounts < 0 ||
        v.backgroundTime <= 0 ||
        v.efficiency <= 0 ||
        v.efficiency > 1 ||
        v.emissionProbability <= 0 ||
        v.emissionProbability > 1
      )
        return null;
      const tau = v.deadTimeUs * 1e-6;
      const correctedBackground = (counts: number) => {
        const observed = counts / v.backgroundTime;
        if (observed * tau >= 1) return NaN;
        return observed / (1 - observed * tau);
      };
      const nbMax = Math.max(v.backgroundCounts * 2.2, 100);
      const n = 60;
      const lcPts: CurvePoint[] = [];
      const ldPts: CurvePoint[] = [];
      const pairedVariance = (counts: number) =>
        correctedBackground(counts) *
        v.grossTime *
        (1 + v.grossTime / v.backgroundTime);
      for (let i = 0; i <= n; i += 1) {
        const x = (i / n) * nbMax;
        const variance = pairedVariance(x);
        if (!Number.isFinite(variance)) continue;
        lcPts.push({ x, y: 1.645 * Math.sqrt(variance) });
        ldPts.push({ x, y: 2.71 + 3.29 * Math.sqrt(variance) });
      }
      if (lcPts.length < 2) return null;
      const lcNow = 1.645 * Math.sqrt(pairedVariance(v.backgroundCounts));
      const ldNow = 2.71 + 3.29 * Math.sqrt(pairedVariance(v.backgroundCounts));
      const yMax = Math.max(...ldPts.map((pt) => pt.y)) * 1.06;
      const idxs = sampleIndices(lcPts.length);
      return {
        title: "Currie Lc and Ld counts vs blank counts",
        caption:
          "Paired-time Currie decision limit Lc and detection limit Ld as functions of acquired blank counts, using V = μb(1 + tg/tb) and separate non-paralyzable corrections for gross and background rates; the marker shows the active background count.",
        xLabel: "Background counts Nb",
        yLabel: "Limit in counts",
        xMin: 0,
        xMax: nbMax,
        yMin: 0,
        yMax,
        series: [
          {
            label: "Decision limit Lc",
            tone: "secondary",
            style: "dashed",
            points: lcPts,
          },
          {
            label: "Detection limit Ld",
            tone: "primary",
            style: "solid",
            points: ldPts,
          },
        ],
        markers: [
          {
            label: `Active Nb = ${fmt(v.backgroundCounts)} (Lc ≈ ${fmt(lcNow)}, Ld ≈ ${fmt(ldNow)} counts)`,
            x: v.backgroundCounts,
            y: ldNow,
            tone: "accent",
          },
        ],
        tableHeaders: ["Background counts Nb", "Lc (counts)", "Ld (counts)"],
        tableRows: idxs.map((idx) => [
          fmt(lcPts[idx].x),
          fmt(lcPts[idx].y),
          fmt(ldPts[idx].y),
        ]),
      };
    }
    case "dnbr-quality-margin": {
      if (
        v.qChf0 <= 0 ||
        v.massFlux <= 0 ||
        v.refMassFlux <= 0 ||
        v.massFlow <= 0 ||
        v.hFg <= 0 ||
        v.powerAtZ <= 0 ||
        v.qLocal <= 0 ||
        v.ftong < 1 ||
        v.screen <= 0
      )
        return null;
      const fluxRatio = Math.pow(v.massFlux / v.refMassFlux, 0.35);
      const xeNow = v.qualityIn + v.powerAtZ / (v.massFlow * v.hFg);
      const xMin = Math.max(-1, v.qualityIn - 0.15);
      const xMax = Math.min(1, Math.max(v.qualityIn + 0.55, xeNow + 0.05));
      const n = 60;
      const dnbrPts: CurvePoint[] = [];
      const dnbrAt = (xe: number) =>
        (v.qChf0 * (1 - v.cx * xe) * fluxRatio) / (v.ftong * v.qLocal);
      for (let i = 0; i <= n; i += 1) {
        const xe = xMin + (i / n) * (xMax - xMin);
        if (1 - v.cx * xe <= 0) continue;
        dnbrPts.push({ x: xe, y: dnbrAt(xe) });
      }
      if (dnbrPts.length < 2 || 1 - v.cx * xeNow <= 0) return null;
      const dnbrNow = dnbrAt(xeNow);
      const minPt = dnbrPts.reduce((a, b) => (b.y < a.y ? b : a));
      const yMax =
        Math.max(...dnbrPts.map((pt) => pt.y), dnbrNow, v.screen) * 1.1;
      const idxs = sampleIndices(dnbrPts.length);
      return {
        title: "Synthetic DNBR vs equilibrium quality",
        caption:
          "Local quality-dependent CHF proxy divided by the user-supplied local heat flux; the sweep varies equilibrium quality at fixed mass flux and Tong factor. No axial position or cosine profile is inferred.",
        xLabel: "Equilibrium quality xe",
        yLabel: "DNBR",
        xMin,
        xMax,
        yMin: 0,
        yMax,
        series: [
          {
            label: "Local DNBR(xe)",
            tone: "primary",
            style: "solid",
            points: dnbrPts,
          },
          {
            label: `Screening bound ${fmt(v.screen)}`,
            tone: "tertiary",
            style: "dashed",
            points: [
              { x: xMin, y: v.screen },
              { x: xMax, y: v.screen },
            ],
          },
        ],
        markers: [
          {
            label: `Active xe = ${fmt(xeNow)} (DNBR ≈ ${fmt(dnbrNow)})`,
            x: xeNow,
            y: dnbrNow,
            tone: "accent",
          },
          {
            label: `Minimum DNBR ≈ ${fmt(minPt.y)} at xe = ${fmt(minPt.x)}`,
            x: minPt.x,
            y: minPt.y,
            tone: "secondary",
          },
        ],
        tableHeaders: ["Equilibrium quality xe", "DNBR(xe)", "Screening bound"],
        tableRows: idxs.map((idx) => [
          fmt(dnbrPts[idx].x),
          fmt(dnbrPts[idx].y),
          fmt(v.screen),
        ]),
      };
    }
    case "natural-circulation-margin": {
      if (
        v.decayPower <= 0 ||
        v.dz <= 0 ||
        v.rLoop <= 0 ||
        v.rho0 <= 0 ||
        v.beta <= 0 ||
        v.cp <= 0 ||
        v.gravity <= 0 ||
        v.tSat <= v.tCold
      )
        return null;
      const flowAt = (qMw: number) =>
        Math.cbrt(
          (2 * v.rho0 * v.rho0 * v.beta * v.gravity * qMw * 1e6 * v.dz) /
            (v.cp * v.rLoop),
        );
      const dTAt = (qMw: number) =>
        qMw <= 0 ? 0 : (qMw * 1e6) / (flowAt(qMw) * v.cp);
      const dTNow = dTAt(v.decayPower);
      const allowedRise = v.tSat - v.tCold;
      const qMax = v.decayPower * Math.pow(allowedRise / dTNow, 1.5);
      const xMax = Math.max(2 * v.decayPower, 1.1 * qMax);
      const n = 60;
      const flowPts: CurvePoint[] = [];
      const tempPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const x = (i / n) * xMax;
        flowPts.push({ x, y: flowAt(x) });
        tempPts.push({ x, y: dTAt(x) });
      }
      const yMax = Math.max(...flowPts.map((pt) => pt.y)) * 1.08;
      const idxs = sampleIndices(flowPts.length);
      return {
        title: "Natural-circulation mass flow vs decay power",
        caption:
          "One-third power scaling of passive loop mass flow with decay heat; the marker locates the active decay power and dashed marker the zero-subcooling capacity.",
        xLabel: "Decay power Q̇ (MW)",
        yLabel: "Loop mass flow ṁ (kg/s)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax,
        series: [
          {
            label: "Loop mass flow ṁ(Q̇)",
            tone: "primary",
            style: "solid",
            points: flowPts,
          },
        ],
        markers: [
          {
            label: `Active Q̇ = ${fmt(v.decayPower)} MW (ṁ ≈ ${fmt(flowAt(v.decayPower))} kg/s, ΔT ≈ ${fmt(dTNow)} K)`,
            x: v.decayPower,
            y: flowAt(v.decayPower),
            tone: "accent",
          },
          {
            label: `Zero-subcooling Q̇max ≈ ${fmt(qMax)} MW`,
            x: qMax,
            y: flowAt(qMax),
            tone: "secondary",
          },
        ],
        tableHeaders: [
          "Decay power Q̇ (MW)",
          "Mass flow ṁ (kg/s)",
          "Temperature rise ΔT (K)",
        ],
        tableRows: idxs.map((idx) => [
          fmt(flowPts[idx].x),
          fmt(flowPts[idx].y),
          fmt(tempPts[idx].y),
        ]),
      };
    }

    case "decay-heat-shutdown-budget": {
      if (
        v.thermalPower <= 0 ||
        v.shutdownFraction <= 0 ||
        v.shutdownFraction > 1 ||
        v.tauHours <= 0 ||
        v.elapsedHours < 0 ||
        v.thresholdMw <= 0
      )
        return null;
      const initial = v.thermalPower * v.shutdownFraction;
      if (v.thresholdMw >= initial) return null;
      const tThreshold = v.tauHours * Math.log(initial / v.thresholdMw);
      const xMax = Math.max(
        v.elapsedHours * 1.2,
        tThreshold * 1.05,
        v.tauHours * 0.5,
      );
      const n = 60;
      const decayPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const t = (i / n) * xMax;
        decayPts.push({ x: t, y: initial * Math.exp(-t / v.tauHours) });
      }
      const thresholdLine: CurvePoint[] = [
        { x: 0, y: v.thresholdMw },
        { x: xMax, y: v.thresholdMw },
      ];
      const activeQ = initial * Math.exp(-v.elapsedHours / v.tauHours);
      const idxs = sampleIndices(decayPts.length);
      return {
        title: "Single-exponential decay-heat screening budget",
        caption:
          "Decay power falls from the shutdown value toward a declared heat-removal screening threshold; the shaded marker is the selected elapsed time. This surrogate omits multi-timescale fission-product chains.",
        xLabel: "Time after shutdown t (h)",
        yLabel: "Decay heat Q(t) (MW)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax: initial * 1.05,
        series: [
          {
            label: "Decay heat Q₀f₀e^(−t/τ)",
            tone: "primary",
            style: "solid",
            points: decayPts,
          },
          {
            label: "Declared screening threshold",
            tone: "secondary",
            style: "dashed",
            points: thresholdLine,
          },
        ],
        markers: [
          {
            label: `Active t = ${fmt(v.elapsedHours)} h (Q = ${fmt(activeQ)} MW)`,
            x: v.elapsedHours,
            y: activeQ,
            tone: "accent",
          },
          {
            label: `Threshold time t = ${fmt(tThreshold)} h`,
            x: tThreshold,
            y: v.thresholdMw,
            tone: "tertiary",
          },
        ],
        tableHeaders: ["Time t (h)", "Decay heat Q(t) (MW)"],
        tableRows: idxs.map((idx) => [
          fmt(decayPts[idx].x),
          fmt(decayPts[idx].y),
        ]),
      };
    }

    case "activation-saturation-activity": {
      if (
        v.targetAtomsE24 <= 0 ||
        v.crossSectionB <= 0 ||
        v.flux <= 0 ||
        v.halfLifeH <= 0 ||
        v.irradiationH < 0 ||
        v.coolingH < 0
      )
        return null;
      const production = v.targetAtomsE24 * v.crossSectionB * v.flux;
      if (!Number.isFinite(production)) return null;
      const lambda = Math.LN2 / v.halfLifeH;
      const saturation = production / 1e12;
      const xMax = Math.max(
        v.irradiationH + v.coolingH * 1.2,
        v.irradiationH + 2 * v.halfLifeH,
        1e-9,
      );
      const n = 60;
      const actPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const t = (i / n) * xMax;
        const y =
          t <= v.irradiationH
            ? production * (1 - Math.exp(-lambda * t))
            : production *
              (1 - Math.exp(-lambda * v.irradiationH)) *
              Math.exp(-lambda * (t - v.irradiationH));
        actPts.push({ x: t, y: y / 1e12 });
      }
      const satLine: CurvePoint[] = [
        { x: 0, y: saturation },
        { x: xMax, y: saturation },
      ];
      const activeTime = v.irradiationH + v.coolingH;
      const activeActivity =
        (production *
          (1 - Math.exp(-lambda * v.irradiationH)) *
          Math.exp(-lambda * v.coolingH)) /
        1e12;
      const idxs = sampleIndices(actPts.length);
      return {
        title: "Single-product activation build-up and cooling",
        caption: `Activity builds toward saturation during irradiation, then decays after end of irradiation; selected cooling time gives ${fmt(activeActivity)} TBq. Constant flux, one product and no burn-up are assumed.`,
        xLabel: "Elapsed time from start of irradiation t (h)",
        yLabel: "Activity A(t) (TBq)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax: saturation * 1.05,
        series: [
          {
            label: "Activation/cooling activity",
            tone: "primary",
            style: "solid",
            points: actPts,
          },
          {
            label: "Saturation activity Asat",
            tone: "secondary",
            style: "dashed",
            points: satLine,
          },
        ],
        markers: [
          {
            label: `End of irradiation t = ${fmt(v.irradiationH)} h`,
            x: v.irradiationH,
            y: (production * (1 - Math.exp(-lambda * v.irradiationH))) / 1e12,
            tone: "secondary",
          },
          {
            label: `Active cooling t = ${fmt(activeTime)} h`,
            x: activeTime,
            y: activeActivity,
            tone: "accent",
          },
        ],
        tableHeaders: ["Time t (h)", "Activity A(t) (TBq)"],
        tableRows: idxs.map((idx) => [fmt(actPts[idx].x), fmt(actPts[idx].y)]),
      };
    }

    case "fuel-pin-radial-conduction": {
      if (
        v.linearPower <= 0 ||
        v.fuelRadiusMm <= 0 ||
        v.conductivity <= 0 ||
        v.screeningLimitC <= 0
      )
        return null;
      const qPrimeWm = v.linearPower * 1e3;
      const deltaT = qPrimeWm / (4 * Math.PI * v.conductivity);
      const centerline = v.surfaceTempC + deltaT;
      const xMax = v.fuelRadiusMm;
      const n = 48;
      const tempPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const rMm = (i / n) * xMax;
        const frac = rMm / v.fuelRadiusMm;
        tempPts.push({
          x: rMm,
          y: v.surfaceTempC + deltaT * (1 - frac * frac),
        });
      }
      const limitLine: CurvePoint[] = [
        { x: 0, y: v.screeningLimitC },
        { x: xMax, y: v.screeningLimitC },
      ];
      const yLow = Math.min(v.surfaceTempC, centerline, v.screeningLimitC);
      const yHigh = Math.max(v.surfaceTempC, centerline, v.screeningLimitC);
      const idxs = sampleIndices(tempPts.length);
      return {
        title: "Radial fuel-pin temperature profile",
        caption: `Uniform-generation cylinder with constant conductivity: centerline ${fmt(centerline)} °C versus the declared ${fmt(v.screeningLimitC)} °C screening limit. No gap, cladding, cracking or temperature-dependent conductivity is modeled.`,
        xLabel: "Radial position r (mm)",
        yLabel: "Fuel temperature T(r) (°C)",
        xMin: 0,
        xMax,
        yMin: yLow - 50,
        yMax: yHigh + 50,
        series: [
          {
            label: "T(r) = Ts + ΔT₀(1 − r²/R²)",
            tone: "primary",
            style: "solid",
            points: tempPts,
          },
          {
            label: "Declared centerline screening limit",
            tone: "secondary",
            style: "dashed",
            points: limitLine,
          },
        ],
        markers: [
          {
            label: `Centerline T₀ = ${fmt(centerline)} °C`,
            x: 0,
            y: centerline,
            tone: "accent",
          },
          {
            label: `Surface Ts = ${fmt(v.surfaceTempC)} °C`,
            x: v.fuelRadiusMm,
            y: v.surfaceTempC,
            tone: "tertiary",
          },
        ],
        tableHeaders: ["Radius r (mm)", "Temperature T(r) (°C)"],
        tableRows: idxs.map((idx) => [
          fmt(tempPts[idx].x),
          fmt(tempPts[idx].y),
        ]),
      };
    }

    case "multilayer-shield-transmission": {
      if (
        v.mu1 < 0 ||
        v.mu2 < 0 ||
        v.mu3 < 0 ||
        v.thickness1 < 0 ||
        v.thickness2 < 0 ||
        v.thickness3 < 0 ||
        v.initialRate < 0 ||
        v.buildup < 1
      )
        return null;
      const total = v.thickness1 + v.thickness2 + v.thickness3;
      if (total <= 0) return null;
      const maxRate = v.initialRate * v.buildup;
      if (!Number.isFinite(maxRate)) return null;
      const tauAt = (x: number) => {
        if (x <= v.thickness1) return v.mu1 * x;
        if (x <= v.thickness1 + v.thickness2) {
          return v.mu1 * v.thickness1 + v.mu2 * (x - v.thickness1);
        }
        return (
          v.mu1 * v.thickness1 +
          v.mu2 * v.thickness2 +
          v.mu3 * (x - v.thickness1 - v.thickness2)
        );
      };
      const totalTau = tauAt(total);
      if (!Number.isFinite(totalTau) || (totalTau === 0 && v.buildup !== 1))
        return null;
      const n = 60;
      const uncoll: CurvePoint[] = [];
      const adjusted: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const x = (i / n) * total;
        const raw = v.initialRate * Math.exp(-tauAt(x));
        uncoll.push({ x, y: raw });
        adjusted.push({ x, y: v.buildup * raw });
      }
      const outRate = v.initialRate * v.buildup * Math.exp(-totalTau);
      if (!Number.isFinite(outRate)) return null;
      const idxs = sampleIndices(uncoll.length);
      return {
        title: "Piecewise multilayer shield transmission",
        caption: `Three-slab narrow-beam stack with total optical depth ${fmt(totalTau)} and one declared buildup factor B = ${fmt(v.buildup)}. Interfaces occur at ${fmt(v.thickness1)} cm and ${fmt(v.thickness1 + v.thickness2)} cm.`,
        xLabel: "Depth into shield x (cm)",
        yLabel: "Synthetic rate (units/h)",
        xMin: 0,
        xMax: total,
        yMin: 0,
        yMax: Math.max(v.initialRate * v.buildup, 1) * 1.05,
        series: [
          {
            label: "Buildup-adjusted B·I₀e^(−τ(x))",
            tone: "primary",
            style: "solid",
            points: adjusted,
          },
          {
            label: "Uncollided I₀e^(−τ(x))",
            tone: "secondary",
            style: "dashed",
            points: uncoll,
          },
        ],
        markers: [
          {
            label: `Interface 1 x = ${fmt(v.thickness1)} cm`,
            x: v.thickness1,
            tone: "secondary",
          },
          {
            label: `Interface 2 x = ${fmt(v.thickness1 + v.thickness2)} cm`,
            x: v.thickness1 + v.thickness2,
            tone: "secondary",
          },
          {
            label: `Exit rate ${fmt(outRate)} units/h`,
            x: total,
            y: outRate,
            tone: "accent",
          },
        ],
        tableHeaders: [
          "Depth x (cm)",
          "Uncollided rate (units/h)",
          "Buildup-adjusted rate (units/h)",
        ],
        tableRows: idxs.map((idx) => [
          fmt(uncoll[idx].x),
          fmt(uncoll[idx].y),
          fmt(adjusted[idx].y),
        ]),
      };
    }

    case "planar-2link-kinematics-jacobian": {
      if (
        v.l1 <= 0 ||
        v.l2 <= 0 ||
        v.theta1Deg < -360 ||
        v.theta1Deg > 360 ||
        v.theta2Deg < -180 ||
        v.theta2Deg > 180
      )
        return null;
      const peakDet = v.l1 * v.l2;
      if (!Number.isFinite(peakDet) || peakDet <= 0) return null;
      const n = 60;
      const manipPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const deg = (i / n) * 180;
        const detAbs = peakDet * Math.abs(Math.sin((deg * Math.PI) / 180));
        manipPts.push({ x: deg, y: detAbs });
      }
      const absTheta2 = Math.abs(v.theta2Deg);
      const detActive =
        peakDet * Math.abs(Math.sin((absTheta2 * Math.PI) / 180));
      const idxs = sampleIndices(manipPts.length);
      return {
        title: "Planar 2-link manipulability |det(J)| vs. elbow angle",
        caption: `Jacobian determinant |det(J)| = L₁L₂|sin θ₂| peaks at θ₂ = 90° (${fmt(peakDet)} m²) and collapses to zero at the θ₂ = 0° (extended) and θ₂ = 180° (folded) singularities.`,
        xLabel: "Elbow angle magnitude |θ₂| (°)",
        yLabel: "Manipulability |det(J)| (m²)",
        xMin: 0,
        xMax: 180,
        yMin: 0,
        yMax: peakDet * 1.12,
        series: [
          {
            label: "Manipulability |det(J)| = L₁L₂|sin θ₂|",
            tone: "primary",
            style: "solid",
            points: manipPts,
          },
        ],
        markers: [
          {
            label: `Active |θ₂| = ${fmt(absTheta2)}° (|det J| = ${fmt(detActive)} m²)`,
            x: absTheta2,
            y: detActive,
            tone: "accent",
          },
          {
            label: "Extended singularity (θ₂ = 0°)",
            x: 0,
            y: 0,
            tone: "secondary",
          },
          {
            label: "Folded singularity (θ₂ = 180°)",
            x: 180,
            y: 0,
            tone: "secondary",
          },
        ],
        tableHeaders: ["Elbow |θ₂| (°)", "|det(J)| (m²)", "% of peak L₁L₂"],
        tableRows: idxs.map((idx) => [
          fmt(manipPts[idx].x),
          fmt(manipPts[idx].y),
          fmt((manipPts[idx].y / peakDet) * 100),
        ]),
      };
    }

    case "cache-amat-amdahl-roofline": {
      if (
        v.parallelFrac < 0 ||
        v.parallelFrac > 1 ||
        v.workers < 1 ||
        v.l1HitNs < 0 ||
        v.l1MissRate < 0 ||
        v.l1MissRate > 1 ||
        v.l2PenaltyNs < 0 ||
        v.l2MissRate < 0 ||
        v.l2MissRate > 1 ||
        v.dramPenaltyNs < 0 ||
        v.peakGflops <= 0 ||
        v.memBwGbs <= 0 ||
        v.intensity < 0
      )
        return null;
      const ridgeI = v.peakGflops / v.memBwGbs;
      const xMax = Math.max(3 * ridgeI, 1.5 * v.intensity, 1);
      if (!Number.isFinite(ridgeI) || !Number.isFinite(xMax) || xMax <= 0)
        return null;
      const n = 48;
      const xSamples = new Set<number>([0, xMax]);
      if (ridgeI > 0 && ridgeI < xMax) xSamples.add(ridgeI);
      for (let i = 1; i < n; i += 1) {
        xSamples.add((i / n) * xMax);
      }
      const xs = Array.from(xSamples).sort((a, b) => a - b);
      const roofPts: CurvePoint[] = xs.map((intens) => ({
        x: intens,
        y: Math.min(v.peakGflops, intens * v.memBwGbs),
      }));
      const ceilPts: CurvePoint[] = [
        { x: 0, y: v.peakGflops },
        { x: xMax, y: v.peakGflops },
      ];
      const attainable = Math.min(v.peakGflops, v.intensity * v.memBwGbs);
      const speedup = 1 / (1 - v.parallelFrac + v.parallelFrac / v.workers);
      const amat =
        v.l1HitNs +
        v.l1MissRate * (v.l2PenaltyNs + v.l2MissRate * v.dramPenaltyNs);
      const regime =
        v.intensity < ridgeI
          ? "memory-bandwidth-bound"
          : "compute-ceiling-bound";
      const idxs = sampleIndices(roofPts.length);
      return {
        title: "Roofline attainable throughput vs. arithmetic intensity",
        caption: `Operating point I = ${fmt(v.intensity)} FLOP/B is ${regime} relative to ridge point I* = ${fmt(ridgeI)} FLOP/B; paired Amdahl speedup S(${fmt(v.workers)}) = ${fmt(speedup)}× and AMAT = ${fmt(amat)} ns.`,
        xLabel: "Arithmetic intensity I (FLOP/B)",
        yLabel: "Attainable throughput (GFLOP/s)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax: v.peakGflops * 1.12,
        series: [
          {
            label: "Roofline min(Ppeak, I·Bmem)",
            tone: "primary",
            style: "solid",
            points: roofPts,
          },
          {
            label: `Peak compute ceiling Ppeak = ${fmt(v.peakGflops)} GFLOP/s`,
            tone: "secondary",
            style: "dashed",
            points: ceilPts,
          },
        ],
        markers: [
          {
            label: `Active I = ${fmt(v.intensity)} FLOP/B (${fmt(attainable)} GFLOP/s)`,
            x: v.intensity,
            y: attainable,
            tone: "accent",
          },
          {
            label: `Ridge point I* = ${fmt(ridgeI)} FLOP/B`,
            x: ridgeI,
            y: v.peakGflops,
            tone: "secondary",
          },
        ],
        tableHeaders: [
          "Intensity I (FLOP/B)",
          "Attainable (GFLOP/s)",
          "% of Ppeak",
        ],
        tableRows: idxs.map((idx) => [
          fmt(roofPts[idx].x),
          fmt(roofPts[idx].y),
          fmt((roofPts[idx].y / v.peakGflops) * 100),
        ]),
      };
    }

    case "lumped-biot-heat-exchanger": {
      if (
        v.h <= 0 ||
        v.lc <= 0 ||
        v.k <= 0 ||
        v.fo < 0 ||
        v.dt1 <= 0 ||
        v.dt2 <= 0 ||
        v.uCoeff <= 0 ||
        v.area <= 0
      )
        return null;
      const bi = (v.h * v.lc) / v.k;
      const xMax = Math.max(5, 2 * v.fo);
      if (!Number.isFinite(bi) || !Number.isFinite(xMax) || xMax <= 0)
        return null;
      const n = 48;
      const activePts: CurvePoint[] = [];
      const refPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const fo = (i / n) * xMax;
        activePts.push({ x: fo, y: Math.exp(-bi * fo) });
        refPts.push({ x: fo, y: Math.exp(-0.1 * fo) });
      }
      const thetaActive = Math.exp(-bi * v.fo);
      const dtLm =
        Math.abs(v.dt1 - v.dt2) <= 1e-12 * Math.max(v.dt1, v.dt2)
          ? 0.5 * (v.dt1 + v.dt2)
          : (v.dt1 - v.dt2) / Math.log(v.dt1 / v.dt2);
      const dutyKw = (v.uCoeff * v.area * dtLm) / 1000;
      const validityNote =
        bi < 0.1
          ? `Bi = ${fmt(bi)} < 0.1 satisfies the lumped-capacitance criterion`
          : `Bi = ${fmt(bi)} ≥ 0.1 exceeds the lumped-capacitance validity threshold (Bi < 0.1)`;
      const idxs = sampleIndices(activePts.length);
      return {
        title: "Lumped-capacitance temperature decay θ(Fo) = exp(−Bi·Fo)",
        caption: `${validityNote}; paired counterflow exchanger has ΔTlm = ${fmt(dtLm)} K and heat duty Q = ${fmt(dutyKw)} kW.`,
        xLabel: "Fourier number Fo",
        yLabel: "Dimensionless temperature θ",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax: 1.06,
        series: [
          {
            label: `Active decay (Bi = ${fmt(bi)})`,
            tone: "primary",
            style: "solid",
            points: activePts,
          },
          {
            label: "Lumped threshold reference (Bi = 0.1)",
            tone: "secondary",
            style: "dashed",
            points: refPts,
          },
        ],
        markers: [
          {
            label: `Active Fo = ${fmt(v.fo)} (θ = ${fmt(thetaActive)})`,
            x: v.fo,
            y: thetaActive,
            tone: "accent",
          },
        ],
        tableHeaders: ["Fourier Fo", "Active θ(Fo)", "Bi = 0.1 ref θ"],
        tableRows: idxs.map((idx) => [
          fmt(activePts[idx].x),
          fmt(activePts[idx].y),
          fmt(refPts[idx].y),
        ]),
      };
    }

    case "euler-buckling-column-capacity": {
      if (
        v.modulusGpa <= 0 ||
        v.areaM2 <= 0 ||
        v.inertiaM4 <= 0 ||
        v.lengthM <= 0 ||
        v.kFactor <= 0 ||
        v.yieldMpa <= 0
      )
        return null;
      const rg = Math.sqrt(v.inertiaM4 / v.areaM2);
      const lambdaActive = (v.kFactor * v.lengthM) / rg;
      const eMpa = v.modulusGpa * 1e3;
      const lambdaTrans = Math.PI * Math.sqrt(eMpa / v.yieldMpa);
      if (
        !Number.isFinite(lambdaActive) ||
        lambdaActive <= 0 ||
        !Number.isFinite(lambdaTrans)
      )
        return null;
      const xMin = Math.min(10, Math.max(1, lambdaActive * 0.5));
      const xMax = Math.max(200, 1.4 * lambdaActive);
      const n = 54;
      const lamSamples = new Set<number>([xMin, xMax]);
      if (lambdaTrans > xMin && lambdaTrans < xMax) lamSamples.add(lambdaTrans);
      for (let i = 1; i < n; i += 1) {
        lamSamples.add(xMin + (i / n) * (xMax - xMin));
      }
      const lambdas = Array.from(lamSamples).sort((a, b) => a - b);
      const govPts: CurvePoint[] = lambdas.map((lam) => ({
        x: lam,
        y: Math.min(v.yieldMpa, (Math.PI * Math.PI * eMpa) / (lam * lam)),
      }));
      const yieldPts: CurvePoint[] = [
        { x: xMin, y: v.yieldMpa },
        { x: xMax, y: v.yieldMpa },
      ];
      const sigmaCrActive =
        (Math.PI * Math.PI * eMpa) / (lambdaActive * lambdaActive);
      const sigmaGovActive = Math.min(v.yieldMpa, sigmaCrActive);
      const modeNote =
        sigmaCrActive < v.yieldMpa
          ? "elastic Euler buckling governs"
          : "ideal squash yield governs";
      const markers: CurveMarker[] = [
        {
          label: `Active λ = ${fmt(lambdaActive)} (σgov = ${fmt(sigmaGovActive)} MPa)`,
          x: lambdaActive,
          y: sigmaGovActive,
          tone: "accent",
        },
      ];
      if (lambdaTrans >= xMin && lambdaTrans <= xMax) {
        markers.push({
          label: `Transition slenderness λt = ${fmt(lambdaTrans)}`,
          x: lambdaTrans,
          y: v.yieldMpa,
          tone: "secondary",
        });
      }
      const idxs = sampleIndices(govPts.length);
      return {
        title: "Ideal column critical stress vs. slenderness ratio λ",
        caption: `Ideal yield ceiling σy = ${fmt(v.yieldMpa)} MPa transitions to Euler buckling π²E/λ² above λt = ${fmt(lambdaTrans)}; at active λ = ${fmt(lambdaActive)}, ${modeNote}. Non-operational teaching model only.`,
        xLabel: "Slenderness ratio λ = KL/rg",
        yLabel: "Ideal critical stress (MPa)",
        xMin,
        xMax,
        yMin: 0,
        yMax: v.yieldMpa * 1.15,
        series: [
          {
            label: "Governing ideal stress min(σy, π²E/λ²)",
            tone: "primary",
            style: "solid",
            points: govPts,
          },
          {
            label: `Yield strength ceiling σy = ${fmt(v.yieldMpa)} MPa`,
            tone: "secondary",
            style: "dashed",
            points: yieldPts,
          },
        ],
        markers,
        tableHeaders: [
          "Slenderness λ",
          "Governing stress (MPa)",
          "Euler σcr (MPa)",
        ],
        tableRows: idxs.map((idx) => {
          const lam = govPts[idx].x;
          const sCr = (Math.PI * Math.PI * eMpa) / (lam * lam);
          return [fmt(lam), fmt(govPts[idx].y), fmt(sCr)];
        }),
      };
    }

    case "bayes-opt-gp-acquisition": {
      if (
        v.gpStd <= 0 ||
        v.kappa < 0 ||
        v.precision < 0 ||
        v.precision > 1 ||
        v.recall < 0 ||
        v.recall > 1 ||
        v.iou < 0 ||
        v.iou > 1 ||
        v.lambdaRatio < 0
      )
        return null;
      const ucbPoint = v.gpMean + v.kappa * v.gpStd;
      const zPoint = (v.gpMean - v.fBest) / v.gpStd;
      const f1 =
        v.precision + v.recall === 0
          ? 0
          : (2 * v.precision * v.recall) / (v.precision + v.recall);
      const dice = (2 * v.iou) / (1 + v.iou);
      const ridgeShrink = 1 / (1 + v.lambdaRatio);
      const scale = Math.max(v.gpStd, 0.05);
      if (
        !Number.isFinite(ucbPoint) ||
        !Number.isFinite(zPoint) ||
        !Number.isFinite(scale)
      )
        return null;
      const meanAt = (x: number) =>
        v.gpMean +
        scale *
          (0.9 * Math.exp(-(((x - 0.3) / 0.14) ** 2)) +
            0.55 * Math.exp(-(((x - 0.78) / 0.18) ** 2)) -
            0.45);
      const stdAt = (x: number) => {
        const dist = Math.min(
          Math.abs(x - 0.08),
          Math.abs(x - 0.32),
          Math.abs(x - 0.56),
        );
        return v.gpStd * (0.18 + 1.35 * (1 - Math.exp(-((dist / 0.11) ** 2))));
      };
      const n = 60;
      const ucbPts: CurvePoint[] = [];
      const meanPts: CurvePoint[] = [];
      const lowerPts: CurvePoint[] = [];
      let xArgmax = 0;
      let ucbArgmax = -Infinity;
      let xMeanMax = 0;
      let meanMax = -Infinity;
      for (let i = 0; i <= n; i += 1) {
        const x = i / n;
        const m = meanAt(x);
        const s = stdAt(x);
        const u = m + v.kappa * s;
        const l = m - v.kappa * s;
        ucbPts.push({ x, y: u });
        meanPts.push({ x, y: m });
        lowerPts.push({ x, y: l });
        if (u > ucbArgmax) {
          ucbArgmax = u;
          xArgmax = x;
        }
        if (m > meanMax) {
          meanMax = m;
          xMeanMax = x;
        }
      }
      const rawMin = Math.min(
        ...lowerPts.map((p) => p.y),
        ...meanPts.map((p) => p.y),
      );
      const rawMax = Math.max(
        ...ucbPts.map((p) => p.y),
        ...meanPts.map((p) => p.y),
      );
      if (!Number.isFinite(rawMin) || !Number.isFinite(rawMax)) return null;
      const ySpan = Math.max(rawMax - rawMin, 0.1);
      const yMin = rawMin - 0.1 * ySpan;
      const yMax = rawMax + 0.1 * ySpan;
      const tradeOffNote =
        Math.abs(xArgmax - xMeanMax) > 0.05
          ? `exploration weight κ = ${fmtSci(v.kappa)} shifts argmax UCB to x* = ${fmtSci(xArgmax)} in the high-uncertainty region`
          : `exploitation dominates at κ = ${fmtSci(v.kappa)}, keeping argmax UCB near the posterior mean peak xμ = ${fmtSci(xMeanMax)}`;
      const idxs = sampleIndices(ucbPts.length);
      return {
        title:
          "Synthetic 1D GP posterior band & UCB acquisition over x ∈ [0, 1]",
        caption: `Observed anchors at x ∈ {0.08, 0.32, 0.56} pinch posterior std while leaving an unexplored gap near x ≈ 0.78: ${tradeOffNote}. Point metrics: UCB = ${fmtSci(ucbPoint)}, z = ${fmtSci(zPoint)}, F₁ = ${fmtSci(f1)}, Dice = ${fmtSci(dice)}, ridge shrinkage = ${fmtSci(ridgeShrink)}.`,
        xLabel: "Candidate design parameter x",
        yLabel: "Surrogate objective & ±κσ band",
        xMin: 0,
        xMax: 1,
        yMin,
        yMax,
        zeroLineY: true,
        series: [
          {
            label: "UCB(x) = μ(x) + κσ(x)",
            tone: "primary",
            style: "solid",
            points: ucbPts,
          },
          {
            label: "Surrogate posterior mean μ(x)",
            tone: "secondary",
            style: "dashed",
            points: meanPts,
          },
          {
            label: "Lower confidence bound μ(x) − κσ(x)",
            tone: "tertiary",
            style: "dotted",
            points: lowerPts,
          },
        ],
        markers: [
          {
            label: `Argmax UCB x* = ${fmtSci(xArgmax)} (UCB = ${fmtSci(ucbArgmax)})`,
            x: xArgmax,
            y: ucbArgmax,
            tone: "accent",
          },
          {
            label: `Mean peak xμ = ${fmtSci(xMeanMax)} (μ = ${fmtSci(meanMax)})`,
            x: xMeanMax,
            y: meanMax,
            tone: "secondary",
          },
        ],
        tableHeaders: ["Design x", "Mean μ(x)", "UCB μ + κσ", "Lower μ − κσ"],
        tableRows: idxs.map((idx) => [
          fmtSci(ucbPts[idx].x),
          fmtSci(meanPts[idx].y),
          fmtSci(ucbPts[idx].y),
          fmtSci(lowerPts[idx].y),
        ]),
      };
    }

    case "electrochem-nernst-butler-volmer": {
      if (!Number.isInteger(v.n)) return null;
      const rGas = 8.314462618;
      const faraday = 96485.33212;
      const eOc = v.E0 - ((rGas * v.T) / (v.n * faraday)) * Math.log(v.qRxn);
      if (!Number.isFinite(eOc) || eOc <= 0 || v.vC < eOc) return null;
      const rSOhm = v.rS * 1e-3;
      const rCtOhm = v.rCt * 1e-3;
      const rTot = rSOhm + rCtOhm;
      const etaActive = v.I * rTot;
      if (!Number.isFinite(etaActive) || etaActive > eOc) return null;
      const rawVd = eOc - etaActive;
      const vDActive = rawVd <= 1e-12 * eOc ? 0 : rawVd;
      const pDActive = vDActive * v.I;
      const etaEActive = v.etaC * (vDActive / v.vC);
      const pOhmActive = v.I * v.I * rSOhm;
      let xMax: number;
      let iMp: number | null = null;
      let pMax: number | null = null;
      if (rTot > 0) {
        const iSc = eOc / rTot;
        if (!Number.isFinite(iSc) || iSc <= 0) return null;
        iMp = iSc / 2;
        pMax = (eOc * eOc) / (4 * rTot);
        xMax =
          iSc <= Math.max(v.I * 8, 25)
            ? iSc
            : Math.min(iSc, Math.max(v.I * 3, 10));
      } else {
        xMax = Math.max(v.I * 2, 5);
      }
      if (!Number.isFinite(xMax) || xMax <= 0) return null;
      const pScale =
        pMax !== null && pMax > 0 ? pMax : Math.max(pDActive, eOc * xMax, 1);
      if (!Number.isFinite(pScale) || pScale <= 0) return null;
      const nPts = 50;
      const vPts: CurvePoint[] = [];
      const pPts: CurvePoint[] = [];
      const vRawVals: number[] = [];
      const pRawVals: number[] = [];
      const ohmVals: number[] = [];
      for (let i = 0; i <= nPts; i += 1) {
        const cur = (i / nPts) * xMax;
        const vd = Math.max(0, eOc - cur * rTot);
        const pd = vd * cur;
        const vNorm = (vd / eOc) * 100;
        const pNorm = (pd / pScale) * 100;
        if (
          !Number.isFinite(vd) ||
          !Number.isFinite(pd) ||
          !Number.isFinite(vNorm) ||
          !Number.isFinite(pNorm)
        )
          return null;
        vPts.push({ x: cur, y: vNorm });
        pPts.push({ x: cur, y: pNorm });
        vRawVals.push(vd);
        pRawVals.push(pd);
        ohmVals.push(cur * cur * rSOhm);
      }
      const markers: CurveMarker[] = [
        {
          label: `Active I = ${fmtSci(v.I)} A (V_d = ${fmtSci(vDActive)} V, P_d = ${fmtSci(pDActive)} W)`,
          x: v.I,
          y: (vDActive / eOc) * 100,
          tone: "accent",
        },
        {
          label: `Active discharge power P_d = ${fmtSci(pDActive)} W`,
          x: v.I,
          y: (pDActive / pScale) * 100,
          tone: "tertiary",
        },
      ];
      if (iMp !== null && pMax !== null && iMp <= xMax) {
        markers.push({
          label: `Peak power I_mp = ${fmtSci(iMp)} A (P_max = ${fmtSci(pMax)} W)`,
          x: iMp,
          y: (pMax / pScale) * 100,
          tone: "secondary",
        });
      }
      const peakNote =
        iMp !== null && pMax !== null
          ? ` Peak discharge power reaches ${fmtSci(pMax)} W at I_mp = ${fmtSci(iMp)} A.`
          : "";
      const idxs = sampleIndices(vPts.length);
      return {
        title:
          "Normalized cell polarization V_d/E_oc & discharge power P_d/P_ref",
        caption: `Nernst E_oc = ${fmtSci(eOc)} V drops linearly by η_tot = ${fmtSci(etaActive)} V at I = ${fmtSci(v.I)} A, giving V_d = ${fmtSci(vDActive)} V, η_E = ${fmtSci(etaEActive)}% (at V_c = ${fmtSci(v.vC)} V), and ohmic heating I²R_s = ${fmtSci(pOhmActive)} W.${peakNote} Plotted curves normalize voltage to E_oc = ${fmtSci(eOc)} V and power to P_ref = ${fmtSci(pScale)} W; sampled table preserves raw V and W. Synthetic teaching model only.`,
        xLabel: "Discharge current I (A)",
        yLabel: "Normalized voltage V_d/E_oc & power P_d/P_ref (%)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax: 108,
        series: [
          {
            label: `Normalized voltage V_d(I)/E_oc (E_oc = ${fmtSci(eOc)} V)`,
            tone: "primary",
            style: "solid",
            points: vPts,
          },
          {
            label: `Normalized power P_d(I)/P_ref (P_ref = ${fmtSci(pScale)} W)`,
            tone: "secondary",
            style: "dashed",
            points: pPts,
          },
        ],
        markers,
        tableHeaders: [
          "Current I (A)",
          "Voltage V_d (V)",
          "Power P_d (W)",
          "Ohmic I²R_s (W)",
        ],
        tableRows: idxs.map((idx) => [
          fmtSci(vPts[idx].x),
          fmtSci(vRawVals[idx]),
          fmtSci(pRawVals[idx]),
          fmtSci(ohmVals[idx]),
        ]),
      };
    }

    case "manufacturing-taylor-mrr-abbe": {
      const tActive = (v.cTaylor / v.V) ** (1 / v.nTaylor);
      if (!Number.isFinite(tActive) || tActive <= 0) return null;
      const mrr = (v.d * v.w * v.vF) / 1000;
      const rA = ((v.fRev * v.fRev) / (32 * v.rNose)) * 1000;
      const eAbbe = v.lAbbe * v.thetaUrad * 1e-3;
      const eTh = v.lAbbe * v.alphaPpm * v.dT * 1e-3;
      const eTot = eAbbe + eTh;
      const xMin = Math.max(0.5 * v.V, v.V * 6 ** -v.nTaylor);
      const xMax = Math.min(2.0 * v.V, v.V * 0.15 ** -v.nTaylor);
      if (
        !Number.isFinite(xMin) ||
        !Number.isFinite(xMax) ||
        xMax <= xMin ||
        xMin <= 0
      )
        return null;
      const nPts = 52;
      const taylorPts: CurvePoint[] = [];
      const refPts: CurvePoint[] = [];
      for (let i = 0; i <= nPts; i += 1) {
        const speed = xMin + (i / nPts) * (xMax - xMin);
        const tVal = (v.cTaylor / speed) ** (1 / v.nTaylor);
        const tRef = tActive * (v.V / speed);
        if (!Number.isFinite(tVal) || !Number.isFinite(tRef)) return null;
        taylorPts.push({ x: speed, y: tVal });
        refPts.push({ x: speed, y: tRef });
      }
      const yMax = Math.max(taylorPts[0].y, refPts[0].y, tActive) * 1.08;
      if (!Number.isFinite(yMax) || yMax <= 0) return null;
      const markers: CurveMarker[] = [
        {
          label: `Active V = ${fmtSci(v.V)} m/min (T_life = ${fmtSci(tActive)} min)`,
          x: v.V,
          y: tActive,
          tone: "accent",
        },
      ];
      const vPlus20 = 1.2 * v.V;
      if (vPlus20 <= xMax) {
        const tPlus20 = (v.cTaylor / vPlus20) ** (1 / v.nTaylor);
        if (Number.isFinite(tPlus20)) {
          markers.push({
            label: `+20% speed (${fmtSci(vPlus20)} m/min → ${fmtSci(tPlus20)} min)`,
            x: vPlus20,
            y: tPlus20,
            tone: "secondary",
          });
        }
      }
      const idxs = sampleIndices(taylorPts.length);
      return {
        title: "Taylor tool life T(V) vs. cutting speed V",
        caption: `Power-law exponent n = ${fmtSci(v.nTaylor)} yields steep T ∝ V^(−1/n) tool-life drop compared with inverse-linear scaling. Paired checks: MRR = ${fmtSci(mrr)} cm³/min, R_a = ${fmtSci(rA)} μm, combined Abbe + thermal error e_tot = ${fmtSci(eTot)} μm. Synthetic teaching model only.`,
        xLabel: "Cutting speed V (m/min)",
        yLabel: "Taylor tool life T (min)",
        xMin,
        xMax,
        yMin: 0,
        yMax,
        series: [
          {
            label: `Taylor life T(V) = (C/V)^(1/n) (n = ${fmtSci(v.nTaylor)})`,
            tone: "primary",
            style: "solid",
            points: taylorPts,
          },
          {
            label: "Inverse-linear reference T_active·(V_active/V) (n = 1)",
            tone: "secondary",
            style: "dashed",
            points: refPts,
          },
        ],
        markers,
        tableHeaders: [
          "Cutting speed V (m/min)",
          "Taylor life T (min)",
          "n = 1 ref (min)",
        ],
        tableRows: idxs.map((idx) => [
          fmtSci(taylorPts[idx].x),
          fmtSci(taylorPts[idx].y),
          fmtSci(refPts[idx].y),
        ]),
      };
    }

    case "hvac-cleanroom-ach-psychrometrics": {
      const kEff = v.ACH * (v.etaHepa / 100);
      if (!Number.isFinite(kEff) || kEff <= 0) return null;
      const t99 = (60 * Math.log(100)) / kEff;
      const xMax = Math.max(t99 * 2.1, v.tMin * 1.25, 5);
      if (!Number.isFinite(t99) || !Number.isFinite(xMax) || xMax <= 0)
        return null;
      const nPts = 52;
      const activePts: CurvePoint[] = [];
      const halfPts: CurvePoint[] = [];
      const targetPts: CurvePoint[] = [
        { x: 0, y: 1 },
        { x: xMax, y: 1 },
      ];
      for (let i = 0; i <= nPts; i += 1) {
        const t = (i / nPts) * xMax;
        activePts.push({ x: t, y: 100 * Math.exp((-kEff * t) / 60) });
        halfPts.push({ x: t, y: 100 * Math.exp((-0.5 * kEff * t) / 60) });
      }
      const remActive = 100 * Math.exp((-kEff * v.tMin) / 60);
      const qCond = (v.U * v.aEnv * v.dT) / 1000;
      const qVentGross = 1.2 * 1.005 * v.qVent * v.dT;
      const qSaved = (v.epsErv / 100) * qVentGross;
      const qVentNet = (1 - v.epsErv / 100) * qVentGross;
      const idxs = sampleIndices(activePts.length);
      return {
        title:
          "Cleanroom airborne particle concentration C(t)/C0 vs. recovery time",
        caption: `HEPA-adjusted decay k_eff = ${fmtSci(kEff)} h⁻¹ reaches 99% clean-up (1% remaining) in t_99 = ${fmtSci(t99)} min vs. ${fmtSci(2 * t99)} min at half-ACH. Paired sensible loads: Q_cond = ${fmtSci(qCond)} kW, Q_vent_net = ${fmtSci(qVentNet)} kW, ERV saved Q_saved = ${fmtSci(qSaved)} kW. Synthetic teaching model only.`,
        xLabel: "Elapsed recovery time t (min)",
        yLabel: "Normalized concentration C(t)/C0 (%)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax: 105,
        series: [
          {
            label: `Active ${fmtSci(v.ACH)} ACH (k_eff = ${fmtSci(kEff)} h⁻¹)`,
            tone: "primary",
            style: "solid",
            points: activePts,
          },
          {
            label: `Half-ACH reference (${fmtSci(v.ACH / 2)} ACH)`,
            tone: "secondary",
            style: "dashed",
            points: halfPts,
          },
          {
            label: "1% clean-up target (99% reduction)",
            tone: "tertiary",
            style: "dotted",
            points: targetPts,
          },
        ],
        markers: [
          {
            label: `Active t = ${fmtSci(v.tMin)} min (${fmtSci(remActive)}% remaining)`,
            x: v.tMin,
            y: remActive,
            tone: "accent",
          },
          {
            label: `1% clean-up target t_99 = ${fmtSci(t99)} min`,
            x: t99,
            y: 1,
            tone: "secondary",
          },
        ],
        tableHeaders: [
          "Time t (min)",
          "Active C(t)/C0 (%)",
          "Half-ACH C(t)/C0 (%)",
        ],
        tableRows: idxs.map((idx) => [
          fmtSci(activePts[idx].x),
          fmtSci(activePts[idx].y),
          fmtSci(halfPts[idx].y),
        ]),
      };
    }

    case "semiconductor-pn-mosfet-lithography": {
      const xMax = Math.max(v.vGs * 1.4, v.vTh + 2.5);
      const halfPitchNm = (v.k1 * v.wavelengthNm) / v.na;
      const dofNm = (0.5 * v.wavelengthNm) / (v.na * v.na);
      if (
        !Number.isFinite(xMax) ||
        xMax <= 0 ||
        !Number.isFinite(halfPitchNm) ||
        !Number.isFinite(dofNm)
      )
        return null;
      const vOvActive = Math.max(0, v.vGs - v.vTh);
      const iDActive = 0.5 * v.kN * vOvActive * vOvActive;
      const gMActive = v.kN * vOvActive;
      const nPts = 54;
      const vSamples = new Set<number>([0, xMax]);
      if (v.vTh > 0 && v.vTh < xMax) vSamples.add(v.vTh);
      if (v.vGs > 0 && v.vGs < xMax) vSamples.add(v.vGs);
      for (let i = 1; i < nPts; i += 1) {
        vSamples.add((i / nPts) * xMax);
      }
      const vGrid = Array.from(vSamples).sort((a, b) => a - b);
      const idPts: CurvePoint[] = [];
      const halfKnPts: CurvePoint[] = [];
      const gmVals: number[] = [];
      for (const vg of vGrid) {
        const ov = Math.max(0, vg - v.vTh);
        const iVal = 0.5 * v.kN * ov * ov;
        const gVal = v.kN * ov;
        if (!Number.isFinite(iVal) || !Number.isFinite(gVal)) return null;
        idPts.push({ x: vg, y: iVal });
        halfKnPts.push({ x: vg, y: 0.5 * iVal });
        gmVals.push(gVal);
      }
      const yMax = Math.max(idPts[idPts.length - 1].y, iDActive) * 1.08;
      if (
        !Number.isFinite(iDActive) ||
        !Number.isFinite(gMActive) ||
        !Number.isFinite(yMax) ||
        yMax <= 0
      )
        return null;
      const regimeNote =
        v.vGs > v.vTh
          ? `saturation (V_ov = ${fmtSci(vOvActive)} V, I_D = ${fmtSci(iDActive)} mA, g_m = ${fmtSci(gMActive)} mS)`
          : `cutoff (V_GS ≤ V_th, I_D = 0 mA, g_m = 0 mS)`;
      const idxs = sampleIndices(idPts.length);
      return {
        title: "Long-channel MOSFET transfer curve I_D(V_GS)",
        caption: `Operating in ${regimeNote} above threshold V_th = ${fmtSci(v.vTh)} V. Paired Rayleigh lithography checks: half-pitch R = ${fmtSci(halfPitchNm)} nm and DOF = ${fmtSci(dofNm)} nm (k₂ = 0.5). Synthetic teaching model only.`,
        xLabel: "Gate-source voltage V_GS (V)",
        yLabel: "Saturation drain current I_D (mA)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax,
        series: [
          {
            label: `Active transfer I_D(V_GS) (k_n = ${fmtSci(v.kN)} mA/V²)`,
            tone: "primary",
            style: "solid",
            points: idPts,
          },
          {
            label: `Half-sizing reference (0.5·k_n = ${fmtSci(0.5 * v.kN)} mA/V²)`,
            tone: "secondary",
            style: "dashed",
            points: halfKnPts,
          },
        ],
        markers: [
          {
            label: `Active V_GS = ${fmtSci(v.vGs)} V (I_D = ${fmtSci(iDActive)} mA)`,
            x: v.vGs,
            y: iDActive,
            tone: "accent",
          },
          {
            label: `Threshold V_th = ${fmtSci(v.vTh)} V`,
            x: v.vTh,
            y: 0,
            tone: "secondary",
          },
        ],
        tableHeaders: [
          "Gate voltage V_GS (V)",
          "Drain current I_D (mA)",
          "Transconductance g_m (mS)",
        ],
        tableRows: idxs.map((idx) => [
          fmtSci(idPts[idx].x),
          fmtSci(idPts[idx].y),
          fmtSci(gmVals[idx]),
        ]),
      };
    }

    case "vision-stereo-depth-ransac": {
      if (!Number.isInteger(v.sampleSize) || v.confProb >= 1) return null;
      const baselineM = v.baselineMm / 1000;
      const fB = v.focalPx * baselineM;
      if (!Number.isFinite(fB) || fB <= 0) return null;
      let ransacTrials = 1;
      if (v.inlierFrac < 1) {
        const pAll = v.inlierFrac ** v.sampleSize;
        if (!Number.isFinite(pAll) || pAll <= 0) return null;
        const denom = Math.log1p(-pAll);
        if (!Number.isFinite(denom) || denom >= 0) return null;
        const kRaw = Math.log1p(-v.confProb) / denom;
        if (!Number.isFinite(kRaw)) return null;
        ransacTrials = Math.max(1, Math.ceil(kRaw));
      }
      const xMin = 0.2 * v.depthM;
      const xMax = 2.0 * v.depthM;
      if (!Number.isFinite(xMin) || !Number.isFinite(xMax) || xMax <= xMin)
        return null;
      const dispActive = fB / v.depthM;
      const dzActive = (1000 * v.depthM * v.depthM * v.dispErrPx) / fB;
      const latActive = (1000 * v.depthM) / v.focalPx;
      const nPts = 52;
      const dzPts: CurvePoint[] = [];
      const doubleBasePts: CurvePoint[] = [];
      const dispVals: number[] = [];
      const latVals: number[] = [];
      for (let i = 0; i <= nPts; i += 1) {
        const z = xMin + (i / nPts) * (xMax - xMin);
        const dz = (1000 * z * z * v.dispErrPx) / fB;
        const dPx = fB / z;
        const dx = (1000 * z) / v.focalPx;
        if (
          !Number.isFinite(dz) ||
          !Number.isFinite(dPx) ||
          !Number.isFinite(dx)
        )
          return null;
        dzPts.push({ x: z, y: dz });
        doubleBasePts.push({ x: z, y: 0.5 * dz });
        dispVals.push(dPx);
        latVals.push(dx);
      }
      const dzMax = dzPts[dzPts.length - 1].y;
      const yMax = dzMax * 1.08;
      if (
        !Number.isFinite(dispActive) ||
        !Number.isFinite(dzActive) ||
        !Number.isFinite(latActive) ||
        !Number.isFinite(yMax) ||
        yMax <= 0
      )
        return null;
      const idxs = sampleIndices(dzPts.length);
      return {
        title: "Stereo depth uncertainty δz vs. standoff distance z",
        caption: `Quadratic δz ∝ z² growth quadruples uncertainty when standoff doubles (4× δz = ${fmtSci(dzMax)} mm at ${fmtSci(xMax)} m). Active standoff: d = ${fmtSci(dispActive)} px, Δx = ${fmtSci(latActive)} mm/px; RANSAC budget k = ${fmtSci(ransacTrials)} trials at p = ${fmtSci(v.confProb)}. Synthetic teaching model only.`,
        xLabel: "Standoff distance z (m)",
        yLabel: "Depth uncertainty δz (mm)",
        xMin,
        xMax,
        yMin: 0,
        yMax,
        series: [
          {
            label: `Active baseline B = ${fmtSci(v.baselineMm)} mm (δz ∝ z²)`,
            tone: "primary",
            style: "solid",
            points: dzPts,
          },
          {
            label: `Double-baseline reference 2B = ${fmtSci(2 * v.baselineMm)} mm`,
            tone: "secondary",
            style: "dashed",
            points: doubleBasePts,
          },
        ],
        markers: [
          {
            label: `Active z = ${fmtSci(v.depthM)} m (δz = ${fmtSci(dzActive)} mm)`,
            x: v.depthM,
            y: dzActive,
            tone: "accent",
          },
          {
            label: `2× standoff z = ${fmtSci(xMax)} m (δz = ${fmtSci(dzMax)} mm)`,
            x: xMax,
            y: dzMax,
            tone: "secondary",
          },
        ],
        tableHeaders: [
          "Standoff z (m)",
          "Depth error δz (mm)",
          "Disparity d (px)",
          "Lateral Δx (mm/px)",
        ],
        tableRows: idxs.map((idx) => [
          fmtSci(dzPts[idx].x),
          fmtSci(dzPts[idx].y),
          fmtSci(dispVals[idx]),
          fmtSci(latVals[idx]),
        ]),
      };
    }

    case "water-ro-osmotic-uv-disinfection": {
      const osmoticWall = v.cpModulus * v.osmoticBar;
      const ndpActive = Math.max(0, v.feedBar - osmoticWall);
      const fluxActive = v.permCoeff * ndpActive;
      const doseProduct = v.kUv * v.fluenceMjCm2;
      const log10Inact = doseProduct / Math.LN10;
      const reductionPct = -Math.expm1(-doseProduct) * 100;
      const xMax = Math.max(v.feedBar * 1.6, osmoticWall * 2.2, 10);
      if (
        !Number.isFinite(osmoticWall) ||
        !Number.isFinite(fluxActive) ||
        !Number.isFinite(log10Inact) ||
        !Number.isFinite(xMax) ||
        xMax <= 0
      )
        return null;
      const nPts = 52;
      const pSamples = new Set<number>([0, xMax]);
      if (v.osmoticBar > 0 && v.osmoticBar < xMax) pSamples.add(v.osmoticBar);
      if (osmoticWall > 0 && osmoticWall < xMax) pSamples.add(osmoticWall);
      if (v.feedBar > 0 && v.feedBar < xMax) pSamples.add(v.feedBar);
      for (let i = 1; i < nPts; i += 1) {
        pSamples.add((i / nPts) * xMax);
      }
      const pGrid = Array.from(pSamples).sort((a, b) => a - b);
      const polPts: CurvePoint[] = [];
      const idealPts: CurvePoint[] = [];
      for (const p of pGrid) {
        const jPol = v.permCoeff * Math.max(0, p - osmoticWall);
        const jIdeal = v.permCoeff * Math.max(0, p - v.osmoticBar);
        if (!Number.isFinite(jPol) || !Number.isFinite(jIdeal)) return null;
        polPts.push({ x: p, y: jPol });
        idealPts.push({ x: p, y: jIdeal });
      }
      const yMax =
        Math.max(
          idealPts[idealPts.length - 1].y,
          polPts[polPts.length - 1].y,
          fluxActive,
          1,
        ) * 1.08;
      if (!Number.isFinite(yMax) || yMax <= 0) return null;
      const idxs = sampleIndices(polPts.length);
      return {
        title: "Reverse osmosis permeate flux J_w vs. feed pressure ΔP",
        caption: `Concentration polarization (CP = ${fmtSci(v.cpModulus)}) shifts the osmotic threshold from Π_feed = ${fmtSci(v.osmoticBar)} bar to Π_wall = ${fmtSci(osmoticWall)} bar, leaving NDP = ${fmtSci(ndpActive)} bar and J_w = ${fmtSci(fluxActive)} LMH. Paired UV-C Chick–Watson disinfection achieves ${fmtSci(log10Inact)} log₁₀ inactivation (${fmtSci(reductionPct)}% reduction). Synthetic teaching model only.`,
        xLabel: "Feed transmembrane pressure ΔP (bar)",
        yLabel: "Permeate flux J_w (LMH)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax,
        series: [
          {
            label: `Polarized flux J_w(ΔP) (CP = ${fmtSci(v.cpModulus)})`,
            tone: "primary",
            style: "solid",
            points: polPts,
          },
          {
            label: "Ideal unpolarized reference (CP = 1)",
            tone: "secondary",
            style: "dashed",
            points: idealPts,
          },
        ],
        markers: [
          {
            label: `Active ΔP = ${fmtSci(v.feedBar)} bar (J_w = ${fmtSci(fluxActive)} LMH)`,
            x: v.feedBar,
            y: fluxActive,
            tone: "accent",
          },
          {
            label: `Wall osmotic threshold Π_wall = ${fmtSci(osmoticWall)} bar`,
            x: osmoticWall,
            y: 0,
            tone: "secondary",
          },
        ],
        tableHeaders: [
          "Feed ΔP (bar)",
          "Polarized J_w (LMH)",
          "Ideal CP=1 J_w (LMH)",
        ],
        tableRows: idxs.map((idx) => [
          fmtSci(polPts[idx].x),
          fmtSci(polPts[idx].y),
          fmtSci(idealPts[idx].y),
        ]),
      };
    }

    default:
      return null;
  }
}
