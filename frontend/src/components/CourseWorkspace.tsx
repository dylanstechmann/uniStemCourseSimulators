import {
  Suspense,
  useCallback,
  useEffect,
  useId,
  useMemo,
  useRef,
  useState,
} from "react";
import { api, ApiError, errorMessage, isAbortError } from "../api";
import { benchProtocolsForCourse } from "../benchCatalog";
import {
  computePrerequisiteClosure,
  getDownstreamUnlocks,
  getTracksForCourse,
} from "../curriculumGraph";
import { retryableLazy } from "../retryableLazy";
import { studyToolsForCourse } from "../studyToolCatalog";
import type {
  Attempt,
  AssessmentAnswer,
  AssessmentPlan,
  CardRating,
  Course,
  CourseSummary,
  CurriculumMap,
  Gradebook,
  GradedSubmission,
  Lesson,
  Note,
  Progress,
  ReviewQueue,
  Source,
} from "../types";
import { LessonStudy, LessonToc } from "./LessonStudy";
import { ChunkErrorBoundary } from "./ChunkErrorBoundary";
import { MarkdownReader } from "./MarkdownReader";
import { MaturityBadge } from "./MaturityBadge";
import { CourseSchedule } from "./CourseSchedule";

const AssessmentPlanView = retryableLazy(() =>
  import("./AssessmentPlanView").then((module) => ({
    default: module.AssessmentPlanView,
  })),
);
const CaseStudio = retryableLazy(() =>
  import("./CaseStudio").then((module) => ({
    default: module.CaseStudio,
  })),
);
const GradebookView = retryableLazy(() =>
  import("./GradebookView").then((module) => ({
    default: module.GradebookView,
  })),
);
const GradedAssessment = retryableLazy(() =>
  import("./GradedAssessment").then((module) => ({
    default: module.GradedAssessment,
  })),
);
const PracticeAssessmentView = retryableLazy(() =>
  import("./PracticeAssessmentView").then((module) => ({
    default: module.PracticeAssessmentView,
  })),
);
const ReviewQueueView = retryableLazy(() =>
  import("./ReviewQueueView").then((module) => ({
    default: module.ReviewQueueView,
  })),
);

export function CourseWorkspace({
  id,
  archivedVersion,
  lessonId,
  assessmentId,
  showGradebook,
  showReview = false,
  showCases = false,
  enrollmentVersion,
  catalog,
  curriculum = null,
  enrolledCourseIds = [],
  enrolled,
  hasSession,
  bookmarked,
  sources,
  onEnroll,
  onUpgrade,
  onBookmark,
}: {
  id: string;
  archivedVersion?: string;
  lessonId?: string;
  assessmentId?: string;
  showGradebook: boolean;
  showReview?: boolean;
  showCases?: boolean;
  enrollmentVersion?: string;
  catalog: CourseSummary[];
  curriculum?: CurriculumMap | null;
  enrolledCourseIds?: string[];
  enrolled: boolean;
  hasSession: boolean;
  bookmarked: boolean;
  sources: Source[];
  onEnroll: () => Promise<void>;
  onUpgrade: () => Promise<void>;
  onBookmark: (saved: boolean) => Promise<void>;
}) {
  const [course, setCourse] = useState<Course | null>(null);
  const [archivedVersions, setArchivedVersions] = useState<string[]>([]);
  const [lesson, setLesson] = useState<Lesson | null>(null);
  const [lessonError, setLessonError] = useState("");
  const [progress, setProgress] = useState<Progress[]>([]);
  const [notes, setNotes] = useState<Note[]>([]);
  const [attempts, setAttempts] = useState<Attempt[]>([]);
  const [gradebook, setGradebook] = useState<Gradebook | null>(null);
  const [assessmentPlan, setAssessmentPlan] = useState<AssessmentPlan | null>(
    null,
  );
  const [gradedSubmissions, setGradedSubmissions] = useState<
    GradedSubmission[]
  >([]);
  const [activeGradedAssessmentId, setActiveGradedAssessmentId] = useState<
    string | null
  >(null);
  const [activePracticeAssessmentId, setActivePracticeAssessmentId] = useState<
    string | null
  >(null);
  const [gradedFocusToken, setGradedFocusToken] = useState(0);
  const [practiceFocusToken, setPracticeFocusToken] = useState(0);
  const [reviewQueue, setReviewQueue] = useState<ReviewQueue | null>(null);
  const [reviewError, setReviewError] = useState("");
  const [reviewErrorAttempt, setReviewErrorAttempt] = useState(0);
  const [reviewRetrying, setReviewRetrying] = useState(false);
  const [reviewFocusToken, setReviewFocusToken] = useState(0);
  const [gradebookError, setGradebookError] = useState("");
  const [gradebookErrorCount, setGradebookErrorCount] = useState(0);
  const [gradebookRetrying, setGradebookRetrying] = useState(false);
  const [gradebookRefreshError, setGradebookRefreshError] = useState("");
  const [gradebookRefreshErrorCount, setGradebookRefreshErrorCount] =
    useState(0);
  const [gradebookRefreshRetrying, setGradebookRefreshRetrying] =
    useState(false);
  const [courseError, setCourseError] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  const isMountedRef = useRef(true);
  const currentCourseIdRef = useRef(id);
  currentCourseIdRef.current = id;
  const currentCourseVersionRef = useRef(course?.version ?? "");
  currentCourseVersionRef.current = course?.version ?? "";
  const courseEpochRef = useRef(0);
  const gradebookRef = useRef(gradebook);
  gradebookRef.current = gradebook;
  const gradebookLoadAbortRef = useRef<AbortController | null>(null);
  const gradebookLoadSeqRef = useRef(0);
  const gradebookRetryingRef = useRef(false);
  const gradebookRetryBtnRef = useRef<HTMLButtonElement>(null);
  const pendingGradebookRecoveryFocusRef = useRef(false);
  const gradebookRefreshAbortRef = useRef<AbortController | null>(null);
  const gradebookRefreshPendingModeRef = useRef<"gradebook" | "full" | null>(
    null,
  );
  const gradebookRefreshRetryingRef = useRef(false);
  const gradebookRefreshRetryBtnRef = useRef<HTMLButtonElement>(null);
  const courseHeadingRef = useRef<HTMLHeadingElement>(null);
  const workspaceMainRef = useRef<HTMLDivElement>(null);
  const rateSeqRef = useRef(0);
  const showGradebookRef = useRef(showGradebook);
  showGradebookRef.current = showGradebook;
  const reviewRetryingRef = useRef(false);
  const reviewRetryButtonRef = useRef<HTMLButtonElement>(null);
  const reviewRetryAbortRef = useRef<AbortController | null>(null);
  const readingProgressLabelId = useId();
  useEffect(() => {
    isMountedRef.current = true;
    return () => {
      isMountedRef.current = false;
    };
  }, []);
  const abortGradebookLoad = useCallback(() => {
    gradebookLoadAbortRef.current?.abort();
    gradebookLoadAbortRef.current = null;
    gradebookRetryingRef.current = false;
  }, []);
  const abortGradebookRefresh = useCallback(() => {
    gradebookRefreshAbortRef.current?.abort();
    gradebookRefreshAbortRef.current = null;
    gradebookRefreshPendingModeRef.current = null;
    gradebookRefreshRetryingRef.current = false;
  }, []);
  useEffect(() => {
    const controller = new AbortController();
    setCourse(null);
    setCourseError("");
    setError("");
    setActiveGradedAssessmentId(null);
    setActivePracticeAssessmentId(null);
    (archivedVersion
      ? api.archivedCourse(id, archivedVersion, { signal: controller.signal })
      : api.course(id, { signal: controller.signal })
    )
      .then((data) => {
        if (!controller.signal.aborted) setCourse(data);
      })
      .catch((error) => {
        if (!controller.signal.aborted && !isAbortError(error)) {
          setCourseError(errorMessage(error));
        }
      });
    return () => {
      controller.abort();
    };
  }, [id, archivedVersion]);
  useEffect(() => {
    if (!enrolled || archivedVersion) {
      setArchivedVersions([]);
      return;
    }
    const controller = new AbortController();
    api
      .archivedCourseVersions(id, { signal: controller.signal })
      .then((versions) => {
        if (!controller.signal.aborted) setArchivedVersions(versions);
      })
      .catch((error) => {
        if (!controller.signal.aborted && !isAbortError(error)) {
          console.warn(
            "Unable to load archived course versions",
            error instanceof ApiError
              ? error.status
              : error instanceof Error
                ? error.name
                : "error",
          );
          setArchivedVersions([]);
        }
      });
    return () => {
      controller.abort();
    };
  }, [id, enrolled, archivedVersion]);
  useEffect(() => {
    setError("");
  }, [id, archivedVersion, lessonId, showGradebook, showReview, showCases]);
  useEffect(() => {
    setLesson(null);
    setLessonError("");
    if (!lessonId) return;
    const controller = new AbortController();
    (archivedVersion
      ? api.archivedLesson(id, archivedVersion, lessonId, {
          signal: controller.signal,
        })
      : api.lesson(id, lessonId, { signal: controller.signal })
    )
      .then((data) => {
        if (!controller.signal.aborted) setLesson(data);
      })
      .catch((error) => {
        if (!controller.signal.aborted && !isAbortError(error)) {
          setLessonError(errorMessage(error));
        }
      });
    return () => {
      controller.abort();
    };
  }, [id, archivedVersion, lessonId]);
  const isCurrentEnrolled = Boolean(
    !archivedVersion &&
    enrolled &&
    course &&
    course.id === id &&
    (!enrollmentVersion || enrollmentVersion === course.version),
  );
  const needsNotes = isCurrentEnrolled && Boolean(lessonId);
  const needsAttempts =
    isCurrentEnrolled && (Boolean(lessonId) || showGradebook);
  const needsGradebook = isCurrentEnrolled && showGradebook;

  useEffect(() => {
    const controller = new AbortController();
    const epoch = ++courseEpochRef.current;
    const seq = ++rateSeqRef.current;
    reviewRetryingRef.current = false;
    reviewRetryAbortRef.current?.abort();
    reviewRetryAbortRef.current = null;
    setReviewRetrying(false);
    setReviewFocusToken(0);
    if (!isCurrentEnrolled) {
      setProgress([]);
      setNotes([]);
      setAttempts([]);
      setGradebook(null);
      setGradebookError("");
      setAssessmentPlan(null);
      setGradedSubmissions([]);
      setReviewQueue(null);
      setReviewError("");
      return () => {
        controller.abort();
        reviewRetryingRef.current = false;
        courseEpochRef.current += 1;
      };
    }
    setReviewError("");
    api
      .reviewQueue(id, { signal: controller.signal })
      .then((queue) => {
        if (
          !controller.signal.aborted &&
          courseEpochRef.current === epoch &&
          rateSeqRef.current === seq
        ) {
          setReviewQueue(queue);
          setReviewError("");
        }
      })
      .catch((error) => {
        if (
          !controller.signal.aborted &&
          !isAbortError(error) &&
          courseEpochRef.current === epoch &&
          rateSeqRef.current === seq
        ) {
          setReviewError(errorMessage(error));
          setReviewErrorAttempt((count) => count + 1);
        }
      });
    api
      .progress(id, { signal: controller.signal })
      .then((progressData) => {
        if (!controller.signal.aborted) setProgress(progressData);
      })
      .catch((error) => {
        if (!controller.signal.aborted && !isAbortError(error)) {
          setError(errorMessage(error));
        }
      });
    return () => {
      controller.abort();
      reviewRetryingRef.current = false;
      courseEpochRef.current += 1;
    };
  }, [id, isCurrentEnrolled, course?.version]);

  useEffect(() => {
    if (!needsNotes) return;
    const controller = new AbortController();
    api
      .notes(id, { signal: controller.signal })
      .then((notesData) => {
        if (!controller.signal.aborted) setNotes(notesData);
      })
      .catch((error) => {
        if (!controller.signal.aborted && !isAbortError(error)) {
          setError(errorMessage(error));
        }
      });
    return () => {
      controller.abort();
    };
  }, [id, needsNotes, course?.version]);

  useEffect(() => {
    if (!needsAttempts) return;
    const controller = new AbortController();
    api
      .attempts(id, { signal: controller.signal })
      .then((attemptsData) => {
        if (!controller.signal.aborted) setAttempts(attemptsData);
      })
      .catch((error) => {
        if (!controller.signal.aborted && !isAbortError(error)) {
          setError(errorMessage(error));
        }
      });
    return () => {
      controller.abort();
    };
  }, [id, needsAttempts, course?.version]);

  const loadGradebookBundle = useCallback(
    async (epoch: number, options?: { isRetry?: boolean }) => {
      gradebookLoadAbortRef.current?.abort();
      abortGradebookRefresh();
      const controller = new AbortController();
      gradebookLoadAbortRef.current = controller;
      const seq = ++gradebookLoadSeqRef.current;
      if (options?.isRetry) {
        gradebookRetryingRef.current = true;
        setGradebookRetrying(true);
      } else {
        gradebookRetryingRef.current = false;
        setGradebookRetrying(false);
        setGradebookError("");
      }
      setGradebookRefreshError("");
      setGradebookRefreshRetrying(false);
      try {
        const [gradebookData, assessmentPlanData, gradedSubmissionsData] =
          await Promise.all([
            api.gradebook(id, { signal: controller.signal }),
            api.assessmentPlan(id, { signal: controller.signal }),
            api.gradedSubmissions(id, { signal: controller.signal }),
          ]);
        if (
          !controller.signal.aborted &&
          isMountedRef.current &&
          courseEpochRef.current === epoch &&
          gradebookLoadSeqRef.current === seq &&
          showGradebookRef.current
        ) {
          const active = document.activeElement;
          const shouldRestoreFocus =
            Boolean(options?.isRetry) &&
            (!active ||
              active === document.body ||
              active === gradebookRetryBtnRef.current);
          pendingGradebookRecoveryFocusRef.current = shouldRestoreFocus;
          setGradebook(gradebookData);
          setAssessmentPlan(assessmentPlanData);
          setGradedSubmissions(gradedSubmissionsData);
          setGradebookError("");
          setGradebookRefreshError("");
        }
      } catch (loadError) {
        if (
          !controller.signal.aborted &&
          !isAbortError(loadError) &&
          isMountedRef.current &&
          courseEpochRef.current === epoch &&
          gradebookLoadSeqRef.current === seq &&
          showGradebookRef.current
        ) {
          pendingGradebookRecoveryFocusRef.current = false;
          setGradebook(null);
          setAssessmentPlan(null);
          setGradedSubmissions([]);
          setGradebookError(errorMessage(loadError));
          setGradebookErrorCount((count) => count + 1);
        }
      } finally {
        if (gradebookLoadAbortRef.current === controller) {
          gradebookLoadAbortRef.current = null;
          if (options?.isRetry || gradebookRetryingRef.current) {
            gradebookRetryingRef.current = false;
            if (isMountedRef.current && courseEpochRef.current === epoch) {
              setGradebookRetrying(false);
            }
          }
        }
      }
    },
    [id, abortGradebookRefresh],
  );

  useEffect(() => {
    gradebookLoadSeqRef.current += 1;
    abortGradebookLoad();
    abortGradebookRefresh();
    pendingGradebookRecoveryFocusRef.current = false;
    setGradebookRetrying(false);
    setGradebookRefreshError("");
    setGradebookRefreshRetrying(false);
    if (!needsGradebook) {
      return () => {
        gradebookLoadSeqRef.current += 1;
        abortGradebookLoad();
        abortGradebookRefresh();
        pendingGradebookRecoveryFocusRef.current = false;
      };
    }
    const epoch = courseEpochRef.current;
    void loadGradebookBundle(epoch, { isRetry: false });
    return () => {
      gradebookLoadSeqRef.current += 1;
      abortGradebookLoad();
      abortGradebookRefresh();
      pendingGradebookRecoveryFocusRef.current = false;
    };
  }, [
    id,
    needsGradebook,
    course?.version,
    abortGradebookLoad,
    abortGradebookRefresh,
    loadGradebookBundle,
  ]);

  useEffect(() => {
    if (
      !pendingGradebookRecoveryFocusRef.current ||
      !gradebook ||
      gradebookError
    ) {
      return;
    }
    pendingGradebookRecoveryFocusRef.current = false;
    const active = document.activeElement;
    if (active && active !== document.body) {
      return;
    }
    const gradebookHeading =
      workspaceMainRef.current?.querySelector<HTMLElement>("h2");
    if (gradebookHeading) {
      if (!gradebookHeading.hasAttribute("tabindex")) {
        gradebookHeading.setAttribute("tabindex", "-1");
      }
      gradebookHeading.focus();
    } else {
      courseHeadingRef.current?.focus();
    }
  }, [gradebook, gradebookError]);
  const previousAssessmentIdRef = useRef<string | undefined>(assessmentId);
  useEffect(() => {
    const previousAssessmentId = previousAssessmentIdRef.current;
    previousAssessmentIdRef.current = assessmentId;
    if (!showGradebook) {
      setActiveGradedAssessmentId(null);
      setActivePracticeAssessmentId(null);
      return;
    }
    if (!assessmentId) {
      if (previousAssessmentId !== undefined) {
        setActiveGradedAssessmentId(null);
        setActivePracticeAssessmentId(null);
      }
      return;
    }
    if (!assessmentPlan) return;
    const selected = assessmentPlan.assessments.find(
      (assessment) => assessment.id === assessmentId,
    );
    setActiveGradedAssessmentId(
      selected?.mode === "graded" ? selected.id : null,
    );
    setActivePracticeAssessmentId(
      selected?.mode === "practice" ? selected.id : null,
    );
  }, [assessmentId, assessmentPlan, showGradebook]);
  const initialHydratedAssessmentIdRef = useRef<string | undefined>(
    assessmentId,
  );
  const previousActiveGradedIdRef = useRef<string | null>(null);
  useEffect(() => {
    const previous = previousActiveGradedIdRef.current;
    previousActiveGradedIdRef.current = activeGradedAssessmentId;
    if (activeGradedAssessmentId && activeGradedAssessmentId !== previous) {
      if (
        previous === null &&
        initialHydratedAssessmentIdRef.current === activeGradedAssessmentId
      ) {
        initialHydratedAssessmentIdRef.current = undefined;
        return;
      }
      initialHydratedAssessmentIdRef.current = undefined;
      setGradedFocusToken((count) => count + 1);
    }
  }, [activeGradedAssessmentId]);
  const previousActivePracticeIdRef = useRef<string | null>(null);
  useEffect(() => {
    const previous = previousActivePracticeIdRef.current;
    previousActivePracticeIdRef.current = activePracticeAssessmentId;
    if (activePracticeAssessmentId && activePracticeAssessmentId !== previous) {
      if (
        previous === null &&
        initialHydratedAssessmentIdRef.current === activePracticeAssessmentId
      ) {
        initialHydratedAssessmentIdRef.current = undefined;
        return;
      }
      initialHydratedAssessmentIdRef.current = undefined;
      setPracticeFocusToken((count) => count + 1);
    }
  }, [activePracticeAssessmentId]);
  async function enroll() {
    setBusy(true);
    setError("");
    try {
      await onEnroll();
    } catch (error) {
      setError(errorMessage(error));
    } finally {
      setBusy(false);
    }
  }
  async function bookmark() {
    setBusy(true);
    setError("");
    try {
      await onBookmark(!bookmarked);
    } catch (error) {
      setError(errorMessage(error));
    } finally {
      setBusy(false);
    }
  }
  async function upgrade() {
    setBusy(true);
    setError("");
    try {
      await onUpgrade();
    } catch (error) {
      setError(errorMessage(error));
    } finally {
      setBusy(false);
    }
  }
  async function runGradebookRefresh(
    epoch: number,
    requestedMode: "gradebook" | "full",
    options?: { isRetry?: boolean },
  ) {
    const hadPendingInitialLoad = gradebookLoadAbortRef.current !== null;
    const effectiveMode: "gradebook" | "full" =
      requestedMode === "full" ||
      gradebookRefreshPendingModeRef.current === "full" ||
      hadPendingInitialLoad
        ? "full"
        : "gradebook";
    abortGradebookLoad();
    setGradebookRetrying(false);
    pendingGradebookRecoveryFocusRef.current = false;
    gradebookRefreshAbortRef.current?.abort();
    const controller = new AbortController();
    gradebookRefreshAbortRef.current = controller;
    const seq = ++gradebookLoadSeqRef.current;
    gradebookRefreshPendingModeRef.current = effectiveMode;
    try {
      let nextGradebook: Gradebook;
      let nextPlan: AssessmentPlan | undefined;
      let nextSubmissions: GradedSubmission[] | undefined;
      if (effectiveMode === "full") {
        [nextGradebook, nextPlan, nextSubmissions] = await Promise.all([
          api.gradebook(id, { signal: controller.signal }),
          api.assessmentPlan(id, { signal: controller.signal }),
          api.gradedSubmissions(id, { signal: controller.signal }),
        ]);
      } else {
        nextGradebook = await api.gradebook(id, {
          signal: controller.signal,
        });
      }
      if (
        !controller.signal.aborted &&
        isMountedRef.current &&
        courseEpochRef.current === epoch &&
        gradebookLoadSeqRef.current === seq &&
        showGradebookRef.current
      ) {
        const active = document.activeElement;
        const shouldRestoreFocus =
          Boolean(options?.isRetry) &&
          (!active ||
            active === document.body ||
            active === gradebookRefreshRetryBtnRef.current);
        setGradebook(nextGradebook);
        if (nextPlan !== undefined) setAssessmentPlan(nextPlan);
        if (nextSubmissions !== undefined)
          setGradedSubmissions(nextSubmissions);
        setGradebookError("");
        setGradebookRefreshError("");
        gradebookRefreshPendingModeRef.current = null;
        if (shouldRestoreFocus) {
          const gradebookHeading =
            workspaceMainRef.current?.querySelector<HTMLElement>("h2");
          if (gradebookHeading) {
            if (!gradebookHeading.hasAttribute("tabindex")) {
              gradebookHeading.setAttribute("tabindex", "-1");
            }
            gradebookHeading.focus();
          } else {
            courseHeadingRef.current?.focus();
          }
        }
      }
    } catch (refreshError) {
      if (
        !controller.signal.aborted &&
        !isAbortError(refreshError) &&
        isMountedRef.current &&
        courseEpochRef.current === epoch &&
        gradebookLoadSeqRef.current === seq &&
        showGradebookRef.current
      ) {
        if (gradebookRef.current) {
          setGradebookRefreshError(errorMessage(refreshError));
          setGradebookRefreshErrorCount((count) => count + 1);
        } else {
          setGradebookError(errorMessage(refreshError));
          setGradebookErrorCount((count) => count + 1);
        }
      }
    } finally {
      if (gradebookRefreshAbortRef.current === controller) {
        gradebookRefreshAbortRef.current = null;
        if (options?.isRetry || gradebookRefreshRetryingRef.current) {
          gradebookRefreshRetryingRef.current = false;
          if (isMountedRef.current && courseEpochRef.current === epoch) {
            setGradebookRefreshRetrying(false);
          }
        }
      }
    }
  }
  async function retryGradebookLoad() {
    if (
      !isCurrentEnrolled ||
      !showGradebookRef.current ||
      gradebookRetryingRef.current
    ) {
      return;
    }
    const epoch = courseEpochRef.current;
    await loadGradebookBundle(epoch, { isRetry: true });
  }
  async function retryGradebookRefresh() {
    if (
      !isCurrentEnrolled ||
      !showGradebookRef.current ||
      gradebookRefreshRetryingRef.current
    ) {
      return;
    }
    gradebookRefreshRetryingRef.current = true;
    setGradebookRefreshRetrying(true);
    const epoch = courseEpochRef.current;
    const mode = gradebookRefreshPendingModeRef.current ?? "gradebook";
    await runGradebookRefresh(epoch, mode, { isRetry: true });
  }
  async function submit(
    question: string,
    response: string | number | number[] | Record<string, string>,
    unit?: string,
    variantToken?: string | null,
  ) {
    const epoch = courseEpochRef.current;
    const attempt = await api.attempt(
      id,
      question,
      response,
      unit,
      variantToken,
    );
    if (!isMountedRef.current || courseEpochRef.current !== epoch) {
      return attempt;
    }
    setAttempts((previous) => [...previous, attempt]);
    if (showGradebookRef.current) {
      void runGradebookRefresh(epoch, "gradebook");
    } else {
      setGradebook(null);
    }
    return attempt;
  }
  async function requestAppeal(attemptId: string, reason: string) {
    const epoch = courseEpochRef.current;
    const appeal = await api.requestAppeal(attemptId, reason);
    if (!isMountedRef.current || courseEpochRef.current !== epoch) {
      return appeal;
    }
    setAttempts((previous) =>
      previous.map((attempt) =>
        attempt.id === attemptId
          ? { ...attempt, appeal, effective_score: appeal.effective_score }
          : attempt,
      ),
    );
    if (showGradebookRef.current) {
      void runGradebookRefresh(epoch, "gradebook");
    } else {
      setGradebook(null);
    }
    return appeal;
  }
  async function submitGradedAssessment(
    targetCourseId: string,
    targetAssessmentId: string,
    responses: Record<string, AssessmentAnswer>,
    assignmentToken?: string | null,
  ) {
    const epoch = courseEpochRef.current;
    const submission = await api.submitGradedAssessment(
      targetCourseId,
      targetAssessmentId,
      responses,
      assignmentToken,
    );
    if (
      !isMountedRef.current ||
      courseEpochRef.current !== epoch ||
      submission.course_id !== currentCourseIdRef.current ||
      (currentCourseVersionRef.current &&
        submission.content_version !== currentCourseVersionRef.current)
    ) {
      return submission;
    }
    setGradedSubmissions((previous) => [
      ...previous.filter((item) => item.id !== submission.id),
      submission,
    ]);
    if (showGradebookRef.current) {
      void runGradebookRefresh(epoch, "full");
    } else {
      setGradebook(null);
    }
    return submission;
  }
  async function requestGradedAppeal(submissionId: string, reason: string) {
    const epoch = courseEpochRef.current;
    const appeal = await api.requestGradedAppeal(submissionId, reason);
    if (!isMountedRef.current || courseEpochRef.current !== epoch) {
      return appeal;
    }
    setGradedSubmissions((previous) =>
      previous.map((submission) =>
        submission.id === submissionId
          ? {
              ...submission,
              appeal,
              effective_score: appeal.effective_score,
              effective_score_percent:
                Math.round(
                  (appeal.effective_score / submission.max_score) * 10000,
                ) / 100,
            }
          : submission,
      ),
    );
    if (showGradebookRef.current) {
      void runGradebookRefresh(epoch, "full");
    } else {
      setGradebook(null);
    }
    return appeal;
  }
  function cancelReviewRetry() {
    reviewRetryAbortRef.current?.abort();
    reviewRetryAbortRef.current = null;
    reviewRetryingRef.current = false;
    setReviewRetrying(false);
  }
  async function retryReviewQueue() {
    if (!isCurrentEnrolled || reviewRetryingRef.current) return;
    const epoch = courseEpochRef.current;
    const seq = ++rateSeqRef.current;
    reviewRetryingRef.current = true;
    setReviewRetrying(true);
    reviewRetryAbortRef.current?.abort();
    const controller = new AbortController();
    reviewRetryAbortRef.current = controller;
    try {
      const nextQueue = await api.reviewQueue(id, {
        signal: controller.signal,
      });
      if (courseEpochRef.current === epoch && rateSeqRef.current === seq) {
        const active = document.activeElement;
        const shouldRestoreFocus =
          !active ||
          active === document.body ||
          active === reviewRetryButtonRef.current;
        setReviewQueue(nextQueue);
        setReviewError("");
        if (shouldRestoreFocus) {
          setReviewFocusToken((count) => count + 1);
        }
      }
    } catch (error) {
      if (controller.signal.aborted || isAbortError(error)) {
        return;
      }
      if (courseEpochRef.current === epoch && rateSeqRef.current === seq) {
        setReviewError(errorMessage(error));
        setReviewErrorAttempt((count) => count + 1);
      }
    } finally {
      if (reviewRetryAbortRef.current === controller) {
        reviewRetryAbortRef.current = null;
      }
      if (courseEpochRef.current === epoch) {
        reviewRetryingRef.current = false;
        setReviewRetrying(false);
      }
    }
  }
  async function rateCard(
    cardId: string,
    rating: CardRating,
    options?: { signal?: AbortSignal },
  ) {
    const epoch = courseEpochRef.current;
    const result = await api.reviewCard(id, cardId, rating, options);
    if (courseEpochRef.current !== epoch) {
      return result;
    }
    if (options?.signal?.aborted) {
      return result;
    }
    const seq = ++rateSeqRef.current;
    try {
      const nextQueue = await api.reviewQueue(
        id,
        options?.signal ? { signal: options.signal } : undefined,
      );
      if (courseEpochRef.current === epoch && rateSeqRef.current === seq) {
        setReviewQueue(nextQueue);
        setReviewError("");
      }
    } catch (error) {
      if (options?.signal?.aborted || isAbortError(error)) {
        return result;
      }
      if (courseEpochRef.current === epoch && rateSeqRef.current === seq) {
        setReviewError(errorMessage(error));
        setReviewErrorAttempt((count) => count + 1);
      }
    }
    return result;
  }
  const cardSchedules = useMemo(
    () =>
      Object.fromEntries(
        reviewQueue
          ? [
              ...reviewQueue.due,
              ...reviewQueue.new,
              ...reviewQueue.upcoming,
            ].map((card) => [card.card_id, card.schedule])
          : [],
      ),
    [reviewQueue],
  );
  async function saveNote(body: string) {
    const epoch = courseEpochRef.current;
    const targetLessonId = lessonId!;
    const note = await api.saveNote(id, targetLessonId, body);
    if (!isMountedRef.current || courseEpochRef.current !== epoch) {
      return;
    }
    setNotes((previous) => [
      ...previous.filter((item) => item.lesson_id !== targetLessonId),
      note,
    ]);
  }
  async function markProgress(completed: boolean) {
    const epoch = courseEpochRef.current;
    const targetLessonId = lessonId!;
    const mark = await api.setProgress(id, targetLessonId, completed);
    if (!isMountedRef.current || courseEpochRef.current !== epoch) {
      return;
    }
    setProgress((previous) => [
      ...previous.filter((item) => item.lesson_id !== targetLessonId),
      mark,
    ]);
  }
  const courseLink = archivedVersion
    ? `#/course/${encodeURIComponent(id)}/version/${encodeURIComponent(archivedVersion)}`
    : `#/course/${encodeURIComponent(id)}`;
  const enrolledCourseIdSet = useMemo(
    () => new Set(enrolledCourseIds),
    [enrolledCourseIds],
  );
  const catalogById = useMemo(
    () => new Map(catalog.map((item) => [item.id, item])),
    [catalog],
  );
  const nodesById = useMemo(
    () => new Map((curriculum?.nodes ?? []).map((node) => [node.id, node])),
    [curriculum?.nodes],
  );
  const relatedTools = useMemo(
    () => (course ? studyToolsForCourse(course.id) : []),
    [course],
  );
  const relatedBench = useMemo(
    () => (course ? benchProtocolsForCourse(course.id) : []),
    [course],
  );
  const matchingTracks = useMemo(
    () => (course ? getTracksForCourse(curriculum, course.id) : []),
    [curriculum, course],
  );
  const { requiredBy, recommendedBy } = useMemo(
    () =>
      course
        ? getDownstreamUnlocks(curriculum, course.id)
        : { requiredBy: [], recommendedBy: [] },
    [curriculum, course],
  );
  const prerequisiteChain = useMemo(
    () =>
      course
        ? computePrerequisiteClosure(course.id, curriculum?.nodes ?? [])
        : [],
    [course, curriculum?.nodes],
  );
  const totalPrereqChainCourses = useMemo(
    () =>
      prerequisiteChain.reduce((sum, tier) => sum + tier.courseIds.length, 0),
    [prerequisiteChain],
  );
  function prerequisites(ids: string[], showReadiness = false) {
    return ids.length ? (
      <ul className="course-prereq-list">
        {ids.map((prerequisite) => {
          const node = nodesById.get(prerequisite);
          const catalogEntry = catalogById.get(prerequisite);
          const title = catalogEntry?.title || node?.title || prerequisite;
          const linkTarget = catalogEntry ? prerequisite : node?.package_id;
          const satisfied = enrolledCourseIdSet.has(prerequisite);
          return (
            <li key={prerequisite} className="course-prereq-item">
              {linkTarget ? (
                <a href={`#/course/${encodeURIComponent(linkTarget)}`}>
                  {title}
                </a>
              ) : (
                <span>{title}</span>
              )}
              {showReadiness && hasSession && (
                <span
                  className={`course-prereq-status-chip ${
                    satisfied ? "is-satisfied" : "is-pending"
                  }`}
                  data-satisfied={satisfied ? "true" : "false"}
                >
                  <span aria-hidden="true">{satisfied ? "✓" : "○"}</span>{" "}
                  {satisfied ? "Enrolled" : "Not yet enrolled"}
                </span>
              )}
            </li>
          );
        })}
      </ul>
    ) : (
      <p>None represented in the current course graph.</p>
    );
  }
  if (!course)
    return (
      <>
        <h1>Course workspace</h1>
        {courseError ? (
          <p className="error" role="alert">
            {courseError}
          </p>
        ) : (
          <p role="status">Loading course…</p>
        )}
      </>
    );
  const needsVersionReview = Boolean(
    !archivedVersion &&
    enrolled &&
    enrollmentVersion &&
    enrollmentVersion !== course.version,
  );
  const flatLessons = course.modules.flatMap((module) => module.lessons);
  const currentLessonIndex = lessonId
    ? flatLessons.findIndex((item) => item.id === lessonId)
    : -1;
  const previousLessonItem =
    currentLessonIndex > 0 ? flatLessons[currentLessonIndex - 1] : undefined;
  const nextLessonItem =
    currentLessonIndex >= 0 && currentLessonIndex < flatLessons.length - 1
      ? flatLessons[currentLessonIndex + 1]
      : undefined;
  const previousLesson = previousLessonItem
    ? {
        id: previousLessonItem.id,
        title: previousLessonItem.title,
        href: `${courseLink}/lesson/${encodeURIComponent(previousLessonItem.id)}`,
      }
    : undefined;
  const nextLesson = nextLessonItem
    ? {
        id: nextLessonItem.id,
        title: nextLessonItem.title,
        href: `${courseLink}/lesson/${encodeURIComponent(nextLessonItem.id)}`,
      }
    : undefined;
  const currentLessonIds = new Set(flatLessons.map((item) => item.id));
  const totalLessons =
    currentLessonIds.size > 0 ? currentLessonIds.size : course.lesson_count;
  const readLessons =
    currentLessonIds.size > 0
      ? progress.filter(
          (item) => item.completed && currentLessonIds.has(item.lesson_id),
        ).length
      : Math.min(
          totalLessons,
          progress.filter((item) => item.completed).length,
        );
  const readPercent =
    totalLessons > 0 ? Math.round((readLessons / totalLessons) * 100) : 0;
  const completedLessonIds = new Set(
    progress.filter((item) => item.completed).map((item) => item.lesson_id),
  );
  const nextUnreadLesson = flatLessons.find(
    (item) => !completedLessonIds.has(item.id),
  );
  const showResumeAction =
    enrolled &&
    !archivedVersion &&
    !needsVersionReview &&
    !lessonId &&
    !showGradebook &&
    !showReview &&
    !showCases &&
    flatLessons.length > 0;
  function renderUnlockItem(node: (typeof requiredBy)[number]) {
    const isAlreadyEnrolled = enrolledCourseIdSet.has(node.id);
    const missingRequiredPrereqs = (
      node.prerequisites?.course_ids ?? []
    ).filter((reqId) => !enrolledCourseIdSet.has(reqId));
    const isReady = !isAlreadyEnrolled && missingRequiredPrereqs.length === 0;
    const isSoleSelfPrereqMissing =
      !isAlreadyEnrolled &&
      missingRequiredPrereqs.length === 1 &&
      missingRequiredPrereqs[0] === course!.id;
    const statusClass = isAlreadyEnrolled
      ? "is-satisfied"
      : isReady
        ? "is-ready"
        : "is-pending";
    const statusState = isAlreadyEnrolled
      ? "enrolled"
      : isReady
        ? "ready"
        : "pending";
    const statusSymbol = isAlreadyEnrolled ? "✓" : isReady ? "→" : "○";
    const statusLabel = isAlreadyEnrolled
      ? "Enrolled"
      : isReady
        ? "Ready to enroll"
        : isSoleSelfPrereqMissing
          ? "Enroll in this course first"
          : `${missingRequiredPrereqs.length} more ${
              missingRequiredPrereqs.length === 1
                ? "prerequisite"
                : "prerequisites"
            } needed`;
    return (
      <li key={node.id} className="course-unlocks-item">
        <a href={`#/course/${encodeURIComponent(node.package_id ?? node.id)}`}>
          {node.title}
        </a>
        {hasSession && (
          <span
            className={`course-prereq-status-chip ${statusClass}`}
            data-unlock-status={statusState}
          >
            <span aria-hidden="true">{statusSymbol}</span> {statusLabel}
          </span>
        )}
      </li>
    );
  }
  return (
    <>
      <div className="section-heading">
        <div>
          <span className="eyebrow">
            {course.domain} · {course.level}
          </span>
          <h1 ref={courseHeadingRef} tabIndex={-1}>
            {course.title}
          </h1>
          <div className="inline-meta">
            <MaturityBadge maturity={course.maturity} />
            <span>Content v{course.version}</span>
            <span>{course.lesson_count} available lessons</span>
          </div>
        </div>
        {!archivedVersion && (
          <div className="actions">
            {!enrolled && (
              <button
                className="primary"
                onClick={enroll}
                disabled={!hasSession || busy}
              >
                Enroll in partial course
              </button>
            )}
            {enrolled && <span className="tag">Enrolled</span>}
            <button
              type="button"
              onClick={bookmark}
              disabled={!hasSession || busy}
            >
              {bookmarked ? "Remove bookmark" : "Bookmark course"}
            </button>
          </div>
        )}
      </div>
      <p className="lead">{course.description}</p>
      {enrolled &&
        !archivedVersion &&
        !needsVersionReview &&
        totalLessons > 0 && (
          <div className="course-reading-progress track-progress">
            <div className="track-progress-header">
              <span
                id={readingProgressLabelId}
                className="track-progress-label"
              >
                Reading progress: {readLessons} of {totalLessons} lessons marked
                read
              </span>
              <span className="track-progress-pct" aria-hidden="true">
                {readPercent}%
              </span>
            </div>
            <progress
              className="track-progress-bar"
              value={readLessons}
              max={totalLessons}
              aria-labelledby={readingProgressLabelId}
            />
            <p className="muted course-reading-progress-note">
              Self-marked reading progress is separate from practice results and
              is not mastery or a grade.
            </p>
            {showResumeAction && (
              <div className="course-resume-action">
                {nextUnreadLesson ? (
                  <a
                    className="course-resume-link"
                    href={`${courseLink}/lesson/${encodeURIComponent(nextUnreadLesson.id)}`}
                  >
                    {readLessons === 0
                      ? `Start first lesson: ${nextUnreadLesson.title}`
                      : `Continue reading: ${nextUnreadLesson.title}`}
                  </a>
                ) : (
                  <a
                    className="course-resume-link"
                    href={`${courseLink}/review`}
                  >
                    All lessons marked read — open Review queue
                  </a>
                )}
              </div>
            )}
          </div>
        )}
      {!archivedVersion &&
        archivedVersions.some((version) => version !== course.version) && (
          <section className="card" aria-labelledby="archived-versions-title">
            <h2 id="archived-versions-title">Earlier archived versions</h2>
            <p className="muted">
              These saved public packages open in read-only mode.
            </p>
            <ul>
              {archivedVersions
                .filter((version) => version !== course.version)
                .map((version) => (
                  <li key={version}>
                    <a
                      href={`#/course/${encodeURIComponent(id)}/version/${encodeURIComponent(version)}`}
                    >
                      Read version {version}
                    </a>
                  </li>
                ))}
            </ul>
          </section>
        )}
      {archivedVersion && (
        <aside className="notice" aria-label="Archived course version">
          <strong>Archived package · read-only</strong>
          <p>
            You are viewing the saved public content for version{" "}
            {archivedVersion}. Practice, notes, progress marks, and card ratings
            are disabled here.
          </p>
          <a href={`#/course/${encodeURIComponent(id)}`}>
            Open the current course version (
            {catalogById.get(id)?.version || "current"})
          </a>
          {!!course.case_studies?.length && (
            <p>
              <a href={`${courseLink}/cases`}>Read archived case studio</a>
            </p>
          )}
        </aside>
      )}
      {needsVersionReview && (
        <aside className="notice" aria-label="Course content update">
          <strong>Course content updated</strong>
          <p>
            Your saved attempts and reading marks remain attached to version{" "}
            {enrollmentVersion}. Review the current partial package and update
            your enrollment to continue saving work.
          </p>
          <p>
            <a
              href={`#/course/${encodeURIComponent(id)}/version/${encodeURIComponent(enrollmentVersion || "")}`}
            >
              Read your enrolled version ({enrollmentVersion})
            </a>
          </p>
          <button
            className="primary"
            onClick={upgrade}
            disabled={!hasSession || busy}
          >
            Update enrollment to version {course.version}
          </button>
        </aside>
      )}
      {!hasSession && (
        <p className="notice">
          <a href="#/account">Start a guest session or sign in</a> to enroll and
          save work. Public lesson reading remains available.
        </p>
      )}
      {course.limitations.length > 0 && (
        <aside className="notice" aria-label="Course limitations">
          <strong>Current limitations</strong>
          <p>{course.limitations[0]}</p>
          {course.limitations.length > 1 && (
            <details>
              <summary>
                Read all {course.limitations.length} course limitations
              </summary>
              <ul>
                {course.limitations.map((limitation, index) => (
                  <li key={index}>{limitation}</li>
                ))}
              </ul>
            </details>
          )}
        </aside>
      )}
      {error && (
        <p role="alert" className="error">
          {error}
        </p>
      )}
      {!archivedVersion && (
        <nav className="tabs" aria-label="Course views">
          <a
            href={courseLink}
            aria-current={
              !lessonId && !showGradebook && !showReview && !showCases
                ? "page"
                : undefined
            }
          >
            Syllabus and lessons
          </a>
          <a
            href={`${courseLink}/gradebook`}
            aria-current={showGradebook ? "page" : undefined}
          >
            Practice gradebook
          </a>
          <a
            href={`${courseLink}/review`}
            aria-current={showReview ? "page" : undefined}
          >
            Review queue
            {reviewQueue && reviewQueue.counts.due > 0
              ? ` (${reviewQueue.counts.due} due)`
              : ""}
          </a>
          <a
            href={
              relatedTools.length > 0
                ? `#/tools?course=${encodeURIComponent(course.id)}`
                : "#/tools"
            }
          >
            Study tools
            {relatedTools.length > 0 ? ` (${relatedTools.length})` : ""}
          </a>
          {relatedBench.length > 0 && (
            <a href={`#/bench?course=${encodeURIComponent(course.id)}`}>
              Bench labs ({relatedBench.length})
            </a>
          )}
          {!!course.case_studies?.length && (
            <a
              href={`${courseLink}/cases`}
              aria-current={showCases ? "page" : undefined}
            >
              Case studio
            </a>
          )}
        </nav>
      )}
      <div className={`workspace-grid${showCases ? " case-workspace" : ""}`}>
        {!showCases && (
          <aside className="card lesson-navigation">
            {lessonId && lesson && !showGradebook && !showReview && (
              <LessonToc lesson={lesson} />
            )}
            <h2>Available lessons</h2>
            {!archivedVersion && (
              <p className="muted">
                {progress.filter((item) => item.completed).length} marked read.
                This is self-reported progress.
              </p>
            )}
            <nav aria-label="Lessons">
              {course.modules.map((module) => (
                <section key={module.id}>
                  <h3>{module.title}</h3>
                  <ol>
                    {module.lessons.map((item) => (
                      <li key={item.id}>
                        <a
                          href={`${courseLink}/lesson/${encodeURIComponent(item.id)}`}
                          aria-current={
                            lessonId === item.id ? "page" : undefined
                          }
                        >
                          {item.title}
                        </a>
                        {!archivedVersion &&
                          completedLessonIds.has(item.id) && (
                            <span className="read-label">Read</span>
                          )}
                      </li>
                    ))}
                  </ol>
                </section>
              ))}
            </nav>
          </aside>
        )}
        <div className="workspace-main" ref={workspaceMainRef}>
          {showCases ? (
            <ChunkErrorBoundary
              key={`cases:${course.id}:${course.version}`}
              label="case studio"
            >
              <Suspense fallback={<p role="status">Loading case studio…</p>}>
                <CaseStudio
                  key={`${course.version}:${enrolled}`}
                  course={course}
                  enrolled={enrolled && hasSession}
                  enabled={
                    enrolled &&
                    hasSession &&
                    !needsVersionReview &&
                    !archivedVersion
                  }
                  archived={!!archivedVersion}
                />
              </Suspense>
            </ChunkErrorBoundary>
          ) : archivedVersion ? (
            lessonId ? (
              lesson ? (
                <LessonStudy
                  key={`${archivedVersion}:${lesson.id}`}
                  courseId={course.id}
                  contentVersion={course.version}
                  lesson={lesson}
                  enabled={false}
                  disabledMessage={`Version ${archivedVersion} is archived and read-only.`}
                  completed={false}
                  attempts={[]}
                  sources={sources}
                  onAttempt={async () => {
                    throw new Error("Archived lessons are read-only.");
                  }}
                  onAppeal={async () => {
                    throw new Error("Archived lessons are read-only.");
                  }}
                  onSaveNote={async () => {
                    throw new Error("Archived lessons are read-only.");
                  }}
                  onProgress={async () => {
                    throw new Error("Archived lessons are read-only.");
                  }}
                  previousLesson={previousLesson}
                  nextLesson={nextLesson}
                  showToc={false}
                />
              ) : lessonError ? (
                <section className="card">
                  <h2>Archived lesson unavailable</h2>
                  <p role="alert" className="error">
                    {lessonError}
                  </p>
                </section>
              ) : (
                <p role="status">Loading archived lesson…</p>
              )
            ) : (
              <>
                <CourseSchedule
                  courseId={id}
                  weeks={course.weeks}
                  linkPrefix={courseLink}
                  readOnly
                />
                <section className="card">
                  <h2>Syllabus</h2>
                  <MarkdownReader headingOffset={2}>
                    {course.syllabus_markdown}
                  </MarkdownReader>
                  <h3>Prerequisite knowledge</h3>
                  <p>{course.prerequisites.statement}</p>
                  <ul>
                    {course.prerequisites.knowledge.map((knowledge, index) => (
                      <li key={index}>{knowledge}</li>
                    ))}
                  </ul>
                </section>
                <section className="card">
                  <h2>Learning outcomes</h2>
                  <ul className="objectives">
                    {course.outcomes.map((objective) => (
                      <li key={objective.id}>
                        <span className="tag">{objective.bloom}</span>{" "}
                        {objective.description}
                      </li>
                    ))}
                  </ul>
                  <p className="muted">Content license: {course.license}.</p>
                </section>
              </>
            )
          ) : showGradebook ? (
            enrolled && !needsVersionReview && !gradebookError && gradebook ? (
              <ChunkErrorBoundary
                key={`gradebook:${course.id}`}
                resetKey={`gradebook:${course.id}:${activeGradedAssessmentId ?? ""}:${activePracticeAssessmentId ?? ""}`}
                label="practice gradebook"
              >
                <Suspense
                  fallback={<p role="status">Loading practice gradebook…</p>}
                >
                  {gradebookRefreshError && (
                    <div className="error review-queue-error">
                      <p key={gradebookRefreshErrorCount} role="alert">
                        Your update was saved, but gradebook totals could not
                        refresh: {gradebookRefreshError}
                      </p>
                      <button
                        ref={gradebookRefreshRetryBtnRef}
                        type="button"
                        aria-disabled={gradebookRefreshRetrying}
                        onClick={() => void retryGradebookRefresh()}
                      >
                        {gradebookRefreshRetrying ? "Retrying…" : "Retry"}
                      </button>
                    </div>
                  )}
                  {assessmentPlan && (
                    <AssessmentPlanView
                      plan={assessmentPlan}
                      onOpenAssessment={(targetId) => {
                        setActivePracticeAssessmentId(null);
                        setActiveGradedAssessmentId(targetId);
                        if (activeGradedAssessmentId === targetId) {
                          setGradedFocusToken((count) => count + 1);
                        }
                        const nextHash = `${courseLink}/gradebook/assessment/${encodeURIComponent(targetId)}`;
                        if (window.location.hash !== nextHash) {
                          window.location.hash = nextHash;
                        }
                      }}
                      onOpenPractice={(targetId) => {
                        setActiveGradedAssessmentId(null);
                        setActivePracticeAssessmentId(targetId);
                        if (activePracticeAssessmentId === targetId) {
                          setPracticeFocusToken((count) => count + 1);
                        }
                        const nextHash = `${courseLink}/gradebook/assessment/${encodeURIComponent(targetId)}`;
                        if (window.location.hash !== nextHash) {
                          window.location.hash = nextHash;
                        }
                      }}
                    />
                  )}
                  {activeGradedAssessmentId && (
                    <GradedAssessment
                      key={activeGradedAssessmentId}
                      courseId={id}
                      assessmentId={activeGradedAssessmentId}
                      enabled={enrolled && !needsVersionReview}
                      history={gradedSubmissions}
                      focusHeadingToken={gradedFocusToken}
                      onSubmit={submitGradedAssessment}
                      onAppeal={requestGradedAppeal}
                    />
                  )}
                  {activePracticeAssessmentId && (
                    <PracticeAssessmentView
                      key={activePracticeAssessmentId}
                      courseId={id}
                      assessmentId={activePracticeAssessmentId}
                      enabled={enrolled && !needsVersionReview}
                      attempts={attempts}
                      focusHeadingToken={practiceFocusToken}
                      onSubmit={submit}
                      onAppeal={requestAppeal}
                      onClose={() => {
                        setActivePracticeAssessmentId(null);
                        const gradebookHash = `${courseLink}/gradebook`;
                        if (
                          assessmentId ||
                          window.location.hash.startsWith(
                            `${gradebookHash}/assessment/`,
                          )
                        ) {
                          window.location.hash = gradebookHash;
                        }
                      }}
                    />
                  )}
                  <GradebookView
                    gradebook={gradebook}
                    attempts={attempts}
                    course={course}
                  />
                </Suspense>
              </ChunkErrorBoundary>
            ) : (
              <section className="card">
                <h2>Practice gradebook</h2>
                {gradebookError && enrolled && !needsVersionReview ? (
                  <div className="error review-queue-error">
                    <p key={gradebookErrorCount} role="alert">
                      {gradebookError}
                    </p>
                    <button
                      ref={gradebookRetryBtnRef}
                      type="button"
                      aria-disabled={gradebookRetrying}
                      onClick={() => void retryGradebookLoad()}
                    >
                      {gradebookRetrying ? "Retrying…" : "Retry"}
                    </button>
                  </div>
                ) : needsVersionReview ? (
                  <p>
                    Update your enrollment to access current practice tools.
                    Prior attempts and feedback remain available after the
                    update.
                  </p>
                ) : enrolled ? (
                  <p role="status">Loading saved practice evidence…</p>
                ) : (
                  <p>Enroll to view your practice attempts and gradebook.</p>
                )}
              </section>
            )
          ) : showReview ? (
            enrolled && !needsVersionReview && reviewQueue ? (
              <>
                {reviewError && (
                  <div className="error review-queue-error">
                    <p key={reviewErrorAttempt} role="alert">
                      Could not refresh the review queue (cards shown below may
                      be out of date): {reviewError}
                    </p>
                    <button
                      ref={reviewRetryButtonRef}
                      type="button"
                      aria-disabled={reviewRetrying}
                      onClick={() => void retryReviewQueue()}
                    >
                      {reviewRetrying ? "Retrying…" : "Retry loading queue"}
                    </button>
                    {reviewRetrying && (
                      <button
                        type="button"
                        className="review-cancel-button"
                        onClick={cancelReviewRetry}
                      >
                        Cancel retry
                      </button>
                    )}
                  </div>
                )}
                <ChunkErrorBoundary
                  key={`review:${course.id}`}
                  label="review queue"
                >
                  <Suspense
                    fallback={<p role="status">Loading review queue…</p>}
                  >
                    <ReviewQueueView
                      courseId={id}
                      queue={reviewQueue}
                      enabled={enrolled && !needsVersionReview}
                      onRate={rateCard}
                      focusHeadingToken={reviewFocusToken}
                    />
                  </Suspense>
                </ChunkErrorBoundary>
              </>
            ) : (
              <section className="card">
                <h2>Spaced retrieval review</h2>
                {reviewError ? (
                  <div className="error review-queue-error">
                    <p key={reviewErrorAttempt} role="alert">
                      {reviewError}
                    </p>
                    {enrolled && !needsVersionReview && (
                      <button
                        ref={reviewRetryButtonRef}
                        type="button"
                        aria-disabled={reviewRetrying}
                        onClick={() => void retryReviewQueue()}
                      >
                        {reviewRetrying ? "Retrying…" : "Retry loading queue"}
                      </button>
                    )}
                    {enrolled && !needsVersionReview && reviewRetrying && (
                      <button
                        type="button"
                        className="review-cancel-button"
                        onClick={cancelReviewRetry}
                      >
                        Cancel retry
                      </button>
                    )}
                  </div>
                ) : (
                  <p>
                    {needsVersionReview
                      ? "Update your enrollment to review this package's current retrieval cards."
                      : enrolled
                        ? "Loading your review schedule…"
                        : "Enroll to schedule retrieval-card reviews. Card text remains readable in each lesson."}
                  </p>
                )}
              </section>
            )
          ) : lessonId ? (
            lesson ? (
              <LessonStudy
                key={lesson.id}
                courseId={course.id}
                contentVersion={course.version}
                lesson={lesson}
                enabled={enrolled && !needsVersionReview}
                disabledMessage={
                  needsVersionReview
                    ? "Update your enrollment before saving new attempts or reading progress."
                    : undefined
                }
                note={notes.find((item) => item.lesson_id === lessonId)}
                completed={progress.some(
                  (item) => item.lesson_id === lessonId && item.completed,
                )}
                attempts={attempts}
                sources={sources}
                onAttempt={submit}
                onAppeal={requestAppeal}
                onSaveNote={saveNote}
                onProgress={markProgress}
                cardSchedules={cardSchedules}
                onRateCard={
                  enrolled && !needsVersionReview ? rateCard : undefined
                }
                previousLesson={previousLesson}
                nextLesson={nextLesson}
                showToc={false}
              />
            ) : lessonError ? (
              <section className="card">
                <h2>Lesson unavailable</h2>
                <p role="alert" className="error">
                  {lessonError}
                </p>
              </section>
            ) : (
              <p role="status">Loading lesson…</p>
            )
          ) : (
            <>
              <CourseSchedule courseId={id} weeks={course.weeks} />
              {matchingTracks.length > 0 && (
                <section
                  className="card"
                  aria-labelledby="course-degree-tracks-heading"
                >
                  <h2 id="course-degree-tracks-heading">
                    Degree tracks containing this course
                  </h2>
                  <p className="muted">
                    Goal-driven self-study tracks that include this course
                    (planning guides only; not accredited credentials).
                  </p>
                  <ul className="course-track-membership-list" role="list">
                    {matchingTracks.map(({ track, stage }) => (
                      <li
                        key={track.id}
                        className="course-track-membership-item"
                      >
                        <span
                          className={`course-track-stage-pill course-track-stage-${stage.toLowerCase()}`}
                        >
                          {stage}
                        </span>
                        <a
                          href={`#/courses?track=${encodeURIComponent(track.id)}`}
                        >
                          {track.title}
                        </a>
                      </li>
                    ))}
                  </ul>
                </section>
              )}
              {(requiredBy.length > 0 || recommendedBy.length > 0) && (
                <section
                  className="card"
                  aria-labelledby="course-unlocks-next-heading"
                >
                  <h2 id="course-unlocks-next-heading">Unlocks next</h2>
                  <p className="muted">
                    Courses in the catalog that build on this course (planning
                    guidance only; not credit equivalency).
                  </p>
                  {requiredBy.length > 0 && (
                    <>
                      <h3 className="course-unlocks-subheading">
                        Required prerequisite for
                      </h3>
                      <ul className="course-unlocks-list" role="list">
                        {requiredBy.map((node) => renderUnlockItem(node))}
                      </ul>
                    </>
                  )}
                  {recommendedBy.length > 0 && (
                    <details className="course-unlocks-recommended">
                      <summary>
                        Recommended follow-on courses ({recommendedBy.length})
                      </summary>
                      <ul className="course-unlocks-list" role="list">
                        {recommendedBy.map((node) => renderUnlockItem(node))}
                      </ul>
                    </details>
                  )}
                </section>
              )}
              {relatedTools.length > 0 && (
                <section
                  className="card"
                  aria-labelledby="course-study-tools-heading"
                >
                  <h2 id="course-study-tools-heading">
                    Interactive study tools
                  </h2>
                  <p className="muted">
                    Deterministic calculators paired with this course’s models
                    (ungraded scratch work).
                  </p>
                  <ul className="course-tools-list">
                    {relatedTools.map((tool) => (
                      <li key={tool.id}>
                        <a href={`#/tools/${tool.id}`}>{tool.title}</a>
                        <span className="muted"> — {tool.description}</span>
                      </li>
                    ))}
                  </ul>
                  <p className="course-scoped-link">
                    <a href={`#/tools?course=${encodeURIComponent(course.id)}`}>
                      Filter study tools to {course.title} (
                      {relatedTools.length})
                    </a>
                  </p>
                </section>
              )}
              {relatedBench.length > 0 && (
                <section
                  className="card"
                  aria-labelledby="course-bench-practice-heading"
                >
                  <h2 id="course-bench-practice-heading">
                    Bench practice simulations
                  </h2>
                  <p className="muted">
                    Server-replayed formative procedure simulations paired with
                    this course (ungraded, non-operational).
                  </p>
                  <ul className="course-tools-list">
                    {relatedBench.map((protocol) => (
                      <li key={protocol.id}>
                        <a href={`#/bench/${encodeURIComponent(protocol.id)}`}>
                          {protocol.title}
                        </a>
                      </li>
                    ))}
                  </ul>
                  <p className="course-scoped-link">
                    <a href={`#/bench?course=${encodeURIComponent(course.id)}`}>
                      Filter bench practice to {course.title} (
                      {relatedBench.length})
                    </a>
                  </p>
                </section>
              )}
              <section className="card">
                <h2>Syllabus</h2>
                <MarkdownReader headingOffset={2}>
                  {course.syllabus_markdown}
                </MarkdownReader>
                <h3>Prerequisite knowledge</h3>
                <p>{course.prerequisites.statement}</p>
                <ul>
                  {course.prerequisites.knowledge.map((knowledge, index) => (
                    <li key={index}>{knowledge}</li>
                  ))}
                </ul>
                <h3>Required course dependencies</h3>
                {prerequisites(course.prerequisites.course_ids, true)}
                {prerequisiteChain.length > 1 && (
                  <details className="prereq-chain">
                    <summary>
                      Prerequisite path ({totalPrereqChainCourses}{" "}
                      {totalPrereqChainCourses === 1 ? "course" : "courses"}{" "}
                      across {prerequisiteChain.length} tiers)
                    </summary>
                    <p className="muted">
                      Transitive required prerequisites ordered from earliest
                      foundations to immediate prerequisites (planning guidance
                      only; not university equivalency).
                    </p>
                    <ol className="prereq-chain-tiers">
                      {prerequisiteChain.map((tier, index) => {
                        const totalSteps = prerequisiteChain.length;
                        const stepLabel =
                          index === 0
                            ? `Step 1 of ${totalSteps} — Earliest foundations`
                            : index === totalSteps - 1
                              ? `Step ${totalSteps} of ${totalSteps} — Immediate prerequisites`
                              : `Step ${index + 1} of ${totalSteps} — Intermediate prerequisites`;
                        return (
                          <li key={tier.depth} className="prereq-chain-tier">
                            <p className="prereq-chain-tier-label">
                              <strong>{stepLabel}</strong>
                            </p>
                            {prerequisites(tier.courseIds, true)}
                          </li>
                        );
                      })}
                    </ol>
                  </details>
                )}
                <h3>Recommended preparation</h3>
                {prerequisites(course.prerequisites.recommended_course_ids)}
                <h3>Concurrent course dependencies</h3>
                {prerequisites(course.prerequisites.concurrent_course_ids)}
                <p className="muted">
                  These are uniStemCourseSimulators learning dependencies. They
                  do not establish university prerequisite equivalency.
                </p>
              </section>
              <section className="card">
                <h2>Learning outcomes</h2>
                <ul className="objectives">
                  {course.outcomes.map((objective) => (
                    <li key={objective.id}>
                      <span className="tag">{objective.bloom}</span>{" "}
                      {objective.description}
                    </li>
                  ))}
                </ul>
                <p className="muted">
                  Content license: {course.license}. Completion and external
                  review are not claimed for this partial package.
                </p>
              </section>
            </>
          )}
        </div>
      </div>
    </>
  );
}
