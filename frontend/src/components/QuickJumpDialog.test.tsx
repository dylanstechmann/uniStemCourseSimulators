import { fireEvent, render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { useRef } from "react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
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

beforeEach(() => {
  window.location.hash = "";
});

afterEach(() => {
  window.location.hash = "";
  vi.restoreAllMocks();
});

describe("QuickJumpDialog native modal palette", () => {
  it("uses native dialog semantics with closedby='any', ARIA combobox/listbox, autofocus, and dynamic counts", async () => {
    const user = userEvent.setup();
    const { container } = render(<Harness />);
    const dialog = container.querySelector("dialog") as HTMLDialogElement;

    expect(dialog).toHaveAttribute("closedby", "any");
    expect(dialog).toHaveAttribute("aria-labelledby");
    expect(dialog).not.toHaveAttribute("role");
    expect(dialog).not.toHaveAttribute("aria-modal");

    await user.click(screen.getByRole("button", { name: "Open palette" }));
    expect(dialog.open).toBe(true);

    const searchInput = screen.getByRole("combobox", {
      name: "Jump to course, tool, or bench lab",
    });
    expect(searchInput).toHaveAttribute("autofocus");
    expect(searchInput).toHaveAttribute("aria-expanded", "true");
    expect(searchInput).toHaveAttribute("aria-autocomplete", "list");
    const keyboardHint = screen.getByText(
      "Use ↑/↓ to select, Enter to open, Esc to close",
    );
    expect(keyboardHint).toBeInTheDocument();
    expect(searchInput).toHaveAttribute("aria-describedby", keyboardHint.id);
    const listbox = screen.getByRole("listbox", {
      name: "Quick jump results",
    });
    expect(searchInput).toHaveAttribute("aria-controls", listbox.id);
    expect(
      screen.getByText(
        `Search across ${courses.length} courses, ${studyToolCatalog.length} study tools, and ${benchCatalog.length} bench simulations.`,
      ),
    ).toBeInTheDocument();

    // Workspace shortcuts are immediately listed
    expect(
      within(listbox).getByRole("option", { name: /My learning.*Workspace/ }),
    ).toHaveAttribute("href", "#/learning");
    expect(
      within(listbox).getByRole("option", { name: /Daily review.*Workspace/ }),
    ).toHaveAttribute("href", "#/review");
    expect(
      within(listbox).getByRole("option", { name: /My notes.*Workspace/ }),
    ).toHaveAttribute("href", "#/notebook");
    expect(
      within(listbox).getByRole("option", { name: /Study tools.*Workspace/ }),
    ).toHaveAttribute("href", "#/tools");
    expect(
      within(listbox).getByRole("option", {
        name: /Bench practice.*Workspace/,
      }),
    ).toHaveAttribute("href", "#/bench");
    expect(
      within(listbox).getByRole("option", { name: /Account.*Workspace/ }),
    ).toHaveAttribute("href", "#/account");
    expect(
      within(listbox).getByRole("option", { name: /Catalog.*Workspace/ }),
    ).toHaveAttribute("href", "#/courses");

    // Filter across courses, study tools, and bench protocols
    await user.type(searchInput, "Biophysics");
    const courseResult = screen.getByRole("option", { name: /Biophysics/ });
    expect(courseResult).toHaveAttribute("href", "#/course/biophysics");

    await user.clear(searchInput);
    await user.type(searchInput, "Diffusion timescale");
    const toolResult = screen.getByRole("option", {
      name: /Diffusion timescale/,
    });
    expect(toolResult).toHaveAttribute("href", "#/tools/diffusion");

    await user.clear(searchInput);
    await user.type(searchInput, "Van Deemter");
    const benchResult = screen.getByRole("option", {
      name: /RP-HPLC Van Deemter efficiency & column\/detector triage/,
    });
    expect(benchResult).toHaveAttribute(
      "href",
      "#/bench/hplc-van-deemter-and-column-triage",
    );

    // Clicking a result closes the dialog and resets the search query
    await user.click(benchResult);
    expect(dialog.open).toBe(false);
  }, 15_000);

  it("supports ArrowDown, ArrowUp, query reset, scrollIntoView, Enter navigation, native Home/End, modifier passthrough, scrollTop reset, and zero-match no-ops", async () => {
    const user = userEvent.setup();
    const scrollIntoView = vi.fn();
    Object.defineProperty(Element.prototype, "scrollIntoView", {
      configurable: true,
      value: scrollIntoView,
    });

    const { container } = render(<Harness />);
    const dialog = container.querySelector("dialog") as HTMLDialogElement;
    const openBtn = screen.getByRole("button", { name: "Open palette" });
    await user.click(openBtn);
    expect(dialog.open).toBe(true);

    const combobox = screen.getByRole("combobox", {
      name: "Jump to course, tool, or bench lab",
    });
    const listbox = screen.getByRole("listbox", {
      name: "Quick jump results",
    });
    const options = screen.getAllByRole("option");
    expect(options.length).toBeGreaterThan(3);

    // Initial active item is index 0
    expect(options[0]).toHaveAttribute("aria-selected", "true");
    expect(combobox).toHaveAttribute("aria-activedescendant", options[0].id);

    // ArrowDown advances to index 1
    await user.keyboard("{ArrowDown}");
    expect(options[1]).toHaveAttribute("aria-selected", "true");
    expect(options[0]).toHaveAttribute("aria-selected", "false");
    expect(combobox).toHaveAttribute("aria-activedescendant", options[1].id);
    expect(scrollIntoView).toHaveBeenCalledWith({ block: "nearest" });

    // Home and End are NOT prevented so native caret/selection movement works
    const homeEvent = new KeyboardEvent("keydown", {
      key: "Home",
      bubbles: true,
      cancelable: true,
    });
    combobox.dispatchEvent(homeEvent);
    expect(homeEvent.defaultPrevented).toBe(false);
    expect(options[1]).toHaveAttribute("aria-selected", "true");

    const endEvent = new KeyboardEvent("keydown", {
      key: "End",
      bubbles: true,
      cancelable: true,
    });
    combobox.dispatchEvent(endEvent);
    expect(endEvent.defaultPrevented).toBe(false);
    expect(options[1]).toHaveAttribute("aria-selected", "true");

    // Modifier + ArrowDown/ArrowUp/Enter are NOT prevented and do not move highlight or navigate
    for (const mod of [
      { altKey: true },
      { ctrlKey: true },
      { metaKey: true },
      { shiftKey: true },
    ]) {
      for (const key of ["ArrowDown", "ArrowUp", "Enter"]) {
        const modEvent = new KeyboardEvent("keydown", {
          key,
          bubbles: true,
          cancelable: true,
          ...mod,
        });
        combobox.dispatchEvent(modEvent);
        expect(modEvent.defaultPrevented).toBe(false);
      }
    }
    expect(dialog.open).toBe(true);
    expect(options[1]).toHaveAttribute("aria-selected", "true");

    // ArrowUp returns to index 0, then wraps to last item; ArrowDown wraps back to index 0
    const lastOption = options[options.length - 1];
    await user.keyboard("{ArrowUp}");
    expect(options[0]).toHaveAttribute("aria-selected", "true");
    await user.keyboard("{ArrowUp}");
    expect(lastOption).toHaveAttribute("aria-selected", "true");
    expect(combobox).toHaveAttribute("aria-activedescendant", lastOption.id);
    await user.keyboard("{ArrowDown}");
    expect(options[0]).toHaveAttribute("aria-selected", "true");

    // Zero-match query sets aria-expanded="false", omits aria-activedescendant, and ArrowDown/Enter are no-ops
    await user.type(combobox, "zzz-no-match-anywhere");
    expect(combobox).toHaveAttribute("aria-expanded", "false");
    expect(combobox).not.toHaveAttribute("aria-activedescendant");
    await user.keyboard("{ArrowDown}{ArrowUp}{Enter}");
    expect(dialog.open).toBe(true);
    expect(window.location.hash).toBe("");

    // Scroll list down, close dialog, reopen -> scrollTop resets to 0
    await user.clear(combobox);
    listbox.scrollTop = 240;
    expect(listbox.scrollTop).toBe(240);
    await user.click(screen.getByRole("button", { name: "Close" }));
    expect(dialog.open).toBe(false);
    expect(listbox.scrollTop).toBe(0);

    listbox.scrollTop = 180;
    await user.click(openBtn);
    expect(dialog.open).toBe(true);
    expect(listbox.scrollTop).toBe(0);

    // Typing resets active index to 0 and Enter activates the highlighted option
    await user.keyboard("{ArrowDown}");
    await user.type(combobox, "My notes");
    const filteredOptions = screen.getAllByRole("option");
    expect(filteredOptions[0]).toHaveAttribute("aria-selected", "true");
    expect(filteredOptions[0]).toHaveAttribute("href", "#/notebook");
    expect(combobox).toHaveAttribute(
      "aria-activedescendant",
      filteredOptions[0].id,
    );

    await user.keyboard("{Enter}");
    expect(dialog.open).toBe(false);
    expect(window.location.hash).toBe("#/notebook");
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

    const searchInput = screen.getByRole("combobox", {
      name: "Jump to course, tool, or bench lab",
    });
    await user.type(searchInput, "Nuclear Engineering");

    const trackLink = screen.getByRole("option", {
      name: /Nuclear Engineering & Radiation Systems.*Degree track.*3 courses · 2 hands-on builds/,
    });
    expect(trackLink).toHaveAttribute(
      "href",
      "#/courses?track=track-nuclear-engineering-radiation-systems",
    );

    await user.click(trackLink);
    expect(dialog.open).toBe(false);
  });

  it("matches the Daily review workspace shortcut by title and spaced-retrieval keywords", async () => {
    const user = userEvent.setup();
    const { container } = render(<Harness />);
    const dialog = container.querySelector("dialog") as HTMLDialogElement;

    await user.click(screen.getByRole("button", { name: "Open palette" }));
    const searchInput = screen.getByRole("combobox", {
      name: "Jump to course, tool, or bench lab",
    });

    await user.type(searchInput, "flashcards");
    const reviewOption = screen.getByRole("option", {
      name: /Daily review.*Workspace.*Cross-course spaced retrieval cards across your enrollments/,
    });
    expect(reviewOption).toHaveAttribute("href", "#/review");

    await user.click(reviewOption);
    expect(dialog.open).toBe(false);
  });
});
