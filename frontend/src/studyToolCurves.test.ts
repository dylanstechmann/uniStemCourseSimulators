import { describe, expect, it } from "vitest";
import { buildStudyToolCurve } from "./studyToolCurves";
import { studyTools } from "./studyTools";
import type { StudyToolId } from "./studyTools";

function defaultsFor(id: StudyToolId) {
  const tool = studyTools.find((item) => item.id === id)!;
  const input = Object.fromEntries(
    [...tool.fields, ...(tool.controls ?? [])].map((field) => [
      field.id,
      field.initial,
    ]),
  );
  return { tool, input };
}

const ALL_TOOL_IDS: StudyToolId[] = studyTools.map((tool) => tool.id);

describe("interactive Study Tool SVG curves", () => {
  it("covers all 87 Study Tools with finite curve series and accessible tables", () => {
    expect(ALL_TOOL_IDS).toHaveLength(87);
  });

  it.each(ALL_TOOL_IDS)(
    "builds finite curve series and accessible table rows for %s",
    (id) => {
      const { tool, input } = defaultsFor(id);
      const curve = buildStudyToolCurve(tool, input);
      expect(curve).not.toBeNull();
      expect(curve!.series.length).toBeGreaterThan(0);
      for (const series of curve!.series) {
        expect(series.points.length).toBeGreaterThanOrEqual(2);
        for (const pt of series.points) {
          expect(Number.isFinite(pt.x)).toBe(true);
          expect(Number.isFinite(pt.y)).toBe(true);
        }
      }
      expect(curve!.tableRows.length).toBeGreaterThanOrEqual(4);
      expect(curve!.xMax).toBeGreaterThan(curve!.xMin);
      expect(curve!.yMax).toBeGreaterThan(curve!.yMin);
    },
  );

  it("flags Forward Euler instability in the ODE caption when h*lambda > 2", () => {
    const { tool, input } = defaultsFor("numerical-ode-stability-error");
    const unstable = buildStudyToolCurve(tool, { ...input, stepH: "1.2" });
    expect(unstable).not.toBeNull();
    expect(unstable!.caption).toContain("Unstable Forward Euler");
  });

  it("switches beam deflection curve title and profile for cantilever support", () => {
    const { tool, input } = defaultsFor("beam-bending-deflection");
    const cant = buildStudyToolCurve(tool, {
      ...input,
      supportType: "cantilever",
    });
    expect(cant).not.toBeNull();
    expect(cant!.title).toContain("Cantilever");
    const pts = cant!.series[0].points;
    expect(pts[pts.length - 1].y).toBeLessThan(
      pts[Math.floor(pts.length / 2)].y,
    );
  });

  it("returns null for invalid, non-finite, or out-of-domain inputs", () => {
    const dilution = defaultsFor("dilution");
    expect(
      buildStudyToolCurve(dilution.tool, { ...dilution.input, target: "150" }),
    ).toBeNull();
    expect(
      buildStudyToolCurve(dilution.tool, { ...dilution.input, stock: "" }),
    ).toBeNull();
    const wlc = defaultsFor("wlc-polymer-force");
    expect(
      buildStudyToolCurve(wlc.tool, { ...wlc.input, extension: "1000" }),
    ).toBeNull();
    const carnot = defaultsFor("carnot-rankine-cycle");
    expect(
      buildStudyToolCurve(carnot.tool, {
        ...carnot.input,
        tHot: "250",
        tCold: "300",
      }),
    ).toBeNull();
    const xrd = defaultsFor("crystal-diffraction");
    expect(
      buildStudyToolCurve(xrd.tool, { ...xrd.input, h: "0", k: "0", l: "0" }),
    ).toBeNull();
  });

  it("omits RSS series in tolerance-stack until independent variation is declared", () => {
    const { tool, input } = defaultsFor("tolerance-stack");
    const notDeclared = buildStudyToolCurve(tool, input);
    expect(notDeclared).not.toBeNull();
    expect(notDeclared!.series).toHaveLength(1);
    const independent = buildStudyToolCurve(tool, {
      ...input,
      variationModel: "independent",
    });
    expect(independent).not.toBeNull();
    expect(independent!.series).toHaveLength(2);
  });

  it("honors processState gating in process-capability captions", () => {
    const { tool, input } = defaultsFor("process-capability");
    const unknown = buildStudyToolCurve(tool, input);
    expect(unknown).not.toBeNull();
    expect(unknown!.caption.toLowerCase()).toContain("omitted");
    const stable = buildStudyToolCurve(tool, {
      ...input,
      processState: "stable",
    });
    expect(stable).not.toBeNull();
    expect(stable!.caption).toContain("Cp");
  });

  it("handles undamped, underdamped, critically damped, and overdamped oscillators", () => {
    const { tool, input } = defaultsFor("projectile-harmonic-dynamics");
    for (const damping of ["0", "4", "40", "80"]) {
      const curve = buildStudyToolCurve(tool, { ...input, damping });
      expect(curve).not.toBeNull();
      expect(curve!.series[0].points.length).toBeGreaterThanOrEqual(40);
    }
  });

  it("detects singular collapse in matrix-2x2-eigen-condition", () => {
    const { tool, input } = defaultsFor("matrix-2x2-eigen-condition");
    const singular = buildStudyToolCurve(tool, {
      ...input,
      a: "2",
      b: "4",
      c: "1",
      d: "2",
    });
    expect(singular).not.toBeNull();
    expect(singular!.caption.toLowerCase()).toContain("singular");
  });

  it("flags setup timing violation in digital-logic-timing-power", () => {
    const { tool, input } = defaultsFor("digital-logic-timing-power");
    const violation = buildStudyToolCurve(tool, {
      ...input,
      clockPeriodNs: "5",
    });
    expect(violation).not.toBeNull();
    expect(violation!.caption.toLowerCase()).toContain("violation");
  });

  it("renders SQNR fallback curve for ADC tool when S&H RC tau is zero", () => {
    const { tool, input } = defaultsFor("adc-quantization-nyquist");
    const sqnr = buildStudyToolCurve(tool, { ...input, sourceTauUs: "0" });
    expect(sqnr).not.toBeNull();
    expect(sqnr!.title).toContain("SQNR");
    expect(sqnr!.series[0].points.length).toBe(21);
  });

  it("adapts op-amp Bode magnitude curve for inverting topology", () => {
    const { tool, input } = defaultsFor("opamp-gain-gbw-margin");
    const inv = buildStudyToolCurve(tool, { ...input, topology: "inverting" });
    expect(inv).not.toBeNull();
    expect(inv!.title).toContain("inverting");
    expect(inv!.markers.length).toBeGreaterThanOrEqual(1);
  });

  it("keeps default and near-prompt inhour curves readable with in-range markers", () => {
    const { tool, input } = defaultsFor("one-group-inhour-prompt-jump");
    for (const rhoPcm of ["150", "640"]) {
      const curve = buildStudyToolCurve(tool, { ...input, rhoPcm });
      expect(curve).not.toBeNull();
      expect(curve!.yLabel).toContain("log");
      expect(curve!.yMax - curve!.yMin).toBeGreaterThan(1);
      expect(curve!.yMax - curve!.yMin).toBeLessThan(15);
      const marker = curve!.markers[0];
      const markerY = marker.y ?? Number.NaN;
      expect(marker.x).toBeGreaterThanOrEqual(curve!.xMin);
      expect(marker.x).toBeLessThanOrEqual(curve!.xMax);
      expect(markerY).toBeGreaterThanOrEqual(curve!.yMin);
      expect(markerY).toBeLessThanOrEqual(curve!.yMax);
    }
  });

  it("sweeps DNBR over quality with the active marker in range and no axial claim", () => {
    const { tool, input } = defaultsFor("dnbr-quality-margin");
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.xLabel).toContain("Equilibrium quality");
    expect(curve!.caption.toLowerCase()).toContain("no axial position");
    expect(curve!.caption.toLowerCase()).not.toContain("axial cosine");
    const marker = curve!.markers[0];
    const markerY = marker.y ?? Number.NaN;
    expect(marker.x).toBeGreaterThanOrEqual(curve!.xMin);
    expect(marker.x).toBeLessThanOrEqual(curve!.xMax);
    expect(markerY).toBeGreaterThanOrEqual(curve!.yMin);
    expect(markerY).toBeLessThanOrEqual(curve!.yMax);
  });

  it("keeps the counting curve marker in range and uses paired-time limits", () => {
    const { tool, input } = defaultsFor("counting-statistics-mda");
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.caption).toContain("V = μb(1 + tg/tb)");
    const marker = curve!.markers[0];
    const markerY = marker.y ?? Number.NaN;
    expect(marker.x).toBeGreaterThanOrEqual(curve!.xMin);
    expect(marker.x).toBeLessThanOrEqual(curve!.xMax);
    expect(markerY).toBeGreaterThanOrEqual(curve!.yMin);
    expect(markerY).toBeLessThanOrEqual(curve!.yMax);
  });

  it("keeps the Bateman curve continuous near the old equal-rate threshold", () => {
    const { tool, input } = defaultsFor("bateman-decay-counting");
    const below = buildStudyToolCurve(tool, {
      ...input,
      parentHalfLife: "10",
      daughterHalfLife: `${10 / (1 + 0.5e-12)}`,
    });
    const above = buildStudyToolCurve(tool, {
      ...input,
      parentHalfLife: "10",
      daughterHalfLife: `${10 / (1 + 2e-12)}`,
    });
    expect(below).not.toBeNull();
    expect(above).not.toBeNull();
    expect(
      Math.abs((above!.markers[0].y ?? 0) - (below!.markers[0].y ?? 0)) /
        Math.abs(below!.markers[0].y ?? 1),
    ).toBeLessThan(1e-5);
  });

  it("builds qPCR log10 curve and rejects out-of-range standard-curve slopes", () => {
    const { tool, input } = defaultsFor("qpcr-amplification-efficiency");
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.xMin).toBe(0);
    expect(curve!.xMax).toBe(35);
    expect(curve!.markers[0].x).toBe(20);
    expect(buildStudyToolCurve(tool, { ...input, slope: "-1.5" })).toBeNull();
  });

  it("builds viral-vector Poisson transduction and multi-copy curves over [0, 6] and guards integer k", () => {
    const { tool, input } = defaultsFor("viral-vector-moi-poisson");
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.xMin).toBe(0);
    expect(curve!.xMax).toBe(6);
    expect(curve!.series).toHaveLength(3);
    expect(buildStudyToolCurve(tool, { ...input, targetK: "1.5" })).toBeNull();
  });

  it("builds nanocarrier two-compartment curve, caps slow-beta horizon, and reports PEG regime", () => {
    const { tool, input } = defaultsFor("nanocarrier-two-compartment-pk");
    const brush = buildStudyToolCurve(tool, input);
    expect(brush).not.toBeNull();
    expect(brush!.caption).toContain("brush regime");
    const slow = buildStudyToolCurve(tool, {
      ...input,
      beta: "0.0005",
      graftSpacing: "5",
    });
    expect(slow).not.toBeNull();
    expect(slow!.xMax).toBeLessThanOrEqual(240);
    expect(slow!.caption).toContain("mushroom");
  });

  it("builds planar 2-link manipulability curve showing singularities at 0° and 180°", () => {
    const { tool, input } = defaultsFor("planar-2link-kinematics-jacobian");
    const curve = buildStudyToolCurve(tool, { ...input, theta2Deg: "-45" });
    expect(curve).not.toBeNull();
    expect(curve!.xMin).toBe(0);
    expect(curve!.xMax).toBe(180);
    expect(curve!.markers[0].x).toBe(45);
    const pts = curve!.series[0].points;
    expect(pts[0].y).toBeCloseTo(0, 8);
    expect(pts[pts.length - 1].y).toBeCloseTo(0, 8);
  });

  it("builds roofline curve with exact ridge point and switches memory vs compute regime captions", () => {
    const { tool, input } = defaultsFor("cache-amat-amdahl-roofline");
    const memBound = buildStudyToolCurve(tool, input);
    expect(memBound).not.toBeNull();
    expect(memBound!.caption).toContain("memory-bandwidth-bound");
    const compBound = buildStudyToolCurve(tool, { ...input, intensity: "10" });
    expect(compBound).not.toBeNull();
    expect(compBound!.caption).toContain("compute-ceiling-bound");
  });

  it("builds Biot lumped cooling curve, handles equal terminal deltas, and flags Bi >= 0.1", () => {
    const { tool, input } = defaultsFor("lumped-biot-heat-exchanger");
    const valid = buildStudyToolCurve(tool, input);
    expect(valid).not.toBeNull();
    expect(valid!.caption).toContain("satisfies the lumped-capacitance");
    const invalidLumped = buildStudyToolCurve(tool, {
      ...input,
      h: "500",
      dt1: "30",
      dt2: "30",
    });
    expect(invalidLumped).not.toBeNull();
    expect(invalidLumped!.caption).toContain("exceeds the lumped-capacitance");
  });

  it("builds Euler buckling vs slenderness curve and distinguishes buckling vs yield regimes", () => {
    const { tool, input } = defaultsFor("euler-buckling-column-capacity");
    const buckling = buildStudyToolCurve(tool, input);
    expect(buckling).not.toBeNull();
    expect(buckling!.caption).toContain("elastic Euler buckling governs");
    const yielding = buildStudyToolCurve(tool, { ...input, lengthM: "1.0" });
    expect(yielding).not.toBeNull();
    expect(yielding!.caption).toContain("ideal squash yield governs");
  });

  it("builds Boltzmann two-level excited population & Schottky CV/kB curve and guards integer n", () => {
    const { tool, input } = defaultsFor("boltzmann-partition-quantum-well");
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.series).toHaveLength(2);
    expect(curve!.markers).toHaveLength(2);
    expect(buildStudyToolCurve(tool, { ...input, quantumN: "2.2" })).toBeNull();
  });
});

describe("Wave 14 nuclear integration curves", () => {
  it("renders decay, activation, radial-conduction and multilayer transmission curves", () => {
    for (const id of [
      "decay-heat-shutdown-budget",
      "activation-saturation-activity",
      "fuel-pin-radial-conduction",
      "multilayer-shield-transmission",
    ] as StudyToolId[]) {
      const { tool, input } = defaultsFor(id);
      const curve = buildStudyToolCurve(tool, input);
      expect(curve).not.toBeNull();
      expect(curve!.series.length).toBeGreaterThanOrEqual(2);
      for (const series of curve!.series) {
        for (const pt of series.points) {
          expect(Number.isFinite(pt.x)).toBe(true);
          expect(Number.isFinite(pt.y)).toBe(true);
        }
      }
      expect(curve!.markers.length).toBeGreaterThanOrEqual(2);
    }
    const decay = buildStudyToolCurve(
      ...(() => {
        const d = defaultsFor("decay-heat-shutdown-budget");
        return [d.tool, d.input] as const;
      })(),
    );
    expect(decay!.markers[1].label).toContain("Threshold time");
    const fuel = defaultsFor("fuel-pin-radial-conduction");
    expect(
      buildStudyToolCurve(fuel.tool, { ...fuel.input, screeningLimitC: "0" }),
    ).toBeNull();
    const shield = defaultsFor("multilayer-shield-transmission");
    expect(
      buildStudyToolCurve(shield.tool, { ...shield.input, thickness3: "0" }),
    ).not.toBeNull();
    for (const input of [
      { ...shield.input, mu1: "0" },
      {
        ...shield.input,
        mu1: "1000",
        mu2: "1000",
        mu3: "1000",
        thickness1: "100",
        thickness2: "100",
        thickness3: "100",
      },
    ]) {
      const curve = buildStudyToolCurve(shield.tool, input);
      expect(curve).not.toBeNull();
      for (const series of curve!.series) {
        for (const pt of series.points) {
          expect(Number.isFinite(pt.x)).toBe(true);
          expect(Number.isFinite(pt.y)).toBe(true);
        }
      }
    }
    expect(
      buildStudyToolCurve(shield.tool, {
        ...shield.input,
        thickness1: "0",
        thickness2: "0",
        thickness3: "0",
      }),
    ).toBeNull();
    expect(
      buildStudyToolCurve(shield.tool, {
        ...shield.input,
        thickness1: "0",
        thickness2: "0",
        thickness3: "0",
        buildup: "1",
      }),
    ).toBeNull();
  });
});

describe("Wave 15C-1 new course study tool curves", () => {
  const rawENotation = /\b\d+(?:\.\d+)?e[+-]?\d+\b/i;

  it("builds fluorescence SNR vs. signal photon count curve below ideal shot-noise ceiling", () => {
    const { tool, input } = defaultsFor("optics-abbe-gaussian-snr");
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.series).toHaveLength(2);
    expect(curve!.markers.length).toBeGreaterThanOrEqual(2);
    const active = curve!.markers[0];
    expect(active.x).toBe(400);
    expect(active.y).toBeCloseTo(400 / Math.sqrt(449), 5);
    for (let i = 0; i < curve!.series[0].points.length; i += 1) {
      expect(curve!.series[0].points[i].y).toBeLessThanOrEqual(
        curve!.series[1].points[i].y + 1e-12,
      );
    }
    expect(
      buildStudyToolCurve(tool, {
        ...input,
        na: "1.5",
        refractiveIndex: "1.33",
      }),
    ).toBeNull();
    expect(
      buildStudyToolCurve(tool, { ...input, objectDistMm: "50" }),
    ).toBeNull();
    expect(
      buildStudyToolCurve(tool, {
        ...input,
        signalPhotons: "0",
        backgroundPhotons: "0",
        readNoiseE: "0",
      }),
    ).toBeNull();
  });

  it("builds microfluidic ΔP vs. channel height curve demonstrating 8× h⁻³ scaling at h/2", () => {
    const { tool, input } = defaultsFor("microfluidic-poiseuille-peclet");
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.xMin).toBeCloseTo(25, 6);
    expect(curve!.xMax).toBeCloseTo(100, 6);
    expect(curve!.series[0].points[0].y).toBeCloseTo(1.6 * 8, 5);
    expect(curve!.markers[0].x).toBe(50);
    expect(curve!.markers[0].y).toBeCloseTo(1.6, 5);
    expect(curve!.markers[1].y).toBeCloseTo(12.8, 5);
    expect(buildStudyToolCurve(tool, { ...input, heightUm: "0" })).toBeNull();
    expect(
      buildStudyToolCurve(tool, { ...input, flowRateUlMin: "-2" }),
    ).toBeNull();
  });

  it("builds Hill transcriptional switch curve and formats tiny E-values without raw E-notation", () => {
    const { tool, input } = defaultsFor("bioinformatics-fba-hill-fdr");
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.series).toHaveLength(2);
    expect(curve!.markers[0].x).toBeCloseTo(1.2, 6);
    expect(curve!.markers[1].x).toBe(1);
    expect(curve!.markers[1].y).toBe(50);

    const highBit = buildStudyToolCurve(tool, { ...input, bitScore: "60" });
    expect(highBit).not.toBeNull();
    expect(highBit!.caption).toContain("×10");
    expect(highBit!.caption).not.toMatch(rawENotation);

    expect(buildStudyToolCurve(tool, { ...input, rankK: "2.5" })).toBeNull();
    expect(
      buildStudyToolCurve(tool, {
        ...input,
        rankK: "1001",
        totalHypothesesM: "1000",
      }),
    ).toBeNull();
  });

  it("builds 1D GP posterior band & UCB profile showing exploration vs. exploitation shift", () => {
    const { tool, input } = defaultsFor("bayes-opt-gp-acquisition");
    const explore = buildStudyToolCurve(tool, input);
    expect(explore).not.toBeNull();
    expect(explore!.xMin).toBe(0);
    expect(explore!.xMax).toBe(1);
    expect(explore!.series).toHaveLength(3);
    expect(explore!.markers[0].x).toBeGreaterThan(0.6);
    expect(explore!.caption).toContain("shifts argmax UCB");

    const exploit = buildStudyToolCurve(tool, { ...input, kappa: "0" });
    expect(exploit).not.toBeNull();
    expect(exploit!.markers[0].x).toBeCloseTo(exploit!.markers[1].x, 6);
    expect(exploit!.caption).toContain("exploitation dominates");

    expect(buildStudyToolCurve(tool, { ...input, gpStd: "0" })).toBeNull();
    expect(
      buildStudyToolCurve(tool, { ...input, precision: "1.5" }),
    ).toBeNull();
  });

  it.each([
    "optics-abbe-gaussian-snr",
    "microfluidic-poiseuille-peclet",
    "bioinformatics-fba-hill-fdr",
    "bayes-opt-gp-acquisition",
  ] as StudyToolId[])(
    "emits zero raw E-notation across captions, labels, markers, and tables for %s",
    (id) => {
      const { tool, input } = defaultsFor(id);
      const curve = buildStudyToolCurve(tool, input)!;
      const texts = [
        curve.title,
        curve.caption,
        curve.xLabel,
        curve.yLabel,
        ...curve.series.map((s) => s.label),
        ...curve.markers.map((m) => m.label),
        ...curve.tableHeaders,
        ...curve.tableRows.flat(),
      ];
      for (const text of texts) {
        expect(text).not.toMatch(rawENotation);
      }
    },
  );
});

describe("Wave 16C-1 new course study tool curves", () => {
  const rawENotation = /\b\d+(?:\.\d+)?e[+-]?\d+\b/i;

  it("builds normalized electrochemical polarization voltage and discharge power curves with active/peak markers and raw table units", () => {
    const { tool, input } = defaultsFor("electrochem-nernst-butler-volmer");
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.yMin).toBe(0);
    expect(curve!.yMax).toBe(108);
    expect(curve!.yLabel).toContain("%");
    expect(curve!.series).toHaveLength(2);
    expect(curve!.markers).toHaveLength(3);
    expect(curve!.markers[0].x).toBe(2.0);
    expect(curve!.series[0].points[0].y).toBeCloseTo(100, 6);
    expect(curve!.series[0].points[0].y).toBeGreaterThan(
      curve!.series[0].points[curve!.series[0].points.length - 1].y,
    );
    expect(
      Math.max(...curve!.series[1].points.map((pt) => pt.y)),
    ).toBeLessThanOrEqual(100.0001);
    // Table preserves raw V_d (V) and P_d (W)
    expect(Number(curve!.tableRows[0][1])).toBeCloseTo(3.682, 2);

    const zeroRes = buildStudyToolCurve(tool, {
      ...input,
      rS: "0",
      rCt: "0",
    });
    expect(zeroRes).not.toBeNull();
    expect(zeroRes!.markers).toHaveLength(2);

    expect(buildStudyToolCurve(tool, { ...input, I: "25" })).toBeNull();
    expect(buildStudyToolCurve(tool, { ...input, n: "1.5" })).toBeNull();
    expect(buildStudyToolCurve(tool, { ...input, vC: "3.2" })).toBeNull();
  });

  it("builds Taylor tool life power-law curve with steep drop above active cutting speed", () => {
    const { tool, input } = defaultsFor("manufacturing-taylor-mrr-abbe");
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.series).toHaveLength(2);
    expect(curve!.markers[0].x).toBe(150);
    expect(curve!.markers[0].y).toBeCloseTo(16, 6);
    const pts = curve!.series[0].points;
    expect(pts[0].y).toBeGreaterThan(pts[pts.length - 1].y);

    const steepExponent = buildStudyToolCurve(tool, {
      ...input,
      nTaylor: "0.1",
    });
    expect(steepExponent).not.toBeNull();
    expect(steepExponent!.markers[0].x).toBe(150);

    expect(buildStudyToolCurve(tool, { ...input, nTaylor: "1.5" })).toBeNull();
    expect(
      buildStudyToolCurve(tool, {
        ...input,
        V: "1",
        cTaylor: "1000",
        nTaylor: "0.001",
      }),
    ).toBeNull();
  });

  it("builds unburdened vs. burden-attenuated Hill repression curves across R/K", () => {
    const { tool, input } = defaultsFor("synbio-rbs-toggle-burden");
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.series).toHaveLength(3);
    expect(curve!.markers[0].x).toBeCloseTo(2, 6);
    expect(curve!.markers[0].y).toBeCloseTo(19.2, 6);
    for (let i = 0; i < curve!.series[0].points.length; i += 1) {
      expect(curve!.series[1].points[i].y).toBeLessThanOrEqual(
        curve!.series[0].points[i].y + 1e-12,
      );
    }

    expect(buildStudyToolCurve(tool, { ...input, vMax: "0" })).toBeNull();
    expect(buildStudyToolCurve(tool, { ...input, fLeak: "1.2" })).toBeNull();
    expect(
      buildStudyToolCurve(tool, {
        ...input,
        R: "1e100",
        n: "20",
        fLeak: "0",
      }),
    ).toBeNull();
  });

  it("builds cleanroom particle decay curve comparing active ACH vs. half-ACH with 1% clean-up marker", () => {
    const { tool, input } = defaultsFor("hvac-cleanroom-ach-psychrometrics");
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.series).toHaveLength(3);
    expect(curve!.markers).toHaveLength(2);
    expect(curve!.markers[0].x).toBe(10);
    expect(curve!.markers[1].y).toBe(1);
    for (let i = 1; i < curve!.series[0].points.length; i += 1) {
      expect(curve!.series[0].points[i].y).toBeLessThan(
        curve!.series[1].points[i].y,
      );
    }

    expect(buildStudyToolCurve(tool, { ...input, etaHepa: "0" })).toBeNull();
    expect(buildStudyToolCurve(tool, { ...input, epsErv: "120" })).toBeNull();
  });

  it.each([
    "electrochem-nernst-butler-volmer",
    "manufacturing-taylor-mrr-abbe",
    "synbio-rbs-toggle-burden",
    "hvac-cleanroom-ach-psychrometrics",
  ] as StudyToolId[])(
    "emits zero raw E-notation across captions, labels, markers, and tables for %s",
    (id) => {
      const { tool, input } = defaultsFor(id);
      const curve = buildStudyToolCurve(tool, input)!;
      const texts = [
        curve.title,
        curve.caption,
        curve.xLabel,
        curve.yLabel,
        ...curve.series.map((s) => s.label),
        ...curve.markers.map((m) => m.label),
        ...curve.tableHeaders,
        ...curve.tableRows.flat(),
      ];
      for (const text of texts) {
        expect(text).not.toMatch(rawENotation);
      }
    },
  );
});

describe("Wave 17C-1 new course study tool curves", () => {
  const rawENotation = /\b\d+(?:\.\d+)?e[+-]?\d+\b/i;

  it("builds MOSFET transfer curve I_D(V_GS) with threshold and operating markers across saturation and cutoff", () => {
    const { tool, input } = defaultsFor("semiconductor-pn-mosfet-lithography");
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.xMin).toBe(0);
    expect(curve!.xMax).toBeCloseTo(3.1, 6);
    expect(curve!.series).toHaveLength(2);
    expect(curve!.markers).toHaveLength(2);
    expect(curve!.markers[0].x).toBeCloseTo(1.8, 6);
    expect(curve!.markers[0].y).toBeCloseTo(1.44, 6);
    expect(curve!.markers[1].x).toBeCloseTo(0.6, 6);
    expect(curve!.markers[1].y).toBe(0);
    expect(curve!.caption).toContain("saturation");

    const cutoff = buildStudyToolCurve(tool, { ...input, vGs: "0.3" });
    expect(cutoff).not.toBeNull();
    expect(cutoff!.markers[0].y).toBe(0);
    expect(cutoff!.yMax).toBeGreaterThan(0);
    expect(cutoff!.caption).toContain("cutoff");

    expect(buildStudyToolCurve(tool, { ...input, kN: "0" })).toBeNull();
    expect(buildStudyToolCurve(tool, { ...input, na: "2.0" })).toBeNull();
  });

  it("builds protein thermal denaturation curve f_fold(T) over [T_m - 25, T_m + 25] with T_m midpoint marker", () => {
    const { tool, input } = defaultsFor("protein-folding-spr-library");
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.xMin).toBeCloseTo(37, 6);
    expect(curve!.xMax).toBeCloseTo(87, 6);
    expect(curve!.yMin).toBe(0);
    expect(curve!.yMax).toBe(105);
    expect(curve!.series).toHaveLength(3);
    expect(curve!.markers[1].x).toBeCloseTo(62, 6);
    expect(curve!.markers[1].y).toBe(50);
    const pts = curve!.series[0].points;
    expect(pts[0].y).toBeGreaterThan(95);
    expect(pts[pts.length - 1].y).toBeLessThan(5);

    const coldExpanded = buildStudyToolCurve(tool, { ...input, tempC: "20" });
    expect(coldExpanded).not.toBeNull();
    expect(coldExpanded!.xMin).toBe(20);
    expect(coldExpanded!.markers[0].x).toBe(20);

    expect(buildStudyToolCurve(tool, { ...input, dH: "0" })).toBeNull();
    expect(buildStudyToolCurve(tool, { ...input, kOn: "-1" })).toBeNull();
    expect(
      buildStudyToolCurve(tool, { ...input, kOff: "1e305", kOn: "1e-10" }),
    ).toBeNull();
    expect(buildStudyToolCurve(tool, { ...input, tempC: "-280" })).toBeNull();
    const clampedUnfolded = buildStudyToolCurve(tool, {
      ...input,
      tempC: "120",
      tMeltC: "20",
      dH: "500000",
    });
    expect(clampedUnfolded).not.toBeNull();
    expect(clampedUnfolded!.markers[0].y).toBe(0);
  });

  it("builds stereo depth uncertainty curve δz(z) from 0.2z to 2.0z showing quadratic 4× growth", () => {
    const { tool, input } = defaultsFor("vision-stereo-depth-ransac");
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.xMin).toBeCloseTo(0.4, 6);
    expect(curve!.xMax).toBeCloseTo(4.0, 6);
    expect(curve!.series).toHaveLength(2);
    expect(curve!.markers[0].x).toBeCloseTo(2.0, 6);
    expect(curve!.markers[0].y).toBeCloseTo(2000 / 96, 5);
    expect(curve!.markers[1].y).toBeCloseTo((2000 / 96) * 4, 5);
    for (let i = 0; i < curve!.series[0].points.length; i += 1) {
      expect(curve!.series[1].points[i].y).toBeCloseTo(
        0.5 * curve!.series[0].points[i].y,
        8,
      );
    }

    const pureInliers = buildStudyToolCurve(tool, {
      ...input,
      inlierFrac: "1",
    });
    expect(pureInliers).not.toBeNull();
    expect(pureInliers!.caption).toContain("k = 1 trials");

    expect(
      buildStudyToolCurve(tool, { ...input, sampleSize: "2.5" }),
    ).toBeNull();
    expect(buildStudyToolCurve(tool, { ...input, confProb: "1" })).toBeNull();
    expect(
      buildStudyToolCurve(tool, {
        ...input,
        inlierFrac: "1e-20",
        sampleSize: "20",
      }),
    ).toBeNull();
    expect(
      buildStudyToolCurve(tool, {
        ...input,
        focalPx: "1e308",
        baselineMm: "1e10",
      }),
    ).toBeNull();
  });

  it("builds RO permeate flux curve J_w(ΔP) marking osmotic wall threshold Π_wall and polarization gap", () => {
    const { tool, input } = defaultsFor("water-ro-osmotic-uv-disinfection");
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.xMin).toBe(0);
    expect(curve!.xMax).toBeCloseTo(88, 6);
    expect(curve!.series).toHaveLength(2);
    expect(curve!.markers[0].x).toBeCloseTo(55, 6);
    expect(curve!.markers[0].y).toBeCloseTo(31.5, 6);
    expect(curve!.markers[1].x).toBeCloseTo(28.75, 6);
    expect(curve!.markers[1].y).toBe(0);
    for (let i = 0; i < curve!.series[0].points.length; i += 1) {
      expect(curve!.series[0].points[i].y).toBeLessThanOrEqual(
        curve!.series[1].points[i].y + 1e-12,
      );
    }

    const zeroPressures = buildStudyToolCurve(tool, {
      ...input,
      feedBar: "0",
      osmoticBar: "0",
    });
    expect(zeroPressures).not.toBeNull();
    expect(zeroPressures!.xMax).toBe(10);
    expect(zeroPressures!.yMax).toBeGreaterThan(0);

    expect(
      buildStudyToolCurve(tool, { ...input, cpModulus: "0.8" }),
    ).toBeNull();
    expect(buildStudyToolCurve(tool, { ...input, kUv: "0" })).toBeNull();
  });

  it.each([
    "semiconductor-pn-mosfet-lithography",
    "protein-folding-spr-library",
    "vision-stereo-depth-ransac",
    "water-ro-osmotic-uv-disinfection",
  ] as StudyToolId[])(
    "emits zero raw E-notation across captions, labels, markers, and tables for %s",
    (id) => {
      const { tool, input } = defaultsFor(id);
      const curve = buildStudyToolCurve(tool, input)!;
      const texts = [
        curve.title,
        curve.caption,
        curve.xLabel,
        curve.yLabel,
        ...curve.series.map((s) => s.label),
        ...curve.markers.map((m) => m.label),
        ...curve.tableHeaders,
        ...curve.tableRows.flat(),
      ];
      for (const text of texts) {
        expect(text).not.toMatch(rawENotation);
      }
    },
  );
});

describe("Wave 18C-1 new course study tool curves", () => {
  const rawENotation = /\b\d+(?:\.\d+)?e[+-]?\d+\b/i;

  it("builds MRI SPGR signal curve vs. flip angle marking the Ernst angle peak and active flip angle", () => {
    const { tool, input } = defaultsFor("imaging-ct-mri-ultrasound-snr");
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.xMin).toBe(0);
    expect(curve!.xMax).toBe(90);
    expect(curve!.series).toHaveLength(2);
    expect(curve!.markers).toHaveLength(2);
    const e1 = Math.exp(-0.02);
    const ernstDeg = (Math.acos(e1) * 180) / Math.PI;
    expect(curve!.markers[0].x).toBeCloseTo(ernstDeg, 5);
    expect(curve!.markers[0].y).toBeCloseTo(Math.sqrt((1 - e1) / (1 + e1)), 5);
    expect(curve!.markers[1].x).toBe(15);
    expect(curve!.markers[0].y!).toBeGreaterThan(curve!.markers[1].y!);

    // Wide flip angle (> 90°) expands xMax to include active marker
    const wide = buildStudyToolCurve(tool, { ...input, flipDeg: "135" });
    expect(wide).not.toBeNull();
    expect(wide!.xMax).toBe(135);

    // Invalid/underflowing inputs return null
    expect(
      buildStudyToolCurve(tool, { ...input, trMs: "1e-320", t1Ms: "1e10" }),
    ).toBeNull();
    expect(buildStudyToolCurve(tool, { ...input, muWaterCm: "0" })).toBeNull();
  });

  it("builds MOSFET junction temperature curve vs. load current marking T_J,max limit", () => {
    const { tool, input } = defaultsFor("power-buck-mosfet-bldc-drive");
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.xMin).toBe(0);
    expect(curve!.yLabel).toContain("°C");
    expect(curve!.series).toHaveLength(2);
    expect(curve!.markers).toHaveLength(2);
    expect(curve!.markers[0].x).toBe(5);
    expect(curve!.markers[0].y).toBeCloseTo(47.1, 5);
    expect(curve!.markers[1].y).toBe(125);
    expect(curve!.markers[1].x).toBeGreaterThan(12);
    expect(curve!.markers[1].x).toBeLessThan(13);

    // Lossless MOSFET keeps flat junction temperature at ambient
    const lossless = buildStudyToolCurve(tool, {
      ...input,
      rdsOnMohm: "0",
      tSwitchNs: "0",
    });
    expect(lossless).not.toBeNull();
    expect(lossless!.markers).toHaveLength(1);
    expect(lossless!.markers[0].y).toBe(25);

    // Out-of-domain inputs return null
    expect(buildStudyToolCurve(tool, { ...input, voutV: "30" })).toBeNull();
    expect(
      buildStudyToolCurve(tool, { ...input, ambientC: "130", tJMaxC: "125" }),
    ).toBeNull();
    expect(
      buildStudyToolCurve(tool, {
        ...input,
        tSwitchNs: "12000",
        freqKhz: "100",
      }),
    ).toBeNull();
  });

  it("builds spherical catalyst effectiveness factor η vs. Thiele modulus φ with asymptote reference", () => {
    const { tool, input } = defaultsFor(
      "catalysis-thiele-effectiveness-breakthrough",
    );
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.xMin).toBe(0);
    expect(curve!.yMin).toBe(0);
    expect(curve!.yMax).toBe(1.08);
    expect(curve!.series).toHaveLength(2);
    expect(curve!.markers).toHaveLength(2);
    expect(curve!.markers[0].x).toBeCloseTo(Math.SQRT2, 6);
    expect(curve!.markers[1].x).toBe(3);
    expect(curve!.series[0].points[0].y).toBeCloseTo(1, 8);
    expect(
      curve!.series[0].points[curve!.series[0].points.length - 1].y,
    ).toBeLessThan(0.5);

    // Large Thiele modulus (phi > 30) stays finite and monotonic
    const largePhi = buildStudyToolCurve(tool, {
      ...input,
      radiusMm: "100",
      kFirstS: "100",
    });
    expect(largePhi).not.toBeNull();
    expect(largePhi!.markers[0].x).toBeCloseTo(1000, 6);

    // Overflow guard returns null
    expect(
      buildStudyToolCurve(tool, {
        ...input,
        kFirstS: "1e305",
        dEffCm2S: "1e-10",
      }),
    ).toBeNull();
  });

  it("builds observed bulk CpG methylation β vs. cell-type-1 fraction f₁ showing confounding shift", () => {
    const { tool, input } = defaultsFor(
      "epigenetics-methylation-gompertz-clock",
    );
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.xMin).toBe(0);
    expect(curve!.xMax).toBe(1);
    expect(curve!.yMin).toBe(0);
    expect(curve!.yMax).toBe(1.05);
    expect(curve!.series).toHaveLength(3);
    expect(curve!.markers).toHaveLength(2);
    expect(curve!.markers[0].x).toBeCloseTo(0.6, 6);
    expect(curve!.markers[0].y).toBeCloseTo(0.61, 6);
    expect(curve!.markers[1].x).toBe(1);
    expect(curve!.markers[1].y).toBeCloseTo(0.85, 6);

    // Overflow/out-of-domain guards return null
    expect(
      buildStudyToolCurve(tool, { ...input, gompertzRatePerYr: "1e-320" }),
    ).toBeNull();
    expect(
      buildStudyToolCurve(tool, { ...input, fracCellType1: "1.5" }),
    ).toBeNull();
  });

  it.each([
    "imaging-ct-mri-ultrasound-snr",
    "power-buck-mosfet-bldc-drive",
    "catalysis-thiele-effectiveness-breakthrough",
    "epigenetics-methylation-gompertz-clock",
  ] as StudyToolId[])(
    "emits zero raw E-notation across captions, labels, markers, and tables for %s",
    (id) => {
      const { tool, input } = defaultsFor(id);
      const curve = buildStudyToolCurve(tool, input)!;
      const texts = [
        curve.title,
        curve.caption,
        curve.xLabel,
        curve.yLabel,
        ...curve.series.map((s) => s.label),
        ...curve.markers.map((m) => m.label),
        ...curve.tableHeaders,
        ...curve.tableRows.flat(),
      ];
      for (const text of texts) {
        expect(text).not.toMatch(rawENotation);
      }
    },
  );
});

describe("Wave 19C-1 new course study tool curves", () => {
  const rawENotation = /\b\d+(?:\.\d+)?e[+-]?\d+\b/i;

  it("builds spherical cryobiology nanowarming gradient curve vs. radius marking active R and 40 K screening radius", () => {
    const { tool, input } = defaultsFor("cryo-vitrification-warming-osmotic");
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.xMin).toBe(0);
    expect(curve!.series).toHaveLength(3);
    expect(curve!.markers).toHaveLength(2);
    expect(curve!.markers[0].x).toBe(5);
    expect(curve!.markers[0].y).toBeCloseTo(100 / 3, 5);
    expect(curve!.markers[1].x).toBeCloseTo(Math.sqrt(30), 5);
    expect(curve!.markers[1].y).toBe(40);
    expect(curve!.series[0].points[0].y).toBe(0);

    expect(buildStudyToolCurve(tool, { ...input, vB: "1" })).toBeNull();
    expect(
      buildStudyToolCurve(tool, { ...input, radiusMm: "1e200" }),
    ).toBeNull();
  });

  it("builds linear TOF drift time curve vs. m/z marking active ion and quadrupole RF-only low-mass cutoff", () => {
    const { tool, input } = defaultsFor("mass-spec-quadrupole-tof-resolution");
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.xMin).toBe(0);
    expect(curve!.series).toHaveLength(2);
    expect(curve!.markers).toHaveLength(2);
    expect(curve!.markers[0].x).toBe(500);
    expect(curve!.markers[1].x).toBeGreaterThan(200);
    expect(curve!.markers[1].x).toBeLessThan(350);
    expect(curve!.caption).toContain("RF-only stable");

    const unstable = buildStudyToolCurve(tool, { ...input, rfVoltV: "900" });
    expect(unstable).not.toBeNull();
    expect(unstable!.caption).toContain("unstable in RF-only mode");

    expect(buildStudyToolCurve(tool, { ...input, chargeZ: "2.5" })).toBeNull();
    expect(
      buildStudyToolCurve(tool, {
        ...input,
        rodRadiusMm: "1e200",
        rfFreqMhz: "1e200",
      }),
    ).toBeNull();
  });

  it("builds closed-loop LQR decay curve comparing active, 10× Q/R, and 0.1× Q/R trajectories", () => {
    const { tool, input } = defaultsFor("control-lqr-kalman-mpc-horizon");
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.xMin).toBe(0);
    expect(curve!.xMax).toBe(12);
    expect(curve!.series).toHaveLength(3);
    expect(curve!.markers).toHaveLength(2);
    expect(curve!.markers[0].x).toBe(0);
    expect(curve!.markers[0].y).toBe(2);
    expect(curve!.markers[1].x).toBe(12);
    // Aggressive 10x Q/R decays faster than active, which decays faster than 0.1x Q/R at step 1
    expect(Math.abs(curve!.series[1].points[1].y)).toBeLessThan(
      Math.abs(curve!.series[0].points[1].y),
    );
    expect(Math.abs(curve!.series[0].points[1].y)).toBeLessThan(
      Math.abs(curve!.series[2].points[1].y),
    );

    const zeroInit = buildStudyToolCurve(tool, { ...input, x0: "0" });
    expect(zeroInit).not.toBeNull();
    expect(zeroInit!.yMax).toBeGreaterThan(zeroInit!.yMin);

    expect(buildStudyToolCurve(tool, { ...input, inputB: "0" })).toBeNull();
    expect(buildStudyToolCurve(tool, { ...input, measC: "0" })).toBeNull();
    expect(
      buildStudyToolCurve(tool, { ...input, horizonN: "10.5" }),
    ).toBeNull();
  });

  it("builds UHV log10 pump-down curve comparing conductance-limited vs. ideal pump and outgassing floor", () => {
    const { tool, input } = defaultsFor("plasma-lawson-vacuum-conductance");
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.xMin).toBe(0);
    expect(curve!.series).toHaveLength(3);
    expect(curve!.markers).toHaveLength(2);
    expect(curve!.markers[0].x).toBe(10);
    expect(curve!.markers[1].x).toBeCloseTo(1.2, 6);
    // Ideal unthrottled pump drops pressure faster than conductance-limited pump
    const midIdx = Math.floor(curve!.series[0].points.length / 2);
    expect(curve!.series[1].points[midIdx].y).toBeLessThan(
      curve!.series[0].points[midIdx].y,
    );

    // Zero outgassing omits dotted floor series and remains finite everywhere
    const zeroOutgas = buildStudyToolCurve(tool, {
      ...input,
      outgasPaLs: "0",
    });
    expect(zeroOutgas).not.toBeNull();
    expect(zeroOutgas!.series).toHaveLength(2);

    expect(
      buildStudyToolCurve(tool, { ...input, densityE20: "1e308" }),
    ).toBeNull();
  });

  it.each([
    "cryo-vitrification-warming-osmotic",
    "mass-spec-quadrupole-tof-resolution",
    "control-lqr-kalman-mpc-horizon",
    "plasma-lawson-vacuum-conductance",
  ] as StudyToolId[])(
    "emits zero raw E-notation across captions, labels, markers, and tables for %s",
    (id) => {
      const { tool, input } = defaultsFor(id);
      const curve = buildStudyToolCurve(tool, input)!;
      const texts = [
        curve.title,
        curve.caption,
        curve.xLabel,
        curve.yLabel,
        ...curve.series.map((s) => s.label),
        ...curve.markers.map((m) => m.label),
        ...curve.tableHeaders,
        ...curve.tableRows.flat(),
      ];
      for (const text of texts) {
        expect(text).not.toMatch(rawENotation);
      }
    },
  );
});

describe("Wave 20C-1 new course study tool curves", () => {
  const rawENotation = /\b\d+(?:\.\d+)?e[+-]?\d+\b/i;

  it("builds passive dendritic attenuation curve marking active x and length constant λ", () => {
    const { tool, input } = defaultsFor("neuro-hodgkin-huxley-cable-length");
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.xMin).toBe(0);
    expect(curve!.yMin).toBe(0);
    expect(curve!.yMax).toBe(105);
    expect(curve!.series).toHaveLength(3);
    expect(curve!.markers).toHaveLength(2);
    expect(curve!.markers[0].x).toBe(500);
    expect(curve!.markers[1].y).toBeCloseTo(100 * Math.exp(-1), 5);
    // Doubled diameter decays slower than active diameter for all x > 0
    for (let i = 1; i < curve!.series[0].points.length; i += 1) {
      expect(curve!.series[1].points[i].y).toBeGreaterThan(
        curve!.series[0].points[i].y,
      );
    }
    expect(
      buildStudyToolCurve(tool, {
        ...input,
        rMemOhmCm2: "1e308",
        rAxialOhmCm: "1e-10",
      }),
    ).toBeNull();
  });

  it("builds M/M/1 response time curve W(ρ) vs. utilization and rejects unstable ρ >= 1", () => {
    const { tool, input } = defaultsFor(
      "algo-complexity-amdahl-roofline-queue",
    );
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.xMin).toBe(0);
    expect(curve!.series).toHaveLength(3);
    expect(curve!.markers).toHaveLength(2);
    expect(curve!.markers[0].x).toBeCloseTo(0.6, 6);
    expect(curve!.markers[0].y).toBeCloseTo(0.25, 6);
    expect(curve!.markers[1].x).toBeCloseTo(0.8, 6);
    expect(curve!.markers[1].y).toBeCloseTo(0.5, 6);
    expect(curve!.caption).toContain("memory-bound");

    const computeBound = buildStudyToolCurve(tool, {
      ...input,
      arithIntensity: "10",
    });
    expect(computeBound).not.toBeNull();
    expect(computeBound!.caption).toContain("compute-bound");

    // Near-saturation rhoActive = 0.995 is not clamped at 0.99 and keeps all markers inside [xMin, xMax]
    const nearSaturation = buildStudyToolCurve(tool, {
      ...input,
      arrivalRate: "9.95",
      serviceRate: "10",
    });
    expect(nearSaturation).not.toBeNull();
    expect(nearSaturation!.xMax).toBeGreaterThan(0.99);
    expect(nearSaturation!.xMax).toBeCloseTo(0.995, 12);
    expect(nearSaturation!.xMax).toBeGreaterThanOrEqual(9.95 / 10);
    for (const marker of nearSaturation!.markers) {
      expect(marker.x).toBeGreaterThanOrEqual(nearSaturation!.xMin);
      expect(marker.x).toBeLessThanOrEqual(nearSaturation!.xMax);
      if (marker.y !== undefined) {
        expect(marker.y).toBeGreaterThanOrEqual(nearSaturation!.yMin);
        expect(marker.y).toBeLessThanOrEqual(nearSaturation!.yMax);
      }
    }

    expect(
      buildStudyToolCurve(tool, { ...input, arrivalRate: "10" }),
    ).toBeNull();
    expect(buildStudyToolCurve(tool, { ...input, workers: "2.5" })).toBeNull();
  });

  it("builds RF mismatch transmission curve η_tx vs. R_L/Z₀ and guards |Γ| -> 1 singularity", () => {
    const { tool, input } = defaultsFor("rf-smith-vswr-friis-link-budget");
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.yMin).toBe(0);
    expect(curve!.yMax).toBe(106);
    expect(curve!.series).toHaveLength(3);
    expect(curve!.markers).toHaveLength(2);
    expect(curve!.markers[0].x).toBeCloseTo(1.5, 6);
    expect(curve!.markers[0].y).toBeCloseTo((12 / 13) * 100, 5);
    // Purely resistive reference upper-bounds nonzero reactance transmission at every R_L/Z_0
    for (let i = 0; i < curve!.series[0].points.length; i += 1) {
      expect(curve!.series[0].points[i].y).toBeLessThanOrEqual(
        curve!.series[1].points[i].y + 1e-12,
      );
    }

    const matched = buildStudyToolCurve(tool, {
      ...input,
      rLoadOhm: "50",
      xLoadOhm: "0",
    });
    expect(matched).not.toBeNull();
    expect(matched!.caption).toContain("perfect match");

    // Very small normalized load rNormActive = 0.0002 is not clamped at 0.001 and keeps all markers inside [xMin, xMax]
    const tinyLoad = buildStudyToolCurve(tool, {
      ...input,
      rLoadOhm: "0.01",
      z0Ohm: "50",
    });
    expect(tinyLoad).not.toBeNull();
    expect(tinyLoad!.xMin).toBeLessThanOrEqual(0.0002);
    for (const marker of tinyLoad!.markers) {
      expect(marker.x).toBeGreaterThanOrEqual(tinyLoad!.xMin);
      expect(marker.x).toBeLessThanOrEqual(tinyLoad!.xMax);
      if (marker.y !== undefined) {
        expect(marker.y).toBeGreaterThanOrEqual(tinyLoad!.yMin);
        expect(marker.y).toBeLessThanOrEqual(tinyLoad!.yMax);
      }
    }

    expect(buildStudyToolCurve(tool, { ...input, rLoadOhm: "0" })).toBeNull();
  });

  it("builds GCI₂₁ vs. refinement ratio curve comparing order p against p=1 and guards r <= 1", () => {
    const { tool, input } = defaultsFor("fea-cfd-mesh-gci-cfl-peclet");
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.xMin).toBeGreaterThan(1);
    expect(curve!.series).toHaveLength(3);
    expect(curve!.markers).toHaveLength(2);
    expect(curve!.markers[0].x).toBeCloseTo(2.0, 6);
    expect(curve!.markers[0].y).toBeCloseTo(0.625, 6);
    expect(curve!.markers[1].y).toBeCloseTo(1.875, 6);
    expect(curve!.caption).toContain("CFL ≤ 1");
    expect(curve!.caption).toContain("Pe_c ≤ 2");

    const unstable = buildStudyToolCurve(tool, {
      ...input,
      velocityMs: "5.0",
    });
    expect(unstable).not.toBeNull();
    expect(unstable!.caption).toContain("CFL > 1");
    expect(unstable!.caption).toContain("Pe_c > 2");

    expect(
      buildStudyToolCurve(tool, { ...input, refinementRatio: "1" }),
    ).toBeNull();
    expect(buildStudyToolCurve(tool, { ...input, phiFine: "0" })).toBeNull();
  });

  it.each([
    "neuro-hodgkin-huxley-cable-length",
    "algo-complexity-amdahl-roofline-queue",
    "rf-smith-vswr-friis-link-budget",
    "fea-cfd-mesh-gci-cfl-peclet",
  ] as StudyToolId[])(
    "emits zero raw E-notation across captions, labels, markers, and tables for %s",
    (id) => {
      const { tool, input } = defaultsFor(id);
      const curve = buildStudyToolCurve(tool, input)!;
      const texts = [
        curve.title,
        curve.caption,
        curve.xLabel,
        curve.yLabel,
        ...curve.series.map((s) => s.label),
        ...curve.markers.map((m) => m.label),
        ...curve.tableHeaders,
        ...curve.tableRows.flat(),
      ];
      for (const text of texts) {
        expect(text).not.toMatch(rawENotation);
      }
    },
  );
});

describe("Wave 21 new course study tool curves", () => {
  const rawENotation = /\b\d+(?:\.\d+)?e[+-]?\d+\b/i;

  it("builds two-compartment PK & Hill Emax curve with in-range markers and clinical disclaimer", () => {
    const { tool, input } = defaultsFor("pkpd-two-compartment-emax");
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.xMin).toBe(0);
    expect(curve!.yMin).toBe(0);
    expect(curve!.yMax).toBe(108);
    expect(curve!.series).toHaveLength(3);
    expect(curve!.markers).toHaveLength(2);
    expect(curve!.series[0].points[0].y).toBeCloseTo(100, 6);
    expect(curve!.caption.toLowerCase()).toContain("not clinical");
    for (const marker of curve!.markers) {
      expect(marker.x).toBeGreaterThanOrEqual(curve!.xMin);
      expect(marker.x).toBeLessThanOrEqual(curve!.xMax);
      expect(marker.y!).toBeGreaterThanOrEqual(curve!.yMin);
      expect(marker.y!).toBeLessThanOrEqual(curve!.yMax);
    }

    // Large evaluation time expands xMax so active markers never clip
    const lateTime = buildStudyToolCurve(tool, { ...input, timeH: "200" });
    expect(lateTime).not.toBeNull();
    expect(lateTime!.xMax).toBeGreaterThanOrEqual(200);
    expect(lateTime!.markers[0].x).toBe(200);

    expect(
      buildStudyToolCurve(tool, { ...input, clLh: "1e300", v1L: "1e-50" }),
    ).toBeNull();
  });

  it("builds droplet Poisson singlet & multiplet curve marking active λ and peak λ = 1", () => {
    const { tool, input } = defaultsFor("flow-cytometry-compensation-poisson");
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.xMin).toBe(0);
    expect(curve!.yMin).toBe(0);
    expect(curve!.yMax).toBe(105);
    expect(curve!.series).toHaveLength(3);
    expect(curve!.markers).toHaveLength(2);
    expect(curve!.markers[0].x).toBeCloseTo(0.1, 6);
    expect(curve!.markers[1].x).toBe(1);
    expect(curve!.markers[1].y).toBeCloseTo(100 * Math.exp(-1), 5);

    // High loading and zero loading keep all markers inside [xMin, xMax]
    for (const lambda of ["0", "15"]) {
      const alt = buildStudyToolCurve(tool, { ...input, lambda });
      expect(alt).not.toBeNull();
      for (const marker of alt!.markers) {
        expect(marker.x).toBeGreaterThanOrEqual(alt!.xMin);
        expect(marker.x).toBeLessThanOrEqual(alt!.xMax);
      }
    }

    expect(
      buildStudyToolCurve(tool, { ...input, spilloverFrac: "1.5" }),
    ).toBeNull();
  });

  it("builds RTOS utilization vs. Liu–Layland bound & Task-2 exact RTA staircase curve and guards invalid scheduling domains", () => {
    const { tool, input } = defaultsFor("rtos-rms-edf-schedulability-jitter");
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.xMin).toBe(0);
    expect(curve!.series).toHaveLength(3);
    expect(curve!.markers).toHaveLength(2);
    expect(curve!.markers[0].x).toBe(2);
    expect(curve!.markers[0].y).toBeCloseTo(59, 6);
    expect(curve!.markers[1].y).toBeCloseTo(32, 6);
    expect(curve!.caption).toContain("overrun headroom");

    // Task-2 RTA ratio is monotonically non-decreasing with C₁
    const r2Pts = curve!.series[1].points;
    for (let i = 1; i < r2Pts.length; i += 1) {
      expect(r2Pts[i].y).toBeGreaterThanOrEqual(r2Pts[i - 1].y - 1e-9);
    }

    // Accessible table reports unclamped U(%) and R₂/T₂(%) while plotted SVG points remain yCap-clamped
    const lastRow = curve!.tableRows[curve!.tableRows.length - 1];
    expect(Number(lastRow[0])).toBeCloseTo(8.5, 6);
    expect(Number(lastRow[2])).toBeCloseTo(40, 6);
    expect(Number(lastRow[3])).toBeCloseTo(160, 6);
    expect(r2Pts[r2Pts.length - 1].y).toBeCloseTo(150, 6);
    for (const row of curve!.tableRows) {
      expect(Number(row[3])).toBeCloseTo((Number(row[2]) / 25) * 100, 1);
    }

    const highUtil = buildStudyToolCurve(tool, {
      ...input,
      c1Ms: "0.5",
      t1Ms: "10",
      c2Ms: "10",
      t2Ms: "15",
      c3Ms: "10",
      t3Ms: "20",
    });
    expect(highUtil).not.toBeNull();
    const highUtilPts = highUtil!.series[0].points;
    const highUtilLastRow = highUtil!.tableRows[highUtil!.tableRows.length - 1];
    expect(highUtilPts[highUtilPts.length - 1].y).toBeCloseTo(150, 6);
    expect(Number(highUtilLastRow[1])).toBeCloseTo(
      (0.85 + 10 / 15 + 10 / 20) * 100,
      1,
    );

    // Sustainable drain note and deadline-miss note appear cleanly in captions
    const sustainable = buildStudyToolCurve(tool, {
      ...input,
      burstRateFps: "50",
      drainRateFps: "80",
    });
    expect(sustainable).not.toBeNull();
    expect(sustainable!.caption).toContain("sustainable");

    const deadlineMiss = buildStudyToolCurve(tool, {
      ...input,
      c1Ms: "6",
      c2Ms: "12",
    });
    expect(deadlineMiss).not.toBeNull();
    expect(deadlineMiss!.caption).toContain("deadline miss");

    // Out-of-order periods, C1 >= T1, or non-integer taskCount return null
    expect(
      buildStudyToolCurve(tool, { ...input, t1Ms: "30", t2Ms: "20" }),
    ).toBeNull();
    expect(
      buildStudyToolCurve(tool, { ...input, c1Ms: "10", t1Ms: "10" }),
    ).toBeNull();
    expect(
      buildStudyToolCurve(tool, { ...input, taskCount: "2.5" }),
    ).toBeNull();
  });

  it("builds Beer–Lambert DLP photopolymer cure depth curve with uncured threshold zone and 0.5·D_p absorber comparison", () => {
    const { tool, input } = defaultsFor("hydrogel-flory-rehner-bioink-shear");
    const curve = buildStudyToolCurve(tool, input);
    expect(curve).not.toBeNull();
    expect(curve!.xMin).toBe(0);
    expect(curve!.yMin).toBe(0);
    expect(curve!.series).toHaveLength(3);
    expect(curve!.markers).toHaveLength(2);
    expect(curve!.markers[0].x).toBe(30);
    expect(curve!.markers[0].y).toBeCloseTo(120 * Math.log(2.5), 5);
    expect(curve!.markers[1].x).toBe(12);
    expect(curve!.markers[1].y).toBe(0);

    // Points at or below E_c = 12 have exactly 0 cure depth; above E_c, 0.5·D_p is strictly half of active C_d
    for (let i = 0; i < curve!.series[0].points.length; i += 1) {
      const pt = curve!.series[0].points[i];
      const halfPt = curve!.series[1].points[i];
      if (pt.x <= 12) {
        expect(pt.y).toBe(0);
      } else {
        expect(halfPt.y).toBeCloseTo(0.5 * pt.y, 6);
      }
    }

    // Sub-threshold applied dose reports below-gelation state cleanly
    const uncured = buildStudyToolCurve(tool, { ...input, doseMjCm2: "6" });
    expect(uncured).not.toBeNull();
    expect(uncured!.markers[0].y).toBe(0);
    expect(uncured!.caption).toContain("below gelation threshold");

    expect(buildStudyToolCurve(tool, { ...input, v2s: "1.5" })).toBeNull();
  });

  it.each([
    "pkpd-two-compartment-emax",
    "flow-cytometry-compensation-poisson",
    "rtos-rms-edf-schedulability-jitter",
    "hydrogel-flory-rehner-bioink-shear",
  ] as StudyToolId[])(
    "emits zero raw E-notation across captions, labels, markers, and tables for %s",
    (id) => {
      const { tool, input } = defaultsFor(id);
      const curve = buildStudyToolCurve(tool, input)!;
      const texts = [
        curve.title,
        curve.caption,
        curve.xLabel,
        curve.yLabel,
        ...curve.series.map((s) => s.label),
        ...curve.markers.map((m) => m.label),
        ...curve.tableHeaders,
        ...curve.tableRows.flat(),
      ];
      for (const text of texts) {
        expect(text).not.toMatch(rawENotation);
      }
    },
  );
});
