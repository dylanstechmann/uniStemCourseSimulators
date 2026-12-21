import type { StudyTool } from "../studyTools";
import { fmt, sampleIndices } from "./shared";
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

    default:
      return null;
  }
}
