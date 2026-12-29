import type {
  Attempt,
  BenchAction,
  BenchProtocol,
  BenchProtocolSummary,
  BenchRun,
  CardRating,
  CardReviewResult,
  CaseDraft,
  Course,
  CurriculumMap,
  CourseSummary,
  DailyReviewQueue,
  Enrollment,
  Appeal,
  AssessmentAnswer,
  AssessmentPlan,
  InstructorAppeal,
  GradedSubmissionAppeal,
  InstructorGradedSubmissionAppeal,
  Gradebook,
  GradedAssessment,
  GradedSubmission,
  LearningSummaryResponse,
  Lesson,
  Note,
  NotebookPage,
  Progress,
  PracticeAssessment,
  ReviewQueue,
  Session,
  Source,
} from "./types";

const base = "/api/v1";
let csrfToken: string | null = null;

export class ApiError extends Error {
  constructor(
    message: string,
    public status: number,
  ) {
    super(message);
    this.name = "ApiError";
  }
}

async function request<T>(
  path: string,
  method = "GET",
  body?: unknown,
  options?: { signal?: AbortSignal },
): Promise<T> {
  const headers: Record<string, string> = { Accept: "application/json" };
  if (body !== undefined) headers["Content-Type"] = "application/json";
  if (method !== "GET" && csrfToken) headers["X-CSRF-Token"] = csrfToken;
  const response = await fetch(`${base}${path}`, {
    method,
    credentials: "include",
    headers,
    ...(body !== undefined ? { body: JSON.stringify(body) } : {}),
    ...(options?.signal ? { signal: options.signal } : {}),
  });
  if (!response.ok) {
    const error = (await response.json().catch(() => ({}))) as {
      detail?: unknown;
    };
    const message =
      typeof error.detail === "string"
        ? error.detail
        : `Request failed (${response.status}). Please review your input or try again.`;
    throw new ApiError(message, response.status);
  }
  if (response.status === 204) return undefined as T;
  return response.json() as Promise<T>;
}

const encode = encodeURIComponent;
export const api = {
  async session() {
    const session = await request<Session>("/auth/session");
    csrfToken = session.csrf_token;
    return session;
  },
  async guest() {
    await request("/auth/guest", "POST", {});
    return this.session();
  },
  async register(email: string, password: string) {
    await request("/auth/register", "POST", { email, password });
    return this.session();
  },
  async login(email: string, password: string) {
    await request("/auth/login", "POST", { email, password });
    return this.session();
  },
  async logout() {
    await request("/auth/logout", "POST");
    csrfToken = null;
  },
  courses: () => request<CourseSummary[]>("/courses"),
  benchProtocols: (options?: { signal?: AbortSignal }) =>
    request<BenchProtocolSummary[]>(
      "/bench/protocols",
      "GET",
      undefined,
      options,
    ),
  benchProtocol: (id: string, options?: { signal?: AbortSignal }) =>
    request<BenchProtocol>(
      `/bench/protocols/${encode(id)}`,
      "GET",
      undefined,
      options,
    ),
  benchReplay: (
    id: string,
    seed: number,
    mode: "guided" | "practice",
    actions: BenchAction[],
  ) =>
    request<BenchRun>(`/bench/protocols/${encode(id)}/replay`, "POST", {
      seed,
      mode,
      actions,
    }),
  curriculum: () => request<CurriculumMap>("/curriculum"),
  course: (id: string, options?: { signal?: AbortSignal }) =>
    request<Course>(`/courses/${encode(id)}`, "GET", undefined, options),
  archivedCourseVersions: (id: string, options?: { signal?: AbortSignal }) =>
    request<string[]>(
      `/courses/${encode(id)}/versions`,
      "GET",
      undefined,
      options,
    ),
  archivedCourse: (
    id: string,
    version: string,
    options?: { signal?: AbortSignal },
  ) =>
    request<Course>(
      `/courses/${encode(id)}/versions/${encode(version)}`,
      "GET",
      undefined,
      options,
    ),
  lesson: (id: string, lesson: string, options?: { signal?: AbortSignal }) =>
    request<Lesson>(
      `/courses/${encode(id)}/lessons/${encode(lesson)}`,
      "GET",
      undefined,
      options,
    ),
  archivedLesson: (
    id: string,
    version: string,
    lesson: string,
    options?: { signal?: AbortSignal },
  ) =>
    request<Lesson>(
      `/courses/${encode(id)}/versions/${encode(version)}/lessons/${encode(lesson)}`,
      "GET",
      undefined,
      options,
    ),
  sources: () => request<Source[]>("/sources"),
  enrollments: () => request<Enrollment[]>("/enrollments"),
  learningSummary: (options?: { signal?: AbortSignal }) =>
    request<LearningSummaryResponse>(
      "/learning/summary",
      "GET",
      undefined,
      options,
    ),
  enroll: (course_id: string) =>
    request<Enrollment>("/enrollments", "POST", { course_id }),
  upgradeEnrollment: (id: string) =>
    request<Enrollment>(`/enrollments/${encode(id)}/version`, "PUT", {}),
  assessmentPlan: (id: string, options?: { signal?: AbortSignal }) =>
    request<AssessmentPlan>(
      `/assessments/${encode(id)}`,
      "GET",
      undefined,
      options,
    ),
  gradedAssessment: (id: string, assessmentId: string) =>
    request<GradedAssessment>(
      `/assessments/${encode(id)}/${encode(assessmentId)}/questions`,
    ),
  practiceAssessment: (id: string, assessmentId: string) =>
    request<PracticeAssessment>(
      `/assessments/${encode(id)}/${encode(assessmentId)}/practice-questions`,
    ),
  submitGradedAssessment: (
    id: string,
    assessmentId: string,
    responses: Record<string, AssessmentAnswer>,
    assignmentToken?: string | null,
  ) =>
    request<GradedSubmission>(
      `/assessments/${encode(id)}/${encode(assessmentId)}/submissions`,
      "POST",
      {
        responses,
        ...(assignmentToken ? { assignment_token: assignmentToken } : {}),
      },
    ),
  gradedSubmissions: (id: string, options?: { signal?: AbortSignal }) =>
    request<GradedSubmission[]>(
      `/assessments/${encode(id)}/submissions`,
      "GET",
      undefined,
      options,
    ),
  requestGradedAppeal: (submissionId: string, reason: string) =>
    request<GradedSubmissionAppeal>(
      `/graded-submissions/${encode(submissionId)}/appeals`,
      "POST",
      { reason },
    ),
  gradedAppeals: () => request<GradedSubmissionAppeal[]>("/graded-appeals"),
  instructorGradedAppeals: (
    status = "open",
    options?: { signal?: AbortSignal },
  ) =>
    request<InstructorGradedSubmissionAppeal[]>(
      `/instructor/graded-appeals?status=${encode(status)}`,
      "GET",
      undefined,
      options,
    ),
  reviewGradedAppeal: (
    appealId: string,
    decision: "adjusted" | "upheld" | "declined",
    review_note: string,
    override_score?: number,
  ) =>
    request<InstructorGradedSubmissionAppeal>(
      `/instructor/graded-appeals/${encode(appealId)}/review`,
      "POST",
      {
        decision,
        review_note,
        ...(override_score !== undefined ? { override_score } : {}),
      },
    ),
  progress: (id: string, options?: { signal?: AbortSignal }) =>
    request<Progress[]>(`/progress/${encode(id)}`, "GET", undefined, options),
  setProgress: (id: string, lesson: string, completed: boolean) =>
    request<Progress>(`/progress/${encode(id)}/${encode(lesson)}`, "PATCH", {
      completed,
    }),
  notes: (id: string, options?: { signal?: AbortSignal }) =>
    request<Note[]>(`/notes/${encode(id)}`, "GET", undefined, options),
  notebook: (
    query: string,
    courseId?: string,
    offset = 0,
    options?: { signal?: AbortSignal },
  ) => {
    const params = new URLSearchParams({ q: query, offset: String(offset) });
    if (courseId) params.set("course_id", courseId);
    return request<NotebookPage>(
      `/notes?${params.toString()}`,
      "GET",
      undefined,
      options,
    );
  },
  saveNote: (id: string, lesson: string, body: string) =>
    request<Note>(`/notes/${encode(id)}/${encode(lesson)}`, "PUT", { body }),
  caseDrafts: (id: string) =>
    request<CaseDraft[]>(`/case-drafts/${encode(id)}`),
  saveCaseDraft: (
    id: string,
    caseId: string,
    body: {
      content_version: string;
      case_sha256: string;
      response: string;
      checked_criteria: string[];
      expected_revision: number;
    },
  ) =>
    request<CaseDraft>(
      `/case-drafts/${encode(id)}/${encode(caseId)}`,
      "PUT",
      body,
    ),
  bookmarks: () => request<string[]>("/bookmarks"),
  bookmark: (id: string, saved: boolean) =>
    request(`/bookmarks/${encode(id)}`, "PUT", { saved }),
  attempt: (
    id: string,
    question: string,
    response: string | number | number[] | Record<string, string>,
    unit?: string,
    variantToken?: string | null,
  ) =>
    request<Attempt>(
      `/courses/${encode(id)}/questions/${encode(question)}/attempts`,
      "POST",
      {
        response,
        ...(unit ? { unit } : {}),
        ...(variantToken ? { variant_token: variantToken } : {}),
      },
    ),
  attempts: (id: string, options?: { signal?: AbortSignal }) =>
    request<Attempt[]>(
      `/attempts?course_id=${encode(id)}`,
      "GET",
      undefined,
      options,
    ),
  requestAppeal: (attemptId: string, reason: string) =>
    request<Appeal>(`/attempts/${encode(attemptId)}/appeals`, "POST", {
      reason,
    }),
  instructorAppeals: (status = "open", options?: { signal?: AbortSignal }) =>
    request<InstructorAppeal[]>(
      `/instructor/appeals?status=${encode(status)}`,
      "GET",
      undefined,
      options,
    ),
  reviewAppeal: (
    appealId: string,
    decision: "adjusted" | "upheld" | "declined",
    review_note: string,
    override_score?: number,
  ) =>
    request<InstructorAppeal>(
      `/instructor/appeals/${encode(appealId)}/review`,
      "POST",
      {
        decision,
        review_note,
        ...(override_score !== undefined ? { override_score } : {}),
      },
    ),
  gradebook: (id: string, options?: { signal?: AbortSignal }) =>
    request<Gradebook>(`/gradebook/${encode(id)}`, "GET", undefined, options),
  dailyReviewQueue: (options?: {
    courseId?: string;
    courseIds?: string[];
    limit?: number;
    signal?: AbortSignal;
  }) => {
    const params = new URLSearchParams();
    if (options?.courseIds && options.courseIds.length > 0) {
      for (const cid of options.courseIds) {
        params.append("course_id", cid);
      }
    } else if (options?.courseId) {
      params.append("course_id", options.courseId);
    }
    if (options?.limit !== undefined)
      params.set("limit", String(options.limit));
    const query = params.toString();
    return request<DailyReviewQueue>(
      query ? `/reviews?${query}` : "/reviews",
      "GET",
      undefined,
      options?.signal ? { signal: options.signal } : undefined,
    );
  },
  reviewQueue: (id: string, options?: { signal?: AbortSignal }) =>
    request<ReviewQueue>(`/reviews/${encode(id)}`, "GET", undefined, options),
  reviewCard: (id: string, cardId: string, rating: CardRating) =>
    request<CardReviewResult>(
      `/courses/${encode(id)}/cards/${encode(cardId)}/reviews`,
      "POST",
      { rating },
    ),
  exportData: () => request<unknown>("/learner/export"),
  async deleteLearner() {
    await request("/learner", "DELETE");
    csrfToken = null;
  },
};

export function isAbortError(error: unknown): boolean {
  return (
    typeof error === "object" &&
    error !== null &&
    "name" in error &&
    (error as { name?: unknown }).name === "AbortError"
  );
}

export function errorMessage(error: unknown): string {
  return error instanceof Error
    ? error.message
    : "Unable to complete this action. Please try again.";
}
