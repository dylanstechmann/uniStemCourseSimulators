import {
  act,
  fireEvent,
  render,
  screen,
  waitFor,
  within,
} from "@testing-library/react";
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
  },
  isAbortError: (error: unknown) =>
    typeof error === "object" &&
    error !== null &&
    "name" in error &&
    (error as { name?: unknown }).name === "AbortError",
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
    const onSubmit = vi.fn(async () => submission);
    const user = userEvent.setup();
    render(
      <GradedAssessment
        courseId="fixture-course"
        assessmentId="homework-1"
        enabled
        history={[]}
        onSubmit={onSubmit}
        onAppeal={vi.fn(async () => {
          throw new Error("No appeal expected in this test");
        })}
      />,
    );

    await screen.findByText("Select the matched control.");
    await user.click(screen.getByRole("radio", { name: "Vehicle" }));
    await user.click(screen.getByRole("button", { name: "Submit assignment" }));

    await waitFor(() =>
      expect(onSubmit).toHaveBeenCalledWith(
        "fixture-course",
        "homework-1",
        { choice: { response: 0 } },
        undefined,
      ),
    );
    expect(
      await screen.findByRole("heading", { name: /Attempt 1/ }),
    ).toBeInTheDocument();
    const resultsRegion = screen.getByRole("region", {
      name: "Attempt 1 results",
    });
    expect(within(resultsRegion).getByText("Question 1")).toBeInTheDocument();
    expect(within(resultsRegion).queryByText("choice")).toBeNull();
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
    const onSubmit = vi.fn(async () => submission);
    const user = userEvent.setup();
    render(
      <GradedAssessment
        courseId="fixture-course"
        assessmentId="homework-1"
        enabled
        history={[]}
        onSubmit={onSubmit}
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
    const onSubmit = vi.fn(async () => submission);
    const user = userEvent.setup();
    render(
      <GradedAssessment
        courseId="fixture-course"
        assessmentId="homework-1"
        enabled
        history={[]}
        onSubmit={onSubmit}
        onAppeal={vi.fn(async () => {
          throw new Error("No appeal expected in this test");
        })}
      />,
    );

    await screen.findByText("Select the matched control.");
    await user.click(screen.getByRole("radio", { name: "Vehicle" }));
    await user.click(screen.getByRole("button", { name: "Submit assignment" }));
    await waitFor(() =>
      expect(onSubmit).toHaveBeenCalledWith(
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
    const onSubmit = vi.fn(async () => submission);
    const user = userEvent.setup();
    render(
      <GradedAssessment
        courseId="fixture-course"
        assessmentId="homework-1"
        enabled
        history={[]}
        onSubmit={onSubmit}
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
        onSubmit={vi.fn(async () => submission)}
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
        onSubmit={vi.fn(async () => submission)}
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
        onSubmit={vi.fn(async () => submission)}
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

  it("renders declared variable chips, syntax help, and post-blur syntax warnings on graded symbolic questions", async () => {
    vi.mocked(api.gradedAssessment).mockResolvedValue({
      ...assessment,
      questions: [
        {
          id: "sym-q",
          type: "symbolic",
          prompt: "Express the scaled concentration.",
          options: [],
          symbolic_variables: ["C_0", "V_1"],
          points: 2,
          learning_objective_ids: ["objective"],
          assessment_role: "graded",
        },
      ],
    });
    const user = userEvent.setup();
    render(
      <GradedAssessment
        courseId="fixture-course"
        assessmentId="homework-1"
        enabled
        history={[]}
        onSubmit={vi.fn(async () => submission)}
        onAppeal={vi.fn()}
      />,
    );

    await screen.findByText("Express the scaled concentration.");
    const chipGroup = screen.getByRole("group", {
      name: "Insert declared variables",
    });
    const c0Chip = within(chipGroup).getByRole("button", { name: "C_0" });
    expect(c0Chip).toHaveAttribute("title", "Insert C_0");
    expect(
      within(chipGroup).getByRole("button", { name: "V_1" }),
    ).toBeInTheDocument();

    const input = screen.getByLabelText("Expression") as HTMLInputElement;
    expect(input).toHaveAttribute("aria-invalid", "false");
    expect(input).toHaveAttribute(
      "aria-describedby",
      "graded-sym-q-expression-help",
    );
    expect(
      document.getElementById("graded-sym-q-expression-help"),
    ).toHaveTextContent(
      "Use explicit multiplication (2*x) and ^ or ** for powers. Arithmetic expressions only; function calls are not supported.",
    );

    // Clicking a variable chip inserts at caret, keeps focus, and avoids premature blur warnings
    await user.type(input, "(");
    await user.click(c0Chip);
    expect(input).toHaveValue("(C_0");
    expect(input).toHaveFocus();
    expect(input).toHaveAttribute("aria-invalid", "false");
    expect(screen.queryByText(/Warning:/)).toBeNull();

    // Typing invalid syntax before blur stays silent; blurring surfaces warnings via aria-invalid + aria-describedby
    await user.clear(input);
    await user.type(input, "sqrt(C_0) + unknown_var");
    expect(input).toHaveAttribute("aria-invalid", "false");

    await user.tab();
    expect(input).toHaveAttribute("aria-invalid", "true");
    expect(input).toHaveAttribute(
      "aria-describedby",
      "graded-sym-q-expression-help graded-sym-q-expression-warning",
    );
    const warning = screen.getByText(/Warning:/);
    expect(warning).toHaveTextContent(/Function calls are not supported/);
    expect(warning).toHaveTextContent(/Undeclared symbols: sqrt, unknown_var/);

    // Valid arithmetic with declared variables clears the warning immediately
    await user.clear(input);
    await user.type(input, "2 * C_0 / V_1");
    expect(input).toHaveAttribute("aria-invalid", "false");
    expect(input).toHaveAttribute(
      "aria-describedby",
      "graded-sym-q-expression-help",
    );
    expect(screen.queryByText(/Warning:/)).toBeNull();
  });

  it("enforces required numeric units while allowing blank optional units and counting inline-unit significant figures", async () => {
    const user = userEvent.setup();
    vi.mocked(api.gradedAssessment).mockResolvedValueOnce({
      ...assessment,
      questions: [
        {
          id: "numeric-req",
          type: "numeric",
          prompt: "Report the required-unit concentration.",
          options: [],
          unit: "μM",
          unit_required: true,
          significant_figures: 2,
          points: 2,
          learning_objective_ids: ["objective"],
          assessment_role: "graded",
        },
      ],
    });
    const onSubmitFirst = vi.fn(async () => submission);
    const firstRender = render(
      <GradedAssessment
        courseId="fixture-course"
        assessmentId="homework-1"
        enabled
        history={[]}
        onSubmit={onSubmitFirst}
        onAppeal={vi.fn()}
      />,
    );

    await screen.findByText("Report the required-unit concentration.");
    const reqCounter = firstRender.container.querySelector(
      ".sigfig-counter",
    ) as HTMLElement;
    expect(reqCounter).not.toBeNull();
    expect(reqCounter).not.toHaveAttribute("aria-live");
    expect(reqCounter).toHaveTextContent(/0 significant figures detected/);

    const reqAnswerInput = screen.getByLabelText("Numerical answer");
    await user.type(reqAnswerInput, "4.0 μM");
    expect(reqCounter).toHaveTextContent(/2 significant figures detected/);

    const reqUnitInput = screen.getByLabelText("Unit");
    expect(reqUnitInput).toBeRequired();
    // Blank and whitespace-only units must both be rejected on unit_required: true questions
    fireEvent.submit(firstRender.container.querySelector("form")!);
    expect(screen.getByRole("alert")).toHaveTextContent(
      "Enter the unit for Question 1 before submitting.",
    );
    expect(screen.getByRole("alert")).not.toHaveTextContent("numeric-req");
    expect(reqUnitInput).toHaveFocus();
    expect(onSubmitFirst).not.toHaveBeenCalled();

    await user.type(reqUnitInput, "   ");
    fireEvent.submit(firstRender.container.querySelector("form")!);
    expect(screen.getByRole("alert")).toHaveTextContent(
      "Enter the unit for Question 1 before submitting.",
    );
    expect(onSubmitFirst).not.toHaveBeenCalled();

    // Padded valid unit trims cleanly on submit
    await user.clear(reqUnitInput);
    await user.type(reqUnitInput, "  μM  ");
    await user.click(screen.getByRole("button", { name: "Submit assignment" }));
    await waitFor(() =>
      expect(onSubmitFirst).toHaveBeenCalledWith(
        "fixture-course",
        "homework-1",
        { "numeric-req": { response: "4.0 μM", unit: "μM" } },
        undefined,
      ),
    );
    firstRender.unmount();

    vi.mocked(api.gradedAssessment).mockResolvedValueOnce({
      ...assessment,
      questions: [
        {
          id: "numeric-opt",
          type: "numeric",
          prompt: "Report the optional-unit concentration.",
          options: [],
          unit: "μM",
          unit_required: false,
          significant_figures: 2,
          points: 2,
          learning_objective_ids: ["objective"],
          assessment_role: "graded",
        },
      ],
    });
    const onSubmitSecond = vi.fn(async () => submission);

    const secondRender = render(
      <GradedAssessment
        courseId="fixture-course"
        assessmentId="homework-1"
        enabled
        history={[]}
        onSubmit={onSubmitSecond}
        onAppeal={vi.fn()}
      />,
    );

    await screen.findByText("Report the optional-unit concentration.");
    const optCounter = secondRender.container.querySelector(
      ".sigfig-counter",
    ) as HTMLElement;
    const optAnswerInput = screen.getByLabelText("Numerical answer");
    const optUnitInput = screen.getByLabelText(
      "Unit (optional — expected: μM)",
    );
    expect(optUnitInput).not.toBeRequired();

    await user.type(optAnswerInput, "4.0 μM");
    expect(optCounter).toHaveTextContent(/2 significant figures detected/);

    // Typing into the optional unit box and clearing back to whitespace normalizes to unit: undefined
    await user.type(optUnitInput, "   ");
    await user.click(screen.getByRole("button", { name: "Submit assignment" }));
    await waitFor(() =>
      expect(onSubmitSecond).toHaveBeenCalledWith(
        "fixture-course",
        "homework-1",
        { "numeric-opt": { response: "4.0 μM", unit: undefined } },
        undefined,
      ),
    );
    expect(
      await screen.findByRole("heading", { name: /Attempt 1/ }),
    ).toBeInTheDocument();
  });

  it("counts significant figures on graded data_interpretation fields with compact units and rejects malformed multi-number strings", async () => {
    vi.mocked(api.gradedAssessment).mockResolvedValue({
      ...assessment,
      questions: [
        {
          id: "data-sigfig",
          type: "data_interpretation",
          prompt: "Quantify the shift.",
          options: [],
          points: 2,
          learning_objective_ids: ["objective"],
          assessment_role: "graded",
          response_fields: [
            {
              id: "delta",
              type: "numeric",
              prompt: "Calculate the concentration difference.",
              options: [],
              unit: "μM",
              points: 2,
              significant_figures: 2,
            },
          ],
        },
      ],
    });
    const user = userEvent.setup();
    const { container } = render(
      <GradedAssessment
        courseId="fixture-course"
        assessmentId="homework-1"
        enabled
        history={[]}
        onSubmit={vi.fn(async () => submission)}
        onAppeal={vi.fn()}
      />,
    );

    await screen.findByText("Quantify the shift.");
    const counter = container.querySelector(".sigfig-counter") as HTMLElement;
    expect(counter).not.toBeNull();
    expect(counter).not.toHaveAttribute("aria-live");
    expect(counter).toHaveTextContent(/0 significant figures detected/);

    const fieldInput = screen.getByLabelText(
      /Calculate the concentration difference/,
    );
    await user.type(fieldInput, "4.0μM");
    expect(counter).toHaveTextContent(/2 significant figures detected/);

    await user.clear(fieldInput);
    await user.type(fieldInput, "12.5%");
    expect(counter).toHaveTextContent(/3 significant figures detected/);

    await user.clear(fieldInput);
    await user.type(fieldInput, "1.20 34");
    expect(counter).toHaveTextContent(/0 significant figures detected/);
  });

  it("shows an inline alert, clears rejected filename, and resets stored upload state on oversized or cleared CSV uploads", async () => {
    vi.mocked(api.gradedAssessment).mockResolvedValue({
      ...assessment,
      questions: [
        {
          id: "csv-q",
          type: "file_upload",
          prompt: "Upload your summary CSV table.",
          options: [],
          points: 2,
          accepted_media_types: ["text/csv"],
          max_upload_bytes: 10,
          learning_objective_ids: ["objective"],
          assessment_role: "graded",
        },
      ],
    });
    const onSubmit = vi.fn();
    const user = userEvent.setup();
    render(
      <GradedAssessment
        courseId="fixture-course"
        assessmentId="homework-1"
        enabled
        history={[]}
        onSubmit={onSubmit}
        onAppeal={vi.fn()}
      />,
    );

    await screen.findByText("Upload your summary CSV table.");
    const fileInput = screen.getByLabelText(
      "Upload CSV analysis",
    ) as HTMLInputElement;
    expect(fileInput).toHaveAttribute("aria-invalid", "false");
    expect(fileInput).toHaveAttribute(
      "aria-describedby",
      "graded-csv-q-upload-help",
    );
    expect(
      document.getElementById("graded-csv-q-upload-help"),
    ).toHaveTextContent("Maximum size: 10 bytes.");

    // Select a valid CSV first, then replace it with an oversized file
    await user.upload(
      fileInput,
      new File(["a,b\n1,2\n"], "ok.csv", { type: "text/csv" }),
    );
    expect(fileInput.files?.length).toBe(1);
    expect(fileInput).toHaveAttribute("aria-invalid", "false");

    await user.upload(
      fileInput,
      new File(["01234567890"], "too-big.csv", { type: "text/csv" }),
    );
    expect(screen.getByRole("alert")).toHaveTextContent(
      "The selected file is larger than 10 bytes.",
    );
    expect(fileInput).toHaveAttribute("aria-invalid", "true");
    expect(fileInput).toHaveAttribute(
      "aria-describedby",
      "graded-csv-q-upload-help graded-csv-q-upload-error",
    );
    expect(fileInput.value).toBe("");
    expect(fileInput.files?.length ?? 0).toBe(0);

    await user.click(screen.getByRole("button", { name: "Submit assignment" }));
    expect(onSubmit).not.toHaveBeenCalled();
    expect(fileInput).toHaveFocus();

    // Selecting a valid CSV clears the inline error; then cancelling/emptying clears stored state
    await user.upload(
      fileInput,
      new File(["a,b\n1,2\n"], "ok.csv", { type: "text/csv" }),
    );
    expect(screen.queryByRole("alert")).toBeNull();
    expect(fileInput).toHaveAttribute("aria-invalid", "false");

    fireEvent.change(fileInput, { target: { files: [] } });
    await user.click(screen.getByRole("button", { name: "Submit assignment" }));
    expect(onSubmit).not.toHaveBeenCalled();
    expect(screen.getAllByRole("alert")).toHaveLength(1);
    expect(screen.getByRole("alert")).toHaveTextContent(
      "Choose a CSV file for Question 1 before submitting.",
    );
    expect(screen.getByRole("alert")).not.toHaveTextContent("csv-q");
    expect(fileInput).toHaveAttribute("aria-invalid", "true");
    expect(fileInput).toHaveAttribute(
      "aria-describedby",
      "graded-csv-q-upload-help graded-csv-q-upload-error",
    );
    expect(fileInput).toHaveFocus();

    // Uploading a valid CSV submits base64 payload and clears the file input via attemptResetKey
    const csvContent = "a,b\n1,2\n";
    const expectedBase64 = btoa(
      Array.from(new TextEncoder().encode(csvContent), (byte) =>
        String.fromCharCode(byte),
      ).join(""),
    );
    onSubmit.mockResolvedValueOnce({
      ...submission,
      responses: { "csv-q": { response: { content_base64: expectedBase64 } } },
      results: [
        {
          ...submission.results[0],
          question_id: "csv-q",
        },
      ],
    });
    await user.upload(
      fileInput,
      new File([csvContent], "ok.csv", { type: "text/csv" }),
    );
    expect(screen.queryByRole("alert")).toBeNull();
    expect(fileInput).toHaveAttribute("aria-invalid", "false");

    await user.click(screen.getByRole("button", { name: "Submit assignment" }));
    await waitFor(() =>
      expect(onSubmit).toHaveBeenCalledWith(
        "fixture-course",
        "homework-1",
        { "csv-q": { response: { content_base64: expectedBase64 } } },
        undefined,
      ),
    );
    const resultsRegion = await screen.findByRole("region", {
      name: "Attempt 1 results",
    });
    expect(within(resultsRegion).getByText("Question 1")).toBeInTheDocument();
    expect(within(resultsRegion).queryByText("csv-q")).toBeNull();

    const resetFileInput = screen.getByLabelText(
      "Upload CSV analysis",
    ) as HTMLInputElement;
    expect(resetFileInput).not.toBe(fileInput);
    expect(resetFileInput.value).toBe("");
    expect(resetFileInput.files?.length ?? 0).toBe(0);
  });

  it("trims and strips cleared subfields instead of submitting empty keys and uses human-readable question labels", async () => {
    vi.mocked(api.gradedAssessment).mockResolvedValue({
      ...assessment,
      questions: [
        {
          id: "internal_structured_key",
          type: "data_interpretation",
          prompt: "Compute the shift and select a conclusion.",
          options: [],
          points: 2,
          learning_objective_ids: ["objective"],
          assessment_role: "graded",
          response_fields: [
            {
              id: "delta",
              type: "numeric",
              prompt: "Calculate the mean difference.",
              options: [],
              unit: "μM",
              points: 1,
            },
            {
              id: "conclusion",
              type: "single_choice",
              prompt: "Choose the supported conclusion.",
              options: ["Descriptive shift only", "Universal proof"],
              points: 1,
            },
          ],
        },
      ],
    });
    const onSubmit = vi.fn(async () => submission);
    const user = userEvent.setup();
    render(
      <GradedAssessment
        courseId="fixture-course"
        assessmentId="homework-1"
        enabled
        history={[]}
        onSubmit={onSubmit}
        onAppeal={vi.fn()}
      />,
    );

    await screen.findByText("Compute the shift and select a conclusion.");
    const deltaInput = screen.getByLabelText(/Calculate the mean difference/);
    const conclusionSelect = screen.getByLabelText(
      /Choose the supported conclusion/,
    );

    // Touch and clear delta to whitespace -> submitting must be blocked with Question 1 label (not internal ID)
    await user.type(deltaInput, "4.0 μM");
    await user.clear(deltaInput);
    await user.type(deltaInput, "   ");
    await user.click(screen.getByRole("button", { name: "Submit assignment" }));
    expect(onSubmit).not.toHaveBeenCalled();
    expect(screen.getByRole("alert")).toHaveTextContent(
      "Enter a response for Question 1 before submitting.",
    );
    expect(screen.getByRole("alert")).not.toHaveTextContent(
      "internal_structured_key",
    );

    // Answering only conclusion while delta was touched & cleared omits delta instead of sending { delta: "" }
    await user.selectOptions(conclusionSelect, "0");
    await user.click(screen.getByRole("button", { name: "Submit assignment" }));
    await waitFor(() =>
      expect(onSubmit).toHaveBeenCalledWith(
        "fixture-course",
        "homework-1",
        {
          internal_structured_key: {
            response: { conclusion: "0" },
          },
        },
        undefined,
      ),
    );
  });

  it("renders interactive SVG preview and axis-bounds validation on graded graph questions and strips cleared coordinates", async () => {
    vi.mocked(api.gradedAssessment).mockResolvedValue({
      ...assessment,
      questions: [
        {
          id: "dose-graph",
          type: "graph",
          prompt: "Plot the group means on the supplied axes.",
          options: [],
          points: 2,
          learning_objective_ids: ["objective"],
          assessment_role: "graded",
          graph_spec: {
            x_axis: { label: "Dose (μM)", minimum: 0, maximum: 1 },
            y_axis: { label: "Mean response (units)", minimum: 0, maximum: 10 },
            points: [
              { id: "vehicle", label: "Vehicle" },
              { id: "treatment", label: "Treatment" },
            ],
            observations: [
              { id: "vehicle", x: 0, values: [4, 5, 6] },
              { id: "treatment", x: 1, values: [8, 9, 10] },
            ],
          },
        },
      ],
    });
    const onSubmit = vi.fn(async () => submission);
    const user = userEvent.setup();
    render(
      <GradedAssessment
        courseId="fixture-course"
        assessmentId="homework-1"
        enabled
        history={[]}
        onSubmit={onSubmit}
        onAppeal={vi.fn()}
      />,
    );

    await screen.findByText("Plot the group means on the supplied axes.");
    expect(
      screen.getByRole("table", {
        name: "Replicate measurements supplied for this graph",
      }),
    ).toHaveTextContent("4, 5, 6");

    const preview = screen.getByRole("img", { name: /Graph preview/ });
    expect(preview).toHaveAttribute(
      "aria-label",
      expect.stringContaining("Vehicle: not plotted"),
    );

    const vehicle = within(screen.getByRole("group", { name: "Vehicle" }));
    const vehicleX = vehicle.getByLabelText("Dose (μM) coordinate");
    const vehicleY = vehicle.getByLabelText("Mean response (units) coordinate");

    // Out-of-bounds value surfaces accessible bounds error after blur
    await user.type(vehicleX, "5");
    await user.tab();
    expect(vehicleX).toHaveAttribute("aria-invalid", "true");
    expect(vehicleX).toHaveAttribute(
      "aria-describedby",
      "graded-dose-graph-vehicle-x-bounds-error",
    );
    expect(
      vehicle.getByText(/outside the Dose \(μM\) axis bounds \(0 to 1\)/),
    ).toBeInTheDocument();

    // Entering valid coordinates clears the error and updates the SVG preview
    await user.clear(vehicleX);
    await user.type(vehicleX, "0");
    await user.type(vehicleY, "5");
    expect(vehicleX).toHaveAttribute("aria-invalid", "false");
    expect(preview).toHaveAttribute(
      "aria-label",
      expect.stringContaining("Vehicle: x 0, y 5"),
    );

    // Touching and clearing a treatment coordinate strips the empty key on submit
    const treatment = within(screen.getByRole("group", { name: "Treatment" }));
    const treatmentX = treatment.getByLabelText("Dose (μM) coordinate");
    await user.type(treatmentX, "1");
    await user.clear(treatmentX);

    await user.click(screen.getByRole("button", { name: "Submit assignment" }));
    await waitFor(() =>
      expect(onSubmit).toHaveBeenCalledWith(
        "fixture-course",
        "homework-1",
        {
          "dose-graph": {
            response: { vehicle_x: "0", vehicle_y: "5" },
          },
        },
        undefined,
      ),
    );
    const resultsHeading = await screen.findByRole("heading", {
      name: /Attempt 1/,
    });
    expect(resultsHeading).toHaveFocus();
  });

  it("focuses the assignment heading whenever focusHeadingToken increments after load", async () => {
    vi.mocked(api.gradedAssessment).mockResolvedValue(assessment);
    const { rerender } = render(
      <GradedAssessment
        courseId="fixture-course"
        assessmentId="homework-1"
        enabled
        history={[]}
        focusHeadingToken={1}
        onSubmit={vi.fn(async () => submission)}
        onAppeal={vi.fn()}
      />,
    );

    const heading = await screen.findByRole("heading", {
      name: "Control analysis",
      level: 2,
    });
    await waitFor(() => expect(heading).toHaveFocus());

    const radio = screen.getByRole("radio", { name: "Vehicle" });
    radio.focus();
    expect(radio).toHaveFocus();

    rerender(
      <GradedAssessment
        courseId="fixture-course"
        assessmentId="homework-1"
        enabled
        history={[]}
        focusHeadingToken={2}
        onSubmit={vi.fn(async () => submission)}
        onAppeal={vi.fn()}
      />,
    );
    await waitFor(() => expect(heading).toHaveFocus());
  });

  it("shows saved results and appeal UI without submission controls on a closed assignment with prior attempts", async () => {
    vi.mocked(api.gradedAssessment).mockResolvedValue({
      ...assessment,
      schedule_status: "closed",
      attempts_used: 1,
      assignment_token: "closed-token",
    });
    render(
      <GradedAssessment
        courseId="fixture-course"
        assessmentId="homework-1"
        enabled
        history={[submission]}
        onSubmit={vi.fn(async () => submission)}
        onAppeal={vi.fn()}
      />,
    );

    expect(
      await screen.findByText(
        "The deadline has passed. Saved results remain available below.",
      ),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("heading", { name: /Attempt 1: 2 \/ 2 points/ }),
    ).toBeInTheDocument();
    expect(screen.getByLabelText("Request human review")).toBeInTheDocument();
    expect(
      screen.getByRole("button", { name: "Send for human review" }),
    ).toBeInTheDocument();
    expect(
      screen.queryByRole("button", { name: "Submit assignment" }),
    ).not.toBeInTheDocument();
    expect(
      screen.queryByRole("button", { name: "Load next attempt" }),
    ).not.toBeInTheDocument();
    expect(
      screen.queryByRole("group", { name: "Submit answers" }),
    ).not.toBeInTheDocument();
  });

  it("renders a clean zero-attempt closed notice with no form when a closed protected assignment returns empty questions", async () => {
    vi.mocked(api.gradedAssessment).mockResolvedValue({
      ...assessment,
      schedule_status: "closed",
      attempts_used: 0,
      questions: [],
    });
    const { container } = render(
      <GradedAssessment
        courseId="fixture-course"
        assessmentId="homework-1"
        enabled
        history={[]}
        onSubmit={vi.fn(async () => submission)}
        onAppeal={vi.fn()}
      />,
    );

    expect(
      await screen.findByText(
        "The deadline has passed. No attempts were submitted for this assignment.",
      ),
    ).toBeInTheDocument();
    expect(
      screen.queryByText(/Saved results remain available below/),
    ).not.toBeInTheDocument();
    expect(container.querySelector("form")).toBeNull();
    expect(
      screen.queryByRole("button", { name: "Submit assignment" }),
    ).not.toBeInTheDocument();
    expect(
      screen.queryByRole("button", { name: "Load next attempt" }),
    ).not.toBeInTheDocument();
    expect(screen.queryByRole("alert")).toBeNull();
  });

  it("branches numeric response-field placeholder and help text on unit_required", async () => {
    vi.mocked(api.gradedAssessment).mockResolvedValue({
      ...assessment,
      questions: [
        {
          id: "data-fields",
          type: "data_interpretation",
          prompt: "Report optional and required field quantities.",
          options: [],
          points: 2,
          learning_objective_ids: ["objective"],
          assessment_role: "graded",
          response_fields: [
            {
              id: "opt-conc",
              type: "numeric",
              prompt: "Optional-unit concentration",
              options: [],
              unit: "μM",
              unit_required: false,
              points: 1,
            },
            {
              id: "req-conc",
              type: "numeric",
              prompt: "Required-unit concentration",
              options: [],
              unit: "μM",
              unit_required: true,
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
        onSubmit={vi.fn(async () => submission)}
        onAppeal={vi.fn()}
      />,
    );

    await screen.findByText("Report optional and required field quantities.");
    const optInput = screen.getByLabelText(/Optional-unit concentration/);
    expect(optInput).toHaveAttribute(
      "placeholder",
      "Value (unit optional · μM)",
    );
    expect(
      document.getElementById(optInput.getAttribute("aria-describedby")!),
    ).toHaveTextContent(
      "Unit optional (μM); enter a bare number or include a compatible unit.",
    );

    const reqInput = screen.getByLabelText(/Required-unit concentration/);
    expect(reqInput).toHaveAttribute("placeholder", "Value with unit · μM");
    expect(
      document.getElementById(reqInput.getAttribute("aria-describedby")!),
    ).toHaveTextContent("Include a unit compatible with μM.");
  });

  it("aborts pending initial load on assessmentId/courseId switch without role=alert and ignores stale payloads", async () => {
    const signals: AbortSignal[] = [];
    let resolveStale!: (value: GradedAssessmentData) => void;

    vi.mocked(api.gradedAssessment)
      .mockImplementationOnce(
        (_courseId, _assessmentId, options) =>
          new Promise<GradedAssessmentData>((_resolve, reject) => {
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
          new Promise<GradedAssessmentData>((resolve) => {
            if (options?.signal) signals.push(options.signal);
            resolveStale = resolve;
          }),
      )
      .mockResolvedValueOnce({
        ...assessment,
        course_id: "course-two",
        assessment_id: "homework-2",
        title: "Course Two Homework",
      });

    const onSubmit = vi.fn(async () => submission);
    const { rerender } = render(
      <GradedAssessment
        courseId="fixture-course"
        assessmentId="homework-1"
        enabled
        history={[]}
        onSubmit={onSubmit}
        onAppeal={vi.fn()}
      />,
    );

    expect(signals).toHaveLength(1);
    expect(signals[0].aborted).toBe(false);

    // Switch assessmentId while first request is pending -> aborts signal[0] without flashing role="alert"
    rerender(
      <GradedAssessment
        courseId="fixture-course"
        assessmentId="homework-2"
        enabled
        history={[]}
        onSubmit={onSubmit}
        onAppeal={vi.fn()}
      />,
    );

    expect(signals[0].aborted).toBe(true);
    expect(signals).toHaveLength(2);
    expect(screen.queryByRole("alert")).toBeNull();

    // Switch courseId while second request is pending -> aborts signal[1], renders third payload
    rerender(
      <GradedAssessment
        courseId="course-two"
        assessmentId="homework-2"
        enabled
        history={[]}
        onSubmit={onSubmit}
        onAppeal={vi.fn()}
      />,
    );

    expect(signals[1].aborted).toBe(true);
    expect(
      await screen.findByRole("heading", { name: "Course Two Homework" }),
    ).toBeInTheDocument();
    expect(screen.queryByRole("alert")).toBeNull();

    // Even if the stale second request resolves late, its payload must be ignored
    await act(async () => {
      resolveStale({
        ...assessment,
        assessment_id: "homework-2",
        title: "Stale Course One Homework",
      });
    });
    expect(
      screen.getByRole("heading", { name: "Course Two Homework" }),
    ).toBeInTheDocument();
    expect(screen.queryByText("Stale Course One Homework")).toBeNull();
    expect(screen.queryByRole("alert")).toBeNull();
  });

  it("aborts pending loadNextAttempt on assessmentId switch and unmount without role=alert or clearing busy prematurely", async () => {
    const user = userEvent.setup();
    const nextAttemptSignals: AbortSignal[] = [];
    let rejectFirstNextAttempt!: (reason: Error) => void;
    let resolveHw2Submit!: (value: GradedSubmission) => void;

    const hw1Assessment: GradedAssessmentData = {
      ...assessment,
      assessment_id: "homework-1",
      title: "Homework One",
      assignment_token: "token-hw1-1",
      attempt_limit: 2,
    };
    const hw2Assessment: GradedAssessmentData = {
      ...assessment,
      assessment_id: "homework-2",
      title: "Homework Two",
      assignment_token: "token-hw2-1",
      attempt_limit: 2,
    };

    vi.mocked(api.gradedAssessment)
      .mockResolvedValueOnce(hw1Assessment)
      .mockImplementationOnce(
        (_courseId, _assessmentId, options) =>
          new Promise<GradedAssessmentData>((_resolve, reject) => {
            if (options?.signal) {
              nextAttemptSignals.push(options.signal);
            }
            rejectFirstNextAttempt = reject;
          }),
      )
      .mockResolvedValueOnce(hw2Assessment)
      .mockImplementationOnce(
        (_courseId, _assessmentId, options) =>
          new Promise<GradedAssessmentData>((_resolve, reject) => {
            if (options?.signal) {
              nextAttemptSignals.push(options.signal);
              options.signal.addEventListener("abort", () => {
                reject(new DOMException("Aborted", "AbortError"));
              });
            }
          }),
      );

    const onSubmit = vi
      .fn<
        (
          courseId: string,
          assessmentId: string,
          answers: Record<string, unknown>,
          assignmentToken?: string | null,
        ) => Promise<GradedSubmission>
      >()
      .mockResolvedValueOnce(submission)
      .mockImplementationOnce(
        () =>
          new Promise<GradedSubmission>((resolve) => {
            resolveHw2Submit = resolve;
          }),
      );

    const { rerender, unmount } = render(
      <GradedAssessment
        courseId="fixture-course"
        assessmentId="homework-1"
        enabled
        history={[]}
        onSubmit={onSubmit}
        onAppeal={vi.fn()}
      />,
    );

    await screen.findByRole("heading", { name: "Homework One" });
    await user.click(screen.getByRole("radio", { name: "Vehicle" }));
    await user.click(screen.getByRole("button", { name: "Submit assignment" }));

    const loadNextBtn = await screen.findByRole("button", {
      name: "Load next attempt",
    });
    await user.click(loadNextBtn);
    expect(nextAttemptSignals).toHaveLength(1);
    expect(nextAttemptSignals[0].aborted).toBe(false);
    expect(
      screen.getByRole("button", { name: "Loading next attempt…" }),
    ).toBeDisabled();

    // Switch assessmentId while loadNextAttempt is pending -> aborts signal cleanly
    rerender(
      <GradedAssessment
        courseId="fixture-course"
        assessmentId="homework-2"
        enabled
        history={[]}
        onSubmit={onSubmit}
        onAppeal={vi.fn()}
      />,
    );

    expect(nextAttemptSignals[0].aborted).toBe(true);
    expect(
      await screen.findByRole("heading", { name: "Homework Two" }),
    ).toBeInTheDocument();
    expect(screen.queryByRole("alert")).toBeNull();

    // Start a pending submission on Homework Two, then reject the stale Homework One loadNextAttempt:
    // the stale finally must NOT clear Homework Two's active busy state or flash an alert.
    await user.click(screen.getByRole("radio", { name: "Vehicle" }));
    await user.click(screen.getByRole("button", { name: "Submit assignment" }));
    expect(
      screen.getByRole("button", { name: "Saving and grading…" }),
    ).toBeDisabled();

    await act(async () => {
      rejectFirstNextAttempt(new DOMException("Aborted", "AbortError"));
    });
    expect(
      screen.getByRole("button", { name: "Saving and grading…" }),
    ).toBeDisabled();
    expect(screen.queryByRole("alert")).toBeNull();

    // Finish Homework Two submission, trigger loadNextAttempt, and unmount while pending
    await act(async () => {
      resolveHw2Submit({
        ...submission,
        id: "submission-hw2-1",
        assessment_id: "homework-2",
      });
    });
    const hw2LoadNextBtn = await screen.findByRole("button", {
      name: "Load next attempt",
    });
    await user.click(hw2LoadNextBtn);
    expect(nextAttemptSignals).toHaveLength(2);
    expect(nextAttemptSignals[1].aborted).toBe(false);

    unmount();
    expect(nextAttemptSignals[1].aborted).toBe(true);
  });

  it("suppresses rapid double-submit while onSubmit is pending via synchronous busyRef", async () => {
    vi.mocked(api.gradedAssessment).mockResolvedValue(assessment);
    let resolveSubmit!: (value: GradedSubmission) => void;
    const onSubmit = vi.fn(
      () =>
        new Promise<GradedSubmission>((resolve) => {
          resolveSubmit = resolve;
        }),
    );
    const user = userEvent.setup();
    const { container } = render(
      <GradedAssessment
        courseId="fixture-course"
        assessmentId="homework-1"
        enabled
        history={[]}
        onSubmit={onSubmit}
        onAppeal={vi.fn()}
      />,
    );

    await screen.findByText("Select the matched control.");
    await user.click(screen.getByRole("radio", { name: "Vehicle" }));

    // Two synchronous form submissions in the same tick before React flushes disabled={busy}
    const form = container.querySelector("form") as HTMLFormElement;
    fireEvent.submit(form);
    fireEvent.submit(form);

    expect(onSubmit).toHaveBeenCalledTimes(1);
    expect(
      await screen.findByRole("button", { name: "Saving and grading…" }),
    ).toBeDisabled();

    await act(async () => {
      resolveSubmit(submission);
    });
    expect(
      await screen.findByRole("heading", { name: /Attempt 1/ }),
    ).toBeInTheDocument();
  });
});
