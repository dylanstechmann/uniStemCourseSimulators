import type { StudyTool } from "../studyTools/shared";
import { fmt, sampleIndices } from "./shared";
import type { CurveMarker, CurvePoint, StudyToolCurve } from "./shared";

export function buildFacilitiesNuclearReactorCurve(
  tool: StudyTool,
  v: Record<string, number>,
): StudyToolCurve | null {
  switch (tool.id) {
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

    default:
      return null;
  }
}
