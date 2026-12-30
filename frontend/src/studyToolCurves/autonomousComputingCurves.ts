import type { StudyTool } from "../studyTools/shared";
import { curveMarker, curveSeries, fmt, fmtSci, sampleIndices } from "./shared";
import type { CurveMarker, CurvePoint, StudyToolCurve } from "./shared";

export function computeTask2ExactRta(
  c1Ms: number,
  t1Ms: number,
  c2Ms: number,
): number {
  const slack1 = t1Ms - c1Ms;
  if (!Number.isFinite(slack1) || slack1 <= 0) return Number.NaN;
  const ratio = c2Ms / slack1;
  if (!Number.isFinite(ratio)) return Number.NaN;
  const preemptions = Math.max(
    1,
    Math.ceil(ratio - 1e-12 * Math.max(1, ratio)),
  );
  return c2Ms + preemptions * c1Ms;
}

export function buildAutonomousComputingCurve(
  tool: StudyTool,
  v: Record<string, number>,
): StudyToolCurve | null {
  switch (tool.id) {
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

      const xMax = Math.max(0.9, rhoActive);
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

    case "rtos-rms-edf-schedulability-jitter": {
      if (
        !Number.isInteger(v.taskCount) ||
        v.taskCount < 1 ||
        v.t1Ms > v.t2Ms ||
        v.t2Ms > v.t3Ms ||
        v.c1Ms >= v.t1Ms
      )
        return null;
      const u23 = v.c2Ms / v.t2Ms + v.c3Ms / v.t3Ms;
      const uActivePct = (v.c1Ms / v.t1Ms + u23) * 100;
      const rmsBoundPct =
        v.taskCount * Math.expm1(Math.LN2 / v.taskCount) * 100;
      const edfMarginPct = 100 - uActivePct;
      const r1Active = v.c1Ms + v.blockingB1Ms;
      const r2Active = computeTask2ExactRta(v.c1Ms, v.t1Ms, v.c2Ms);
      const r2RatioActivePct = (r2Active / v.t2Ms) * 100;
      if (
        !Number.isFinite(uActivePct) ||
        !Number.isFinite(rmsBoundPct) ||
        !Number.isFinite(r1Active) ||
        !Number.isFinite(r2Active) ||
        !Number.isFinite(r2RatioActivePct)
      )
        return null;

      const xMax = Math.max(v.t1Ms * 0.85, v.c1Ms);
      if (!Number.isFinite(xMax) || xMax <= 0 || xMax >= v.t1Ms) return null;

      const eps = Math.min(1e-4 * v.t1Ms, 1e-4);
      const cSet = new Set<number>([0, v.c1Ms, xMax]);
      const nGrid = 44;
      for (let i = 1; i < nGrid; i += 1) {
        cSet.add((i / nGrid) * xMax);
      }
      for (let k = 1; k <= 8; k += 1) {
        const cJump = v.t1Ms - v.c2Ms / k;
        if (cJump > eps && cJump < xMax - eps) {
          cSet.add(cJump - eps);
          cSet.add(cJump + eps);
        }
      }
      const cGrid = Array.from(cSet).sort((a, b) => a - b);

      const yCap = Math.max(150, uActivePct * 1.15, r2RatioActivePct * 1.15);
      const uPts: CurvePoint[] = [];
      const r2Pts: CurvePoint[] = [];
      const uPctVals: number[] = [];
      const r2RatioPctVals: number[] = [];
      const r2MsVals: number[] = [];
      for (const c1 of cGrid) {
        const uPct = (c1 / v.t1Ms + u23) * 100;
        const r2 = computeTask2ExactRta(c1, v.t1Ms, v.c2Ms);
        const r2RatioPct = (r2 / v.t2Ms) * 100;
        if (
          !Number.isFinite(uPct) ||
          !Number.isFinite(r2) ||
          !Number.isFinite(r2RatioPct)
        )
          return null;
        uPts.push({ x: c1, y: Math.min(yCap, uPct) });
        r2Pts.push({ x: c1, y: Math.min(yCap, r2RatioPct) });
        uPctVals.push(uPct);
        r2RatioPctVals.push(r2RatioPct);
        r2MsVals.push(r2);
      }
      const llLine: CurvePoint[] = [
        { x: 0, y: rmsBoundPct },
        { x: xMax, y: rmsBoundPct },
      ];
      const yMax =
        Math.max(
          105,
          rmsBoundPct,
          ...uPts.map((pt) => pt.y),
          ...r2Pts.map((pt) => pt.y),
        ) * 1.06;
      if (!Number.isFinite(yMax) || yMax <= 0) return null;

      const netFill = v.burstRateFps - v.drainRateFps;
      const ringNote =
        netFill > 0
          ? `ring-buffer overrun headroom = ${fmtSci(v.ringDepth / netFill)} s`
          : `ring buffer sustainable (drain ≥ burst rate)`;
      const rtaNote =
        r1Active <= v.t1Ms && r2Active <= v.t2Ms
          ? `R₁ = ${fmtSci(r1Active)} ms ≤ T₁ and R₂ = ${fmtSci(r2Active)} ms ≤ T₂`
          : `deadline miss flagged (R₁ = ${fmtSci(r1Active)} ms vs T₁ = ${fmtSci(v.t1Ms)} ms; R₂ = ${fmtSci(r2Active)} ms vs T₂ = ${fmtSci(v.t2Ms)} ms)`;
      const idxs = sampleIndices(uPts.length);
      return {
        title:
          "CPU utilization vs. Liu–Layland RMS bound & Task-2 exact RTA ratio",
        caption: `Active C₁ = ${fmtSci(v.c1Ms)} ms gives total U = ${fmtSci(uActivePct)}% vs. Liu–Layland bound ${fmtSci(rmsBoundPct)}% (n = ${v.taskCount}) and EDF margin ${fmtSci(edfMarginPct)}%; ${rtaNote}; ${ringNote}. Synthetic real-time teaching model only.`,
        xLabel: "Control-loop execution time C₁ (ms)",
        yLabel: "Utilization / Task-2 deadline ratio (%)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax,
        series: [
          curveSeries("Total CPU utilization U(C₁) (%)", uPts),
          curveSeries(
            "Task-2 exact RTA ratio R₂(C₁)/T₂ (%)",
            r2Pts,
            "secondary",
            "dashed",
          ),
          curveSeries(
            `Liu–Layland RMS bound (${fmtSci(rmsBoundPct)}%)`,
            llLine,
            "tertiary",
            "dotted",
          ),
        ],
        markers: [
          curveMarker(
            `Active U = ${fmtSci(uActivePct)}% at C₁ = ${fmtSci(v.c1Ms)} ms`,
            v.c1Ms,
            uActivePct,
          ),
          curveMarker(
            `Active R₂/T₂ = ${fmtSci(r2RatioActivePct)}% (R₂ = ${fmtSci(r2Active)} ms)`,
            v.c1Ms,
            r2RatioActivePct,
            "secondary",
          ),
        ],
        tableHeaders: [
          "Control C₁ (ms)",
          "Total U (%)",
          "R₂ (ms)",
          "R₂/T₂ (%)",
        ],
        tableRows: idxs.map((idx) => [
          fmtSci(uPts[idx].x),
          fmtSci(uPctVals[idx]),
          fmtSci(r2MsVals[idx]),
          fmtSci(r2RatioPctVals[idx]),
        ]),
      };
    }

    default:
      return null;
  }
}
