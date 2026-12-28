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

export function buildAutonomousCurve(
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
            curveSeries("S&H settling error log₁₀(2^N·e^(−t/τ))", errPts),
            curveSeries(
              "0.5 LSB target (−0.301)",
              halfPts,
              "secondary",
              "dashed",
            ),
          ],
          markers: [
            curveMarker(
              `t₁/₂LSB = ${fmt(tHalfLsb)} μs`,
              tHalfLsb,
              Math.log10(0.5),
            ),
          ],
          tableHeaders: ["Time t (μs)", "log₁₀(Error/LSB)", "Error (LSB)"],
          tableRows: idxs.map((idx) => [
            fmt(errPts[idx].x),
            fmt(errPts[idx].y),
            fmt(Math.pow(10, errPts[idx].y)),
          ]),
        };
      }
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
        series: [curveSeries("Ideal SQNR = 6.02N + 1.76 dB", sqnrPts)],
        markers: [
          curveMarker(
            `Active N = ${v.bits} bits (${fmt(sqnrActive)} dB)`,
            v.bits,
            sqnrActive,
          ),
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
        series: [curveSeries("Dynamic power Pdyn(f) (mW)", pPts)],
        markers: [
          curveMarker(
            `Active target fclk = ${fmt(fClkMhz)} MHz (${fmt(pClk)} mW)`,
            fClkMhz,
            pClk,
          ),
          curveMarker(
            `Max timing-clean fmax = ${fmt(fMaxMhz)} MHz (${fmt(pMaxClean)} mW)`,
            fMaxMhz,
            pMaxClean,
            "secondary",
          ),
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
          curveSeries("Roofline min(Ppeak, I·Bmem)", roofPts),
          curveSeries(
            `Peak compute ceiling Ppeak = ${fmt(v.peakGflops)} GFLOP/s`,
            ceilPts,
            "secondary",
            "dashed",
          ),
        ],
        markers: [
          curveMarker(
            `Active I = ${fmt(v.intensity)} FLOP/B (${fmt(attainable)} GFLOP/s)`,
            v.intensity,
            attainable,
          ),
          curveMarker(
            `Ridge point I* = ${fmt(ridgeI)} FLOP/B`,
            ridgeI,
            v.peakGflops,
            "secondary",
          ),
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
          curveSeries("UCB(x) = μ(x) + κσ(x)", ucbPts),
          curveSeries(
            "Surrogate posterior mean μ(x)",
            meanPts,
            "secondary",
            "dashed",
          ),
          curveSeries(
            "Lower confidence bound μ(x) − κσ(x)",
            lowerPts,
            "tertiary",
            "dotted",
          ),
        ],
        markers: [
          curveMarker(
            `Argmax UCB x* = ${fmtSci(xArgmax)} (UCB = ${fmtSci(ucbArgmax)})`,
            xArgmax,
            ucbArgmax,
          ),
          curveMarker(
            `Mean peak xμ = ${fmtSci(xMeanMax)} (μ = ${fmtSci(meanMax)})`,
            xMeanMax,
            meanMax,
            "secondary",
          ),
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
          curveSeries(
            `Active transfer I_D(V_GS) (k_n = ${fmtSci(v.kN)} mA/V²)`,
            idPts,
          ),
          curveSeries(
            `Half-sizing reference (0.5·k_n = ${fmtSci(0.5 * v.kN)} mA/V²)`,
            halfKnPts,
            "secondary",
            "dashed",
          ),
        ],
        markers: [
          curveMarker(
            `Active V_GS = ${fmtSci(v.vGs)} V (I_D = ${fmtSci(iDActive)} mA)`,
            v.vGs,
            iDActive,
          ),
          curveMarker(
            `Threshold V_th = ${fmtSci(v.vTh)} V`,
            v.vTh,
            0,
            "secondary",
          ),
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
          curveSeries(
            `Active baseline B = ${fmtSci(v.baselineMm)} mm (δz ∝ z²)`,
            dzPts,
          ),
          curveSeries(
            `Double-baseline reference 2B = ${fmtSci(2 * v.baselineMm)} mm`,
            doubleBasePts,
            "secondary",
            "dashed",
          ),
        ],
        markers: [
          curveMarker(
            `Active z = ${fmtSci(v.depthM)} m (δz = ${fmtSci(dzActive)} mm)`,
            v.depthM,
            dzActive,
          ),
          curveMarker(
            `2× standoff z = ${fmtSci(xMax)} m (δz = ${fmtSci(dzMax)} mm)`,
            xMax,
            dzMax,
            "secondary",
          ),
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

    case "algo-complexity-amdahl-roofline-queue": {
      if (
        !Number.isInteger(v.workers) ||
        v.workers < 1 ||
        v.arrivalRate >= v.serviceRate
      )
        return null;
      const slack = v.serviceRate - v.arrivalRate;
      const rhoActive = v.arrivalRate / v.serviceRate;
      if (
        !Number.isFinite(slack) ||
        slack <= 0 ||
        !Number.isFinite(rhoActive) ||
        rhoActive >= 1
      )
        return null;
      const wActive = 1 / slack;
      const wqActive = rhoActive / slack;
      const lActive = v.arrivalRate / slack;
      const serviceFloor = 1 / v.serviceRate;
      const speedup = 1 / (1 - v.parallelFrac + v.parallelFrac / v.workers);
      const ridgeI = v.peakGflops / v.memBwGbs;
      const attainable = Math.min(v.peakGflops, v.arithIntensity * v.memBwGbs);
      if (
        !Number.isFinite(wActive) ||
        !Number.isFinite(wqActive) ||
        !Number.isFinite(lActive) ||
        !Number.isFinite(serviceFloor) ||
        !Number.isFinite(ridgeI) ||
        !Number.isFinite(attainable)
      )
        return null;

      const xMax = Math.max(0.9, Math.min(0.99, rhoActive));
      const nPts = 52;
      const rhoSet = new Set<number>([0, xMax, rhoActive]);
      if (0.8 <= xMax) rhoSet.add(0.8);
      for (let i = 1; i < nPts; i += 1) rhoSet.add((i / nPts) * xMax);
      const rhoGrid = Array.from(rhoSet).sort((a, b) => a - b);

      const wPts: CurvePoint[] = [];
      const wqPts: CurvePoint[] = [];
      const lVals: number[] = [];
      for (const rho of rhoGrid) {
        const w = 1 / (v.serviceRate * (1 - rho));
        const wq = rho / (v.serviceRate * (1 - rho));
        const l = rho / (1 - rho);
        if (!Number.isFinite(w) || !Number.isFinite(wq) || !Number.isFinite(l))
          return null;
        wPts.push({ x: rho, y: w });
        wqPts.push({ x: rho, y: wq });
        lVals.push(l);
      }
      const floorPts: CurvePoint[] = [
        { x: 0, y: serviceFloor },
        { x: xMax, y: serviceFloor },
      ];
      const yMax =
        Math.max(wPts[wPts.length - 1].y, wActive, serviceFloor) * 1.08;
      if (!Number.isFinite(yMax) || yMax <= 0) return null;

      const markers: CurveMarker[] = [
        curveMarker(
          `Active ρ = ${fmtSci(rhoActive)} (W = ${fmtSci(wActive)} h, L = ${fmtSci(lActive)})`,
          rhoActive,
          wActive,
        ),
      ];
      if (0.8 <= xMax) {
        markers.push(
          curveMarker(
            `80% utilization knee ρ = 0.8 (W = ${fmtSci(5 * serviceFloor)} h)`,
            0.8,
            5 * serviceFloor,
            "secondary",
          ),
        );
      }
      const regime =
        v.arithIntensity < ridgeI ? "memory-bound" : "compute-bound";
      const idxs = sampleIndices(wPts.length);
      return {
        title: "M/M/1 autonomous-lab mean response time W vs. utilization ρ",
        caption: `Queue response W = 1/(μ(1 − ρ)) grows steeply as ρ → 1: active ρ = ${fmtSci(rhoActive)} gives W = ${fmtSci(wActive)} h (W_q = ${fmtSci(wqActive)} h, L = ${fmtSci(lActive)} jobs). Paired scaling: Amdahl S(${v.workers}) = ${fmtSci(speedup)}×; roofline ${fmtSci(attainable)} GFLOP/s (${regime}, I* = ${fmtSci(ridgeI)} FLOP/B). Synthetic teaching model only.`,
        xLabel: "Server utilization ρ = λ/μ",
        yLabel: "Mean time in system / queue (h)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax,
        series: [
          curveSeries("Mean response time W(ρ) = 1/(μ(1 − ρ))", wPts),
          curveSeries(
            "Mean queueing wait W_q(ρ) = ρ/(μ(1 − ρ))",
            wqPts,
            "secondary",
            "dashed",
          ),
          curveSeries(
            `Service-time floor 1/μ = ${fmtSci(serviceFloor)} h`,
            floorPts,
            "tertiary",
            "dotted",
          ),
        ],
        markers,
        tableHeaders: [
          "Utilization ρ",
          "Response W (h)",
          "Queue wait W_q (h)",
          "Mean jobs L",
        ],
        tableRows: idxs.map((idx) => [
          fmtSci(wPts[idx].x),
          fmtSci(wPts[idx].y),
          fmtSci(wqPts[idx].y),
          fmtSci(lVals[idx]),
        ]),
      };
    }

    default:
      return null;
  }
}
