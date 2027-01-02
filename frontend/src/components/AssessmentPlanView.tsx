import { useId, useMemo, useState } from "react";
import type { AssessmentPlan } from "../types";

type AssessmentMode = AssessmentPlan["assessments"][number]["mode"];
type ModeFilter = "all" | AssessmentMode;

const MODE_LABELS: Record<AssessmentMode, string> = {
  practice: "Practice",
  graded: "Graded",
  "self-assessment": "Self-assessment",
};

function formatDate(value: string | null) {
  return value ? new Date(value).toLocaleString() : "Not scheduled";
}

export function AssessmentPlanView({
  plan,
  onOpenAssessment,
  onOpenPractice,
}: {
  plan: AssessmentPlan;
  onOpenAssessment?: (assessmentId: string) => void;
  onOpenPractice?: (assessmentId: string) => void;
}) {
  const [modeFilter, setModeFilter] = useState<ModeFilter>("all");
  const modeFilterId = useId();
  const presentModes = useMemo(() => {
    const present = new Set(
      plan.assessments.map((assessment) => assessment.mode),
    );
    return (Object.keys(MODE_LABELS) as AssessmentMode[]).filter((mode) =>
      present.has(mode),
    );
  }, [plan.assessments]);
  const visibleAssessments =
    modeFilter === "all"
      ? plan.assessments
      : plan.assessments.filter((assessment) => assessment.mode === modeFilter);
  const hasModeFilter = modeFilter !== "all";

  return (
    <section
      className="card assessment-plan"
      aria-label="Course assessment plan"
    >
      <div className="section-heading">
        <div>
          <h2>Course assessment plan</h2>
          <p>Enrollment snapshot · content v{plan.content_version}</p>
        </div>
        <span className="tag">
          {plan.grading_mode === "formative-only"
            ? "Formative only"
            : "Graded policy configured"}
        </span>
      </div>
      {plan.course_grade_status === "not_configured" ? (
        <p className="notice">
          No course grade is configured for this package. Practice points are
          study feedback and do not count as a university course grade.
        </p>
      ) : plan.course_grade_status === "configured_with_submissions" ? (
        <p className="notice">
          This version has saved graded-assignment results. The gradebook shows
          a current-to-date percentage under this package’s configured policy;
          that result does not establish course credit or completion.
        </p>
      ) : (
        <p className="notice">
          Weighted grade categories are configured, but no graded submissions
          are saved yet. The course-grade percentage is not calculated until
          there is released work.
        </p>
      )}
      {plan.categories.length > 0 && (
        <>
          <h3>Grade weights</h3>
          <ul>
            {plan.categories.map((category) => (
              <li key={category.id}>
                {category.title || category.id}:{" "}
                {Math.round(category.weight * 100)}%
              </li>
            ))}
          </ul>
          <p className="muted">
            Category aggregation:{" "}
            {plan.category_aggregation.replaceAll("-", " ")}.
          </p>
        </>
      )}
      <h3>Assignments and practice</h3>
      {plan.assessments.length === 0 ? (
        <p>No assessment records are defined in this course version.</p>
      ) : (
        <>
          <div
            className="assessment-plan-filters"
            role="group"
            aria-label="Filter assessment activities"
          >
            <div>
              <label htmlFor={modeFilterId}>Activity mode</label>
              <select
                id={modeFilterId}
                value={modeFilter}
                onChange={(event) =>
                  setModeFilter(event.currentTarget.value as ModeFilter)
                }
              >
                <option value="all">All activities</option>
                {presentModes.map((mode) => (
                  <option key={mode} value={mode}>
                    {MODE_LABELS[mode]}
                  </option>
                ))}
              </select>
            </div>
            {hasModeFilter && (
              <div className="assessment-plan-filter-actions">
                <button type="button" onClick={() => setModeFilter("all")}>
                  Clear filter
                </button>
              </div>
            )}
            <p
              className="muted assessment-plan-count"
              role="status"
              aria-live="polite"
              aria-atomic="true"
            >
              {hasModeFilter
                ? `Showing ${visibleAssessments.length} of ${plan.assessments.length} activities`
                : `Showing all ${plan.assessments.length} ${plan.assessments.length === 1 ? "activity" : "activities"}`}
            </p>
          </div>
          {visibleAssessments.length === 0 ? (
            <p className="notice assessment-plan-empty">
              No activities match the selected mode. Clear the filter to view
              the full assessment schedule.
            </p>
          ) : (
            <div
              className="table-scroll"
              role="region"
              aria-label="Scrollable assessment schedule"
              tabIndex={0}
            >
              <table>
                <caption>
                  Versioned assessment metadata. Private answer specifications
                  are not included in this plan.
                </caption>
                <thead>
                  <tr>
                    <th scope="col">Activity</th>
                    <th scope="col">Role</th>
                    <th scope="col">Week</th>
                    <th scope="col">Points</th>
                    <th scope="col">Release</th>
                    <th scope="col">Due</th>
                    <th scope="col">Status</th>
                    <th scope="col">Action</th>
                  </tr>
                </thead>
                <tbody>
                  {visibleAssessments.map((assessment) => (
                    <tr key={assessment.id}>
                      <th scope="row">{assessment.title}</th>
                      <td>{assessment.mode.replaceAll("-", " ")}</td>
                      <td>{assessment.week ?? "—"}</td>
                      <td>{assessment.points}</td>
                      <td>{formatDate(assessment.release_at)}</td>
                      <td>{formatDate(assessment.due_at)}</td>
                      <td>{assessment.schedule_status.replaceAll("_", " ")}</td>
                      <td>
                        {assessment.mode === "graded" ? (
                          <button
                            type="button"
                            onClick={() => onOpenAssessment?.(assessment.id)}
                            disabled={
                              !onOpenAssessment ||
                              assessment.schedule_status === "upcoming"
                            }
                          >
                            {assessment.schedule_status === "closed"
                              ? "View results"
                              : "Open assignment"}
                          </button>
                        ) : assessment.mode === "practice" &&
                          assessment.item_count > 0 ? (
                          <button
                            type="button"
                            onClick={() => onOpenPractice?.(assessment.id)}
                            disabled={!onOpenPractice}
                          >
                            Open practice set
                          </button>
                        ) : (
                          "—"
                        )}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </>
      )}
      <details>
        <summary>Assessment policies</summary>
        <dl>
          <dt>Attempts</dt>
          <dd>{plan.attempt_policy}</dd>
          <dt>Solution release</dt>
          <dd>{plan.solution_release}</dd>
          <dt>Late work</dt>
          <dd>{plan.late_policy}</dd>
          <dt>Appeals</dt>
          <dd>{plan.appeals}</dd>
          {plan.grading_mode === "graded-course" && (
            <>
              <dt>Answer protection</dt>
              <dd>
                {plan.assessment_protection === "protected"
                  ? "Graded questions and keys are kept outside the public repository."
                  : "Open: graded keys may be public, so a result relies on your own honesty."}
              </dd>
            </>
          )}
        </dl>
      </details>
    </section>
  );
}
