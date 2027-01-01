import type { StudyTool } from "../studyTools/shared";
import { fmt, fmtSci, sampleIndices } from "./shared";
import type { CurveMarker, CurvePoint, StudyToolCurve } from "./shared";

export function buildFacilitiesRadiationEnergyCurve(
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
    case "pv-array-battery-autonomy": {
      if (v.dailyLoadKwh <= 0 || v.peakSunHours <= 0) return null;
      const xMax = Math.max(v.batteryKwh * 3, 10);
      const n = 48;
      const withLosses: CurvePoint[] = [];
      const ideal: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const x = (i / n) * xMax;
        const y =
          (x * v.depthOfDischarge * v.roundTripEfficiency) / v.dailyLoadKwh;
        const yIdeal = (x * v.depthOfDischarge) / v.dailyLoadKwh;
        if (!Number.isFinite(y) || !Number.isFinite(yIdeal)) return null;
        withLosses.push({ x, y });
        ideal.push({ x, y: yIdeal });
      }
      const yMax = Math.max(withLosses[n].y, ideal[n].y) * 1.08;
      if (!Number.isFinite(yMax) || yMax <= 0) return null;
      const current =
        (v.batteryKwh * v.depthOfDischarge * v.roundTripEfficiency) /
        v.dailyLoadKwh;
      const markers: CurveMarker[] = [
        {
          label: `Design C_batt = ${fmtSci(v.batteryKwh)} kWh`,
          x: v.batteryKwh,
          y: current,
          tone: "accent",
        },
      ];
      const idxs = sampleIndices(withLosses.length);
      return {
        title: "Battery-only autonomy days vs. usable battery capacity",
        caption: `A ${fmtSci(v.batteryKwh)} kWh battery at ${fmtSci(v.depthOfDischarge * 100)} % depth of discharge and ${fmtSci(v.roundTripEfficiency * 100)} % round-trip efficiency supplies ${fmtSci(current)} days of standalone autonomy for a ${fmtSci(v.dailyLoadKwh)} kWh/day load. Daily array yield is ${fmtSci(v.arrayKwp * v.peakSunHours * v.derateFactor)} kWh/day. Synthetic teaching model only.`,
        xLabel: "Battery capacity C_batt (kWh)",
        yLabel: "Standalone autonomy (days)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax,
        series: [
          {
            label: "Autonomy with round-trip losses",
            tone: "primary",
            style: "solid",
            points: withLosses,
          },
          {
            label: "Ideal autonomy (η_rt = 1)",
            tone: "secondary",
            style: "dashed",
            points: ideal,
          },
        ],
        markers,
        tableHeaders: [
          "Battery capacity (kWh)",
          "Autonomy days (η_rt)",
          "Ideal autonomy days (η_rt = 1)",
        ],
        tableRows: idxs.map((idx) => [
          fmt(withLosses[idx].x),
          fmt(withLosses[idx].y),
          fmt(ideal[idx].y),
        ]),
      };
    }

    default:
      return null;
  }
}
