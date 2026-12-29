import { act, fireEvent, render, screen, within } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";
import { downloadTextFile } from "../downloadFile";
import {
  curvesShareAxes,
  type StudyToolCurve,
} from "../studyToolCurves/shared";
import { serializeCurveCsv, StudyToolChart } from "./StudyToolChart";

function readBlob(blob: Blob): Promise<string> {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => resolve(String(reader.result));
    reader.onerror = () => reject(reader.error);
    reader.readAsText(blob);
  });
}

function makeCurve(overrides: Partial<StudyToolCurve> = {}): StudyToolCurve {
  return {
    title: "Synthetic Response Curve",
    caption: "Sampled synthetic relationship for CSV export testing.",
    xLabel: "Input x",
    yLabel: "Output y",
    xMin: 0,
    xMax: 10,
    yMin: -1,
    yMax: 1,
    series: [
      {
        label: "Primary",
        tone: "primary",
        style: "solid",
        points: [
          { x: 0, y: 0 },
          { x: 10, y: 1 },
        ],
      },
    ],
    markers: [],
    tableHeaders: ["x", "value"],
    tableRows: [
      ["0", "-2.98e-8"],
      ["10", "1.0"],
    ],
    ...overrides,
  };
}

afterEach(() => {
  vi.useRealTimers();
  vi.restoreAllMocks();
});

describe("serializeCurveCsv", () => {
  it("preserves negative scientific notation while neutralizing formula prefixes, leading +, quote-wrapped triggers, and quoting multiline cells", () => {
    const csv = serializeCurveCsv({
      tableHeaders: ["label", "value"],
      tableRows: [
        ["small-neg", "-2.98e-8"],
        ["frac-neg", "-.5"],
        ["large-neg", "-1.5E+3"],
        ["leading-plus", "+3.14"],
        ["formula-eq", " =SUM(A1)"],
        ["formula-minus", " -A1"],
        [
          "quoted-formula",
          '"=HYPERLINK(""https://attacker.example"",""Open"")"',
        ],
        ["single-quoted-formula", "  '=CMD()"],
        ["cr-formula", "\r=1"],
        ["multiline", "line 1\nline 2"],
      ],
    });

    const expected =
      [
        "label,value",
        "small-neg,-2.98e-8",
        "frac-neg,-.5",
        "large-neg,-1.5E+3",
        "leading-plus,'+3.14",
        "formula-eq,' =SUM(A1)",
        "formula-minus,' -A1",
        'quoted-formula,"\'""=HYPERLINK(""""https://attacker.example"""",""""Open"""")"""',
        "single-quoted-formula,'  '=CMD()",
        'cr-formula,"\'\r=1"',
        'multiline,"line 1\nline 2"',
      ].join("\r\n") + "\r\n";

    expect(csv).toBe(expected);
  });
});

describe("StudyToolChart CSV download feedback and live region", () => {
  it("uses a single persistent polite live region without duplicate role=status, auto-clears success after 2s, and keeps failure visible", () => {
    vi.useFakeTimers();
    const createObjectURL = vi.fn(() => "blob:study-chart-csv");
    const revokeObjectURL = vi.fn();
    const clickSpy = vi
      .spyOn(HTMLAnchorElement.prototype, "click")
      .mockImplementation(() => {});
    const warnSpy = vi.spyOn(console, "warn").mockImplementation(() => {});

    const originalCreate = URL.createObjectURL;
    const originalRevoke = URL.revokeObjectURL;
    Object.defineProperty(URL, "createObjectURL", {
      configurable: true,
      value: createObjectURL,
    });
    Object.defineProperty(URL, "revokeObjectURL", {
      configurable: true,
      value: revokeObjectURL,
    });

    try {
      const initialCurve = makeCurve();
      const { rerender } = render(
        <StudyToolChart toolId="sample-tool" curve={initialCurve} />,
      );

      const downloadBtn = screen.getByRole("button", {
        name: "Download curve (.csv)",
      });
      const copyControl = downloadBtn.closest(".copy-control") as HTMLElement;

      // Single persistent polite live region is mounted before any click, with no nested or duplicate role="status"
      const statusRegion = copyControl.querySelector(
        ".copy-status",
      ) as HTMLElement;
      expect(statusRegion).not.toBeNull();
      expect(statusRegion).toHaveAttribute("aria-live", "polite");
      expect(statusRegion).toHaveAttribute("aria-atomic", "true");
      expect(statusRegion).toHaveAttribute("data-state", "idle");
      expect(statusRegion.textContent).toBe("");
      expect(within(copyControl).queryByRole("status")).toBeNull();

      // Successful download announces and auto-clears after 2000ms while keeping the same live region mounted
      act(() => {
        fireEvent.click(downloadBtn);
      });
      expect(clickSpy).toHaveBeenCalledTimes(1);
      expect(statusRegion).toHaveAttribute("data-state", "downloaded");
      expect(statusRegion.textContent).toBe("Downloaded curve CSV");
      expect(within(copyControl).queryByRole("status")).toBeNull();

      act(() => {
        vi.advanceTimersByTime(1999);
      });
      expect(statusRegion.textContent).toBe("Downloaded curve CSV");

      act(() => {
        vi.advanceTimersByTime(1);
      });
      expect(statusRegion).toHaveAttribute("data-state", "idle");
      expect(statusRegion.textContent).toBe("");
      expect(within(copyControl).queryByRole("status")).toBeNull();

      // Failed download stays visible even well past 2000ms
      createObjectURL.mockImplementationOnce(() => {
        throw new Error("QuotaExceededError");
      });
      act(() => {
        fireEvent.click(downloadBtn);
      });
      expect(warnSpy).toHaveBeenCalledTimes(1);
      expect(downloadBtn).toHaveAttribute("data-failed", "");
      expect(statusRegion).toHaveAttribute("data-state", "failed");
      expect(statusRegion.textContent).toBe("Download failed");

      act(() => {
        vi.advanceTimersByTime(10_000);
      });
      expect(statusRegion).toHaveAttribute("data-state", "failed");
      expect(statusRegion.textContent).toBe("Download failed");

      // Changing the curve clears the persistent failure message
      rerender(
        <StudyToolChart
          toolId="sample-tool"
          curve={makeCurve({ title: "Updated Curve" })}
        />,
      );
      expect(statusRegion).toHaveAttribute("data-state", "idle");
      expect(statusRegion.textContent).toBe("");
    } finally {
      Object.defineProperty(URL, "createObjectURL", {
        configurable: true,
        value: originalCreate,
      });
      Object.defineProperty(URL, "revokeObjectURL", {
        configurable: true,
        value: originalRevoke,
      });
    }
  });
});

describe("downloadTextFile", () => {
  it("returns false and logs a sanitized console.warn when URL.createObjectURL throws", () => {
    const warnSpy = vi.spyOn(console, "warn").mockImplementation(() => {});
    const originalCreate = URL.createObjectURL;
    Object.defineProperty(URL, "createObjectURL", {
      configurable: true,
      value: () => {
        throw new TypeError("Secret payload detail should not be logged");
      },
    });

    try {
      const ok = downloadTextFile(
        "demo-curve.csv",
        "sensitive-user-payload",
        "text/csv;charset=utf-8",
      );
      expect(ok).toBe(false);
      expect(warnSpy).toHaveBeenCalledTimes(1);
      expect(warnSpy).toHaveBeenCalledWith(
        "File download failed for demo-curve.csv",
        "TypeError",
      );
      expect(JSON.stringify(warnSpy.mock.calls)).not.toContain(
        "sensitive-user-payload",
      );
      expect(JSON.stringify(warnSpy.mock.calls)).not.toContain(
        "Secret payload detail",
      );
    } finally {
      Object.defineProperty(URL, "createObjectURL", {
        configurable: true,
        value: originalCreate,
      });
    }
  });
});

describe("StudyToolChart baseline overlay and shared axis scaling", () => {
  it("overlays a dashed baseline polyline, expands shared X/Y domain without clipping, updates legend and SVG <desc>, and keeps CSV export on active curve", async () => {
    const createObjectURL = vi.fn((blob: Blob) => {
      createdBlobs.push(blob);
      return "blob:baseline-csv";
    });
    const createdBlobs: Blob[] = [];
    const clickSpy = vi
      .spyOn(HTMLAnchorElement.prototype, "click")
      .mockImplementation(() => {});
    const originalCreate = URL.createObjectURL;
    const originalRevoke = URL.revokeObjectURL;
    Object.defineProperty(URL, "createObjectURL", {
      configurable: true,
      value: createObjectURL,
    });
    Object.defineProperty(URL, "revokeObjectURL", {
      configurable: true,
      value: vi.fn(),
    });

    try {
      const currentCurve = makeCurve({
        xMin: 0,
        xMax: 10,
        yMin: 0,
        yMax: 10,
        series: [
          {
            label: "Active",
            tone: "primary",
            style: "solid",
            points: [
              { x: 0, y: 2 },
              { x: 10, y: 10 },
            ],
          },
        ],
        tableHeaders: ["x", "active_y"],
        tableRows: [
          ["0", "2"],
          ["10", "10"],
        ],
      });
      const baselineCurve = makeCurve({
        xMin: 0,
        xMax: 20,
        yMin: -5,
        yMax: 25,
        series: [
          {
            label: "Active",
            tone: "primary",
            style: "solid",
            points: [
              { x: 0, y: -5 },
              { x: 20, y: 25 },
            ],
          },
        ],
        tableHeaders: ["x", "baseline_y"],
        tableRows: [
          ["0", "-5"],
          ["20", "25"],
        ],
      });

      const { container } = render(
        <StudyToolChart
          toolId="baseline-tool"
          curve={currentCurve}
          baselineCurve={baselineCurve}
        />,
      );

      // Dashed baseline polyline rendered with theme token and distinct short-dash pattern
      const baselinePolyline = container.querySelector(
        'polyline[data-series="baseline"]',
      );
      expect(baselinePolyline).not.toBeNull();
      expect(baselinePolyline).toHaveAttribute(
        "stroke",
        "var(--graph-baseline)",
      );
      expect(baselinePolyline).toHaveAttribute("stroke-dasharray", "3 3");

      // Both polylines stay strictly within plot box [66..616] x [22..216]
      const currentPolyline = container.querySelector(
        'polyline[data-series="current"]',
      );
      expect(currentPolyline).not.toBeNull();
      for (const poly of [baselinePolyline!, currentPolyline!]) {
        const coords = (poly.getAttribute("points") ?? "")
          .trim()
          .split(/\s+/)
          .map((pair) => pair.split(",").map(Number));
        for (const [px, py] of coords) {
          expect(px).toBeGreaterThanOrEqual(66);
          expect(px).toBeLessThanOrEqual(616);
          expect(py).toBeGreaterThanOrEqual(22);
          expect(py).toBeLessThanOrEqual(216);
        }
      }

      // Expanded Y-axis ticks include -5 and 25, and X-axis tick includes 20
      const svg = screen.getByRole("img", { name: "Synthetic Response Curve" });
      expect(svg).toHaveTextContent("-5");
      expect(svg).toHaveTextContent("25");
      expect(svg).toHaveTextContent("20");

      // Legend distinguishes Current vs Pinned baseline with dashed baseline swatch
      const legend = screen.getByRole("list", { name: "Plot series" });
      expect(within(legend).getByText("Current (Active)")).toBeInTheDocument();
      expect(
        within(legend).getByText("Pinned baseline (Active)"),
      ).toBeInTheDocument();
      expect(
        legend.querySelector(".legend-swatch.legend-baseline.legend-dashed"),
      ).not.toBeNull();

      // SVG <desc> is linked via aria-describedby and describes both series and shared ranges
      const descId = svg.getAttribute("aria-describedby");
      expect(descId).toBeTruthy();
      const descEl = container.querySelector(`#${CSS.escape(descId!)}`);
      expect(descEl?.tagName.toLowerCase()).toBe("desc");
      expect(descEl).toHaveTextContent(/Compares current series/i);
      expect(descEl).toHaveTextContent(/pinned baseline/i);
      expect(descEl).toHaveTextContent(/dashed/i);

      // CSV download continues to export only the active curve
      act(() => {
        fireEvent.click(
          screen.getByRole("button", { name: "Download curve (.csv)" }),
        );
      });
      expect(clickSpy).toHaveBeenCalledTimes(1);
      expect(createdBlobs).toHaveLength(1);
      const csvText = await readBlob(createdBlobs[0]);
      expect(csvText).toContain("x,active_y");
      expect(csvText).toContain("0,2");
      expect(csvText).toContain("10,10");
      expect(csvText).not.toContain("baseline_y");
      expect(csvText).not.toContain("-5");
      expect(csvText).not.toContain("25");
    } finally {
      Object.defineProperty(URL, "createObjectURL", {
        configurable: true,
        value: originalCreate,
      });
      Object.defineProperty(URL, "revokeObjectURL", {
        configurable: true,
        value: originalRevoke,
      });
    }
  });

  it("differentiates multi-series baseline overlays with distinct dash patterns, hollow markers, per-series legend entries, and accurate <desc> styles", () => {
    const currentCurve = makeCurve({
      series: [
        {
          label: "Response W(ρ)",
          tone: "primary",
          style: "solid",
          points: [
            { x: 0, y: 0.1 },
            { x: 5, y: 0.5 },
            { x: 10, y: 1.0 },
          ],
        },
        {
          label: "Queue wait Wq(ρ)",
          tone: "secondary",
          style: "dashed",
          points: [
            { x: 0, y: 0 },
            { x: 5, y: 0.4 },
            { x: 10, y: 0.9 },
          ],
        },
        {
          label: "Service floor",
          tone: "tertiary",
          style: "dotted",
          points: [
            { x: 0, y: 0.1 },
            { x: 5, y: 0.1 },
            { x: 10, y: 0.1 },
          ],
        },
      ],
    });
    const baselineCurve = makeCurve({
      series: currentCurve.series.map((s) => ({
        ...s,
        points: s.points.map((pt) => ({ x: pt.x, y: pt.y * 0.8 })),
      })),
    });

    const { container } = render(
      <StudyToolChart
        toolId="multi-series-tool"
        curve={currentCurve}
        baselineCurve={baselineCurve}
      />,
    );

    const baselinePolylines = Array.from(
      container.querySelectorAll('polyline[data-series="baseline"]'),
    );
    expect(baselinePolylines).toHaveLength(3);
    const dashPatterns = baselinePolylines.map((el) =>
      el.getAttribute("stroke-dasharray"),
    );
    expect(dashPatterns).toEqual(["3 3", "9 3 2 3", "1.5 3.5"]);
    expect(dashPatterns).not.toContain("7 5");

    // Distinct hollow marker shapes render for multi-series baseline overlays
    const chartSvg = screen.getByRole("img", {
      name: "Synthetic Response Curve",
    });
    const markerShapes = new Set(
      Array.from(
        chartSvg.querySelectorAll('[data-series="baseline-marker"]'),
      ).map((el) => el.getAttribute("data-baseline-shape")),
    );
    expect(markerShapes).toEqual(new Set(["circle", "square", "diamond"]));

    // Legend renders one per-series baseline entry with matching dash swatches
    const legend = screen.getByRole("list", { name: "Plot series" });
    expect(
      within(legend).getByText("Pinned baseline: Response W(ρ)"),
    ).toBeInTheDocument();
    expect(
      within(legend).getByText("Pinned baseline: Queue wait Wq(ρ)"),
    ).toBeInTheDocument();
    expect(
      within(legend).getByText("Pinned baseline: Service floor"),
    ).toBeInTheDocument();
    const legendBaselineDashes = Array.from(
      legend.querySelectorAll("svg.legend-baseline line"),
    ).map((el) => el.getAttribute("stroke-dasharray"));
    expect(legendBaselineDashes).toEqual(["3 3", "9 3 2 3", "1.5 3.5"]);

    // SVG <desc> accurately reports each series's real style (solid, dashed, dotted)
    const descId = chartSvg.getAttribute("aria-describedby")!;
    const descEl = container.querySelector(`#${CSS.escape(descId)}`);
    expect(descEl).toHaveTextContent(
      /Response W\(ρ\) \(solid\), Queue wait Wq\(ρ\) \(dashed\), Service floor \(dotted\)/,
    );
    expect(descEl).toHaveTextContent(/short-dashed with hollow circle markers/);
    expect(descEl).toHaveTextContent(/dash-dotted with hollow square markers/);
    expect(descEl).toHaveTextContent(/fine-dotted with hollow diamond markers/);
  });

  it("ignores baselineCurve when xLabel, yLabel, xUnit, or yUnit differs", () => {
    const base = makeCurve({ xUnit: "s", yUnit: "V" });
    expect(curvesShareAxes(base, makeCurve({ xUnit: "s", yUnit: "V" }))).toBe(
      true,
    );
    expect(curvesShareAxes(base, makeCurve({ xLabel: "Other x" }))).toBe(false);
    expect(curvesShareAxes(base, makeCurve({ yLabel: "Other y" }))).toBe(false);
    expect(curvesShareAxes(base, makeCurve({ xUnit: "ms", yUnit: "V" }))).toBe(
      false,
    );
    expect(curvesShareAxes(base, makeCurve({ xUnit: "s", yUnit: "mV" }))).toBe(
      false,
    );

    const { container } = render(
      <StudyToolChart
        toolId="unit-mismatch-tool"
        curve={base}
        baselineCurve={makeCurve({ xUnit: "s", yUnit: "mV", yMax: 500 })}
      />,
    );
    expect(
      container.querySelector('polyline[data-series="baseline"]'),
    ).toBeNull();
    expect(screen.queryByText(/Pinned baseline/)).toBeNull();
    const svg = screen.getByRole("img", { name: "Synthetic Response Curve" });
    const tickLabels = Array.from(svg.querySelectorAll("text")).map(
      (node) => node.textContent,
    );
    expect(tickLabels).not.toContain("500");
  });
});
