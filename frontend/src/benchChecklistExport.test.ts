import { afterEach, describe, expect, it, vi } from "vitest";
import {
  buildBenchChecklistMarkdown,
  downloadBenchChecklistMarkdown,
} from "./benchChecklistExport";
import type { BenchProtocol } from "./types";

const protocol: BenchProtocol = {
  id: "micropipette-gravimetric-verification",
  version: "1.2.0",
  title: "Gravimetric verification of a 1000 µL micropipette",
  layer: 1,
  summary: "Check pipette accuracy by weighing delivered water.",
  scenario:
    "You are calibrating a 1000 µL pipette.\nRecord each replicate before you adjust anything.",
  actions: [
    {
      name: "set_temperature",
      label: "Set the water temperature",
      params: [
        {
          name: "celsius",
          label: "Water temperature",
          type: "number",
          min: 15,
          max: 30,
          unit: "°C",
        },
      ],
    },
    {
      name: "record_replicate",
      label: "Record a replicate mass [g]",
      params: [
        {
          name: "mode",
          label: "Weighing mode",
          type: "choice",
          options: [
            { value: "single", label: "Single" },
            { value: "mean", label: "Mean of three" },
          ],
        },
        { name: "stable", label: "Stable reading", type: "boolean" },
      ],
    },
    {
      name: "reset",
      label: "Reset the bench",
      params: [],
    },
  ],
  limitations: ["Not a substitute for a certified calibration service."],
  sources: [
    { source_id: "nist-sp-1053", use: "Gravimetric calibration method" },
  ],
};

describe("buildBenchChecklistMarkdown", () => {
  it("builds a pre-run checklist from public protocol fields only", () => {
    const markdown = buildBenchChecklistMarkdown(protocol);

    expect(markdown).toContain(
      "# Gravimetric verification of a 1000 µL micropipette — Pre-Run Checklist",
    );
    expect(markdown).toContain(
      "- **Protocol ID:** `micropipette-gravimetric-verification`",
    );
    expect(markdown).toContain("- **Protocol version:** 1.2.0");
    expect(markdown).toContain("- **Layer:** 1");
    expect(markdown).toContain(
      "Hidden checkpoints, guided steps and graded consequences are withheld by the server",
    );
    expect(markdown).toContain("## Summary");
    expect(markdown).toContain(
      "Check pipette accuracy by weighing delivered water.",
    );
    expect(markdown).toContain("## Scenario");
    expect(markdown).toContain(
      "You are calibrating a 1000 µL pipette.\nRecord each replicate before you adjust anything.",
    );
    expect(markdown).toContain("## Actions and parameters");
    expect(markdown).toContain(
      "### Set the water temperature (`set_temperature`)",
    );
    expect(markdown).toContain(
      "- `celsius` Water temperature (number, min 15, max 30) °C",
    );
    expect(markdown).toContain(
      "- `mode` Weighing mode (one of: Single, Mean of three)",
    );
    expect(markdown).toContain("- `stable` Stable reading (yes / no)");
    expect(markdown).toContain("- _No parameters._");
    expect(markdown).toContain("## Pre-run checklist");
    expect(markdown).toContain(
      "- [ ] Read the scenario, the summary and the limits of this simulation.",
    );
    expect(markdown).toContain(
      "- [ ] Confirm bench area, PPE and waste path match protocol layer 1.",
    );
    expect(markdown).toContain(
      "- [ ] Set the water temperature — confirm Water temperature",
    );
    expect(markdown).toContain("- [ ] Reset the bench");
    expect(markdown).toContain(
      "- [ ] Note the replay seed and mode used so this run can be reproduced.",
    );
    expect(markdown).toContain("## Limits of this simulation");
    expect(markdown).toContain(
      "- Not a substitute for a certified calibration service.",
    );
    expect(markdown).toContain("## Sources");
    expect(markdown).toContain(
      "- `nist-sp-1053` — Gravimetric calibration method",
    );
    expect(markdown.endsWith("\n")).toBe(true);
  });

  it("escapes markdown control characters and collapses newlines in inline fields", () => {
    const markdown = buildBenchChecklistMarkdown({
      ...protocol,
      title: "Pipette | *strict* [check]",
      summary: "Line one\nLine two",
      limitations: ["Line one\n- [ ] injected item"],
    });

    expect(markdown).toContain(
      "# Pipette \\| \\*strict\\* \\[check\\] — Pre-Run Checklist",
    );
    expect(markdown).toContain("Line one Line two");
    expect(markdown).toContain("- Line one - [ ] injected item");
    expect(markdown).not.toContain("\n- [ ] injected item");
  });

  it("omits hidden run state such as checkpoint results, guidance steps, and debrief text", () => {
    const markdown = buildBenchChecklistMarkdown(protocol);
    expect(markdown).not.toContain("Checkpoint met");
    expect(markdown).not.toContain("## Guidance");
    expect(markdown).not.toContain("## Debrief");
    expect(markdown).not.toContain("rationale");
  });
});

describe("downloadBenchChecklistMarkdown", () => {
  afterEach(() => {
    vi.restoreAllMocks();
  });

  function stubDownloadEnvironment() {
    const createObjectURL = vi.fn(() => "blob:checklist-test");
    vi.spyOn(HTMLAnchorElement.prototype, "click").mockImplementation(() => {});
    Object.defineProperty(URL, "createObjectURL", {
      configurable: true,
      value: createObjectURL,
    });
    Object.defineProperty(URL, "revokeObjectURL", {
      configurable: true,
      value: vi.fn(),
    });
    let capturedAnchor: HTMLAnchorElement | null = null;
    const originalAppend = document.body.append.bind(document.body);
    vi.spyOn(document.body, "append").mockImplementation((...nodes) => {
      for (const node of nodes) {
        if (node instanceof HTMLAnchorElement) capturedAnchor = node;
      }
      originalAppend(...nodes);
    });
    return {
      createObjectURL,
      getAnchor: () => capturedAnchor as HTMLAnchorElement | null,
    };
  }

  it("downloads <protocol-id>-checklist.md as UTF-8 Markdown", () => {
    const { createObjectURL, getAnchor } = stubDownloadEnvironment();
    const markdown = buildBenchChecklistMarkdown(protocol);
    expect(downloadBenchChecklistMarkdown(protocol, markdown)).toBe(true);
    const blob = (createObjectURL.mock.calls[0] as unknown[])[0] as Blob;
    expect(blob.type).toBe("text/markdown;charset=utf-8");
    expect(getAnchor()?.download).toBe(
      "micropipette-gravimetric-verification-checklist.md",
    );
  });

  it("returns false and warns when the browser download fails", () => {
    const warnSpy = vi.spyOn(console, "warn").mockImplementation(() => {});
    Object.defineProperty(URL, "createObjectURL", {
      configurable: true,
      value: vi.fn(() => {
        throw new Error("Blob blocked");
      }),
    });
    expect(downloadBenchChecklistMarkdown(protocol, "# Checklist\n")).toBe(
      false,
    );
    expect(warnSpy).toHaveBeenCalled();
  });
});
