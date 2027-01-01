import {
  act,
  fireEvent,
  render,
  screen,
  waitFor,
  within,
} from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import katex from "katex";
import { afterEach, beforeAll, describe, expect, it, vi } from "vitest";
import { studyTools } from "../studyTools";
import type { StudyToolId } from "../studyToolCatalog";
import {
  clearStudyToolChunkCache,
  getCachedStudyToolChunkForTool,
  loadStudyToolChunkForTool,
} from "../studyTools/categoryLoader";
import type { StudyToolCategoryModule } from "../studyTools/shared";
import type { CourseSummary, DegreeTrack } from "../types";
import { serializeCurveCsv } from "./StudyToolChart";
import { StudyTools } from "./StudyTools";

const CHUNK_REPRESENTATIVE_TOOL_IDS: StudyToolId[] = [
  "dilution",
  "rc",
  "wlc-polymer-force",
  "dlvo-colloid-stability",
  "workspace-overlap",
  "habitat-ledger",
  "reactor-six-factor",
];

function preloadAllStudyToolChunks() {
  return Promise.all(
    CHUNK_REPRESENTATIVE_TOOL_IDS.map((id) => loadStudyToolChunkForTool(id)),
  );
}

const categoryLoaderOverrides = vi.hoisted(() => ({
  nextLoad: null as
    | ((
        toolId: StudyToolId,
        actual: (toolId: StudyToolId) => Promise<StudyToolCategoryModule>,
      ) => Promise<StudyToolCategoryModule>)
    | null,
}));

vi.mock("../studyTools/categoryLoader", async (importOriginal) => {
  const actual =
    await importOriginal<typeof import("../studyTools/categoryLoader")>();
  return {
    ...actual,
    loadStudyToolChunkForTool: (toolId: StudyToolId) => {
      if (categoryLoaderOverrides.nextLoad) {
        return categoryLoaderOverrides.nextLoad(
          toolId,
          actual.loadStudyToolChunkForTool,
        );
      }
      return actual.loadStudyToolChunkForTool(toolId);
    },
  };
});

beforeAll(async () => {
  await Promise.all([import("./MathMarkdown"), preloadAllStudyToolChunks()]);
}, 60_000);

function getResultStatus(): HTMLElement {
  const match = screen
    .getAllByRole("status")
    .find((el) => !el.classList.contains("copy-status"));
  if (!match) throw new Error("Result status region not found");
  return match;
}

describe("study tools", () => {
  it("shows the shortfall when recovered water arrives after a withdrawal", async () => {
    const user = userEvent.setup();
    render(<StudyTools toolId="water-storage-interval" courses={[]} />);
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    expect(
      screen.getByText("Closing stock").nextElementSibling,
    ).toHaveTextContent("2 L");
    const recovery = screen.getByRole("spinbutton", {
      name: "Recovered supply received (L)",
    });
    await user.clear(recovery);
    await user.type(recovery, "0{Enter}");
    expect(
      screen.getByText("Unmet withdrawal").nextElementSibling,
    ).toHaveTextContent("2 L");
    expect(
      screen.getByText("Delivered withdrawal").nextElementSibling,
    ).toHaveTextContent("7 L");
  });

  it("compares storage vs generation and gates inert-task booking on spill, zone timing and custody review", async () => {
    const user = userEvent.setup();
    render(<StudyTools toolId="storage-vs-generation-dispatch" courses={[]} />);
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    expect(
      screen.getByText("Interval 1 spilled energy").nextElementSibling,
    ).toHaveTextContent("5 kWh");
    expect(
      screen.getByText("Interval 2 unmet load").nextElementSibling,
    ).toHaveTextContent("2 kWh");
    expect(
      screen.getByText("Same-zone booking overlap").nextElementSibling,
    ).toHaveTextContent("15 min");
    expect(
      screen.getByText("Bookkeeping release admissible (1=yes, 0=no)")
        .nextElementSibling,
    ).toHaveTextContent("0");
    expect(getResultStatus()).toHaveTextContent(
      "human review has not been recorded",
    );

    // Move existing booking to touch [60, 120) at minute 120 and record acquire -> release -> human review.
    const zoneStart = screen.getByRole("spinbutton", {
      name: "Existing zone booking start (min)",
    });
    await user.clear(zoneStart);
    await user.type(zoneStart, "120");
    const custody = screen.getByRole("combobox", {
      name: "Custody handoff sequence",
    });
    await user.selectOptions(custody, "acquire-release-human-review");
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    expect(
      screen.getByText("Same-zone booking overlap").nextElementSibling,
    ).toHaveTextContent("0 min");
    expect(
      screen.getByText("Bookkeeping release admissible (1=yes, 0=no)")
        .nextElementSibling,
    ).toHaveTextContent("1");
    expect(getResultStatus()).toHaveTextContent(
      "never constitutes physical actuation or safety certification",
    );
  }, 15_000);

  it("shows a workspace conflict and resolves it when bookings touch", async () => {
    const user = userEvent.setup();
    render(<StudyTools toolId="workspace-overlap" courses={[]} />);
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    expect(
      screen.getByText("Same-zone overlap").nextElementSibling,
    ).toHaveTextContent("15 min");
    const start = screen.getByRole("spinbutton", {
      name: "Task B start (min)",
    });
    await user.clear(start);
    await user.type(start, "120{Enter}");
    expect(
      screen.getByText("Same-zone overlap").nextElementSibling,
    ).toHaveTextContent("0 min");
  });
  it("calculates with the keyboard and clears stale results when an input changes", async () => {
    const user = userEvent.setup();
    render(<StudyTools toolId="enzyme" courses={[]} />);
    const substrate = screen.getByRole("spinbutton", {
      name: "Substrate concentration (μM)",
    });
    substrate.focus();
    await user.keyboard("{Enter}");
    expect(screen.getByText("66.6667 μM/min")).toBeInTheDocument();
    await user.clear(substrate);
    expect(screen.queryByText("66.6667 μM/min")).toBeNull();
    await user.type(substrate, "0");
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    expect(screen.getByText("0 μM/min")).toBeInTheDocument();
    await user.click(screen.getByRole("button", { name: "Reset example" }));
    expect(substrate).toHaveValue(10);
    expect(screen.queryByText("0 μM/min")).toBeNull();
  });

  it("calculates the habitat example, resets it, and validates habitat constraints", async () => {
    const user = userEvent.setup();
    render(<StudyTools toolId="habitat-ledger" courses={[]} />);
    const ppfd = screen.getByRole("spinbutton", { name: "PPFD (μmol/m²/s)" });
    expect(ppfd).toHaveValue(200);
    expect(
      screen.getByRole("spinbutton", { name: "Photoperiod (h/day)" }),
    ).toHaveAttribute("max", "24");
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    for (const value of [
      "11.52 mol/m²/day",
      "1.92 kWh/day",
      "3.84 kWh/day",
      "10 L/day",
      "75 %",
      "12 days",
    ])
      expect(screen.getByText(value, { exact: true })).toBeInTheDocument();

    await user.clear(ppfd);
    await user.type(ppfd, "400");
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    expect(screen.getByText("23.04 mol/m²/day")).toBeInTheDocument();
    await user.click(screen.getByRole("button", { name: "Reset example" }));
    expect(ppfd).toHaveValue(200);
    expect(screen.queryByText("23.04 mol/m²/day")).toBeNull();

    const photoperiod = screen.getByRole("spinbutton", {
      name: "Photoperiod (h/day)",
    });
    await user.clear(photoperiod);
    await user.type(photoperiod, "25");
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    expect(screen.getByRole("alert")).toHaveTextContent("must be at most 24");
    await user.click(screen.getByRole("button", { name: "Reset example" }));
    const recovered = screen.getByRole("spinbutton", {
      name: "Recovered water (L/day)",
    });
    await user.clear(recovered);
    await user.type(recovered, "41");
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    expect(screen.getByRole("alert")).toHaveTextContent(
      "Recovered water cannot exceed water demand",
    );
  });

  it("shows an outage energy shortfall while stored energy remains", async () => {
    const user = userEvent.setup();
    render(<StudyTools toolId="habitat-outage" courses={[]} />);
    expect(
      screen.getByRole("link", { name: "Habitat outage budget" }),
    ).toHaveAttribute("aria-current", "page");
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    expect(
      screen.getByText("Unserved energy").nextElementSibling,
    ).toHaveTextContent("0.8 kWh");
    expect(
      screen.getByText("Stored energy remaining").nextElementSibling,
    ).toHaveTextContent("1 kWh");
    const power = screen.getByRole("spinbutton", {
      name: "Backup power limit (kW)",
    });
    await user.clear(power);
    await user.type(power, "0.35{Enter}");
    expect(
      screen.getByText("Unserved energy").nextElementSibling,
    ).toHaveTextContent("0 kWh");
  });

  it("omits endurance at full recovery and links the habitat course", async () => {
    const user = userEvent.setup();
    const courses: CourseSummary[] = [
      {
        id: "agriculture-construction-habitats",
        title: "Agriculture, Construction and Closed-Loop Habitats",
        description: "Audit synthetic habitat ledgers.",
        domain: "Agricultural, construction and habitat systems",
        level: "Year 2",
        maturity: "partial",
        version: "0.1.0",
        lesson_count: 8,
        limitations: ["Partial and unreviewed."],
      },
    ];
    render(<StudyTools toolId="habitat-ledger" courses={courses} />);
    const recovered = screen.getByRole("spinbutton", {
      name: "Recovered water (L/day)",
    });
    await user.clear(recovered);
    await user.type(recovered, "40");
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    expect(screen.getByText("100 %", { exact: true })).toBeInTheDocument();
    expect(screen.queryByText("12 days", { exact: true })).toBeNull();
    expect(
      screen.getByRole("link", {
        name: "Agriculture, Construction and Closed-Loop Habitats",
      }),
    ).toHaveAttribute("href", "#/course/agriculture-construction-habitats");
  });

  it("explains invalid inputs and resets fields when selecting another calculator", async () => {
    const user = userEvent.setup();
    const { rerender } = render(<StudyTools toolId="buffer" courses={[]} />);
    const acid = screen.getByRole("spinbutton", {
      name: "Conjugate-acid concentration (mM)",
    });
    await user.clear(acid);
    await user.type(acid, "0");
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    expect(screen.getByRole("alert")).toHaveTextContent(
      "must be greater than 0",
    );
    rerender(<StudyTools toolId="rc" courses={[]} />);
    expect(screen.queryByRole("alert")).toBeNull();
    expect(
      screen.getByRole("spinbutton", { name: "Resistance (kΩ)" }),
    ).toHaveValue(100);
    expect(
      screen.getByRole("link", { name: "RC charging and discharging" }),
    ).toHaveAttribute("aria-current", "page");
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    expect(screen.getByText("1 s")).toBeInTheDocument();
    expect(screen.getByText("63.2121 %")).toBeInTheDocument();

    const time = screen.getByRole("spinbutton", { name: "Time (s)" });
    await user.clear(time);
    await user.type(time, "0.693147");
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    expect(
      screen.getByRole("heading", {
        name: /^RC charging and discharging$/,
      }),
    ).toBeVisible();
    expect(
      screen.getByText("Initial voltage remaining during discharge")
        .nextElementSibling,
    ).toHaveTextContent("50 %");
    expect(
      screen.getByText("Initial energy remaining during discharge")
        .nextElementSibling,
    ).toHaveTextContent("25 %");
  });

  it("shows characteristic and ensemble RMS diffusion times with units", async () => {
    const user = userEvent.setup();
    render(<StudyTools toolId="diffusion" courses={[]} />);
    const length = screen.getByRole("spinbutton", {
      name: "Diffusion distance (μm)",
    });
    const diffusivity = screen.getByRole("spinbutton", {
      name: "Diffusivity (m²/s)",
    });
    await user.clear(length);
    await user.type(length, "2");
    await user.clear(diffusivity);
    await user.type(diffusivity, "1e-12");
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    for (const [label, value] of [
      ["Characteristic diffusion time", "4 s"],
      ["Time to RMS distance on a line", "2 s"],
      ["Time to RMS distance in a plane", "1 s"],
    ])
      expect(screen.getByText(label).nextElementSibling).toHaveTextContent(
        value,
      );
    expect(
      screen.getByText(/not first-passage or target-arrival/),
    ).toBeVisible();
    expect(screen.getByText(/free-space, isotropic diffusion/)).toBeVisible();
  });
});

describe("materials and chemical engineering tools", () => {
  const course = (id: string, title: string): CourseSummary => ({
    id,
    title,
    description: "Synthetic course fixture.",
    domain: "Engineering",
    level: "Year 2",
    maturity: "partial",
    version: "0.1.0",
    lesson_count: 8,
    limitations: ["Unreviewed."],
  });

  it("calculates diffraction with Enter, links Materials Science and rejects the physical boundary", async () => {
    const user = userEvent.setup();
    render(
      <StudyTools
        toolId="crystal-diffraction"
        courses={[course("materials-science", "Materials Science")]}
      />,
    );
    expect(
      screen.getByRole("spinbutton", {
        name: "Cubic lattice parameter a (nm)",
      }),
    ).toHaveValue(0.4);
    await screen.getByRole("spinbutton", { name: "Wavelength λ (nm)" }).focus();
    await user.keyboard("{Enter}");
    expect(screen.getByText("0.4 nm", { exact: true })).toBeInTheDocument();
    expect(screen.getByText("11.0987 °", { exact: true })).toBeInTheDocument();
    expect(screen.getByText("22.1974 °", { exact: true })).toBeInTheDocument();
    expect(
      screen.getByRole("link", { name: "Materials Science" }),
    ).toHaveAttribute("href", "#/course/materials-science");
    expect(
      screen.getByText(/Cubic, first-order toy model only/),
    ).toHaveTextContent("not phase identification");

    const wavelength = screen.getByRole("spinbutton", {
      name: "Wavelength λ (nm)",
    });
    await user.clear(wavelength);
    await user.type(wavelength, "0.81");
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    expect(screen.getByRole("alert")).toHaveTextContent("cannot exceed 2d");
    expect(screen.queryByText("0.4 nm", { exact: true })).toBeNull();
    await user.click(screen.getByRole("button", { name: "Reset example" }));
    expect(wavelength).toHaveValue(0.154);
    expect(screen.queryByRole("alert")).toBeNull();
  });

  it("shows the complete stream balance, handles zero flow and rejects missing values", async () => {
    const user = userEvent.setup();
    render(
      <StudyTools
        toolId="stream-balance"
        courses={[
          course(
            "chemical-engineering-foundations",
            "Chemical Engineering Foundations",
          ),
        ]}
      />,
    );
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    for (const value of [
      "80 mol/h",
      "40 mol/h",
      "36 mol/h",
      "4 mol/h",
      "0 mol/h",
    ])
      expect(
        screen.getAllByText(value, { exact: true }).length,
      ).toBeGreaterThan(0);
    expect(screen.getByText("B unrecovered")).toBeInTheDocument();
    expect(screen.getByText("A balance closure residual")).toBeInTheDocument();
    expect(
      screen.getByRole("link", { name: "Chemical Engineering Foundations" }),
    ).toHaveAttribute("href", "#/course/chemical-engineering-foundations");

    const feed = screen.getByRole("spinbutton", {
      name: "Total feed flow (mol/h)",
    });
    await user.clear(feed);
    await user.type(feed, "0");
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    expect(screen.getAllByText("0 mol/h", { exact: true })).toHaveLength(6);
    await user.clear(feed);
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    expect(screen.getByRole("alert")).toHaveTextContent("finite number");
    await user.click(screen.getByRole("button", { name: "Reset example" }));
    expect(feed).toHaveValue(100);
  });

  it("requires an independence declaration before showing RSS and resets that declaration", async () => {
    const user = userEvent.setup();
    render(
      <StudyTools
        toolId="tolerance-stack"
        courses={[
          course(
            "materials-engineering-fabrication",
            "Materials Engineering for Fabrication",
          ),
        ]}
      />,
    );
    const model = screen.getByRole("combobox", { name: "RSS variation model" });
    expect(model).toHaveValue("not-declared");
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    expect(screen.getByText("60 mm", { exact: true })).toBeInTheDocument();
    expect(screen.getByText("0.6 mm", { exact: true })).toBeInTheDocument();
    expect(screen.queryByText(/Conditional independent RSS/)).toBeNull();
    expect(getResultStatus()).toHaveTextContent(
      "RSS is omitted because independent variation has not been declared",
    );

    await user.selectOptions(model, "independent");
    expect(screen.queryByText("60 mm", { exact: true })).toBeNull();
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    expect(
      screen.getByText("0.374166 mm", { exact: true }),
    ).toBeInTheDocument();
    expect(getResultStatus()).toHaveTextContent(
      "conditional on the declared independent-variation model",
    );
    expect(
      screen.getByRole("link", {
        name: "Materials Engineering for Fabrication",
      }),
    ).toHaveAttribute("href", "#/course/materials-engineering-fabrication");

    await user.click(screen.getByRole("button", { name: "Reset example" }));
    expect(model).toHaveValue("not-declared");
    expect(screen.queryByText("0.374166 mm", { exact: true })).toBeNull();
    const tolerance = screen.getByRole("spinbutton", {
      name: "Symmetric tolerance 1 (±mm)",
    });
    await user.clear(tolerance);
    await user.type(tolerance, "-0.1");
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    expect(screen.getByRole("alert")).toHaveTextContent("at least 0");
  });

  it("omits unknown/unstable capability indices and shows stable arithmetic with both course links", async () => {
    const user = userEvent.setup();
    render(
      <StudyTools
        toolId="process-capability"
        courses={[
          course(
            "materials-engineering-fabrication",
            "Materials Engineering for Fabrication",
          ),
          course(
            "chemical-process-design-scale-up",
            "Chemical Process Design & Scale-Up",
          ),
        ]}
      />,
    );
    const state = screen.getByRole("combobox", {
      name: "Declared process state",
    });
    expect(state).toHaveValue("unknown");
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    expect(screen.queryByText("Cp (declared stable process)")).toBeNull();
    expect(getResultStatus()).toHaveTextContent(
      "omitted because process stability is unknown",
    );

    await user.selectOptions(state, "unstable");
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    expect(screen.queryByText("Cpk (declared stable process)")).toBeNull();
    expect(getResultStatus()).toHaveTextContent(
      "omitted because the process is declared unstable",
    );

    await user.selectOptions(state, "stable");
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    expect(
      screen.getByText("Cp (declared stable process)"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Cpk (declared stable process)"),
    ).toBeInTheDocument();
    expect(screen.getAllByText("1.66667", { exact: true })).toHaveLength(2);
    expect(getResultStatus()).not.toHaveTextContent("release-approved");
    for (const title of [
      "Materials Engineering for Fabrication",
      "Chemical Process Design & Scale-Up",
    ])
      expect(screen.getByRole("link", { name: title })).toBeVisible();

    const lsl = screen.getByRole("spinbutton", {
      name: "Lower specification limit (LSL)",
    });
    await user.clear(lsl);
    await user.type(lsl, "60");
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    expect(screen.getByRole("alert")).toHaveTextContent("less than USL");
    await user.click(screen.getByRole("button", { name: "Reset example" }));
    expect(state).toHaveValue("unknown");
    expect(lsl).toHaveValue(40);
  });

  it("filters calculators by track category and computes a Wave 4 regenerative calculator", async () => {
    const user = userEvent.setup();
    render(
      <StudyTools
        toolId="wlc-polymer-force"
        courses={[course("biophysics", "Biophysics")]}
      />,
    );
    const filterGroup = screen.getByRole("group", {
      name: "Filter calculators by track",
    });
    expect(filterGroup).toBeInTheDocument();
    const allBtn = screen.getByRole("button", { name: /All tools \(91\)/ });
    expect(allBtn).toHaveAttribute("aria-pressed", "true");

    const regenBtn = screen.getByRole("button", {
      name: /Regenerative & Bioengineering \(22\)/,
    });
    await user.click(regenBtn);
    expect(regenBtn).toHaveAttribute("aria-pressed", "true");
    expect(allBtn).toHaveAttribute("aria-pressed", "false");
    expect(
      screen.getByRole("link", { name: "Worm-like chain (WLC) force" }),
    ).toHaveAttribute("aria-current", "page");
    expect(screen.queryByRole("link", { name: "Dilution" })).toBeNull();

    await user.click(screen.getByRole("button", { name: "Calculate" }));
    expect(
      screen.getByText("Kuhn length b").nextElementSibling,
    ).toHaveTextContent("100 nm");
    expect(screen.getByRole("link", { name: "Biophysics" })).toHaveAttribute(
      "href",
      "#/course/biophysics",
    );

    const nuclearBtn = screen.getByRole("button", {
      name: /Facilities, Energy & Nuclear \(28\)/,
    });
    await user.click(nuclearBtn);
    expect(
      screen.getByRole("link", { name: "Six-factor neutron multiplication" }),
    ).toBeInTheDocument();
    expect(
      screen.getByText(
        /Showing 28 calculators in Facilities, Energy & Nuclear/,
      ),
    ).toBeInTheDocument();
  });

  it("renders an accessible SVG response curve and expandable data table for plotted calculators", async () => {
    const user = userEvent.setup();
    render(
      <StudyTools
        toolId="wlc-polymer-force"
        courses={[course("biophysics", "Biophysics")]}
      />,
    );
    expect(
      screen.queryByRole("img", { name: /Worm-like chain force–extension/i }),
    ).toBeNull();
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    expect(
      screen.getByRole("img", {
        name: "Worm-like chain force–extension curve",
      }),
    ).toBeInTheDocument();
    const summary = screen.getByText("View sampled curve values");
    await user.click(summary);
    expect(
      screen.getByRole("columnheader", { name: "WLC Force (pN)" }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("columnheader", { name: "Linear limit (pN)" }),
    ).toBeInTheDocument();
  });

  it("provides valid KaTeX equationTex for all 91 study tools and renders KaTeX equations cleanly", async () => {
    expect(studyTools).toHaveLength(91);
    for (const tool of studyTools) {
      expect(tool.equationTex.trim().length).toBeGreaterThan(0);
      const html = katex.renderToString(tool.equationTex, {
        displayMode: true,
        throwOnError: true,
        strict: "error",
      });
      expect(html).toContain("katex");
      expect(html).not.toContain("katex-error");
    }

    const { container, rerender } = render(
      <StudyTools toolId="wlc-polymer-force" courses={[]} />,
    );
    await act(() => vi.dynamicImportSettled());
    await waitFor(() =>
      expect(container.querySelector(".tool-equation .katex")).not.toBeNull(),
    );
    expect(
      container.querySelector(".tool-equation .katex-display"),
    ).not.toBeNull();
    expect(container.querySelector(".tool-equation math")).not.toBeNull();
    expect(container.querySelector(".katex-error")).toBeNull();
    const visibleWlc = Array.from(
      container.querySelectorAll(".tool-equation .katex-html"),
    )
      .map((node) => node.textContent)
      .join(" ");
    expect(visibleWlc).not.toContain("\\frac");

    rerender(<StudyTools toolId="reactor-six-factor" courses={[]} />);
    await waitFor(() =>
      expect(
        container.querySelector(".tool-equation .katex-display"),
      ).not.toBeNull(),
    );
    expect(container.querySelector(".katex-error")).toBeNull();
  });

  afterEach(() => {
    categoryLoaderOverrides.nextLoad = null;
    window.location.hash = "";
    vi.useRealTimers();
    vi.restoreAllMocks();
  });

  it("searches study tools by title, description, equation, id and linked courses, composing with track filters", async () => {
    const user = userEvent.setup();
    const { container } = render(
      <StudyTools
        toolId="dilution"
        courses={[
          course("biophysics", "Biophysics"),
          course("analytical-chemistry", "Analytical Chemistry"),
        ]}
      />,
    );

    const searchInput = screen.getByRole("searchbox", {
      name: "Search study tools",
    });
    const searchRegion = container.querySelector(
      'search[aria-label="Search study tools"]',
    );
    expect(searchRegion).not.toBeNull();
    expect(searchRegion?.contains(searchInput)).toBe(true);
    expect(searchInput.id).not.toBe("");
    const searchLabel = searchRegion?.querySelector(
      `label[for="${searchInput.id}"]`,
    );
    expect(searchLabel).toHaveTextContent("Search study tools");

    // Search by linked course title
    await user.type(searchInput, "Biophysics");
    const nav = screen.getByRole("navigation", {
      name: "Scientific calculators",
    });
    expect(
      within(nav).getByRole("link", { name: "Worm-like chain (WLC) force" }),
    ).toBeInTheDocument();
    expect(within(nav).queryByRole("link", { name: "Dilution" })).toBeNull();

    // Compose with track filter button (mismatching track -> graceful empty state)
    await user.click(
      screen.getByRole("button", { name: /Facilities, Energy & Nuclear/ }),
    );
    expect(
      screen.queryByRole("navigation", { name: "Scientific calculators" }),
    ).toBeNull();
    expect(screen.getByText(/No study tools match/)).toBeInTheDocument();

    // Reset track filter and search by equation text
    await user.click(screen.getByRole("button", { name: /All tools/ }));
    await user.clear(searchInput);
    await user.type(searchInput, "C₁V₁");
    expect(screen.getByRole("link", { name: "Dilution" })).toBeInTheDocument();
    expect(
      screen.queryByRole("link", { name: "Worm-like chain (WLC) force" }),
    ).toBeNull();
  });

  it("copies equation LaTeX accessibly without disabling the button and handles repeat clicks, errors and timer cleanup", async () => {
    const writeText = vi.fn().mockResolvedValue(undefined);
    const originalClipboard = navigator.clipboard;
    Object.defineProperty(navigator, "clipboard", {
      configurable: true,
      value: { writeText },
    });
    const dilutionTool = studyTools.find((tool) => tool.id === "dilution")!;

    try {
      const { container } = render(
        <StudyTools toolId="dilution" courses={[]} />,
      );
      const equationBox = container.querySelector(
        ".tool-equation",
      ) as HTMLElement;
      expect(equationBox).not.toBeNull();

      const copyBtn = within(equationBox).getByRole("button", {
        name: "Copy LaTeX",
      });
      expect(copyBtn).toHaveAttribute("type", "button");
      expect(copyBtn).toBeEnabled();

      vi.useFakeTimers();
      await act(async () => {
        fireEvent.click(copyBtn);
      });
      expect(writeText).toHaveBeenCalledWith(dilutionTool.equationTex);
      expect(copyBtn).toBeEnabled();

      const status = equationBox.querySelector(".copy-status") as HTMLElement;
      expect(status).toHaveAttribute("aria-live", "polite");
      expect(status).toHaveAttribute("aria-atomic", "true");
      expect(status.querySelector('[role="status"], [aria-live]')).toBeNull();
      expect(copyBtn.contains(status)).toBe(false);
      expect(status.textContent).toBe("Copied LaTeX");

      // Advance partway, click again -> timer resets and \u00A0 dedup is appended
      act(() => {
        vi.advanceTimersByTime(1200);
      });
      await act(async () => {
        fireEvent.click(copyBtn);
      });
      expect(status.textContent).toBe("Copied LaTeX\u00A0");

      // Should still be visible 1200ms after second click (old timer was cleared)
      act(() => {
        vi.advanceTimersByTime(1200);
      });
      expect(status.textContent).toBe("Copied LaTeX\u00A0");

      // Clears after full 2000ms from second click
      act(() => {
        vi.advanceTimersByTime(900);
      });
      expect(status.textContent).toBe("");
      expect(status).toHaveAttribute("data-state", "idle");

      // Failure path when clipboard rejects
      writeText.mockRejectedValueOnce(new Error("Clipboard denied"));
      await act(async () => {
        fireEvent.click(copyBtn);
      });
      expect(copyBtn).toBeEnabled();
      expect(status.textContent).toBe("Copy failed");
    } finally {
      Object.defineProperty(navigator, "clipboard", {
        configurable: true,
        value: originalClipboard,
      });
    }
  });

  it("initializes validated preset query params, auto-calculates with chart, ignores invalid params, and copies preset links", async () => {
    const writeText = vi.fn().mockResolvedValue(undefined);
    const originalClipboard = navigator.clipboard;
    Object.defineProperty(navigator, "clipboard", {
      configurable: true,
      value: { writeText },
    });

    try {
      // Valid query overrides on a plotted calculator auto-calculate and display the SVG curve
      const { rerender } = render(
        <StudyTools
          toolId="wlc-polymer-force"
          initialQuery="persistenceLength=25&contourLength=1000"
          courses={[]}
        />,
      );
      expect(
        screen.getByRole("spinbutton", { name: "Persistence length Lp (nm)" }),
      ).toHaveValue(25);
      expect(
        screen.getByText("Kuhn length b").nextElementSibling,
      ).toHaveTextContent("50 nm");
      expect(
        screen.getByRole("img", {
          name: "Worm-like chain force–extension curve",
        }),
      ).toBeInTheDocument();

      // Valid control override on tolerance-stack auto-calculates with RSS included
      rerender(
        <StudyTools
          toolId="tolerance-stack"
          initialQuery="variationModel=independent&t1=0.2"
          courses={[]}
        />,
      );
      expect(
        screen.getByRole("combobox", { name: "RSS variation model" }),
      ).toHaveValue("independent");
      expect(
        screen.getByRole("spinbutton", {
          name: "Symmetric tolerance 1 (±mm)",
        }),
      ).toHaveValue(0.2);
      expect(
        screen.getByText(/Conditional independent RSS/),
      ).toBeInTheDocument();

      // Invalid/out-of-bounds query params are ignored and do not auto-calculate
      rerender(
        <StudyTools
          toolId="habitat-ledger"
          initialQuery="photoperiod=99&ppfd=notanumber"
          courses={[]}
        />,
      );
      expect(
        screen.getByRole("spinbutton", { name: "Photoperiod (h/day)" }),
      ).toHaveValue(16);
      expect(screen.queryByText("11.52 mol/m²/day")).toBeNull();

      // Copy preset link copies current inputs as a hash preset URL with accessible live feedback
      const copyBtn = screen.getByRole("button", { name: "Copy preset link" });
      const copyControl = copyBtn.closest(".copy-control") as HTMLElement;
      expect(copyBtn).toHaveAttribute("type", "button");
      expect(copyBtn).toBeEnabled();

      vi.useFakeTimers();
      await act(async () => {
        fireEvent.click(copyBtn);
      });
      expect(writeText).toHaveBeenCalledTimes(1);
      const copiedUrl = writeText.mock.calls[0][0] as string;
      expect(copiedUrl).toContain("#/tools/habitat-ledger?");
      expect(copiedUrl).toContain("ppfd=200");
      expect(copiedUrl).toContain("photoperiod=16");
      expect(copyBtn).toHaveAttribute("data-copied", "");
      const presetStatus = copyControl.querySelector(
        ".copy-status",
      ) as HTMLElement;
      expect(presetStatus).toHaveAttribute("aria-live", "polite");
      expect(presetStatus).toHaveAttribute("aria-atomic", "true");
      expect(
        presetStatus.querySelector('[role="status"], [aria-live]'),
      ).toBeNull();
      expect(presetStatus.textContent).toBe("Copied preset link");

      act(() => {
        vi.advanceTimersByTime(2000);
      });
      expect(presetStatus.textContent).toBe("");
      expect(presetStatus).toHaveAttribute("data-state", "idle");

      writeText.mockRejectedValueOnce(new Error("Denied"));
      await act(async () => {
        fireEvent.click(copyBtn);
      });
      expect(copyBtn).toHaveAttribute("data-failed", "");
      expect(presetStatus.textContent).toBe("Copy failed");
    } finally {
      Object.defineProperty(navigator, "clipboard", {
        configurable: true,
        value: originalClipboard,
      });
    }
  });
  it("allows zero attenuation and rejects a buildup factor at zero optical depth", async () => {
    const user = userEvent.setup();
    render(<StudyTools toolId="multilayer-shield-transmission" courses={[]} />);
    for (const name of [
      "Layer 1 thickness x₁ (cm)",
      "Layer 2 thickness x₂ (cm)",
      "Layer 3 thickness x₃ (cm)",
    ]) {
      const input = await screen.findByRole("spinbutton", { name });
      await user.clear(input);
      await user.type(input, "0");
    }
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    expect(screen.getByRole("alert")).toHaveTextContent(
      "zero total optical depth",
    );
    await user.click(screen.getByRole("button", { name: "Reset example" }));
    const mu = screen.getByRole("spinbutton", {
      name: "Layer 1 linear attenuation μ₁ (cm⁻¹)",
    });
    await user.clear(mu);
    await user.type(mu, "0");
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    expect(screen.queryByRole("alert")).toBeNull();
    expect(
      screen.getByText("Total optical depth τtot").nextElementSibling,
    ).toHaveTextContent("0.92");
  });

  it("filters calculators by degree track via initialTrackId and select control, with Clear track filter and catalog back-link", async () => {
    const user = userEvent.setup();
    const degreeTracks: DegreeTrack[] = [
      {
        id: "track-electrical-computer-engineering",
        title: "Electrical & Computer Engineering",
        goal: "Analyze circuits and signals.",
        non_credential_disclaimer: "Self-study planning track only.",
        foundation_course_ids: [],
        core_course_ids: ["circuits"],
        advanced_or_queued_course_ids: [],
        hands_on_projects: [],
      },
      {
        id: "track-regenerative-medicine-bioengineering",
        title: "Regenerative Medicine & Bioengineering",
        goal: "Cell biology and biophysics.",
        non_credential_disclaimer: "Self-study planning track only.",
        foundation_course_ids: ["cell-biology"],
        core_course_ids: ["biophysics"],
        advanced_or_queued_course_ids: [],
        hands_on_projects: [],
      },
    ];
    const expectedEceCount = studyTools.filter((tool) =>
      tool.courseIds.includes("circuits"),
    ).length;
    const expectedRegenCount = studyTools.filter((tool) =>
      tool.courseIds.some((id) => id === "cell-biology" || id === "biophysics"),
    ).length;

    const { rerender } = render(
      <StudyTools
        courses={[]}
        degreeTracks={degreeTracks}
        initialTrackId="track-electrical-computer-engineering"
      />,
    );

    const trackSelect = screen.getByLabelText("Degree track");
    expect(trackSelect).toHaveValue("track-electrical-computer-engineering");
    expect(
      screen.getByRole("option", { name: "All degree tracks" }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("option", {
        name: `Electrical & Computer Engineering (${expectedEceCount} ${expectedEceCount === 1 ? "tool" : "tools"})`,
      }),
    ).toBeInTheDocument();

    const banner = screen
      .getByText(/Filtered to degree track:/)
      .closest(".track-filter-banner") as HTMLElement;
    expect(banner).toHaveTextContent(
      `Filtered to degree track: Electrical & Computer Engineering (${expectedEceCount} ${expectedEceCount === 1 ? "tool" : "tools"})`,
    );
    expect(
      within(banner).getByRole("link", { name: "View track in catalog" }),
    ).toHaveAttribute(
      "href",
      "#/courses?track=track-electrical-computer-engineering",
    );

    const nav = screen.getByRole("navigation", {
      name: "Scientific calculators",
    });
    expect(
      within(nav).getByRole("link", { name: "RC charging and discharging" }),
    ).toHaveAttribute(
      "href",
      "#/tools/rc?track=track-electrical-computer-engineering",
    );
    expect(within(nav).queryByRole("link", { name: "Dilution" })).toBeNull();

    // Clear track filter restores all tools and moves focus to track select
    await user.click(
      within(banner).getByRole("button", { name: "Clear track filter" }),
    );
    expect(trackSelect).toHaveValue("all");
    expect(trackSelect).toHaveFocus();
    expect(screen.queryByText(/Filtered to degree track:/)).toBeNull();
    expect(
      within(nav).getByRole("link", { name: "Dilution" }),
    ).toBeInTheDocument();

    // Selecting another track via dropdown filters to its tools
    await user.selectOptions(
      trackSelect,
      "track-regenerative-medicine-bioengineering",
    );
    expect(
      screen
        .getByText(/Filtered to degree track:/)
        .closest(".track-filter-banner"),
    ).toHaveTextContent(
      `Filtered to degree track: Regenerative Medicine & Bioengineering (${expectedRegenCount} ${expectedRegenCount === 1 ? "tool" : "tools"})`,
    );
    expect(
      within(nav).getByRole("link", { name: "Worm-like chain (WLC) force" }),
    ).toBeInTheDocument();
    expect(
      within(nav).queryByRole("link", { name: "RC charging and discharging" }),
    ).toBeNull();

    // Updating initialTrackId syncs the filter on hash navigation
    rerender(
      <StudyTools
        courses={[]}
        degreeTracks={degreeTracks}
        initialTrackId="track-regenerative-medicine-bioengineering"
      />,
    );
    expect(trackSelect).toHaveValue(
      "track-regenerative-medicine-bioengineering",
    );
  });

  it("lazy-loads a cold category chunk with heading hierarchy + status role and switches synchronously within the cached category", async () => {
    clearStudyToolChunkCache();
    try {
      const { rerender } = render(
        <StudyTools toolId="dilution" courses={[]} />,
      );
      // Cold category preserves heading hierarchy and announces loading status before Calculate renders
      expect(
        screen.getByRole("heading", { name: "Dilution", level: 2 }),
      ).toBeInTheDocument();
      expect(screen.getByRole("status")).toHaveTextContent(
        /Loading Dilution calculator/,
      );
      expect(screen.queryByRole("button", { name: "Calculate" })).toBeNull();

      // Resolves into the full calculator
      expect(
        await screen.findByRole("button", { name: "Calculate" }),
      ).toBeInTheDocument();

      // Switching to another tool in the same cached category ("foundational") is synchronous with zero flicker
      rerender(<StudyTools toolId="buffer" courses={[]} />);
      expect(
        screen.getByRole("heading", { name: "Buffer pH", level: 2 }),
      ).toBeInTheDocument();
      expect(screen.queryByText(/Loading Buffer pH calculator/)).toBeNull();

      // Opening a facilities-core tool loads only facilities-core, not the reactor or radiation-energy sub-chunks
      rerender(<StudyTools toolId="habitat-ledger" courses={[]} />);
      expect(
        await screen.findByRole("button", { name: "Calculate" }),
      ).toBeInTheDocument();
      expect(getCachedStudyToolChunkForTool("habitat-ledger")).not.toBeNull();
      expect(
        getCachedStudyToolChunkForTool("plasma-lawson-vacuum-conductance"),
      ).toBeNull();

      // Switching to a facilities-radiation-energy tool loads its separate sub-chunk on demand
      rerender(
        <StudyTools toolId="plasma-lawson-vacuum-conductance" courses={[]} />,
      );
      expect(
        await screen.findByRole("button", { name: "Calculate" }),
      ).toBeInTheDocument();
      expect(
        getCachedStudyToolChunkForTool("plasma-lawson-vacuum-conductance"),
      ).not.toBeNull();
    } finally {
      await preloadAllStudyToolChunks();
    }
  });

  it("recovers from chunk load failure with clean alert copy, Reload page + Retry buttons, handles mid-load category switch, and handles missing tool defs", async () => {
    const user = userEvent.setup();
    const consoleError = vi
      .spyOn(console, "error")
      .mockImplementation(() => {});
    clearStudyToolChunkCache();
    try {
      // 1. Chunk load rejection -> clean user-facing alert + Reload page + Retry recovery
      let attempts = 0;
      categoryLoaderOverrides.nextLoad = (id, actual) => {
        attempts += 1;
        if (attempts === 1) {
          return Promise.reject(
            new Error("TypeError: Failed to fetch dynamically imported module"),
          );
        }
        return actual(id);
      };

      const firstRender = render(<StudyTools toolId="dilution" courses={[]} />);
      expect(await screen.findByRole("alert")).toHaveTextContent(
        /Could not load the calculator bundle for this category/,
      );
      expect(screen.getByRole("alert")).not.toHaveTextContent(
        "Failed to fetch dynamically imported module",
      );
      expect(
        screen.getByRole("heading", { name: "Dilution", level: 2 }),
      ).toBeInTheDocument();
      expect(
        screen.getByRole("button", { name: "Reload page" }),
      ).toBeInTheDocument();

      // Clicking Retry invokes loader again and recovers cleanly
      await user.click(screen.getByRole("button", { name: "Retry" }));
      expect(
        await screen.findByRole("button", { name: "Calculate" }),
      ).toBeInTheDocument();
      expect(attempts).toBe(2);
      expect(screen.queryByRole("alert")).toBeNull();
      firstRender.unmount();

      // 2. Mid-load category switch ignores stale rejection from previous category
      clearStudyToolChunkCache();
      let rejectFoundational!: (err: Error) => void;
      const foundationalPromise = new Promise<StudyToolCategoryModule>(
        (_resolve, reject) => {
          rejectFoundational = reject;
        },
      );
      categoryLoaderOverrides.nextLoad = (id, actual) => {
        if (id === "dilution") return foundationalPromise;
        return actual(id);
      };

      const { rerender, unmount } = render(
        <StudyTools toolId="dilution" courses={[]} />,
      );
      expect(screen.getByRole("status")).toHaveTextContent(
        /Loading Dilution calculator/,
      );
      rerender(<StudyTools toolId="wlc-polymer-force" courses={[]} />);
      await act(async () => {
        rejectFoundational(new Error("Stale network timeout"));
        await Promise.resolve();
      });
      expect(
        await screen.findByRole("button", { name: "Calculate" }),
      ).toBeInTheDocument();
      expect(screen.queryByRole("alert")).toBeNull();
      unmount();

      // 3. activeChunkModule loaded without selectedTool -> role="alert" + single console.error using module name (not stuck aria-busy)
      clearStudyToolChunkCache();
      categoryLoaderOverrides.nextLoad = async () => ({
        category: "foundational",
        specs: [],
        calculate: () => [],
        buildCurve: () => null,
      });
      render(<StudyTools toolId="dilution" courses={[]} />);
      const missingAlert = await screen.findByRole("alert");
      expect(missingAlert).toHaveTextContent(/currently unavailable/i);
      expect(
        missingAlert.closest("section.study-calculator"),
      ).not.toHaveAttribute("aria-busy", "true");
      await waitFor(() => {
        expect(consoleError).toHaveBeenCalledTimes(1);
        expect(consoleError).toHaveBeenCalledWith(
          'Study tool "dilution" was not found in loaded chunk "foundationalChemAnalyticalTools".',
        );
      });
    } finally {
      categoryLoaderOverrides.nextLoad = null;
      clearStudyToolChunkCache();
      await preloadAllStudyToolChunks();
    }
  });

  it("serializes curve CSV with RFC-4180 quoting and formula-injection guards while preserving negative numbers", () => {
    const csv = serializeCurveCsv({
      tableHeaders: ['Rate, "net"', "Temp (°C)", "Formula", "Note"],
      tableRows: [
        ["-12.5", "0.005", "=SUM(A1:A2)", "+1+1"],
        ["-A1", "@CMD", "\t=1", "plain"],
      ],
    });
    expect(csv).toBe(
      '"Rate, ""net""",Temp (°C),Formula,Note\r\n' +
        "-12.5,0.005,'=SUM(A1:A2),'+1+1\r\n" +
        "'-A1,'@CMD,'\t=1,plain\r\n",
    );
  });

  it("downloads sampled curve values as <toolId>-curve.csv with deferred URL.revokeObjectURL and accessible status feedback", async () => {
    const user = userEvent.setup();
    const createdBlobs: Blob[] = [];
    const createObjectURL = vi.fn((blob: Blob) => {
      createdBlobs.push(blob);
      return "blob:curve-csv-test";
    });
    const revokeObjectURL = vi.fn();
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

    const clickedLinks: { download: string; href: string }[] = [];
    const clickSpy = vi
      .spyOn(HTMLAnchorElement.prototype, "click")
      .mockImplementation(function (this: HTMLAnchorElement) {
        clickedLinks.push({ download: this.download, href: this.href });
      });

    try {
      render(
        <StudyTools
          toolId="imaging-ct-mri-ultrasound-snr"
          courses={[
            course(
              "biomedical-imaging-medical-physics-diagnostics",
              "Biomedical Imaging & Medical Physics",
            ),
          ]}
        />,
      );
      await user.click(screen.getByRole("button", { name: "Calculate" }));
      expect(
        screen.getByText("CT Hounsfield Unit HU").nextElementSibling,
      ).toHaveTextContent("52.6316 HU");

      const downloadBtn = screen.getByRole("button", {
        name: "Download curve (.csv)",
      });
      expect(downloadBtn).toHaveAttribute("type", "button");
      expect(downloadBtn).toHaveClass("copy-button");
      const copyControl = downloadBtn.closest(".copy-control") as HTMLElement;

      vi.useFakeTimers();
      act(() => {
        fireEvent.click(downloadBtn);
      });

      expect(createObjectURL).toHaveBeenCalledTimes(1);
      expect(createdBlobs[0].type).toBe("text/csv;charset=utf-8");
      expect(clickedLinks).toEqual([
        {
          download: "imaging-ct-mri-ultrasound-snr-curve.csv",
          href: "blob:curve-csv-test",
        },
      ]);
      expect(downloadBtn).toHaveAttribute("data-downloaded", "");
      const csvStatus = copyControl.querySelector(
        ".copy-status",
      ) as HTMLElement;
      expect(csvStatus).toHaveAttribute("aria-live", "polite");
      expect(csvStatus.textContent).toBe("Downloaded curve CSV");

      // Repeat click dedups screen-reader announcement with \u00A0
      act(() => {
        fireEvent.click(downloadBtn);
      });
      expect(csvStatus.textContent).toBe("Downloaded curve CSV\u00A0");

      // Status clears after 2000ms (persistent live region returns to empty/idle), while ObjectURL revocation is deferred until 10,000ms
      act(() => {
        vi.advanceTimersByTime(2000);
      });
      expect(csvStatus.textContent).toBe("");
      expect(csvStatus).toHaveAttribute("data-state", "idle");
      expect(revokeObjectURL).not.toHaveBeenCalled();

      act(() => {
        vi.advanceTimersByTime(8000);
      });
      expect(revokeObjectURL).toHaveBeenCalledWith("blob:curve-csv-test");

      // Failure path when URL.createObjectURL throws
      createObjectURL.mockImplementationOnce(() => {
        throw new Error("Blob blocked");
      });
      act(() => {
        fireEvent.click(downloadBtn);
      });
      expect(downloadBtn).toHaveAttribute("data-failed", "");
      expect(csvStatus.textContent).toBe("Download failed");
      expect(clickSpy).toHaveBeenCalledTimes(2);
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

  it("filters calculators by courseFilter, auto-selects first matching tool, and clears cleanly", async () => {
    const user = userEvent.setup();
    render(
      <StudyTools
        toolId="dilution"
        courseFilter="biophysics"
        courses={[course("biophysics", "Biophysics")]}
      />,
    );

    const banner = screen
      .getByText(/Filtered to course:/)
      .closest(".course-filter-banner") as HTMLElement;
    expect(banner).toHaveTextContent(/Filtered to course: Biophysics/);
    expect(
      within(banner).getByRole("link", { name: "Back to course" }),
    ).toHaveAttribute("href", "#/course/biophysics");

    // Auto-selects the first matching biophysics tool instead of unrelated "dilution"
    expect(
      await screen.findByRole("heading", {
        name: "Worm-like chain (WLC) force",
      }),
    ).toBeInTheDocument();

    const nav = screen.getByRole("navigation", {
      name: "Scientific calculators",
    });
    expect(
      within(nav).getByRole("link", { name: "Worm-like chain (WLC) force" }),
    ).toHaveAttribute("href", "#/tools/wlc-polymer-force?course=biophysics");
    expect(within(nav).queryByRole("link", { name: "Dilution" })).toBeNull();

    // Clearing restores all tools and moves focus to search input
    await user.click(
      within(banner).getByRole("button", { name: "Show all study tools" }),
    );
    expect(screen.queryByText(/Filtered to course:/)).toBeNull();
    expect(
      screen.getByRole("searchbox", { name: "Search study tools" }),
    ).toHaveFocus();
    expect(
      within(nav).getByRole("link", { name: "Dilution" }),
    ).toBeInTheDocument();
  });

  it("ignores unrecognized courseFilter values, preserves active calculator during search/category changes, and preserves tool ID and presets when clearing filters", async () => {
    const user = userEvent.setup();
    const degreeTracks: DegreeTrack[] = [
      {
        id: "track-biophysics",
        title: "Biophysics Track",
        goal: "Quantitative biology.",
        non_credential_disclaimer: "Self-study planning track only.",
        foundation_course_ids: ["biophysics"],
        core_course_ids: [],
        advanced_or_queued_course_ids: [],
        hands_on_projects: [],
      },
    ];

    // 1. Unrecognized courseFilter is ignored (no reflected banner or bogus link)
    const { rerender } = render(
      <StudyTools
        toolId="dilution"
        courseFilter="injected-banner"
        courses={[course("biophysics", "Biophysics")]}
      />,
    );
    expect(screen.queryByText(/Filtered to course:/)).toBeNull();
    expect(screen.queryByText(/injected-banner/)).toBeNull();
    expect(screen.queryByRole("link", { name: "Back to course" })).toBeNull();

    // 2. Typing in search or switching category while courseFilter is active keeps active calculator mounted
    window.location.hash =
      "#/tools/wlc-polymer-force?course=biophysics&track=track-biophysics&persistenceLength=25&contourLength=1000";
    rerender(
      <StudyTools
        toolId="wlc-polymer-force"
        initialQuery="course=biophysics&track=track-biophysics&persistenceLength=25&contourLength=1000"
        courseFilter="biophysics"
        initialTrackId="track-biophysics"
        degreeTracks={degreeTracks}
        courses={[course("biophysics", "Biophysics")]}
      />,
    );
    const lpInput = screen.getByRole("spinbutton", {
      name: "Persistence length Lp (nm)",
    });
    expect(lpInput).toHaveValue(25);
    await user.clear(lpInput);
    await user.type(lpInput, "33");
    await user.click(screen.getByRole("button", { name: "Calculate" }));
    expect(
      screen.getByText("Kuhn length b").nextElementSibling,
    ).toHaveTextContent("66 nm");

    const searchInput = screen.getByRole("searchbox", {
      name: "Search study tools",
    });
    await user.type(searchInput, "Nernst");
    // Calculator stays mounted with custom inputs & result, and !selectedInVisible notice renders
    expect(
      screen.getByRole("heading", {
        name: "Worm-like chain (WLC) force",
        level: 2,
      }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("spinbutton", { name: "Persistence length Lp (nm)" }),
    ).toHaveValue(33);
    expect(
      screen.getByText(/Select a calculator above to switch from/),
    ).toBeInTheDocument();

    await user.clear(searchInput);
    await user.click(
      screen.getByRole("button", { name: /Foundational STEM & Core/ }),
    );
    expect(
      screen.getByRole("spinbutton", { name: "Persistence length Lp (nm)" }),
    ).toHaveValue(33);
    expect(
      screen.getByText(/Select a calculator above to switch from/),
    ).toBeInTheDocument();

    // 3. Clearing ?course= deletes ONLY course while preserving tool ID, track, and preset params
    await user.click(
      screen.getByRole("button", { name: "Show all study tools" }),
    );
    expect(window.location.hash).toBe(
      "#/tools/wlc-polymer-force?track=track-biophysics&persistenceLength=25&contourLength=1000",
    );
    expect(
      screen.getByRole("spinbutton", { name: "Persistence length Lp (nm)" }),
    ).toHaveValue(33);

    // 4. Clearing ?track= deletes ONLY track while preserving tool ID and preset params
    await user.click(
      screen.getByRole("button", { name: "Clear track filter" }),
    );
    expect(window.location.hash).toBe(
      "#/tools/wlc-polymer-force?persistenceLength=25&contourLength=1000",
    );
    expect(
      screen.getByRole("spinbutton", { name: "Persistence length Lp (nm)" }),
    ).toHaveValue(33);
  });

  it("pins a baseline curve and outputs, renders dashed overlay + shared Y-axis + delta table, clears on clear/reset/tool-switch/axis-change, and keeps CSV export intact", async () => {
    const user = userEvent.setup();
    const createdBlobs: Blob[] = [];
    const createObjectURL = vi.fn((blob: Blob) => {
      createdBlobs.push(blob);
      return "blob:pinned-csv-test";
    });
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
      const readBlob = (blob: Blob) =>
        new Promise<string>((resolve, reject) => {
          const reader = new FileReader();
          reader.onload = () => resolve(String(reader.result));
          reader.onerror = () => reject(reader.error);
          reader.readAsText(blob);
        });

      const { container, rerender } = render(
        <StudyTools
          toolId="wlc-polymer-force"
          courses={[course("biophysics", "Biophysics")]}
        />,
      );

      // Pin baseline button is absent until a valid result is calculated
      expect(screen.queryByRole("button", { name: "Pin baseline" })).toBeNull();

      await user.click(
        await screen.findByRole("button", { name: "Calculate" }),
      );
      const pinBtn = screen.getByRole("button", { name: "Pin baseline" });
      expect(pinBtn).toHaveAttribute("type", "button");

      const baselineStatus = container.querySelector(
        "p.baseline-status[aria-live='polite'][aria-atomic='true']",
      ) as HTMLElement;
      expect(baselineStatus).not.toBeNull();
      expect(baselineStatus.textContent).toBe("");

      // Pin baseline -> switches to Update baseline + Clear baseline; announces via polite live region
      await user.click(pinBtn);
      expect(baselineStatus.textContent).toBe("Baseline pinned.");
      expect(
        screen.getByRole("button", { name: "Update baseline" }),
      ).toBeInTheDocument();
      expect(
        screen.getByRole("button", { name: "Clear baseline" }),
      ).toBeInTheDocument();
      expect(container.querySelector(".baseline-compare-table")).toBeNull();
      expect(
        container.querySelectorAll('polyline[data-series="baseline"]'),
      ).toHaveLength(2);

      // Modify persistence length Lp from 50 nm -> 25 nm and recalculate
      const lpInput = screen.getByRole("spinbutton", {
        name: "Persistence length Lp (nm)",
      });
      await user.clear(lpInput);
      await user.type(lpInput, "25");
      // Clear baseline stays available while editing inputs
      expect(
        screen.getByRole("button", { name: "Clear baseline" }),
      ).toBeInTheDocument();

      await user.click(screen.getByRole("button", { name: "Calculate" }));

      // Multi-series baseline overlays use distinct dash patterns + hollow markers
      const baselinePolys = Array.from(
        container.querySelectorAll('polyline[data-series="baseline"]'),
      );
      expect(baselinePolys).toHaveLength(2);
      expect(
        baselinePolys.map((el) => el.getAttribute("stroke-dasharray")),
      ).toEqual(["3 3", "9 3 2 3"]);
      for (const poly of baselinePolys) {
        expect(poly).toHaveAttribute("stroke", "var(--graph-baseline)");
      }

      const legend = screen.getByRole("list", { name: "Plot series" });
      expect(
        within(legend).getByText(/Current \(WLC Marko–Siggia/),
      ).toBeInTheDocument();
      expect(
        within(legend).getByText(/Pinned baseline: WLC Marko–Siggia/),
      ).toBeInTheDocument();
      expect(
        within(legend).getByText(/Pinned baseline: Low-force linear limit/),
      ).toBeInTheDocument();

      const chartSvg = screen.getByRole("img", {
        name: "Worm-like chain force–extension curve",
      });
      const descId = chartSvg.getAttribute("aria-describedby");
      expect(descId).toBeTruthy();
      expect(
        container.querySelector(`#${CSS.escape(descId!)}`),
      ).toHaveTextContent(/Compares current series.*pinned baseline/i);

      // Accessible side-by-side comparison table renders Metric, Pinned baseline, and Current columns
      const compareTable = container.querySelector(
        "table.baseline-compare-table",
      ) as HTMLElement;
      expect(compareTable).not.toBeNull();
      expect(compareTable.querySelector("caption")).toHaveTextContent(
        /Comparison against pinned baseline/i,
      );
      expect(
        within(compareTable).getByRole("columnheader", { name: "Metric" }),
      ).toHaveAttribute("scope", "col");
      expect(
        within(compareTable).getByRole("columnheader", {
          name: "Pinned baseline",
        }),
      ).toHaveAttribute("scope", "col");
      expect(
        within(compareTable).getByRole("columnheader", { name: "Current" }),
      ).toHaveAttribute("scope", "col");
      const kuhnHeader = within(compareTable).getByRole("rowheader", {
        name: "Kuhn length b",
      });
      expect(kuhnHeader).toHaveAttribute("scope", "row");
      const kuhnRow = kuhnHeader.closest("tr")!;
      expect(kuhnRow).toHaveTextContent("100 nm");
      expect(kuhnRow).toHaveTextContent("50 nm");

      // CSV download exports ONLY the active Lp = 25 curve values (not the Lp = 50 baseline)
      await user.click(
        screen.getByRole("button", { name: "Download curve (.csv)" }),
      );
      expect(clickSpy).toHaveBeenCalledTimes(1);
      expect(createdBlobs).toHaveLength(1);
      const activeCsv = await readBlob(createdBlobs[0]);
      expect(activeCsv).toContain("z/Lc,WLC Force (pN),Linear limit (pN)");
      // At Lp = 25 nm (300 K), z/Lc = 0.85 gives WLC Force 1.94 pN and linear limit 0.2112 pN
      // (double the Lp = 50 nm pinned baseline values 0.9701 pN and 0.1056 pN)
      expect(activeCsv).toContain("0.85,1.94,0.2112");
      expect(activeCsv).not.toContain("0.9701");
      expect(activeCsv).not.toContain("0.1056");

      // Update baseline replaces snapshot so delta table clears and announces update
      await user.click(screen.getByRole("button", { name: "Update baseline" }));
      expect(baselineStatus.textContent).toBe("Baseline updated.");
      expect(container.querySelector(".baseline-compare-table")).toBeNull();

      // Clear baseline button clears overlay, announces clear, and restores focus to Pin baseline
      await user.click(screen.getByRole("button", { name: "Clear baseline" }));
      expect(baselineStatus.textContent).toBe("Pinned baseline cleared.");
      expect(
        container.querySelector('polyline[data-series="baseline"]'),
      ).toBeNull();
      const restoredPinBtn = screen.getByRole("button", {
        name: "Pin baseline",
      });
      expect(restoredPinBtn).toHaveFocus();

      // Clear baseline while editing (Pin baseline unmounted) restores focus to Calculate
      await user.click(restoredPinBtn);
      await user.clear(lpInput);
      await user.type(lpInput, "40");
      expect(screen.queryByRole("button", { name: "Pin baseline" })).toBeNull();
      await user.click(screen.getByRole("button", { name: "Clear baseline" }));
      expect(screen.getByRole("button", { name: "Calculate" })).toHaveFocus();

      // Reset example clears pinned baseline
      await user.click(screen.getByRole("button", { name: "Calculate" }));
      await user.click(screen.getByRole("button", { name: "Pin baseline" }));
      expect(
        screen.getByRole("button", { name: "Clear baseline" }),
      ).toBeInTheDocument();
      await user.click(screen.getByRole("button", { name: "Reset example" }));
      expect(
        screen.queryByRole("button", { name: "Clear baseline" }),
      ).toBeNull();

      // Switching active toolId clears pinned baseline
      await user.click(screen.getByRole("button", { name: "Calculate" }));
      await user.click(screen.getByRole("button", { name: "Pin baseline" }));
      expect(
        screen.getByRole("button", { name: "Clear baseline" }),
      ).toBeInTheDocument();
      rerender(<StudyTools toolId="rc" courses={[]} />);
      expect(
        screen.queryByRole("button", { name: "Clear baseline" }),
      ).toBeNull();
      await user.click(
        await screen.findByRole("button", { name: "Calculate" }),
      );
      expect(
        container.querySelector('polyline[data-series="baseline"]'),
      ).toBeNull();
      expect(
        screen.getByRole("button", { name: "Pin baseline" }),
      ).toBeInTheDocument();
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
  }, 15000);

  it("automatically clears pinned baseline when curve axis labels or units change", async () => {
    const user = userEvent.setup();
    clearStudyToolChunkCache();
    try {
      const dynamicAxisTool = studyTools.find(
        (tool) => tool.id === "tolerance-stack",
      )!;
      categoryLoaderOverrides.nextLoad = async () => ({
        category: dynamicAxisTool.category,
        specs: [dynamicAxisTool],
        calculate: (_tool, input) => [
          {
            label: "Selected mode value",
            value: input.variationModel === "independent" ? 2 : 1,
            unit: input.variationModel === "independent" ? "mm²" : "mm",
          },
        ],
        buildCurve: (_tool, input) => ({
          title: "Dynamic Axis Curve",
          caption: "Axis changes with model selection.",
          xLabel: "Step",
          yLabel:
            input.variationModel === "independent"
              ? "Variance (mm²)"
              : "Tolerance (mm)",
          xMin: 0,
          xMax: 10,
          yMin: 0,
          yMax: 10,
          series: [
            {
              label: "Series",
              tone: "primary",
              style: "solid",
              points: [
                { x: 0, y: 0 },
                { x: 10, y: 10 },
              ],
            },
          ],
          markers: [],
          tableHeaders: ["Step", "Value"],
          tableRows: [
            ["0", "0"],
            ["10", "10"],
          ],
        }),
      });

      const { container } = render(
        <StudyTools toolId="tolerance-stack" courses={[]} />,
      );
      await user.click(
        await screen.findByRole("button", { name: "Calculate" }),
      );
      await user.click(screen.getByRole("button", { name: "Pin baseline" }));
      expect(
        screen.getByRole("button", { name: "Clear baseline" }),
      ).toBeInTheDocument();

      // Switch control so yLabel changes ("Tolerance (mm)" -> "Variance (mm²)")
      await user.selectOptions(
        screen.getByRole("combobox", { name: "RSS variation model" }),
        "independent",
      );
      await user.click(screen.getByRole("button", { name: "Calculate" }));

      // Pinned baseline was automatically cleared because axes changed and announced visibly + politely
      expect(
        screen.queryByRole("button", { name: "Clear baseline" }),
      ).toBeNull();
      expect(
        screen.getByRole("button", { name: "Pin baseline" }),
      ).toBeInTheDocument();
      expect(
        container.querySelector('polyline[data-series="baseline"]'),
      ).toBeNull();
      expect(container.querySelector(".baseline-compare-table")).toBeNull();
      const baselineStatus = container.querySelector(
        "p.baseline-status[aria-live='polite'][aria-atomic='true']",
      ) as HTMLElement;
      expect(baselineStatus).toHaveTextContent(
        "Pinned baseline cleared because plot axes changed.",
      );
      expect(baselineStatus).not.toHaveClass("sr-only");
      expect(baselineStatus).toHaveClass("muted", "baseline-pinned-note");

      // Pinning a new baseline returns the live region to sr-only and announces the manual pin
      await user.click(screen.getByRole("button", { name: "Pin baseline" }));
      expect(baselineStatus).toHaveClass("sr-only");
      expect(baselineStatus).not.toHaveClass("baseline-pinned-note");
      expect(baselineStatus).toHaveTextContent("Baseline pinned.");

      // Trigger another axis change -> notice becomes visible again, then clears on next input edit
      await user.selectOptions(
        screen.getByRole("combobox", { name: "RSS variation model" }),
        "not-declared",
      );
      await user.click(screen.getByRole("button", { name: "Calculate" }));
      expect(baselineStatus).toHaveTextContent(
        "Pinned baseline cleared because plot axes changed.",
      );
      expect(baselineStatus).not.toHaveClass("sr-only");

      const firstNumberInput = screen.getAllByRole("spinbutton")[0];
      await user.clear(firstNumberInput);
      await user.type(firstNumberInput, "5");
      expect(baselineStatus).toHaveClass("sr-only");
      expect(baselineStatus).toHaveTextContent("");
    } finally {
      categoryLoaderOverrides.nextLoad = null;
      clearStudyToolChunkCache();
      await preloadAllStudyToolChunks();
    }
  });

  it("provides a skip link to the active calculator, moves focus on toolId switch, and clears zero-match filters with focus recovery", async () => {
    const user = userEvent.setup();
    window.location.hash = "#/tools/dilution";
    const { rerender } = render(<StudyTools toolId="dilution" courses={[]} />);

    const skipLink = screen.getByRole("link", {
      name: "Skip to active calculator",
    });
    expect(skipLink).toHaveAttribute("href", "#active-study-tool");
    const nav = screen.getByRole("navigation", {
      name: "Scientific calculators",
    });
    expect(
      Boolean(
        skipLink.compareDocumentPosition(nav) &
        Node.DOCUMENT_POSITION_FOLLOWING,
      ),
    ).toBe(true);

    const activeHeading = screen.getByRole("heading", {
      name: "Dilution",
      level: 2,
    });
    expect(activeHeading).toHaveAttribute("id", "active-study-tool");
    expect(activeHeading).toHaveAttribute("tabindex", "-1");

    await user.click(skipLink);
    expect(activeHeading).toHaveFocus();
    expect(window.location.hash).toBe("#/tools/dilution");

    // Switching toolId moves focus to the newly selected calculator heading
    rerender(<StudyTools toolId="buffer" courses={[]} />);
    const bufferHeading = screen.getByRole("heading", {
      name: "Buffer pH",
      level: 2,
    });
    expect(bufferHeading).toHaveFocus();

    // Zero-match empty state offers "Clear filters" which resets search + category and focuses search
    const searchInput = screen.getByRole("searchbox", {
      name: "Search study tools",
    });
    await user.click(
      screen.getByRole("button", { name: /Facilities, Energy & Nuclear/ }),
    );
    await user.type(searchInput, "zzz-no-calculator-match");
    expect(screen.getByText(/No study tools match/)).toBeInTheDocument();

    const clearButton = screen.getByRole("button", { name: "Clear filters" });
    await user.click(clearButton);
    expect(searchInput).toHaveValue("");
    expect(searchInput).toHaveFocus();
    expect(screen.getByRole("button", { name: /All tools/ })).toHaveAttribute(
      "aria-pressed",
      "true",
    );
    expect(
      screen.getByRole("navigation", { name: "Scientific calculators" }),
    ).toBeInTheDocument();
  });
});
