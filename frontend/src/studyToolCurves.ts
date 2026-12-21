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

    case "adc-quantization-nyquist": {
      if (
        !Number.isInteger(v.bits) ||
        v.bits < 1 ||
        v.bits > 24 ||
        v.sampleRateHz <= 0 ||
        v.maxSignalHz <= 0 ||
        v.sourceTauUs < 0
      )
        return null;
      const nyquistRatio = v.sampleRateHz / (2 * v.maxSignalHz);
      if (v.sourceTauUs > 0) {
        const tHalfLsb = v.sourceTauUs * (v.bits + 1) * Math.LN2;
        const xMax = tHalfLsb * 1.35;
        const n = 48;
        const errPts: CurvePoint[] = [];
        const halfPts: CurvePoint[] = [];
        const lsbScale = Math.pow(2, v.bits);
        // Plot log10 residual error in LSBs so 12..24-bit decays stay legible
        const minLog = -1.5;
        const maxLog = Math.log10(lsbScale);
        for (let i = 0; i <= n; i += 1) {
          const tUs = (i / n) * xMax;
          const errLsb = lsbScale * Math.exp(-tUs / v.sourceTauUs);
          errPts.push({
            x: tUs,
            y: Math.max(minLog, Math.log10(Math.max(errLsb, 1e-12))),
          });
          halfPts.push({ x: tUs, y: Math.log10(0.5) });
        }
        const idxs = sampleIndices(errPts.length);
        return {
          title: "ADC sample-and-hold RC settling error (log₁₀ LSB)",
          caption: `Residual RC step error drops below 0.5 LSB (−0.30 log₁₀) at t₁/₂LSB = ${fmt(tHalfLsb)} μs for N = ${v.bits} bits (Nyquist margin fs/(2fmax) = ${fmt(nyquistRatio)}×).`,
          xLabel: "Acquisition time t (μs)",
          yLabel: "log₁₀(Settling error / LSB)",
          xMin: 0,
          xMax,
          yMin: minLog,
          yMax: maxLog * 1.05,
          zeroLineY: true,
          series: [
            {
              label: "S&H settling error log₁₀(2^N·e^(−t/τ))",
              tone: "primary",
              style: "solid",
              points: errPts,
            },
            {
              label: "0.5 LSB target (−0.301)",
              tone: "secondary",
              style: "dashed",
              points: halfPts,
            },
          ],
          markers: [
            {
              label: `t₁/₂LSB = ${fmt(tHalfLsb)} μs`,
              x: tHalfLsb,
              y: Math.log10(0.5),
              tone: "accent",
            },
          ],
          tableHeaders: ["Time t (μs)", "log₁₀(Error/LSB)", "Error (LSB)"],
          tableRows: idxs.map((idx) => [
            fmt(errPts[idx].x),
            fmt(errPts[idx].y),
            fmt(Math.pow(10, errPts[idx].y)),
          ]),
        };
      }
      // Fallback when τ = 0: plot SQNR vs resolution N = 4..24 bits
      const sqnrPts: CurvePoint[] = [];
      for (let bits = 4; bits <= 24; bits += 1) {
        sqnrPts.push({ x: bits, y: 6.0206 * bits + 1.7609 });
      }
      const sqnrActive = 6.0206 * v.bits + 1.7609;
      const idxs = sampleIndices(sqnrPts.length);
      return {
        title: "Ideal ADC sinusoidal SQNR vs. bit resolution",
        caption: `Each additional bit increases ideal quantization SQNR by 6.02 dB (Nyquist ratio = ${fmt(nyquistRatio)}×).`,
        xLabel: "ADC resolution N (bits)",
        yLabel: "Ideal SQNR (dB)",
        xMin: 4,
        xMax: 24,
        yMin: 20,
        yMax: 155,
        series: [
          {
            label: "Ideal SQNR = 6.02N + 1.76 dB",
            tone: "primary",
            style: "solid",
            points: sqnrPts,
          },
        ],
        markers: [
          {
            label: `Active N = ${v.bits} bits (${fmt(sqnrActive)} dB)`,
            x: v.bits,
            y: sqnrActive,
            tone: "accent",
          },
        ],
        tableHeaders: ["Bits N", "Ideal SQNR (dB)"],
        tableRows: idxs.map((idx) => [
          fmt(sqnrPts[idx].x),
          fmt(sqnrPts[idx].y),
        ]),
      };
    }

    case "opamp-gain-gbw-margin": {
      if (
        v.rin <= 0 ||
        v.rf < 0 ||
        v.gbwMhz <= 0 ||
        v.slewRate <= 0 ||
        v.vPeak <= 0
      )
        return null;
      const topology = input.topology || "non-inverting";
      const noiseGain = 1 + v.rf / v.rin;
      const signalGain =
        topology === "inverting" ? Math.max(v.rf / v.rin, 1e-6) : noiseGain;
      const gbwKhz = v.gbwMhz * 1000;
      const f3dbKhz = gbwKhz / noiseGain;
      const fFpKhz = (v.slewRate * 1000) / (2 * Math.PI * v.vPeak);
      const logMin = Math.log10(Math.max(f3dbKhz / 100, 0.1));
      const logMax = Math.log10(Math.max(gbwKhz * 1.4, fFpKhz * 1.4));
      const n = 48;
      const clPts: CurvePoint[] = [];
      const olPts: CurvePoint[] = [];
      for (let i = 0; i <= n; i += 1) {
        const lx = logMin + (i / n) * (logMax - logMin);
        const fKhz = Math.pow(10, lx);
        const magCl = signalGain / Math.hypot(1, fKhz / f3dbKhz);
        const magOl = gbwKhz / fKhz;
        clPts.push({ x: lx, y: 20 * Math.log10(Math.max(magCl, 1e-6)) });
        olPts.push({ x: lx, y: 20 * Math.log10(Math.max(magOl, 1e-6)) });
      }
      const gain0Db = 20 * Math.log10(signalGain);
      const yMin = Math.min(-10, ...clPts.map((p) => p.y)) - 5;
      const yMax = Math.max(gain0Db + 12, 30);
      const clippedOl = olPts.filter((p) => p.y <= yMax && p.y >= yMin);
      const idxs = sampleIndices(clPts.length);
      const markers: CurveMarker[] = [
        {
          label: `f−3dB = ${fmt(f3dbKhz)} kHz`,
          x: Math.log10(f3dbKhz),
          y: gain0Db - 3.01,
          tone: "accent",
        },
      ];
      const logFp = Math.log10(fFpKhz);
      if (logFp >= logMin && logFp <= logMax) {
        const magAtFp =
          20 * Math.log10(signalGain / Math.hypot(1, fFpKhz / f3dbKhz));
        markers.push({
          label: `Slew-rate fFP = ${fmt(fFpKhz)} kHz`,
          x: logFp,
          y: magAtFp,
          tone: "tertiary",
        });
      }
      return {
        title: `Op-amp closed-loop Bode magnitude (${topology})`,
        caption: `Dominant-pole closed-loop gain rolls off at −20 dB/dec above f−3dB = GBW/(1 + Rf/Rin) = ${fmt(f3dbKhz)} kHz; full-power slew limit sits at ${fmt(fFpKhz)} kHz.`,
        xLabel: "log₁₀(Frequency / kHz)",
        yLabel: "Magnitude |ACL| (dB)",
        xMin: logMin,
        xMax: logMax,
        yMin,
        yMax,
        zeroLineY: true,
        series: [
          {
            label: "Closed-loop |ACL(f)| (dB)",
            tone: "primary",
            style: "solid",
            points: clPts,
          },
          ...(clippedOl.length >= 2
            ? [
                {
                  label: "Open-loop GBW ceiling (dB)",
                  tone: "secondary" as const,
                  style: "dashed" as const,
                  points: clippedOl,
                },
              ]
            : []),
        ],
        markers,
        tableHeaders: ["Frequency (kHz)", "|ACL| (dB)", "Linear gain (V/V)"],
        tableRows: idxs.map((idx) => {
          const fKhz = Math.pow(10, clPts[idx].x);
          const db = clPts[idx].y;
          return [fmt(fKhz), fmt(db), fmt(Math.pow(10, db / 20))];
        }),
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

    default:
      return null;
  }
}
