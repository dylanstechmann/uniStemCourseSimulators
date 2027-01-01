import { act, render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { api } from "../api";
import type { Attempt, PracticeAssessment } from "../types";
import { PracticeAssessmentView } from "./PracticeAssessmentView";

const practiceSet: PracticeAssessment = {
  course_id: "cell-biology",
  assessment_id: "week-8-review",
  title: "Week 8 cumulative review practice (ungraded; not a midterm)",
  content_version: "0.9.1",
  points: 1,
  questions: [
    {
      id: "control-check",
      type: "single_choice",
      prompt: "Which comparison is the matched vehicle control?",
      options: ["Vehicle", "Active compound"],
      points: 1,
      learning_objective_ids: ["controls"],
      assessment_role: "formative",
    },
  ],
};

const attempt: Attempt = {
  id: "attempt-1",
  course_id: "cell-biology",
  question_id: "control-check",
  content_version: "0.9.1",
  response: { response: 0 },
  score: 1,
  effective_score: 1,
  max_score: 1,
  appeal: null,
  result: {
    score: 1,
    max_score: 1,
    correct: true,
    assessment_role: "formative",
    grading_policy_version: "practice-v1",
    feedback: {
      diagnosis: "correct_result_reasoning_not_assessed",
      next_step: "Explain which conditions the vehicle controls.",
      lesson_id: "cell-biology-4",
      reasoning_assessed: false,
      misconception: null,
      provisional: false,
    },
  },
  objective_ids: ["controls"],
  created_at: "2026-10-06T12:00:00Z",
};

describe("public cumulative practice set", () => {
  beforeEach(() => {
    vi.spyOn(api, "practiceAssessment").mockResolvedValue(practiceSet);
  });

  afterEach(() => {
    vi.restoreAllMocks();
  });

  it("loads answer-free questions and saves a formative attempt with feedback", async () => {
    const onSubmit = vi.fn().mockResolvedValue(attempt);
    render(
      <PracticeAssessmentView
        courseId="cell-biology"
        assessmentId="week-8-review"
        enabled
        attempts={[]}
        onSubmit={onSubmit}
        onAppeal={vi.fn()}
        onClose={vi.fn()}
      />,
    );
    const user = userEvent.setup();
    expect(
      await screen.findByRole("heading", {
        name: "Week 8 cumulative review practice (ungraded; not a midterm)",
      }),
    ).toBeTruthy();
    expect(
      screen.getByText(/not a midterm or other summative exam/i),
    ).toBeTruthy();
    await user.click(screen.getByRole("radio", { name: "Vehicle" }));
    await user.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );
    expect(onSubmit).toHaveBeenCalledWith(
      "control-check",
      0,
      undefined,
      undefined,
    );
    expect(
      await screen.findByText(
        "Correct result. Reasoning has not been assessed.",
      ),
    ).toBeTruthy();
  });

  it("matches previousAttempt only when both content_version and variant_id match", async () => {
    const variantPracticeSet: PracticeAssessment = {
      ...practiceSet,
      questions: [
        {
          ...practiceSet.questions[0],
          variant_id: "variant-b",
        },
      ],
    };
    vi.mocked(api.practiceAssessment).mockResolvedValue(variantPracticeSet);

    const wrongVersionAttempt: Attempt = {
      ...attempt,
      id: "att-old-ver",
      content_version: "0.8.0",
      response: { response: 0, variant_id: "variant-b" },
    };
    const wrongVariantAttempt: Attempt = {
      ...attempt,
      id: "att-wrong-var",
      content_version: "0.9.1",
      response: { response: 0, variant_id: "variant-a" },
    };
    const matchingAttempt: Attempt = {
      ...attempt,
      id: "att-match",
      content_version: "0.9.1",
      response: { response: 0, variant_id: "variant-b" },
    };

    const { rerender } = render(
      <PracticeAssessmentView
        courseId="cell-biology"
        assessmentId="week-8-review"
        enabled
        attempts={[wrongVersionAttempt, wrongVariantAttempt]}
        onSubmit={vi.fn()}
        onAppeal={vi.fn()}
        onClose={vi.fn()}
      />,
    );
    await screen.findByRole("heading", { name: variantPracticeSet.title });
    expect(
      screen.queryByText("Correct result. Reasoning has not been assessed."),
    ).toBeNull();

    rerender(
      <PracticeAssessmentView
        courseId="cell-biology"
        assessmentId="week-8-review"
        enabled
        attempts={[wrongVersionAttempt, wrongVariantAttempt, matchingAttempt]}
        onSubmit={vi.fn()}
        onAppeal={vi.fn()}
        onClose={vi.fn()}
      />,
    );
    expect(
      screen.getByText("Correct result. Reasoning has not been assessed."),
    ).toBeInTheDocument();
  });

  it("aborts in-flight practiceAssessment requests on assessmentId switch and unmount without role=alert", async () => {
    const signals: AbortSignal[] = [];
    let resolveStale!: (value: PracticeAssessment) => void;
    vi.spyOn(api, "practiceAssessment")
      .mockImplementationOnce(
        (_courseId, _assessmentId, options) =>
          new Promise<PracticeAssessment>((_resolve, reject) => {
            if (options?.signal) {
              signals.push(options.signal);
              options.signal.addEventListener("abort", () => {
                reject(new DOMException("Aborted", "AbortError"));
              });
            }
          }),
      )
      .mockImplementationOnce(
        (_courseId, _assessmentId, options) =>
          new Promise<PracticeAssessment>((resolve) => {
            if (options?.signal) signals.push(options.signal);
            resolveStale = resolve;
          }),
      )
      .mockImplementationOnce(
        (_courseId, _assessmentId, options) =>
          new Promise<PracticeAssessment>((_resolve, reject) => {
            if (options?.signal) {
              signals.push(options.signal);
              options.signal.addEventListener("abort", () => {
                reject(new DOMException("Aborted", "AbortError"));
              });
            }
          }),
      );

    const { rerender, unmount } = render(
      <PracticeAssessmentView
        courseId="cell-biology"
        assessmentId="week-8-review"
        enabled
        attempts={[]}
        onSubmit={vi.fn()}
        onAppeal={vi.fn()}
        onClose={vi.fn()}
      />,
    );

    expect(signals).toHaveLength(1);
    expect(signals[0].aborted).toBe(false);

    // Switch assessmentId while first fetch is pending -> aborts signal[0] without showing role="alert"
    rerender(
      <PracticeAssessmentView
        courseId="cell-biology"
        assessmentId="week-9-review"
        enabled
        attempts={[]}
        onSubmit={vi.fn()}
        onAppeal={vi.fn()}
        onClose={vi.fn()}
      />,
    );

    expect(signals[0].aborted).toBe(true);
    expect(signals).toHaveLength(2);
    expect(screen.queryByRole("alert")).toBeNull();

    // Switch again to week-10-review -> aborts signal[1], then resolve stale week-9 payload late
    rerender(
      <PracticeAssessmentView
        courseId="cell-biology"
        assessmentId="week-10-review"
        enabled
        attempts={[]}
        onSubmit={vi.fn()}
        onAppeal={vi.fn()}
        onClose={vi.fn()}
      />,
    );
    expect(signals[1].aborted).toBe(true);
    expect(signals).toHaveLength(3);

    await act(async () => {
      resolveStale({
        ...practiceSet,
        assessment_id: "week-9-review",
        title: "Stale Week 9 practice",
      });
    });
    expect(screen.queryByText("Stale Week 9 practice")).toBeNull();
    expect(screen.queryByRole("alert")).toBeNull();

    // Unmounting while week-10-review is still pending aborts signal[2] cleanly
    unmount();
    expect(signals[2].aborted).toBe(true);
  });

  it("renders a role=alert error message on non-abort practiceAssessment rejection", async () => {
    vi.spyOn(api, "practiceAssessment").mockRejectedValueOnce(
      new Error("Practice set temporarily unavailable"),
    );
    render(
      <PracticeAssessmentView
        courseId="cell-biology"
        assessmentId="week-8-review"
        enabled
        attempts={[]}
        onSubmit={vi.fn()}
        onAppeal={vi.fn()}
        onClose={vi.fn()}
      />,
    );

    const alert = await screen.findByRole("alert");
    expect(alert).toHaveTextContent("Practice set temporarily unavailable");
    expect(
      screen.getByRole("heading", { name: "Practice set", level: 2 }),
    ).toBeInTheDocument();
  });
});

const multiQuestionPracticeSet: PracticeAssessment = {
  ...practiceSet,
  points: 3,
  questions: [
    practiceSet.questions[0],
    {
      id: "dilution-factor",
      type: "numeric",
      prompt: "Compute the dilution factor for the sample.",
      options: [],
      points: 1,
      learning_objective_ids: ["dilution"],
      assessment_role: "formative",
    },
    {
      id: "evidence-select",
      type: "multiple_select",
      prompt: "Select every valid evidence source.",
      options: ["Replicate", "Anecdote"],
      selection: "multiple",
      points: 1,
      learning_objective_ids: ["evidence"],
      assessment_role: "formative",
    },
  ],
};

function renderPracticeView(attempts: Attempt[] = [], onSubmit = vi.fn()) {
  return render(
    <PracticeAssessmentView
      courseId="cell-biology"
      assessmentId="week-8-review"
      enabled
      attempts={attempts}
      onSubmit={onSubmit}
      onAppeal={vi.fn()}
      onClose={vi.fn()}
    />,
  );
}

describe("practice set filters", () => {
  beforeEach(() => {
    vi.spyOn(api, "practiceAssessment").mockResolvedValue(
      multiQuestionPracticeSet,
    );
  });

  afterEach(() => {
    vi.restoreAllMocks();
  });

  it("filters by prompt text and objective ids, reports the visible count, and exposes labelled controls", async () => {
    const user = userEvent.setup();
    renderPracticeView();

    await screen.findByRole("heading", {
      name: multiQuestionPracticeSet.title,
    });
    expect(screen.getByRole("status")).toHaveTextContent(
      "Showing all 3 questions",
    );
    expect(
      screen.getByRole("searchbox", { name: "Search practice questions" }),
    ).toBeInTheDocument();
    const typeSelect = screen.getByRole("combobox", {
      name: "Question type",
    });
    // Only question types present in the set are offered
    expect(
      within(typeSelect).getByRole("option", { name: "All question types" }),
    ).toBeInTheDocument();
    expect(
      within(typeSelect).getByRole("option", { name: "Single choice" }),
    ).toBeInTheDocument();
    expect(
      within(typeSelect).getByRole("option", { name: "Numeric" }),
    ).toBeInTheDocument();
    expect(
      within(typeSelect).getByRole("option", { name: "Multiple select" }),
    ).toBeInTheDocument();
    expect(
      within(typeSelect).queryByRole("option", { name: "Graph" }),
    ).toBeNull();

    await user.type(
      screen.getByRole("searchbox", { name: "Search practice questions" }),
      "vehicle",
    );
    expect(screen.getByRole("status")).toHaveTextContent(
      "Showing 1 of 3 questions",
    );
    expect(
      screen.getByRole("heading", { name: "Question 1 of 3" }),
    ).toBeVisible();
    expect(screen.getByText("Question 2 of 3")).not.toBeVisible();
    expect(
      screen.getByRole("button", { name: "Clear filters" }),
    ).toBeInTheDocument();
  });

  it("matches learning objective ids, filters by question type, clears filters, and restores focus", async () => {
    const user = userEvent.setup();
    renderPracticeView();
    await screen.findByRole("heading", {
      name: multiQuestionPracticeSet.title,
    });

    const search = screen.getByRole("searchbox", {
      name: "Search practice questions",
    });
    // "controls" is a learning objective id, not part of any prompt
    await user.type(search, "controls");
    expect(screen.getByRole("status")).toHaveTextContent(
      "Showing 1 of 3 questions",
    );
    expect(
      screen.getByRole("heading", { name: "Question 1 of 3" }),
    ).toBeVisible();

    await user.click(screen.getByRole("button", { name: "Clear filters" }));
    expect(search).toHaveValue("");
    expect(search).toHaveFocus();
    expect(screen.getByRole("status")).toHaveTextContent(
      "Showing all 3 questions",
    );

    await user.selectOptions(
      screen.getByRole("combobox", { name: "Question type" }),
      "multiple_select",
    );
    expect(screen.getByRole("status")).toHaveTextContent(
      "Showing 1 of 3 questions",
    );
    expect(
      screen.getByRole("heading", { name: "Question 3 of 3" }),
    ).toBeVisible();
    expect(
      screen.queryByRole("heading", { name: "Question 1 of 3" }),
    ).toBeNull();
  });

  it("shows an empty-result message and no questions when nothing matches", async () => {
    const user = userEvent.setup();
    const { container } = renderPracticeView();
    await screen.findByRole("heading", {
      name: multiQuestionPracticeSet.title,
    });

    await user.type(
      screen.getByRole("searchbox", { name: "Search practice questions" }),
      "zzz-nothing",
    );
    expect(screen.getByRole("status")).toHaveTextContent(
      "Showing 0 of 3 questions",
    );
    expect(
      screen.getByText(
        /No practice questions match the current filters\. Clear filters to review all 3 questions\./,
      ),
    ).toBeInTheDocument();
    expect(screen.queryAllByRole("heading", { level: 3 })).toHaveLength(0);
    // Items stay mounted (answers preserved) but are hidden from assistive tech
    expect(
      container.querySelectorAll(".practice-set-item[hidden]"),
    ).toHaveLength(3);
  });

  it("toggles the unattempted-only filter with aria-pressed and keeps attempts out of hidden questions", async () => {
    const user = userEvent.setup();
    renderPracticeView([attempt]);
    await screen.findByRole("heading", {
      name: multiQuestionPracticeSet.title,
    });

    const toggle = screen.getByRole("button", { name: "Unattempted only" });
    expect(toggle).toHaveAttribute("aria-pressed", "false");
    await user.click(toggle);
    expect(toggle).toHaveAttribute("aria-pressed", "true");
    expect(screen.getByRole("status")).toHaveTextContent(
      "Showing 2 of 3 questions",
    );
    expect(
      screen.queryByRole("heading", { name: "Question 1 of 3" }),
    ).toBeNull();
    expect(
      screen.getByRole("heading", { name: "Question 2 of 3" }),
    ).toBeVisible();

    await user.click(toggle);
    expect(toggle).toHaveAttribute("aria-pressed", "false");
    expect(screen.getByRole("status")).toHaveTextContent(
      "Showing all 3 questions",
    );
  });

  it("keeps submitting practice attempts working while a filter is applied", async () => {
    const user = userEvent.setup();
    const onSubmit = vi.fn().mockResolvedValue(attempt);
    renderPracticeView([], onSubmit);
    await screen.findByRole("heading", {
      name: multiQuestionPracticeSet.title,
    });

    await user.type(
      screen.getByRole("searchbox", { name: "Search practice questions" }),
      "vehicle",
    );
    await user.click(screen.getByRole("radio", { name: "Vehicle" }));
    await user.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );
    expect(onSubmit).toHaveBeenCalledWith(
      "control-check",
      0,
      undefined,
      undefined,
    );
    expect(
      await screen.findByText(
        "Correct result. Reasoning has not been assessed.",
      ),
    ).toBeInTheDocument();
  });
});
