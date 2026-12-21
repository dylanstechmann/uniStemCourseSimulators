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

const PLOTTED_IDS: StudyToolId[] = [
  "wlc-polymer-force",
  "dlvo-colloid-stability",
  "dose-response-hill-binding",
  "second-order-control-response",
  "rlc-impedance-resonance",
  "gamma-shielding-attenuation",
  "exponential-logistic-growth",
  "numerical-ode-stability-error",
  "scaffold-porosity-modulus",
  "beam-bending-deflection",
  "bioethics-dp-fdr-budget",
  "biosafety-ach-bigelow-clearance",
  "nernst-ghk-membrane",
  "enzyme",
  "buffer",
  "rc",
  "carnot-rankine-cycle",
  "pipe-reynolds-darcy",
  "bolt-preload-shaft-torsion",
  "adc-quantization-nyquist",
  "opamp-gain-gbw-margin",
  "beer-lambert-lod-calibration",
];

describe("interactive Study Tool SVG curves", () => {
  it.each(PLOTTED_IDS)(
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

  it("returns null for non-plotted tools or non-finite inputs", () => {
    const { tool, input } = defaultsFor("dilution");
    expect(buildStudyToolCurve(tool, input)).toBeNull();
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
});
