import {
  act,
  fireEvent,
  render,
  screen,
  waitFor,
  within,
} from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, describe, expect, it, vi } from "vitest";
import { api, ApiError } from "../api";
import { benchCatalog, benchProtocolsForCourse } from "../benchCatalog";
import type {
  BenchProtocol,
  BenchProtocolSummary,
  BenchRun,
  CourseSummary,
  DegreeTrack,
} from "../types";
import { BenchPractice } from "./BenchPractice";

const sceneMocks = vi.hoisted(() => ({ asepticError: false }));

vi.mock("./PipetteBench3D", () => ({
  default: () => <section aria-label="Mock 3D bench" />,
}));

vi.mock("./AsepticBench3D", () => ({
  default: ({ panels }: { panels: BenchRun["panels"] }) => {
    if (sceneMocks.asepticError) throw new Error("Optional scene load failed");
    return (
      <section aria-label="Mock aseptic 3D bench">
        {panels.map((panel) => panel.title).join(" · ")}
      </section>
    );
  },
}));

const protocol: BenchProtocol = {
  id: "micropipette-gravimetric-verification",
  version: "0.1.0",
  title: "Gravimetric verification of a 1000 µL micropipette",
  layer: 0,
  summary: "Check a pipette by weighing water.",
  scenario: "A pipette is due for its routine check.",
  actions: [
    { name: "fit_tip", label: "Fit a new tip", params: [] },
    {
      name: "set_volume",
      label: "Set pipette volume",
      params: [
        {
          name: "volume_ul",
          label: "Volume",
          type: "number",
          min: 100,
          max: 1000,
          unit: "µL",
        },
      ],
    },
  ],
  limitations: ["Limits are practice values."],
  sources: [{ source_id: "tanaka-2001-water-density", use: "Water density." }],
};

const asepticProtocol: BenchProtocol = {
  ...protocol,
  id: "aseptic-medium-change-with-hidden-contamination",
  title: "Aseptic medium change with hidden contamination",
  actions: [
    { name: "inspect_supplies", label: "Inspect supplies", params: [] },
  ],
};

function run(overrides: Partial<BenchRun> = {}): BenchRun {
  return {
    protocol_id: protocol.id,
    protocol_version: "0.1.0",
    seed: 1,
    mode: "guided",
    finished: false,
    clock_minutes: 0,
    panels: [{ title: "Pipette", rows: [["Tip", "none"]] }],
    log: [],
    guidance: ["Measure the water temperature."],
    debrief: null,
    ...overrides,
  };
}

afterEach(() => {
  sceneMocks.asepticError = false;
  vi.useRealTimers();
  vi.restoreAllMocks();
});

describe("bench practice", () => {
  it("starts a run, sends each action with the full history and shows the debrief", async () => {
    const user = userEvent.setup({ delay: null });
    vi.spyOn(api, "benchProtocols").mockResolvedValue([protocol]);
    vi.spyOn(api, "benchProtocol").mockResolvedValue(protocol);
    const replay = vi
      .spyOn(api, "benchReplay")
      .mockResolvedValueOnce(run())
      .mockResolvedValueOnce(
        run({
          log: [
            {
              index: 0,
              name: "set_volume",
              label: "Set pipette volume",
              params: { volume_ul: 1000 },
              clock_minutes: 0.2,
              events: [{ kind: "warning", text: "Pre-wet the tip.", data: {} }],
            },
          ],
        }),
      )
      .mockResolvedValueOnce(
        run({
          finished: true,
          debrief: {
            checkpoints: [
              {
                id: "replicate-count",
                severity: "critical",
                description: "Record at least 10 readings.",
                rationale: "Few replicates estimate spread poorly.",
                source: { kind: "simulation-typical" },
                met: false,
                detail: "2 readings recorded.",
              },
            ],
            missed: { critical: 1, major: 0, minor: 0 },
            met_count: 0,
            applicable_count: 1,
            all_critical_met: false,
            revealed: ["This pipette had no fault."],
            note: "Formative practice only.",
          },
        }),
      );
    render(<BenchPractice />);
    await user.click(await screen.findByRole("button", { name: "Start run" }));
    expect(
      await screen.findByText("Measure the water temperature."),
    ).toBeInTheDocument();
    await user.selectOptions(
      screen.getByRole("combobox", { name: "Action" }),
      "set_volume",
    );
    await user.type(
      screen.getByRole("spinbutton", { name: "Volume (µL)" }),
      "1000",
    );
    await user.click(screen.getByRole("button", { name: "Do it" }));
    expect(await screen.findByText(/Pre-wet the tip/)).toBeInTheDocument();
    const [, , , actions] = replay.mock.calls[1];
    expect(actions).toEqual([
      { name: "set_volume", params: { volume_ul: 1000 } },
    ]);
    await user.click(screen.getByRole("button", { name: "Do it" }));
    expect(
      await screen.findByRole("heading", { name: "Debrief" }),
    ).toBeInTheDocument();
    expect(screen.getByText("This pipette had no fault.")).toBeInTheDocument();
    expect(screen.getByText("Missed")).toBeInTheDocument();
    expect(replay.mock.calls[2][3]).toHaveLength(2);
  }, 15_000);

  it("refuses an empty number locally and keeps history when the server rejects an action", async () => {
    const user = userEvent.setup();
    vi.spyOn(api, "benchProtocols").mockResolvedValue([protocol]);
    vi.spyOn(api, "benchProtocol").mockResolvedValue(protocol);
    const replay = vi
      .spyOn(api, "benchReplay")
      .mockResolvedValueOnce(run())
      .mockRejectedValueOnce(
        new ApiError("Action 1 (fit_tip): A tip is already fitted", 422),
      );
    render(<BenchPractice protocolId={protocol.id} />);
    await user.click(await screen.findByRole("button", { name: "Start run" }));
    await screen.findByText("Measure the water temperature.");
    await user.selectOptions(
      screen.getByRole("combobox", { name: "Action" }),
      "set_volume",
    );
    await user.click(screen.getByRole("button", { name: "Do it" }));
    expect(screen.getByRole("alert")).toHaveTextContent(
      "Enter a number for volume",
    );
    expect(replay).toHaveBeenCalledTimes(1);
    await user.selectOptions(
      screen.getByRole("combobox", { name: "Action" }),
      "fit_tip",
    );
    await user.click(screen.getByRole("button", { name: "Do it" }));
    await waitFor(() =>
      expect(screen.getByRole("alert")).toHaveTextContent(
        "A tip is already fitted",
      ),
    );
    expect(screen.queryByRole("heading", { name: "Debrief" })).toBeNull();
  });

  it("keeps the active run and draft when a restart fails", async () => {
    const user = userEvent.setup();
    const random = vi.spyOn(Math, "random").mockReturnValue(0.25);
    vi.spyOn(api, "benchProtocols").mockResolvedValue([protocol]);
    vi.spyOn(api, "benchProtocol").mockResolvedValue(protocol);
    const replay = vi
      .spyOn(api, "benchReplay")
      .mockResolvedValueOnce(run({ seed: 500_000_000 }))
      .mockResolvedValueOnce(run({ seed: 500_000_000, clock_minutes: 1 }))
      .mockRejectedValueOnce(new ApiError("Bench unavailable", 503))
      .mockResolvedValueOnce(run({ seed: 500_000_000, clock_minutes: 2 }))
      .mockResolvedValueOnce(run({ seed: 500_000_000 }));
    render(<BenchPractice />);

    await user.click(await screen.findByRole("button", { name: "Start run" }));
    await user.click(await screen.findByRole("button", { name: "Do it" }));
    await screen.findByText("(clock 1.0 min)");
    await user.selectOptions(
      screen.getByRole("combobox", { name: "Action" }),
      "set_volume",
    );
    await user.type(
      screen.getByRole("spinbutton", { name: "Volume (µL)" }),
      "450",
    );

    random.mockReturnValue(0.75);
    await user.click(screen.getByRole("button", { name: "Start a new run" }));
    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Bench unavailable",
    );
    expect(screen.getByText("(clock 1.0 min)")).toBeInTheDocument();
    expect(screen.getByRole("spinbutton", { name: "Volume (µL)" })).toHaveValue(
      450,
    );
    expect(replay).toHaveBeenNthCalledWith(
      3,
      protocol.id,
      1_500_000_000,
      "guided",
      [],
      { signal: expect.any(AbortSignal) },
    );

    await user.click(screen.getByRole("button", { name: "Do it" }));
    await screen.findByText("(clock 2.0 min)");
    expect(replay).toHaveBeenNthCalledWith(
      4,
      protocol.id,
      500_000_000,
      "guided",
      [
        { name: "fit_tip", params: {} },
        { name: "set_volume", params: { volume_ul: 450 } },
      ],
      { signal: expect.any(AbortSignal) },
    );

    random.mockReturnValue(0.25);
    await user.click(screen.getByRole("button", { name: "Start a new run" }));
    await screen.findByText("(clock 0.0 min)");
    expect(screen.getByRole("combobox", { name: "Action" })).toHaveValue(
      "fit_tip",
    );
    expect(screen.queryByRole("spinbutton")).toBeNull();
  });

  it("lazy-loads the aseptic scene only for its protocol and retains duplicate panel rows", async () => {
    const user = userEvent.setup();
    const consoleError = vi
      .spyOn(console, "error")
      .mockImplementation(() => {});
    vi.spyOn(api, "benchProtocols").mockResolvedValue([
      protocol,
      asepticProtocol,
    ]);
    vi.spyOn(api, "benchProtocol").mockImplementation(async (id) =>
      id === asepticProtocol.id ? asepticProtocol : protocol,
    );
    vi.spyOn(api, "benchReplay").mockResolvedValue(
      run({
        protocol_id: asepticProtocol.id,
        panels: [
          { title: "Cabinet", rows: [["Interior", "not disinfected"]] },
          {
            title: "Inside the cabinet",
            rows: [["target culture flask", "work center"]],
          },
          {
            title: "Sterility controls",
            rows: [
              ["7 d", "22 °C"],
              ["7 d", "32 °C"],
            ],
          },
        ],
        log: [
          {
            index: 0,
            name: "inspect_supplies",
            label: "Inspect supplies",
            params: {},
            clock_minutes: 1,
            events: [
              { kind: "readout", text: "Visible labels checked.", data: {} },
            ],
          },
        ],
      }),
    );
    render(<BenchPractice protocolId={asepticProtocol.id} />);
    await user.click(await screen.findByRole("button", { name: "Start run" }));
    expect(
      await screen.findByLabelText("Mock aseptic 3D bench"),
    ).toHaveTextContent("Cabinet · Inside the cabinet · Sterility controls");
    expect(screen.queryByLabelText("Mock 3D bench")).toBeNull();
    expect(screen.getByText("Inside the cabinet")).toBeInTheDocument();
    expect(screen.getByText("work center")).toBeInTheDocument();
    expect(screen.getByText("Visible labels checked.")).toBeInTheDocument();
    expect(screen.getAllByRole("rowheader", { name: "7 d" })).toHaveLength(2);
    expect(screen.getByText("22 °C")).toBeInTheDocument();
    expect(screen.getByText("32 °C")).toBeInTheDocument();
    expect(
      screen.getByRole("heading", { name: "Next action" }),
    ).toBeInTheDocument();
    expect(consoleError.mock.calls.flat().join(" ")).not.toContain("same key");
  });

  it("keeps actions, tables, log and debrief usable when the optional scene fails", async () => {
    const user = userEvent.setup();
    vi.spyOn(console, "error").mockImplementation(() => {});
    sceneMocks.asepticError = true;
    vi.spyOn(api, "benchProtocols").mockResolvedValue([asepticProtocol]);
    vi.spyOn(api, "benchProtocol").mockResolvedValue(asepticProtocol);
    const panels: BenchRun["panels"] = [
      { title: "Cabinet", rows: [["Interior", "not disinfected"]] },
    ];
    const log: BenchRun["log"] = [
      {
        index: 0,
        name: "inspect_supplies",
        label: "Inspect supplies",
        params: {},
        clock_minutes: 1,
        events: [
          { kind: "readout", text: "Visible labels checked.", data: {} },
        ],
      },
    ];
    vi.spyOn(api, "benchReplay")
      .mockResolvedValueOnce(
        run({ protocol_id: asepticProtocol.id, panels, log }),
      )
      .mockResolvedValueOnce(
        run({
          protocol_id: asepticProtocol.id,
          panels,
          log,
          finished: true,
          debrief: {
            checkpoints: [],
            missed: { critical: 0, major: 0, minor: 0 },
            met_count: 0,
            applicable_count: 0,
            all_critical_met: true,
            revealed: ["Debrief remains available."],
            note: "Formative practice only.",
          },
        }),
      );
    render(<BenchPractice protocolId={asepticProtocol.id} />);
    await user.click(await screen.findByRole("button", { name: "Start run" }));
    expect(
      await screen.findByText(/Optional 3D view unavailable/),
    ).toBeInTheDocument();
    expect(screen.getByText("not disinfected")).toBeInTheDocument();
    expect(screen.getByText("Visible labels checked.")).toBeInTheDocument();
    expect(
      screen.getByRole("heading", { name: "Next action" }),
    ).toBeInTheDocument();
    await user.click(screen.getByRole("button", { name: "Do it" }));
    expect(
      await screen.findByRole("heading", { name: "Debrief" }),
    ).toBeInTheDocument();
    expect(screen.getByText("Debrief remains available.")).toBeInTheDocument();
  });

  it("filters bench protocols by domain category when multiple categories are loaded", async () => {
    const user = userEvent.setup();
    vi.spyOn(api, "benchProtocols").mockResolvedValue([
      protocol,
      asepticProtocol,
    ]);
    vi.spyOn(api, "benchProtocol").mockResolvedValue(protocol);
    render(<BenchPractice protocolId={protocol.id} />);
    const group = await screen.findByRole("group", {
      name: "Filter bench protocols by domain",
    });
    expect(group).toBeInTheDocument();
    const cellBtn = screen.getByRole("button", {
      name: /Cell Culture & Stem Cells \(1\)/,
    });
    await user.click(cellBtn);
    expect(cellBtn).toHaveAttribute("aria-pressed", "true");
    expect(
      screen.getByRole("link", {
        name: "Aseptic medium change with hidden contamination",
      }),
    ).toBeInTheDocument();
    expect(
      screen.queryByRole("link", {
        name: "Gravimetric verification of a 1000 µL micropipette",
      }),
    ).toBeNull();
  });

  it("lazy-loads BenchSchematic for hardware and engineering protocols", async () => {
    const user = userEvent.setup();
    const opAmpProtocol: BenchProtocol = {
      ...protocol,
      id: "electronic-bench-power-and-opamp-triage",
      title: "Dual-rail bench PSU bring-up and op-amp amplifier fault triage",
      actions: [
        { name: "enable_power_rails", label: "Enable rails", params: [] },
      ],
    };
    vi.spyOn(api, "benchProtocols").mockResolvedValue([opAmpProtocol]);
    vi.spyOn(api, "benchProtocol").mockResolvedValue(opAmpProtocol);
    vi.spyOn(api, "benchReplay").mockResolvedValue(
      run({
        protocol_id: opAmpProtocol.id,
        panels: [
          {
            title: "Synthetic electronics bench",
            rows: [
              ["Bench PSU current limit", "30 mA (configured)"],
              ["Dual ±12 V rails", "OFF"],
              ["Quiescent current checked", "no"],
              ["DC output offset probed", "no"],
              ["1 kHz test sine (100 mVpk)", "OFF"],
              ["Oscilloscope output probed", "no"],
              ["Decoupling/feedback inspected", "no"],
            ],
          },
        ],
      }),
    );
    render(<BenchPractice protocolId={opAmpProtocol.id} />);
    await user.click(await screen.findByRole("button", { name: "Start run" }));
    expect(
      await screen.findByRole("img", {
        name: "Synthetic electronics bench & oscilloscope schematic",
      }),
    ).toBeInTheDocument();
  });

  it("registers bench protocols in benchCatalog with Wave 7 & Wave 9 cross-track course links", () => {
    expect(benchCatalog.length).toBeGreaterThanOrEqual(27);
    expect(
      benchProtocolsForCourse("analytical-chemistry").map((p) => p.id),
    ).toContain("hplc-van-deemter-and-column-triage");
    expect(benchProtocolsForCourse("gene-therapy").map((p) => p.id)).toContain(
      "ddpcr-vector-titer-and-contamination-triage",
    );
    expect(
      benchProtocolsForCourse("mechanics-of-materials").map((p) => p.id),
    ).toContain("tensile-and-rosette-strain-gauge-triage");
    expect(
      benchProtocolsForCourse("nuclear-thermal-hydraulics-materials").map(
        (p) => p.id,
      ),
    ).toContain("thermal-hydraulics-loop-and-dnb-margin-triage");
    expect(
      benchProtocolsForCourse("feedback-control").map((p) => p.id),
    ).toContain("embedded-pid-and-adc-aliasing-triage");
    expect(benchProtocolsForCourse("nanomedicine").map((p) => p.id)).toContain(
      "dls-nanoparticle-sizing-and-dlvo-triage",
    );
    expect(benchProtocolsForCourse("immunology").map((p) => p.id)).toContain(
      "elisa-standard-curve-and-hook-effect-triage",
    );
    expect(
      benchProtocolsForCourse("construction-engineering").map((p) => p.id),
    ).toContain("concrete-cylinder-compression-and-rebar-qa-triage");
    expect(
      benchProtocolsForCourse("power-systems-lab-energy").map((p) => p.id),
    ).toContain("microgrid-inverter-sync-and-relay-triage");
    expect(
      benchProtocolsForCourse("physical-chemistry").map((p) => p.id),
    ).toContain("enzyme-kinetics-and-uv-vis-unknown-triage");
  });

  it("searches bench protocols by title, summary, id and linked course ID, composing with domain filters", async () => {
    const user = userEvent.setup();
    const hplcProtocol: BenchProtocol = {
      ...protocol,
      id: "hplc-van-deemter-and-column-triage",
      title: "RP-HPLC van Deemter & column fault triage",
      summary: "Diagnose peak tailing and pressure anomalies on an LC column.",
    };
    vi.spyOn(api, "benchProtocols").mockResolvedValue([
      protocol,
      asepticProtocol,
      hplcProtocol,
    ]);
    vi.spyOn(api, "benchProtocol").mockResolvedValue(protocol);
    const { container } = render(<BenchPractice protocolId={protocol.id} />);

    const searchInput = await screen.findByRole("searchbox", {
      name: "Search bench protocols",
    });
    const searchRegion = container.querySelector(
      'search[aria-label="Search bench protocols"]',
    );
    expect(searchRegion).not.toBeNull();
    expect(searchRegion?.contains(searchInput)).toBe(true);
    expect(searchInput.id).not.toBe("");
    const searchLabel = searchRegion?.querySelector(
      `label[for="${searchInput.id}"]`,
    );
    expect(searchLabel).toHaveTextContent("Search bench protocols");

    // Filter by linked course ID ("analytical-chemistry" links pipette + HPLC)
    await user.type(searchInput, "analytical-chemistry");
    const nav = screen.getByRole("navigation", { name: "Bench protocols" });
    expect(
      within(nav).getByRole("link", { name: protocol.title }),
    ).toBeInTheDocument();
    expect(
      within(nav).getByRole("link", { name: hplcProtocol.title }),
    ).toBeInTheDocument();
    expect(
      within(nav).queryByRole("link", { name: asepticProtocol.title }),
    ).toBeNull();

    // Compose with domain filter button
    await user.click(
      screen.getByRole("button", { name: /Wet-Lab & Biosafety/ }),
    );
    expect(
      within(nav).getByRole("link", { name: protocol.title }),
    ).toBeInTheDocument();
    expect(
      within(nav).queryByRole("link", { name: hplcProtocol.title }),
    ).toBeNull();

    // Filter by summary keyword after resetting category
    await user.click(screen.getByRole("button", { name: /All protocols/ }));
    await user.clear(searchInput);
    await user.type(searchInput, "peak tailing");
    expect(
      screen.getByRole("link", { name: hplcProtocol.title }),
    ).toBeInTheDocument();
    expect(screen.queryByRole("link", { name: protocol.title })).toBeNull();

    // Empty state for zero matches
    await user.clear(searchInput);
    await user.type(searchInput, "zzz-no-match-protocol");
    expect(
      screen.queryByRole("navigation", { name: "Bench protocols" }),
    ).toBeNull();
    expect(screen.getByRole("status")).toHaveTextContent(
      /No bench protocols match/,
    );
  });

  it("replays a valid integer seed, rejects invalid seeds, and copies the active public seed accessibly", async () => {
    const user = userEvent.setup();
    const writeText = vi.fn().mockResolvedValue(undefined);
    const originalClipboard = navigator.clipboard;
    Object.defineProperty(navigator, "clipboard", {
      configurable: true,
      value: { writeText },
    });

    try {
      vi.spyOn(api, "benchProtocols").mockResolvedValue([protocol]);
      vi.spyOn(api, "benchProtocol").mockResolvedValue(protocol);
      const replay = vi
        .spyOn(api, "benchReplay")
        .mockResolvedValueOnce(run({ seed: 4242 }))
        .mockResolvedValueOnce(run({ seed: 5150 }));

      render(<BenchPractice protocolId={protocol.id} />);
      const seedField = await screen.findByLabelText("Replay seed (optional)");
      const startBtn = screen.getByRole("button", { name: "Start run" });

      // Negative seed rejected with alert
      await user.type(seedField, "-7");
      await user.click(startBtn);
      expect(screen.getByRole("alert")).toHaveTextContent(
        /non-negative whole number/i,
      );
      expect(replay).not.toHaveBeenCalled();

      // Non-integer seed rejected with alert
      await user.clear(seedField);
      await user.type(seedField, "3.14");
      await user.click(startBtn);
      expect(screen.getByRole("alert")).toHaveTextContent(
        /non-negative whole number/i,
      );
      expect(replay).not.toHaveBeenCalled();

      // Valid integer seed starts deterministic run
      await user.clear(seedField);
      await user.type(seedField, "4242");
      await user.click(startBtn);
      await waitFor(() =>
        expect(replay).toHaveBeenCalledWith(protocol.id, 4242, "guided", [], {
          signal: expect.any(AbortSignal),
        }),
      );

      expect(screen.getByText("4242")).toBeInTheDocument();
      expect(screen.getByText(/Seed:/)).toBeInTheDocument();

      const copyBtn = screen.getByRole("button", { name: "Copy seed" });
      expect(copyBtn).toHaveAttribute("type", "button");
      expect(copyBtn).toBeEnabled();

      await user.click(copyBtn);
      expect(writeText).toHaveBeenCalledWith("4242");
      expect(copyBtn).toBeEnabled();

      const status = screen.getByRole("status");
      expect(status).not.toHaveAttribute("aria-live");
      expect(copyBtn.contains(status)).toBe(false);
      expect(status.textContent).toBe("Copied seed");

      // Repeat click appends \u00A0 for VoiceOver announcement dedup
      await user.click(copyBtn);
      expect(status.textContent).toBe("Copied seed\u00A0");

      // Failure path when clipboard rejects
      writeText.mockRejectedValueOnce(new Error("Permission denied"));
      await user.click(copyBtn);
      expect(copyBtn).toBeEnabled();
      expect(status.textContent).toBe("Copy failed");

      // Starting a second run with a different seed while "Copied seed" is visible clears status immediately
      await user.click(copyBtn);
      expect(status.textContent).toBe("Copied seed");
      await user.clear(seedField);
      await user.type(seedField, "5150");
      await user.click(screen.getByRole("button", { name: "Start a new run" }));
      await waitFor(() =>
        expect(replay).toHaveBeenCalledWith(protocol.id, 5150, "guided", [], {
          signal: expect.any(AbortSignal),
        }),
      );
      expect(screen.getByText("5150")).toBeInTheDocument();
      expect(status.textContent).toBe("");
    } finally {
      Object.defineProperty(navigator, "clipboard", {
        configurable: true,
        value: originalClipboard,
      });
    }
  });

  it("clears the Copy seed status after 2000 ms and handles missing clipboard API", async () => {
    const originalClipboard = navigator.clipboard;
    Object.defineProperty(navigator, "clipboard", {
      configurable: true,
      value: undefined,
    });
    try {
      vi.spyOn(api, "benchProtocols").mockResolvedValue([protocol]);
      vi.spyOn(api, "benchProtocol").mockResolvedValue(protocol);
      vi.spyOn(api, "benchReplay").mockResolvedValueOnce(run({ seed: 99 }));

      render(<BenchPractice protocolId={protocol.id} />);
      const startBtn = await screen.findByRole("button", { name: "Start run" });
      fireEvent.click(startBtn);
      const copyBtn = await screen.findByRole("button", { name: "Copy seed" });
      const copyControl = copyBtn.closest(".copy-control") as HTMLElement;

      vi.useFakeTimers();
      await act(async () => {
        fireEvent.click(copyBtn);
      });
      const status = within(copyControl).getByRole("status");
      expect(status.textContent).toBe("Copy failed");

      act(() => {
        vi.advanceTimersByTime(2000);
      });
      expect(status.textContent).toBe("");
    } finally {
      Object.defineProperty(navigator, "clipboard", {
        configurable: true,
        value: originalClipboard,
      });
    }
  });

  it("pre-populates valid replay query params, ignores invalid ones, and copies a replay link", async () => {
    const user = userEvent.setup();
    const writeText = vi.fn().mockResolvedValue(undefined);
    const originalClipboard = navigator.clipboard;
    Object.defineProperty(navigator, "clipboard", {
      configurable: true,
      value: { writeText },
    });

    try {
      vi.spyOn(api, "benchProtocols").mockResolvedValue([protocol]);
      vi.spyOn(api, "benchProtocol").mockResolvedValue(protocol);
      const replay = vi
        .spyOn(api, "benchReplay")
        .mockResolvedValueOnce(run({ seed: 777, mode: "practice" }));

      const { rerender } = render(
        <BenchPractice
          protocolId={protocol.id}
          initialQuery="seed=777&mode=practice"
        />,
      );
      expect(
        await screen.findByLabelText("Replay seed (optional)"),
      ).toHaveValue("777");
      expect(screen.getByRole("combobox", { name: "Mode" })).toHaveValue(
        "practice",
      );

      await user.click(screen.getByRole("button", { name: "Start run" }));
      await waitFor(() =>
        expect(replay).toHaveBeenCalledWith(protocol.id, 777, "practice", [], {
          signal: expect.any(AbortSignal),
        }),
      );

      const copyLinkBtn = screen.getByRole("button", {
        name: "Copy replay link",
      });
      const copyControl = copyLinkBtn.closest(".copy-control") as HTMLElement;
      await user.click(copyLinkBtn);
      expect(writeText).toHaveBeenCalledWith(
        `${window.location.origin}${window.location.pathname}#/bench/${encodeURIComponent(protocol.id)}?seed=777&mode=practice`,
      );
      const replayStatus = copyControl.querySelector(
        ".copy-status",
      ) as HTMLElement;
      expect(replayStatus).toHaveAttribute("aria-live", "polite");
      expect(replayStatus).toHaveAttribute("aria-atomic", "true");
      expect(
        replayStatus.querySelector('[role="status"], [aria-live]'),
      ).toBeNull();
      expect(replayStatus.textContent).toBe("Copied replay link");

      // Invalid seed and mode fall back gracefully to blank seed + guided mode
      rerender(
        <BenchPractice
          protocolId={protocol.id}
          initialQuery="seed=999999999999&mode=unknown"
        />,
      );
      expect(
        await screen.findByLabelText("Replay seed (optional)"),
      ).toHaveValue("");
      expect(screen.getByRole("combobox", { name: "Mode" })).toHaveValue(
        "guided",
      );
    } finally {
      Object.defineProperty(navigator, "clipboard", {
        configurable: true,
        value: originalClipboard,
      });
    }
  });

  it("exports completed bench debriefs as Markdown to clipboard and JSON blob download", async () => {
    const user = userEvent.setup();
    const writeText = vi.fn().mockResolvedValue(undefined);
    const originalClipboard = navigator.clipboard;
    Object.defineProperty(navigator, "clipboard", {
      configurable: true,
      value: { writeText },
    });

    const createObjectURL = vi.fn().mockReturnValue("blob:mock-debrief");
    const revokeObjectURL = vi.fn();
    const originalCreateObjectURL = URL.createObjectURL;
    const originalRevokeObjectURL = URL.revokeObjectURL;
    URL.createObjectURL = createObjectURL;
    URL.revokeObjectURL = revokeObjectURL;
    const anchorClick = vi
      .spyOn(HTMLAnchorElement.prototype, "click")
      .mockImplementation(() => {});

    try {
      vi.spyOn(api, "benchProtocols").mockResolvedValue([protocol]);
      vi.spyOn(api, "benchProtocol").mockResolvedValue(protocol);
      vi.spyOn(api, "benchReplay").mockResolvedValueOnce(
        run({
          seed: 31415,
          mode: "practice",
          finished: true,
          clock_minutes: 4.5,
          log: [
            {
              index: 0,
              name: "fit_tip",
              label: "Fit a new tip",
              params: {},
              clock_minutes: 0.5,
              events: [{ kind: "info", text: "Tip fitted cleanly.", data: {} }],
            },
          ],
          debrief: {
            checkpoints: [
              {
                id: "replicate-count",
                severity: "critical",
                description: "Record at least 10 readings.",
                rationale: "Few replicates estimate spread poorly.",
                source: { kind: "simulation-typical" },
                met: false,
                detail: "2 readings recorded.",
              },
            ],
            missed: { critical: 1, major: 0, minor: 0 },
            met_count: 0,
            applicable_count: 1,
            all_critical_met: false,
            revealed: ["Hidden seal leak of 2%."],
            note: "Formative practice only.",
          },
        }),
      );

      render(<BenchPractice protocolId={protocol.id} />);
      await user.click(
        await screen.findByRole("button", { name: "Start run" }),
      );
      await screen.findByRole("heading", { name: "Debrief" });

      // Copy Markdown debrief
      const copyMdBtn = screen.getByRole("button", {
        name: "Copy debrief (Markdown)",
      });
      const copyControl = copyMdBtn.closest(".copy-control") as HTMLElement;
      await user.click(copyMdBtn);
      expect(writeText).toHaveBeenCalledTimes(1);
      const md = writeText.mock.calls[0][0] as string;
      expect(md).toContain(protocol.title);
      expect(md).toContain(protocol.id);
      expect(md).toContain("31415");
      expect(md).toContain("practice");
      expect(md).toContain("4.5 min");
      expect(md).toContain("Formative practice only");
      expect(md).toContain(
        "| Record at least 10 readings. | critical | Missed |",
      );
      expect(md).toContain("Hidden seal leak of 2%.");
      expect(md).toContain("Fit a new tip");
      const debriefStatus = copyControl.querySelector(
        ".copy-status",
      ) as HTMLElement;
      expect(debriefStatus).toHaveAttribute("aria-live", "polite");
      expect(debriefStatus).toHaveAttribute("aria-atomic", "true");
      expect(
        debriefStatus.querySelector('[role="status"], [aria-live]'),
      ).toBeNull();
      expect(debriefStatus.textContent).toBe("Copied debrief");

      // Download JSON debrief
      let capturedDownload = "";
      const originalAppend = document.body.append.bind(document.body);
      const appendSpy = vi
        .spyOn(document.body, "append")
        .mockImplementation((...nodes) => {
          for (const node of nodes) {
            if (node instanceof HTMLAnchorElement) {
              capturedDownload = node.download;
            }
          }
          return originalAppend(...nodes);
        });

      const downloadBtn = screen.getByRole("button", {
        name: "Download debrief (.json)",
      });
      const downloadControl = downloadBtn.closest(
        ".copy-control",
      ) as HTMLElement;
      expect(downloadControl).not.toBeNull();
      const downloadStatus = downloadControl.querySelector(
        ".copy-status",
      ) as HTMLElement;
      expect(downloadStatus).toHaveAttribute("aria-live", "polite");
      expect(downloadStatus).toHaveAttribute("aria-atomic", "true");
      expect(downloadStatus).toHaveAttribute("data-state", "idle");

      vi.useFakeTimers();
      act(() => {
        fireEvent.click(downloadBtn);
      });
      expect(createObjectURL).toHaveBeenCalledTimes(1);
      const blob = createObjectURL.mock.calls[0][0] as Blob;
      expect(blob).toBeInstanceOf(Blob);
      expect(blob.type).toContain("application/json");
      expect(capturedDownload).toBe(`${protocol.id}-seed-31415-debrief.json`);
      expect(anchorClick).toHaveBeenCalledTimes(1);
      expect(downloadBtn).toHaveAttribute("data-downloaded", "");
      expect(downloadStatus).toHaveAttribute("data-state", "downloaded");
      expect(downloadStatus.textContent).toBe("Downloaded debrief JSON.");
      expect(revokeObjectURL).not.toHaveBeenCalled();

      // Repeat click appends \u00A0 for VoiceOver live-region dedup
      act(() => {
        fireEvent.click(downloadBtn);
      });
      expect(downloadStatus.textContent).toBe("Downloaded debrief JSON.\u00A0");

      // Failure path when URL.createObjectURL throws announces Download failed
      const warnSpy = vi.spyOn(console, "warn").mockImplementation(() => {});
      createObjectURL.mockImplementationOnce(() => {
        throw new Error("Blob blocked");
      });
      act(() => {
        fireEvent.click(downloadBtn);
      });
      expect(downloadBtn).toHaveAttribute("data-failed", "");
      expect(downloadStatus).toHaveAttribute("data-state", "failed");
      expect(downloadStatus.textContent).toBe("Download failed");
      warnSpy.mockRestore();

      act(() => {
        vi.advanceTimersByTime(10_000);
      });
      expect(revokeObjectURL).toHaveBeenCalledWith("blob:mock-debrief");
      vi.useRealTimers();
      const jsonText = await new Promise<string>((resolve, reject) => {
        const reader = new FileReader();
        reader.onload = () => resolve(String(reader.result));
        reader.onerror = () => reject(reader.error);
        reader.readAsText(blob);
      });
      const parsed = JSON.parse(jsonText);
      expect(parsed.protocol.id).toBe(protocol.id);
      expect(parsed.run.seed).toBe(31415);
      expect(parsed.run.mode).toBe("practice");
      expect(parsed.debrief.revealed).toEqual(["Hidden seal leak of 2%."]);
      expect(parsed.disclaimer).toMatch(/Formative practice only/);
      appendSpy.mockRestore();
    } finally {
      vi.useRealTimers();
      Object.defineProperty(navigator, "clipboard", {
        configurable: true,
        value: originalClipboard,
      });
      URL.createObjectURL = originalCreateObjectURL;
      URL.revokeObjectURL = originalRevokeObjectURL;
    }
  });

  it("filters bench protocols by degree track via initialTrackId and select control without colliding with replay query params", async () => {
    const user = userEvent.setup();
    const opAmpProtocol: BenchProtocol = {
      ...protocol,
      id: "electronic-bench-power-and-opamp-triage",
      title: "Dual-rail bench PSU bring-up and op-amp amplifier fault triage",
      actions: [
        { name: "enable_power_rails", label: "Enable rails", params: [] },
      ],
    };
    const degreeTracks: DegreeTrack[] = [
      {
        id: "track-electrical-computer-engineering",
        title: "Electrical & Computer Engineering",
        goal: "Analyze circuits and analog benches.",
        non_credential_disclaimer: "Self-study planning track only.",
        foundation_course_ids: [],
        core_course_ids: ["circuits-1"],
        advanced_or_queued_course_ids: [],
        hands_on_projects: [],
      },
      {
        id: "track-regenerative-medicine-bioengineering",
        title: "Regenerative Medicine & Bioengineering",
        goal: "Cell culture and biosafety workflows.",
        non_credential_disclaimer: "Self-study planning track only.",
        foundation_course_ids: ["cell-culture-practice"],
        core_course_ids: [],
        advanced_or_queued_course_ids: [],
        hands_on_projects: [],
      },
    ];

    vi.spyOn(api, "benchProtocols").mockResolvedValue([
      protocol,
      asepticProtocol,
      opAmpProtocol,
    ]);
    vi.spyOn(api, "benchProtocol").mockImplementation(async (id) => {
      if (id === opAmpProtocol.id) return opAmpProtocol;
      if (id === asepticProtocol.id) return asepticProtocol;
      return protocol;
    });

    render(
      <BenchPractice
        protocolId={opAmpProtocol.id}
        initialQuery="seed=5150&mode=practice&track=track-electrical-computer-engineering"
        degreeTracks={degreeTracks}
        initialTrackId="track-electrical-computer-engineering"
      />,
    );

    const trackSelect = await screen.findByLabelText("Degree track");
    expect(trackSelect).toHaveValue("track-electrical-computer-engineering");
    expect(
      screen.getByRole("option", { name: "All degree tracks" }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("option", {
        name: "Electrical & Computer Engineering (1 bench lab)",
      }),
    ).toBeInTheDocument();

    const banner = screen
      .getByText(/Filtered to degree track:/)
      .closest(".track-filter-banner") as HTMLElement;
    expect(banner).toHaveTextContent(
      "Filtered to degree track: Electrical & Computer Engineering (1 bench lab)",
    );
    expect(
      within(banner).getByRole("link", { name: "View track in catalog" }),
    ).toHaveAttribute(
      "href",
      "#/courses?track=track-electrical-computer-engineering",
    );

    // Replay seed & mode remain intact alongside ?track=
    expect(await screen.findByLabelText("Replay seed (optional)")).toHaveValue(
      "5150",
    );
    expect(screen.getByRole("combobox", { name: "Mode" })).toHaveValue(
      "practice",
    );

    const nav = screen.getByRole("navigation", { name: "Bench protocols" });
    expect(
      within(nav).getByRole("link", { name: opAmpProtocol.title }),
    ).toHaveAttribute(
      "href",
      "#/bench/electronic-bench-power-and-opamp-triage?track=track-electrical-computer-engineering",
    );
    expect(
      within(nav).queryByRole("link", { name: asepticProtocol.title }),
    ).toBeNull();

    // Clear track filter restores all protocols and moves focus to track select
    await user.click(
      within(banner).getByRole("button", { name: "Clear track filter" }),
    );
    expect(trackSelect).toHaveValue("all");
    expect(trackSelect).toHaveFocus();
    expect(screen.queryByText(/Filtered to degree track:/)).toBeNull();
    expect(
      within(nav).getByRole("link", { name: asepticProtocol.title }),
    ).toBeInTheDocument();

    // Select regenerative track from dropdown
    await user.selectOptions(
      trackSelect,
      "track-regenerative-medicine-bioengineering",
    );
    expect(
      within(nav).getByRole("link", { name: asepticProtocol.title }),
    ).toBeInTheDocument();
    expect(
      within(nav).queryByRole("link", { name: opAmpProtocol.title }),
    ).toBeNull();
  });

  it("filters bench protocols by courseFilter, searches by course title, and links Related courses", async () => {
    const user = userEvent.setup();
    const hplcProtocol: BenchProtocol = {
      ...protocol,
      id: "hplc-van-deemter-and-column-triage",
      title: "RP-HPLC Van Deemter efficiency & column/detector triage",
      summary: "Diagnose peak tailing and column anomalies.",
    };
    const sampleCourses: CourseSummary[] = [
      {
        id: "analytical-chemistry",
        title: "Analytical Chemistry & Instrumental Methods",
        description: "Quantitative chemical analysis.",
        domain: "Chemistry",
        level: "Year 2",
        maturity: "partial",
        version: "0.1.0",
        lesson_count: 10,
        limitations: [],
      },
      {
        id: "cell-culture-practice",
        title: "Aseptic Cell Culture Practice",
        description: "Core cell culture workflows.",
        domain: "Life sciences",
        level: "Year 2",
        maturity: "partial",
        version: "0.1.0",
        lesson_count: 8,
        limitations: [],
      },
    ];

    vi.spyOn(api, "benchProtocols").mockResolvedValue([
      protocol,
      asepticProtocol,
      hplcProtocol,
    ]);
    vi.spyOn(api, "benchProtocol").mockImplementation(async (id) => {
      if (id === hplcProtocol.id) return hplcProtocol;
      if (id === asepticProtocol.id) return asepticProtocol;
      return protocol;
    });

    render(
      <BenchPractice
        protocolId={asepticProtocol.id}
        courseFilter="analytical-chemistry"
        courses={sampleCourses}
      />,
    );

    const banner = (await screen.findByText(/Filtered to course:/)).closest(
      ".course-filter-banner",
    ) as HTMLElement;
    expect(banner).toHaveTextContent(
      "Filtered to course: Analytical Chemistry & Instrumental Methods (2 bench labs)",
    );
    expect(
      within(banner).getByRole("link", { name: "Back to course" }),
    ).toHaveAttribute("href", "#/course/analytical-chemistry");

    // Auto-selects first matching protocol (protocol) and shows Related courses links
    expect(
      await screen.findByRole("heading", { name: protocol.title }),
    ).toBeInTheDocument();
    const relatedSection = screen
      .getByRole("heading", { name: "Related courses" })
      .closest("section")!;
    expect(
      within(relatedSection).getByRole("link", {
        name: "Analytical Chemistry & Instrumental Methods",
      }),
    ).toHaveAttribute("href", "#/course/analytical-chemistry");

    const nav = screen.getByRole("navigation", { name: "Bench protocols" });
    expect(
      within(nav).getByRole("link", { name: protocol.title }),
    ).toHaveAttribute(
      "href",
      `#/bench/${encodeURIComponent(protocol.id)}?course=analytical-chemistry`,
    );
    expect(
      within(nav).queryByRole("link", { name: asepticProtocol.title }),
    ).toBeNull();

    // Clear course filter, restore focus to search input, and search by related course title ("Aseptic Cell Culture")
    await user.click(
      within(banner).getByRole("button", { name: "Show all bench labs" }),
    );
    expect(screen.queryByText(/Filtered to course:/)).toBeNull();

    const searchInput = screen.getByRole("searchbox", {
      name: "Search bench protocols",
    });
    expect(searchInput).toHaveFocus();
    await user.type(searchInput, "Aseptic Cell Culture");
    expect(
      within(nav).getByRole("link", { name: asepticProtocol.title }),
    ).toBeInTheDocument();
    expect(
      within(nav).queryByRole("link", { name: hplcProtocol.title }),
    ).toBeNull();
  });

  it("ignores unknown courseFilter values, keeps an active ProtocolRunner mounted during search/category filtering, and preserves protocol ID and replay params when clearing filters", async () => {
    const user = userEvent.setup();
    const hplcProtocol: BenchProtocol = {
      ...protocol,
      id: "hplc-van-deemter-and-column-triage",
      title: "RP-HPLC Van Deemter efficiency & column/detector triage",
      summary: "Diagnose peak tailing and column anomalies.",
    };
    const degreeTracks: DegreeTrack[] = [
      {
        id: "track-analytical",
        title: "Analytical Instrumentation",
        goal: "Quantitative separations.",
        non_credential_disclaimer: "Self-study planning track only.",
        foundation_course_ids: ["analytical-chemistry"],
        core_course_ids: [],
        advanced_or_queued_course_ids: [],
        hands_on_projects: [],
      },
    ];
    const sampleCourses: CourseSummary[] = [
      {
        id: "analytical-chemistry",
        title: "Analytical Chemistry",
        description: "Quantitative chemical analysis.",
        domain: "Chemistry",
        level: "Year 2",
        maturity: "partial",
        version: "0.1.0",
        lesson_count: 10,
        limitations: [],
      },
    ];

    vi.spyOn(api, "benchProtocols").mockResolvedValue([
      protocol,
      asepticProtocol,
      hplcProtocol,
    ]);
    vi.spyOn(api, "benchProtocol").mockImplementation(async (id) => {
      if (id === hplcProtocol.id) return hplcProtocol;
      if (id === asepticProtocol.id) return asepticProtocol;
      return protocol;
    });
    vi.spyOn(api, "benchReplay").mockResolvedValue(
      run({
        seed: 4242,
        mode: "practice",
        clock_minutes: 1.5,
      }),
    );

    // 1. Unknown courseFilter is silently ignored (never reflected in banner or bogus link)
    const { rerender } = render(
      <BenchPractice
        protocolId={protocol.id}
        courseFilter="injected-banner"
        courses={sampleCourses}
      />,
    );
    await screen.findByRole("heading", { name: protocol.title });
    expect(screen.queryByText(/Filtered to course:/)).toBeNull();
    expect(screen.queryByText(/injected-banner/)).toBeNull();
    expect(screen.queryByRole("link", { name: "Back to course" })).toBeNull();

    // 2. Active run stays mounted while typing search or switching category under courseFilter
    window.location.hash = `#/bench/${protocol.id}?course=analytical-chemistry&track=track-analytical&seed=4242&mode=practice`;
    rerender(
      <BenchPractice
        protocolId={protocol.id}
        initialQuery="seed=4242&mode=practice&course=analytical-chemistry&track=track-analytical"
        courseFilter="analytical-chemistry"
        initialTrackId="track-analytical"
        degreeTracks={degreeTracks}
        courses={sampleCourses}
      />,
    );
    await user.click(await screen.findByRole("button", { name: "Start run" }));
    expect(await screen.findByText("(clock 1.5 min)")).toBeInTheDocument();

    const searchInput = screen.getByRole("searchbox", {
      name: "Search bench protocols",
    });
    await user.type(searchInput, "peak tailing");
    // Active run is NOT unmounted and !selectedInVisible notice is shown
    expect(screen.getByText("(clock 1.5 min)")).toBeInTheDocument();
    expect(
      screen.getByText(/Select a protocol above to switch from/),
    ).toBeInTheDocument();

    await user.clear(searchInput);
    await user.click(
      screen.getByRole("button", { name: /Bioprocess, Facilities & Nuclear/ }),
    );
    expect(screen.getByText("(clock 1.5 min)")).toBeInTheDocument();
    expect(
      screen.getByText(/Select a protocol above to switch from/),
    ).toBeInTheDocument();

    // 3. Clearing courseFilter deletes ONLY `course` while preserving protocol ID, track, seed, and mode
    await user.click(
      screen.getByRole("button", { name: "Show all bench labs" }),
    );
    expect(window.location.hash).toBe(
      `#/bench/${protocol.id}?track=track-analytical&seed=4242&mode=practice`,
    );
    expect(screen.getByText("(clock 1.5 min)")).toBeInTheDocument();

    // 4. Clearing track filter deletes ONLY `track` while preserving protocol ID, seed, and mode
    await user.click(
      screen.getByRole("button", { name: "Clear track filter" }),
    );
    expect(window.location.hash).toBe(
      `#/bench/${protocol.id}?seed=4242&mode=practice`,
    );
    expect(screen.getByText("(clock 1.5 min)")).toBeInTheDocument();
    window.location.hash = "";
  });

  it("provides a skip link to the active protocol, moves focus on protocolId switch, and clears zero-match filters with focus recovery", async () => {
    const user = userEvent.setup();
    vi.spyOn(api, "benchProtocols").mockResolvedValue([
      protocol,
      asepticProtocol,
    ]);
    vi.spyOn(api, "benchProtocol").mockImplementation(async (id) =>
      id === asepticProtocol.id ? asepticProtocol : protocol,
    );

    window.location.hash = `#/bench/${protocol.id}`;
    const { rerender } = render(<BenchPractice protocolId={protocol.id} />);

    const activeHeading = await screen.findByRole("heading", {
      name: protocol.title,
      level: 2,
    });
    expect(activeHeading).toHaveAttribute("id", "active-bench-protocol");
    expect(activeHeading).toHaveAttribute("tabindex", "-1");

    const skipLink = screen.getByRole("link", {
      name: "Skip to active protocol",
    });
    expect(skipLink).toHaveAttribute("href", "#active-bench-protocol");
    const nav = screen.getByRole("navigation", { name: "Bench protocols" });
    expect(
      Boolean(
        skipLink.compareDocumentPosition(nav) &
        Node.DOCUMENT_POSITION_FOLLOWING,
      ),
    ).toBe(true);

    await user.click(skipLink);
    expect(activeHeading).toHaveFocus();
    expect(window.location.hash).toBe(`#/bench/${protocol.id}`);

    // Switching protocolId moves focus to the newly loaded protocol heading
    rerender(<BenchPractice protocolId={asepticProtocol.id} />);
    const asepticHeading = await screen.findByRole("heading", {
      name: asepticProtocol.title,
      level: 2,
    });
    expect(asepticHeading).toHaveFocus();

    // Zero-match empty state offers "Clear filters" which resets search + category and focuses search
    const searchInput = screen.getByRole("searchbox", {
      name: "Search bench protocols",
    });
    await user.click(
      screen.getByRole("button", { name: /Cell Culture & Stem Cells/ }),
    );
    await user.type(searchInput, "zzz-no-protocol-match");
    expect(screen.getByText(/No bench protocols match/)).toBeInTheDocument();

    const clearButton = screen.getByRole("button", { name: "Clear filters" });
    await user.click(clearButton);
    expect(searchInput).toHaveValue("");
    expect(searchInput).toHaveFocus();
    expect(
      screen.getByRole("button", { name: /All protocols/ }),
    ).toHaveAttribute("aria-pressed", "true");
    expect(
      screen.getByRole("navigation", { name: "Bench protocols" }),
    ).toBeInTheDocument();
    window.location.hash = "";
  });

  it("targets loading and error states with the Skip to active protocol link and focuses protocol errors on switch", async () => {
    const user = userEvent.setup();
    let resolveInitial!: (value: BenchProtocol) => void;
    const initialPromise = new Promise<BenchProtocol>((resolve) => {
      resolveInitial = resolve;
    });

    vi.spyOn(api, "benchProtocols").mockResolvedValue([
      protocol,
      asepticProtocol,
    ]);
    vi.spyOn(api, "benchProtocol").mockImplementation((id) => {
      if (id === protocol.id) return initialPromise;
      return Promise.reject(new ApiError("Protocol load failed", 503));
    });

    const { rerender } = render(<BenchPractice protocolId={protocol.id} />);

    // While protocol is still loading, Skip to active protocol focuses the loading status immediately
    const loadingStatus = await screen.findByText("Loading protocol…");
    expect(loadingStatus).toHaveAttribute("id", "active-bench-protocol");
    expect(loadingStatus).toHaveAttribute("tabindex", "-1");
    await user.click(
      screen.getByRole("link", { name: "Skip to active protocol" }),
    );
    expect(loadingStatus).toHaveFocus();

    await act(async () => {
      resolveInitial(protocol);
      await initialPromise;
    });
    const loadedHeading = await screen.findByRole("heading", {
      name: protocol.title,
      level: 2,
    });
    await waitFor(() => expect(loadedHeading).toHaveFocus());

    // Switching to a protocol whose fetch fails moves focus to the error container and allows skip-link focus
    rerender(<BenchPractice protocolId={asepticProtocol.id} />);
    const errorAlert = await screen.findByRole("alert");
    expect(errorAlert).toHaveTextContent("Protocol load failed");
    const errorContainer = errorAlert.closest(
      "#active-bench-protocol",
    ) as HTMLElement;
    expect(errorContainer).not.toBeNull();
    expect(errorContainer).toHaveAttribute("tabindex", "-1");
    await waitFor(() => expect(errorContainer).toHaveFocus());

    const searchInput = screen.getByRole("searchbox", {
      name: "Search bench protocols",
    });
    await user.click(searchInput);
    expect(searchInput).toHaveFocus();

    await user.click(
      screen.getByRole("link", { name: "Skip to active protocol" }),
    );
    expect(errorContainer).toHaveFocus();
  });

  it("guards concurrent replay submits while busy, aborts superseded benchProtocol and benchReplay loads, and wraps tables in scrollable regions", async () => {
    const user = userEvent.setup();
    const protocolSignals: AbortSignal[] = [];
    const replaySignals: AbortSignal[] = [];
    vi.spyOn(api, "benchProtocols").mockResolvedValue([
      protocol,
      asepticProtocol,
    ]);
    vi.spyOn(api, "benchProtocol").mockImplementation(async (id, options) => {
      if (options?.signal) protocolSignals.push(options.signal);
      return id === asepticProtocol.id ? asepticProtocol : protocol;
    });

    let resolveSecondReplay!: (value: BenchRun) => void;
    let resolveThirdReplay!: (value: BenchRun) => void;
    const replaySpy = vi
      .spyOn(api, "benchReplay")
      .mockImplementationOnce(async (_id, _seed, _mode, _actions, options) => {
        if (options?.signal) replaySignals.push(options.signal);
        return run({ clock_minutes: 0.5 });
      })
      .mockImplementationOnce(
        (_id, _seed, _mode, _actions, options) =>
          new Promise<BenchRun>((resolve) => {
            if (options?.signal) replaySignals.push(options.signal);
            resolveSecondReplay = resolve;
          }),
      )
      .mockImplementationOnce(
        (_id, _seed, _mode, _actions, options) =>
          new Promise<BenchRun>((resolve) => {
            if (options?.signal) replaySignals.push(options.signal);
            resolveThirdReplay = resolve;
          }),
      );

    const { rerender } = render(<BenchPractice protocolId={protocol.id} />);
    await user.click(await screen.findByRole("button", { name: "Start run" }));

    // Panel table is wrapped in a keyboard-scrollable region
    const panelRegion = await screen.findByRole("region", {
      name: "Pipette bench state",
    });
    expect(panelRegion).toHaveClass("table-scroll");
    expect(panelRegion).toHaveAttribute("tabindex", "0");

    // Submitting the form directly while a replay is pending exercises busyRef and prevents duplicate calls
    const doItButton = screen.getByRole("button", { name: "Do it" });
    const actionForm = doItButton.closest("form")!;
    fireEvent.submit(actionForm);
    fireEvent.submit(actionForm);
    expect(replaySpy).toHaveBeenCalledTimes(2);

    await act(async () => {
      resolveSecondReplay(
        run({
          finished: true,
          debrief: {
            checkpoints: [
              {
                id: "cp-1",
                severity: "critical",
                description: "Verify volume.",
                rationale: "Calibration check.",
                source: { kind: "simulation-typical" },
                met: true,
                detail: "Verified.",
              },
            ],
            missed: { critical: 0, major: 0, minor: 0 },
            met_count: 1,
            applicable_count: 1,
            all_critical_met: true,
            revealed: [],
            note: "Formative practice only.",
          },
        }),
      );
    });

    const debriefRegion = await screen.findByRole("region", {
      name: "Debrief checkpoints",
    });
    expect(debriefRegion).toHaveClass("table-scroll");
    expect(debriefRegion).toHaveAttribute("tabindex", "0");

    // Start a third replay and switch protocolId while it is still unresolved
    await user.click(screen.getByRole("button", { name: "Start a new run" }));
    expect(replaySpy).toHaveBeenCalledTimes(3);
    expect(replaySignals[2].aborted).toBe(false);

    // Switching protocols aborts both the previous benchProtocol and in-flight benchReplay signals
    rerender(<BenchPractice protocolId={asepticProtocol.id} />);
    await screen.findByRole("heading", { name: asepticProtocol.title });
    expect(protocolSignals.length).toBeGreaterThanOrEqual(2);
    expect(protocolSignals[0].aborted).toBe(true);
    expect(replaySignals[2].aborted).toBe(true);

    // Late resolution of the aborted replay from the previous protocol is ignored cleanly
    await act(async () => {
      resolveThirdReplay(run({ clock_minutes: 99 }));
    });
    expect(screen.queryByText("(clock 99.0 min)")).toBeNull();
    expect(screen.queryByRole("alert")).toBeNull();
  });

  it("offers working Retry buttons on both protocol-list and individual protocol load errors with duplicate-click suppression and safe focus management", async () => {
    const user = userEvent.setup();
    let resolveListRetry!: (value: BenchProtocolSummary[]) => void;
    let resolveDetailRetry!: (value: BenchProtocol) => void;
    const listSpy = vi
      .spyOn(api, "benchProtocols")
      .mockRejectedValueOnce(new ApiError("Protocol directory offline", 503))
      .mockImplementationOnce(
        () =>
          new Promise<BenchProtocolSummary[]>((resolve) => {
            resolveListRetry = resolve;
          }),
      );
    const detailSpy = vi
      .spyOn(api, "benchProtocol")
      .mockRejectedValueOnce(new ApiError("Protocol details unavailable", 503))
      .mockImplementationOnce(
        () =>
          new Promise<BenchProtocol>((resolve) => {
            resolveDetailRetry = resolve;
          }),
      );

    render(<BenchPractice protocolId={protocol.id} />);

    // Protocol-list failure renders an alert outside the Retry button, stays mounted while retrying, suppresses duplicates, and restores focus to h1
    const listAlert = await screen.findByRole("alert");
    expect(listAlert).toHaveTextContent("Protocol directory offline");
    const listRetryButton = screen.getByRole("button", { name: "Retry" });
    expect(listAlert.contains(listRetryButton)).toBe(false);
    listRetryButton.focus();
    await user.click(listRetryButton);
    expect(listRetryButton).toHaveAttribute("aria-disabled", "true");
    expect(listRetryButton).toHaveTextContent("Retrying…");
    expect(listRetryButton).toHaveFocus();
    expect(listSpy).toHaveBeenCalledTimes(2);

    await user.click(listRetryButton);
    expect(listSpy).toHaveBeenCalledTimes(2);

    await act(async () => {
      resolveListRetry([protocol]);
    });
    const pageHeading = screen.getByRole("heading", {
      name: "Bench practice",
      level: 1,
    });
    await waitFor(() => expect(pageHeading).toHaveFocus());

    // Individual protocol failure renders an alert outside the Retry button, stays mounted while retrying, suppresses duplicates, and focuses h2 on recovery
    const detailAlert = await screen.findByRole("alert");
    expect(detailAlert).toHaveTextContent("Protocol details unavailable");
    const detailRetryButton = screen.getByRole("button", { name: "Retry" });
    expect(detailAlert.contains(detailRetryButton)).toBe(false);
    detailRetryButton.focus();
    await user.click(detailRetryButton);
    expect(detailRetryButton).toHaveAttribute("aria-disabled", "true");
    expect(detailRetryButton).toHaveTextContent("Retrying…");
    expect(detailRetryButton).toHaveFocus();
    expect(detailSpy).toHaveBeenCalledTimes(2);

    await user.click(detailRetryButton);
    expect(detailSpy).toHaveBeenCalledTimes(2);

    await act(async () => {
      resolveDetailRetry(protocol);
    });
    const loadedHeading = await screen.findByRole("heading", {
      name: protocol.title,
      level: 2,
    });
    await waitFor(() => expect(loadedHeading).toHaveFocus());
    expect(screen.queryByRole("alert")).toBeNull();
  });

  it("does not steal focus when the user moves focus elsewhere during in-flight protocol-list or detail retries", async () => {
    const user = userEvent.setup();
    let resolveListRetry!: (value: BenchProtocolSummary[]) => void;
    let resolveDetailRetry!: (value: BenchProtocol) => void;
    vi.spyOn(api, "benchProtocols")
      .mockRejectedValueOnce(new ApiError("Directory timeout", 503))
      .mockImplementationOnce(
        () =>
          new Promise<BenchProtocolSummary[]>((resolve) => {
            resolveListRetry = resolve;
          }),
      );
    vi.spyOn(api, "benchProtocol")
      .mockRejectedValueOnce(new ApiError("Detail timeout", 503))
      .mockImplementationOnce(
        () =>
          new Promise<BenchProtocol>((resolve) => {
            resolveDetailRetry = resolve;
          }),
      );

    render(
      <>
        <button type="button">Outside control</button>
        <BenchPractice protocolId={protocol.id} />
      </>,
    );

    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Directory timeout",
    );
    await user.click(screen.getByRole("button", { name: "Retry" }));
    const outsideButton = screen.getByRole("button", {
      name: "Outside control",
    });
    outsideButton.focus();
    expect(outsideButton).toHaveFocus();

    await act(async () => {
      resolveListRetry([protocol]);
    });
    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Detail timeout",
    );
    expect(outsideButton).toHaveFocus();
    expect(
      screen.getByRole("heading", { name: "Bench practice", level: 1 }),
    ).not.toHaveFocus();

    // Now trigger detail retry and move focus to the search box before it resolves
    await user.click(screen.getByRole("button", { name: "Retry" }));
    const searchInput = screen.getByRole("searchbox", {
      name: "Search bench protocols",
    });
    searchInput.focus();
    expect(searchInput).toHaveFocus();

    await act(async () => {
      resolveDetailRetry(protocol);
    });
    const loadedHeading = await screen.findByRole("heading", {
      name: protocol.title,
      level: 2,
    });
    expect(searchInput).toHaveFocus();
    expect(loadedHeading).not.toHaveFocus();
    expect(screen.queryByRole("alert")).toBeNull();
  });
});

describe("bench protocol pre-run checklist download", () => {
  afterEach(() => {
    vi.restoreAllMocks();
  });

  it("downloads a public-protocol checklist as UTF-8 Markdown with live feedback", async () => {
    const user = userEvent.setup();
    const createObjectURL = vi.fn(() => "blob:checklist");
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
    vi.spyOn(HTMLAnchorElement.prototype, "click").mockImplementation(() => {});
    let capturedAnchor: HTMLAnchorElement | null = null;
    const originalAppend = document.body.append.bind(document.body);
    vi.spyOn(document.body, "append").mockImplementation((...nodes) => {
      for (const node of nodes) {
        if (node instanceof HTMLAnchorElement) capturedAnchor = node;
      }
      originalAppend(...nodes);
    });
    vi.spyOn(api, "benchProtocols").mockResolvedValue([protocol]);
    vi.spyOn(api, "benchProtocol").mockResolvedValue(protocol);

    try {
      const { container } = render(<BenchPractice protocolId={protocol.id} />);
      const button = await screen.findByRole(
        "button",
        { name: "Download checklist (.md)" },
        { timeout: 5000 },
      );
      await user.click(button);

      expect(createObjectURL).toHaveBeenCalledTimes(1);
      const blob = (createObjectURL.mock.calls[0] as unknown[])[0] as Blob;
      expect(blob.type).toBe("text/markdown;charset=utf-8");
      expect((capturedAnchor as HTMLAnchorElement | null)?.download).toBe(
        `${protocol.id}-checklist.md`,
      );

      const status = container.querySelector(
        ".bench-protocol-actions .copy-status",
      ) as HTMLElement;
      expect(status).toHaveAttribute("aria-live", "polite");
      expect(status).toHaveAttribute("data-state", "downloaded");
      expect(status).toHaveTextContent("Downloaded checklist.");
      expect(button).toHaveAttribute("data-downloaded", "");

      const markdown = await new Promise<string>((resolve, reject) => {
        const reader = new FileReader();
        reader.onload = () => resolve(String(reader.result));
        reader.onerror = () => reject(reader.error);
        reader.readAsText(blob);
      });
      expect(markdown).toContain(
        "# Gravimetric verification of a 1000 µL micropipette — Pre-Run Checklist",
      );
      expect(markdown).toContain("- **Layer:** 0");
      expect(markdown).toContain("## Pre-run checklist");
      expect(markdown).toContain("- [ ] Fit a new tip");
      expect(markdown).toContain("- [ ] Set pipette volume — confirm Volume");
      expect(markdown).toContain(
        "- `tanaka-2001-water-density` — Water density.",
      );
      expect(markdown).not.toContain("## Debrief");
      expect(markdown).not.toContain("Checkpoint met");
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

  it("announces a failed checklist download without throwing", async () => {
    const user = userEvent.setup();
    const originalCreate = URL.createObjectURL;
    Object.defineProperty(URL, "createObjectURL", {
      configurable: true,
      value: vi.fn(() => {
        throw new Error("Blob blocked");
      }),
    });
    vi.spyOn(console, "warn").mockImplementation(() => {});
    vi.spyOn(api, "benchProtocols").mockResolvedValue([protocol]);
    vi.spyOn(api, "benchProtocol").mockResolvedValue(protocol);

    try {
      const { container } = render(<BenchPractice protocolId={protocol.id} />);
      const button = await screen.findByRole(
        "button",
        { name: "Download checklist (.md)" },
        { timeout: 5000 },
      );
      await user.click(button);
      const status = container.querySelector(
        ".bench-protocol-actions .copy-status",
      ) as HTMLElement;
      expect(status).toHaveAttribute("data-state", "failed");
      expect(status).toHaveTextContent("Download failed");
      expect(button).toHaveAttribute("data-failed", "");
      expect(screen.queryByRole("alert")).toBeNull();
    } finally {
      Object.defineProperty(URL, "createObjectURL", {
        configurable: true,
        value: originalCreate,
      });
    }
  });
});
