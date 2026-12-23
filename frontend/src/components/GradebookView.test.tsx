import { render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it } from "vitest";
import type { Attempt, Course, Gradebook } from "../types";
import { GradebookView } from "./GradebookView";

describe("practice gradebook API contract", () => {
  it("renders a scalar limitations notice and persisted attempt evidence", () => {
    const gradebook: Gradebook = {
      course_id: "cell-biology",
      assessment_role: "formative",
      aggregation: "best practice result per question",
      score: 1,
      manual_override_count: 0,
      max_score: 4,
      attempt_count: 1,
      objective_evidence_policy: {
        version: "practice-evidence-v1",
        minimum_distinct_items: 3,
        minimum_item_coverage: 0.8,
        minimum_performance: 0.8,
      },
      objective_evidence: {
        "cell-biology-lo-1": {
          attempts: 1,
          correct_results: 1,
          attempted_items: 1,
          item_count: 3,
          best_score: 1,
          best_possible_score: 1,
          performance: 1,
          status: "insufficient_evidence",
        },
        "cell-biology-lo-2": {
          attempts: 0,
          correct_results: 0,
          attempted_items: 0,
          item_count: 0,
          best_score: 0,
          best_possible_score: 0,
          performance: null,
          status: "no_items",
        },
      },
      limitations:
        "Practice results do not establish reasoning, mastery, or course completion.",
      course_grade: {
        score_percent: 88.5,
        category_scores: { homework: 88.5, exams: null },
        active_weight: 0.6,
        policy_version: "weighted-grade-v1",
        manual_override_count: 1,
        status: "in_progress",
        explanation: "The current percentage uses the configured policy.",
      },
    };
    const course: Course = {
      id: "cell-biology",
      title: "Foundations of Cell and Molecular Biology",
      description: "Reason about cell experiments.",
      domain: "Life sciences",
      level: "Year 1",
      maturity: "partial",
      version: "0.1",
      lesson_count: 4,
      limitations: ["This partial package is not a semester course."],
      prerequisites: {
        course_ids: [],
        recommended_course_ids: [],
        concurrent_course_ids: [],
        knowledge: [],
        statement: "Review basic molecular structure.",
      },
      outcomes: [
        {
          id: "cell-biology-lo-1",
          description: "Relate macromolecular structure to function.",
          bloom: "analyze",
        },
      ],
      lesson_objectives: [],
      modules: [],
      weeks: [],
      syllabus_markdown: "Original partial syllabus.",
      license: "CC-BY-4.0",
      review_status: {},
      assessment_policy: {},
    };
    const attempt: Attempt = {
      id: "attempt-1",
      course_id: "cell-biology",
      question_id: "cell-biology-q-1",
      content_version: "0.1",
      response: { response: 0, variant_id: "surface-residue-substitution" },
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
          hint: "Identify the interaction that changes.",
          misconception: null,
          next_step: "Explain the mechanism using the lesson.",
          lesson_id: "cell-biology-1",
          reasoning_assessed: false,
          provisional: false,
        },
      },
      objective_ids: ["cell-biology-lo-1"],
      created_at: "2026-10-05T12:00:00Z",
    };
    render(
      <GradebookView
        gradebook={gradebook}
        course={course}
        attempts={[attempt]}
      />,
    );
    expect(screen.getByText(gradebook.limitations)).toBeInTheDocument();
    expect(
      screen.getByRole("heading", { name: "Current weighted course grade" }),
    ).toBeInTheDocument();
    expect(
      screen.getByText(/88.5% under the configured assessment policy/),
    ).toBeInTheDocument();
    expect(screen.getByText("exams: —")).toBeInTheDocument();
    expect(screen.getByText("1 / 4 practice points")).toBeInTheDocument();
    const evidenceTable = screen.getAllByRole("table")[0];
    expect(
      within(evidenceTable).getByRole("rowheader", {
        name: "Relate macromolecular structure to function.",
      }),
    ).toBeInTheDocument();
    expect(within(evidenceTable).getByText("1 / 3")).toBeInTheDocument();
    expect(
      within(evidenceTable).getByText("insufficient evidence"),
    ).toBeInTheDocument();
    expect(
      within(evidenceTable).getByRole("rowheader", {
        name: "cell-biology-lo-2",
      }),
    ).toBeInTheDocument();
    expect(within(evidenceTable).getByText("no items")).toBeInTheDocument();
    expect(screen.getByText(/at least 3 distinct items/)).toBeInTheDocument();
    const attemptsTable = screen.getAllByRole("table")[1];
    expect(within(attemptsTable).getAllByRole("row")).toHaveLength(2);
    expect(
      within(attemptsTable).getByRole("rowheader", {
        name: /Variant: surface-residue-substitution/,
      }),
    ).toBeInTheDocument();
    expect(
      within(attemptsTable).getByText("Feedback details"),
    ).toBeInTheDocument();
    expect(
      within(attemptsTable).getByRole("link", {
        name: "Review lesson and feedback",
      }),
    ).toHaveAttribute("href", "#/course/cell-biology/lesson/cell-biology-1");
    expect(
      screen.getByText(/not a course grade, mastery certification/),
    ).toBeInTheDocument();
    expect(
      screen.getByText(
        /Instructor adjustments applied to saved submissions: 1/,
      ),
    ).toBeInTheDocument();
  });

  it("shows distinct practice coverage progress and filters objectives by indicator status", async () => {
    const user = userEvent.setup();
    const course: Course = {
      id: "physics-em",
      title: "Physics: Electricity & Magnetism",
      description: "Fields and circuits.",
      domain: "Physics",
      level: "Year 1",
      maturity: "partial",
      version: "0.9.0",
      lesson_count: 2,
      limitations: [],
      prerequisites: {
        course_ids: [],
        recommended_course_ids: [],
        concurrent_course_ids: [],
        knowledge: [],
        statement: "",
      },
      outcomes: [
        {
          id: "obj-met",
          description: "Calculate parallel-plate capacitance and energy.",
          bloom: "apply",
        },
        {
          id: "obj-needs",
          description: "Analyze RC transient decay curves.",
          bloom: "analyze",
        },
        {
          id: "obj-empty",
          description: "Unassessed exploratory objective.",
          bloom: "understand",
        },
      ],
      lesson_objectives: [],
      modules: [],
      weeks: [],
      syllabus_markdown: "Syllabus.",
      license: "CC-BY-4.0",
      review_status: {},
      assessment_policy: {},
    };
    const gradebook: Gradebook = {
      course_id: course.id,
      assessment_role: "formative",
      aggregation: "best practice result per question",
      score: 4,
      max_score: 6,
      attempt_count: 5,
      manual_override_count: 0,
      objective_evidence_policy: {
        version: "practice-evidence-v1",
        minimum_distinct_items: 3,
        minimum_item_coverage: 0.8,
        minimum_performance: 0.8,
      },
      objective_evidence: {
        "obj-met": {
          attempts: 4,
          correct_results: 4,
          attempted_items: 3,
          item_count: 3,
          best_score: 3,
          best_possible_score: 3,
          performance: 1,
          status: "provisional_practice_mastery",
        },
        "obj-needs": {
          attempts: 1,
          correct_results: 1,
          attempted_items: 1,
          item_count: 3,
          best_score: 1,
          best_possible_score: 1,
          performance: 1,
          status: "insufficient_evidence",
        },
        "obj-empty": {
          attempts: 0,
          correct_results: 0,
          attempted_items: 0,
          item_count: 0,
          best_score: 0,
          best_possible_score: 0,
          performance: null,
          status: "no_items",
        },
      },
      limitations: "Practice evidence is not a grade.",
    };

    render(
      <GradebookView gradebook={gradebook} course={course} attempts={[]} />,
    );

    const progressBar = screen.getByRole("progressbar", {
      name: "Distinct practice coverage: 4 of 6 distinct items attempted (67%) · 1 of 3 provisional indicators met",
    });
    expect(progressBar).toHaveAttribute("value", "4");
    expect(progressBar).toHaveAttribute("max", "6");
    expect(
      screen.getByText(/This is a study signal, not a mastery certification\./),
    ).toBeInTheDocument();

    const filterGroup = screen.getByRole("group", {
      name: "Filter objectives by practice status",
    });
    const allBtn = within(filterGroup).getByRole("button", {
      name: "All objectives (3)",
    });
    const needsBtn = within(filterGroup).getByRole("button", {
      name: "Needs practice (2)",
    });
    const metBtn = within(filterGroup).getByRole("button", {
      name: "Indicator met (1)",
    });
    expect(allBtn).toHaveAttribute("aria-pressed", "true");
    expect(needsBtn).toHaveAttribute("aria-pressed", "false");
    expect(metBtn).toHaveAttribute("aria-pressed", "false");

    await user.click(metBtn);
    expect(metBtn).toHaveAttribute("aria-pressed", "true");
    expect(allBtn).toHaveAttribute("aria-pressed", "false");
    let table = screen.getByRole("table");
    expect(within(table).getAllByRole("row")).toHaveLength(2);
    expect(
      within(table).getByRole("rowheader", {
        name: "Calculate parallel-plate capacitance and energy.",
      }),
    ).toBeInTheDocument();
    expect(
      within(table).queryByRole("rowheader", {
        name: "Analyze RC transient decay curves.",
      }),
    ).toBeNull();

    await user.click(needsBtn);
    expect(needsBtn).toHaveAttribute("aria-pressed", "true");
    table = screen.getByRole("table");
    expect(within(table).getAllByRole("row")).toHaveLength(3);
    expect(
      within(table).queryByRole("rowheader", {
        name: "Calculate parallel-plate capacitance and energy.",
      }),
    ).toBeNull();
    expect(
      within(table).getByRole("rowheader", {
        name: "Analyze RC transient decay curves.",
      }),
    ).toBeInTheDocument();

    await user.click(allBtn);
    expect(within(screen.getByRole("table")).getAllByRole("row")).toHaveLength(
      4,
    );
  });

  it("shows a concise status message instead of an empty tbody when a filter yields zero rows", async () => {
    const user = userEvent.setup();
    const course = {
      id: "physics-em",
      outcomes: [],
      lesson_objectives: [],
    } as unknown as Course;
    const baseGradebook: Gradebook = {
      course_id: "physics-em",
      assessment_role: "formative",
      aggregation: "best result per question",
      score: 0,
      max_score: 3,
      attempt_count: 0,
      manual_override_count: 0,
      objective_evidence_policy: {
        version: "practice-evidence-v1",
        minimum_distinct_items: 3,
        minimum_item_coverage: 0.8,
        minimum_performance: 0.8,
      },
      objective_evidence: {
        "obj-1": {
          attempts: 0,
          correct_results: 0,
          attempted_items: 0,
          item_count: 3,
          best_score: 0,
          best_possible_score: 0,
          performance: null,
          status: "insufficient_evidence",
        },
      },
      limitations: "Practice only.",
    };

    const { rerender } = render(
      <GradebookView gradebook={baseGradebook} course={course} attempts={[]} />,
    );

    await user.click(screen.getByRole("button", { name: "Indicator met (0)" }));
    expect(screen.queryByRole("table")).toBeNull();
    expect(screen.getByRole("status")).toHaveTextContent(
      /No objectives meet the provisional practice indicator yet/,
    );

    // When all objectives are met and "Needs practice (0)" is selected
    rerender(
      <GradebookView
        gradebook={{
          ...baseGradebook,
          objective_evidence: {
            "obj-1": {
              attempts: 3,
              correct_results: 3,
              attempted_items: 3,
              item_count: 3,
              best_score: 3,
              best_possible_score: 3,
              performance: 1,
              status: "provisional_practice_mastery",
            },
          },
        }}
        course={course}
        attempts={[]}
      />,
    );
    await user.click(
      screen.getByRole("button", { name: "Needs practice (0)" }),
    );
    expect(screen.queryByRole("table")).toBeNull();
    expect(screen.getByRole("status")).toHaveTextContent(
      /All listed objectives currently meet the provisional practice indicator/,
    );
  });

  it("omits the coverage progress bar and filters when no objective evidence exists", () => {
    const course = {
      id: "empty-course",
      outcomes: [],
      lesson_objectives: [],
    } as unknown as Course;
    const emptyGradebook: Gradebook = {
      course_id: "empty-course",
      assessment_role: "formative",
      aggregation: "best result per question",
      score: 0,
      max_score: 0,
      attempt_count: 0,
      manual_override_count: 0,
      objective_evidence_policy: {
        version: "practice-evidence-v1",
        minimum_distinct_items: 3,
        minimum_item_coverage: 0.8,
        minimum_performance: 0.8,
      },
      objective_evidence: {},
      limitations: "Practice only.",
    };

    render(
      <GradebookView
        gradebook={emptyGradebook}
        course={course}
        attempts={[]}
      />,
    );
    expect(screen.queryByRole("progressbar")).toBeNull();
    expect(
      screen.queryByRole("group", {
        name: "Filter objectives by practice status",
      }),
    ).toBeNull();
    expect(
      screen.getByText("No practice evidence recorded yet."),
    ).toBeInTheDocument();
  });
});
