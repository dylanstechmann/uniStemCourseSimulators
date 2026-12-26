import type { StudyTool } from "../studyTools/shared";
import { fmt, fmtSci, sampleIndices } from "./shared";
import type { CurveMarker, CurvePoint, StudyToolCurve } from "./shared";

export function buildFacilitiesCurve(
  tool: StudyTool,
  v: Record<string, number>,
  input: Record<string, string>,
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

    case "catalysis-thiele-effectiveness-breakthrough": {
      const kOverD = v.kFirstS / v.dEffCm2S;
      const phi = 0.1 * v.radiusMm * Math.sqrt(kOverD);
      const rSqOverD = (0.01 * v.radiusMm * v.radiusMm) / v.dEffCm2S;
      const phiWp = (v.obsRateMolM3S * rSqOverD) / v.cSurfMolM3;
      const tVoidS = v.bedLengthM / v.velocityMS;
      const tStS = tVoidS * (1 + v.capacityRatio);
      if (
        !Number.isFinite(phi) ||
        phi <= 0 ||
        !Number.isFinite(phiWp) ||
        !Number.isFinite(tStS)
      )
        return null;
      const evalEta = (p: number) => {
        if (p <= 0) return 1;
        if (p < 1e-3) return 1 - (p * p) / 15 + (2 * p ** 4) / 315;
        if (p > 30) return (3 * (p - 1)) / (p * p);
        return (3 / (p * p)) * (p / Math.tanh(p) - 1);
      };
      const etaActive = evalEta(phi);
      const xMax = Math.max(phi * 2.5, 10);
      if (!Number.isFinite(etaActive) || !Number.isFinite(xMax) || xMax <= 0)
        return null;
      const nPts = 56;
      const phiSet = new Set<number>([0, xMax, phi]);
      if (3 <= xMax) phiSet.add(3);
      for (let i = 1; i < nPts; i += 1) {
        phiSet.add((i / nPts) * xMax);
      }
      const phiGrid = Array.from(phiSet).sort((a, b) => a - b);
      const etaPts: CurvePoint[] = [];
      const asymPts: CurvePoint[] = [];
      for (const p of phiGrid) {
        const y = evalEta(p);
        const yAsym = p <= 3 ? 1 : 3 / p;
        if (!Number.isFinite(y) || !Number.isFinite(yAsym)) return null;
        etaPts.push({ x: p, y });
        asymPts.push({ x: p, y: yAsym });
      }
      const markers: CurveMarker[] = [
        {
          label: `Active φ = ${fmtSci(phi)} (η = ${fmtSci(etaActive)})`,
          x: phi,
          y: etaActive,
          tone: "accent",
        },
      ];
      if (3 <= xMax) {
        const eta3 = evalEta(3);
        markers.push({
          label: `Asymptote knee φ = 3 (η = ${fmtSci(eta3)})`,
          x: 3,
          y: eta3,
          tone: "secondary",
        });
      }
      const wpNote =
        phiWp < 0.3
          ? "negligible internal diffusion resistance (Φ_WP < 0.3)"
          : phiWp > 3
            ? "strong internal pore-diffusion limitation (Φ_WP > 3)"
            : "transitional internal diffusion regime (0.3 ≤ Φ_WP ≤ 3)";
      const idxs = sampleIndices(etaPts.length);
      return {
        title: "Spherical catalyst effectiveness factor η vs. Thiele modulus φ",
        caption: `At φ = ${fmtSci(phi)}, internal effectiveness factor η = ${fmtSci(etaActive)}; observable Weisz–Prater Φ_WP = ${fmtSci(phiWp)} indicates ${wpNote}. Paired fixed-bed ideal breakthrough t_st = ${fmtSci(tStS)} s (${fmtSci(tStS / 60)} min). Synthetic teaching model only.`,
        xLabel: "Thiele modulus φ (dimensionless)",
        yLabel: "Effectiveness factor η (dimensionless)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax: 1.08,
        series: [
          {
            label: "Spherical pellet η(φ) = (3/φ²)(φ coth φ − 1)",
            tone: "primary",
            style: "solid",
            points: etaPts,
          },
          {
            label: "Diffusion-limited asymptote min(1, 3/φ)",
            tone: "secondary",
            style: "dashed",
            points: asymPts,
          },
        ],
        markers,
        tableHeaders: [
          "Thiele modulus φ",
          "Effectiveness η",
          "Asymptote min(1, 3/φ)",
        ],
        tableRows: idxs.map((idx) => [
          fmtSci(etaPts[idx].x),
          fmtSci(etaPts[idx].y),
          fmtSci(asymPts[idx].y),
        ]),
      };
    }

    default:
      return null;
  }
}
