import type { StudyTool } from "../studyTools/shared";
import { curveMarker, curveSeries, fmt, fmtSci, sampleIndices } from "./shared";
import type {
  CurveMarker,
  CurvePoint,
  CurveSeries,
  StudyToolCurve,
} from "./shared";

export function solveScalarDare(
  a: number,
  g: number,
  q: number,
  r: number,
): number {
  const g2 = g * g;
  const beta = r * (1 - a * a) - q * g2;
  if (!Number.isFinite(g2) || g2 <= 0 || !Number.isFinite(beta))
    return Number.NaN;
  if (q === 0) return beta < 0 ? -beta / g2 : 0;
  const disc = beta * beta + 4 * g2 * q * r;
  if (!Number.isFinite(disc) || disc < 0) return Number.NaN;
  const root = Math.sqrt(disc);
  return beta <= 0 ? (-beta + root) / (2 * g2) : (2 * q * r) / (beta + root);
}

export function buildAutonomousRoboticsCurve(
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
        curveMarker(
          `2% settling ts ≈ ${fmt(ts)} s`,
          ts,
          evalY(ts),
          "secondary",
        ),
      ];
      if (z < 1) {
        const tp = Math.PI / (wn * Math.sqrt(1 - z * z));
        markers.unshift(curveMarker(`Peak tp = ${fmt(tp)} s`, tp, evalY(tp)));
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
          curveSeries("Step response y(t)", stepPts),
          curveSeries("Unit reference (1.0)", refLine, "tertiary", "dashed"),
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
        series: [curveSeries("|Z(f)| (clipped at display cap)", zPts)],
        markers: [
          curveMarker(
            `Active f = ${fmt(v.frequency)} Hz`,
            logFAct,
            Math.min(cap, zActive),
          ),
          curveMarker(
            `Resonance f0 = ${fmt(f0)} Hz`,
            logF0,
            v.resistance,
            "secondary",
          ),
        ],
        tableHeaders: ["log₁₀(f/Hz)", "f (Hz)", "|Z| (Ω)"],
        tableRows: idxs.map((idx) => [
          fmt(zPts[idx].x),
          fmt(10 ** zPts[idx].x),
          fmt(zPts[idx].y),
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
        curveMarker(
          `f−3dB = ${fmt(f3dbKhz)} kHz`,
          Math.log10(f3dbKhz),
          gain0Db - 3.01,
        ),
      ];
      const logFp = Math.log10(fFpKhz);
      if (logFp >= logMin && logFp <= logMax) {
        const magAtFp =
          20 * Math.log10(signalGain / Math.hypot(1, fFpKhz / f3dbKhz));
        markers.push(
          curveMarker(
            `Slew-rate fFP = ${fmt(fFpKhz)} kHz`,
            logFp,
            magAtFp,
            "tertiary",
          ),
        );
      }
      const series: CurveSeries[] = [
        curveSeries("Closed-loop |ACL(f)| (dB)", clPts),
        ...(clippedOl.length >= 2
          ? [
              curveSeries(
                "Open-loop GBW ceiling (dB)",
                clippedOl,
                "secondary",
                "dashed",
              ),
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
        curveMarker(
          `Task A start = ${fmt(v.startA)} min`,
          v.startA,
          1,
          "primary",
        ),
        curveMarker(
          `Task B start = ${fmt(v.startB)} min`,
          v.startB,
          0.85,
          "tertiary",
        ),
      ];
      if (overlap > 0) {
        const ovMid = (ovStart + ovEnd) / 2;
        markers.push(
          curveMarker(
            `Conflict midpoint = ${fmt(ovMid)} min (${fmt(overlap)} min)`,
            ovMid,
            2,
          ),
        );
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
          curveSeries("Task A occupancy (0/1)", taskAPts),
          curveSeries(
            "Task B occupancy (0/0.85)",
            taskBPts,
            "tertiary",
            "dashed",
          ),
          curveSeries(
            "Simultaneous conflict (0/2)",
            conflictPts,
            "secondary",
            "dotted",
          ),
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
          curveSeries("Manipulability |det(J)| = L₁L₂|sin θ₂|", manipPts),
        ],
        markers: [
          curveMarker(
            `Active |θ₂| = ${fmt(absTheta2)}° (|det J| = ${fmt(detActive)} m²)`,
            absTheta2,
            detActive,
          ),
          curveMarker("Extended singularity (θ₂ = 0°)", 0, 0, "secondary"),
          curveMarker("Folded singularity (θ₂ = 180°)", 180, 0, "secondary"),
        ],
        tableHeaders: ["Elbow |θ₂| (°)", "|det(J)| (m²)", "% of peak L₁L₂"],
        tableRows: idxs.map((idx) => [
          fmt(manipPts[idx].x),
          fmt(manipPts[idx].y),
          fmt((manipPts[idx].y / peakDet) * 100),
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
        curveMarker(
          `Active V = ${fmtSci(v.V)} m/min (T_life = ${fmtSci(tActive)} min)`,
          v.V,
          tActive,
        ),
      ];
      const vPlus20 = 1.2 * v.V;
      if (vPlus20 <= xMax) {
        const tPlus20 = (v.cTaylor / vPlus20) ** (1 / v.nTaylor);
        if (Number.isFinite(tPlus20)) {
          markers.push(
            curveMarker(
              `+20% speed (${fmtSci(vPlus20)} m/min → ${fmtSci(tPlus20)} min)`,
              vPlus20,
              tPlus20,
              "secondary",
            ),
          );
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
          curveSeries(
            `Taylor life T(V) = (C/V)^(1/n) (n = ${fmtSci(v.nTaylor)})`,
            taylorPts,
          ),
          curveSeries(
            "Inverse-linear reference T_active·(V_active/V) (n = 1)",
            refPts,
            "secondary",
            "dashed",
          ),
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

    case "power-buck-mosfet-bldc-drive": {
      if (v.voutV > v.vinV || v.tJMaxC <= v.ambientC) return null;
      const lF = v.inductanceUh * v.freqKhz * 1e-3;
      const swDuty = v.tSwitchNs * v.freqKhz * 1e-6;
      if (
        !Number.isFinite(lF) ||
        lF <= 0 ||
        !Number.isFinite(swDuty) ||
        swDuty > 1
      )
        return null;
      const duty = v.voutV / v.vinV;
      const deltaIL = (v.voutV * (1 - duty)) / lF;
      const ccmMarginA = v.ioutA - 0.5 * deltaIL;
      const rdsOnOhm = v.rdsOnMohm * 1e-3;
      const evalLoss = (iA: number) =>
        duty * iA * iA * rdsOnOhm + 0.5 * v.vinV * iA * swDuty;
      const evalTj = (iA: number) => v.ambientC + evalLoss(iA) * v.rThetaJaCW;
      const pActive = evalLoss(v.ioutA);
      const tJActive = evalTj(v.ioutA);
      if (
        !Number.isFinite(deltaIL) ||
        !Number.isFinite(pActive) ||
        !Number.isFinite(tJActive)
      )
        return null;

      const quadA = duty * rdsOnOhm * v.rThetaJaCW;
      const quadB = 0.5 * v.vinV * swDuty * v.rThetaJaCW;
      const deltaTAvail = v.tJMaxC - v.ambientC;
      let iLimit: number | null = null;
      if (quadA > 0) {
        const disc = quadB * quadB + 4 * quadA * deltaTAvail;
        if (Number.isFinite(disc) && disc >= 0) {
          const root = (-quadB + Math.sqrt(disc)) / (2 * quadA);
          if (Number.isFinite(root) && root > 0) iLimit = root;
        }
      } else if (quadB > 0) {
        const root = deltaTAvail / quadB;
        if (Number.isFinite(root) && root > 0) iLimit = root;
      }

      const iLimitWindow =
        iLimit !== null && iLimit <= Math.max(v.ioutA * 5, 25)
          ? iLimit * 1.25
          : 0;
      const xMax = Math.max(v.ioutA * 1.8, iLimitWindow, 2);
      if (!Number.isFinite(xMax) || xMax <= 0) return null;

      const nPts = 52;
      const iSet = new Set<number>([0, xMax, v.ioutA]);
      if (iLimit !== null && iLimit <= xMax) iSet.add(iLimit);
      for (let i = 1; i < nPts; i += 1) {
        iSet.add((i / nPts) * xMax);
      }
      const iGrid = Array.from(iSet).sort((a, b) => a - b);
      const tjPts: CurvePoint[] = [];
      const lossVals: number[] = [];
      for (const iA of iGrid) {
        const p = evalLoss(iA);
        const tj = v.ambientC + p * v.rThetaJaCW;
        if (!Number.isFinite(p) || !Number.isFinite(tj)) return null;
        tjPts.push({ x: iA, y: tj });
        lossVals.push(p);
      }
      const limitLine: CurvePoint[] = [
        { x: 0, y: v.tJMaxC },
        { x: xMax, y: v.tJMaxC },
      ];
      const yMin = v.ambientC >= 0 ? 0 : Math.floor(v.ambientC - 10);
      const yMax =
        Math.max(v.tJMaxC, tjPts[tjPts.length - 1].y, tJActive, yMin + 10) *
        1.08;
      if (!Number.isFinite(yMax) || yMax <= yMin) return null;

      const markers: CurveMarker[] = [
        curveMarker(
          `Active I_out = ${fmtSci(v.ioutA)} A (T_J = ${fmtSci(tJActive)} °C)`,
          v.ioutA,
          tJActive,
        ),
      ];
      if (iLimit !== null && iLimit <= xMax) {
        markers.push(
          curveMarker(
            `T_J,max limit I_lim = ${fmtSci(iLimit)} A (${fmtSci(v.tJMaxC)} °C)`,
            iLimit,
            v.tJMaxC,
            "secondary",
          ),
        );
      }
      const modeText =
        ccmMarginA > 0
          ? `CCM margin ${fmtSci(ccmMarginA)} A`
          : `DCM boundary/entry (${fmtSci(ccmMarginA)} A)`;
      const idxs = sampleIndices(tjPts.length);
      return {
        title: "MOSFET junction temperature T_J vs. load current I_out",
        caption: `Ideal buck D = ${fmtSci(duty)} with ΔI_L = ${fmtSci(deltaIL)} A (${modeText}). At I_out = ${fmtSci(v.ioutA)} A, P_tot = ${fmtSci(pActive)} W produces T_J = ${fmtSci(tJActive)} °C (margin ${fmtSci(v.tJMaxC - tJActive)} °C to T_J,max = ${fmtSci(v.tJMaxC)} °C). Synthetic teaching model only.`,
        xLabel: "Load current I_out (A)",
        yLabel: "Junction temperature T_J (°C)",
        xMin: 0,
        xMax,
        yMin,
        yMax,
        series: [
          curveSeries(
            `MOSFET junction temperature T_J(I_out) (R_θJA = ${fmtSci(v.rThetaJaCW)} °C/W)`,
            tjPts,
          ),
          curveSeries(
            `Maximum junction limit T_J,max = ${fmtSci(v.tJMaxC)} °C`,
            limitLine,
            "secondary",
            "dashed",
          ),
        ],
        markers,
        tableHeaders: [
          "Load current I_out (A)",
          "MOSFET loss P_tot (W)",
          "Junction T_J (°C)",
        ],
        tableRows: idxs.map((idx) => [
          fmtSci(tjPts[idx].x),
          fmtSci(lossVals[idx]),
          fmtSci(tjPts[idx].y),
        ]),
      };
    }

    case "control-lqr-kalman-mpc-horizon": {
      if (
        v.inputB === 0 ||
        v.measC === 0 ||
        !Number.isInteger(v.horizonN) ||
        v.horizonN < 4
      )
        return null;
      const evalClosedLoop = (q: number, r: number) => {
        const s = solveScalarDare(v.plantA, v.inputB, q, r);
        const den = r + v.inputB * v.inputB * s;
        if (!Number.isFinite(s) || !Number.isFinite(den) || den <= 0)
          return null;
        return {
          s,
          k: (v.plantA * v.inputB * s) / den,
          aCl: (v.plantA * r) / den,
        };
      };
      const active = evalClosedLoop(v.qWeight, v.rWeight);
      const fast = evalClosedLoop(v.qWeight * 10, v.rWeight);
      const slow = evalClosedLoop(v.qWeight * 0.1, v.rWeight);
      const pPrior = solveScalarDare(v.plantA, v.measC, v.procVarW, v.measVarV);
      const denomKal = v.measVarV + v.measC * v.measC * pPrior;
      if (
        !active ||
        !fast ||
        !slow ||
        !Number.isFinite(pPrior) ||
        !Number.isFinite(denomKal) ||
        denomKal <= 0
      )
        return null;
      const lKal = (v.measC * pPrior) / denomKal;
      const pPost = (v.measVarV * pPrior) / denomKal;

      const activePts: CurvePoint[] = [];
      const fastPts: CurvePoint[] = [];
      const slowPts: CurvePoint[] = [];
      for (let k = 0; k <= v.horizonN; k += 1) {
        const yA = v.x0 * active.aCl ** k;
        const yF = v.x0 * fast.aCl ** k;
        const yS = v.x0 * slow.aCl ** k;
        if (
          !Number.isFinite(yA) ||
          !Number.isFinite(yF) ||
          !Number.isFinite(yS)
        )
          return null;
        activePts.push({ x: k, y: yA });
        fastPts.push({ x: k, y: yF });
        slowPts.push({ x: k, y: yS });
      }
      const allY = [...activePts, ...fastPts, ...slowPts].map((pt) => pt.y);
      const rawMin = Math.min(0, ...allY);
      const rawMax = Math.max(0, ...allY);
      const pad = Math.max((rawMax - rawMin) * 0.12, 0.25);
      const yMin = rawMin - pad;
      const yMax = rawMax + pad;
      const xN = activePts[activePts.length - 1].y;
      const idxs = sampleIndices(activePts.length);
      return {
        title: "Closed-loop LQR state-error decay x_k vs. step k (Q/R tuning)",
        caption: `DARE LQR places closed-loop pole at a_cl = ${fmtSci(active.aCl)} (K = ${fmtSci(active.k)}), driving x₀ = ${fmtSci(v.x0)} to x_${v.horizonN} = ${fmtSci(xN)}. Higher Q/R (10×) tightens the pole to ${fmtSci(fast.aCl)}; lower Q/R (0.1×) relaxes it to ${fmtSci(slow.aCl)}. Paired Kalman filter: L = ${fmtSci(lKal)}, P⁺ = ${fmtSci(pPost)}. Synthetic teaching model only.`,
        xLabel: "Discrete step k",
        yLabel: "Closed-loop state error x_k",
        xMin: 0,
        xMax: v.horizonN,
        yMin,
        yMax,
        zeroLineY: true,
        series: [
          curveSeries(
            `Active Q/R = ${fmtSci(v.qWeight / v.rWeight)} (a_cl = ${fmtSci(active.aCl)})`,
            activePts,
          ),
          curveSeries(
            `Aggressive 10× Q/R (a_cl = ${fmtSci(fast.aCl)})`,
            fastPts,
            "secondary",
            "dashed",
          ),
          curveSeries(
            `Conservative 0.1× Q/R (a_cl = ${fmtSci(slow.aCl)})`,
            slowPts,
            "tertiary",
            "dotted",
          ),
        ],
        markers: [
          curveMarker(`Initial state x₀ = ${fmtSci(v.x0)}`, 0, v.x0),
          curveMarker(
            `Horizon k = ${v.horizonN} (x_N = ${fmtSci(xN)})`,
            v.horizonN,
            xN,
            "secondary",
          ),
        ],
        tableHeaders: ["Step k", "Active x_k", "10× Q/R x_k", "0.1× Q/R x_k"],
        tableRows: idxs.map((idx) => [
          fmtSci(activePts[idx].x),
          fmtSci(activePts[idx].y),
          fmtSci(fastPts[idx].y),
          fmtSci(slowPts[idx].y),
        ]),
      };
    }

    case "servo-actuator-torque-inertia": {
      const omega = (v.maxSpeedRpm * 2 * Math.PI) / 60;
      const alpha = omega / v.accelTime;
      if (!Number.isFinite(alpha)) return null;
      const nOpt = Math.sqrt(v.loadInertia / v.motorInertia);
      const nMin = Math.max(0.5, Math.min(v.gearRatio, nOpt) / 5);
      const nMax = Math.max(v.gearRatio, nOpt) * 2;
      if (!Number.isFinite(nMin) || !Number.isFinite(nMax) || nMax <= nMin)
        return null;
      const torqueAt = (ratioN: number) => {
        const scale = ratioN * v.gearEfficiency;
        const acc = (v.loadInertia * alpha + v.loadTorque) / scale;
        const cruise = v.loadTorque / scale;
        const dec = (v.loadTorque - v.loadInertia * alpha) / scale;
        const cycle = 2 * v.accelTime + v.cruiseTime + v.dwellTime;
        const rms = Math.sqrt(
          (acc ** 2 * v.accelTime +
            cruise ** 2 * v.cruiseTime +
            dec ** 2 * v.accelTime) /
            cycle,
        );
        return { acc, rms };
      };
      const n = 48;
      const peakPts: CurvePoint[] = [];
      const rmsPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const x = nMin + ((nMax - nMin) * i) / n;
        const { acc, rms } = torqueAt(x);
        if (!Number.isFinite(acc) || !Number.isFinite(rms)) return null;
        peakPts.push({ x, y: acc });
        rmsPts.push({ x, y: rms });
      }
      const current = torqueAt(v.gearRatio);
      const yMax = Math.max(peakPts[0].y, current.acc) * 1.08;
      if (!Number.isFinite(yMax) || yMax <= 0) return null;
      const markers: CurveMarker[] = [
        curveMarker(
          `Design N = ${fmtSci(v.gearRatio)} (T_rms = ${fmtSci(current.rms)} N·m)`,
          v.gearRatio,
          current.rms,
          "accent",
        ),
      ];
      if (nOpt >= nMin && nOpt <= nMax) {
        markers.push(
          curveMarker(
            `Inertia match N_opt = ${fmtSci(nOpt)}`,
            nOpt,
            torqueAt(nOpt).rms,
            "secondary",
          ),
        );
      }
      const idxs = sampleIndices(peakPts.length);
      return {
        title: "Motor peak and RMS torque vs. gear ratio",
        caption: `At N = ${fmtSci(v.gearRatio)} the reflected inertia is ${fmtSci(v.loadInertia / v.gearRatio ** 2)} kg·m² (ratio ${fmtSci(v.loadInertia / v.gearRatio ** 2 / v.motorInertia)}× motor inertia), giving peak acceleration torque ${fmtSci(current.acc)} N·m and RMS torque ${fmtSci(current.rms)} N·m. Inertia matching would use N_opt = ${fmtSci(nOpt)}. Synthetic teaching model only.`,
        xLabel: "Gear ratio N (×)",
        yLabel: "Motor torque (N·m)",
        xMin: nMin,
        xMax: nMax,
        yMin: 0,
        yMax,
        series: [
          curveSeries("Peak acceleration torque", peakPts, "primary", "solid"),
          curveSeries("RMS torque", rmsPts, "secondary", "dashed"),
        ],
        markers,
        tableHeaders: [
          "Gear ratio N",
          "Peak accel torque (N·m)",
          "RMS torque (N·m)",
        ],
        tableRows: idxs.map((idx) => [
          fmt(peakPts[idx].x),
          fmt(peakPts[idx].y),
          fmt(rmsPts[idx].y),
        ]),
      };
    }

    default:
      return null;
  }
}
