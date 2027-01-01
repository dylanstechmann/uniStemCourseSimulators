import type { StudyTool } from "../studyTools/shared";
import { curveMarker, curveSeries, fmt, fmtSci, sampleIndices } from "./shared";
import type { CurveMarker, CurvePoint, StudyToolCurve } from "./shared";

export function buildRegenerativeDeliveryTissueCurve(
  tool: StudyTool,
  v: Record<string, number>,
): StudyToolCurve | null {
  switch (tool.id) {
    case "dlvo-colloid-stability": {
      const kbtJ = 1.380649e-23 * 298.15;
      const eps0 = 8.8541878128e-12;
      const epsR = 78.4;
      const debyeNm = 0.304 / Math.sqrt(v.ionicStrength);
      const radiusM = v.radius * 1e-9;
      const psiV = v.zetaPotential * 1e-3;
      const hMin = 0.5;
      const hMax = Math.max(
        8,
        Math.min(20, Math.max(v.separation * 2.5, debyeNm * 4)),
      );
      const n = 50;
      const elPts: CurvePoint[] = [];
      const vdwPts: CurvePoint[] = [];
      const netPts: CurvePoint[] = [];
      const evalAt = (h: number) => {
        const uEl =
          (2 *
            Math.PI *
            eps0 *
            epsR *
            radiusM *
            psiV *
            psiV *
            Math.exp(-h / debyeNm)) /
          kbtJ;
        const uVdw = (-v.hamaker * 1e-20 * v.radius) / (12 * h * kbtJ);
        return { uEl, uVdw, uNet: uEl + uVdw };
      };
      const active = evalAt(v.separation);
      const clip = Math.max(
        40,
        Math.abs(active.uEl) * 1.5,
        Math.abs(active.uVdw) * 1.5,
      );
      const clamp = (val: number) => Math.max(-clip, Math.min(clip, val));
      for (let i = 0; i <= n; i += 1) {
        const h = hMin + (i / n) * (hMax - hMin);
        const { uEl, uVdw, uNet } = evalAt(h);
        elPts.push({ x: h, y: clamp(uEl) });
        vdwPts.push({ x: h, y: clamp(uVdw) });
        netPts.push({ x: h, y: clamp(uNet) });
      }
      const ys = [...elPts, ...vdwPts, ...netPts].map((p) => p.y);
      const yMin = Math.min(-5, ...ys) * 1.08;
      const yMax = Math.max(5, ...ys) * 1.08;
      const idxs = sampleIndices(netPts.length);
      return {
        title: "DLVO interaction potential vs separation",
        caption:
          "Balance between Debye-screened electrostatic repulsion (Uel > 0) and van der Waals attraction (UvdW < 0) in units of kBT.",
        xLabel: "Surface separation h (nm)",
        yLabel: "Potential U (kBT)",
        xMin: hMin,
        xMax: hMax,
        yMin,
        yMax,
        zeroLineY: true,
        series: [
          curveSeries("Net DLVO Unet", netPts),
          curveSeries("Electrostatic Uel", elPts, "tertiary", "dashed"),
          curveSeries("van der Waals UvdW", vdwPts, "secondary", "dotted"),
        ],
        markers: [
          curveMarker(
            `Active h = ${fmt(v.separation)} nm`,
            v.separation,
            clamp(active.uNet),
          ),
          curveMarker(
            `Debye κ⁻¹ = ${fmt(debyeNm)} nm`,
            debyeNm,
            undefined,
            "tertiary",
          ),
        ],
        tableHeaders: ["h (nm)", "Uel (kBT)", "UvdW (kBT)", "Unet (kBT)"],
        tableRows: idxs.map((idx) => [
          fmt(netPts[idx].x),
          fmt(elPts[idx].y),
          fmt(vdwPts[idx].y),
          fmt(netPts[idx].y),
        ]),
      };
    }

    case "scaffold-porosity-modulus": {
      if (v.porosity >= 1) return null;
      const e0 = v.solidModulus * (1 - v.porosity) ** 2;
      const tHalf = v.decayRate > 0 ? Math.LN2 / v.decayRate : 0;
      const tMax = Math.max(v.timeDays * 1.6, tHalf * 2.2, 30);
      const n = 48;
      const scafPts: CurvePoint[] = [];
      const totalPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const t = (i / n) * tMax;
        const eScaf = e0 * Math.exp(-v.decayRate * t);
        scafPts.push({ x: t, y: eScaf });
        totalPts.push({ x: t, y: eScaf + v.tissueModulus });
      }
      const eScafActive = e0 * Math.exp(-v.decayRate * v.timeDays);
      const yMax = Math.max(e0 + v.tissueModulus, 0.5) * 1.08;
      const markers: CurveMarker[] = [
        curveMarker(
          `Active day ${fmt(v.timeDays)}`,
          v.timeDays,
          eScafActive + v.tissueModulus,
        ),
      ];
      if (tHalf > 0 && tHalf <= tMax) {
        markers.push(
          curveMarker(
            `Scaffold t½ = ${fmt(tHalf)} d`,
            tHalf,
            e0 / 2,
            "secondary",
          ),
        );
      }
      const idxs = sampleIndices(scafPts.length);
      return {
        title: "Scaffold degradation & parallel tissue modulus",
        caption:
          "First-order hydrolytic stiffness decay Escaf(t) compared with parallel scaffold + ingrown tissue composite Etotal(t).",
        xLabel: "Degradation time t (days)",
        yLabel: "Modulus E (MPa)",
        xMin: 0,
        xMax: tMax,
        yMin: 0,
        yMax,
        series: [
          curveSeries("Composite Etotal(t)", totalPts),
          curveSeries("Scaffold only Escaf(t)", scafPts, "secondary", "dashed"),
        ],
        markers,
        tableHeaders: ["Time (days)", "Escaf (MPa)", "Etotal (MPa)"],
        tableRows: idxs.map((idx) => [
          fmt(scafPts[idx].x),
          fmt(scafPts[idx].y),
          fmt(totalPts[idx].y),
        ]),
      };
    }

    case "dose-response-hill-binding": {
      const logKd = Math.log10(v.kd);
      const logMin = logKd - 2.2;
      const logMax = logKd + 2.2;
      const n = 50;
      const pts: CurvePoint[] = [];
      const thetaOf = (conc: number) => {
        if (conc <= 0) return 0;
        return conc >= v.kd
          ? 1 / (1 + (v.kd / conc) ** v.hillN)
          : (conc / v.kd) ** v.hillN / (1 + (conc / v.kd) ** v.hillN);
      };
      for (let i = 0; i <= n; i += 1) {
        const lx = logMin + (i / n) * (logMax - logMin);
        pts.push({ x: lx, y: thetaOf(10 ** lx) * 100 });
      }
      const markers: CurveMarker[] = [
        curveMarker(`Kd (${fmt(v.kd)} nM)`, logKd, 50, "secondary"),
      ];
      if (v.ligand > 0) {
        const lxActive = Math.max(
          logMin,
          Math.min(logMax, Math.log10(v.ligand)),
        );
        markers.unshift(
          curveMarker(
            `Active [L] = ${fmt(v.ligand)} nM`,
            lxActive,
            thetaOf(v.ligand) * 100,
          ),
        );
      }
      const idxs = sampleIndices(pts.length);
      return {
        title: "Hill receptor–ligand binding isotherm",
        caption:
          "Equilibrium fractional occupancy θ versus log₁₀([L] in nM); steeper nH narrows the 10%–90% transition around Kd.",
        xLabel: "log₁₀([L] in nM)",
        yLabel: "Fractional occupancy θ (%)",
        xMin: logMin,
        xMax: logMax,
        yMin: 0,
        yMax: 105,
        series: [curveSeries(`Hill curve (nH = ${fmt(v.hillN)})`, pts)],
        markers,
        tableHeaders: ["log₁₀([L]/nM)", "[L] (nM)", "Occupancy θ (%)"],
        tableRows: idxs.map((idx) => [
          fmt(pts[idx].x),
          fmt(10 ** pts[idx].x),
          fmt(pts[idx].y),
        ]),
      };
    }

    case "cell-population-doublings-passage": {
      if (
        v.initialCells <= 0 ||
        v.finalCells <= 0 ||
        v.elapsedHours <= 0 ||
        v.priorPdl < 0 ||
        v.targetSeed <= 0
      )
        return null;
      const mu = Math.log(v.finalCells / v.initialCells) / v.elapsedHours;
      const deltaPdl = Math.log2(v.finalCells / v.initialCells);
      const cumulativePdl = v.priorPdl + deltaPdl;
      const xMax = v.elapsedHours * 1.4;
      const yCap = Math.max(v.finalCells, v.initialCells, v.targetSeed) * 4;
      if (
        !Number.isFinite(mu) ||
        !Number.isFinite(deltaPdl) ||
        !Number.isFinite(xMax) ||
        !Number.isFinite(yCap)
      )
        return null;
      const n = 48;
      const countPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const t = (i / n) * xMax;
        const count = Math.min(yCap, v.initialCells * Math.exp(mu * t));
        countPts.push({ x: t, y: count });
      }
      const targetPts: CurvePoint[] = [
        { x: 0, y: v.targetSeed },
        { x: xMax, y: v.targetSeed },
      ];
      const yMax =
        Math.max(
          v.targetSeed,
          v.finalCells,
          v.initialCells,
          ...countPts.map((p) => p.y),
        ) * 1.08;
      if (!Number.isFinite(yMax) || yMax <= 0) return null;
      const caption =
        v.finalCells > v.initialCells
          ? `Balanced exponential passage growth with doubling time td = ${fmt(Math.LN2 / mu)} h (μ = ${fmt(mu)} 1/h, cumulative PDL = ${fmt(cumulativePdl)}, split ratio ${fmt(v.finalCells / v.targetSeed)}×) relative to next-passage seed Nseed.`
          : v.finalCells < v.initialCells
            ? `Declining cell trajectory (Nf < N₀, ΔPDL = ${fmt(deltaPdl)}, μ = ${fmt(mu)} 1/h, cumulative PDL = ${fmt(cumulativePdl)}); doubling time td is omitted when Nf ≤ N₀.`
            : `Non-growing stationary trajectory (Nf = N₀, ΔPDL = 0, cumulative PDL = ${fmt(cumulativePdl)}); doubling time td is omitted when Nf ≤ N₀.`;
      const idxs = sampleIndices(countPts.length);
      return {
        title: "Exponential passage growth & doubling trajectory",
        caption,
        xLabel: "Culture time t (h)",
        yLabel: "Cell count N(t) (×10⁵ cells)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax,
        series: [
          curveSeries("Exponential cell count N(t)", countPts),
          curveSeries(
            `Target seed Nseed = ${fmt(v.targetSeed)} ×10⁵`,
            targetPts,
            "secondary",
            "dashed",
          ),
        ],
        markers: [
          curveMarker(
            `Harvest Δt = ${fmt(v.elapsedHours)} h (ΔPDL = ${fmt(deltaPdl)})`,
            v.elapsedHours,
            v.finalCells,
          ),
        ],
        tableHeaders: [
          "Time t (h)",
          "Cell count N(t) (×10⁵)",
          "ΔPDL (doublings)",
        ],
        tableRows: idxs.map((idx) => [
          fmt(countPts[idx].x),
          fmt(countPts[idx].y),
          fmt((mu * countPts[idx].x) / Math.LN2),
        ]),
      };
    }

    case "viral-vector-moi-poisson": {
      if (
        v.moi < 0 ||
        v.moi > 100 ||
        v.cellCount < 1 ||
        !Number.isInteger(v.targetK) ||
        v.targetK < 1 ||
        v.targetK > 100
      )
        return null;
      const xMax = Math.max(6, v.moi * 1.2);
      const n = 48;
      const transPts: CurvePoint[] = [];
      const multiPts: CurvePoint[] = [];
      const singlePts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const lam = (i / n) * xMax;
        const p0 = Math.exp(-lam);
        const pTrans = -Math.expm1(-lam);
        const p1 = lam * p0;
        const pMulti = Math.max(0, pTrans - p1);
        transPts.push({ x: lam, y: pTrans * 100 });
        multiPts.push({ x: lam, y: pMulti * 100 });
        singlePts.push({ x: lam, y: p1 * 100 });
      }
      const p0Act = Math.exp(-v.moi);
      const pTransAct = -Math.expm1(-v.moi) * 100;
      const p1Act = v.moi * p0Act * 100;
      const pMultiAct = Math.max(0, pTransAct - p1Act);
      const idxs = sampleIndices(transPts.length);
      return {
        title: "Synthetic Poisson transduction & multi-copy fractions vs. MOI",
        caption: `Raising MOI increases total transduced fraction 1 − e^(−λ) while rapidly shifting cells into multi-copy occupancy P(≥2); single-copy occupancy P(1) peaks at 36.8% when MOI = 1. Non-clinical synthetic teaching model only.`,
        xLabel: "Multiplicity of infection (MOI λ)",
        yLabel: "Cell population fraction (%)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax: 105,
        series: [
          curveSeries("Transduced P(≥1) = 1 − e^(−λ)", transPts),
          curveSeries(
            "Multi-copy P(≥2) = 1 − (1 + λ)e^(−λ)",
            multiPts,
            "secondary",
            "dashed",
          ),
          curveSeries(
            "Single-copy P(1) = λe^(−λ)",
            singlePts,
            "tertiary",
            "dotted",
          ),
        ],
        markers: [
          curveMarker(
            `Active MOI = ${fmt(v.moi)} (transduced ${fmt(pTransAct)}%)`,
            v.moi,
            pTransAct,
          ),
          curveMarker(
            `Active multi-copy P(≥2) = ${fmt(pMultiAct)}%`,
            v.moi,
            pMultiAct,
            "secondary",
          ),
        ],
        tableHeaders: [
          "MOI λ",
          "Transduced P(≥1) (%)",
          "Multi-copy P(≥2) (%)",
          "Single-copy P(1) (%)",
        ],
        tableRows: idxs.map((idx) => [
          fmt(transPts[idx].x),
          fmt(transPts[idx].y),
          fmt(multiPts[idx].y),
          fmt(singlePts[idx].y),
        ]),
      };
    }

    case "nanocarrier-two-compartment-pk": {
      if (
        v.ampA < 0 ||
        v.alpha <= 0 ||
        v.ampB < 0 ||
        v.beta <= 0 ||
        v.timeH < 0 ||
        v.monomerLength <= 0 ||
        v.degreeN < 1 ||
        v.graftSpacing <= 0
      )
        return null;
      const tHalfBeta = Math.LN2 / v.beta;
      const floryRadius = v.monomerLength * v.degreeN ** 0.6;
      const brushRatio = floryRadius / v.graftSpacing;
      const naturalMax = Math.min(240, Math.max(24, 3 * tHalfBeta));
      const tMax = Math.max(naturalMax, Math.min(1000, v.timeH * 1.15));
      if (!Number.isFinite(tHalfBeta) || !Number.isFinite(tMax) || tMax <= 0)
        return null;
      const n = 50;
      const totalPts: CurvePoint[] = [];
      const termPts: CurvePoint[] = [];
      const evalC = (tau: number) =>
        v.ampA * Math.exp(-v.alpha * tau) + v.ampB * Math.exp(-v.beta * tau);
      for (let i = 0; i <= n; i += 1) {
        const tau = (i / n) * tMax;
        totalPts.push({ x: tau, y: evalC(tau) });
        termPts.push({ x: tau, y: v.ampB * Math.exp(-v.beta * tau) });
      }
      const cActive = evalC(v.timeH);
      const yMax = Math.max(1, v.ampA + v.ampB) * 1.08;
      const markers: CurveMarker[] = [];
      if (v.timeH <= tMax) {
        markers.push(
          curveMarker(
            `Active t = ${fmt(v.timeH)} h (C₁ = ${fmt(cActive)} mg/L)`,
            v.timeH,
            cActive,
          ),
        );
      }
      if (tHalfBeta <= tMax) {
        markers.push(
          curveMarker(
            `Terminal t₁/₂,β = ${fmt(tHalfBeta)} h`,
            tHalfBeta,
            evalC(tHalfBeta),
            "secondary",
          ),
        );
      }
      const regimeLabel =
        brushRatio > 1
          ? `PEG brush regime (RF/D = ${fmt(brushRatio)} > 1)`
          : `PEG mushroom/transition regime (RF/D = ${fmt(brushRatio)} ≤ 1)`;
      const idxs = sampleIndices(totalPts.length);
      return {
        title: "Synthetic two-compartment nanocarrier concentration vs. time",
        caption: `Bi-exponential mass-balance decay with terminal half-life t₁/₂,β = ${fmt(tHalfBeta)} h and ${regimeLabel}. Strictly synthetic teaching model — not clinical dosing.`,
        xLabel: "Elapsed time τ (h)",
        yLabel: "Synthetic concentration C₁(τ) (mg/L)",
        xMin: 0,
        xMax: tMax,
        yMin: 0,
        yMax,
        series: [
          curveSeries("Total synthetic C₁(τ) = Ae^(−ατ) + Be^(−βτ)", totalPts),
          curveSeries(
            "Terminal phase Be^(−βτ)",
            termPts,
            "secondary",
            "dashed",
          ),
        ],
        markers,
        tableHeaders: [
          "Time τ (h)",
          "Total C₁(τ) (mg/L)",
          "Terminal Be^(−βτ) (mg/L)",
        ],
        tableRows: idxs.map((idx) => [
          fmt(totalPts[idx].x),
          fmt(totalPts[idx].y),
          fmt(termPts[idx].y),
        ]),
      };
    }

    case "microfluidic-poiseuille-peclet": {
      if (
        v.heightUm <= 0 ||
        v.widthUm <= 0 ||
        v.lengthMm <= 0 ||
        v.flowRateUlMin <= 0 ||
        v.viscosityMPaS <= 0 ||
        v.diffusivityUm2S <= 0
      )
        return null;
      const hM = v.heightUm * 1e-6;
      const wM = v.widthUm * 1e-6;
      const lM = v.lengthMm * 1e-3;
      const qM3S = (v.flowRateUlMin * 1e-9) / 60;
      const muPaS = v.viscosityMPaS * 1e-3;
      const dM2S = v.diffusivityUm2S * 1e-12;
      const rhSi = (12 * muPaS * lM) / (wM * hM * hM * hM);
      const deltaPActive = (rhSi * qM3S) / 1000;
      const tauWActive = (6 * muPaS * qM3S) / (wM * hM * hM);
      const uMS = qM3S / (wM * hM);
      const dhM = (2 * wM * hM) / (wM + hM);
      const re = (1000 * uMS * dhM) / muPaS;
      const pe = (uMS * wM) / dM2S;
      const lMixMm = pe * v.widthUm * 1e-3;
      if (
        !Number.isFinite(deltaPActive) ||
        deltaPActive <= 0 ||
        !Number.isFinite(8.4 * deltaPActive) ||
        !Number.isFinite(tauWActive) ||
        !Number.isFinite(re) ||
        !Number.isFinite(pe) ||
        !Number.isFinite(lMixMm)
      )
        return null;
      const xMin = 0.5 * v.heightUm;
      const xMax = 2.0 * v.heightUm;
      const n = 50;
      const dpPts: CurvePoint[] = [];
      const linPts: CurvePoint[] = [];
      const tauVals: number[] = [];
      for (let i = 0; i <= n; i += 1) {
        const hUm = xMin + (i / n) * (xMax - xMin);
        const ratio = v.heightUm / hUm;
        dpPts.push({ x: hUm, y: deltaPActive * ratio ** 3 });
        linPts.push({ x: hUm, y: deltaPActive * ratio });
        tauVals.push(tauWActive * ratio ** 2);
      }
      const idxs = sampleIndices(dpPts.length);
      return {
        title:
          "Microchannel pressure drop ΔP vs. channel height h (h⁻³ scaling)",
        caption: `Halving channel height raises slit Hagen–Poiseuille pressure drop by 8× (ΔP ∝ h⁻³) and wall shear by 4×. Active channel operates at Re = ${fmtSci(re)}, Pe = ${fmtSci(pe)}, and cross-width diffusive mixing length Lmix = ${fmtSci(lMixMm)} mm.`,
        xLabel: "Channel height h (μm)",
        yLabel: "Pressure drop ΔP (kPa)",
        xMin,
        xMax,
        yMin: 0,
        yMax: 8.4 * deltaPActive,
        series: [
          curveSeries("Slit Hagen–Poiseuille ΔP(h) ∝ h⁻³ (kPa)", dpPts),
          curveSeries(
            "Inverse-height reference ΔP₀·(h₀/h) (kPa)",
            linPts,
            "secondary",
            "dashed",
          ),
        ],
        markers: [
          curveMarker(
            `Active h = ${fmtSci(v.heightUm)} μm (ΔP = ${fmtSci(deltaPActive)} kPa, τw = ${fmtSci(tauWActive)} Pa)`,
            v.heightUm,
            deltaPActive,
          ),
          curveMarker(
            `Half height h/2 = ${fmtSci(xMin)} μm (8× ΔP = ${fmtSci(8 * deltaPActive)} kPa)`,
            xMin,
            8 * deltaPActive,
            "secondary",
          ),
        ],
        tableHeaders: [
          "Height h (μm)",
          "Slit ΔP ∝ h⁻³ (kPa)",
          "Wall shear τw (Pa)",
        ],
        tableRows: idxs.map((idx) => [
          fmtSci(dpPts[idx].x),
          fmtSci(dpPts[idx].y),
          fmtSci(tauVals[idx]),
        ]),
      };
    }

    case "imaging-ct-mri-ultrasound-snr": {
      const hu = 1000 * ((v.muTissueCm - v.muWaterCm) / v.muWaterCm);
      const muL = v.muTissueCm * v.pathCm;
      const ratioTrT1 = v.trMs / v.t1Ms;
      if (
        !Number.isFinite(hu) ||
        !Number.isFinite(muL) ||
        !Number.isFinite(ratioTrT1) ||
        ratioTrT1 <= 0
      )
        return null;
      const oneMinusE1 = -Math.expm1(-ratioTrT1);
      if (!Number.isFinite(oneMinusE1) || oneMinusE1 <= 0) return null;
      const ernstRad = 2 * Math.asin(Math.sqrt(Math.min(1, oneMinusE1 / 2)));
      const ernstDeg = (ernstRad * 180) / Math.PI;
      const evalSpgr = (deg: number, r: number) => {
        const om = -Math.expm1(-r);
        const er = Math.exp(-r);
        const rad = (deg * Math.PI) / 180;
        const sinA = deg === 0 || deg === 180 ? 0 : Math.sin(rad);
        const sinHalf = Math.sin(rad / 2);
        return (om * sinA) / (om + 2 * er * sinHalf * sinHalf);
      };
      const activeSignal = evalSpgr(v.flipDeg, ratioTrT1);
      const ernstSignal = evalSpgr(ernstDeg, ratioTrT1);
      const ratio2x = ratioTrT1 * 2;
      const oneMinusE12x = -Math.expm1(-ratio2x);
      const ernst2xDeg =
        (2 * Math.asin(Math.sqrt(Math.min(1, oneMinusE12x / 2))) * 180) /
        Math.PI;
      const ernst2xSignal = evalSpgr(ernst2xDeg, ratio2x);
      const xrayTransPct = 100 * Math.exp(-muL);
      const zMax = Math.max(v.z1Mrayl, v.z2Mrayl);
      const u1 = v.z1Mrayl / zMax;
      const u2 = v.z2Mrayl / zMax;
      const ampRefl = (u2 - u1) / (u2 + u1);
      const reflPct = 100 * ampRefl * ampRefl;
      const transPct = (400 * u1 * u2) / ((u1 + u2) * (u1 + u2));
      const xMax = Math.min(180, Math.max(90, v.flipDeg));
      const nPts = 56;
      const angleSet = new Set<number>([0, xMax, ernstDeg, v.flipDeg]);
      if (ernst2xDeg >= 0 && ernst2xDeg <= xMax) angleSet.add(ernst2xDeg);
      for (let i = 1; i < nPts; i += 1) {
        angleSet.add((i / nPts) * xMax);
      }
      const angles = Array.from(angleSet).sort((a, b) => a - b);
      const spgrPts: CurvePoint[] = [];
      const ref2xPts: CurvePoint[] = [];
      for (const deg of angles) {
        const y = evalSpgr(deg, ratioTrT1);
        const y2 = evalSpgr(deg, ratio2x);
        if (!Number.isFinite(y) || !Number.isFinite(y2)) return null;
        spgrPts.push({ x: deg, y });
        ref2xPts.push({ x: deg, y: y2 });
      }
      const yMax =
        Math.max(ernstSignal, ernst2xSignal, activeSignal, 0.05) * 1.12;
      if (
        !Number.isFinite(activeSignal) ||
        !Number.isFinite(ernstSignal) ||
        !Number.isFinite(yMax) ||
        yMax <= 0
      )
        return null;
      const idxs = sampleIndices(spgrPts.length);
      return {
        title: "MRI SPGR relative signal S(α)/M₀ vs. flip angle α",
        caption: `At TR/T₁ = ${fmtSci(ratioTrT1)}, SPGR signal peaks at Ernst angle α_E = ${fmtSci(ernstDeg)}° (S/M₀ = ${fmtSci(ernstSignal)}); active α = ${fmtSci(v.flipDeg)}° yields S/M₀ = ${fmtSci(activeSignal)}. Paired checks: CT = ${fmtSci(hu)} HU (I/I₀ = ${fmtSci(xrayTransPct)}%) and ultrasound R = ${fmtSci(reflPct)}% / T = ${fmtSci(transPct)}%. Synthetic teaching model only.`,
        xLabel: "RF excitation flip angle α (°)",
        yLabel: "Relative SPGR signal S/M₀",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax,
        series: [
          curveSeries(
            `Active SPGR S(α)/M₀ (TR/T₁ = ${fmtSci(ratioTrT1)})`,
            spgrPts,
          ),
          curveSeries(
            `Reference 2×TR/T₁ curve (TR/T₁ = ${fmtSci(ratio2x)})`,
            ref2xPts,
            "secondary",
            "dashed",
          ),
        ],
        markers: [
          curveMarker(
            `Ernst angle α_E = ${fmtSci(ernstDeg)}° (S/M₀ = ${fmtSci(ernstSignal)})`,
            ernstDeg,
            ernstSignal,
          ),
          curveMarker(
            `Active α = ${fmtSci(v.flipDeg)}° (S/M₀ = ${fmtSci(activeSignal)})`,
            v.flipDeg,
            activeSignal,
            "secondary",
          ),
        ],
        tableHeaders: [
          "Flip angle α (°)",
          "Active SPGR S/M₀",
          "2×TR/T₁ SPGR S/M₀",
        ],
        tableRows: idxs.map((idx) => [
          fmtSci(spgrPts[idx].x),
          fmtSci(spgrPts[idx].y),
          fmtSci(ref2xPts[idx].y),
        ]),
      };
    }

    case "cryo-vitrification-warming-osmotic": {
      if (v.vB >= 1) return null;
      const rhoCp = 2.5;
      const vRel = v.vB + (1 - v.vB) * (v.m0Osm / v.mExtOsm);
      const coolMargin = v.coolRateCMin / v.ccrCMin;
      const warmRate = (60 * v.sarWcm3) / rhoCp;
      const warmMargin = warmRate / v.cwrCMin;
      const qCwr = (rhoCp * v.cwrCMin) / 60;
      const activeDt =
        (v.sarWcm3 * v.radiusMm * v.radiusMm) / (6 * v.kGlassWmK);
      const rLimit40 = Math.sqrt((240 * v.kGlassWmK) / v.sarWcm3);
      if (
        !Number.isFinite(vRel) ||
        !Number.isFinite(coolMargin) ||
        !Number.isFinite(warmMargin) ||
        !Number.isFinite(activeDt) ||
        !Number.isFinite(rLimit40) ||
        rLimit40 <= 0
      )
        return null;

      const xMax = Math.max(
        v.radiusMm * 1.8,
        Math.min(rLimit40 * 1.4, v.radiusMm * 4),
        2,
      );
      if (!Number.isFinite(xMax) || xMax <= 0) return null;
      const nPts = 50;
      const rSet = new Set<number>([0, xMax, v.radiusMm]);
      if (rLimit40 <= xMax) rSet.add(rLimit40);
      for (let i = 1; i < nPts; i += 1) rSet.add((i / nPts) * xMax);
      const rGrid = Array.from(rSet).sort((a, b) => a - b);
      const activePts: CurvePoint[] = [];
      const cwrPts: CurvePoint[] = [];
      for (const r of rGrid) {
        const dtA = (v.sarWcm3 * r * r) / (6 * v.kGlassWmK);
        const dtC = (qCwr * r * r) / (6 * v.kGlassWmK);
        if (!Number.isFinite(dtA) || !Number.isFinite(dtC)) return null;
        activePts.push({ x: r, y: dtA });
        cwrPts.push({ x: r, y: dtC });
      }
      const limitPts: CurvePoint[] = [
        { x: 0, y: 40 },
        { x: xMax, y: 40 },
      ];
      const yMax =
        Math.max(
          45,
          activePts[activePts.length - 1].y,
          cwrPts[cwrPts.length - 1].y,
          activeDt,
        ) * 1.08;
      if (!Number.isFinite(yMax) || yMax <= 0) return null;
      const markers: CurveMarker[] = [
        curveMarker(
          `Active R = ${fmtSci(v.radiusMm)} mm (ΔT = ${fmtSci(activeDt)} K)`,
          v.radiusMm,
          activeDt,
        ),
      ];
      if (rLimit40 <= xMax) {
        markers.push(
          curveMarker(
            `40 K screening radius R_40 = ${fmtSci(rLimit40)} mm`,
            rLimit40,
            40,
            "secondary",
          ),
        );
      }
      const idxs = sampleIndices(activePts.length);
      return {
        title: "Spherical conduction thermal gradient ΔT vs. sample radius R",
        caption: `Quadratic ΔT ∝ R² drives core-to-surface stress at large radius. Active R = ${fmtSci(v.radiusMm)} mm yields ΔT_rad = ${fmtSci(activeDt)} K (B_w = ${fmtSci(warmRate)} °C/min, warming margin ${fmtSci(warmMargin)}×, cooling margin ${fmtSci(coolMargin)}×) with Boyle–van ’t Hoff V/V₀ = ${fmtSci(vRel)}. Synthetic teaching model only.`,
        xLabel: "Sample sphere radius R (mm)",
        yLabel: "Conduction gradient ΔT (K)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax,
        series: [
          curveSeries(
            `Active gradient ΔT_rad(R) (q_v = ${fmtSci(v.sarWcm3)} W/cm³)`,
            activePts,
          ),
          curveSeries(
            `Boundary-warming CWR floor (CWR = ${fmtSci(v.cwrCMin)} °C/min)`,
            cwrPts,
            "secondary",
            "dashed",
          ),
          curveSeries(
            "Synthetic glassy-fracture screening bound (40 K)",
            limitPts,
            "tertiary",
            "dotted",
          ),
        ],
        markers,
        tableHeaders: ["Radius R (mm)", "Active ΔT (K)", "CWR floor ΔT (K)"],
        tableRows: idxs.map((idx) => [
          fmtSci(activePts[idx].x),
          fmtSci(activePts[idx].y),
          fmtSci(cwrPts[idx].y),
        ]),
      };
    }

    case "pkpd-two-compartment-emax": {
      const k10 = v.clLh / v.v1L;
      const k12 = v.qLh / v.v1L;
      const k21 = v.qLh / v.v2L;
      const sumK = k10 + k12 + k21;
      const prodK = k10 * k21;
      const disc = (k10 - k21) * (k10 - k21) + k12 * (k12 + 2 * k10 + 2 * k21);
      if (
        !Number.isFinite(sumK) ||
        !Number.isFinite(prodK) ||
        !Number.isFinite(disc) ||
        disc <= 0
      )
        return null;
      const alpha = 0.5 * (sumK + Math.sqrt(disc));
      const beta = prodK / alpha;
      const diff = alpha - beta;
      if (
        !Number.isFinite(alpha) ||
        !Number.isFinite(beta) ||
        beta <= 0 ||
        !Number.isFinite(diff) ||
        diff <= 0
      )
        return null;
      const c0 = v.doseMg / v.v1L;
      const ampA = (c0 * (alpha - k21)) / diff;
      const ampB = (c0 * (k21 - beta)) / diff;
      const tHalfBeta = Math.LN2 / beta;
      const vSs = v.v1L + v.v2L;
      const aucInf = v.doseMg / v.clLh;
      if (
        !Number.isFinite(c0) ||
        c0 <= 0 ||
        !Number.isFinite(ampA) ||
        !Number.isFinite(ampB) ||
        !Number.isFinite(tHalfBeta) ||
        !Number.isFinite(aucInf)
      )
        return null;

      const evalC = (t: number) =>
        ampA * Math.exp(-alpha * t) + ampB * Math.exp(-beta * t);
      const evalE = (c: number) => {
        if (c <= 0) return 0;
        if (c >= v.ec50MgL) return v.eMaxPct / (1 + (v.ec50MgL / c) ** v.hillN);
        const rn = (c / v.ec50MgL) ** v.hillN;
        return (v.eMaxPct * rn) / (1 + rn);
      };

      const tMax = Math.max(3 * tHalfBeta, v.timeH * 1.2, 1e-6);
      if (!Number.isFinite(tMax) || tMax <= 0) return null;
      const nPts = 56;
      const tSet = new Set<number>([0, tMax, v.timeH]);
      if (tHalfBeta <= tMax) tSet.add(tHalfBeta);
      for (let i = 1; i < nPts; i += 1) {
        tSet.add((i / nPts) * tMax);
      }
      const tGrid = Array.from(tSet).sort((a, b) => a - b);

      const cPctPts: CurvePoint[] = [];
      const ePctPts: CurvePoint[] = [];
      const cMgVals: number[] = [];
      const eVals: number[] = [];
      for (const t of tGrid) {
        const c = evalC(t);
        const e = evalE(c);
        if (!Number.isFinite(c) || !Number.isFinite(e)) return null;
        cPctPts.push({ x: t, y: (100 * c) / c0 });
        ePctPts.push({ x: t, y: (100 * e) / v.eMaxPct });
        cMgVals.push(c);
        eVals.push(e);
      }
      const halfLine: CurvePoint[] = [
        { x: 0, y: 50 },
        { x: tMax, y: 50 },
      ];
      const cActive = evalC(v.timeH);
      const eActive = evalE(cActive);
      const cActivePct = (100 * cActive) / c0;
      const eActivePct = (100 * eActive) / v.eMaxPct;
      const idxs = sampleIndices(cPctPts.length);
      return {
        title: "Two-compartment central concentration C₁(t) & Hill effect E(t)",
        caption: `Bi-exponential decay (α = ${fmtSci(alpha)} h⁻¹, β = ${fmtSci(beta)} h⁻¹, t₁/₂,β = ${fmtSci(tHalfBeta)} h, V_ss = ${fmtSci(vSs)} L, AUC₀→∞ = ${fmtSci(aucInf)} mg·h/L) yields C₁(${fmtSci(v.timeH)} h) = ${fmtSci(cActive)} mg/L and E(t) = ${fmtSci(eActive)}%. Synthetic probe teaching model only — not clinical dosing.`,
        xLabel: "Elapsed time t (h)",
        yLabel: "Normalized % of peak",
        xMin: 0,
        xMax: tMax,
        yMin: 0,
        yMax: 108,
        series: [
          curveSeries(
            `Central concentration 100·C₁(t)/C₁(0) (C₁(0) = ${fmtSci(c0)} mg/L)`,
            cPctPts,
          ),
          curveSeries(
            `Hill effect 100·E(t)/E_max (EC₅₀ = ${fmtSci(v.ec50MgL)} mg/L)`,
            ePctPts,
            "secondary",
            "dashed",
          ),
          curveSeries(
            "50% peak / EC₅₀ midpoint reference",
            halfLine,
            "tertiary",
            "dotted",
          ),
        ],
        markers: [
          curveMarker(
            `Active t = ${fmtSci(v.timeH)} h: C₁ = ${fmtSci(cActive)} mg/L (${fmtSci(cActivePct)}%)`,
            v.timeH,
            cActivePct,
          ),
          curveMarker(
            `Active Hill effect E = ${fmtSci(eActive)}% (${fmtSci(eActivePct)}% of E_max)`,
            v.timeH,
            eActivePct,
            "secondary",
          ),
        ],
        tableHeaders: [
          "Time t (h)",
          "C₁(t) (mg/L)",
          "C₁/C₁(0) (%)",
          "Effect E(t) (%)",
        ],
        tableRows: idxs.map((idx) => [
          fmtSci(cPctPts[idx].x),
          fmtSci(cMgVals[idx]),
          fmtSci(cPctPts[idx].y),
          fmtSci(eVals[idx]),
        ]),
      };
    }

    case "hydrogel-flory-rehner-bioink-shear": {
      const qv = 1 / v.v2s;
      const chainRatio = (2 * v.cN * v.mcGmol) / v.mrGmol;
      if (!Number.isFinite(chainRatio) || chainRatio <= 0) return null;
      const meshSizeNm =
        v.v2s ** (-1 / 3) * v.bondLengthNm * Math.sqrt(chainRatio);
      const rM = v.nozzleRadiusUm * 1e-6;
      const qM3S = v.flowRateUlS * 1e-9;
      const meanVelMmS = (qM3S / (Math.PI * rM * rM)) * 1e3;
      const gammaAppS = (4 * qM3S) / (Math.PI * rM * rM * rM);
      const gammaTrueS =
        ((3 * v.flowIndexN + 1) / (4 * v.flowIndexN)) * gammaAppS;
      const wallShearPa = v.consistencyK * gammaTrueS ** v.flowIndexN;
      const cdActive =
        v.doseMjCm2 > v.ecMjCm2
          ? v.dpUm * Math.log(v.doseMjCm2 / v.ecMjCm2)
          : 0;
      const xMax = Math.max(5 * v.ecMjCm2, 1.35 * v.doseMjCm2);
      if (
        !Number.isFinite(meshSizeNm) ||
        !Number.isFinite(meanVelMmS) ||
        !Number.isFinite(gammaAppS) ||
        !Number.isFinite(wallShearPa) ||
        !Number.isFinite(cdActive) ||
        !Number.isFinite(xMax) ||
        xMax <= 0
      )
        return null;

      const nPts = 52;
      const eSet = new Set<number>([0, v.ecMjCm2, v.doseMjCm2, xMax]);
      for (let i = 1; i < nPts; i += 1) {
        eSet.add((i / nPts) * xMax);
      }
      const eGrid = Array.from(eSet).sort((a, b) => a - b);
      const cdPts: CurvePoint[] = [];
      const halfDpPts: CurvePoint[] = [];
      for (const dose of eGrid) {
        const cd = dose > v.ecMjCm2 ? v.dpUm * Math.log(dose / v.ecMjCm2) : 0;
        if (!Number.isFinite(cd)) return null;
        cdPts.push({ x: dose, y: cd });
        halfDpPts.push({ x: dose, y: 0.5 * cd });
      }
      const dpLine: CurvePoint[] = [
        { x: 0, y: v.dpUm },
        { x: xMax, y: v.dpUm },
      ];
      const yMax = Math.max(cdPts[cdPts.length - 1].y, v.dpUm, cdActive) * 1.1;
      if (!Number.isFinite(yMax) || yMax <= 0) return null;

      const cureState =
        v.doseMjCm2 > v.ecMjCm2
          ? `cured layer C_d = ${fmtSci(cdActive)} μm`
          : `below gelation threshold E_c = ${fmtSci(v.ecMjCm2)} mJ/cm² (C_d = 0 μm)`;
      const idxs = sampleIndices(cdPts.length);
      return {
        title: "Beer–Lambert DLP photopolymerization cure depth C_d vs. dose E",
        caption: `Applied dose E = ${fmtSci(v.doseMjCm2)} mJ/cm² gives ${cureState}; halving D_p with photoabsorber halves cure depth for tighter z-control. Paired network & extrusion checks: Q_v = ${fmtSci(qv)}, ξ = ${fmtSci(meshSizeNm)} nm, τ_w = ${fmtSci(wallShearPa)} Pa (γ̇_w,app = ${fmtSci(gammaAppS)} s⁻¹, v_mean = ${fmtSci(meanVelMmS)} mm/s). Synthetic teaching model only.`,
        xLabel: "Applied DLP exposure dose E (mJ/cm²)",
        yLabel: "Photopolymer cure depth C_d (μm)",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax,
        series: [
          curveSeries(
            `Active Jacobs curve C_d(E) (D_p = ${fmtSci(v.dpUm)} μm)`,
            cdPts,
          ),
          curveSeries(
            `Higher-absorber reference (0.5·D_p = ${fmtSci(0.5 * v.dpUm)} μm)`,
            halfDpPts,
            "secondary",
            "dashed",
          ),
          curveSeries(
            `1× penetration depth D_p = ${fmtSci(v.dpUm)} μm (at E = e·E_c)`,
            dpLine,
            "tertiary",
            "dotted",
          ),
        ],
        markers: [
          curveMarker(
            `Active E = ${fmtSci(v.doseMjCm2)} mJ/cm² (C_d = ${fmtSci(cdActive)} μm)`,
            v.doseMjCm2,
            cdActive,
          ),
          curveMarker(
            `Critical exposure E_c = ${fmtSci(v.ecMjCm2)} mJ/cm²`,
            v.ecMjCm2,
            0,
            "secondary",
          ),
        ],
        tableHeaders: [
          "Dose E (mJ/cm²)",
          "Cure depth C_d (μm)",
          "0.5·D_p ref (μm)",
          "Dose ratio E/E_c",
        ],
        tableRows: idxs.map((idx) => [
          fmtSci(cdPts[idx].x),
          fmtSci(cdPts[idx].y),
          fmtSci(halfDpPts[idx].y),
          fmtSci(cdPts[idx].x / v.ecMjCm2),
        ]),
      };
    }

    case "bioreactor-kla-otr": {
      const driving = v.saturationConc - v.dissolvedConc;
      if (driving <= 0 || v.correlationC <= 0) return null;
      const our = v.specificOur * v.cellDensity;
      const otrAt = (power: number) => {
        const klaS =
          v.correlationC *
          power ** v.exponentPower *
          v.superficialVelocity ** v.exponentVelocity;
        return klaS * 3600 * driving;
      };
      const xMax = Math.max(v.powerPerVolume * 3, 100);
      const n = 48;
      const otrPts: CurvePoint[] = [];
      const ourPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const x = (i / n) * xMax;
        const y = otrAt(x);
        if (!Number.isFinite(y)) return null;
        otrPts.push({ x, y });
        ourPts.push({ x, y: our });
      }
      const base =
        our /
        3600 /
        driving /
        v.correlationC /
        v.superficialVelocity ** v.exponentVelocity;
      const pCrit = base ** (1 / v.exponentPower);
      if (!Number.isFinite(pCrit) || pCrit <= 0) return null;
      const yMax = Math.max(otrPts[n].y, our) * 1.08;
      if (!Number.isFinite(yMax) || yMax <= 0) return null;
      const markers: CurveMarker[] = [
        curveMarker(
          `Design P/V = ${fmtSci(v.powerPerVolume)} W/m³`,
          v.powerPerVolume,
          otrAt(v.powerPerVolume),
          "accent",
        ),
      ];
      if (pCrit <= xMax) {
        markers.push(
          curveMarker(
            `Balance point P/V = ${fmtSci(pCrit)} W/m³`,
            pCrit,
            otrAt(pCrit),
            "secondary",
          ),
        );
      }
      const idxs = sampleIndices(otrPts.length);
      return {
        title:
          "Bioreactor oxygen transfer OTR and uptake OUR vs. power per volume",
        caption: `At P/V = ${fmtSci(v.powerPerVolume)} W/m³, kLa = ${fmtSci(v.correlationC * v.powerPerVolume ** v.exponentPower * v.superficialVelocity ** v.exponentVelocity)} s⁻¹ delivers OTR = ${fmtSci(otrAt(v.powerPerVolume))} mmol/(L·h) against OUR = ${fmtSci(our)} mmol/(L·h). The curves cross at P/V ≈ ${fmtSci(pCrit)} W/m³. Synthetic teaching model only.`,
        xLabel: "Agitated power per volume P/V (W/m³)",
        yLabel: "Oxygen rate (mmol/(L·h))",
        xMin: 0,
        xMax,
        yMin: 0,
        yMax,
        series: [
          curveSeries("Oxygen transfer rate OTR", otrPts, "primary", "solid"),
          curveSeries("Oxygen uptake rate OUR", ourPts, "secondary", "dashed"),
        ],
        markers,
        tableHeaders: ["P/V (W/m³)", "OTR (mmol/(L·h))", "OUR (mmol/(L·h))"],
        tableRows: idxs.map((idx) => [
          fmt(otrPts[idx].x),
          fmt(otrPts[idx].y),
          fmt(ourPts[idx].y),
        ]),
      };
    }

    default:
      return null;
  }
}
