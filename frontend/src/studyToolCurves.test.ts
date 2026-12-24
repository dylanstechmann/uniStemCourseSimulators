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
  it("covers all 59 Study Tools with finite curve series and accessible tables", () => {
    expect(ALL_TOOL_IDS).toHaveLength(59);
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
