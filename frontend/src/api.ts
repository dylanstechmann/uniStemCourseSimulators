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

type RequestOptions = { signal?: AbortSignal };

async function request<T>(
  path: string,
  method = "GET",
  body?: unknown,
  options?: RequestOptions,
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

function get<T>(path: string, options?: RequestOptions): Promise<T> {
  return request<T>(path, "GET", undefined, options);
}

const encode = encodeURIComponent;
export const api = {
  async session(options?: RequestOptions) {
    const session = await get<Session>("/auth/session", options);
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
  courses: (options?: RequestOptions) =>
    get<CourseSummary[]>("/courses", options),
  benchProtocols: (options?: RequestOptions) =>
    get<BenchProtocolSummary[]>("/bench/protocols", options),
  benchProtocol: (id: string, options?: RequestOptions) =>
    get<BenchProtocol>(`/bench/protocols/${encode(id)}`, options),
  benchReplay: (
    id: string,
    seed: number,
    mode: "guided" | "practice",
    actions: BenchAction[],
    options?: RequestOptions,
  ) =>
    request<BenchRun>(
      `/bench/protocols/${encode(id)}/replay`,
      "POST",
      {
        seed,
        mode,
        actions,
      },
      options,
    ),
  curriculum: (options?: RequestOptions) =>
    get<CurriculumMap>("/curriculum", options),
  course: (id: string, options?: RequestOptions) =>
    get<Course>(`/courses/${encode(id)}`, options),
  archivedCourseVersions: (id: string, options?: RequestOptions) =>
    get<string[]>(`/courses/${encode(id)}/versions`, options),
  archivedCourse: (id: string, version: string, options?: RequestOptions) =>
    get<Course>(`/courses/${encode(id)}/versions/${encode(version)}`, options),
  lesson: (id: string, lesson: string, options?: RequestOptions) =>
    get<Lesson>(`/courses/${encode(id)}/lessons/${encode(lesson)}`, options),
  archivedLesson: (
    id: string,
    version: string,
    lesson: string,
    options?: RequestOptions,
  ) =>
    get<Lesson>(
      `/courses/${encode(id)}/versions/${encode(version)}/lessons/${encode(lesson)}`,
      options,
    ),
  sources: (options?: RequestOptions) => get<Source[]>("/sources", options),
  enrollments: (options?: RequestOptions) =>
    get<Enrollment[]>("/enrollments", options),
  learningSummary: (options?: RequestOptions) =>
    get<LearningSummaryResponse>("/learning/summary", options),
  enroll: (course_id: string) =>
    request<Enrollment>("/enrollments", "POST", { course_id }),
  upgradeEnrollment: (id: string) =>
    request<Enrollment>(`/enrollments/${encode(id)}/version`, "PUT", {}),
  assessmentPlan: (id: string, options?: RequestOptions) =>
    get<AssessmentPlan>(`/assessments/${encode(id)}`, options),
  gradedAssessment: (
    id: string,
    assessmentId: string,
    options?: RequestOptions,
  ) =>
    get<GradedAssessment>(
      `/assessments/${encode(id)}/${encode(assessmentId)}/questions`,
      options,
    ),
  practiceAssessment: (
    id: string,
    assessmentId: string,
    options?: RequestOptions,
  ) =>
    get<PracticeAssessment>(
      `/assessments/${encode(id)}/${encode(assessmentId)}/practice-questions`,
      options,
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
  gradedSubmissions: (id: string, options?: RequestOptions) =>
    get<GradedSubmission[]>(`/assessments/${encode(id)}/submissions`, options),
  requestGradedAppeal: (submissionId: string, reason: string) =>
    request<GradedSubmissionAppeal>(
      `/graded-submissions/${encode(submissionId)}/appeals`,
      "POST",
      { reason },
    ),
  gradedAppeals: (options?: RequestOptions) =>
    get<GradedSubmissionAppeal[]>("/graded-appeals", options),
  instructorGradedAppeals: (status = "open", options?: RequestOptions) =>
    get<InstructorGradedSubmissionAppeal[]>(
      `/instructor/graded-appeals?status=${encode(status)}`,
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
  progress: (id: string, options?: RequestOptions) =>
    get<Progress[]>(`/progress/${encode(id)}`, options),
  setProgress: (id: string, lesson: string, completed: boolean) =>
    request<Progress>(`/progress/${encode(id)}/${encode(lesson)}`, "PATCH", {
      completed,
    }),
  notes: (id: string, options?: RequestOptions) =>
    get<Note[]>(`/notes/${encode(id)}`, options),
  notebook: (
    query: string,
    courseId?: string,
    offset = 0,
    options?: RequestOptions,
  ) => {
    const params = new URLSearchParams({ q: query, offset: String(offset) });
    if (courseId) params.set("course_id", courseId);
    return get<NotebookPage>(`/notes?${params.toString()}`, options);
  },
  saveNote: (id: string, lesson: string, body: string) =>
    request<Note>(`/notes/${encode(id)}/${encode(lesson)}`, "PUT", { body }),
  caseDrafts: (id: string, options?: RequestOptions) =>
    get<CaseDraft[]>(`/case-drafts/${encode(id)}`, options),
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
  bookmarks: (options?: RequestOptions) => get<string[]>("/bookmarks", options),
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
  attempts: (id: string, options?: RequestOptions) =>
    get<Attempt[]>(`/attempts?course_id=${encode(id)}`, options),
  requestAppeal: (attemptId: string, reason: string) =>
    request<Appeal>(`/attempts/${encode(attemptId)}/appeals`, "POST", {
      reason,
    }),
  instructorAppeals: (status = "open", options?: RequestOptions) =>
    get<InstructorAppeal[]>(
      `/instructor/appeals?status=${encode(status)}`,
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
  gradebook: (id: string, options?: RequestOptions) =>
    get<Gradebook>(`/gradebook/${encode(id)}`, options),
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
    return get<DailyReviewQueue>(
      query ? `/reviews?${query}` : "/reviews",
      options?.signal ? { signal: options.signal } : undefined,
    );
  },
  reviewQueue: (id: string, options?: RequestOptions) =>
    get<ReviewQueue>(`/reviews/${encode(id)}`, options),
  reviewCard: (
    id: string,
    cardId: string,
    rating: CardRating,
    options?: RequestOptions,
  ) =>
    request<CardReviewResult>(
      `/courses/${encode(id)}/cards/${encode(cardId)}/reviews`,
      "POST",
      { rating },
      options,
    ),
  exportData: (options?: RequestOptions) =>
    get<unknown>("/learner/export", options),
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
