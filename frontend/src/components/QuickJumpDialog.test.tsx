import { fireEvent, render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { useRef } from "react";
import { afterEach, describe, expect, it, vi } from "vitest";
import { benchCatalog } from "../benchCatalog";
import { studyToolCatalog } from "../studyToolCatalog";
import type { CourseSummary, DegreeTrack } from "../types";
import { openQuickJumpDialog, QuickJumpDialog } from "./QuickJumpDialog";

const courses: CourseSummary[] = [
  {
    id: "biophysics",
    title: "Biophysics",
    description: "Polymer elasticity, membranes, and transport.",
    domain: "Life sciences",
    level: "Year 3",
    maturity: "partial",
    version: "0.2.0",
    lesson_count: 14,
    limitations: ["Partial package."],
  },
  {
    id: "circuits",
    title: "Circuits I",
    description: "Analyze resistive and RC circuits.",
    domain: "Engineering",
    level: "Year 2",
    maturity: "partial",
    version: "0.1.0",
    lesson_count: 8,
    limitations: ["Partial package."],
  },
];

function Harness({ degreeTracks }: { degreeTracks?: DegreeTrack[] } = {}) {
  const dialogRef = useRef<HTMLDialogElement>(null);
  return (
    <>
      <button
        type="button"
        onClick={() => openQuickJumpDialog(dialogRef.current)}
      >
        Open palette
      </button>
      <QuickJumpDialog
        courses={courses}
        degreeTracks={degreeTracks}
        dialogRef={dialogRef}
      />
    </>
  );
}

afterEach(() => {
  vi.restoreAllMocks();
});

describe("QuickJumpDialog native modal palette", () => {
  it("uses native dialog semantics with closedby='any', autofocus, and dynamic counts", async () => {
    const user = userEvent.setup();
    const { container } = render(<Harness />);
    const dialog = container.querySelector("dialog") as HTMLDialogElement;

    expect(dialog).toHaveAttribute("closedby", "any");
    expect(dialog).toHaveAttribute("aria-labelledby");
    expect(dialog).not.toHaveAttribute("role");
    expect(dialog).not.toHaveAttribute("aria-modal");

    await user.click(screen.getByRole("button", { name: "Open palette" }));
    expect(dialog.open).toBe(true);

    const searchInput = screen.getByRole("searchbox", {
      name: "Jump to course, tool, or bench lab",
    });
    expect(searchInput).toHaveAttribute("autofocus");
    expect(
      screen.getByText(
        `Search across ${courses.length} courses, ${studyToolCatalog.length} study tools, and ${benchCatalog.length} bench simulations.`,
      ),
    ).toBeInTheDocument();

    // Filter across courses, study tools, and bench protocols
    await user.type(searchInput, "Biophysics");
    const courseResult = screen.getByRole("link", { name: /Biophysics/ });
    expect(courseResult).toHaveAttribute("href", "#/course/biophysics");

    await user.clear(searchInput);
    await user.type(searchInput, "Diffusion timescale");
    const toolResult = screen.getByRole("link", {
      name: /Diffusion timescale/,
    });
    expect(toolResult).toHaveAttribute("href", "#/tools/diffusion");

    await user.clear(searchInput);
    await user.type(searchInput, "Van Deemter");
    const benchResult = screen.getByRole("link", {
      name: /RP-HPLC Van Deemter efficiency & column\/detector triage/,
    });
    expect(benchResult).toHaveAttribute(
      "href",
      "#/bench/hplc-van-deemter-and-column-triage",
    );

    // Clicking a result closes the dialog and resets the search query
    await user.click(benchResult);
    expect(dialog.open).toBe(false);
  });

  it("opens on Ctrl+K / Cmd+K and closes on Close button or outside pointer click fallback", async () => {
    const user = userEvent.setup();
    const { container } = render(<Harness />);
    const dialog = container.querySelector("dialog") as HTMLDialogElement;
    const showModalSpy = vi.fn(() => {
      dialog.setAttribute("open", "");
    });
    const closeSpy = vi.fn(() => {
      dialog.removeAttribute("open");
      dialog.dispatchEvent(new Event("close"));
    });
    dialog.showModal = showModalSpy;
    dialog.close = closeSpy;

    fireEvent.keyDown(window, { key: "k", ctrlKey: true });
    expect(showModalSpy).toHaveBeenCalledTimes(1);
    expect(dialog.open).toBe(true);

    // Pressing Ctrl+K while already open does not call showModal again
    fireEvent.keyDown(window, { key: "k", metaKey: true });
    expect(showModalSpy).toHaveBeenCalledTimes(1);

    // Clicking Close closes the dialog
    await user.click(screen.getByRole("button", { name: "Close" }));
    expect(closeSpy).toHaveBeenCalledTimes(1);
    expect(dialog.open).toBe(false);

    // Reopen and verify Safari outside-click fallback (jsdom has no HTMLDialogElement.prototype.closedBy)
    fireEvent.keyDown(window, { key: "k", metaKey: true });
    expect(dialog.open).toBe(true);
    vi.spyOn(dialog, "getBoundingClientRect").mockReturnValue({
      left: 100,
      top: 100,
      right: 500,
      bottom: 400,
      width: 400,
      height: 300,
      x: 100,
      y: 100,
      toJSON: () => ({}),
    });

    // Drag starting inside and ending outside MUST NOT close the dialog
    fireEvent.pointerDown(dialog, { clientX: 200, clientY: 200 });
    fireEvent.pointerUp(dialog, { clientX: 10, clientY: 10 });
    expect(dialog.open).toBe(true);

    // Press and release outside MUST close the dialog
    fireEvent.pointerDown(dialog, { clientX: 10, clientY: 10 });
    fireEvent.pointerUp(dialog, { clientX: 12, clientY: 12 });
    expect(dialog.open).toBe(false);
  });

  it("indexes Degree tracks with dynamic scope count and #/courses?track= deep links", async () => {
    const user = userEvent.setup();
    const degreeTracks: DegreeTrack[] = [
      {
        id: "track-nuclear-engineering-radiation-systems",
        title: "Nuclear Engineering & Radiation Systems",
        goal: "Neutron transport, shielding, decay heat, and synthetic detection audits.",
        non_credential_disclaimer: "Self-study planning track only.",
        foundation_course_ids: ["biophysics"],
        core_course_ids: ["circuits"],
        advanced_or_queued_course_ids: ["nuclear-engineering"],
        hands_on_projects: [
          {
            id: "synthetic-shield-audit",
            title: "Synthetic Shield & Decay-Heat Audit",
            summary: "Analyze shielding and decay heat budgets.",
            cost_and_sourcing_focus: "Open-source spreadsheet/Python workflow.",
            course_ids: ["nuclear-engineering"],
          },
          {
            id: "thermal-hydraulics-sizing",
            title: "Steady-State Thermal-Hydraulics Sizing",
            summary: "Size coolant loops and margins.",
            cost_and_sourcing_focus: "Open-source calculation templates.",
            course_ids: ["nuclear-engineering"],
          },
        ],
      },
    ];

    const { container } = render(<Harness degreeTracks={degreeTracks} />);
    const dialog = container.querySelector("dialog") as HTMLDialogElement;

    await user.click(screen.getByRole("button", { name: "Open palette" }));
    expect(dialog.open).toBe(true);
    expect(
      screen.getByText(
        `Search across ${degreeTracks.length} degree tracks, ${courses.length} courses, ${studyToolCatalog.length} study tools, and ${benchCatalog.length} bench simulations.`,
      ),
    ).toBeInTheDocument();

    const searchInput = screen.getByRole("searchbox", {
      name: "Jump to course, tool, or bench lab",
    });
    await user.type(searchInput, "Nuclear Engineering");

    const trackLink = screen.getByRole("link", {
      name: /Nuclear Engineering & Radiation Systems.*Degree track.*3 courses · 2 hands-on builds/,
    });
    expect(trackLink).toHaveAttribute(
      "href",
      "#/courses?track=track-nuclear-engineering-radiation-systems",
    );

    await user.click(trackLink);
    expect(dialog.open).toBe(false);
  });
});
