import type { StudyTool } from "../studyTools/shared";
import { curveMarker, curveSeries, fmt, fmtSci, sampleIndices } from "./shared";
import type {
  CurveMarker,
  CurvePoint,
  CurveSeries,
  StudyToolCurve,
} from "./shared";

export function buildFoundationalMathPhysicsCurve(
  tool: StudyTool,
  v: Record<string, number>,
): StudyToolCurve | null {
  switch (tool.id) {
    case "rc": {
      if (v.resistance <= 0 || v.capacitance <= 0 || v.time < 0) return null;
      const tau = v.resistance * v.capacitance * 1e-3;
      const xMax = Math.max(5 * tau, v.time * 1.2, 1e-6);
      const n = 48;
      const chgPts: CurvePoint[] = [];
      const disPts: CurvePoint[] = [];
      const engPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const t = (i / n) * xMax;
        const e = Math.exp(-t / tau);
        chgPts.push({ x: t, y: 100 * (1 - e) });
        disPts.push({ x: t, y: 100 * e });
        engPts.push({ x: t, y: 100 * e * e });
      }
      const disActive = 100 * Math.exp(-v.time / tau);
      const idxs = sampleIndices(chgPts.length);
      return {
        title: "RC charging, discharging & stored-energy decay",
        caption: `Time constant τ = RC = ${fmt(tau)} s; stored energy decays twice as fast (exp(−2t/τ)) as capacitor voltage.`,
        xLabel: "Elapsed time t (s)",
        yLabel: "Normalized level (%)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax: 106,
        series: [
          curveSeries("Charging voltage 1 − exp(−t/τ)", chgPts),
          curveSeries(
            "Discharging voltage exp(−t/τ)",
            disPts,
            "secondary",
            "dashed",
          ),
          curveSeries("Stored energy exp(−2t/τ)", engPts, "tertiary", "dotted"),
        ],
        markers: [
          curveMarker(
            `Active t = ${fmt(v.time)} s (discharge ${fmt(disActive)}%)`,
            v.time,
            disActive,
          ),
          curveMarker(
            `τ = ${fmt(tau)} s (36.8%)`,
            tau,
            100 * Math.exp(-1),
            "tertiary",
          ),
        ],
        tableHeaders: [
          "Time t (s)",
          "Charging (%)",
          "Discharging (%)",
          "Energy (%)",
        ],
        tableRows: idxs.map((idx) => [
          fmt(chgPts[idx].x),
          fmt(chgPts[idx].y),
          fmt(disPts[idx].y),
          fmt(engPts[idx].y),
        ]),
      };
    }

    case "ohm": {
      if (v.resistance <= 0) return null;
      const vSpan = Math.max(Math.abs(v.voltage) * 1.5, 5);
      const iMax = vSpan / v.resistance;
      const pMax = (vSpan * vSpan) / v.resistance;
      if (!Number.isFinite(iMax) || !Number.isFinite(pMax) || iMax <= 0)
        return null;
      const n = 44;
      const iPts: CurvePoint[] = [];
      const pPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const volt = -vSpan + (i / n) * (2 * vSpan);
        iPts.push({ x: volt, y: volt / v.resistance });
        pPts.push({ x: volt, y: (volt * volt) / v.resistance });
      }
      const iActive = v.voltage / v.resistance;
      const pActive = (v.voltage * v.voltage) / v.resistance;
      const idxs = sampleIndices(iPts.length);
      return {
        title: "Ohmic I–V line & quadratic power dissipation",
        caption: `Linear current I = V/R reverses sign with voltage while dissipated power P = V²/R remains nonnegative across R = ${fmt(v.resistance)} kΩ.`,
        xLabel: "Voltage V (V)",
        yLabel: "Current (mA) / Power (mW)",
        xMin: -vSpan,
        xMax: vSpan,
        yMin: -iMax * 1.1,
        yMax: Math.max(iMax, pMax) * 1.1,
        zeroLineY: true,
        series: [
          curveSeries("Current I = V/R (mA)", iPts),
          curveSeries(
            "Dissipated power P = V²/R (mW)",
            pPts,
            "secondary",
            "dashed",
          ),
        ],
        markers: [
          curveMarker(
            `Active V = ${fmt(v.voltage)} V (I = ${fmt(iActive)} mA, P = ${fmt(pActive)} mW)`,
            v.voltage,
            iActive,
          ),
        ],
        tableHeaders: ["Voltage V (V)", "Current I (mA)", "Power P (mW)"],
        tableRows: idxs.map((idx) => [
          fmt(iPts[idx].x),
          fmt(iPts[idx].y),
          fmt(pPts[idx].y),
        ]),
      };
    }

    case "projectile-harmonic-dynamics": {
      if (v.mass <= 0 || v.stiffness <= 0 || v.damping < 0 || v.initialDisp < 0)
        return null;
      const wn = Math.sqrt(v.stiffness / v.mass);
      const t0 = (2 * Math.PI) / wn;
      const cc = 2 * Math.sqrt(v.stiffness * v.mass);
      const zeta = v.damping / cc;
      if (
        !Number.isFinite(wn) ||
        wn <= 0 ||
        !Number.isFinite(t0) ||
        !Number.isFinite(cc) ||
        cc <= 0 ||
        !Number.isFinite(zeta)
      )
        return null;
      const isUndamped = zeta === 0;
      const isCriticallyDamped = Math.abs(zeta - 1) < 1e-6;
      const isUnderdamped = zeta > 0 && !isCriticallyDamped && zeta < 1;
      const evalX = (t: number) => {
        if (isUndamped) {
          return v.initialDisp * Math.cos(wn * t);
        }
        if (isUnderdamped) {
          const root = Math.sqrt(1 - zeta * zeta);
          const wd = wn * root;
          return (
            v.initialDisp *
            Math.exp(-zeta * wn * t) *
            (Math.cos(wd * t) + (zeta / root) * Math.sin(wd * t))
          );
        }
        if (isCriticallyDamped) {
          return v.initialDisp * Math.exp(-wn * t) * (1 + wn * t);
        }
        const root = Math.sqrt(zeta * zeta - 1);
        const s2 = wn * (zeta + root);
        const s1 = wn / (zeta + root);
        return (
          (v.initialDisp * (s2 * Math.exp(-s1 * t) - s1 * Math.exp(-s2 * t))) /
          (s2 - s1)
        );
      };
      const decaySpan = isUnderdamped
        ? Math.min(4 / (zeta * wn), 40 * t0)
        : 4 * t0;
      const tMax = Math.max(3 * t0, decaySpan);
      const n = 60;
      const xPts: CurvePoint[] = [];
      const upperEnvPts: CurvePoint[] = [];
      const lowerEnvPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const t = (i / n) * tMax;
        xPts.push({ x: t, y: evalX(t) });
        if (isUnderdamped) {
          const env = v.initialDisp * Math.exp(-zeta * wn * t);
          upperEnvPts.push({ x: t, y: env });
          lowerEnvPts.push({ x: t, y: -env });
        }
      }
      const series: CurveSeries[] = [
        curveSeries("Free displacement x(t)", xPts),
      ];
      if (isUnderdamped) {
        series.push(
          curveSeries(
            "Upper envelope +x₀e^(−ζωnt)",
            upperEnvPts,
            "secondary",
            "dashed",
          ),
          curveSeries(
            "Lower envelope −x₀e^(−ζωnt)",
            lowerEnvPts,
            "tertiary",
            "dotted",
          ),
        );
      }
      const markers: CurveMarker[] = [
        curveMarker(
          `Initial release x₀ = ${fmt(v.initialDisp)} m`,
          0,
          v.initialDisp,
        ),
      ];
      if (isUndamped) {
        markers.push(
          curveMarker(
            `Period T₀ = ${fmt(t0)} s`,
            t0,
            v.initialDisp,
            "secondary",
          ),
        );
      } else if (isUnderdamped) {
        const td = (2 * Math.PI) / (wn * Math.sqrt(1 - zeta * zeta));
        if (td <= tMax) {
          markers.push(
            curveMarker(
              `Damped period Td = ${fmt(td)} s`,
              td,
              evalX(td),
              "secondary",
            ),
          );
        }
      }
      const yBound = v.initialDisp > 0 ? v.initialDisp * 1.15 : 1;
      const regimeLabel = isUndamped
        ? "undamped harmonic"
        : isUnderdamped
          ? "underdamped oscillatory"
          : isCriticallyDamped
            ? "critically damped"
            : "overdamped";
      const idxs = sampleIndices(xPts.length);
      return {
        title: "Damped spring–mass free-release response x(t)",
        caption: `Analytical free-release trajectory from rest (x₀ = ${fmt(v.initialDisp)} m, ωn = ${fmt(wn)} rad/s, ζ = ${fmt(zeta)}: ${regimeLabel} regime).`,
        xLabel: "Time t (s)",
        yLabel: "Displacement x(t) (m)",
        xMin: 0,
        xMax: tMax,
        yMin: -yBound,
        yMax: yBound,
        zeroLineY: true,
        series,
        markers,
        tableHeaders: isUnderdamped
          ? ["Time t (s)", "Displacement x (m)", "Envelope ± (m)"]
          : ["Time t (s)", "Displacement x (m)"],
        tableRows: idxs.map((idx) =>
          isUnderdamped
            ? [fmt(xPts[idx].x), fmt(xPts[idx].y), fmt(upperEnvPts[idx].y)]
            : [fmt(xPts[idx].x), fmt(xPts[idx].y)],
        ),
      };
    }

    case "matrix-2x2-eigen-condition": {
      const det = v.a * v.d - v.b * v.c;
      const s1 = v.a * v.a + v.b * v.b + v.c * v.c + v.d * v.d;
      const rad = Math.sqrt(Math.max(0, s1 * s1 - 4 * det * det));
      const sigmaMax = Math.sqrt(0.5 * (s1 + rad));
      const sigmaMin = Math.sqrt(Math.max(0, 0.5 * (s1 - rad)));
      if (!Number.isFinite(sigmaMax) || !Number.isFinite(sigmaMin)) return null;
      const n = 64;
      const imagePts: CurvePoint[] = [];
      const unitPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const theta = (i / n) * 2 * Math.PI;
        const ux = Math.cos(theta);
        const uy = Math.sin(theta);
        unitPts.push({ x: ux, y: uy });
        imagePts.push({
          x: v.a * ux + v.b * uy,
          y: v.c * ux + v.d * uy,
        });
      }
      const span = Math.max(1, sigmaMax) * 1.15;
      if (!Number.isFinite(span)) return null;
      const isSingular = sigmaMin < 1e-10;
      const condNote = isSingular
        ? `singular collapse (σmin = ${fmt(sigmaMin)} < 1e-10; rank < 2)`
        : `condition number κ₂ = σmax/σmin = ${fmt(sigmaMax / sigmaMin)}`;
      const idxs = sampleIndices(imagePts.length);
      return {
        title: "2×2 linear map of the unit circle",
        caption: `Image {Au : ‖u‖₂ = 1} has semi-axes σmax = ${fmt(sigmaMax)} and σmin = ${fmt(sigmaMin)} (${condNote}).`,
        xLabel: "First coordinate x₁",
        yLabel: "Second coordinate x₂",
        xMin: -span,
        xMax: span,
        yMin: -span,
        yMax: span,
        zeroLineY: true,
        series: [
          curveSeries("Mapped ellipse A·[cos θ, sin θ]ᵀ", imagePts),
          curveSeries(
            "Reference unit circle [cos θ, sin θ]ᵀ",
            unitPts,
            "secondary",
            "dashed",
          ),
        ],
        markers: [
          curveMarker(`Ae₁ = (${fmt(v.a)}, ${fmt(v.c)})`, v.a, v.c),
          curveMarker(`Ae₂ = (${fmt(v.b)}, ${fmt(v.d)})`, v.b, v.d, "tertiary"),
        ],
        tableHeaders: ["Angle θ (°)", "Image x₁", "Image x₂", "Radius ‖Au‖₂"],
        tableRows: idxs.map((idx) => {
          const deg = (idx / n) * 360;
          const pt = imagePts[idx];
          return [fmt(deg), fmt(pt.x), fmt(pt.y), fmt(Math.hypot(pt.x, pt.y))];
        }),
      };
    }

    case "numerical-ode-stability-error": {
      if (
        !Number.isInteger(v.stepsN) ||
        v.stepsN < 1 ||
        v.lambda <= 0 ||
        v.stepH <= 0
      )
        return null;
      const steps = Math.min(v.stepsN, 40);
      const z = v.lambda * v.stepH;
      const tEnd = steps * v.stepH;
      const gRk4 = 1 - z + (z * z) / 2 - (z * z * z) / 6 + z ** 4 / 24;
      const exactPts: CurvePoint[] = [];
      const fePts: CurvePoint[] = [];
      const rk4Pts: CurvePoint[] = [];
      const yCap = Math.max(Math.abs(v.y0) * 3, 1);
      const clamp = (val: number) => Math.max(-yCap, Math.min(yCap, val));
      for (let i = 0; i <= 40; i += 1) {
        const t = (i / 40) * tEnd;
        exactPts.push({ x: t, y: v.y0 * Math.exp(-v.lambda * t) });
      }
      for (let k = 0; k <= steps; k += 1) {
        const t = k * v.stepH;
        fePts.push({ x: t, y: clamp(v.y0 * (1 - z) ** k) });
        rk4Pts.push({ x: t, y: clamp(v.y0 * gRk4 ** k) });
      }
      const ys = [...exactPts, ...fePts, ...rk4Pts].map((p) => p.y);
      const yMin = Math.min(0, ...ys) * 1.1;
      const yMax = Math.max(Math.abs(v.y0), ...ys) * 1.1;
      const idxs = sampleIndices(fePts.length);
      return {
        title: "Exact decay vs Forward Euler and classical RK4",
        caption:
          z > 2
            ? `Unstable Forward Euler regime (hλ = ${fmt(z)} > 2): discrete Euler oscillations grow while exact decay vanishes.`
            : `Discrete step trajectories for hλ = ${fmt(z)} (showing first ${steps} step(s)).`,
        xLabel: "Time t (s)",
        yLabel: "State y(t)",
        xMin: 0,
        xMax: tEnd,
        yMin,
        yMax,
        zeroLineY: true,
        series: [
          curveSeries("Exact y₀e^(−λt)", exactPts),
          curveSeries("Forward Euler steps", fePts, "secondary", "points"),
          curveSeries("Classical RK4 steps", rk4Pts, "tertiary", "dashed"),
        ],
        markers: [],
        tableHeaders: ["Time t (s)", "Exact y(t)", "Forward Euler", "RK4"],
        tableRows: idxs.map((idx) => {
          const t = fePts[idx].x;
          return [
            fmt(t),
            fmt(v.y0 * Math.exp(-v.lambda * t)),
            fmt(fePts[idx].y),
            fmt(rk4Pts[idx].y),
          ];
        }),
      };
    }

    case "sample-size-confidence-interval": {
      if (
        v.sd <= 0 ||
        !Number.isInteger(v.nCurrent) ||
        v.nCurrent < 2 ||
        v.targetDelta <= 0
      )
        return null;
      const d = v.targetDelta / v.sd;
      if (!Number.isFinite(d) || d <= 0) return null;
      const nArm = Math.ceil((2 * (1.96 + 0.8416) ** 2) / (d * d));
      const xMin = 2;
      const xMax = Math.min(
        5000,
        Math.max(v.nCurrent * 2, Math.min(nArm * 1.4, 2000), 40),
      );
      const halfDelta = v.targetDelta / 2;
      const hwAt2 = (1.96 * v.sd) / Math.sqrt(2);
      const yMax = Math.max(hwAt2, halfDelta) * 1.1;
      if (!Number.isFinite(yMax) || yMax <= 0) return null;
      const steps = 48;
      const hwPts: CurvePoint[] = [];
      for (let i = 0; i <= steps; i += 1) {
        const nVal = xMin + (i / steps) * (xMax - xMin);
        hwPts.push({ x: nVal, y: (1.96 * v.sd) / Math.sqrt(nVal) });
      }
      const refPts: CurvePoint[] = [
        { x: xMin, y: halfDelta },
        { x: xMax, y: halfDelta },
      ];
      const hwCurrent = (1.96 * v.sd) / Math.sqrt(v.nCurrent);
      const markers: CurveMarker[] = [
        curveMarker(
          `Current n = ${v.nCurrent} (HW₉₅ = ${fmt(hwCurrent)})`,
          v.nCurrent,
          hwCurrent,
        ),
      ];
      if (Number.isFinite(nArm) && nArm >= xMin && nArm <= xMax) {
        const hwArm = (1.96 * v.sd) / Math.sqrt(nArm);
        markers.push(
          curveMarker(
            `80%-power n/arm = ${nArm} (HW₉₅ = ${fmt(hwArm)})`,
            nArm,
            hwArm,
            "secondary",
          ),
        );
      }
      const idxs = sampleIndices(hwPts.length);
      return {
        title: "95% CI half-width scaling vs. sample size n",
        caption: `Precision tightens as 1/√n (Cohen’s d = ${fmt(d)}; approximate two-arm 80%-power target ≈ ${Number.isFinite(nArm) ? nArm : "—"} per arm at α = 0.05).`,
        xLabel: "Sample size n",
        yLabel: "95% CI half-width",
        xMin,
        xMax,
        yMin: 0,
        yMax,
        series: [
          curveSeries("95% CI half-width 1.96s/√n", hwPts),
          curveSeries(
            "Half target difference Δ/2",
            refPts,
            "secondary",
            "dashed",
          ),
        ],
        markers,
        tableHeaders: ["Sample size n", "SE = s/√n", "95% CI half-width"],
        tableRows: idxs.map((idx) => {
          const nVal = hwPts[idx].x;
          return [fmt(nVal), fmt(v.sd / Math.sqrt(nVal)), fmt(hwPts[idx].y)];
        }),
      };
    }

    case "exponential-logistic-growth": {
      if (v.n0 <= 0 || v.carryingK <= 0 || v.rateR <= 0 || v.timeT < 0)
        return null;
      const ratio = (v.carryingK - v.n0) / v.n0;
      const tStar = v.carryingK > v.n0 ? Math.log(ratio) / v.rateR : 0;
      const tMax = Math.max(
        v.timeT * 1.4,
        tStar * 1.8,
        (3 * Math.LN2) / v.rateR,
        1,
      );
      const n = 48;
      const logPts: CurvePoint[] = [];
      const expPts: CurvePoint[] = [];
      const yCap = Math.max(v.carryingK, v.n0) * 1.5;
      for (let i = 0; i <= n; i += 1) {
        const t = (i / n) * tMax;
        const nLog = v.carryingK / (1 + ratio * Math.exp(-v.rateR * t));
        const nExp = Math.min(yCap, v.n0 * Math.exp(v.rateR * t));
        logPts.push({ x: t, y: nLog });
        expPts.push({ x: t, y: nExp });
      }
      const nLogActive =
        v.carryingK / (1 + ratio * Math.exp(-v.rateR * v.timeT));
      const markers: CurveMarker[] = [
        curveMarker(`Active t = ${fmt(v.timeT)}`, v.timeT, nLogActive),
      ];
      if (v.carryingK > v.n0 && tStar > 0 && tStar <= tMax) {
        markers.push(
          curveMarker(
            `Inflection t* = ${fmt(tStar)}`,
            tStar,
            v.carryingK / 2,
            "secondary",
          ),
        );
      }
      const idxs = sampleIndices(logPts.length);
      return {
        title: "Exponential vs carrying-capacity logistic growth",
        caption:
          "Logistic growth bends toward carrying capacity K while unconstrained exponential growth diverges (clipped at 1.5K).",
        xLabel: "Time t",
        yLabel: "Quantity N(t)",
        xMin: 0,
        xMax: tMax,
        yMin: 0,
        yMax: yCap * 1.04,
        series: [
          curveSeries("Logistic Nlog(t)", logPts),
          curveSeries(
            "Exponential Nexp(t) (clipped)",
            expPts,
            "secondary",
            "dashed",
          ),
          curveSeries(
            `Carrying capacity K = ${fmt(v.carryingK)}`,
            [
              { x: 0, y: v.carryingK },
              { x: tMax, y: v.carryingK },
            ],
            "tertiary",
            "dotted",
          ),
        ],
        markers,
        tableHeaders: ["Time t", "Logistic Nlog", "Exponential Nexp"],
        tableRows: idxs.map((idx) => [
          fmt(logPts[idx].x),
          fmt(logPts[idx].y),
          fmt(expPts[idx].y),
        ]),
      };
    }

    case "boltzmann-partition-quantum-well": {
      if (
        v.wellWidthNm <= 0 ||
        !Number.isInteger(v.quantumN) ||
        v.quantumN < 1 ||
        v.quantumN > 100 ||
        v.gapEv <= 0 ||
        v.degeneracyG < 1 ||
        v.temperatureK <= 0
      )
        return null;
      const evJ = 1.602176634e-19;
      const kbEvPerK = 1.380649e-23 / evJ;
      const xActive = v.gapEv / (kbEvPerK * v.temperatureK);
      if (!Number.isFinite(xActive) || xActive <= 0) return null;
      const tauActive = 1 / xActive;
      const xMin = tauActive < 0.05 ? Math.max(1e-4, tauActive * 0.5) : 0.05;
      const xMax = Math.max(3, 1.5 / xActive);
      if (!Number.isFinite(xMax) || xMax <= xMin) return null;
      const evalAtTau = (tau: number) => {
        const x = 1 / tau;
        const b = Math.exp(-x);
        const p1 = (v.degeneracyG * b) / (1 + v.degeneracyG * b);
        const cv = p1 === 0 ? 0 : x * x * p1 * (1 - p1);
        return { p1, cv };
      };
      const n = 56;
      const p1Pts: CurvePoint[] = [];
      const cvPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const tau = xMin + (i / n) * (xMax - xMin);
        const { p1, cv } = evalAtTau(tau);
        p1Pts.push({ x: tau, y: p1 });
        cvPts.push({ x: tau, y: cv });
      }
      const active = evalAtTau(tauActive);
      const yMax = Math.max(1.05, ...cvPts.map((p) => p.y * 1.12));
      const planckH = 6.62607015e-34;
      const electronMass = 9.1093837015e-31;
      const lM = v.wellWidthNm * 1e-9;
      const e1Ev = (planckH * planckH) / (8 * electronMass * lM * lM) / evJ;
      const enEv = v.quantumN * v.quantumN * e1Ev;
      const idxs = sampleIndices(p1Pts.length);
      return {
        title: "Two-level excited occupancy p₁ & Schottky heat capacity CV/kB",
        caption: `Canonical two-level thermodynamics with upper degeneracy g = ${fmt(v.degeneracyG)}: p₁ approaches g/(1+g) at high τ = kBT/ΔE while CV/kB peaks at the Schottky anomaly. Paired 1D infinite well gives E₁ = ${fmt(e1Ev)} eV and E_${v.quantumN} = ${fmt(enEv)} eV.`,
        xLabel: "Dimensionless temperature τ = kBT/ΔE",
        yLabel: "Excited fraction p₁ & CV/kB",
        xMin,
        xMax,
        yMin: 0,
        yMax,
        series: [
          curveSeries("Excited-state population p₁(τ)", p1Pts),
          curveSeries(
            "Schottky heat capacity CV/kB",
            cvPts,
            "secondary",
            "dashed",
          ),
        ],
        markers: [
          curveMarker(
            `Active τ = 1/x = ${fmt(tauActive)} (p₁ = ${fmt(active.p1)})`,
            tauActive,
            active.p1,
          ),
          curveMarker(
            `Active CV/kB = ${fmt(active.cv)}`,
            tauActive,
            active.cv,
            "secondary",
          ),
        ],
        tableHeaders: ["Dim. temp τ = kBT/ΔE", "Excited p₁", "Schottky CV/kB"],
        tableRows: idxs.map((idx) => [
          fmt(p1Pts[idx].x),
          fmt(p1Pts[idx].y),
          fmt(cvPts[idx].y),
        ]),
      };
    }

    case "optics-abbe-gaussian-snr": {
      if (
        v.wavelengthNm <= 0 ||
        v.na <= 0 ||
        v.refractiveIndex < 1 ||
        v.na > v.refractiveIndex ||
        v.focalLengthMm <= 0 ||
        v.objectDistMm <= 0 ||
        Math.abs(v.objectDistMm - v.focalLengthMm) <=
          1e-12 * Math.max(v.objectDistMm, v.focalLengthMm) ||
        v.signalPhotons < 0 ||
        v.backgroundPhotons < 0 ||
        v.readNoiseE < 0
      )
        return null;
      const floorVar = v.backgroundPhotons + v.readNoiseE * v.readNoiseE;
      const activeNoiseVar = v.signalPhotons + floorVar;
      if (!Number.isFinite(activeNoiseVar) || activeNoiseVar <= 0) return null;
      const activeSnr = v.signalPhotons / Math.sqrt(activeNoiseVar);
      const dAbbe = v.wavelengthNm / (2 * v.na);
      const dRayleigh = (0.61 * v.wavelengthNm) / v.na;
      const mag = -v.focalLengthMm / (v.objectDistMm - v.focalLengthMm);
      const xMax = Math.max(1000, v.signalPhotons * 2.2, floorVar * 4);
      if (
        !Number.isFinite(activeSnr) ||
        !Number.isFinite(dAbbe) ||
        !Number.isFinite(dRayleigh) ||
        !Number.isFinite(mag) ||
        !Number.isFinite(xMax) ||
        xMax <= 0
      )
        return null;
      const n = 50;
      const snrPts: CurvePoint[] = [];
      const shotPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const ns = (i / n) * xMax;
        const denom = Math.sqrt(ns + floorVar);
        snrPts.push({ x: ns, y: denom > 0 ? ns / denom : 0 });
        shotPts.push({ x: ns, y: Math.sqrt(ns) });
      }
      const yMax = Math.max(1, Math.sqrt(xMax) * 1.08);
      const markers: CurveMarker[] = [
        curveMarker(
          `Active Ns = ${fmtSci(v.signalPhotons)} photons (SNR = ${fmtSci(activeSnr)})`,
          v.signalPhotons,
          activeSnr,
        ),
      ];
      if (floorVar > 0 && floorVar <= xMax) {
        markers.push(
          curveMarker(
            `Shot/floor crossover Ns = Nbg + σr² = ${fmtSci(floorVar)}`,
            floorVar,
            floorVar / Math.sqrt(2 * floorVar),
            "secondary",
          ),
        );
      }
      const idxs = sampleIndices(snrPts.length);
      return {
        title: "Fluorescence SNR vs. signal photon count Ns",
        caption: `Background and camera read variance (Nbg + σr² = ${fmtSci(floorVar)}) depress low-photon SNR below the ideal shot-noise ceiling √Ns. Paired optics give dAbbe = ${fmtSci(dAbbe)} nm, dRayleigh = ${fmtSci(dRayleigh)} nm, and thin-lens magnification M = ${fmtSci(mag)}×.`,
        xLabel: "Signal photons Ns (photons)",
        yLabel: "Signal-to-noise ratio (SNR)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax,
        series: [
          curveSeries("Total SNR = Ns / √(Ns + Nbg + σr²)", snrPts),
          curveSeries(
            "Ideal shot-noise ceiling √Ns",
            shotPts,
            "secondary",
            "dashed",
          ),
        ],
        markers,
        tableHeaders: ["Signal Ns (photons)", "Total SNR", "Shot ceiling √Ns"],
        tableRows: idxs.map((idx) => [
          fmtSci(snrPts[idx].x),
          fmtSci(snrPts[idx].y),
          fmtSci(shotPts[idx].y),
        ]),
      };
    }

    case "rf-smith-vswr-friis-link-budget": {
      const scale = Math.max(v.z0Ohm, v.rLoadOhm, Math.abs(v.xLoadOhm));
      const r = v.rLoadOhm / scale;
      const x = v.xLoadOhm / scale;
      const z0 = v.z0Ohm / scale;
      const num = Math.hypot(r - z0, x);
      const den = Math.hypot(r + z0, x);
      if (!Number.isFinite(den) || den <= 0) return null;
      const gammaActive = num / den;
      const transActive = (4 * r * z0) / (den * den);
      const oneMinusGamma = transActive / (1 + gammaActive);
      if (!Number.isFinite(oneMinusGamma) || oneMinusGamma <= 1e-12)
        return null;
      const vswrActive = (1 + gammaActive) / oneMinusGamma;
      const f1 = 10 ** (v.nf1Db / 10);
      const g1 = 10 ** (v.gain1Db / 10);
      const f2 = 10 ** (v.nf2Db / 10);
      const fTot = f1 + (f2 - 1) / g1;
      if (!Number.isFinite(fTot) || fTot <= 0) return null;
      const nfTotDb = 10 * Math.log10(fTot);

      const rNormActive = v.rLoadOhm / v.z0Ohm;
      const xNorm = v.xLoadOhm / v.z0Ohm;
      if (!Number.isFinite(rNormActive) || !Number.isFinite(xNorm)) return null;
      const xMin = Math.min(0.1, rNormActive > 0 ? 0.5 * rNormActive : 0);
      const xMax = Math.max(4, rNormActive * 1.4);
      if (!Number.isFinite(xMax) || xMax <= xMin) return null;

      const evalTx = (rn: number, xn: number) =>
        ((4 * rn) / ((rn + 1) * (rn + 1) + xn * xn)) * 100;
      const evalGamma = (rn: number, xn: number) =>
        Math.hypot(rn - 1, xn) / Math.hypot(rn + 1, xn);

      const nPts = 54;
      const rSet = new Set<number>([xMin, xMax, 1, rNormActive]);
      for (let i = 1; i < nPts; i += 1) {
        rSet.add(xMin + (i / nPts) * (xMax - xMin));
      }
      const rGrid = Array.from(rSet).sort((a, b) => a - b);
      const activePts: CurvePoint[] = [];
      const resPts: CurvePoint[] = [];
      const gammaVals: number[] = [];
      for (const rn of rGrid) {
        activePts.push({ x: rn, y: evalTx(rn, xNorm) });
        resPts.push({ x: rn, y: evalTx(rn, 0) });
        gammaVals.push(evalGamma(rn, xNorm));
      }
      const vswr2Eff = (1 - (1 / 3) ** 2) * 100;
      const refPts: CurvePoint[] = [
        { x: xMin, y: vswr2Eff },
        { x: xMax, y: vswr2Eff },
      ];
      const rlNote =
        gammaActive > 0
          ? `RL = ${fmtSci(-20 * Math.log10(gammaActive))} dB`
          : "perfect match (RL → ∞)";
      const idxs = sampleIndices(activePts.length);
      return {
        title: "RF mismatch transmission efficiency (1 − |Γ|²) vs. R_L/Z₀",
        caption: `Active load R_L/Z₀ = ${fmtSci(rNormActive)} with X_L/Z₀ = ${fmtSci(xNorm)} yields |Γ| = ${fmtSci(gammaActive)}, VSWR = ${fmtSci(vswrActive)}, ${rlNote}, and η_tx = ${fmtSci(transActive * 100)}%. Paired Friis cascade: F_tot = ${fmtSci(fTot)} (NF_tot = ${fmtSci(nfTotDb)} dB). Synthetic teaching model only.`,
        xLabel: "Normalized load resistance R_L / Z₀",
        yLabel: "Mismatch transmission efficiency η_tx (%)",
        xMin,
        xMax,
        yMin: 0,
        yMax: 106,
        series: [
          curveSeries(`Active reactance X_L/Z₀ = ${fmtSci(xNorm)}`, activePts),
          curveSeries(
            "Purely resistive reference (X_L = 0)",
            resPts,
            "secondary",
            "dashed",
          ),
          curveSeries(
            "VSWR = 2.0 screening bound (88.89%)",
            refPts,
            "tertiary",
            "dotted",
          ),
        ],
        markers: [
          curveMarker(
            `Active R_L/Z₀ = ${fmtSci(rNormActive)} (η_tx = ${fmtSci(transActive * 100)}%)`,
            rNormActive,
            transActive * 100,
          ),
          curveMarker(
            "Matched point R_L/Z₀ = 1 (100% if X_L = 0)",
            1,
            100,
            "secondary",
          ),
        ],
        tableHeaders: [
          "Load R_L/Z₀",
          "Active η_tx (%)",
          "Resistive η_tx (%)",
          "Active |Γ|",
        ],
        tableRows: idxs.map((idx) => [
          fmtSci(activePts[idx].x),
          fmtSci(activePts[idx].y),
          fmtSci(resPts[idx].y),
          fmtSci(gammaVals[idx]),
        ]),
      };
    }

    case "fea-cfd-mesh-gci-cfl-peclet": {
      if (v.phiFine === 0 || v.refinementRatio <= 1) return null;
      const pLogR = v.orderP * Math.log(v.refinementRatio);
      const rpMinus1 = Math.expm1(pLogR);
      if (!Number.isFinite(rpMinus1) || rpMinus1 <= 0) return null;
      const deltaPhi = v.phiFine - v.phiMedium;
      const e21 = Math.abs(deltaPhi / v.phiFine);
      const gciActive = ((v.safetyFactor * e21) / rpMinus1) * 100;
      const phiExt = v.phiFine + deltaPhi / rpMinus1;
      const cfl = (v.velocityMs * v.timeStepS) / v.cellDxM;
      const pecletCell = (v.velocityMs * v.cellDxM) / v.diffusivityM2S;
      if (
        !Number.isFinite(gciActive) ||
        !Number.isFinite(phiExt) ||
        !Number.isFinite(cfl) ||
        !Number.isFinite(pecletCell)
      )
        return null;

      const xMin = Math.min(1.2, 1 + 0.5 * (v.refinementRatio - 1));
      const xMax = Math.max(3.5, v.refinementRatio * 1.4);
      if (!Number.isFinite(xMin) || !Number.isFinite(xMax) || xMax <= xMin)
        return null;

      const evalGci = (r: number, p: number) => {
        const den = Math.expm1(p * Math.log(r));
        if (!Number.isFinite(den) || den <= 0) return Number.POSITIVE_INFINITY;
        return ((v.safetyFactor * e21) / den) * 100;
      };
      const gciP1Active = evalGci(v.refinementRatio, 1);
      const yCap = Math.max(gciActive * 4.5, gciP1Active * 1.3, 2.5);
      if (!Number.isFinite(yCap) || yCap <= 0) return null;

      const nPts = 52;
      const rSet = new Set<number>([xMin, xMax, v.refinementRatio]);
      for (let i = 1; i < nPts; i += 1) {
        rSet.add(xMin + (i / nPts) * (xMax - xMin));
      }
      const rGrid = Array.from(rSet).sort((a, b) => a - b);
      const activePts: CurvePoint[] = [];
      const order1Pts: CurvePoint[] = [];
      const denomVals: number[] = [];
      for (const r of rGrid) {
        const gAct = Math.min(yCap, evalGci(r, v.orderP));
        const gOne = Math.min(yCap, evalGci(r, 1));
        const den = Math.expm1(v.orderP * Math.log(r));
        if (
          !Number.isFinite(gAct) ||
          !Number.isFinite(gOne) ||
          !Number.isFinite(den)
        )
          return null;
        activePts.push({ x: r, y: gAct });
        order1Pts.push({ x: r, y: gOne });
        denomVals.push(den);
      }
      const refPts: CurvePoint[] = [
        { x: xMin, y: 1 },
        { x: xMax, y: 1 },
      ];
      const yMax =
        Math.max(
          1.5,
          gciActive,
          ...activePts.map((pt) => pt.y),
          ...order1Pts.map((pt) => pt.y),
        ) * 1.08;
      if (!Number.isFinite(yMax) || yMax <= 0) return null;

      const markers: CurveMarker[] = [
        curveMarker(
          `Active r = ${fmtSci(v.refinementRatio)} (GCI₂₁ = ${fmtSci(gciActive)}%)`,
          v.refinementRatio,
          gciActive,
        ),
      ];
      if (Number.isFinite(gciP1Active) && gciP1Active <= yCap) {
        markers.push(
          curveMarker(
            `First-order p = 1 at r = ${fmtSci(v.refinementRatio)} (${fmtSci(gciP1Active)}%)`,
            v.refinementRatio,
            gciP1Active,
            "secondary",
          ),
        );
      }
      const cflFlag =
        cfl <= 1 ? "CFL ≤ 1 (explicit stable)" : "CFL > 1 (explicit unstable)";
      const peFlag =
        pecletCell <= 2
          ? "Pe_c ≤ 2 (oscillation-free central)"
          : "Pe_c > 2 (upwind recommended)";
      const idxs = sampleIndices(activePts.length);
      return {
        title: "Grid Convergence Index GCI₂₁ vs. refinement ratio r",
        caption: `At r = ${fmtSci(v.refinementRatio)} and order p = ${fmtSci(v.orderP)}, GCI₂₁ = ${fmtSci(gciActive)}% with Richardson estimate φ_ext = ${fmtSci(phiExt)}. Stability checks: CFL = ${fmtSci(cfl)} (${cflFlag}); Pe_c = ${fmtSci(pecletCell)} (${peFlag}). Synthetic teaching model only.`,
        xLabel: "Grid refinement ratio r = h₂/h₁",
        yLabel: "Grid Convergence Index GCI₂₁ (%)",
        xMin,
        xMax,
        yMin: 0,
        yMax,
        series: [
          curveSeries(
            `Active order p = ${fmtSci(v.orderP)} GCI₂₁(r)`,
            activePts,
          ),
          curveSeries(
            "First-order reference (p = 1)",
            order1Pts,
            "secondary",
            "dashed",
          ),
          curveSeries(
            "Synthetic 1% mesh-uncertainty reference",
            refPts,
            "tertiary",
            "dotted",
          ),
        ],
        markers,
        tableHeaders: [
          "Refinement r",
          "Active p GCI₂₁ (%)",
          "Order p=1 GCI (%)",
          "r^p − 1",
        ],
        tableRows: idxs.map((idx) => [
          fmtSci(activePts[idx].x),
          fmtSci(activePts[idx].y),
          fmtSci(order1Pts[idx].y),
          fmtSci(denomVals[idx]),
        ]),
      };
    }

    case "uncertainty-propagation-sigfigs": {
      const relSqA = ((v.exponentA * v.absUncA) / v.valueA) ** 2;
      const relSqB = ((v.exponentB * v.absUncB) / v.valueB) ** 2;
      const bPct = (v.absUncB / v.valueB) * 100;
      const relPct = Math.sqrt(relSqA + relSqB) * 100;
      if (
        !Number.isFinite(relSqA) ||
        !Number.isFinite(relSqB) ||
        !Number.isFinite(bPct) ||
        !Number.isFinite(relPct)
      )
        return null;
      const xMax = Math.max(bPct * 3, 5);
      const aOnlyPct = Math.sqrt(relSqA) * 100;
      const n = 48;
      const combined: CurvePoint[] = [];
      const aOnly: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const x = (i / n) * xMax;
        const y = Math.sqrt(relSqA + (v.exponentB * (x / 100)) ** 2) * 100;
        if (!Number.isFinite(y)) return null;
        combined.push({ x, y });
        aOnly.push({ x, y: aOnlyPct });
      }
      const yMax = Math.max(combined[n].y, aOnlyPct) * 1.05;
      if (!Number.isFinite(yMax) || yMax <= 0) return null;
      const idxs = sampleIndices(combined.length);
      return {
        title:
          "Combined relative uncertainty u_q/q vs. input B relative uncertainty",
        caption: `With n = ${fmtSci(v.exponentA)} and m = ${fmtSci(v.exponentB)}, the current input B relative uncertainty of ${fmtSci(bPct)} % gives a combined relative standard uncertainty of ${fmtSci(relPct)} % (input A contributes ${fmtSci(aOnlyPct)} %). Expanded uncertainty is k·u_q with k = ${fmtSci(v.coverageFactor)}. Synthetic teaching model only.`,
        xLabel: "Input B relative uncertainty u_B/B (%)",
        yLabel: "Relative standard uncertainty u_q/q (%)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax,
        series: [
          curveSeries("Combined u_q/q", combined, "primary", "solid"),
          curveSeries(
            "Input A contribution only",
            aOnly,
            "secondary",
            "dashed",
          ),
        ],
        markers: [
          curveMarker(
            `Current u_B/B = ${fmtSci(bPct)} %`,
            bPct,
            Math.sqrt(relSqA + relSqB) * 100,
            "accent",
          ),
        ],
        tableHeaders: [
          "u_B/B (%)",
          "Combined u_q/q (%)",
          "Input A contribution (%)",
        ],
        tableRows: idxs.map((idx) => [
          fmt(combined[idx].x),
          fmt(combined[idx].y),
          fmt(aOnly[idx].y),
        ]),
      };
    }

    default:
      return null;
  }
}
