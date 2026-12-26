import { act, fireEvent, render, screen, within } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";
import { downloadTextFile } from "../downloadFile";
import type { StudyToolCurve } from "../studyToolCurves/shared";
import { serializeCurveCsv, StudyToolChart } from "./StudyToolChart";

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
  it("preserves negative scientific notation while neutralizing formula prefixes and quoting multiline cells", () => {
    const csv = serializeCurveCsv({
      tableHeaders: ["label", "value"],
      tableRows: [
        ["small-neg", "-2.98e-8"],
        ["large-neg", "-1.5E+3"],
        ["formula-eq", " =SUM(A1)"],
        ["formula-minus", " -A1"],
        ["cr-formula", "\r=1"],
        ["multiline", "line 1\nline 2"],
      ],
    });

    const expected =
      [
        "label,value",
        "small-neg,-2.98e-8",
        "large-neg,-1.5E+3",
        "formula-eq,' =SUM(A1)",
        "formula-minus,' -A1",
        'cr-formula,"\'\r=1"',
        'multiline,"line 1\nline 2"',
      ].join("\r\n") + "\r\n";

    expect(csv).toBe(expected);
  });
});

describe("StudyToolChart CSV download feedback and live region", () => {
  it("uses a single persistent role=status live region, auto-clears success after 2s, and keeps failure visible", () => {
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

      // Single persistent live region is mounted before any click, with no nested role="status"
      const initialStatuses = within(copyControl).getAllByRole("status");
      expect(initialStatuses).toHaveLength(1);
      const statusRegion = initialStatuses[0];
      expect(statusRegion).toHaveClass("copy-status");
      expect(statusRegion).toHaveAttribute("aria-live", "polite");
      expect(statusRegion).toHaveAttribute("aria-atomic", "true");
      expect(statusRegion).toHaveAttribute("data-state", "idle");
      expect(statusRegion.textContent).toBe("");
      expect(statusRegion.querySelector('[role="status"]')).toBeNull();

      // Successful download announces and auto-clears after 2000ms while keeping the same live region mounted
      act(() => {
        fireEvent.click(downloadBtn);
      });
      expect(clickSpy).toHaveBeenCalledTimes(1);
      expect(statusRegion).toHaveAttribute("data-state", "downloaded");
      expect(statusRegion.textContent).toBe("Downloaded curve CSV");
      expect(within(copyControl).getAllByRole("status")).toHaveLength(1);
      expect(statusRegion.querySelector('[role="status"]')).toBeNull();

      act(() => {
        vi.advanceTimersByTime(1999);
      });
      expect(statusRegion.textContent).toBe("Downloaded curve CSV");

      act(() => {
        vi.advanceTimersByTime(1);
      });
      expect(statusRegion).toHaveAttribute("data-state", "idle");
      expect(statusRegion.textContent).toBe("");
      expect(within(copyControl).getAllByRole("status")).toHaveLength(1);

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
