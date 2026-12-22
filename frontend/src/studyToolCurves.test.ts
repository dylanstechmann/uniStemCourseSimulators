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
  it("covers all 42 Study Tools with finite curve series and accessible tables", () => {
    expect(ALL_TOOL_IDS).toHaveLength(42);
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
});
