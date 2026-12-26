import type { StudyTool } from "../studyTools/shared";
import { fmt, fmtSci, sampleIndices } from "./shared";
import type {
  CurveMarker,
  CurvePoint,
  CurveSeries,
  StudyToolCurve,
} from "./shared";

export function buildFoundationalCurve(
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
          {
            label: "Stock volume V₁ = (C₂/C₁)V₂",
            tone: "primary",
            style: "solid",
            points: stockPts,
          },
          {
            label: "Diluent volume V₂ − V₁",
            tone: "secondary",
            style: "dashed",
            points: diluentPts,
          },
        ],
        markers: [
          {
            label: `Active C₂ = ${fmt(v.target)} mM (V₁ = ${fmt(v1Active)} mL)`,
            x: v.target,
            y: v1Active,
            tone: "accent",
          },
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
          {
            label: "Relative buffer capacity β/βmax",
            tone: "primary",
            style: "solid",
            points: capPts,
          },
          {
            label: "Deprotonated fraction α = [A⁻]/Ctot",
            tone: "secondary",
            style: "dashed",
            points: alphaPts,
          },
        ],
        markers: [
          {
            label: `Active pH = ${fmt(phActive)} (β/βmax = ${fmt(betaRelActive)})`,
            x: phActive,
            y: betaRelActive,
            tone: "accent",
          },
          {
            label: `pKa = ${fmt(v.pka)} (peak capacity)`,
            x: v.pka,
            y: 1,
            tone: "tertiary",
          },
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
          {
            label: "Michaelis–Menten v([S])",
            tone: "primary",
            style: "solid",
            points: mmPts,
          },
          {
            label: "First-order tangent (Vmax/Km)[S]",
            tone: "secondary",
            style: "dashed",
            points: linPts,
          },
        ],
        markers: [
          {
            label: `Active [S] = ${fmt(v.substrate)} μM (v = ${fmt(vActive)})`,
            x: v.substrate,
            y: vActive,
            tone: "accent",
          },
          {
            label: `Km = ${fmt(v.km)} μM (Vmax/2)`,
            x: v.km,
            y: v.vmax / 2,
            tone: "tertiary",
          },
        ],
        tableHeaders: ["[S] (μM)", "Rate v (μM/min)", "% of Vmax"],
        tableRows: idxs.map((idx) => [
          fmt(mmPts[idx].x),
          fmt(mmPts[idx].y),
          fmt((mmPts[idx].y / v.vmax) * 100),
        ]),
      };
    }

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
          {
            label: "Charging voltage 1 − exp(−t/τ)",
            tone: "primary",
            style: "solid",
            points: chgPts,
          },
          {
            label: "Discharging voltage exp(−t/τ)",
            tone: "secondary",
            style: "dashed",
            points: disPts,
          },
          {
            label: "Stored energy exp(−2t/τ)",
            tone: "tertiary",
            style: "dotted",
            points: engPts,
          },
        ],
        markers: [
          {
            label: `Active t = ${fmt(v.time)} s (discharge ${fmt(disActive)}%)`,
            x: v.time,
            y: disActive,
            tone: "accent",
          },
          {
            label: `τ = ${fmt(tau)} s (36.8%)`,
            x: tau,
            y: 100 * Math.exp(-1),
            tone: "tertiary",
          },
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
          {
            label: "Characteristic time L²/D",
            tone: "primary",
            style: "solid",
            points: charPts,
          },
          {
            label: "1D RMS time L²/(2D)",
            tone: "secondary",
            style: "dashed",
            points: rms1dPts,
          },
          {
            label: "2D RMS time L²/(4D)",
            tone: "tertiary",
            style: "dotted",
            points: rms2dPts,
          },
        ],
        markers: [
          {
            label: `Active L = ${fmt(v.length)} μm (L²/D = ${fmt(tCharActive)} s)`,
            x: v.length,
            y: tCharActive,
            tone: "accent",
          },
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
          {
            label: "Current I = V/R (mA)",
            tone: "primary",
            style: "solid",
            points: iPts,
          },
          {
            label: "Dissipated power P = V²/R (mW)",
            tone: "secondary",
            style: "dashed",
            points: pPts,
          },
        ],
        markers: [
          {
            label: `Active V = ${fmt(v.voltage)} V (I = ${fmt(iActive)} mA, P = ${fmt(pActive)} mW)`,
            x: v.voltage,
            y: iActive,
            tone: "accent",
          },
        ],
        tableHeaders: ["Voltage V (V)", "Current I (mA)", "Power P (mW)"],
        tableRows: idxs.map((idx) => [
          fmt(iPts[idx].x),
          fmt(iPts[idx].y),
          fmt(pPts[idx].y),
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
          {
            label:
              style === "points"
                ? "Allowed cubic reflections 2θ(N)"
                : "Continuous Bragg locus 2θ(N)",
            tone: "primary",
            style,
            points: pts,
          },
        ],
        markers: [
          {
            label: `Active (${v.h},${v.k},${v.l}): N = ${nActive}, 2θ = ${fmt(twoThetaActive)}°`,
            x: nActive,
            y: twoThetaActive,
            tone: "accent",
          },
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
          {
            label: "B product = R·X·A_in",
            tone: "primary",
            style: "solid",
            points: bProdPts,
          },
          {
            label: "Unreacted A out = (1 − X)·A_in",
            tone: "secondary",
            style: "dashed",
            points: aOutPts,
          },
          {
            label: "B formed = X·A_in",
            tone: "tertiary",
            style: "dotted",
            points: bFormPts,
          },
        ],
        markers: [
          {
            label: `Active X = ${fmt(v.conversion)} (B product = ${fmt(bProdActive)} mol/h)`,
            x: v.conversion,
            y: bProdActive,
            tone: "accent",
          },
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
        {
          label: "Worst-case cumulative Σtᵢ",
          tone: "primary",
          style: "solid",
          points: worstPts,
        },
      ];
      const markers: CurveMarker[] = [
        {
          label: `Worst-case total ±${fmt(worstTotal)} mm`,
          x: 3,
          y: worstTotal,
          tone: "accent",
        },
      ];
      if (showRss) {
        series.push({
          label: "Declared independent RSS √(Σtᵢ²)",
          tone: "secondary",
          style: "dashed",
          points: rssPts,
        });
        markers.push({
          label: `RSS total ±${fmt(rssTotal)} mm`,
          x: 3,
          y: rssTotal,
          tone: "secondary",
        });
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
        series: [
          {
            label: "Synthetic normal density φ(x)",
            tone: "primary",
            style: "solid",
            points: pts,
          },
        ],
        markers: [
          { label: `LSL = ${fmt(v.lsl)}`, x: v.lsl, tone: "secondary" },
          { label: `USL = ${fmt(v.usl)}`, x: v.usl, tone: "secondary" },
          {
            label: `Mean μ = ${fmt(v.mean)}`,
            x: v.mean,
            y: peak,
            tone: "accent",
          },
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
        {
          label: `Active c = ${fmt(cActiveUm)} μM (A = ${fmt(v.absorbance)})`,
          x: cActiveUm,
          y: v.absorbance,
          tone: "accent",
        },
      ];
      if (loqUm > 0 && loqUm <= xMax) {
        markers.push({
          label: `LOQ = ${fmt(loqUm)} μM`,
          x: loqUm,
          y: v.epsilon * v.pathLength * (loqUm * 1e-6),
          tone: "tertiary",
        });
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
          {
            label: "Ideal Beer–Lambert A = εbc",
            tone: "primary",
            style: "solid",
            points: idealPts,
          },
          {
            label: "Apparent absorbance (1% stray light)",
            tone: "secondary",
            style: "dashed",
            points: strayPts,
          },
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
        series: [
          {
            label: "Relative rate k(T)/k₁",
            tone: "primary",
            style: "solid",
            points: pts,
          },
        ],
        markers: [
          {
            label: `Reference T₁ = ${fmt(v.t1)} K (k/k₁ = 1)`,
            x: v.t1,
            y: 1,
            tone: "secondary",
          },
          {
            label: `Target T₂ = ${fmt(v.t2)} K (k₂/k₁ = ${fmt(ratioT2)})`,
            x: v.t2,
            y: ratioT2,
            tone: "accent",
          },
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
        {
          label: "Free displacement x(t)",
          tone: "primary",
          style: "solid",
          points: xPts,
        },
      ];
      if (isUnderdamped) {
        series.push(
          {
            label: "Upper envelope +x₀e^(−ζωnt)",
            tone: "secondary",
            style: "dashed",
            points: upperEnvPts,
          },
          {
            label: "Lower envelope −x₀e^(−ζωnt)",
            tone: "tertiary",
            style: "dotted",
            points: lowerEnvPts,
          },
        );
      }
      const markers: CurveMarker[] = [
        {
          label: `Initial release x₀ = ${fmt(v.initialDisp)} m`,
          x: 0,
          y: v.initialDisp,
          tone: "accent",
        },
      ];
      if (isUndamped) {
        markers.push({
          label: `Period T₀ = ${fmt(t0)} s`,
          x: t0,
          y: v.initialDisp,
          tone: "secondary",
        });
      } else if (isUnderdamped) {
        const td = (2 * Math.PI) / (wn * Math.sqrt(1 - zeta * zeta));
        if (td <= tMax) {
          markers.push({
            label: `Damped period Td = ${fmt(td)} s`,
            x: td,
            y: evalX(td),
            tone: "secondary",
          });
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
          {
            label: "Mapped ellipse A·[cos θ, sin θ]ᵀ",
            tone: "primary",
            style: "solid",
            points: imagePts,
          },
          {
            label: "Reference unit circle [cos θ, sin θ]ᵀ",
            tone: "secondary",
            style: "dashed",
            points: unitPts,
          },
        ],
        markers: [
          {
            label: `Ae₁ = (${fmt(v.a)}, ${fmt(v.c)})`,
            x: v.a,
            y: v.c,
            tone: "accent",
          },
          {
            label: `Ae₂ = (${fmt(v.b)}, ${fmt(v.d)})`,
            x: v.b,
            y: v.d,
            tone: "tertiary",
          },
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
          {
            label: "Exact y₀e^(−λt)",
            tone: "primary",
            style: "solid",
            points: exactPts,
          },
          {
            label: "Forward Euler steps",
            tone: "secondary",
            style: "points",
            points: fePts,
          },
          {
            label: "Classical RK4 steps",
            tone: "tertiary",
            style: "dashed",
            points: rk4Pts,
          },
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
        {
          label: `Current n = ${v.nCurrent} (HW₉₅ = ${fmt(hwCurrent)})`,
          x: v.nCurrent,
          y: hwCurrent,
          tone: "accent",
        },
      ];
      if (Number.isFinite(nArm) && nArm >= xMin && nArm <= xMax) {
        const hwArm = (1.96 * v.sd) / Math.sqrt(nArm);
        markers.push({
          label: `80%-power n/arm = ${nArm} (HW₉₅ = ${fmt(hwArm)})`,
          x: nArm,
          y: hwArm,
          tone: "secondary",
        });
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
          {
            label: "95% CI half-width 1.96s/√n",
            tone: "primary",
            style: "solid",
            points: hwPts,
          },
          {
            label: "Half target difference Δ/2",
            tone: "secondary",
            style: "dashed",
            points: refPts,
          },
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
        {
          label: `Active t = ${fmt(v.timeT)}`,
          x: v.timeT,
          y: nLogActive,
          tone: "accent",
        },
      ];
      if (v.carryingK > v.n0 && tStar > 0 && tStar <= tMax) {
        markers.push({
          label: `Inflection t* = ${fmt(tStar)}`,
          x: tStar,
          y: v.carryingK / 2,
          tone: "secondary",
        });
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
          {
            label: "Logistic Nlog(t)",
            tone: "primary",
            style: "solid",
            points: logPts,
          },
          {
            label: "Exponential Nexp(t) (clipped)",
            tone: "secondary",
            style: "dashed",
            points: expPts,
          },
          {
            label: `Carrying capacity K = ${fmt(v.carryingK)}`,
            tone: "tertiary",
            style: "dotted",
            points: [
              { x: 0, y: v.carryingK },
              { x: tMax, y: v.carryingK },
            ],
          },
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
          {
            label: "Positive predictive value PPV(π)",
            tone: "primary",
            style: "solid",
            points: ppvPts,
          },
          {
            label: "False discovery rate FDR(π)",
            tone: "secondary",
            style: "dashed",
            points: fdrPts,
          },
        ],
        markers: [
          {
            label: `Active π = ${fmt(v.prior)} (PPV ${fmt(ppvActive)}%)`,
            x: v.prior,
            y: ppvActive,
            tone: "accent",
          },
        ],
        tableHeaders: ["Prior π", "PPV (%)", "FDR (%)"],
        tableRows: idxs.map((idx) => [
          fmt(ppvPts[idx].x),
          fmt(ppvPts[idx].y),
          fmt(fdrPts[idx].y),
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
          {
            label: "Excited-state population p₁(τ)",
            tone: "primary",
            style: "solid",
            points: p1Pts,
          },
          {
            label: "Schottky heat capacity CV/kB",
            tone: "secondary",
            style: "dashed",
            points: cvPts,
          },
        ],
        markers: [
          {
            label: `Active τ = 1/x = ${fmt(tauActive)} (p₁ = ${fmt(active.p1)})`,
            x: tauActive,
            y: active.p1,
            tone: "accent",
          },
          {
            label: `Active CV/kB = ${fmt(active.cv)}`,
            x: tauActive,
            y: active.cv,
            tone: "secondary",
          },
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
        {
          label: `Active Ns = ${fmtSci(v.signalPhotons)} photons (SNR = ${fmtSci(activeSnr)})`,
          x: v.signalPhotons,
          y: activeSnr,
          tone: "accent",
        },
      ];
      if (floorVar > 0 && floorVar <= xMax) {
        markers.push({
          label: `Shot/floor crossover Ns = Nbg + σr² = ${fmtSci(floorVar)}`,
          x: floorVar,
          y: floorVar / Math.sqrt(2 * floorVar),
          tone: "secondary",
        });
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
          {
            label: "Total SNR = Ns / √(Ns + Nbg + σr²)",
            tone: "primary",
            style: "solid",
            points: snrPts,
          },
          {
            label: "Ideal shot-noise ceiling √Ns",
            tone: "secondary",
            style: "dashed",
            points: shotPts,
          },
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
        {
          label: `Active m/z = ${fmtSci(mzActive)} Th (t = ${fmtSci(tofActive)} μs)`,
          x: mzActive,
          y: tofActive,
          tone: "accent",
        },
      ];
      if (mzCutoff > 0 && mzCutoff <= xMax) {
        markers.push({
          label: `Quadrupole RF cutoff (m/z)_min = ${fmtSci(mzCutoff)} Th (q = 0.908)`,
          x: mzCutoff,
          y: tofCoeff * Math.sqrt(mzCutoff),
          tone: "secondary",
        });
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
          {
            label: `Active TOF drift t(m/z) (V = ${fmtSci(v.accelVoltV)} V)`,
            tone: "primary",
            style: "solid",
            points: activePts,
          },
          {
            label: `Half-voltage reference (V/2 = ${fmtSci(0.5 * v.accelVoltV)} V)`,
            tone: "secondary",
            style: "dashed",
            points: halfVPts,
          },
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
