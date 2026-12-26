import type { StudyTool } from "../studyTools/shared";
import { fmt, fmtSci, sampleIndices } from "./shared";
import type { CurveMarker, CurvePoint, StudyToolCurve } from "./shared";

export function buildFacilitiesEnergyNuclearCurve(
  tool: StudyTool,
  v: Record<string, number>,
): StudyToolCurve | null {
  switch (tool.id) {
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

    case "plasma-lawson-vacuum-conductance": {
      const eps0 = 8.8541878128e-12;
      const elemCharge = 1.602176634e-19;
      const lawsonRefE21 = 3.0;
      const neM3 = v.densityE20 * 1e20;
      const debyeArg = (eps0 * v.tempKev * 1000) / (neM3 * elemCharge);
      if (!Number.isFinite(debyeArg) || debyeArg <= 0) return null;
      const debyeUm = Math.sqrt(debyeArg) * 1e6;
      const tripleE21 = 0.1 * v.densityE20 * v.tempKev * v.tauES;
      const ignitionRatio = tripleE21 / lawsonRefE21;
      const sEff =
        v.pumpSpeedLs >= v.conductanceLs
          ? v.conductanceLs / (1 + v.conductanceLs / v.pumpSpeedLs)
          : v.pumpSpeedLs / (1 + v.pumpSpeedLs / v.conductanceLs);
      const tauP = v.volumeL / sEff;
      const tauIdeal = v.volumeL / v.pumpSpeedLs;
      if (
        !Number.isFinite(debyeUm) ||
        !Number.isFinite(tripleE21) ||
        !Number.isFinite(tauP) ||
        tauP <= 0 ||
        !Number.isFinite(tauIdeal) ||
        tauIdeal <= 0
      )
        return null;
      const pInf = v.outgasPaLs / sEff;
      const pInfIdeal = v.outgasPaLs / v.pumpSpeedLs;
      if (!Number.isFinite(pInf) || !Number.isFinite(pInfIdeal)) return null;

      const floorHorizon =
        pInf > 0 && v.pInitPa > pInf
          ? Math.min(tauP * (Math.log(v.pInitPa / pInf) + 3), tauP * 25)
          : tauP * 6;
      const xMax = Math.max(v.pumpTimeS * 1.4, floorHorizon, tauP * 4, 1);
      if (!Number.isFinite(xMax) || xMax <= 0) return null;

      const evalLog10P = (t: number, tau: number, pBase: number) => {
        if (pBase <= 0) {
          return Math.log10(v.pInitPa) - t / (tau * Math.LN10);
        }
        const p = pBase + (v.pInitPa - pBase) * Math.exp(-t / tau);
        return Math.log10(p);
      };
      const evalP = (t: number, tau: number, pBase: number) =>
        pBase + (v.pInitPa - pBase) * Math.exp(-t / tau);

      const nPts = 52;
      const tSet = new Set<number>([0, xMax, v.pumpTimeS]);
      if (tauP <= xMax) tSet.add(tauP);
      for (let i = 1; i < nPts; i += 1) tSet.add((i / nPts) * xMax);
      const tGrid = Array.from(tSet).sort((a, b) => a - b);

      const actPts: CurvePoint[] = [];
      const idealPts: CurvePoint[] = [];
      const pActVals: number[] = [];
      const pIdealVals: number[] = [];
      for (const t of tGrid) {
        const yAct = evalLog10P(t, tauP, pInf);
        const yId = evalLog10P(t, tauIdeal, pInfIdeal);
        const pA = evalP(t, tauP, pInf);
        const pI = evalP(t, tauIdeal, pInfIdeal);
        if (
          !Number.isFinite(yAct) ||
          !Number.isFinite(yId) ||
          !Number.isFinite(pA) ||
          !Number.isFinite(pI)
        )
          return null;
        actPts.push({ x: t, y: yAct });
        idealPts.push({ x: t, y: yId });
        pActVals.push(pA);
        pIdealVals.push(pI);
      }

      const logPActive = evalLog10P(v.pumpTimeS, tauP, pInf);
      const pActive = evalP(v.pumpTimeS, tauP, pInf);
      const allY = [...actPts, ...idealPts].map((pt) => pt.y);
      const series: StudyToolCurve["series"] = [
        {
          label: `Conductance-limited S_eff = ${fmtSci(sEff)} L/s`,
          tone: "primary",
          style: "solid",
          points: actPts,
        },
        {
          label: `Ideal unthrottled pump S_p = ${fmtSci(v.pumpSpeedLs)} L/s`,
          tone: "secondary",
          style: "dashed",
          points: idealPts,
        },
      ];
      if (pInf > 0) {
        const logPInf = Math.log10(pInf);
        allY.push(logPInf);
        series.push({
          label: `Outgassing floor P_∞ = ${fmtSci(pInf)} Pa`,
          tone: "tertiary",
          style: "dotted",
          points: [
            { x: 0, y: logPInf },
            { x: xMax, y: logPInf },
          ],
        });
      }
      const rawMin = Math.min(...allY);
      const rawMax = Math.max(...allY);
      const pad = Math.max((rawMax - rawMin) * 0.1, 0.5);
      const yMin = rawMin - pad;
      const yMax = rawMax + pad;
      if (!Number.isFinite(yMin) || !Number.isFinite(yMax) || yMax <= yMin)
        return null;

      const markers: CurveMarker[] = [
        {
          label: `Active t = ${fmtSci(v.pumpTimeS)} s (P = ${fmtSci(pActive)} Pa)`,
          x: v.pumpTimeS,
          y: logPActive,
          tone: "accent",
        },
      ];
      if (tauP <= xMax) {
        markers.push({
          label: `Time constant τ_p = ${fmtSci(tauP)} s`,
          x: tauP,
          y: evalLog10P(tauP, tauP, pInf),
          tone: "secondary",
        });
      }
      const idxs = sampleIndices(actPts.length);
      return {
        title: "UHV chamber pump-down log₁₀ P(t) vs. elapsed time t",
        caption: `Duct conductance C = ${fmtSci(v.conductanceLs)} L/s throttles S_p = ${fmtSci(v.pumpSpeedLs)} L/s to S_eff = ${fmtSci(sEff)} L/s (τ_p = ${fmtSci(tauP)} s, base P_∞ = ${fmtSci(pInf)} Pa). Paired plasma checks: λ_D = ${fmtSci(debyeUm)} μm, nTτ_E = ${fmtSci(tripleE21)}×10²¹ keV·s/m³ (${fmtSci(ignitionRatio)}× D–T ignition benchmark). Synthetic teaching model only.`,
        xLabel: "Elapsed pump-down time t (s)",
        yLabel: "Log₁₀ chamber pressure log₁₀(P / Pa)",
        xMin: 0,
        xMax,
        yMin,
        yMax,
        series,
        markers,
        tableHeaders: [
          "Time t (s)",
          "Actual P(t) (Pa)",
          "Ideal C→∞ P(t) (Pa)",
          "log₁₀ P(t)",
        ],
        tableRows: idxs.map((idx) => [
          fmtSci(actPts[idx].x),
          fmtSci(pActVals[idx]),
          fmtSci(pIdealVals[idx]),
          fmtSci(actPts[idx].y),
        ]),
      };
    }

    default:
      return null;
  }
}
