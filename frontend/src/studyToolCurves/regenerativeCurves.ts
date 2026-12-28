import type { StudyTool } from "../studyTools/shared";
import { fmt, fmtSci, sampleIndices } from "./shared";
import type { CurveMarker, CurvePoint, StudyToolCurve } from "./shared";

export function buildRegenerativeCurve(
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
          {
            label: "WLC Marko–Siggia F(z/Lc)",
            tone: "primary",
            style: "solid",
            points: wlc,
          },
          {
            label: "Low-force linear limit (3kBT/2Lp)·(z/Lc)",
            tone: "secondary",
            style: "dashed",
            points: linear,
          },
        ],
        markers: [
          {
            label: `Active z/Lc = ${fmt(xActive)}`,
            x: xActive,
            y: fActive,
            tone: "accent",
          },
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
          {
            label: "Two-ion GHK Vm",
            tone: "primary",
            style: "solid",
            points: ghkPts,
          },
          {
            label: "Ideal K⁺ Nernst EK",
            tone: "secondary",
            style: "dashed",
            points: nernstPts,
          },
        ],
        markers: [
          {
            label: `Active [K⁺]o = ${fmt(v.kOut)} mM (Vm = ${fmt(vmActive)} mV)`,
            x: v.kOut,
            y: vmActive,
            tone: "accent",
          },
        ],
        tableHeaders: ["[K⁺]o (mM)", "GHK Vm (mV)", "Nernst EK (mV)"],
        tableRows: idxs.map((idx) => [
          fmt(ghkPts[idx].x),
          fmt(ghkPts[idx].y),
          fmt(nernstPts[idx].y),
        ]),
      };
    }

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
          {
            label: "Net DLVO Unet",
            tone: "primary",
            style: "solid",
            points: netPts,
          },
          {
            label: "Electrostatic Uel",
            tone: "tertiary",
            style: "dashed",
            points: elPts,
          },
          {
            label: "van der Waals UvdW",
            tone: "secondary",
            style: "dotted",
            points: vdwPts,
          },
        ],
        markers: [
          {
            label: `Active h = ${fmt(v.separation)} nm`,
            x: v.separation,
            y: clamp(active.uNet),
            tone: "accent",
          },
          {
            label: `Debye κ⁻¹ = ${fmt(debyeNm)} nm`,
            x: debyeNm,
            tone: "tertiary",
          },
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
        {
          label: `Active day ${fmt(v.timeDays)}`,
          x: v.timeDays,
          y: eScafActive + v.tissueModulus,
          tone: "accent",
        },
      ];
      if (tHalf > 0 && tHalf <= tMax) {
        markers.push({
          label: `Scaffold t½ = ${fmt(tHalf)} d`,
          x: tHalf,
          y: e0 / 2,
          tone: "secondary",
        });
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
          {
            label: "Composite Etotal(t)",
            tone: "primary",
            style: "solid",
            points: totalPts,
          },
          {
            label: "Scaffold only Escaf(t)",
            tone: "secondary",
            style: "dashed",
            points: scafPts,
          },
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
        { label: `Kd (${fmt(v.kd)} nM)`, x: logKd, y: 50, tone: "secondary" },
      ];
      if (v.ligand > 0) {
        const lxActive = Math.max(
          logMin,
          Math.min(logMax, Math.log10(v.ligand)),
        );
        markers.unshift({
          label: `Active [L] = ${fmt(v.ligand)} nM`,
          x: lxActive,
          y: thetaOf(v.ligand) * 100,
          tone: "accent",
        });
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
        series: [
          {
            label: `Hill curve (nH = ${fmt(v.hillN)})`,
            tone: "primary",
            style: "solid",
            points: pts,
          },
        ],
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
          {
            label: "Exponential cell count N(t)",
            tone: "primary",
            style: "solid",
            points: countPts,
          },
          {
            label: `Target seed Nseed = ${fmt(v.targetSeed)} ×10⁵`,
            tone: "secondary",
            style: "dashed",
            points: targetPts,
          },
        ],
        markers: [
          {
            label: `Harvest Δt = ${fmt(v.elapsedHours)} h (ΔPDL = ${fmt(deltaPdl)})`,
            x: v.elapsedHours,
            y: v.finalCells,
            tone: "accent",
          },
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
          {
            label: "Expected heterozygotes 2pq",
            tone: "primary",
            style: "solid",
            points: hetPts,
          },
          {
            label: "Expected homozygotes p²",
            tone: "secondary",
            style: "dashed",
            points: homAAPts,
          },
          {
            label: "Expected homozygotes q²",
            tone: "tertiary",
            style: "dotted",
            points: homaaPts,
          },
        ],
        markers: [
          {
            label: `Observed Hobs = ${fmt(obsAa)} at p̂ = ${fmt(pHat)}`,
            x: pHat,
            y: obsAa,
            tone: "accent",
          },
          {
            label: `Expected HWE 2p̂q̂ = ${fmt(expAa)} at p̂ = ${fmt(pHat)}`,
            x: pHat,
            y: expAa,
            tone: "primary",
          },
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
          {
            label: `Active slope log₁₀ N(c) (E = ${fmt(effPct)}%)`,
            tone: "primary",
            style: "solid",
            points: activePts,
          },
          {
            label: "Ideal 100% doubling log₁₀(N₀·2^c)",
            tone: "secondary",
            style: "dashed",
            points: idealPts,
          },
        ],
        markers: [
          {
            label: `Active Ct = ${fmt(v.ct)} (log₁₀ N = ${fmt(log10Active)})`,
            x: v.ct,
            y: log10Active,
            tone: "accent",
          },
        ],
        tableHeaders: ["Cycle c", "Active log₁₀ N(c)", "Ideal 100% log₁₀ N(c)"],
        tableRows: idxs.map((idx) => [
          fmt(activePts[idx].x),
          fmt(activePts[idx].y),
          fmt(idealPts[idx].y),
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
          {
            label: "Transduced P(≥1) = 1 − e^(−λ)",
            tone: "primary",
            style: "solid",
            points: transPts,
          },
          {
            label: "Multi-copy P(≥2) = 1 − (1 + λ)e^(−λ)",
            tone: "secondary",
            style: "dashed",
            points: multiPts,
          },
          {
            label: "Single-copy P(1) = λe^(−λ)",
            tone: "tertiary",
            style: "dotted",
            points: singlePts,
          },
        ],
        markers: [
          {
            label: `Active MOI = ${fmt(v.moi)} (transduced ${fmt(pTransAct)}%)`,
            x: v.moi,
            y: pTransAct,
            tone: "accent",
          },
          {
            label: `Active multi-copy P(≥2) = ${fmt(pMultiAct)}%`,
            x: v.moi,
            y: pMultiAct,
            tone: "secondary",
          },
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
        markers.push({
          label: `Active t = ${fmt(v.timeH)} h (C₁ = ${fmt(cActive)} mg/L)`,
          x: v.timeH,
          y: cActive,
          tone: "accent",
        });
      }
      if (tHalfBeta <= tMax) {
        markers.push({
          label: `Terminal t₁/₂,β = ${fmt(tHalfBeta)} h`,
          x: tHalfBeta,
          y: evalC(tHalfBeta),
          tone: "secondary",
        });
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
          {
            label: "Total synthetic C₁(τ) = Ae^(−ατ) + Be^(−βτ)",
            tone: "primary",
            style: "solid",
            points: totalPts,
          },
          {
            label: "Terminal phase Be^(−βτ)",
            tone: "secondary",
            style: "dashed",
            points: termPts,
          },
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
          {
            label: "Slit Hagen–Poiseuille ΔP(h) ∝ h⁻³ (kPa)",
            tone: "primary",
            style: "solid",
            points: dpPts,
          },
          {
            label: "Inverse-height reference ΔP₀·(h₀/h) (kPa)",
            tone: "secondary",
            style: "dashed",
            points: linPts,
          },
        ],
        markers: [
          {
            label: `Active h = ${fmtSci(v.heightUm)} μm (ΔP = ${fmtSci(deltaPActive)} kPa, τw = ${fmtSci(tauWActive)} Pa)`,
            x: v.heightUm,
            y: deltaPActive,
            tone: "accent",
          },
          {
            label: `Half height h/2 = ${fmtSci(xMin)} μm (8× ΔP = ${fmtSci(8 * deltaPActive)} kPa)`,
            x: xMin,
            y: 8 * deltaPActive,
            tone: "secondary",
          },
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
          {
            label: `Hill switch occupancy θ(x/K) (n = ${fmtSci(v.hillN)})`,
            tone: "primary",
            style: "solid",
            points: hillPts,
          },
          {
            label: "Non-cooperative reference (n = 1)",
            tone: "secondary",
            style: "dashed",
            points: refPts,
          },
        ],
        markers: [
          {
            label: `Active x/K = ${fmtSci(ratioActive)} (θ = ${fmtSci(thetaActivePct)}%, V = ${fmtSci(exprActive)} a.u.)`,
            x: ratioActive,
            y: thetaActivePct,
            tone: "accent",
          },
          {
            label: "Half-maximal switch x/K = 1 (θ = 50%)",
            x: 1,
            y: 50,
            tone: "secondary",
          },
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
          {
            label: "Unburdened transfer output Y_unburdened(R/K)",
            tone: "primary",
            style: "solid",
            points: unbPts,
          },
          {
            label: `Burden-adjusted output Y_eff(R/K) (b_load = ${fmtSci(v.bLoad)})`,
            tone: "secondary",
            style: "dashed",
            points: effPts,
          },
          {
            label: `Basal leak floor V_max·f_leak (${fmtSci(leakFloor)} a.u./min)`,
            tone: "tertiary",
            style: "dotted",
            points: leakPts,
          },
        ],
        markers: [
          {
            label: `Active R/K = ${fmtSci(ratioActive)} (Y_eff = ${fmtSci(yEffActive)}, Y_unb = ${fmtSci(yUnbActive)} a.u./min)`,
            x: ratioActive,
            y: yEffActive,
            tone: "accent",
          },
          {
            label: `Half-repression midpoint R/K = 1 (Y_unb = ${fmtSci(yUnbHalf)} a.u./min)`,
            x: 1,
            y: yUnbHalf,
            tone: "secondary",
          },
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
          {
            label: `Active two-state f_fold(T) (T_m = ${fmtSci(v.tMeltC)} °C)`,
            tone: "primary",
            style: "solid",
            points: foldPts,
          },
          {
            label: `Stabilized +5 °C mutant (T_m = ${fmtSci(v.tMeltC + 5)} °C)`,
            tone: "secondary",
            style: "dashed",
            points: stabPts,
          },
          {
            label: "50% melting midpoint (f_fold = 50%)",
            tone: "tertiary",
            style: "dotted",
            points: midPts,
          },
        ],
        markers: [
          {
            label: `Active T = ${fmtSci(v.tempC)} °C (f_fold = ${fmtSci(fFoldActive)}%)`,
            x: v.tempC,
            y: fFoldActive,
            tone: "accent",
          },
          {
            label: `Melting midpoint T_m = ${fmtSci(v.tMeltC)} °C (50%)`,
            x: v.tMeltC,
            y: 50,
            tone: "secondary",
          },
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
          {
            label: `Active SPGR S(α)/M₀ (TR/T₁ = ${fmtSci(ratioTrT1)})`,
            tone: "primary",
            style: "solid",
            points: spgrPts,
          },
          {
            label: `Reference 2×TR/T₁ curve (TR/T₁ = ${fmtSci(ratio2x)})`,
            tone: "secondary",
            style: "dashed",
            points: ref2xPts,
          },
        ],
        markers: [
          {
            label: `Ernst angle α_E = ${fmtSci(ernstDeg)}° (S/M₀ = ${fmtSci(ernstSignal)})`,
            x: ernstDeg,
            y: ernstSignal,
            tone: "accent",
          },
          {
            label: `Active α = ${fmtSci(v.flipDeg)}° (S/M₀ = ${fmtSci(activeSignal)})`,
            x: v.flipDeg,
            y: activeSignal,
            tone: "secondary",
          },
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
          {
            label: "Bulk mixture β_bulk(f₁) = f₁ β₁ + (1 − f₁) β₂",
            tone: "primary",
            style: "solid",
            points: bulkPts,
          },
          {
            label: `Pure cell-type-1 reference β₁ = ${fmtSci(v.betaType1)}`,
            tone: "secondary",
            style: "dashed",
            points: pureType1Pts,
          },
          {
            label: `Post-drift reference β(n) = ${fmtSci(betaDrift)}`,
            tone: "tertiary",
            style: "dotted",
            points: driftRefPts,
          },
        ],
        markers: [
          {
            label: `Active f₁ = ${fmtSci(v.fracCellType1)} (β_bulk = ${fmtSci(betaBulk)})`,
            x: v.fracCellType1,
            y: betaBulk,
            tone: "accent",
          },
          {
            label: `Pure cell type 1 f₁ = 1 (β₁ = ${fmtSci(v.betaType1)})`,
            x: 1,
            y: v.betaType1,
            tone: "secondary",
          },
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
        {
          label: `Active R = ${fmtSci(v.radiusMm)} mm (ΔT = ${fmtSci(activeDt)} K)`,
          x: v.radiusMm,
          y: activeDt,
          tone: "accent",
        },
      ];
      if (rLimit40 <= xMax) {
        markers.push({
          label: `40 K screening radius R_40 = ${fmtSci(rLimit40)} mm`,
          x: rLimit40,
          y: 40,
          tone: "secondary",
        });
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
          {
            label: `Active gradient ΔT_rad(R) (q_v = ${fmtSci(v.sarWcm3)} W/cm³)`,
            tone: "primary",
            style: "solid",
            points: activePts,
          },
          {
            label: `Boundary-warming CWR floor (CWR = ${fmtSci(v.cwrCMin)} °C/min)`,
            tone: "secondary",
            style: "dashed",
            points: cwrPts,
          },
          {
            label: "Synthetic glassy-fracture screening bound (40 K)",
            tone: "tertiary",
            style: "dotted",
            points: limitPts,
          },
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

    default:
      return null;
  }
}
