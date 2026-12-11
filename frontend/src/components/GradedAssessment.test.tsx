import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { beforeEach, describe, expect, it, vi } from "vitest";
import { api } from "../api";
import type {
  GradedAssessment as GradedAssessmentData,
  GradedSubmissionAppeal,
  GradedSubmission,
} from "../types";
import { GradedAssessment } from "./GradedAssessment";

vi.mock("../api", () => ({
  api: {
    gradedAssessment: vi.fn(),
    submitGradedAssessment: vi.fn(),
  },
  errorMessage: (error: unknown) =>
    error instanceof Error ? error.message : "Request failed",
}));

const assessment: GradedAssessmentData = {
  course_id: "fixture-course",
  assessment_id: "homework-1",
  title: "Control analysis",
  content_version: "0.1.0",
  points: 2,
  attempts_used: 0,
  attempt_limit: 2,
  schedule_status: "open",
  questions: [
    {
      id: "choice",
      type: "single_choice",
      prompt: "Select the matched control.",
      options: ["Vehicle", "Active drug"],
      points: 2,
      learning_objective_ids: ["objective"],
      assessment_role: "graded",
    },
  ],
};

const submission: GradedSubmission = {
  id: "submission-1",
  course_id: "fixture-course",
  assessment_id: "homework-1",
  content_version: "0.1.0",
  attempt_number: 1,
  responses: { choice: { response: 0 } },
  results: [
    {
      question_id: "choice",
      score: 2,
      max_score: 2,
      feedback: {
        diagnosis: "correct_result_reasoning_not_assessed",
        hint: "Match the delivery conditions.",
        misconception: null,
        next_step: "Review the matched-control example.",
        lesson_id: "lesson-one",
        reasoning_assessed: false,
        provisional: false,
      },
    },
  ],
  score: 2,
  effective_score: 2,
  max_score: 2,
  score_percent: 100,
  effective_score_percent: 100,
  submitted_at: "2026-10-06T12:00:00Z",
  appeal: null,
};

describe("graded assignment submission", () => {
  beforeEach(() => vi.clearAllMocks());

  it("loads safe questions and shows persisted deterministic feedback", async () => {
    vi.mocked(api.gradedAssessment).mockResolvedValue(assessment);
    vi.mocked(api.submitGradedAssessment).mockResolvedValue(submission);
    const onSubmitted = vi.fn(async () => undefined);
    const user = userEvent.setup();
    render(
      <GradedAssessment
        courseId="fixture-course"
        assessmentId="homework-1"
        enabled
        history={[]}
        onSubmitted={onSubmitted}
        onAppeal={vi.fn(async () => {
          throw new Error("No appeal expected in this test");
        })}
      />,
    );

    await screen.findByText("Select the matched control.");
    await user.click(screen.getByRole("radio", { name: "Vehicle" }));
    await user.click(screen.getByRole("button", { name: "Submit assignment" }));

    await waitFor(() =>
      expect(api.submitGradedAssessment).toHaveBeenCalledWith(
        "fixture-course",
        "homework-1",
        { choice: { response: 0 } },
        undefined,
      ),
    );
    expect(onSubmitted).toHaveBeenCalledWith(submission);
    expect(
      await screen.findByRole("heading", { name: /Attempt 1/ }),
    ).toBeInTheDocument();
    expect(
      screen.getByText(/correct result reasoning not assessed/),
    ).toBeInTheDocument();
  });

  it("counts a saved attempt and closes the form at the attempt limit", async () => {
    // Regression found by the protected-assignment browser QA: the header kept showing
    // "attempts used: 0" and the form stayed open after the last allowed attempt.
    vi.mocked(api.gradedAssessment).mockResolvedValue({
      ...assessment,
      attempt_limit: 1,
    });
    vi.mocked(api.submitGradedAssessment).mockResolvedValue(submission);
    const user = userEvent.setup();
    render(
      <GradedAssessment
        courseId="fixture-course"
        assessmentId="homework-1"
        enabled
        history={[]}
        onSubmitted={vi.fn(async () => undefined)}
        onAppeal={vi.fn(async () => {
          throw new Error("No appeal expected in this test");
        })}
      />,
    );

    expect(
      await screen.findByText(/attempts used: 0 of 1/),
    ).toBeInTheDocument();
    await user.click(screen.getByRole("radio", { name: "Vehicle" }));
    await user.click(screen.getByRole("button", { name: "Submit assignment" }));

    expect(
      await screen.findByText(/attempts used: 1 of 1/),
    ).toBeInTheDocument();
    expect(
      screen.getByText("The configured attempt limit has been reached."),
    ).toBeInTheDocument();
    expect(
      screen.queryByRole("button", { name: "Submit assignment" }),
    ).not.toBeInTheDocument();
  });

  it("submits the assigned form token and requires loading the next form for a retake", async () => {
    vi.mocked(api.gradedAssessment)
      .mockResolvedValueOnce({
        ...assessment,
        assignment_token: "assignment-token-1",
        questions: [{ ...assessment.questions[0], variant_id: "base" }],
      })
      .mockResolvedValueOnce({
        ...assessment,
        attempts_used: 1,
        assignment_token: "assignment-token-2",
        questions: [
          {
            ...assessment.questions[0],
            prompt: "Select the alternate control.",
            variant_id: "alternate",
          },
        ],
      });
    vi.mocked(api.submitGradedAssessment).mockResolvedValue(submission);
    const user = userEvent.setup();
    render(
      <GradedAssessment
        courseId="fixture-course"
        assessmentId="homework-1"
        enabled
        history={[]}
        onSubmitted={vi.fn(async () => undefined)}
        onAppeal={vi.fn(async () => {
          throw new Error("No appeal expected in this test");
        })}
      />,
    );

    await screen.findByText("Select the matched control.");
    await user.click(screen.getByRole("radio", { name: "Vehicle" }));
    await user.click(screen.getByRole("button", { name: "Submit assignment" }));
    await waitFor(() =>
      expect(api.submitGradedAssessment).toHaveBeenCalledWith(
        "fixture-course",
        "homework-1",
        { choice: { response: 0 } },
        "assignment-token-1",
      ),
    );
    expect(
      await screen.findByRole("button", { name: "Load next attempt" }),
    ).toBeInTheDocument();
    expect(
      screen.queryByRole("button", { name: "Submit assignment" }),
    ).not.toBeInTheDocument();

    await user.click(screen.getByRole("button", { name: "Load next attempt" }));
    expect(
      await screen.findByText("Select the alternate control."),
    ).toBeInTheDocument();
    expect(api.gradedAssessment).toHaveBeenCalledTimes(2);
    expect(
      screen.getByRole("button", { name: "Submit assignment" }),
    ).toBeInTheDocument();
  });

  it("shows the attempt-limit notice after the last assigned form is submitted", async () => {
    vi.mocked(api.gradedAssessment).mockResolvedValue({
      ...assessment,
      attempt_limit: 1,
      assignment_token: "last-assignment-token",
      questions: [{ ...assessment.questions[0], variant_id: "base" }],
    });
    vi.mocked(api.submitGradedAssessment).mockResolvedValue(submission);
    const user = userEvent.setup();
    render(
      <GradedAssessment
        courseId="fixture-course"
        assessmentId="homework-1"
        enabled
        history={[]}
        onSubmitted={vi.fn(async () => undefined)}
        onAppeal={vi.fn(async () => {
          throw new Error("No appeal expected in this test");
        })}
      />,
    );

    await screen.findByText("Select the matched control.");
    await user.click(screen.getByRole("radio", { name: "Vehicle" }));
    await user.click(screen.getByRole("button", { name: "Submit assignment" }));
    expect(
      await screen.findByText("The configured attempt limit has been reached."),
    ).toBeInTheDocument();
    expect(
      screen.queryByRole("button", { name: "Submit assignment" }),
    ).not.toBeInTheDocument();
  });

  it("lets a learner request a separate human review of a saved assignment", async () => {
    vi.mocked(api.gradedAssessment).mockResolvedValue(assessment);
    const failed: GradedSubmission = {
      ...submission,
      score: 0,
      effective_score: 0,
      score_percent: 0,
      effective_score_percent: 0,
      results: [
        {
          ...submission.results[0],
          score: 0,
          feedback: {
            ...submission.results[0].feedback,
            diagnosis: "incorrect_result",
          },
        },
      ],
    };
    const appeal: GradedSubmissionAppeal = {
      id: "graded-appeal-1",
      submission_id: failed.id,
      course_id: "fixture-course",
      assessment_id: "homework-1",
      attempt_number: 1,
      reason: "The selected answer matches the stated comparison.",
      status: "open",
      decision: null,
      review_note: null,
      original_score: 0,
      effective_score: 0,
      max_score: 2,
      created_at: "2026-10-06T12:05:00Z",
      reviewed_at: null,
    };
    const onAppeal = vi.fn(async () => appeal);
    const user = userEvent.setup();
    render(
      <GradedAssessment
        courseId="fixture-course"
        assessmentId="homework-1"
        enabled
        history={[failed]}
        onSubmitted={vi.fn(async () => undefined)}
        onAppeal={onAppeal}
      />,
    );

    await screen.findByText("Select the matched control.");
    await user.type(
      screen.getByLabelText("Request human review"),
      appeal.reason,
    );
    await user.click(
      screen.getByRole("button", { name: "Send for human review" }),
    );

    await waitFor(() =>
      expect(onAppeal).toHaveBeenCalledWith(failed.id, appeal.reason),
    );
    expect(screen.getByText(/Automatic score: 0 \/ 2/)).toBeInTheDocument();
  });
  it("uses value-only help for a unitless numeric question", async () => {
    vi.mocked(api.gradedAssessment).mockResolvedValue({
      ...assessment,
      questions: [
        {
          id: "numeric",
          type: "numeric",
          prompt: "Report the calculated rate.",
          options: [],
          unit: undefined,
          significant_figures: 3,
          points: 2,
          learning_objective_ids: ["objective"],
          assessment_role: "graded",
        },
      ],
    });
    render(
      <GradedAssessment
        courseId="fixture-course"
        assessmentId="homework-1"
        enabled
        history={[]}
        onSubmitted={vi.fn()}
        onAppeal={vi.fn()}
      />,
    );
    await screen.findByText("Report the calculated rate.");
    expect(
      screen.getByText(/Report exactly 3 significant figures/),
    ).toHaveTextContent("Enter the value only.");
  });

  it("uses value-only help and placeholder for a unitless data field", async () => {
    vi.mocked(api.gradedAssessment).mockResolvedValue({
      ...assessment,
      questions: [
        {
          id: "data",
          type: "data_interpretation",
          prompt: "Calculate and choose.",
          options: [],
          points: 2,
          learning_objective_ids: ["objective"],
          assessment_role: "graded",
          response_fields: [
            {
              id: "value",
              type: "numeric",
              prompt: "Calculate the value.",
              options: [],
              unit: "",
              points: 1,
              significant_figures: 3,
            },
            {
              id: "choice",
              type: "single_choice",
              prompt: "Choose the better claim.",
              options: ["A", "B"],
              points: 1,
            },
          ],
        },
      ],
    });
    render(
      <GradedAssessment
        courseId="fixture-course"
        assessmentId="homework-1"
        enabled
        history={[]}
        onSubmitted={vi.fn()}
        onAppeal={vi.fn()}
      />,
    );
    await screen.findByText("Calculate and choose.");
    const input = screen.getByPlaceholderText("Value");
    expect(input).toBeInTheDocument();
    expect(
      document.getElementById(input.getAttribute("aria-describedby")!),
    ).toHaveTextContent("no separate unit; enter the value only");
  });
});
