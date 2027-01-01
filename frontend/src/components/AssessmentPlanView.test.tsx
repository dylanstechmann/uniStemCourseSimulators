import { fireEvent, render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it, vi } from "vitest";
import type { AssessmentPlan } from "../types";
import { AssessmentPlanView } from "./AssessmentPlanView";

describe("versioned assessment plan", () => {
  it("keeps formative practice separate from a course grade", () => {
    const plan: AssessmentPlan = {
      course_id: "cell-biology",
      content_version: "0.3.2",
      grading_mode: "formative-only",
      course_grade_status: "not_configured",
      categories: [],
      category_aggregation: "points",
      attempt_policy: "Practice retries are unlimited.",
      solution_release: "After an attempt.",
      late_policy: "There are no course deadlines.",
      appeals: "Request human review of a saved practice attempt.",
      assessments: [
        {
          id: "week-one-practice",
          title: "Molecular structure practice",
          type: "practice",
          mode: "practice",
          category_id: null,
          week: 1,
          points: 4,
          item_count: 2,
          objective_count: 1,
          release_at: null,
          due_at: null,
          attempt_limit: null,
          attempt_scoring: "highest",
          schedule_status: "practice",
        },
      ],
    };
    const onOpenPractice = vi.fn();
    render(<AssessmentPlanView plan={plan} onOpenPractice={onOpenPractice} />);
    expect(
      screen.getByRole("heading", { name: "Course assessment plan" }),
    ).toBeTruthy();
    expect(screen.getByText(/No course grade is configured/)).toBeTruthy();
    expect(screen.getByText("Molecular structure practice")).toBeTruthy();
    const table = screen.getByRole("table");
    expect(
      within(table).getByRole("columnheader", { name: "Due" }),
    ).toBeTruthy();
    expect(
      within(table).getAllByRole("cell", { name: "practice" }),
    ).toHaveLength(2);
    fireEvent.click(screen.getByRole("button", { name: "Open practice set" }));
    expect(onOpenPractice).toHaveBeenCalledWith("week-one-practice");
  });

  it("opens an available graded activity from its versioned schedule", () => {
    const plan: AssessmentPlan = {
      course_id: "fixture-course",
      content_version: "0.2.0",
      grading_mode: "graded-course",
      course_grade_status: "configured_no_submissions",
      categories: [{ id: "homework", title: "Homework", weight: 1 }],
      category_aggregation: "points",
      attempt_policy: "Two attempts; highest score counts.",
      solution_release: "After the due time.",
      late_policy: "No late work.",
      appeals: "Request manual review.",
      assessments: [
        {
          id: "homework-1",
          title: "Control analysis",
          type: "homework",
          mode: "graded",
          category_id: "homework",
          week: 1,
          points: 2,
          item_count: 1,
          objective_count: 1,
          release_at: null,
          due_at: null,
          attempt_limit: 2,
          attempt_scoring: "highest",
          schedule_status: "open",
        },
      ],
    };
    const onOpen = vi.fn();
    render(<AssessmentPlanView plan={plan} onOpenAssessment={onOpen} />);
    fireEvent.click(screen.getByRole("button", { name: "Open assignment" }));
    expect(onOpen).toHaveBeenCalledWith("homework-1");
    expect(
      screen.getByText(/no graded submissions are saved yet/i),
    ).toBeInTheDocument();
  });

  it("states whether graded answers are protected or open", () => {
    const base: AssessmentPlan = {
      course_id: "demo",
      content_version: "0.1.0",
      grading_mode: "graded-course",
      course_grade_status: "configured_no_submissions",
      categories: [{ id: "homework", title: "Homework", weight: 1 }],
      category_aggregation: "points",
      attempt_policy: "Two attempts.",
      solution_release: "After the due time.",
      late_policy: "No late work.",
      appeals: "Request a review.",
      assessments: [],
    };
    const { rerender } = render(
      <AssessmentPlanView
        plan={{ ...base, assessment_protection: "open" }}
        onOpenPractice={vi.fn()}
      />,
    );
    expect(screen.getByText(/graded keys may be public/i)).toBeTruthy();
    rerender(
      <AssessmentPlanView
        plan={{ ...base, assessment_protection: "protected" }}
        onOpenPractice={vi.fn()}
      />,
    );
    expect(
      screen.getByText(/kept outside the public repository/i),
    ).toBeTruthy();
  });

  it("allows opening closed graded assignments to view results while keeping upcoming assignments disabled", () => {
    const plan: AssessmentPlan = {
      course_id: "fixture-course",
      content_version: "0.2.0",
      grading_mode: "graded-course",
      course_grade_status: "configured_with_submissions",
      categories: [{ id: "homework", title: "Homework", weight: 1 }],
      category_aggregation: "points",
      attempt_policy: "Two attempts; highest score counts.",
      solution_release: "After the due time.",
      late_policy: "No late work.",
      appeals: "Request manual review.",
      assessments: [
        {
          id: "homework-closed",
          title: "Past-deadline homework",
          type: "homework",
          mode: "graded",
          category_id: "homework",
          week: 1,
          points: 2,
          item_count: 1,
          objective_count: 1,
          release_at: "2026-01-01T00:00:00Z",
          due_at: "2026-01-08T00:00:00Z",
          attempt_limit: 2,
          attempt_scoring: "highest",
          schedule_status: "closed",
        },
        {
          id: "homework-upcoming",
          title: "Upcoming homework",
          type: "homework",
          mode: "graded",
          category_id: "homework",
          week: 2,
          points: 2,
          item_count: 1,
          objective_count: 1,
          release_at: "2027-01-01T00:00:00Z",
          due_at: "2027-01-08T00:00:00Z",
          attempt_limit: 2,
          attempt_scoring: "highest",
          schedule_status: "upcoming",
        },
      ],
    };
    const onOpen = vi.fn();
    render(<AssessmentPlanView plan={plan} onOpenAssessment={onOpen} />);

    const closedRow = screen.getByRole("row", {
      name: /Past-deadline homework/,
    });
    const viewResultsButton = within(closedRow).getByRole("button", {
      name: "View results",
    });
    expect(viewResultsButton).toBeEnabled();
    fireEvent.click(viewResultsButton);
    expect(onOpen).toHaveBeenCalledWith("homework-closed");

    const upcomingRow = screen.getByRole("row", { name: /Upcoming homework/ });
    const upcomingButton = within(upcomingRow).getByRole("button", {
      name: "Open assignment",
    });
    expect(upcomingButton).toBeDisabled();
  });
});

describe("assessment plan mode filter", () => {
  function mixedPlan(): AssessmentPlan {
    const base = {
      category_id: null,
      week: 1,
      points: 1,
      item_count: 1,
      objective_count: 1,
      release_at: null,
      due_at: null,
      attempt_limit: null,
      attempt_scoring: "highest" as const,
      schedule_status: "practice" as const,
    };
    return {
      course_id: "cell-biology",
      content_version: "0.9.1",
      grading_mode: "formative-only",
      course_grade_status: "not_configured",
      categories: [],
      category_aggregation: "points",
      attempt_policy: "Unlimited practice.",
      solution_release: "After an attempt.",
      late_policy: "No deadlines.",
      appeals: "Request human review.",
      assessments: [
        {
          ...base,
          id: "practice-one",
          title: "Molecular structure practice",
          type: "practice",
          mode: "practice",
        },
        {
          ...base,
          id: "homework-one",
          title: "Controls homework",
          type: "homework",
          mode: "graded",
          schedule_status: "open",
        },
        {
          ...base,
          id: "self-check",
          title: "Self check",
          type: "self",
          mode: "self-assessment",
        },
      ],
    };
  }

  it("filters activities by mode, reports the visible count, and clears back to all", async () => {
    const user = userEvent.setup();
    render(<AssessmentPlanView plan={mixedPlan()} onOpenPractice={vi.fn()} />);

    expect(screen.getByRole("status")).toHaveTextContent(
      "Showing all 3 activities",
    );
    const modeSelect = screen.getByRole("combobox", { name: "Activity mode" });
    expect(
      within(modeSelect).getByRole("option", { name: "All activities" }),
    ).toBeInTheDocument();
    expect(
      within(modeSelect).getByRole("option", { name: "Practice" }),
    ).toBeInTheDocument();
    expect(
      within(modeSelect).getByRole("option", { name: "Graded" }),
    ).toBeInTheDocument();

    await user.selectOptions(modeSelect, "graded");
    expect(screen.getByRole("status")).toHaveTextContent(
      "Showing 1 of 3 activities",
    );
    expect(
      screen.getByRole("row", { name: /Controls homework/ }),
    ).toBeInTheDocument();
    expect(
      screen.queryByRole("row", { name: /Molecular structure practice/ }),
    ).toBeNull();

    await user.selectOptions(modeSelect, "practice");
    expect(screen.getByRole("status")).toHaveTextContent(
      "Showing 1 of 3 activities",
    );
    expect(screen.queryByRole("row", { name: /Controls homework/ })).toBeNull();

    await user.click(screen.getByRole("button", { name: "Clear filter" }));
    expect(modeSelect).toHaveValue("all");
    expect(screen.getByRole("status")).toHaveTextContent(
      "Showing all 3 activities",
    );
    expect(screen.getAllByRole("row")).toHaveLength(4);
  });
});
