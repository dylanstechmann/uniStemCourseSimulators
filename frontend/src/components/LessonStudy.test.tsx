import { act, render, screen, waitFor, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, describe, expect, it, vi } from "vitest";
import type { BenchProtocolMeta } from "../benchCatalog";
import type { StudyToolMeta } from "../studyToolCatalog";
import type { Lesson, Note } from "../types";
import { LessonStudy } from "./LessonStudy";

const catalogOverrides = vi.hoisted(() => ({
  toolsForCourse: null as ((courseId: string) => StudyToolMeta[]) | null,
  benchForCourse: null as ((courseId: string) => BenchProtocolMeta[]) | null,
}));

vi.mock("../studyToolCatalog", async (importOriginal) => {
  const actual = await importOriginal<typeof import("../studyToolCatalog")>();
  return {
    ...actual,
    studyToolsForCourse: (courseId: string) =>
      catalogOverrides.toolsForCourse
        ? catalogOverrides.toolsForCourse(courseId)
        : actual.studyToolsForCourse(courseId),
  };
});

vi.mock("../benchCatalog", async (importOriginal) => {
  const actual = await importOriginal<typeof import("../benchCatalog")>();
  return {
    ...actual,
    benchProtocolsForCourse: (courseId: string) =>
      catalogOverrides.benchForCourse
        ? catalogOverrides.benchForCourse(courseId)
        : actual.benchProtocolsForCourse(courseId),
  };
});

afterEach(() => {
  catalogOverrides.toolsForCourse = null;
  catalogOverrides.benchForCourse = null;
});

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

  it("renders dynamic paired strip labels placed after lesson reading content and sources", () => {
    const { rerender } = render(
      <LessonStudy {...props()} courseId="biophysics" />,
    );

    // 1. Both study tools and bench labs mapped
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

    // Verify placement: after MarkdownReader content & sources, before Mark as read button
    const readingText = screen.getByText(
      "Choose a control before interpreting the result.",
    );
    const sourcesHeading = screen.getByRole("heading", {
      name: "Source alignment references",
    });
    const markReadBtn = screen.getByRole("button", { name: "Mark as read" });
    expect(
      readingText.compareDocumentPosition(strip) &
        Node.DOCUMENT_POSITION_FOLLOWING,
    ).toBeTruthy();
    expect(
      sourcesHeading.compareDocumentPosition(strip) &
        Node.DOCUMENT_POSITION_FOLLOWING,
    ).toBeTruthy();
    expect(
      strip.compareDocumentPosition(markReadBtn) &
        Node.DOCUMENT_POSITION_FOLLOWING,
    ).toBeTruthy();

    // 2. Study tools only
    catalogOverrides.toolsForCourse = () => [
      {
        id: "dilution",
        category: "foundational",
        chunk: "foundational-chem-analytical",
        title: "Dilution",
        description: "Dilution calculator.",
        courseIds: ["tools-only-course"],
      },
    ];
    catalogOverrides.benchForCourse = () => [];
    rerender(<LessonStudy {...props()} courseId="tools-only-course" />);
    const toolsOnlyStrip = screen.getByRole("complementary", {
      name: "Paired calculators",
    });
    expect(
      within(toolsOnlyStrip).getByText("Paired calculators"),
    ).toBeInTheDocument();
    expect(
      within(toolsOnlyStrip).getByRole("link", { name: "Study tools (1)" }),
    ).toHaveAttribute("href", "#/tools?course=tools-only-course");
    expect(
      within(toolsOnlyStrip).queryByRole("link", { name: /Bench labs/ }),
    ).toBeNull();

    // 3. Bench labs only
    catalogOverrides.toolsForCourse = () => [];
    catalogOverrides.benchForCourse = () => [
      {
        id: "micropipette-gravimetric-verification",
        title: "Gravimetric verification",
        category: "wet-lab-biosafety",
        courseIds: ["bench-only-course"],
      },
    ];
    rerender(<LessonStudy {...props()} courseId="bench-only-course" />);
    const benchOnlyStrip = screen.getByRole("complementary", {
      name: "Paired bench labs",
    });
    expect(
      within(benchOnlyStrip).getByText("Paired bench labs"),
    ).toBeInTheDocument();
    expect(
      within(benchOnlyStrip).getByRole("link", { name: "Bench labs (1)" }),
    ).toHaveAttribute("href", "#/bench?course=bench-only-course");
    expect(
      within(benchOnlyStrip).queryByRole("link", { name: /Study tools/ }),
    ).toBeNull();

    // 4. Omitted when course has no mapped tools or bench protocols
    catalogOverrides.toolsForCourse = null;
    catalogOverrides.benchForCourse = null;
    rerender(<LessonStudy {...props()} courseId="unmapped-course-id" />);
    expect(screen.queryByRole("complementary")).toBeNull();
  });

  it("matches previousAttempt on both contentVersion and variant_id and omits contradictory aria-pressed on Mark as read", () => {
    const lessonWithVariant: Lesson = {
      ...lesson,
      questions: [
        {
          id: "q-variant",
          type: "single_choice",
          prompt: "Choose the matched control.",
          options: ["Vehicle", "Untreated"],
          points: 1,
          learning_objective_ids: [],
          assessment_role: "formative",
          variant_id: "v2",
        },
      ],
    };
    const baseAttempt = {
      id: "att-1",
      course_id: "cell-biology",
      question_id: "q-variant",
      content_version: "0.2.0",
      response: { response: 0, variant_id: "v2" },
      score: 1,
      effective_score: 1,
      max_score: 1,
      appeal: null,
      result: {
        score: 1,
        max_score: 1,
        correct: true,
        assessment_role: "formative" as const,
        grading_policy_version: "practice-v1",
        feedback: {
          diagnosis: "correct_result_reasoning_not_assessed",
          next_step: "Proceed.",
          lesson_id: "lesson-one",
          reasoning_assessed: false,
          misconception: null,
          provisional: false,
        },
      },
      objective_ids: [],
      created_at: "2026-10-22T12:00:00Z",
    };

    const { rerender } = render(
      <LessonStudy
        {...props()}
        contentVersion="0.2.0"
        completed
        lesson={lessonWithVariant}
        attempts={[
          { ...baseAttempt, id: "old-version", content_version: "0.1.0" },
          {
            ...baseAttempt,
            id: "wrong-variant",
            response: { response: 0, variant_id: "v1" },
          },
        ]}
      />,
    );

    const markReadBtn = screen.getByRole("button", {
      name: "Marked as read — undo",
    });
    expect(markReadBtn).not.toHaveAttribute("aria-pressed");
    expect(
      screen.queryByText("Correct result. Reasoning has not been assessed."),
    ).toBeNull();

    rerender(
      <LessonStudy
        {...props()}
        contentVersion="0.2.0"
        completed
        lesson={lessonWithVariant}
        attempts={[baseAttempt]}
      />,
    );
    expect(
      screen.getByText("Correct result. Reasoning has not been assessed."),
    ).toBeInTheDocument();
  });
});
