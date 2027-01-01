import {
  render,
  screen,
  fireEvent,
  waitFor,
  within,
} from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it, vi } from "vitest";
import { Assessment } from "./Assessment";
import type { Attempt, Question } from "../types";

const numericQuestion: Question = {
  id: "kinetics-rate",
  type: "numeric",
  prompt: "Predict the initial enzyme rate.",
  options: [],
  unit: "µmol/min",
  points: 1,
  learning_objective_ids: ["rate"],
  assessment_role: "formative",
};
const symbolicQuestion: Question = {
  id: "quotient-derivative",
  type: "symbolic",
  prompt:
    "Differentiate the rational function and enter a simplified expression.",
  options: [],
  points: 1,
  learning_objective_ids: ["quotient-rule"],
  assessment_role: "formative",
};
const dataInterpretationQuestion: Question = {
  id: "group-summary",
  type: "data_interpretation",
  prompt: "Compare the reported means and interpret the evidence.",
  options: [],
  points: 2,
  learning_objective_ids: ["causal-limits"],
  assessment_role: "formative",
  response_fields: [
    {
      id: "difference",
      type: "numeric",
      prompt: "Calculate treatment minus control and include its unit.",
      options: [],
      unit: "μM",
      points: 1,
    },
    {
      id: "conclusion",
      type: "single_choice",
      prompt: "Select the strongest supported conclusion.",
      options: [
        "Descriptive difference only",
        "Treatment caused every increase",
      ],
      points: 1,
    },
  ],
};
const structuredQuestion: Question = {
  id: "experimental-logic",
  type: "structured",
  prompt: "Construct a controlled experimental inference.",
  options: [],
  points: 2,
  learning_objective_ids: ["controls"],
  assessment_role: "formative",
  response_fields: [
    {
      id: "control",
      type: "single_choice",
      prompt: "Control fidelity · Select the matched control.",
      options: ["Matched non-targeting control", "Untreated cells"],
      points: 1,
    },
    {
      id: "claim",
      type: "single_choice",
      prompt: "Inference boundary · Select the supported claim.",
      options: ["Tested system only", "Universal causal claim"],
      points: 1,
    },
  ],
};
const fileUploadQuestion: Question = {
  id: "csv-summary",
  type: "file_upload",
  prompt: "Upload a UTF-8 CSV with unique condition rows and numeric results.",
  options: [],
  points: 4,
  accepted_media_types: ["text/csv"],
  max_upload_bytes: 32768,
  learning_objective_ids: ["summarize-data"],
  assessment_role: "formative",
};
const graphQuestion: Question = {
  id: "concentration-graph",
  type: "graph",
  prompt: "Calculate sample means and plot each group on the supplied axes.",
  options: [],
  points: 2,
  learning_objective_ids: ["summarize-data"],
  assessment_role: "formative",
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
};
const multipleQuestion: Question = {
  id: "membrane-assembly",
  type: "multiple_select",
  prompt:
    "Which statements explain bilayer assembly in water? Select all that apply.",
  options: [
    "Hydrophobic tails are shielded.",
    "Polar headgroups remain hydrated.",
    "Covalent bonds are required.",
  ],
  selection: "multiple",
  partial_credit_policy: "correct-minus-incorrect-clamped-v1",
  points: 3,
  learning_objective_ids: ["membrane"],
  assessment_role: "formative",
};
const variantQuestion: Question = {
  id: "variant-control",
  type: "single_choice",
  prompt: "Which comparison preserves the delivery procedure?",
  options: ["Non-targeting sequence", "Untreated cells"],
  points: 1,
  learning_objective_ids: ["controls"],
  assessment_role: "formative",
  variant_id: "non-targeting-control",
  variant_token: "signed-variant-token",
};
const attempt: Attempt = {
  id: "attempt-1",
  course_id: "cell-biology",
  question_id: "kinetics-rate",
  content_version: "0.1",
  response: { response: "80", unit: "µmol/min" },
  score: 1,
  effective_score: 1,
  appeal: null,
  max_score: 1,
  result: {
    score: 1,
    max_score: 1,
    correct: true,
    assessment_role: "formative",
    grading_policy_version: "practice-v1",
    feedback: {
      diagnosis: "correct_result_reasoning_not_assessed",
      next_step: "Explain the assumptions of your model.",
      lesson_id: "cell-biology-3",
      reasoning_assessed: false,
      misconception: null,
      provisional: false,
    },
  },
  objective_ids: ["rate"],
  created_at: "2026-10-05T12:00:00Z",
};

describe("formative assessment submission", () => {
  it("requires an explicit unit and rejects nonfinite values before making a request", async () => {
    const submit = vi.fn();
    const { container } = render(
      <Assessment question={numericQuestion} enabled onSubmit={submit} />,
    );
    await userEvent.type(screen.getByLabelText("Numerical value"), "80");
    fireEvent.submit(container.querySelector("form")!);
    expect(screen.getByRole("alert")).toHaveTextContent("Enter the unit");
    expect(submit).not.toHaveBeenCalled();
    await userEvent.type(screen.getByLabelText("Unit"), "µmol/min");
    await userEvent.clear(screen.getByLabelText("Numerical value"));
    await userEvent.type(screen.getByLabelText("Numerical value"), "Infinity");
    fireEvent.submit(container.querySelector("form")!);
    expect(screen.getByRole("alert")).toHaveTextContent(
      "finite numerical value",
    );
    expect(submit).not.toHaveBeenCalled();
  });
  it("sends value and unit separately and does not equate a correct result with sound reasoning", async () => {
    const submit = vi.fn().mockResolvedValue(attempt);
    render(<Assessment question={numericQuestion} enabled onSubmit={submit} />);
    await userEvent.type(screen.getByLabelText("Numerical value"), "80");
    await userEvent.type(screen.getByLabelText("Unit"), "µmol/min");
    await userEvent.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );
    expect(submit).toHaveBeenCalledWith("80", "µmol/min");
    expect(
      await screen.findByText(
        "Correct result. Reasoning has not been assessed.",
      ),
    ).toBeInTheDocument();
    expect(
      screen.getByText(
        /does not establish sound reasoning or learning mastery/,
      ),
    ).toBeInTheDocument();
    expect(
      screen.queryByText(/sound reasoning confirmed/i),
    ).not.toBeInTheDocument();
  });
  it("collects an algebraic expression and sends it to the deterministic grader", async () => {
    const submit = vi.fn().mockResolvedValue(attempt);
    render(
      <Assessment question={symbolicQuestion} enabled onSubmit={submit} />,
    );
    await userEvent.type(
      screen.getByLabelText("Algebraic expression"),
      "(x^2 + 2*x - 1)/(x + 1)^2",
    );
    await userEvent.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );
    expect(submit).toHaveBeenCalledWith("(x^2 + 2*x - 1)/(x + 1)^2", undefined);
  });
  it("submits structured data fields and shows independent field-level scoring", async () => {
    const submit = vi.fn().mockResolvedValue({
      ...attempt,
      question_id: dataInterpretationQuestion.id,
      response: { response: { difference: "4.0 μM", conclusion: "1" } },
      score: 1,
      max_score: 2,
      result: {
        ...attempt.result,
        correct: false,
        score: 1,
        max_score: 2,
        feedback: {
          ...attempt.result.feedback,
          diagnosis: "data_interpretation_partial",
          components: [
            {
              field_id: "difference",
              label: "Calculate treatment minus control and include its unit.",
              score: 1,
              max_score: 1,
              diagnosis: "correct_result_reasoning_not_assessed",
            },
            {
              field_id: "conclusion",
              label: "Select the strongest supported conclusion.",
              score: 0,
              max_score: 1,
              diagnosis: "incorrect_result",
            },
          ],
        },
      },
    });
    const { container } = render(
      <Assessment
        question={dataInterpretationQuestion}
        enabled
        onSubmit={submit}
      />,
    );
    fireEvent.submit(container.querySelector("form")!);
    expect(screen.getByRole("alert")).toHaveTextContent("at least one field");
    await userEvent.type(
      screen.getByLabelText(/Calculate treatment minus control/),
      "4.0 μM",
    );
    await userEvent.selectOptions(
      screen.getByLabelText(/Select the strongest supported conclusion/),
      "1",
    );
    await userEvent.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );
    expect(submit).toHaveBeenCalledWith(
      { difference: "4.0 μM", conclusion: "1" },
      undefined,
    );
    expect(
      await screen.findByText(/Some fields are correct/),
    ).toBeInTheDocument();
    expect(screen.getByLabelText("Field-level scoring")).toHaveTextContent(
      "1 / 1 point",
    );
    expect(screen.getByLabelText("Field-level scoring")).toHaveTextContent(
      "0 / 1 point",
    );
  });
  it("submits analytic rubric fields separately and identifies prose as ungraded", async () => {
    const submit = vi.fn().mockResolvedValue({
      ...attempt,
      question_id: structuredQuestion.id,
      score: 2,
      max_score: 2,
      result: {
        ...attempt.result,
        correct: true,
        score: 2,
        max_score: 2,
        feedback: {
          ...attempt.result.feedback,
          diagnosis: "structured_rubric_complete",
          next_step:
            "Each structured analytic criterion met its deterministic check. Free-form reasoning was not assessed.",
          components: [
            {
              field_id: "control",
              label: "Control fidelity",
              score: 1,
              max_score: 1,
              diagnosis: "correct_result_reasoning_not_assessed",
            },
            {
              field_id: "claim",
              label: "Inference boundary",
              score: 1,
              max_score: 1,
              diagnosis: "correct_result_reasoning_not_assessed",
            },
          ],
        },
      },
    });
    render(
      <Assessment question={structuredQuestion} enabled onSubmit={submit} />,
    );
    expect(
      screen.getByText(/Each analytic criterion is scored separately/),
    ).toBeInTheDocument();
    await userEvent.selectOptions(
      screen.getByLabelText(/Control fidelity/),
      "0",
    );
    await userEvent.selectOptions(
      screen.getByLabelText(/Inference boundary/),
      "0",
    );
    await userEvent.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );
    expect(submit).toHaveBeenCalledWith(
      { control: "0", claim: "0" },
      undefined,
    );
    expect(
      await screen.findByText(
        "All structured analytic criteria met their deterministic checks.",
      ),
    ).toBeInTheDocument();
    expect(screen.getByLabelText("Field-level scoring")).toHaveTextContent(
      "Control fidelity",
    );
    expect(
      screen.getByText(/Free-form reasoning was not assessed/),
    ).toBeInTheDocument();
  });
  it("encodes a size-bounded CSV file as data for the server grader", async () => {
    const submit = vi.fn().mockResolvedValue(attempt);
    render(
      <Assessment question={fileUploadQuestion} enabled onSubmit={submit} />,
    );
    const input = screen.getByLabelText("CSV file upload");
    const csv = "condition,mean_signal\nvehicle,5\n";
    await userEvent.upload(
      input,
      new File([csv], "summary.csv", { type: "text/csv" }),
      { applyAccept: false },
    );
    expect(input).toHaveProperty("files.length", 1);
    await userEvent.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );
    const bytes = new TextEncoder().encode(csv);
    const expectedBase64 = btoa(
      Array.from(bytes, (byte) => String.fromCharCode(byte)).join(""),
    );
    expect(submit).toHaveBeenCalledWith(
      { content_base64: expectedBase64 },
      undefined,
    );
    expect(
      screen.getByText(/parsed as data; uploaded content is never executed/),
    ).toBeInTheDocument();
  });
  it("plots learner coordinates accessibly and submits coordinate-level responses", async () => {
    const submit = vi.fn().mockResolvedValue({
      ...attempt,
      question_id: graphQuestion.id,
      score: 1.5,
      effective_score: 1.5,
      max_score: 2,
      result: {
        ...attempt.result,
        correct: false,
        score: 1.5,
        max_score: 2,
        feedback: {
          ...attempt.result.feedback,
          diagnosis: "graph_coordinates_partial",
          next_step:
            "Each x and y coordinate is scored separately. Check the source pairs, point labels, and axis units.",
          components: [
            {
              field_id: "vehicle_x",
              label: "Vehicle dose coordinate",
              score: 0.5,
              max_score: 0.5,
              diagnosis: "correct_result_reasoning_not_assessed",
            },
            {
              field_id: "vehicle_y",
              label: "Vehicle mean coordinate",
              score: 0,
              max_score: 0.5,
              diagnosis: "numerical_mismatch",
            },
          ],
        },
      },
    });
    render(<Assessment question={graphQuestion} enabled onSubmit={submit} />);
    expect(
      screen.getByRole("table", {
        name: "Replicate measurements supplied for this graph",
      }),
    ).toHaveTextContent("4, 5, 6");
    const preview = screen.getByRole("img", { name: /Graph preview/ });
    expect(preview).toHaveAttribute(
      "aria-label",
      expect.stringContaining("not plotted"),
    );

    const vehicle = within(screen.getByRole("group", { name: "Vehicle" }));
    await userEvent.type(vehicle.getByLabelText("Dose (μM) coordinate"), "0");
    await userEvent.type(
      vehicle.getByLabelText("Mean response (units) coordinate"),
      "4.5",
    );
    const treatment = within(screen.getByRole("group", { name: "Treatment" }));
    await userEvent.type(treatment.getByLabelText("Dose (μM) coordinate"), "1");
    await userEvent.type(
      treatment.getByLabelText("Mean response (units) coordinate"),
      "9",
    );
    expect(preview).toHaveAttribute(
      "aria-label",
      expect.stringContaining("Vehicle: x 0, y 4.5"),
    );
    await userEvent.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );
    expect(submit).toHaveBeenCalledWith(
      {
        vehicle_x: "0",
        vehicle_y: "4.5",
        treatment_x: "1",
        treatment_y: "9",
      },
      undefined,
    );
    expect(
      await screen.findByText(
        "Some plotted coordinates met their deterministic checks. Each x and y coordinate receives separate credit.",
      ),
    ).toBeInTheDocument();
    expect(screen.getByLabelText("Field-level scoring")).toHaveTextContent(
      "Vehicle mean coordinate",
    );
  });
  it("rejects an over-size CSV before sending it", async () => {
    const submit = vi.fn();
    render(
      <Assessment
        question={{ ...fileUploadQuestion, max_upload_bytes: 4 }}
        enabled
        onSubmit={submit}
      />,
    );
    await userEvent.upload(
      screen.getByLabelText("CSV file upload"),
      new File(["12345"], "large.csv", { type: "text/csv" }),
      { applyAccept: false },
    );
    await userEvent.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );
    expect(screen.getByRole("alert")).toHaveTextContent("larger than 4 bytes");
    expect(submit).not.toHaveBeenCalled();
  });
  it("shows the significant-figure requirement before numeric practice", () => {
    render(
      <Assessment
        question={{ ...numericQuestion, significant_figures: 3 }}
        enabled
        onSubmit={vi.fn()}
      />,
    );
    expect(
      screen.getByText(/Report exactly 3 significant figures/),
    ).toBeInTheDocument();
  });
  it("shows field precision, unit help, and a live character count", async () => {
    const question: Question = {
      ...dataInterpretationQuestion,
      response_fields: dataInterpretationQuestion.response_fields?.map(
        (field) =>
          field.id === "difference"
            ? { ...field, significant_figures: 3 }
            : field,
      ),
    };
    render(<Assessment question={question} enabled onSubmit={vi.fn()} />);
    expect(
      screen.getByText(/Report exactly 3 significant figures/),
    ).toBeInTheDocument();
    expect(
      screen.getByText(/Include a unit compatible with μM/),
    ).toBeInTheDocument();
    expect(screen.getByText("(0/1000)")).toBeInTheDocument();
    await userEvent.type(
      screen.getByLabelText(/Calculate treatment minus control/),
      "4.0 μM",
    );
    expect(screen.getByText("(6/1000)")).toBeInTheDocument();
  });
  it("accepts typographic minus and power notation and submits it unchanged", async () => {
    const submit = vi.fn().mockResolvedValue(attempt);
    render(
      <Assessment
        question={{ ...numericQuestion, significant_figures: 3 }}
        enabled
        onSubmit={submit}
      />,
    );
    await userEvent.type(
      screen.getByLabelText("Numerical value"),
      "−1.40 × 10²",
    );
    await userEvent.type(screen.getByLabelText("Unit"), "µmol/min");
    expect(screen.getByText("(11/1000)")).toBeInTheDocument();
    await userEvent.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );
    expect(submit).toHaveBeenCalledWith("−1.40 × 10²", "µmol/min");
  });
  it("accepts a spaced mantissa power and submits it unchanged", async () => {
    const submit = vi.fn().mockResolvedValue(attempt);
    render(
      <Assessment
        question={{ ...numericQuestion, significant_figures: 3 }}
        enabled
        onSubmit={submit}
      />,
    );
    await userEvent.type(screen.getByLabelText("Numerical value"), "−1.40 10²");
    await userEvent.type(screen.getByLabelText("Unit"), "µmol/min");
    await userEvent.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );
    expect(submit).toHaveBeenCalledWith("−1.40 10²", "µmol/min");
  });
  it("accepts stacked powers and submits the original text", async () => {
    const submit = vi.fn().mockResolvedValue(attempt);
    render(
      <Assessment
        question={{ ...numericQuestion, significant_figures: 3 }}
        enabled
        onSubmit={submit}
      />,
    );
    await userEvent.type(
      screen.getByLabelText("Numerical value"),
      "2 × 10^3 × 10",
    );
    await userEvent.type(screen.getByLabelText("Unit"), "µmol/min");
    await userEvent.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );
    expect(submit).toHaveBeenCalledWith("2 × 10^3 × 10", "µmol/min");
  });
  it("tells learners when a numeric field has no separate unit", () => {
    const question: Question = {
      ...dataInterpretationQuestion,
      response_fields: dataInterpretationQuestion.response_fields?.map(
        (field) => (field.id === "difference" ? { ...field, unit: "" } : field),
      ),
    };
    render(<Assessment question={question} enabled onSubmit={vi.fn()} />);
    expect(
      screen.getByText(/no separate unit; enter the value only/),
    ).toBeInTheDocument();
    expect(
      screen.queryByText(/Include a unit compatible with/),
    ).not.toBeInTheDocument();
  });
  it("explains when an in-tolerance result uses the wrong precision", async () => {
    const submit = vi.fn().mockResolvedValue({
      ...attempt,
      score: 0,
      result: {
        ...attempt.result,
        score: 0,
        correct: false,
        feedback: {
          ...attempt.result.feedback,
          diagnosis: "significant_figures_mistake",
          next_step: "Report exactly 2 significant figures.",
        },
      },
    });
    render(
      <Assessment
        question={{ ...numericQuestion, significant_figures: 2 }}
        enabled
        onSubmit={submit}
      />,
    );
    await userEvent.type(screen.getByLabelText("Numerical value"), "82.0");
    await userEvent.type(screen.getByLabelText("Unit"), "µmol/min");
    await userEvent.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );
    expect(
      await screen.findByText(
        /within tolerance, but its written precision does not match/,
      ),
    ).toBeInTheDocument();
  });
  it("renders authored rounding guidance for top-level insufficient_precision diagnoses instead of raw enum text", async () => {
    const submit = vi.fn().mockResolvedValue({
      ...attempt,
      score: 0,
      effective_score: 0,
      result: {
        ...attempt.result,
        score: 0,
        correct: false,
        feedback: {
          ...attempt.result.feedback,
          diagnosis: "insufficient_precision",
          next_step: "Keep at least three significant digits before rounding.",
        },
      },
    });
    render(<Assessment question={numericQuestion} enabled onSubmit={submit} />);
    await userEvent.type(screen.getByLabelText("Numerical value"), "80");
    await userEvent.type(screen.getByLabelText("Unit"), "µmol/min");
    await userEvent.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );
    expect(
      await screen.findByText(
        "Your rounded value is consistent with the expected answer, but more digits are needed to fall within the accepted tolerance.",
      ),
    ).toBeInTheDocument();
    expect(screen.queryByText(/insufficient precision/i)).toBeNull();
  });
  it("renders authored rounding guidance for fielded component insufficient_precision diagnoses instead of raw enum text", () => {
    const fieldedAttempt: Attempt = {
      ...attempt,
      question_id: dataInterpretationQuestion.id,
      score: 1,
      effective_score: 1,
      max_score: 2,
      result: {
        ...attempt.result,
        score: 1,
        max_score: 2,
        correct: false,
        feedback: {
          ...attempt.result.feedback,
          diagnosis: "data_interpretation_partial",
          next_step: "Keep more digits in the numerical difference.",
          components: [
            {
              field_id: "difference",
              label: "Treatment minus control",
              score: 0,
              max_score: 1,
              diagnosis: "insufficient_precision",
            },
            {
              field_id: "conclusion",
              label: "Supported conclusion",
              score: 1,
              max_score: 1,
              diagnosis: "correct_result_reasoning_not_assessed",
            },
          ],
        },
      },
    };
    render(
      <Assessment
        question={dataInterpretationQuestion}
        enabled
        previousAttempt={fieldedAttempt}
        onSubmit={vi.fn()}
      />,
    );
    const fieldList = screen.getByRole("list", { name: "Field-level scoring" });
    expect(
      within(fieldList).getByText(
        /Your rounded value is consistent with the expected answer, but more digits are needed to fall within the accepted tolerance\./,
      ),
    ).toBeInTheDocument();
    expect(within(fieldList).queryByText(/insufficient precision/i)).toBeNull();
  });
  it("prevents submission when not enrolled", () => {
    const submit = vi.fn();
    render(
      <Assessment
        question={numericQuestion}
        enabled={false}
        onSubmit={submit}
      />,
    );
    expect(
      screen.getByRole("button", { name: "Submit practice response" }),
    ).toBeDisabled();
    expect(screen.getByLabelText("Numerical value")).toBeDisabled();
  });
  it("requires a selection and submits multiple choices with transparent partial credit", async () => {
    const submit = vi.fn().mockResolvedValue({
      ...attempt,
      question_id: multipleQuestion.id,
      response: { response: [0, 1] },
      score: 2,
      effective_score: 2,
      max_score: 3,
      result: {
        ...attempt.result,
        score: 2,
        max_score: 3,
        correct: false,
        feedback: {
          ...attempt.result.feedback,
          diagnosis: "partially_correct_selection",
        },
      },
    });
    const { container } = render(
      <Assessment question={multipleQuestion} enabled onSubmit={submit} />,
    );
    fireEvent.submit(container.querySelector("form")!);
    expect(screen.getByRole("alert")).toHaveTextContent("Select at least one");
    expect(submit).not.toHaveBeenCalled();
    expect(
      screen.getByText(/each incorrect selection subtracts one equal share/),
    ).toBeInTheDocument();
    await userEvent.click(screen.getByLabelText(multipleQuestion.options[0]));
    await userEvent.click(screen.getByLabelText(multipleQuestion.options[1]));
    await userEvent.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );
    expect(submit).toHaveBeenCalledWith([0, 1], undefined);
    expect(
      await screen.findByText("2 / 3 practice points"),
    ).toBeInTheDocument();
  });
  it("submits the signed token for the displayed authored variant", async () => {
    const submit = vi.fn().mockResolvedValue({
      ...attempt,
      question_id: variantQuestion.id,
      response: { response: 0, variant_id: variantQuestion.variant_id },
    });
    render(<Assessment question={variantQuestion} enabled onSubmit={submit} />);
    await userEvent.click(screen.getByLabelText("Non-targeting sequence"));
    await userEvent.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );
    expect(submit).toHaveBeenCalledWith(0, undefined, "signed-variant-token");
  });

  it("sends a reasoned human-review request without changing the automatic attempt", async () => {
    const failedAttempt: Attempt = {
      ...attempt,
      score: 0,
      effective_score: 0,
      result: {
        ...attempt.result,
        score: 0,
        correct: false,
        feedback: {
          ...attempt.result.feedback,
          diagnosis: "numerical_mismatch",
        },
      },
    };
    const appeal = {
      id: "appeal-1",
      attempt_id: failedAttempt.id,
      course_id: failedAttempt.course_id,
      question_id: failedAttempt.question_id,
      reason: "The alternate value is supported by the stated model.",
      status: "open" as const,
      decision: null,
      review_note: null,
      original_score: 0,
      effective_score: 0,
      max_score: 1,
      created_at: "2026-10-05T12:05:00Z",
      reviewed_at: null,
    };
    const submit = vi.fn().mockResolvedValue(failedAttempt);
    const requestReview = vi.fn().mockResolvedValue(appeal);
    render(
      <Assessment
        question={numericQuestion}
        enabled
        onSubmit={submit}
        onAppeal={requestReview}
      />,
    );
    await userEvent.type(screen.getByLabelText("Numerical value"), "79");
    await userEvent.type(screen.getByLabelText("Unit"), "µmol/min");
    await userEvent.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );
    await userEvent.type(
      screen.getByLabelText("Reason for review"),
      appeal.reason,
    );
    await userEvent.click(
      screen.getByRole("button", { name: "Send for human review" }),
    );
    expect(requestReview).toHaveBeenCalledWith(failedAttempt.id, appeal.reason);
    expect(
      await screen.findByRole("heading", { name: "Human review · open" }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("heading", { name: "0 / 1 practice points" }),
    ).toBeInTheDocument();
  });

  it("renders clickable symbolic variable chips that insert at cursor, replace selection, refocus, and avoid premature blur warnings", async () => {
    const user = userEvent.setup();
    const submit = vi.fn().mockResolvedValue(attempt);
    const chipQuestion: Question = {
      ...symbolicQuestion,
      symbolic_variables: ["V_b", "C_0", "C_e"],
    };
    render(<Assessment question={chipQuestion} enabled onSubmit={submit} />);

    const chipGroup = screen.getByRole("group", {
      name: "Insert declared variables",
    });
    expect(chipGroup).toHaveTextContent(
      "Declared variables (click to insert):",
    );
    const vbChip = within(chipGroup).getByRole("button", { name: "V_b" });
    expect(vbChip).toHaveAttribute("title", "Insert V_b");
    const input = screen.getByLabelText(
      "Algebraic expression",
    ) as HTMLInputElement;

    // Typing an incomplete expression and clicking a chip must not trigger premature blur warnings
    await user.type(input, "(");
    await user.click(vbChip);
    expect(input).toHaveValue("(V_b");
    expect(input).toHaveFocus();
    expect(input).toHaveAttribute("aria-invalid", "false");
    expect(screen.queryByText(/Warning:/)).toBeNull();

    // Inserting at a mid-string selection replaces only the selected range and advances the caret
    await user.clear(input);
    await user.type(input, "1 + 2");
    input.setSelectionRange(2, 4);
    await user.click(within(chipGroup).getByRole("button", { name: "C_0" }));
    expect(input).toHaveValue("1 C_02");
    expect(input).toHaveFocus();
    expect(input.selectionStart).toBe(5);
    expect(input.selectionEnd).toBe(5);
  });

  it("pre-checks symbolic syntax after interaction via aria-invalid and aria-describedby without blocking submission", async () => {
    const user = userEvent.setup();
    const submit = vi.fn().mockResolvedValue(attempt);
    const chipQuestion: Question = {
      ...symbolicQuestion,
      symbolic_variables: ["V_b", "C_0", "C_e"],
    };
    render(<Assessment question={chipQuestion} enabled onSubmit={submit} />);

    const input = screen.getByLabelText("Algebraic expression");
    expect(input).toHaveAttribute("aria-invalid", "false");
    expect(input).toHaveAttribute(
      "aria-describedby",
      `${chipQuestion.id}-expression-help`,
    );

    // No premature warning while typing before blur
    await user.type(input, "(V_b + unknown_var");
    expect(input).toHaveAttribute("aria-invalid", "false");
    expect(screen.queryByText(/Warning:/)).toBeNull();

    // Blurring triggers non-blocking inline warning for unbalanced parens + undeclared identifier
    await user.tab();
    expect(input).toHaveAttribute("aria-invalid", "true");
    expect(input).toHaveAttribute(
      "aria-describedby",
      `${chipQuestion.id}-expression-help ${chipQuestion.id}-expression-warning`,
    );
    const warning = screen.getByText(/Warning:/);
    expect(warning).toHaveTextContent(/Unbalanced parentheses/);
    expect(warning).toHaveTextContent(/Undeclared symbol: unknown_var/);

    // Still allows submitting if learner chooses to submit
    await user.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );
    expect(submit).toHaveBeenCalledWith("(V_b + unknown_var", undefined);

    // Function calls like sqrt(V_b) trigger explicit function-call and undeclared-symbol warnings
    await user.clear(input);
    await user.type(input, "sqrt(V_b)");
    expect(input).toHaveAttribute("aria-invalid", "true");
    expect(screen.getByText(/Warning:/)).toHaveTextContent(
      /Function calls are not supported/,
    );
    expect(screen.getByText(/Warning:/)).toHaveTextContent(
      /Undeclared symbol: sqrt/,
    );

    // Undeclared constants like pi trigger an undeclared-symbol warning unless explicitly declared
    await user.clear(input);
    await user.type(input, "pi * C_0 / C_e");
    expect(input).toHaveAttribute("aria-invalid", "true");
    expect(screen.getByText(/Warning:/)).toHaveTextContent(
      /Undeclared symbol: pi/,
    );

    // Pure arithmetic with scientific notation and declared variables clears warning immediately
    await user.clear(input);
    await user.type(input, "1e-3 * V_b + C_0 / C_e");
    expect(input).toHaveAttribute("aria-invalid", "false");
    expect(input).toHaveAttribute(
      "aria-describedby",
      `${chipQuestion.id}-expression-help`,
    );
    expect(screen.queryByText(/Warning:/)).toBeNull();
  });

  it("validates graph coordinates against axis bounds inline after blur or submit", async () => {
    const user = userEvent.setup();
    render(<Assessment question={graphQuestion} enabled onSubmit={vi.fn()} />);
    const vehicle = within(screen.getByRole("group", { name: "Vehicle" }));
    const xInput = vehicle.getByLabelText("Dose (μM) coordinate");
    const yInput = vehicle.getByLabelText("Mean response (units) coordinate");

    expect(xInput).toHaveAttribute("aria-invalid", "false");
    await user.type(xInput, "5");
    // No premature error before blur
    expect(xInput).toHaveAttribute("aria-invalid", "false");

    await user.tab();
    expect(xInput).toHaveAttribute("aria-invalid", "true");
    expect(xInput).toHaveAttribute(
      "aria-describedby",
      `${graphQuestion.id}-vehicle-x-bounds-error`,
    );
    expect(
      vehicle.getByText(/outside the Dose \(μM\) axis bounds \(0 to 1\)/),
    ).toBeInTheDocument();

    // Entering an in-bounds coordinate clears the error immediately
    await user.clear(xInput);
    await user.type(xInput, "0.5");
    expect(xInput).toHaveAttribute("aria-invalid", "false");
    expect(xInput).not.toHaveAttribute("aria-describedby");

    // Out-of-bounds y coordinate also validates on blur
    await user.type(yInput, "-2");
    await user.tab();
    expect(yInput).toHaveAttribute("aria-invalid", "true");
    expect(
      vehicle.getByText(
        /outside the Mean response \(units\) axis bounds \(0 to 10\)/,
      ),
    ).toBeInTheDocument();
  });

  it("reveals unblurred graph bounds validation errors on form submit", async () => {
    const user = userEvent.setup();
    const submit = vi.fn().mockResolvedValue(attempt);
    const { container } = render(
      <Assessment question={graphQuestion} enabled onSubmit={submit} />,
    );
    const vehicle = within(screen.getByRole("group", { name: "Vehicle" }));
    const xInput = vehicle.getByLabelText("Dose (μM) coordinate");

    await user.type(xInput, "5");
    expect(xInput).toHaveFocus();
    expect(xInput).toHaveAttribute("aria-invalid", "false");

    // Submit without blurring the coordinate input
    fireEvent.submit(container.querySelector("form")!);
    expect(xInput).toHaveAttribute("aria-invalid", "true");
    expect(xInput).toHaveAttribute(
      "aria-describedby",
      `${graphQuestion.id}-vehicle-x-bounds-error`,
    );
    expect(
      vehicle.getByText(/outside the Dose \(μM\) axis bounds \(0 to 1\)/),
    ).toBeInTheDocument();
    await waitFor(() =>
      expect(submit).toHaveBeenCalledWith({ vehicle_x: "5" }, undefined),
    );
    expect(
      await screen.findByText("1 / 1 practice points"),
    ).toBeInTheDocument();
  });

  it("displays a non-leaky live lexical significant-figure counter without aria-live spam", async () => {
    const user = userEvent.setup();
    render(
      <Assessment
        question={{ ...numericQuestion, significant_figures: 3 }}
        enabled
        onSubmit={vi.fn()}
      />,
    );

    const charCounter = screen.getByText("(0/1000)");
    expect(charCounter).not.toHaveAttribute("aria-live");

    const sigFigCounter = screen.getByText(/0 significant figures detected/);
    expect(sigFigCounter).not.toHaveAttribute("aria-live");

    const input = screen.getByLabelText("Numerical value");
    await user.type(input, "1.20");
    expect(
      screen.getByText(/3 significant figures detected/),
    ).toBeInTheDocument();

    await user.clear(input);
    await user.type(input, "1200");
    expect(
      screen.getByText(/2 significant figures detected/),
    ).toBeInTheDocument();

    await user.clear(input);
    await user.type(input, "1200.");
    expect(
      screen.getByText(/4 significant figures detected/),
    ).toBeInTheDocument();

    await user.clear(input);
    await user.type(input, "5");
    expect(
      screen.getByText(/1 significant figure detected/),
    ).toBeInTheDocument();

    await user.clear(input);
    await user.type(input, "−1.40 × 10²");
    expect(
      screen.getByText(/3 significant figures detected/),
    ).toBeInTheDocument();
  });

  it("counts significant figures on data_interpretation fields with spaced/compact units and rejects malformed multi-number strings", async () => {
    const user = userEvent.setup();
    const sigFigDataQuestion: Question = {
      ...dataInterpretationQuestion,
      response_fields: dataInterpretationQuestion.response_fields!.map(
        (field) =>
          field.id === "difference"
            ? { ...field, significant_figures: 2 }
            : field,
      ),
    };
    const { container } = render(
      <Assessment question={sigFigDataQuestion} enabled onSubmit={vi.fn()} />,
    );

    const counter = container.querySelector(".sigfig-counter") as HTMLElement;
    expect(counter).not.toBeNull();
    expect(counter).not.toHaveAttribute("aria-live");
    expect(counter).toHaveTextContent(/0 significant figures detected/);

    const diffInput = screen.getByLabelText(
      /Calculate treatment minus control/,
    );
    await user.type(diffInput, "4.0 μM");
    expect(counter).toHaveTextContent(/2 significant figures detected/);

    await user.clear(diffInput);
    await user.type(diffInput, "12.5%");
    expect(counter).toHaveTextContent(/3 significant figures detected/);

    await user.clear(diffInput);
    await user.type(diffInput, "4.0μM");
    expect(counter).toHaveTextContent(/2 significant figures detected/);

    await user.clear(diffInput);
    await user.type(diffInput, "37.0°C");
    expect(counter).toHaveTextContent(/3 significant figures detected/);

    await user.clear(diffInput);
    await user.type(diffInput, "1.20 34");
    expect(counter).toHaveTextContent(/0 significant figures detected/);
  });

  it("allows blank unit submission when unit_required is false while enforcing unit when true or omitted", async () => {
    const user = userEvent.setup();
    const submitOptional = vi.fn().mockResolvedValue(attempt);
    const optionalUnitQuestion: Question = {
      ...numericQuestion,
      unit_required: false,
    };
    const { unmount } = render(
      <Assessment
        question={optionalUnitQuestion}
        enabled
        onSubmit={submitOptional}
      />,
    );

    const optionalUnitInput = screen.getByLabelText(
      "Unit (optional — expected: µmol/min)",
    );
    expect(optionalUnitInput).not.toBeRequired();
    await user.type(screen.getByLabelText("Numerical value"), "80");
    await user.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );
    expect(screen.queryByRole("alert")).toBeNull();
    expect(submitOptional).toHaveBeenCalledWith("80", undefined);
    unmount();

    const submitRequired = vi.fn().mockResolvedValue(attempt);
    const requiredUnitQuestion: Question = {
      ...numericQuestion,
      unit_required: true,
    };
    const { container } = render(
      <Assessment
        question={requiredUnitQuestion}
        enabled
        onSubmit={submitRequired}
      />,
    );
    const requiredUnitInput = screen.getByLabelText("Unit");
    expect(requiredUnitInput).toBeRequired();
    await user.type(screen.getByLabelText("Numerical value"), "80");
    fireEvent.submit(container.querySelector("form")!);
    expect(screen.getByRole("alert")).toHaveTextContent(
      "Enter the unit for this quantity.",
    );
    expect(submitRequired).not.toHaveBeenCalled();
  });

  it("aligns trailing-unit significant-figure counting with unit-bearing vs dimensionless numeric questions and resets oversized CSV input", async () => {
    const user = userEvent.setup();
    const { unmount } = render(
      <Assessment
        question={{ ...numericQuestion, significant_figures: 2 }}
        enabled
        onSubmit={vi.fn()}
      />,
    );
    const unitBearingInput = screen.getByLabelText("Numerical value");
    await user.type(unitBearingInput, "4.0 µmol/min");
    expect(
      screen.getByText(/2 significant figures detected/),
    ).toBeInTheDocument();
    unmount();

    const dimensionless = render(
      <Assessment
        question={{
          ...numericQuestion,
          unit: undefined,
          significant_figures: 2,
        }}
        enabled
        onSubmit={vi.fn()}
      />,
    );
    await user.type(screen.getByLabelText("Numerical value"), "4.0 µmol/min");
    expect(
      screen.getByText(/0 significant figures detected/),
    ).toBeInTheDocument();
    dimensionless.unmount();

    render(
      <Assessment
        question={{ ...fileUploadQuestion, max_upload_bytes: 4 }}
        enabled
        onSubmit={vi.fn()}
      />,
    );
    const fileInput = screen.getByLabelText(
      "CSV file upload",
    ) as HTMLInputElement;
    expect(
      document.getElementById("csv-summary-upload-help"),
    ).toHaveTextContent("Maximum size: 4 bytes.");
    await user.upload(
      fileInput,
      new File(["12345"], "large.csv", { type: "text/csv" }),
    );
    expect(fileInput).toHaveAttribute("aria-invalid", "true");
    expect(fileInput).toHaveAttribute(
      "aria-describedby",
      "csv-summary-upload-help csv-summary-upload-error",
    );
    expect(fileInput.value).toBe("");
    expect(screen.getByRole("alert")).toHaveTextContent("larger than 4 bytes");
  });

  it("accepts inline trailing units on unit-bearing numeric items consistent with the sig-fig counter and renders custom alerts via noValidate", async () => {
    const user = userEvent.setup();
    const submitOptional = vi.fn().mockResolvedValue(attempt);
    const { container, unmount } = render(
      <Assessment
        question={{
          ...numericQuestion,
          unit_required: false,
          significant_figures: 2,
        }}
        enabled
        onSubmit={submitOptional}
        onAppeal={vi.fn()}
      />,
    );

    const form = container.querySelector("form") as HTMLFormElement;
    expect(form).toHaveAttribute("novalidate");

    // Clicking Submit on an empty required field runs React validation (no native browser block)
    await user.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );
    expect(screen.getByRole("alert")).toHaveTextContent(
      "Enter a finite numerical value.",
    );
    expect(submitOptional).not.toHaveBeenCalled();

    // Entering an inline unit ("4.0 µmol/min") matches the 2 sig-fig readout and submits cleanly
    const valueInput = screen.getByLabelText("Numerical value");
    await user.type(valueInput, "4.0 µmol/min");
    expect(
      screen.getByText(/2 significant figures detected/),
    ).toBeInTheDocument();
    await user.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );
    expect(screen.queryByRole("alert")).toBeNull();
    expect(submitOptional).toHaveBeenCalledWith("4.0 µmol/min", undefined);

    // Appeal form also sets noValidate so short reasons trigger the accessible alert
    const appealForm = container.querySelector(
      "form.appeal-form",
    ) as HTMLFormElement;
    expect(appealForm).toHaveAttribute("novalidate");
    await user.type(screen.getByLabelText("Reason for review"), "Too short");
    await user.click(
      screen.getByRole("button", { name: "Send for human review" }),
    );
    expect(screen.getByRole("alert")).toHaveTextContent(
      /at least 20 characters/,
    );
    unmount();

    // Overflowing exponents and malformed multi-number strings are still rejected on unit-bearing items
    const submitRequired = vi.fn().mockResolvedValue(attempt);
    const second = render(
      <Assessment
        question={{ ...numericQuestion, significant_figures: 2 }}
        enabled
        onSubmit={submitRequired}
      />,
    );
    await user.type(screen.getByLabelText("Numerical value"), "1e400 µmol/min");
    await user.type(screen.getByLabelText("Unit"), "µmol/min");
    await user.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );
    expect(screen.getByRole("alert")).toHaveTextContent(
      "Enter a finite numerical value.",
    );
    expect(submitRequired).not.toHaveBeenCalled();

    await user.clear(screen.getByLabelText("Numerical value"));
    await user.type(screen.getByLabelText("Numerical value"), "1.20 34");
    await user.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );
    expect(screen.getByRole("alert")).toHaveTextContent(
      "Enter a finite numerical value.",
    );
    expect(submitRequired).not.toHaveBeenCalled();

    // Valid inline-unit value with required unit box populated submits cleanly
    await user.clear(screen.getByLabelText("Numerical value"));
    await user.type(screen.getByLabelText("Numerical value"), "4.0 µmol/min");
    await user.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );
    expect(submitRequired).toHaveBeenCalledWith("4.0 µmol/min", "µmol/min");
    second.unmount();

    // Dimensionless numeric questions still reject trailing unit text
    const submitDimensionless = vi.fn();
    render(
      <Assessment
        question={{ ...numericQuestion, unit: undefined }}
        enabled
        onSubmit={submitDimensionless}
      />,
    );
    await user.type(screen.getByLabelText("Numerical value"), "4.0 µmol/min");
    await user.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );
    expect(screen.getByRole("alert")).toHaveTextContent(
      "Enter a finite numerical value.",
    );
    expect(submitDimensionless).not.toHaveBeenCalled();
  });

  it("keeps a persistent aria-live wrapper around FeedbackView and accepts extended inline units (superscripts, dot operator, 1/μm, 1/Ω)", async () => {
    const user = userEvent.setup();
    const submit = vi.fn().mockResolvedValue(attempt);
    const { container } = render(
      <Assessment
        question={{
          ...numericQuestion,
          unit: "W⋅m⁻²",
          unit_required: false,
          significant_figures: 3,
        }}
        enabled
        onSubmit={submit}
      />,
    );

    // Persistent polite live region exists BEFORE submission
    const liveWrapper = container.querySelector('[aria-live="polite"]');
    expect(liveWrapper).not.toBeNull();
    expect(liveWrapper?.textContent).toBe("");

    const input = screen.getByLabelText("Numerical value");
    for (const sample of [
      "5.00 W⋅m⁻²",
      "1.20 1/μm",
      "3.50 m⁴",
      "2.00 1/Ω",
      "4.50 m⁺²",
    ]) {
      await user.clear(input);
      await user.type(input, sample);
      expect(
        screen.getByText(/3 significant figures detected/),
      ).toBeInTheDocument();
    }

    await user.click(
      screen.getByRole("button", { name: "Submit practice response" }),
    );
    expect(submit).toHaveBeenCalledWith("4.50 m⁺²", undefined);
    await waitFor(() =>
      expect(liveWrapper).toHaveTextContent(
        "Correct result. Reasoning has not been assessed.",
      ),
    );
    expect(liveWrapper?.querySelector("[aria-live]")).toBeNull();
  });

  it("branches numeric response-field help text on unit_required", () => {
    const question: Question = {
      ...dataInterpretationQuestion,
      response_fields: [
        {
          id: "opt-diff",
          type: "numeric",
          prompt: "Optional-unit difference",
          options: [],
          unit: "μM",
          unit_required: false,
          points: 1,
        },
        {
          id: "req-diff",
          type: "numeric",
          prompt: "Required-unit difference",
          options: [],
          unit: "μM",
          unit_required: true,
          points: 1,
        },
      ],
    };
    render(<Assessment question={question} enabled onSubmit={vi.fn()} />);

    const optInput = screen.getByLabelText(/Optional-unit difference/);
    expect(
      document.getElementById(optInput.getAttribute("aria-describedby")!),
    ).toHaveTextContent(
      "Unit optional (μM); enter a bare number or include a compatible unit.",
    );

    const reqInput = screen.getByLabelText(/Required-unit difference/);
    expect(
      document.getElementById(reqInput.getAttribute("aria-describedby")!),
    ).toHaveTextContent("Include a unit compatible with μM.");
  });
});
