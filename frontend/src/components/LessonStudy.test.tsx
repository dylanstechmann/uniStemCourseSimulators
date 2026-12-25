import { act, render, screen, waitFor, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it, vi } from "vitest";
import type { Lesson, Note } from "../types";
import { LessonStudy } from "./LessonStudy";

const lesson: Lesson = {
  id: "lesson-one",
  title: "Experimental controls",
  markdown: "Choose a control before interpreting the result.",
  learning_objective_ids: [],
  source_ids: [],
  worked_example: "",
  questions: [],
  retrieval_cards: [],
};

const note: Note = {
  lesson_id: lesson.id,
  body: "Original note",
  updated_at: "2026-10-22T12:00:00Z",
};

function props() {
  return {
    lesson,
    enabled: true,
    completed: false,
    attempts: [],
    sources: [],
    onAttempt: vi.fn(),
    onAppeal: vi.fn(),
    onSaveNote: vi.fn().mockResolvedValue(undefined),
    onProgress: vi.fn().mockResolvedValue(undefined),
  };
}

describe("lesson note saving", () => {
  it("keeps edits made while a save is pending and lets the learner save them next", async () => {
    const user = userEvent.setup();
    let finishSave!: () => void;
    const saving = new Promise<void>((resolve) => {
      finishSave = resolve;
    });
    const callbacks = props();
    callbacks.onSaveNote.mockReturnValueOnce(saving);
    const { rerender } = render(<LessonStudy {...callbacks} note={note} />);
    const editor = screen.getByRole("textbox", { name: "Your private note" });

    await user.type(editor, " with first edit");
    await user.click(screen.getByRole("button", { name: "Save note" }));
    expect(callbacks.onSaveNote).toHaveBeenCalledWith(
      "Original note with first edit",
    );
    await user.type(editor, " and a newer edit");
    await act(async () => {
      rerender(
        <LessonStudy
          {...callbacks}
          note={{ ...note, body: "Original note with first edit" }}
        />,
      );
      finishSave();
      await saving;
    });

    expect(editor).toHaveValue(
      "Original note with first edit and a newer edit",
    );
    expect(screen.getByText("Unsaved changes.")).toBeInTheDocument();
    expect(screen.queryByText("Note saved.")).not.toBeInTheDocument();
    await user.click(screen.getByRole("button", { name: "Save note" }));
    expect(callbacks.onSaveNote).toHaveBeenLastCalledWith(
      "Original note with first edit and a newer edit",
    );
    expect(await screen.findByText("Note saved.")).toBeInTheDocument();
  });

  it("preserves a draft when the saved note arrives after the learner starts typing", async () => {
    const user = userEvent.setup();
    const callbacks = props();
    const { rerender } = render(<LessonStudy {...callbacks} />);
    const editor = screen.getByRole("textbox", { name: "Your private note" });
    await user.type(editor, "My new draft");

    rerender(<LessonStudy {...callbacks} note={note} />);
    expect(editor).toHaveValue("My new draft");
    expect(screen.getByText("Unsaved changes.")).toBeInTheDocument();
  });

  it("keeps a learner's undo while an earlier edit is being saved", async () => {
    const user = userEvent.setup();
    let finishSave!: () => void;
    const saving = new Promise<void>((resolve) => {
      finishSave = resolve;
    });
    const callbacks = props();
    callbacks.onSaveNote.mockReturnValueOnce(saving);
    const { rerender } = render(<LessonStudy {...callbacks} note={note} />);
    const editor = screen.getByRole("textbox", { name: "Your private note" });
    await user.type(editor, " revised");
    await user.click(screen.getByRole("button", { name: "Save note" }));
    await user.clear(editor);
    await user.type(editor, note.body);
    rerender(
      <LessonStudy
        {...callbacks}
        note={{ ...note, body: "Original note revised" }}
      />,
    );
    expect(editor).toHaveValue(note.body);
    await act(async () => {
      finishSave();
      await saving;
    });
    expect(editor).toHaveValue(note.body);
    expect(screen.getByText("Unsaved changes.")).toBeInTheDocument();
    expect(screen.getByRole("button", { name: "Save note" })).toBeEnabled();
  });

  it("retains a failed save for retry and keeps reading progress independent", async () => {
    const user = userEvent.setup();
    const callbacks = props();
    callbacks.onSaveNote.mockRejectedValueOnce(new Error("Connection lost"));
    render(<LessonStudy {...callbacks} note={note} />);
    const editor = screen.getByRole("textbox", { name: "Your private note" });
    await user.type(editor, " revised");
    await user.click(screen.getByRole("button", { name: "Save note" }));
    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Connection lost",
    );
    expect(editor).toHaveValue("Original note revised");

    await user.click(screen.getByRole("button", { name: "Mark as read" }));
    expect(callbacks.onProgress).toHaveBeenCalledWith(true);
    expect(screen.getByRole("button", { name: "Save note" })).toHaveTextContent(
      "Save note",
    );
    await user.click(screen.getByRole("button", { name: "Save note" }));
    await waitFor(() => expect(callbacks.onSaveNote).toHaveBeenCalledTimes(2));
    expect(await screen.findByText("Note saved.")).toBeInTheDocument();
  });

  it("renders On this page button jump navigation without mutating hash and renders previous/next lesson controls", async () => {
    const user = userEvent.setup();
    const scrollIntoView = vi.fn();
    Object.defineProperty(Element.prototype, "scrollIntoView", {
      configurable: true,
      value: scrollIntoView,
    });
    const matchMedia = vi.fn().mockReturnValue({ matches: true });
    Object.defineProperty(window, "matchMedia", {
      configurable: true,
      value: matchMedia,
    });
    window.location.hash = "#/course/cell-biology/lesson/lesson-two";

    const richLesson: Lesson = {
      ...lesson,
      id: "lesson-two",
      title: "Buffer capacity",
      markdown:
        "## Acid-base equilibria\n\nFirst section.\n\n## Buffering range\n\nSecond section.",
      worked_example: "Calculate the ratio of base to acid.",
      retrieval_cards: [
        {
          id: "card-1",
          front: "When is buffer capacity highest?",
          back: "When pH equals pKa.",
          learning_objective_ids: [],
        },
      ],
      questions: [
        {
          id: "q-1",
          type: "single_choice",
          prompt: "Pick the optimal pH range.",
          options: ["pKa ± 1", "pKa ± 5"],
          points: 1,
          learning_objective_ids: [],
          assessment_role: "formative",
        },
      ],
    };

    render(
      <LessonStudy
        {...props()}
        lesson={richLesson}
        previousLesson={{
          id: "lesson-one",
          title: "Experimental controls",
          href: "#/course/cell-biology/lesson/lesson-one",
        }}
        nextLesson={{
          id: "lesson-three",
          title: "Enzyme kinetics",
          href: "#/course/cell-biology/lesson/lesson-three",
        }}
      />,
    );

    const toc = screen.getByRole("navigation", { name: "On this page" });
    expect(within(toc).queryAllByRole("link")).toHaveLength(0);
    const jumpLabels = within(toc)
      .getAllByRole("button")
      .map((btn) => btn.textContent);
    expect(jumpLabels).toEqual([
      "Acid-base equilibria",
      "Buffering range",
      "Worked example",
      "Retrieval practice",
      "Practice checks",
      "Private note",
    ]);

    await user.click(
      within(toc).getByRole("button", { name: "Buffering range" }),
    );
    expect(window.location.hash).toBe(
      "#/course/cell-biology/lesson/lesson-two",
    );
    expect(scrollIntoView).toHaveBeenCalledWith({ behavior: "auto" });
    const targetHeading = screen.getByRole("heading", {
      name: "Buffering range",
    });
    expect(targetHeading).toHaveFocus();

    await user.click(
      within(toc).getByRole("button", { name: "Practice checks" }),
    );
    const practiceWrapper = document.getElementById(
      "lesson-lesson-two-practice-checks",
    );
    expect(practiceWrapper).toHaveFocus();

    const sequence = screen.getByRole("navigation", {
      name: "Lesson sequence",
    });
    expect(
      within(sequence).getByRole("link", {
        name: /Previous lesson\s*Experimental controls/,
      }),
    ).toHaveAttribute("href", "#/course/cell-biology/lesson/lesson-one");
    expect(
      within(sequence).getByRole("link", {
        name: /Next lesson\s*Enzyme kinetics/,
      }),
    ).toHaveAttribute("href", "#/course/cell-biology/lesson/lesson-three");
  });

  it("renders Paired calculators & bench labs strip when courseId maps to tools or bench protocols", () => {
    const { rerender } = render(
      <LessonStudy {...props()} courseId="biophysics" />,
    );

    const strip = screen.getByRole("complementary", {
      name: "Paired calculators and bench labs",
    });
    expect(
      within(strip).getByText("Paired calculators & bench labs"),
    ).toBeInTheDocument();
    expect(
      within(strip).getByRole("link", { name: /^Study tools \(\d+\)$/ }),
    ).toHaveAttribute("href", "#/tools?course=biophysics");
    expect(
      within(strip).getByRole("link", { name: /^Bench labs \(\d+\)$/ }),
    ).toHaveAttribute("href", "#/bench?course=biophysics");

    // Omitted when course has no mapped tools or bench protocols
    rerender(<LessonStudy {...props()} courseId="unmapped-course-id" />);
    expect(
      screen.queryByRole("complementary", {
        name: "Paired calculators and bench labs",
      }),
    ).toBeNull();
  });
});
