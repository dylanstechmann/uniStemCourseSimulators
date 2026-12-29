import type { StudyTool } from "../studyTools/shared";
import { curveMarker, curveSeries, fmt, fmtSci, sampleIndices } from "./shared";
import type { CurvePoint, StudyToolCurve } from "./shared";

export function buildRegenerativeBioCurve(
  tool: StudyTool,
  v: Record<string, number>,
): StudyToolCurve | null {
  switch (tool.id) {
    case "wlc-polymer-force": {
      if (v.extension >= v.contourLength || v.persistenceLength <= 0)
        return null;
      const kbt = 0.01380649 * v.temperature;
      const xActive = v.extension / v.contourLength;
      const xMax = Math.min(0.94, Math.max(0.85, xActive + 0.08));
      const n = 48;
      const wlc: CurvePoint[] = [];
      const linear: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const x = (i / n) * xMax;
        const f =
          (kbt / v.persistenceLength) *
          (1 / (4 * (1 - x) * (1 - x)) - 0.25 + x);
        const fLin = (1.5 * kbt * x) / v.persistenceLength;
        wlc.push({ x, y: f });
        linear.push({ x, y: fLin });
      }
      const fActive =
        (kbt / v.persistenceLength) *
        (1 / (4 * (1 - xActive) * (1 - xActive)) - 0.25 + xActive);
      const yMax = Math.max(fActive * 1.15, wlc[wlc.length - 1].y) * 1.05;
      const idxs = sampleIndices(wlc.length);
      return {
        title: "Worm-like chain force–extension curve",
        caption:
          "Nonlinear Marko–Siggia entropic tension diverges as z/Lc → 1 compared with the low-force linear spring tangent.",
        xLabel: "Fractional extension z/Lc",
        yLabel: "Force F (pN)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax,
        series: [
          curveSeries("WLC Marko–Siggia F(z/Lc)", wlc),
          curveSeries(
            "Low-force linear limit (3kBT/2Lp)·(z/Lc)",
            linear,
            "secondary",
            "dashed",
          ),
        ],
        markers: [
          curveMarker(`Active z/Lc = ${fmt(xActive)}`, xActive, fActive),
        ],
        tableHeaders: ["z/Lc", "WLC Force (pN)", "Linear limit (pN)"],
        tableRows: idxs.map((idx) => [
          fmt(wlc[idx].x),
          fmt(wlc[idx].y),
          fmt(linear[idx].y),
        ]),
      };
    }

    case "nernst-ghk-membrane": {
      if (
        v.temperature <= 0 ||
        v.kOut <= 0 ||
        v.kIn <= 0 ||
        v.naOut <= 0 ||
        v.naIn <= 0 ||
        v.pNaRatio < 0
      )
        return null;
      const rtOverFMv = ((8.314462618 * v.temperature) / 96485.33212) * 1000;
      const xMin = 1;
      const xMax = Math.max(120, v.kOut * 2);
      const n = 48;
      const ghkPts: CurvePoint[] = [];
      const nernstPts: CurvePoint[] = [];
      const evalGhk = (ko: number) =>
        rtOverFMv *
        Math.log((ko + v.pNaRatio * v.naOut) / (v.kIn + v.pNaRatio * v.naIn));
      const evalEk = (ko: number) => rtOverFMv * Math.log(ko / v.kIn);
      for (let i = 0; i <= n; i += 1) {
        const ko = xMin * Math.pow(xMax / xMin, i / n);
        ghkPts.push({ x: ko, y: evalGhk(ko) });
        nernstPts.push({ x: ko, y: evalEk(ko) });
      }
      const vmActive = evalGhk(v.kOut);
      const allY = [...ghkPts, ...nernstPts].map((p) => p.y);
      const yMin = Math.min(...allY) - 8;
      const yMax = Math.max(10, ...allY) + 8;
      const idxs = sampleIndices(ghkPts.length);
      return {
        title: "GHK membrane potential vs. extracellular [K⁺]o",
        caption:
          "Finite Na⁺ permeability (PNa/PK) flattens Vm above the ideal K⁺ Nernst asymptote at low extracellular [K⁺]o.",
        xLabel: "Extracellular [K⁺]o (mM)",
        yLabel: "Membrane potential (mV)",
        xMin,
        xMax,
        yMin,
        yMax,
        zeroLineY: true,
        series: [
          curveSeries("Two-ion GHK Vm", ghkPts),
          curveSeries("Ideal K⁺ Nernst EK", nernstPts, "secondary", "dashed"),
        ],
        markers: [
          curveMarker(
            `Active [K⁺]o = ${fmt(v.kOut)} mM (Vm = ${fmt(vmActive)} mV)`,
            v.kOut,
            vmActive,
          ),
        ],
        tableHeaders: ["[K⁺]o (mM)", "GHK Vm (mV)", "Nernst EK (mV)"],
        tableRows: idxs.map((idx) => [
          fmt(ghkPts[idx].x),
          fmt(ghkPts[idx].y),
          fmt(nernstPts[idx].y),
        ]),
      };
    }

    case "hardy-weinberg-chi-square": {
      if (
        !Number.isInteger(v.nAA) ||
        !Number.isInteger(v.nAa) ||
        !Number.isInteger(v.naa) ||
        v.nAA < 0 ||
        v.nAa < 0 ||
        v.naa < 0
      )
        return null;
      const total = v.nAA + v.nAa + v.naa;
      if (total <= 0) return null;
      const pHat = (2 * v.nAA + v.nAa) / (2 * total);
      const qHat = 1 - pHat;
      const obsAa = v.nAa / total;
      const expAa = 2 * pHat * qHat;
      const isPolymorphic = pHat > 0 && pHat < 1 && qHat > 0;
      let caption: string;
      if (isPolymorphic) {
        const eAA = total * pHat * pHat;
        const eAa = 2 * total * pHat * qHat;
        const eaa = total * qHat * qHat;
        const chiSq =
          (v.nAA - eAA) ** 2 / eAA +
          (v.nAa - eAa) ** 2 / eAa +
          (v.naa - eaa) ** 2 / eaa;
        caption = `Hardy–Weinberg genotype expectations across allele frequency p; sample estimate p̂ = ${fmt(pHat)} (q̂ = ${fmt(qHat)}, N = ${total}) gives 1-df Pearson χ² = ${fmt(chiSq)}.`;
      } else {
        caption = `Hardy–Weinberg genotype expectations across allele frequency p; monomorphic sample at p̂ = ${fmt(pHat)} (N = ${total}) has zero expected heterozygosity, so 1-df Pearson χ² is omitted.`;
      }
      const n = 50;
      const hetPts: CurvePoint[] = [];
      const homAAPts: CurvePoint[] = [];
      const homaaPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const p = i / n;
        const q = 1 - p;
        hetPts.push({ x: p, y: 2 * p * q });
        homAAPts.push({ x: p, y: p * p });
        homaaPts.push({ x: p, y: q * q });
      }
      const idxs = sampleIndices(hetPts.length);
      return {
        title: "Hardy–Weinberg equilibrium genotype frequencies",
        caption,
        xLabel: "Allele frequency p",
        yLabel: "Genotype frequency",
        xMin: 0,
        xMax: 1,
        yMin: 0,
        yMax: 1.05,
        series: [
          curveSeries("Expected heterozygotes 2pq", hetPts),
          curveSeries(
            "Expected homozygotes p²",
            homAAPts,
            "secondary",
            "dashed",
          ),
          curveSeries(
            "Expected homozygotes q²",
            homaaPts,
            "tertiary",
            "dotted",
          ),
        ],
        markers: [
          curveMarker(
            `Observed Hobs = ${fmt(obsAa)} at p̂ = ${fmt(pHat)}`,
            pHat,
            obsAa,
          ),
          curveMarker(
            `Expected HWE 2p̂q̂ = ${fmt(expAa)} at p̂ = ${fmt(pHat)}`,
            pHat,
            expAa,
            "primary",
          ),
        ],
        tableHeaders: [
          "Allele p",
          "Expected p²",
          "Expected 2pq",
          "Expected q²",
        ],
        tableRows: idxs.map((idx) => [
          fmt(hetPts[idx].x),
          fmt(homAAPts[idx].y),
          fmt(hetPts[idx].y),
          fmt(homaaPts[idx].y),
        ]),
      };
    }

    case "qpcr-amplification-efficiency": {
      if (
        v.slope < -4.5 ||
        v.slope > -2.5 ||
        v.initialCopies <= 0 ||
        v.ct < 0 ||
        v.ct > 50 ||
        v.deltaDeltaCt < -40 ||
        v.deltaDeltaCt > 40
      )
        return null;
      const log10N0 = Math.log10(v.initialCopies);
      const log10PerCycle = -1 / v.slope;
      const ampFactor = 10 ** log10PerCycle;
      const effPct = (ampFactor - 1) * 100;
      const foldChange = ampFactor ** -v.deltaDeltaCt;
      if (
        !Number.isFinite(log10N0) ||
        !Number.isFinite(ampFactor) ||
        !Number.isFinite(foldChange)
      )
        return null;
      const xMax = Math.max(35, Math.min(50, Math.ceil(v.ct)));
      const n = 40;
      const activePts: CurvePoint[] = [];
      const idealPts: CurvePoint[] = [];
      const log10Two = Math.log10(2);
      for (let i = 0; i <= n; i += 1) {
        const c = (i / n) * xMax;
        activePts.push({ x: c, y: log10N0 + c * log10PerCycle });
        idealPts.push({ x: c, y: log10N0 + c * log10Two });
      }
      const log10Active = log10N0 + v.ct * log10PerCycle;
      const yMin = log10N0 - 0.5;
      const yMax =
        Math.max(
          activePts[activePts.length - 1].y,
          idealPts[idealPts.length - 1].y,
          log10Active,
        ) + 0.6;
      const idxs = sampleIndices(activePts.length);
      return {
        title: "qPCR exponential log₁₀ copy number vs. cycle",
        caption: `Standard-curve slope m = ${fmt(v.slope)} gives E = ${fmt(effPct)}% (1 + E = ${fmt(ampFactor)}) and relative fold-change ${fmt(foldChange)}× at ΔΔCt = ${fmt(v.deltaDeltaCt)}. Synthetic exponential phase only.`,
        xLabel: "Amplification cycle c",
        yLabel: "log₁₀ copy number log₁₀ N(c)",
        xMin: 0,
        xMax,
        yMin,
        yMax,
        series: [
          curveSeries(
            `Active slope log₁₀ N(c) (E = ${fmt(effPct)}%)`,
            activePts,
          ),
          curveSeries(
            "Ideal 100% doubling log₁₀(N₀·2^c)",
            idealPts,
            "secondary",
            "dashed",
          ),
        ],
        markers: [
          curveMarker(
            `Active Ct = ${fmt(v.ct)} (log₁₀ N = ${fmt(log10Active)})`,
            v.ct,
            log10Active,
          ),
        ],
        tableHeaders: ["Cycle c", "Active log₁₀ N(c)", "Ideal 100% log₁₀ N(c)"],
        tableRows: idxs.map((idx) => [
          fmt(activePts[idx].x),
          fmt(activePts[idx].y),
          fmt(idealPts[idx].y),
        ]),
      };
    }

    case "bioinformatics-fba-hill-fdr": {
      if (
        v.activatorNm < 0 ||
        v.kdNm <= 0 ||
        v.hillN <= 0 ||
        v.hillN > 20 ||
        v.vMax <= 0 ||
        v.searchSpaceM <= 0 ||
        v.bitScore < 0 ||
        v.bitScore > 900 ||
        !Number.isInteger(v.rankK) ||
        v.rankK < 1 ||
        !Number.isInteger(v.totalHypothesesM) ||
        v.totalHypothesesM < 1 ||
        v.rankK > v.totalHypothesesM ||
        v.fdrAlpha <= 0 ||
        v.fdrAlpha > 1
      )
        return null;
      const eValue = v.searchSpaceM * 1e6 * 2 ** -v.bitScore;
      if (!Number.isFinite(eValue) || eValue <= 0) return null;
      const pBh = (v.rankK / v.totalHypothesesM) * v.fdrAlpha;
      const ratioActive = v.activatorNm / v.kdNm;
      if (!Number.isFinite(ratioActive)) return null;
      const evalHillPct = (r: number, hillN: number) => {
        if (r <= 0) return 0;
        if (r >= 1) return 100 / (1 + (1 / r) ** hillN);
        const rn = r ** hillN;
        return (100 * rn) / (1 + rn);
      };
      const xMax = Math.max(4, ratioActive * 1.35);
      if (!Number.isFinite(xMax) || xMax <= 0) return null;
      const n = 56;
      const hillPts: CurvePoint[] = [];
      const refPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const r = (i / n) * xMax;
        hillPts.push({ x: r, y: evalHillPct(r, v.hillN) });
        refPts.push({ x: r, y: evalHillPct(r, 1) });
      }
      const thetaActivePct = evalHillPct(ratioActive, v.hillN);
      const exprActive = (v.vMax * thetaActivePct) / 100;
      const switchSpanLog2 = Math.log2(81) / v.hillN;
      const idxs = sampleIndices(hillPts.length);
      return {
        title:
          "Hill transcriptional switch occupancy θ vs. activator ratio x/K",
        caption: `Cooperativity n = ${fmtSci(v.hillN)} narrows the 10%–90% activation window to ${fmtSci(switchSpanLog2)} log₂-fold doublings (compared with 6.34 doublings at n = 1). Paired bioinformatics checks yield Karlin–Altschul E = ${fmtSci(eValue)} and Benjamini–Hochberg threshold pBH = ${fmtSci(pBh)}.`,
        xLabel: "Relative activator concentration x/K",
        yLabel: "Fractional occupancy θ (%)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax: 105,
        series: [
          curveSeries(
            `Hill switch occupancy θ(x/K) (n = ${fmtSci(v.hillN)})`,
            hillPts,
          ),
          curveSeries(
            "Non-cooperative reference (n = 1)",
            refPts,
            "secondary",
            "dashed",
          ),
        ],
        markers: [
          curveMarker(
            `Active x/K = ${fmtSci(ratioActive)} (θ = ${fmtSci(thetaActivePct)}%, V = ${fmtSci(exprActive)} a.u.)`,
            ratioActive,
            thetaActivePct,
          ),
          curveMarker(
            "Half-maximal switch x/K = 1 (θ = 50%)",
            1,
            50,
            "secondary",
          ),
        ],
        tableHeaders: ["Ratio x/K", "Hill θ (%)", "n = 1 ref (%)"],
        tableRows: idxs.map((idx) => [
          fmtSci(hillPts[idx].x),
          fmtSci(hillPts[idx].y),
          fmtSci(refPts[idx].y),
        ]),
      };
    }

    case "synbio-rbs-toggle-burden": {
      const yMax = v.vMax * 1.08;
      if (!Number.isFinite(yMax) || yMax <= 0) return null;
      const evalPhi = (ratio: number) => {
        if (ratio <= 0) return 1;
        if (ratio >= 1) {
          const inv = (1 / ratio) ** v.n;
          return inv / (1 + inv);
        }
        return 1 / (1 + ratio ** v.n);
      };
      const evalActFrac = (ratio: number) =>
        v.fLeak + (1 - v.fLeak) * evalPhi(ratio);
      const ratioActive = v.R / v.K;
      const actActive = evalActFrac(ratioActive);
      const burdenDenom = 1 + v.bLoad;
      if (
        !Number.isFinite(ratioActive) ||
        !Number.isFinite(actActive) ||
        actActive <= 0
      )
        return null;
      const fcActive = 1 / actActive;
      const gEff = v.g0 / burdenDenom;
      const penaltyPct = (v.bLoad / burdenDenom) * 100;
      const xMax = Math.max(4, ratioActive * 1.5);
      if (!Number.isFinite(fcActive) || !Number.isFinite(xMax) || xMax <= 0)
        return null;
      const nPts = 56;
      const unbPts: CurvePoint[] = [];
      const effPts: CurvePoint[] = [];
      const fcVals: number[] = [];
      for (let i = 0; i <= nPts; i += 1) {
        const r = (i / nPts) * xMax;
        const af = evalActFrac(r);
        if (!Number.isFinite(af) || af <= 0) return null;
        const yU = v.vMax * af;
        const yE = yU / burdenDenom;
        const fc = 1 / af;
        if (
          !Number.isFinite(yU) ||
          !Number.isFinite(yE) ||
          !Number.isFinite(fc)
        )
          return null;
        unbPts.push({ x: r, y: yU });
        effPts.push({ x: r, y: yE });
        fcVals.push(fc);
      }
      const leakFloor = v.vMax * v.fLeak;
      const leakPts: CurvePoint[] = [
        { x: 0, y: leakFloor },
        { x: xMax, y: leakFloor },
      ];
      const yUnbActive = v.vMax * actActive;
      const yEffActive = yUnbActive / burdenDenom;
      const yUnbHalf = v.vMax * evalActFrac(1);
      const idxs = sampleIndices(unbPts.length);
      return {
        title: "Genetic circuit Hill repression & ribosomal-burden attenuation",
        caption: `Repressor ratio R/K = ${fmtSci(ratioActive)} (n = ${fmtSci(v.n)}) yields unburdened output ${fmtSci(yUnbActive)} a.u./min (FC = ${fmtSci(fcActive)}×); ribosomal load b_load = ${fmtSci(v.bLoad)} lowers circuit output to ${fmtSci(yEffActive)} a.u./min and trims growth from ${fmtSci(v.g0)} to ${fmtSci(gEff)} h⁻¹ (${fmtSci(penaltyPct)}% penalty). Synthetic teaching model only.`,
        xLabel: "Relative repressor concentration R/K",
        yLabel: "Steady-state promoter output (a.u./min)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax,
        series: [
          curveSeries("Unburdened transfer output Y_unburdened(R/K)", unbPts),
          curveSeries(
            `Burden-adjusted output Y_eff(R/K) (b_load = ${fmtSci(v.bLoad)})`,
            effPts,
            "secondary",
            "dashed",
          ),
          curveSeries(
            `Basal leak floor V_max·f_leak (${fmtSci(leakFloor)} a.u./min)`,
            leakPts,
            "tertiary",
            "dotted",
          ),
        ],
        markers: [
          curveMarker(
            `Active R/K = ${fmtSci(ratioActive)} (Y_eff = ${fmtSci(yEffActive)}, Y_unb = ${fmtSci(yUnbActive)} a.u./min)`,
            ratioActive,
            yEffActive,
          ),
          curveMarker(
            `Half-repression midpoint R/K = 1 (Y_unb = ${fmtSci(yUnbHalf)} a.u./min)`,
            1,
            yUnbHalf,
            "secondary",
          ),
        ],
        tableHeaders: [
          "Ratio R/K",
          "Unburdened Y (a.u./min)",
          "Burdened Y_eff (a.u./min)",
          "Fold-repression FC",
        ],
        tableRows: idxs.map((idx) => [
          fmtSci(unbPts[idx].x),
          fmtSci(unbPts[idx].y),
          fmtSci(effPts[idx].y),
          fmtSci(fcVals[idx]),
        ]),
      };
    }

    case "protein-folding-spr-library": {
      const rKjPerMolK = 8.314462618e-3;
      const tKActive = v.tempC + 273.15;
      const tMeltK = v.tMeltC + 273.15;
      const kDNm = (v.kOff / v.kOn) * 1e9;
      if (
        !Number.isFinite(tKActive) ||
        tKActive <= 0 ||
        !Number.isFinite(tMeltK) ||
        tMeltK <= 0 ||
        !Number.isFinite(kDNm) ||
        kDNm <= 0
      )
        return null;
      const evalDeltaG = (tempCelsius: number, tmK: number) =>
        -v.dH * (1 - (tempCelsius + 273.15) / tmK);
      const evalFoldPct = (tempCelsius: number, tmK: number) => {
        const tk = tempCelsius + 273.15;
        const dG = evalDeltaG(tempCelsius, tmK);
        const arg = dG / (rKjPerMolK * tk);
        if (arg > 700) return 0;
        if (arg < -700) return 100;
        return 100 / (1 + Math.exp(arg));
      };
      const dGActive = evalDeltaG(v.tempC, tMeltK);
      const fFoldActive = evalFoldPct(v.tempC, tMeltK);
      let thetaPct = 0;
      if (v.ligandNm > 0) {
        if (v.ligandNm >= kDNm) {
          thetaPct = 100 / (1 + kDNm / v.ligandNm);
        } else {
          const ratio = v.ligandNm / kDNm;
          thetaPct = (100 * ratio) / (1 + ratio);
        }
      }
      const pCovPct = -Math.expm1(-v.screenedN / v.libraryL) * 100;
      const xMin = Math.min(v.tMeltC - 25, v.tempC);
      const xMax = Math.max(v.tMeltC + 25, v.tempC);
      if (
        !Number.isFinite(dGActive) ||
        !Number.isFinite(fFoldActive) ||
        !Number.isFinite(thetaPct) ||
        !Number.isFinite(pCovPct) ||
        !Number.isFinite(xMin) ||
        !Number.isFinite(xMax) ||
        xMax <= xMin ||
        xMin <= -273.15
      )
        return null;
      const nPts = 56;
      const foldPts: CurvePoint[] = [];
      const stabPts: CurvePoint[] = [];
      const midPts: CurvePoint[] = [
        { x: xMin, y: 50 },
        { x: xMax, y: 50 },
      ];
      const dgVals: number[] = [];
      for (let i = 0; i <= nPts; i += 1) {
        const tc = xMin + (i / nPts) * (xMax - xMin);
        const fVal = evalFoldPct(tc, tMeltK);
        const fStab = evalFoldPct(tc, tMeltK + 5);
        const dG = evalDeltaG(tc, tMeltK);
        if (
          !Number.isFinite(fVal) ||
          !Number.isFinite(fStab) ||
          !Number.isFinite(dG)
        )
          return null;
        foldPts.push({ x: tc, y: fVal });
        stabPts.push({ x: tc, y: fStab });
        dgVals.push(dG);
      }
      const idxs = sampleIndices(foldPts.length);
      return {
        title: "Two-state thermal denaturation melting curve f_fold(T)",
        caption: `At T = ${fmtSci(v.tempC)} °C (T_m = ${fmtSci(v.tMeltC)} °C, ΔH_m = ${fmtSci(v.dH)} kJ/mol), ΔG_fold = ${fmtSci(dGActive)} kJ/mol gives f_fold = ${fmtSci(fFoldActive)}%. Paired checks: SPR K_D = ${fmtSci(kDNm)} nM (θ = ${fmtSci(thetaPct)}%) and Poisson library coverage P_cov = ${fmtSci(pCovPct)}%. Synthetic teaching model only.`,
        xLabel: "Temperature T (°C)",
        yLabel: "Folded protein fraction f_fold (%)",
        xMin,
        xMax,
        yMin: 0,
        yMax: 105,
        series: [
          curveSeries(
            `Active two-state f_fold(T) (T_m = ${fmtSci(v.tMeltC)} °C)`,
            foldPts,
          ),
          curveSeries(
            `Stabilized +5 °C mutant (T_m = ${fmtSci(v.tMeltC + 5)} °C)`,
            stabPts,
            "secondary",
            "dashed",
          ),
          curveSeries(
            "50% melting midpoint (f_fold = 50%)",
            midPts,
            "tertiary",
            "dotted",
          ),
        ],
        markers: [
          curveMarker(
            `Active T = ${fmtSci(v.tempC)} °C (f_fold = ${fmtSci(fFoldActive)}%)`,
            v.tempC,
            fFoldActive,
          ),
          curveMarker(
            `Melting midpoint T_m = ${fmtSci(v.tMeltC)} °C (50%)`,
            v.tMeltC,
            50,
            "secondary",
          ),
        ],
        tableHeaders: [
          "Temperature T (°C)",
          "Folded f_fold (%)",
          "ΔG_fold (kJ/mol)",
        ],
        tableRows: idxs.map((idx) => [
          fmtSci(foldPts[idx].x),
          fmtSci(foldPts[idx].y),
          fmtSci(dgVals[idx]),
        ]),
      };
    }

    case "epigenetics-methylation-gompertz-clock": {
      const betaBulk =
        v.fracCellType1 * v.betaType1 + (1 - v.fracCellType1) * v.betaType2;
      const confoundShift = betaBulk - v.betaType1;
      const logPm = Math.log1p(v.maintenanceFidelity - 1);
      const driftExponent = v.divisions * logPm;
      const mrdtYr = Math.LN2 / v.gompertzRatePerYr;
      if (
        !Number.isFinite(betaBulk) ||
        !Number.isFinite(driftExponent) ||
        !Number.isFinite(mrdtYr) ||
        mrdtYr <= 0
      )
        return null;
      const betaDrift = v.beta0 * Math.exp(driftExponent);
      const nPts = 40;
      const fSet = new Set<number>([0, 1, v.fracCellType1]);
      for (let i = 1; i < nPts; i += 1) {
        fSet.add(i / nPts);
      }
      const fGrid = Array.from(fSet).sort((a, b) => a - b);
      const bulkPts: CurvePoint[] = fGrid.map((f1) => ({
        x: f1,
        y: f1 * v.betaType1 + (1 - f1) * v.betaType2,
      }));
      const pureType1Pts: CurvePoint[] = [
        { x: 0, y: v.betaType1 },
        { x: 1, y: v.betaType1 },
      ];
      const driftRefPts: CurvePoint[] = [
        { x: 0, y: betaDrift },
        { x: 1, y: betaDrift },
      ];
      const idxs = sampleIndices(bulkPts.length);
      return {
        title:
          "Observed bulk CpG methylation β_bulk vs. cell-type-1 fraction f₁",
        caption: `At f₁ = ${fmtSci(v.fracCellType1)}, bulk tissue methylation β_bulk = ${fmtSci(betaBulk)} shifts by Δβ = ${fmtSci(confoundShift)} from pure cell type 1 (β₁ = ${fmtSci(v.betaType1)}). Paired checks: post-drift β(${fmtSci(v.divisions)}) = ${fmtSci(betaDrift)} at p_m = ${fmtSci(v.maintenanceFidelity)}; Gompertz MRDT = ${fmtSci(mrdtYr)} yr. Synthetic teaching model only.`,
        xLabel: "Cell-type-1 fraction f₁",
        yLabel: "Observed CpG methylation β",
        xMin: 0,
        xMax: 1,
        yMin: 0,
        yMax: 1.05,
        series: [
          curveSeries("Bulk mixture β_bulk(f₁) = f₁ β₁ + (1 − f₁) β₂", bulkPts),
          curveSeries(
            `Pure cell-type-1 reference β₁ = ${fmtSci(v.betaType1)}`,
            pureType1Pts,
            "secondary",
            "dashed",
          ),
          curveSeries(
            `Post-drift reference β(n) = ${fmtSci(betaDrift)}`,
            driftRefPts,
            "tertiary",
            "dotted",
          ),
        ],
        markers: [
          curveMarker(
            `Active f₁ = ${fmtSci(v.fracCellType1)} (β_bulk = ${fmtSci(betaBulk)})`,
            v.fracCellType1,
            betaBulk,
          ),
          curveMarker(
            `Pure cell type 1 f₁ = 1 (β₁ = ${fmtSci(v.betaType1)})`,
            1,
            v.betaType1,
            "secondary",
          ),
        ],
        tableHeaders: [
          "Cell-type-1 fraction f₁",
          "Bulk β_bulk",
          "Shift β_bulk − β₁",
        ],
        tableRows: idxs.map((idx) => [
          fmtSci(bulkPts[idx].x),
          fmtSci(bulkPts[idx].y),
          fmtSci(bulkPts[idx].y - v.betaType1),
        ]),
      };
    }

    case "neuro-hodgkin-huxley-cable-length": {
      const resistRatio = v.rMemOhmCm2 / v.rAxialOhmCm;
      if (!Number.isFinite(resistRatio) || resistRatio <= 0) return null;
      const lambdaUm = 50 * Math.sqrt(resistRatio) * Math.sqrt(v.diameterUm);
      const tauMs = v.rMemOhmCm2 * v.cMemUfCm2 * 1e-3;
      const vUnmyel = v.unmyelCoeff * Math.sqrt(v.diameterUm);
      const vMyel = v.myelCoeff * v.diameterUm;
      if (
        !Number.isFinite(lambdaUm) ||
        lambdaUm <= 0 ||
        !Number.isFinite(tauMs) ||
        tauMs <= 0 ||
        !Number.isFinite(vUnmyel) ||
        vUnmyel <= 0 ||
        !Number.isFinite(vMyel)
      )
        return null;
      const xActiveRatio = v.distanceUm / lambdaUm;
      if (!Number.isFinite(xActiveRatio)) return null;
      const attActivePct = 100 * Math.exp(-xActiveRatio);
      const lambda2d = lambdaUm * Math.SQRT2;
      const xMax = Math.max(3 * lambdaUm, v.distanceUm * 1.3);
      if (!Number.isFinite(xMax) || xMax <= 0) return null;

      const nPts = 52;
      const xSet = new Set<number>([0, xMax, v.distanceUm]);
      if (lambdaUm <= xMax) xSet.add(lambdaUm);
      for (let i = 1; i < nPts; i += 1) xSet.add((i / nPts) * xMax);
      const xGrid = Array.from(xSet).sort((a, b) => a - b);

      const activePts: CurvePoint[] = [];
      const doubleDPts: CurvePoint[] = [];
      for (const x of xGrid) {
        activePts.push({ x, y: 100 * Math.exp(-x / lambdaUm) });
        doubleDPts.push({ x, y: 100 * Math.exp(-x / lambda2d) });
      }
      const oneOverE = 100 * Math.exp(-1);
      const eLinePts: CurvePoint[] = [
        { x: 0, y: oneOverE },
        { x: xMax, y: oneOverE },
      ];
      const idxs = sampleIndices(activePts.length);
      return {
        title:
          "Passive dendritic electrotonic attenuation V(x)/V₀ vs. distance",
        caption: `Length constant λ = ${fmtSci(lambdaUm)} μm and τ_m = ${fmtSci(tauMs)} ms yield V(${fmtSci(v.distanceUm)} μm)/V₀ = ${fmtSci(attActivePct)}%; doubling diameter increases λ by √2 to ${fmtSci(lambda2d)} μm. Paired velocity scaling: v_u = ${fmtSci(vUnmyel)} m/s vs. v_m = ${fmtSci(vMyel)} m/s (${fmtSci(vMyel / vUnmyel)}×). Synthetic teaching model only.`,
        xLabel: "Axial distance x (μm)",
        yLabel: "Electrotonic voltage V(x)/V₀ (%)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax: 105,
        series: [
          curveSeries(
            `Active diameter d = ${fmtSci(v.diameterUm)} μm (λ = ${fmtSci(lambdaUm)} μm)`,
            activePts,
          ),
          curveSeries(
            `Doubled diameter 2d = ${fmtSci(2 * v.diameterUm)} μm (λ = ${fmtSci(lambda2d)} μm)`,
            doubleDPts,
            "secondary",
            "dashed",
          ),
          curveSeries(
            "Length-constant 1/e level (36.79%)",
            eLinePts,
            "tertiary",
            "dotted",
          ),
        ],
        markers: [
          curveMarker(
            `Active x = ${fmtSci(v.distanceUm)} μm (${fmtSci(attActivePct)}%)`,
            v.distanceUm,
            attActivePct,
          ),
          curveMarker(
            `Length constant λ = ${fmtSci(lambdaUm)} μm (36.79%)`,
            lambdaUm,
            oneOverE,
            "secondary",
          ),
        ],
        tableHeaders: [
          "Distance x (μm)",
          "Active V/V₀ (%)",
          "2d ref V/V₀ (%)",
          "Electrotonic x/λ",
        ],
        tableRows: idxs.map((idx) => [
          fmtSci(activePts[idx].x),
          fmtSci(activePts[idx].y),
          fmtSci(doubleDPts[idx].y),
          fmtSci(activePts[idx].x / lambdaUm),
        ]),
      };
    }

    case "flow-cytometry-compensation-poisson": {
      if (
        v.negRsd <= 0 ||
        v.spilloverFrac < 0 ||
        v.spilloverFrac > 1 ||
        v.lambda < 0 ||
        v.lambda > 20 ||
        v.totalDroplets < 1
      )
        return null;
      const stainIndex = (v.posMfi - v.negMfi) / (2 * v.negRsd);
      const compCh2 = v.rawCh2 - v.spilloverFrac * v.rawCh1;
      const evalOcc = (lam: number) => {
        const p0 = Math.exp(-lam);
        const p1 = lam * p0;
        const pOcc = -Math.expm1(-lam);
        const pMulti =
          lam < 1e-4
            ? 0.5 * lam * lam * (1 - (2 * lam) / 3 + (lam * lam) / 4)
            : Math.max(0, pOcc - p1);
        const pMultiOcc =
          lam === 0
            ? 0
            : lam < 1e-4
              ? (0.5 * lam * (1 - (2 * lam) / 3 + (lam * lam) / 4)) /
                (1 - 0.5 * lam + (lam * lam) / 6)
              : pMulti / pOcc;
        return {
          p1Pct: p1 * 100,
          pMultiPct: pMulti * 100,
          pMultiOccPct: pMultiOcc * 100,
        };
      };
      const active = evalOcc(v.lambda);
      const expectedSinglets = (v.totalDroplets * active.p1Pct) / 100;
      if (
        !Number.isFinite(stainIndex) ||
        !Number.isFinite(compCh2) ||
        !Number.isFinite(expectedSinglets)
      )
        return null;

      const xMax = Math.max(2.0, Math.min(20, v.lambda * 1.4));
      const nPts = 52;
      const lamSet = new Set<number>([0, 1, v.lambda, xMax]);
      for (let i = 1; i < nPts; i += 1) {
        lamSet.add((i / nPts) * xMax);
      }
      const lamGrid = Array.from(lamSet).sort((a, b) => a - b);
      const singletPts: CurvePoint[] = [];
      const multipletPts: CurvePoint[] = [];
      const occMultipletPts: CurvePoint[] = [];
      for (const lam of lamGrid) {
        const stats = evalOcc(lam);
        singletPts.push({ x: lam, y: stats.p1Pct });
        multipletPts.push({ x: lam, y: stats.pMultiPct });
        occMultipletPts.push({ x: lam, y: stats.pMultiOccPct });
      }
      const peakSingletPct = 100 * Math.exp(-1);
      const idxs = sampleIndices(singletPts.length);
      return {
        title: "Poisson droplet singlet & multiplet fractions vs. loading λ",
        caption: `At λ = ${fmtSci(v.lambda)} cells/droplet, singlets reach ${fmtSci(active.p1Pct)}% (${fmtSci(expectedSinglets)} cells) with occupied multiplet rate ${fmtSci(active.pMultiOccPct)}%; peak total singlets occur at λ = 1 (36.79%, where 41.8% of occupied droplets are multiplets). Paired cytometry checks: SI = ${fmtSci(stainIndex)}, I₂,comp = ${fmtSci(compCh2)} a.u. Synthetic teaching model only.`,
        xLabel: "Droplet cell loading λ (cells/droplet)",
        yLabel: "Droplet / occupied fraction (%)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax: 105,
        series: [
          curveSeries("Singlet fraction P(1) = λe^(−λ) (%)", singletPts),
          curveSeries(
            "Multiplet fraction P(≥2) = 1 − (1 + λ)e^(−λ) (%)",
            multipletPts,
            "secondary",
            "dashed",
          ),
          curveSeries(
            "Occupied multiplet rate P(≥2 | ≥1) (%)",
            occMultipletPts,
            "tertiary",
            "dotted",
          ),
        ],
        markers: [
          curveMarker(
            `Active λ = ${fmtSci(v.lambda)} (singlet ${fmtSci(active.p1Pct)}%, occ. multiplet ${fmtSci(active.pMultiOccPct)}%)`,
            v.lambda,
            active.p1Pct,
          ),
          curveMarker(
            `Peak singlet λ = 1 (${fmtSci(peakSingletPct)}%)`,
            1,
            peakSingletPct,
            "secondary",
          ),
        ],
        tableHeaders: [
          "Loading λ",
          "Singlet P(1) (%)",
          "Multiplet P(≥2) (%)",
          "Occ. multiplet (%)",
        ],
        tableRows: idxs.map((idx) => [
          fmtSci(singletPts[idx].x),
          fmtSci(singletPts[idx].y),
          fmtSci(multipletPts[idx].y),
          fmtSci(occMultipletPts[idx].y),
        ]),
      };
    }

    default:
      return null;
  }
}
