import type { StudyTool } from "./studyTools";

export type CurvePoint = { x: number; y: number };

export type CurveSeries = {
  label: string;
  tone: "primary" | "secondary" | "tertiary";
  style: "solid" | "dashed" | "dotted" | "points";
  points: CurvePoint[];
};

export type CurveMarker = {
  label: string;
  x: number;
  y?: number;
  tone?: "primary" | "secondary" | "tertiary" | "accent";
};

export type StudyToolCurve = {
  title: string;
  caption: string;
  xLabel: string;
  yLabel: string;
  xMin: number;
  xMax: number;
  yMin: number;
  yMax: number;
  zeroLineY?: boolean;
  series: CurveSeries[];
  markers: CurveMarker[];
  tableHeaders: string[];
  tableRows: string[][];
};

function fmt(n: number): string {
  if (!Number.isFinite(n)) return "—";
  if (Math.abs(n) < 1e-12) return "0";
  return Number(n.toPrecision(4)).toString();
}

function parseValues(
  tool: StudyTool,
  input: Record<string, string>,
): Record<string, number> | null {
  const values: Record<string, number> = {};
  for (const field of tool.fields) {
    const raw = input[field.id]?.trim();
    const value = Number(raw);
    if (!raw || !Number.isFinite(value)) return null;
    values[field.id] = value;
  }
  return values;
}

function sampleIndices(length: number, count = 6): number[] {
  if (length <= count) return Array.from({ length }, (_, i) => i);
  return Array.from({ length: count }, (_, i) =>
    Math.round((i * (length - 1)) / (count - 1)),
  );
}

export function buildStudyToolCurve(
  tool: StudyTool,
  input: Record<string, string>,
): StudyToolCurve | null {
  const v = parseValues(tool, input);
  if (!v) return null;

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

    case "second-order-control-response": {
      const wn = v.omegaN;
      const z = v.zeta;
      const ts =
        z < 1
          ? 4 / (z * wn)
          : 4 / (wn * (z - Math.sqrt(Math.max(0, z * z - 1))));
      const tMax = Math.max(ts * 1.5, (2 * Math.PI) / wn);
      const n = 60;
      const stepPts: CurvePoint[] = [];
      const evalY = (t: number) => {
        if (z < 1) {
          const root = Math.sqrt(1 - z * z);
          const wd = wn * root;
          return (
            1 -
            Math.exp(-z * wn * t) *
              (Math.cos(wd * t) + (z / root) * Math.sin(wd * t))
          );
        }
        if (Math.abs(z - 1) < 1e-6) {
          return 1 - Math.exp(-wn * t) * (1 + wn * t);
        }
        const root = Math.sqrt(z * z - 1);
        const s1 = wn * (z - root);
        const s2 = wn * (z + root);
        return (
          1 - (s2 * Math.exp(-s1 * t) - s1 * Math.exp(-s2 * t)) / (s2 - s1)
        );
      };
      for (let i = 0; i <= n; i += 1) {
        const t = (i / n) * tMax;
        stepPts.push({ x: t, y: evalY(t) });
      }
      const refLine: CurvePoint[] = [
        { x: 0, y: 1 },
        { x: tMax, y: 1 },
      ];
      const yMax = Math.max(1.15, ...stepPts.map((p) => p.y)) * 1.08;
      const markers: CurveMarker[] = [
        {
          label: `2% settling ts ≈ ${fmt(ts)} s`,
          x: ts,
          y: evalY(ts),
          tone: "secondary",
        },
      ];
      if (z < 1) {
        const tp = Math.PI / (wn * Math.sqrt(1 - z * z));
        markers.unshift({
          label: `Peak tp = ${fmt(tp)} s`,
          x: tp,
          y: evalY(tp),
          tone: "accent",
        });
      }
      const idxs = sampleIndices(stepPts.length);
      return {
        title: "Unit-step response y(t)",
        caption:
          "Canonical unit-DC-gain second-order response comparing transient overshoot and settling speed against unity setpoint.",
        xLabel: "Time t (s)",
        yLabel: "Normalized output y(t)",
        xMin: 0,
        xMax: tMax,
        yMin: 0,
        yMax,
        series: [
          {
            label: "Step response y(t)",
            tone: "primary",
            style: "solid",
            points: stepPts,
          },
          {
            label: "Unit reference (1.0)",
            tone: "tertiary",
            style: "dashed",
            points: refLine,
          },
        ],
        markers,
        tableHeaders: ["Time t (s)", "Output y(t)"],
        tableRows: idxs.map((idx) => [
          fmt(stepPts[idx].x),
          fmt(stepPts[idx].y),
        ]),
      };
    }

    case "rlc-impedance-resonance": {
      const lH = v.inductance * 1e-3;
      const cF = v.capacitance * 1e-6;
      const f0 = 1 / (2 * Math.PI * Math.sqrt(lH * cF));
      const logF0 = Math.log10(f0);
      const logFAct = Math.log10(v.frequency);
      const logMin = Math.min(logF0 - 1, logFAct - 0.3);
      const logMax = Math.max(logF0 + 1, logFAct + 0.3);
      const n = 54;
      const zPts: CurvePoint[] = [];
      const evalZ = (f: number) => {
        const w = 2 * Math.PI * f;
        return Math.hypot(v.resistance, w * lH - 1 / (w * cF));
      };
      const zActive = evalZ(v.frequency);
      const cap = Math.max(v.resistance * 8, zActive * 1.4);
      for (let i = 0; i <= n; i += 1) {
        const lf = logMin + (i / n) * (logMax - logMin);
        zPts.push({ x: lf, y: Math.min(cap, evalZ(10 ** lf)) });
      }
      const idxs = sampleIndices(zPts.length);
      return {
        title: "Series RLC impedance magnitude vs frequency",
        caption:
          "Impedance |Z(f)| reaches its minimum R at resonance f0 where inductive and capacitive reactances cancel.",
        xLabel: "log₁₀(frequency f in Hz)",
        yLabel: "Impedance |Z| (Ω)",
        xMin: logMin,
        xMax: logMax,
        yMin: 0,
        yMax: cap * 1.05,
        series: [
          {
            label: "|Z(f)| (clipped at display cap)",
            tone: "primary",
            style: "solid",
            points: zPts,
          },
        ],
        markers: [
          {
            label: `Active f = ${fmt(v.frequency)} Hz`,
            x: logFAct,
            y: Math.min(cap, zActive),
            tone: "accent",
          },
          {
            label: `Resonance f0 = ${fmt(f0)} Hz`,
            x: logF0,
            y: v.resistance,
            tone: "secondary",
          },
        ],
        tableHeaders: ["log₁₀(f/Hz)", "f (Hz)", "|Z| (Ω)"],
        tableRows: idxs.map((idx) => [
          fmt(zPts[idx].x),
          fmt(10 ** zPts[idx].x),
          fmt(zPts[idx].y),
        ]),
      };
    }

    case "gamma-shielding-attenuation": {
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

    case "exponential-logistic-growth": {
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

    case "numerical-ode-stability-error": {
      if (!Number.isInteger(v.stepsN)) return null;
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

    case "beam-bending-deflection": {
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

    default:
      return null;
  }
}
