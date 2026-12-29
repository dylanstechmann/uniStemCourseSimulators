import type { StudyTool } from "../studyTools/shared";
import { curveMarker, curveSeries, fmt, fmtSci, sampleIndices } from "./shared";
import type {
  CurveMarker,
  CurvePoint,
  CurveSeries,
  StudyToolCurve,
} from "./shared";

export function buildFoundationalChemAnalyticalCurve(
  tool: StudyTool,
  v: Record<string, number>,
  input: Record<string, string>,
): StudyToolCurve | null {
  switch (tool.id) {
    case "dilution": {
      if (v.stock <= 0 || v.target < 0 || v.target > v.stock || v.volume <= 0)
        return null;
      const v1Active = (v.target * v.volume) / v.stock;
      if (!Number.isFinite(v1Active)) return null;
      const n = 40;
      const stockPts: CurvePoint[] = [];
      const diluentPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const c2 = (i / n) * v.stock;
        const v1 = (c2 * v.volume) / v.stock;
        stockPts.push({ x: c2, y: v1 });
        diluentPts.push({ x: c2, y: v.volume - v1 });
      }
      const idxs = sampleIndices(stockPts.length);
      return {
        title: "Stock & diluent volumes vs. target concentration",
        caption: `Linear C₁V₁ = C₂V₂ trade-off for final volume V₂ = ${fmt(v.volume)} mL from ${fmt(v.stock)} mM stock; stock volume rises linearly while diluent falls symmetrically.`,
        xLabel: "Target concentration C₂ (mM)",
        yLabel: "Volume (mL)",
        xMin: 0,
        xMax: v.stock,
        yMin: 0,
        yMax: v.volume * 1.06,
        series: [
          curveSeries("Stock volume V₁ = (C₂/C₁)V₂", stockPts),
          curveSeries(
            "Diluent volume V₂ − V₁",
            diluentPts,
            "secondary",
            "dashed",
          ),
        ],
        markers: [
          curveMarker(
            `Active C₂ = ${fmt(v.target)} mM (V₁ = ${fmt(v1Active)} mL)`,
            v.target,
            v1Active,
          ),
        ],
        tableHeaders: ["Target C₂ (mM)", "Stock V₁ (mL)", "Diluent (mL)"],
        tableRows: idxs.map((idx) => [
          fmt(stockPts[idx].x),
          fmt(stockPts[idx].y),
          fmt(diluentPts[idx].y),
        ]),
      };
    }

    case "buffer": {
      if (v.base <= 0 || v.acid <= 0) return null;
      const phActive = v.pka + Math.log10(v.base / v.acid);
      const span = Math.max(2.5, Math.abs(phActive - v.pka) + 0.5);
      const xMin = v.pka - span;
      const xMax = v.pka + span;
      const n = 48;
      const capPts: CurvePoint[] = [];
      const alphaPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const ph = xMin + (i / n) * (xMax - xMin);
        const alpha = 1 / (1 + Math.pow(10, v.pka - ph));
        capPts.push({ x: ph, y: 4 * alpha * (1 - alpha) });
        alphaPts.push({ x: ph, y: alpha });
      }
      const alphaActive = v.base / (v.base + v.acid);
      const betaRelActive = 4 * alphaActive * (1 - alphaActive);
      const idxs = sampleIndices(capPts.length);
      return {
        title: "Van Slyke buffer capacity & conjugate-base fraction",
        caption:
          "Normalized buffer capacity β/βmax = 4α(1 − α) peaks sharply at pH = pKa and drops below 33% beyond pKa ± 1.",
        xLabel: "Solution pH",
        yLabel: "Normalized fraction (0–1)",
        xMin,
        xMax,
        yMin: 0,
        yMax: 1.08,
        series: [
          curveSeries("Relative buffer capacity β/βmax", capPts),
          curveSeries(
            "Deprotonated fraction α = [A⁻]/Ctot",
            alphaPts,
            "secondary",
            "dashed",
          ),
        ],
        markers: [
          curveMarker(
            `Active pH = ${fmt(phActive)} (β/βmax = ${fmt(betaRelActive)})`,
            phActive,
            betaRelActive,
          ),
          curveMarker(
            `pKa = ${fmt(v.pka)} (peak capacity)`,
            v.pka,
            1,
            "tertiary",
          ),
        ],
        tableHeaders: ["pH", "β/βmax", "α = [A⁻]/Ctot"],
        tableRows: idxs.map((idx) => [
          fmt(capPts[idx].x),
          fmt(capPts[idx].y),
          fmt(alphaPts[idx].y),
        ]),
      };
    }

    case "enzyme": {
      if (v.vmax <= 0 || v.km <= 0 || v.substrate < 0) return null;
      const xMax = Math.max(v.km * 5, v.substrate * 1.3, 1);
      const n = 48;
      const mmPts: CurvePoint[] = [];
      const linPts: CurvePoint[] = [];
      const yCap = v.vmax * 1.15;
      for (let i = 0; i <= n; i += 1) {
        const s = (i / n) * xMax;
        mmPts.push({ x: s, y: (v.vmax * s) / (v.km + s) });
        const vLin = (v.vmax / v.km) * s;
        if (vLin <= yCap) linPts.push({ x: s, y: vLin });
      }
      const vActive = (v.vmax * v.substrate) / (v.km + v.substrate);
      const idxs = sampleIndices(mmPts.length);
      return {
        title: "Michaelis–Menten saturation curve",
        caption:
          "Initial velocity approaches Vmax asymptotically; v = Vmax/2 at [S] = Km, departing below the first-order tangent (Vmax/Km)[S].",
        xLabel: "Substrate concentration [S] (μM)",
        yLabel: "Reaction rate v (μM/min)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax: yCap,
        series: [
          curveSeries("Michaelis–Menten v([S])", mmPts),
          curveSeries(
            "First-order tangent (Vmax/Km)[S]",
            linPts,
            "secondary",
            "dashed",
          ),
        ],
        markers: [
          curveMarker(
            `Active [S] = ${fmt(v.substrate)} μM (v = ${fmt(vActive)})`,
            v.substrate,
            vActive,
          ),
          curveMarker(
            `Km = ${fmt(v.km)} μM (Vmax/2)`,
            v.km,
            v.vmax / 2,
            "tertiary",
          ),
        ],
        tableHeaders: ["[S] (μM)", "Rate v (μM/min)", "% of Vmax"],
        tableRows: idxs.map((idx) => [
          fmt(mmPts[idx].x),
          fmt(mmPts[idx].y),
          fmt((mmPts[idx].y / v.vmax) * 100),
        ]),
      };
    }

    case "diffusion": {
      if (v.length < 0 || v.diffusivity <= 0) return null;
      const xMax = Math.max(v.length * 1.5, 50);
      const tMax = (xMax * 1e-6) ** 2 / v.diffusivity;
      if (!Number.isFinite(tMax) || tMax <= 0) return null;
      const n = 44;
      const charPts: CurvePoint[] = [];
      const rms1dPts: CurvePoint[] = [];
      const rms2dPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const lUm = (i / n) * xMax;
        const tChar = (lUm * 1e-6) ** 2 / v.diffusivity;
        charPts.push({ x: lUm, y: tChar });
        rms1dPts.push({ x: lUm, y: tChar / 2 });
        rms2dPts.push({ x: lUm, y: tChar / 4 });
      }
      const tCharActive = (v.length * 1e-6) ** 2 / v.diffusivity;
      const idxs = sampleIndices(charPts.length);
      return {
        title: "Quadratic diffusion timescale vs. distance",
        caption: `Free-space diffusion time scales quadratically with distance (t ∝ L²) at D = ${fmt(v.diffusivity)} m²/s; 1D and 2D ensemble RMS times are 1/2 and 1/4 of L²/D.`,
        xLabel: "Diffusion distance L (μm)",
        yLabel: "Diffusion time t (s)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax: tMax * 1.06,
        series: [
          curveSeries("Characteristic time L²/D", charPts),
          curveSeries("1D RMS time L²/(2D)", rms1dPts, "secondary", "dashed"),
          curveSeries("2D RMS time L²/(4D)", rms2dPts, "tertiary", "dotted"),
        ],
        markers: [
          curveMarker(
            `Active L = ${fmt(v.length)} μm (L²/D = ${fmt(tCharActive)} s)`,
            v.length,
            tCharActive,
          ),
        ],
        tableHeaders: [
          "Distance L (μm)",
          "L²/D (s)",
          "1D RMS (s)",
          "2D RMS (s)",
        ],
        tableRows: idxs.map((idx) => [
          fmt(charPts[idx].x),
          fmt(charPts[idx].y),
          fmt(rms1dPts[idx].y),
          fmt(rms2dPts[idx].y),
        ]),
      };
    }

    case "crystal-diffraction": {
      if (
        v.a <= 0 ||
        v.wavelength <= 0 ||
        v.h < 0 ||
        v.k < 0 ||
        v.l < 0 ||
        !Number.isInteger(v.h) ||
        !Number.isInteger(v.k) ||
        !Number.isInteger(v.l) ||
        (v.h === 0 && v.k === 0 && v.l === 0)
      )
        return null;
      const nActive = v.h * v.h + v.k * v.k + v.l * v.l;
      const norm = Math.hypot(v.h, v.k, v.l);
      const dActive = v.a / norm;
      const sinThetaActive = v.wavelength / (2 * dActive);
      if (
        !Number.isFinite(nActive) ||
        !Number.isFinite(dActive) ||
        dActive <= 0 ||
        !Number.isFinite(sinThetaActive) ||
        sinThetaActive > 1
      )
        return null;
      const twoThetaActive = 2 * Math.asin(sinThetaActive) * (180 / Math.PI);
      const nBraggMax = ((2 * v.a) / v.wavelength) ** 2;
      const baseN = [
        1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 14, 16, 17, 18, 20,
      ];
      const candidateN = baseN.includes(nActive)
        ? baseN
        : [...baseN, nActive].sort((p, q) => p - q);
      const allowedPts: CurvePoint[] = [];
      for (const nVal of candidateN) {
        const s = (v.wavelength * Math.sqrt(nVal)) / (2 * v.a);
        if (Number.isFinite(s) && s <= 1) {
          allowedPts.push({
            x: nVal,
            y: 2 * Math.asin(s) * (180 / Math.PI),
          });
        }
      }
      let pts: CurvePoint[];
      let style: CurveSeries["style"];
      let xMax: number;
      if (allowedPts.length >= 2) {
        pts = allowedPts;
        style = "points";
        xMax = Math.max(pts[pts.length - 1].x, nActive) * 1.08;
      } else {
        const nLo = 0.5;
        const nHi = Math.min(
          nBraggMax,
          Math.max(nActive, Math.min(nActive * 1.4, nBraggMax * 0.98)),
        );
        pts = [];
        const steps = 24;
        for (let i = 0; i <= steps; i += 1) {
          const nVal = nLo + (i / steps) * (nHi - nLo);
          const s = Math.min(1, (v.wavelength * Math.sqrt(nVal)) / (2 * v.a));
          pts.push({ x: nVal, y: 2 * Math.asin(s) * (180 / Math.PI) });
        }
        style = "solid";
        xMax = nHi * 1.08;
      }
      const maxY = Math.max(...pts.map((p) => p.y), twoThetaActive);
      const yMax = Math.min(190, Math.max(maxY * 1.12, maxY + 0.5));
      let tablePts: CurvePoint[];
      if (pts.length >= 4) {
        const idxs = sampleIndices(pts.length);
        tablePts = idxs.map((idx) => pts[idx]);
      } else {
        const nEnd = pts[pts.length - 1].x;
        tablePts = Array.from({ length: 6 }, (_, i) => {
          const nVal = 0.5 + (i / 5) * (nEnd - 0.5);
          const s = Math.min(1, (v.wavelength * Math.sqrt(nVal)) / (2 * v.a));
          return { x: nVal, y: 2 * Math.asin(s) * (180 / Math.PI) };
        });
      }
      const cutoffNote = Number.isFinite(nBraggMax)
        ? `; Bragg cutoff Nmax = ${fmt(nBraggMax)}`
        : "";
      return {
        title: "Cubic first-order Bragg diffraction 2θ vs. h² + k² + l²",
        caption: `First-order cubic reflections for a = ${fmt(v.a)} nm and λ = ${fmt(v.wavelength)} nm (N = 7, 15, … are forbidden sums of three squares${cutoffNote}).`,
        xLabel: "Miller index sum N = h² + k² + l²",
        yLabel: "Diffraction angle 2θ (°)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax,
        series: [
          curveSeries(
            style === "points"
              ? "Allowed cubic reflections 2θ(N)"
              : "Continuous Bragg locus 2θ(N)",
            pts,
            "primary",
            style,
          ),
        ],
        markers: [
          curveMarker(
            `Active (${v.h},${v.k},${v.l}): N = ${nActive}, 2θ = ${fmt(twoThetaActive)}°`,
            nActive,
            twoThetaActive,
          ),
        ],
        tableHeaders: ["N = h²+k²+l²", "Spacing d (nm)", "Diffraction 2θ (°)"],
        tableRows: tablePts.map((pt) => [
          fmt(pt.x),
          fmt(v.a / Math.sqrt(pt.x)),
          fmt(pt.y),
        ]),
      };
    }

    case "stream-balance": {
      if (
        v.feed < 0 ||
        v.feedFraction < 0 ||
        v.feedFraction > 1 ||
        v.conversion < 0 ||
        v.conversion > 1 ||
        v.recovery < 0 ||
        v.recovery > 1
      )
        return null;
      const aIn = v.feed * v.feedFraction;
      if (!Number.isFinite(aIn)) return null;
      const yScale = aIn > 0 ? aIn : 1;
      const n = 40;
      const bProdPts: CurvePoint[] = [];
      const aOutPts: CurvePoint[] = [];
      const bFormPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const x = i / n;
        const bForm = x * aIn;
        bProdPts.push({ x, y: bForm * v.recovery });
        aOutPts.push({ x, y: (1 - x) * aIn });
        bFormPts.push({ x, y: bForm });
      }
      const bProdActive = v.conversion * v.recovery * aIn;
      const idxs = sampleIndices(bProdPts.length);
      return {
        title: "Reactive stream molar flows vs. conversion X",
        caption: `Steady 1:1 synthetic balance (A in = ${fmt(aIn)} mol/h, recovery R = ${fmt(v.recovery)}): unreacted A falls linearly while B product tracks R times B formed.`,
        xLabel: "A conversion fraction X",
        yLabel: "Molar flow (mol/h)",
        xMin: 0,
        xMax: 1,
        yMin: 0,
        yMax: yScale * 1.08,
        series: [
          curveSeries("B product = R·X·A_in", bProdPts),
          curveSeries(
            "Unreacted A out = (1 − X)·A_in",
            aOutPts,
            "secondary",
            "dashed",
          ),
          curveSeries("B formed = X·A_in", bFormPts, "tertiary", "dotted"),
        ],
        markers: [
          curveMarker(
            `Active X = ${fmt(v.conversion)} (B product = ${fmt(bProdActive)} mol/h)`,
            v.conversion,
            bProdActive,
          ),
        ],
        tableHeaders: [
          "Conversion X",
          "B product (mol/h)",
          "A out (mol/h)",
          "B formed (mol/h)",
        ],
        tableRows: idxs.map((idx) => [
          fmt(bProdPts[idx].x),
          fmt(bProdPts[idx].y),
          fmt(aOutPts[idx].y),
          fmt(bFormPts[idx].y),
        ]),
      };
    }

    case "tolerance-stack": {
      if (v.t1 < 0 || v.t2 < 0 || v.t3 < 0) return null;
      const variationModel = input.variationModel ?? "not-declared";
      if (!["not-declared", "independent"].includes(variationModel))
        return null;
      const showRss = variationModel === "independent";
      const nominalTotal = v.x1 + v.x2 + v.x3;
      const worstTotal = v.t1 + v.t2 + v.t3;
      const rssTotal = Math.hypot(v.t1, v.t2, v.t3);
      if (
        !Number.isFinite(nominalTotal) ||
        !Number.isFinite(worstTotal) ||
        !Number.isFinite(rssTotal)
      )
        return null;
      const worstPts: CurvePoint[] = [
        { x: 0, y: 0 },
        { x: 1, y: v.t1 },
        { x: 2, y: v.t1 + v.t2 },
        { x: 3, y: worstTotal },
      ];
      const rssPts: CurvePoint[] = [
        { x: 0, y: 0 },
        { x: 1, y: v.t1 },
        { x: 2, y: Math.hypot(v.t1, v.t2) },
        { x: 3, y: rssTotal },
      ];
      const series: CurveSeries[] = [
        curveSeries("Worst-case cumulative Σtᵢ", worstPts),
      ];
      const markers: CurveMarker[] = [
        curveMarker(`Worst-case total ±${fmt(worstTotal)} mm`, 3, worstTotal),
      ];
      if (showRss) {
        series.push(
          curveSeries(
            "Declared independent RSS √(Σtᵢ²)",
            rssPts,
            "secondary",
            "dashed",
          ),
        );
        markers.push(
          curveMarker(
            `RSS total ±${fmt(rssTotal)} mm`,
            3,
            rssTotal,
            "secondary",
          ),
        );
      }
      return {
        title: "Cumulative tolerance stack half-band",
        caption: showRss
          ? `Cumulative worst-case Σtᵢ compared with RSS √(Σtᵢ²) under the declared independent-variation model (nominal total ${fmt(nominalTotal)} mm); not GD&T acceptance evidence.`
          : `Linear arithmetic worst-case accumulation across 3 components (nominal total ${fmt(nominalTotal)} mm); RSS is omitted because independent variation is not declared.`,
        xLabel: "Cumulative component count k",
        yLabel: "Half-band tolerance (±mm)",
        xMin: 0,
        xMax: 3,
        yMin: 0,
        yMax: Math.max(worstTotal * 1.15, 0.1),
        series,
        markers,
        tableHeaders: showRss
          ? ["Component step k", "Worst-case (±mm)", "RSS (±mm)"]
          : ["Component step k", "Worst-case (±mm)"],
        tableRows: worstPts.map((pt, idx) =>
          showRss
            ? [fmt(pt.x), fmt(pt.y), fmt(rssPts[idx].y)]
            : [fmt(pt.x), fmt(pt.y)],
        ),
      };
    }

    case "process-capability": {
      const processState = input.processState ?? "unknown";
      if (!["unknown", "unstable", "stable"].includes(processState))
        return null;
      if (v.sd <= 0 || v.lsl >= v.usl) return null;
      const xMin = Math.min(v.lsl, v.mean - 3.5 * v.sd) - 0.5 * v.sd;
      const xMax = Math.max(v.usl, v.mean + 3.5 * v.sd) + 0.5 * v.sd;
      const peak = 1 / (v.sd * Math.sqrt(2 * Math.PI));
      if (
        !Number.isFinite(xMin) ||
        !Number.isFinite(xMax) ||
        xMax <= xMin ||
        !Number.isFinite(peak) ||
        peak <= 0
      )
        return null;
      const n = 50;
      const pts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const x = xMin + (i / n) * (xMax - xMin);
        const z = (x - v.mean) / v.sd;
        pts.push({ x, y: peak * Math.exp(-0.5 * z * z) });
      }
      let caption: string;
      if (processState === "stable") {
        const cp = (v.usl - v.lsl) / (6 * v.sd);
        const cpk = Math.min(v.usl - v.mean, v.mean - v.lsl) / (3 * v.sd);
        if (!Number.isFinite(cp) || !Number.isFinite(cpk)) return null;
        caption = `Synthetic normal reference density for the declared stable process state only (arithmetic Cp = ${fmt(cp)}, Cpk = ${fmt(cpk)}); arithmetic indices alone do not establish acceptance or release.`;
      } else if (processState === "unstable") {
        caption =
          "Synthetic normal reference density against LSL/USL; Cp/Cpk interpretation is omitted pending process stability because the process is declared unstable.";
      } else {
        caption =
          "Synthetic normal reference density against LSL/USL; Cp/Cpk interpretation is omitted pending demonstrated process stability (state: unknown).";
      }
      const idxs = sampleIndices(pts.length);
      return {
        title: "Synthetic normal density vs. specification limits",
        caption,
        xLabel: "Measured quantity x",
        yLabel: "Normal density φ(x)",
        xMin,
        xMax,
        yMin: 0,
        yMax: peak * 1.12,
        series: [curveSeries("Synthetic normal density φ(x)", pts)],
        markers: [
          curveMarker(`LSL = ${fmt(v.lsl)}`, v.lsl, undefined, "secondary"),
          curveMarker(`USL = ${fmt(v.usl)}`, v.usl, undefined, "secondary"),
          curveMarker(`Mean μ = ${fmt(v.mean)}`, v.mean, peak),
        ],
        tableHeaders: ["Value x", "Density φ(x)", "z-score (x−μ)/s"],
        tableRows: idxs.map((idx) => [
          fmt(pts[idx].x),
          fmt(pts[idx].y),
          fmt((pts[idx].x - v.mean) / v.sd),
        ]),
      };
    }

    case "beer-lambert-lod-calibration": {
      if (
        v.absorbance < 0 ||
        v.epsilon <= 0 ||
        v.pathLength <= 0 ||
        v.blankSd < 0 ||
        v.slope <= 0
      )
        return null;
      const cActiveUm = (v.absorbance / (v.epsilon * v.pathLength)) * 1e6;
      const loqUm = (10 * v.blankSd) / v.slope;
      const cAtA2 = (2.2 / (v.epsilon * v.pathLength)) * 1e6;
      const xMax = Math.max(cActiveUm * 2.2, loqUm * 3, cAtA2, 1);
      const strayAlpha = 0.01;
      const n = 48;
      const idealPts: CurvePoint[] = [];
      const strayPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const cUm = (i / n) * xMax;
        const aTrue = v.epsilon * v.pathLength * (cUm * 1e-6);
        const aApp = -Math.log10(
          (Math.pow(10, -aTrue) + strayAlpha) / (1 + strayAlpha),
        );
        idealPts.push({ x: cUm, y: aTrue });
        strayPts.push({ x: cUm, y: aApp });
      }
      const yMax = Math.max(2.2, idealPts[idealPts.length - 1].y * 1.05);
      const idxs = sampleIndices(idealPts.length);
      const markers: CurveMarker[] = [
        curveMarker(
          `Active c = ${fmt(cActiveUm)} μM (A = ${fmt(v.absorbance)})`,
          cActiveUm,
          v.absorbance,
        ),
      ];
      if (loqUm > 0 && loqUm <= xMax) {
        markers.push(
          curveMarker(
            `LOQ = ${fmt(loqUm)} μM`,
            loqUm,
            v.epsilon * v.pathLength * (loqUm * 1e-6),
            "tertiary",
          ),
        );
      }
      return {
        title: "Beer–Lambert linearity vs. 1% stray-light ceiling",
        caption:
          "True absorbance A = εbc remains linear, while 1% instrumental stray light bends apparent absorbance downward toward a ceiling of A = 2.00.",
        xLabel: "Analyte concentration c (μM)",
        yLabel: "Absorbance A",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax,
        series: [
          curveSeries("Ideal Beer–Lambert A = εbc", idealPts),
          curveSeries(
            "Apparent absorbance (1% stray light)",
            strayPts,
            "secondary",
            "dashed",
          ),
        ],
        markers,
        tableHeaders: ["c (μM)", "Ideal A", "Apparent A (1% stray)"],
        tableRows: idxs.map((idx) => [
          fmt(idealPts[idx].x),
          fmt(idealPts[idx].y),
          fmt(strayPts[idx].y),
        ]),
      };
    }

    case "arrhenius-eyring-kinetics": {
      if (
        v.ea < 0 ||
        v.t1 < 100 ||
        v.t1 > 2000 ||
        v.t2 < 100 ||
        v.t2 > 2000 ||
        v.k1 <= 0
      )
        return null;
      const rKj = 8.314462618e-3;
      const clip = 1e6;
      const logClip = Math.log(clip);
      const evalRatio = (temp: number) => {
        const exponent = (-v.ea / rKj) * (1 / temp - 1 / v.t1);
        if (exponent >= logClip) return clip;
        if (exponent < -700) return 0;
        return Math.min(clip, Math.exp(exponent));
      };
      const tMin = Math.max(100, Math.min(v.t1, v.t2) - 25);
      const tMax = Math.min(2000, Math.max(v.t1, v.t2) + 25);
      const n = 48;
      const pts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const temp = tMin + (i / n) * (tMax - tMin);
        pts.push({ x: temp, y: evalRatio(temp) });
      }
      const ratioT2 = evalRatio(v.t2);
      const q10Exp = (v.ea / rKj) * (10 / (v.t1 * (v.t1 + 10)));
      const q10 = q10Exp > 700 ? Infinity : Math.exp(q10Exp);
      const yMax = Math.max(1.2, ...pts.map((p) => p.y)) * 1.08;
      const idxs = sampleIndices(pts.length);
      return {
        title: "Arrhenius relative rate k(T)/k₁ vs. temperature",
        caption: `Exponential rate scaling for Ea = ${fmt(v.ea)} kJ/mol relative to T₁ = ${fmt(v.t1)} K (local Q₁₀ ≈ ${fmt(q10)} around T₁).`,
        xLabel: "Temperature T (K)",
        yLabel: "Relative rate k(T)/k₁",
        xMin: tMin,
        xMax: tMax,
        yMin: 0,
        yMax,
        series: [curveSeries("Relative rate k(T)/k₁", pts)],
        markers: [
          curveMarker(
            `Reference T₁ = ${fmt(v.t1)} K (k/k₁ = 1)`,
            v.t1,
            1,
            "secondary",
          ),
          curveMarker(
            `Target T₂ = ${fmt(v.t2)} K (k₂/k₁ = ${fmt(ratioT2)})`,
            v.t2,
            ratioT2,
          ),
        ],
        tableHeaders: [
          "Temperature T (K)",
          "Relative rate k(T)/k₁",
          "Rate k(T) (1/s)",
        ],
        tableRows: idxs.map((idx) => [
          fmt(pts[idx].x),
          fmt(pts[idx].y),
          fmt(v.k1 * pts[idx].y),
        ]),
      };
    }

    case "bioethics-dp-fdr-budget": {
      if (
        !Number.isInteger(v.queries) ||
        v.queries < 1 ||
        v.prior <= 0 ||
        v.prior >= 1 ||
        v.power <= 0 ||
        v.power > 1 ||
        v.alpha <= 0 ||
        v.alpha > 1 ||
        v.epsQuery <= 0
      )
        return null;
      const epsTotal = v.epsQuery * v.queries;
      const pMaxPct = (Math.exp(epsTotal) / (1 + Math.exp(epsTotal))) * 100;
      const xMin = 0.01;
      const xMax = Math.min(0.95, Math.max(0.5, v.prior + 0.12));
      const n = 48;
      const ppvPts: CurvePoint[] = [];
      const fdrPts: CurvePoint[] = [];
      const evalPpv = (pi: number) =>
        ((pi * v.power) / (pi * v.power + (1 - pi) * v.alpha)) * 100;
      for (let i = 0; i <= n; i += 1) {
        const pi = xMin + (i / n) * (xMax - xMin);
        const ppv = evalPpv(pi);
        ppvPts.push({ x: pi, y: ppv });
        fdrPts.push({ x: pi, y: 100 - ppv });
      }
      const ppvActive = evalPpv(v.prior);
      const idxs = sampleIndices(ppvPts.length);
      return {
        title: "Bayesian PPV & FDR across prior prevalence",
        caption: `False discoveries dominate at low prior prevalence π even with high power; active sequential DP budget εtot = ${fmt(epsTotal)} bounds worst-case membership inference at ${fmt(pMaxPct)}%.`,
        xLabel: "Prior true-hypothesis prevalence π",
        yLabel: "Probability (%)",
        xMin,
        xMax,
        yMin: 0,
        yMax: 105,
        series: [
          curveSeries("Positive predictive value PPV(π)", ppvPts),
          curveSeries(
            "False discovery rate FDR(π)",
            fdrPts,
            "secondary",
            "dashed",
          ),
        ],
        markers: [
          curveMarker(
            `Active π = ${fmt(v.prior)} (PPV ${fmt(ppvActive)}%)`,
            v.prior,
            ppvActive,
          ),
        ],
        tableHeaders: ["Prior π", "PPV (%)", "FDR (%)"],
        tableRows: idxs.map((idx) => [
          fmt(ppvPts[idx].x),
          fmt(ppvPts[idx].y),
          fmt(fdrPts[idx].y),
        ]),
      };
    }

    case "mass-spec-quadrupole-tof-resolution": {
      if (!Number.isInteger(v.chargeZ)) return null;
      const uKg = 1.6605390666e-27;
      const elemCharge = 1.602176634e-19;
      const qLimit = 0.908;
      const mzActive = v.massDa / v.chargeZ;
      const kgPerCPerTh = uKg / elemCharge;
      const tofCoeff =
        v.flightLenM * Math.sqrt(kgPerCPerTh / (2 * v.accelVoltV)) * 1e6;
      const r0Omega = v.rodRadiusMm * 1e-3 * (2 * Math.PI * v.rfFreqMhz * 1e6);
      const r0OmegaSq = r0Omega * r0Omega;
      const qDenom = mzActive * kgPerCPerTh * r0OmegaSq;
      if (
        !Number.isFinite(r0OmegaSq) ||
        r0OmegaSq <= 0 ||
        !Number.isFinite(qDenom) ||
        qDenom <= 0
      )
        return null;
      const qNum = (4 * v.rfVoltV) / (kgPerCPerTh * r0OmegaSq);
      const qActive = (4 * v.rfVoltV) / qDenom;
      const mzCutoff = qNum / qLimit;
      const tofActive = tofCoeff * Math.sqrt(mzActive);
      const resolvingPower = v.massDa / v.peakWidthDa;
      const ppmError = (1000 * v.massErrorMda) / v.massDa;
      if (
        !Number.isFinite(tofCoeff) ||
        tofCoeff <= 0 ||
        !Number.isFinite(qActive) ||
        !Number.isFinite(mzCutoff) ||
        !Number.isFinite(tofActive) ||
        !Number.isFinite(resolvingPower) ||
        !Number.isFinite(ppmError)
      )
        return null;

      const xMax = Math.max(
        mzActive * 2.2,
        Math.min(mzCutoff * 1.5, mzActive * 4),
        200,
      );
      if (!Number.isFinite(xMax) || xMax <= 0) return null;

      const nPts = 52;
      const gridSet = new Set<number>([0, xMax, mzActive]);
      if (mzCutoff > 0 && mzCutoff <= xMax) gridSet.add(mzCutoff);
      for (let i = 1; i < nPts; i += 1) {
        gridSet.add((i / nPts) * xMax);
      }
      const grid = Array.from(gridSet).sort((a, b) => a - b);
      const activePts: CurvePoint[] = [];
      const halfVPts: CurvePoint[] = [];
      for (const mz of grid) {
        const tVal = tofCoeff * Math.sqrt(mz);
        const tHalf = tVal * Math.SQRT2;
        if (!Number.isFinite(tVal) || !Number.isFinite(tHalf)) return null;
        activePts.push({ x: mz, y: tVal });
        halfVPts.push({ x: mz, y: tHalf });
      }
      const yMax =
        Math.max(halfVPts[halfVPts.length - 1].y, tofActive, 1) * 1.08;
      if (!Number.isFinite(yMax) || yMax <= 0) return null;

      const markers: CurveMarker[] = [
        curveMarker(
          `Active m/z = ${fmtSci(mzActive)} Th (t = ${fmtSci(tofActive)} μs)`,
          mzActive,
          tofActive,
        ),
      ];
      if (mzCutoff > 0 && mzCutoff <= xMax) {
        markers.push(
          curveMarker(
            `Quadrupole RF cutoff (m/z)_min = ${fmtSci(mzCutoff)} Th (q = 0.908)`,
            mzCutoff,
            tofCoeff * Math.sqrt(mzCutoff),
            "secondary",
          ),
        );
      }
      const stabNote =
        qActive < qLimit
          ? `RF-only stable (q = ${fmtSci(qActive)} < 0.908)`
          : `unstable in RF-only mode (q = ${fmtSci(qActive)} ≥ 0.908)`;
      const idxs = sampleIndices(activePts.length);
      return {
        title: "Linear TOF drift time t vs. mass-to-charge ratio m/z",
        caption: `Flight time grows as √(m/z): active m/z = ${fmtSci(mzActive)} Th arrives at t = ${fmtSci(tofActive)} μs and is ${stabNote} with cutoff ${fmtSci(mzCutoff)} Th. Paired resolution R = ${fmtSci(resolvingPower)} and mass error = ${fmtSci(ppmError)} ppm. Synthetic teaching model only.`,
        xLabel: "Mass-to-charge ratio m/z (Th)",
        yLabel: "TOF drift time t (μs)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax,
        series: [
          curveSeries(
            `Active TOF drift t(m/z) (V = ${fmtSci(v.accelVoltV)} V)`,
            activePts,
          ),
          curveSeries(
            `Half-voltage reference (V/2 = ${fmtSci(0.5 * v.accelVoltV)} V)`,
            halfVPts,
            "secondary",
            "dashed",
          ),
        ],
        markers,
        tableHeaders: [
          "m/z (Th)",
          "Active t (μs)",
          "Half-V t (μs)",
          "Mathieu q",
        ],
        tableRows: idxs.map((idx) => {
          const mz = activePts[idx].x;
          return [
            fmtSci(mz),
            fmtSci(activePts[idx].y),
            fmtSci(halfVPts[idx].y),
            mz > 0 ? fmtSci(qNum / mz) : "—",
          ];
        }),
      };
    }

    default:
      return null;
  }
}
