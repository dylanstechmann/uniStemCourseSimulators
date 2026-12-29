import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, describe, expect, it, vi } from "vitest";
import { api } from "../api";
import type {
  InstructorAppeal,
  InstructorGradedSubmissionAppeal,
} from "../types";
import { InstructorReview } from "./InstructorReview";

afterEach(() => vi.restoreAllMocks());

const appeal: InstructorAppeal = {
  id: "appeal-1",
  attempt_id: "attempt-1",
  course_id: "cell-biology",
  question_id: "cell-biology-1:check",
  reason: "Please reconsider whether my selected control is supported.",
  status: "open",
  decision: null,
  review_note: null,
  original_score: 0,
  effective_score: 0,
  max_score: 1,
  created_at: "2026-10-06T12:00:00Z",
  reviewed_at: null,
  learner: "learner@example.org",
  content_is_current: true,
  review_question: {
    id: "cell-biology-1:check",
    type: "single_choice",
    prompt: "Which condition controls for delivery-reagent effects?",
    options: ["Vehicle only", "Active treatment"],
    points: 1,
    learning_objective_ids: ["cell-biology-lo-1"],
    variant_id: "alternate-control",
    assessment_role: "formative",
  },
  question_prompt: "Which condition controls for delivery-reagent effects?",
  question_options: ["Vehicle only", "Active treatment"],
  response: { response: 1, variant_id: "alternate-control" },
  automatic_feedback: {
    score: 0,
    max_score: 1,
    correct: false,
    assessment_role: "formative",
    grading_policy_version: "practice-v10",
    feedback: {
      diagnosis: "incorrect_selection",
      hint: "Match the delivery process while omitting the active treatment.",
      misconception: "A vehicle control does not contain the active treatment.",
      next_step: "Compare the treatment and control conditions.",
      lesson_id: "cell-biology-1",
      reasoning_assessed: false,
      provisional: false,
    },
  },
  specification_pinned: true,
};

const gradedAppeal: InstructorGradedSubmissionAppeal = {
  id: "graded-appeal-1",
  submission_id: "submission-1",
  course_id: "fixture-course",
  assessment_id: "homework-1",
  attempt_number: 1,
  reason: "The selected answer matches the stated control conditions.",
  status: "open",
  decision: null,
  review_note: null,
  original_score: 0,
  effective_score: 0,
  max_score: 2,
  created_at: "2026-10-06T12:00:00Z",
  reviewed_at: null,
  learner: "learner@example.org",
  specification_verified: true,
  assessment_title: "Control analysis",
  questions: [
    {
      id: "choice",
      type: "single_choice",
      prompt: "Select a negative control.",
      options: ["Vehicle", "Active drug"],
      points: 2,
      learning_objective_ids: ["objective"],
      assessment_role: "graded",
    },
  ],
  responses: { choice: { response: 1 } },
  automatic_results: [
    {
      question_id: "choice",
      score: 0,
      max_score: 2,
      feedback: {
        diagnosis: "incorrect_result",
        hint: "Match all other conditions.",
        misconception: null,
        next_step: "Compare the experimental conditions.",
        lesson_id: "lesson-one",
        reasoning_assessed: false,
        provisional: false,
      },
    },
  ],
  specification_pinned: true,
};

describe("instructor appeal review", () => {
  it("shows the pinned variant's prompt, options, and answer before recording a decision", async () => {
    const list = vi.spyOn(api, "instructorAppeals").mockResolvedValue([appeal]);
    vi.spyOn(api, "instructorGradedAppeals").mockResolvedValue([]);
    const review = vi.spyOn(api, "reviewAppeal").mockResolvedValue(appeal);
    const user = userEvent.setup();
    render(<InstructorReview />);

    expect(
      await screen.findByText(appeal.review_question!.prompt),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("list", { name: "Question options" }),
    ).toHaveTextContent("Vehicle onlyActive treatment");
    expect(
      screen.getByText("Active treatment", { selector: ".submitted-response" }),
    ).toBeInTheDocument();

    await user.click(
      screen.getByRole("radio", { name: "Adjust practice score" }),
    );
    await user.clear(screen.getByLabelText(/Reviewed practice score/));
    await user.type(screen.getByLabelText(/Reviewed practice score/), "1");
    await user.type(
      screen.getByLabelText("Review note (visible to the learner)"),
      "The alternate response matches the question's stated control condition.",
    );
    await user.click(
      screen.getByRole("button", { name: "Record review decision" }),
    );

    expect(review).toHaveBeenCalledWith(
      "appeal-1",
      "adjusted",
      "The alternate response matches the question's stated control condition.",
      1,
    );
    await waitFor(() => expect(list).toHaveBeenCalledTimes(2));
  });

  it("allows only a decline when the pinned question is unavailable", async () => {
    const list = vi.spyOn(api, "instructorAppeals").mockResolvedValue([
      {
        ...appeal,
        content_is_current: false,
        review_question: null,
        question_prompt: null,
        question_options: null,
      },
    ]);
    vi.spyOn(api, "instructorGradedAppeals").mockResolvedValue([]);
    const review = vi.spyOn(api, "reviewAppeal").mockResolvedValue({
      ...appeal,
      status: "declined",
      decision: "declined",
    });
    const user = userEvent.setup();
    render(<InstructorReview />);

    expect(
      await screen.findByText(/unavailable or has changed/),
    ).toBeInTheDocument();
    const adjustRadio = screen.getByRole("radio", {
      name: "Adjust practice score",
    });
    const upholdRadio = screen.getByRole("radio", {
      name: "Uphold automatic score",
    });
    const declineRadio = screen.getByRole("radio", {
      name: "Decline request",
    });
    expect(adjustRadio).toBeDisabled();
    expect(adjustRadio).not.toBeChecked();
    expect(upholdRadio).toBeDisabled();
    expect(upholdRadio).not.toBeChecked();
    expect(declineRadio).toBeEnabled();
    expect(declineRadio).toBeChecked();

    await user.type(
      screen.getByLabelText("Review note (visible to the learner)"),
      "Original question content is no longer available for verification.",
    );
    await user.click(
      screen.getByRole("button", { name: "Record review decision" }),
    );

    expect(review).toHaveBeenCalledWith(
      "appeal-1",
      "declined",
      "Original question content is no longer available for verification.",
      undefined,
    );
    await waitFor(() => expect(list).toHaveBeenCalledTimes(2));
  });

  it("shows graded responses and saves an instructor score adjustment", async () => {
    vi.spyOn(api, "instructorAppeals").mockResolvedValue([]);
    const list = vi
      .spyOn(api, "instructorGradedAppeals")
      .mockResolvedValue([gradedAppeal]);
    const review = vi
      .spyOn(api, "reviewGradedAppeal")
      .mockResolvedValue(gradedAppeal);
    const user = userEvent.setup();
    render(<InstructorReview />);

    expect(
      await screen.findByText("Select a negative control."),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Active drug", { selector: ".submitted-response" }),
    ).toBeInTheDocument();
    expect(
      screen.getByText(
        (_, node) =>
          (node?.tagName === "P" &&
            node.textContent?.includes(
              "Automatic feedback: incorrect result · 0 / 2.",
            )) ??
          false,
      ),
    ).toBeInTheDocument();

    await user.click(
      screen.getByRole("radio", { name: "Adjust graded score" }),
    );
    await user.clear(screen.getByLabelText(/Reviewed graded score/));
    await user.type(screen.getByLabelText(/Reviewed graded score/), "1.5");
    await user.type(
      screen.getByLabelText("Review note (visible to the learner)"),
      "The response demonstrates partial control understanding.",
    );
    await user.click(
      screen.getByRole("button", { name: "Record review decision" }),
    );

    expect(review).toHaveBeenCalledWith(
      "graded-appeal-1",
      "adjusted",
      "The response demonstrates partial control understanding.",
      1.5,
    );
    await waitFor(() => expect(list).toHaveBeenCalledTimes(2));
  });

  it("only allows a decline for a graded appeal with unavailable saved content", async () => {
    vi.spyOn(api, "instructorAppeals").mockResolvedValue([]);
    const list = vi.spyOn(api, "instructorGradedAppeals").mockResolvedValue([
      {
        ...gradedAppeal,
        specification_verified: false,
        questions: null,
        responses: {},
      },
    ]);
    const review = vi.spyOn(api, "reviewGradedAppeal").mockResolvedValue({
      ...gradedAppeal,
      status: "declined",
      decision: "declined",
    });
    const user = userEvent.setup();
    render(<InstructorReview />);

    expect(
      await screen.findByText(
        /archived assignment source or grading digest cannot be verified/,
      ),
    ).toBeInTheDocument();
    const adjustRadio = screen.getByRole("radio", {
      name: "Adjust graded score",
    });
    const upholdRadio = screen.getByRole("radio", {
      name: "Uphold automatic score",
    });
    const declineRadio = screen.getByRole("radio", {
      name: "Decline request",
    });
    expect(adjustRadio).toBeDisabled();
    expect(adjustRadio).not.toBeChecked();
    expect(upholdRadio).toBeDisabled();
    expect(upholdRadio).not.toBeChecked();
    expect(declineRadio).toBeEnabled();
    expect(declineRadio).toBeChecked();

    await user.type(
      screen.getByLabelText("Review note (visible to the learner)"),
      "Archived grading specification cannot be verified for this attempt.",
    );
    await user.click(
      screen.getByRole("button", { name: "Record review decision" }),
    );

    expect(review).toHaveBeenCalledWith(
      "graded-appeal-1",
      "declined",
      "Archived grading specification cannot be verified for this attempt.",
      undefined,
    );
    await waitFor(() => expect(list).toHaveBeenCalledTimes(2));
  });

  it("renders h3 review card headings, associates review note helper text via aria-describedby, retries after load errors, and ignores stale overlapping refreshes", async () => {
    const user = userEvent.setup();
    let resolveSlowRefresh!: (value: InstructorAppeal[]) => void;
    const listPractice = vi
      .spyOn(api, "instructorAppeals")
      .mockRejectedValueOnce(new Error("Queue temporarily unreachable"))
      .mockResolvedValueOnce([appeal])
      .mockImplementationOnce(
        () =>
          new Promise<InstructorAppeal[]>((resolve) => {
            resolveSlowRefresh = resolve;
          }),
      )
      .mockResolvedValueOnce([]);
    vi.spyOn(api, "instructorGradedAppeals").mockResolvedValue([gradedAppeal]);
    vi.spyOn(api, "reviewAppeal").mockResolvedValue(appeal);
    vi.spyOn(api, "reviewGradedAppeal").mockResolvedValue(gradedAppeal);

    render(<InstructorReview />);

    // Load failure displays error with Retry button
    const alert = await screen.findByRole("alert");
    expect(alert).toHaveTextContent("Queue temporarily unreachable");
    await user.click(screen.getByRole("button", { name: "Retry" }));

    // ReviewCard uses h3 matching GradedReviewCard, and both associate helper text via aria-describedby
    expect(
      await screen.findByRole("heading", {
        name: `Review request from ${appeal.learner}`,
        level: 3,
      }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("heading", {
        name: `${gradedAppeal.assessment_title} · request from ${gradedAppeal.learner}`,
        level: 3,
      }),
    ).toBeInTheDocument();

    const noteFields = screen.getAllByLabelText(
      "Review note (visible to the learner)",
    );
    expect(noteFields).toHaveLength(2);
    for (const field of noteFields) {
      const describedBy = field.getAttribute("aria-describedby");
      expect(describedBy).toBeTruthy();
      expect(document.getElementById(describedBy!)).toHaveTextContent(
        "At least 10 characters.",
      );
    }

    // Trigger first review (starts slow refresh #3), then submit second review (triggers fast refresh #4 returning [])
    await user.type(
      noteFields[0],
      "Reviewed practice control response carefully.",
    );
    await user.click(
      screen.getAllByRole("button", { name: "Record review decision" })[0],
    );
    await waitFor(() => expect(listPractice).toHaveBeenCalledTimes(3));

    await user.type(
      noteFields[1],
      "Reviewed graded assignment response carefully.",
    );
    await user.click(
      screen.getAllByRole("button", { name: "Record review decision" })[1],
    );
    await waitFor(() => expect(listPractice).toHaveBeenCalledTimes(4));
    expect(
      screen.queryByRole("heading", {
        name: `Review request from ${appeal.learner}`,
      }),
    ).toBeNull();

    // Resolving the older slow refresh #3 must NOT restore the already-reviewed appeal
    resolveSlowRefresh([appeal]);
    await waitFor(() => {
      expect(
        screen.queryByRole("heading", {
          name: `Review request from ${appeal.learner}`,
        }),
      ).toBeNull();
    });
  });
});
