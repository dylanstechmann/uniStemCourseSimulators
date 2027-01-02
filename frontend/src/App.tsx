import { Suspense, useEffect, useMemo, useRef, useState } from "react";
import { api, ApiError, errorMessage, isStaticDemo } from "./api";
import { stripFilterQueryParams } from "./filterQuery";
import { retryableLazy } from "./retryableLazy";
import type {
  CourseSummary,
  CurriculumMap,
  Enrollment,
  LearningCourseSummary,
  Session,
  Source,
} from "./types";
import { CourseCatalog } from "./components/CourseCatalog";
import { ChunkErrorBoundary } from "./components/ChunkErrorBoundary";
import {
  openQuickJumpDialog,
  QuickJumpDialog,
} from "./components/QuickJumpDialog";
import {
  clearPinnedTrackIds,
  readPinnedTrackIds,
  subscribePinnedTrackChanges,
  togglePinnedTrackId,
  writePinnedTrackIds,
} from "./pinnedTracks";
import {
  applyThemeMeta,
  computeComfortToggleTarget,
  getSystemTheme,
  readThemePreference,
  resolveTheme,
  subscribeThemeChanges,
  writeThemePreference,
  type ResolvedTheme,
  type ThemePreference,
} from "./theme";

const AccountPanel = retryableLazy(() =>
  import("./components/AccountPanel").then((module) => ({
    default: module.AccountPanel,
  })),
);
const BenchPractice = retryableLazy(() =>
  import("./components/BenchPractice").then((module) => ({
    default: module.BenchPractice,
  })),
);
const CourseWorkspace = retryableLazy(() =>
  import("./components/CourseWorkspace").then((module) => ({
    default: module.CourseWorkspace,
  })),
);
const DailyReviewHub = retryableLazy(() =>
  import("./components/DailyReviewHub").then((module) => ({
    default: module.DailyReviewHub,
  })),
);
const InstructorReview = retryableLazy(() =>
  import("./components/InstructorReview").then((module) => ({
    default: module.InstructorReview,
  })),
);
const MyLearningView = retryableLazy(() =>
  import("./components/MyLearningView").then((module) => ({
    default: module.MyLearningView,
  })),
);
const NotebookView = retryableLazy(() =>
  import("./components/NotebookView").then((module) => ({
    default: module.NotebookView,
  })),
);
const StudyTools = retryableLazy(() =>
  import("./components/StudyTools").then((module) => ({
    default: module.StudyTools,
  })),
);

const LARGE_TEXT_PREF_KEY = "unistem:pref:large-text";
const HIGH_CONTRAST_PREF_KEY = "unistem:pref:high-contrast";

function readBooleanPref(key: string): boolean {
  try {
    return window.localStorage.getItem(key) === "true";
  } catch {
    return false;
  }
}

function writeBooleanPref(key: string, value: boolean): void {
  try {
    window.localStorage.setItem(key, value ? "true" : "false");
  } catch {
    // Storage may be unavailable or restricted; keep in-memory state only.
  }
}

function currentRoute() {
  return window.location.hash.slice(1) || "/courses";
}
function decode(value?: string) {
  try {
    return value ? decodeURIComponent(value) : undefined;
  } catch {
    return undefined;
  }
}

export default function App() {
  const [route, setRoute] = useState(currentRoute);
  const [session, setSession] = useState<Session>({
    user: null,
    csrf_token: null,
  });
  const [sessionReady, setSessionReady] = useState(false);
  const [courses, setCourses] = useState<CourseSummary[]>([]);
  const [curriculum, setCurriculum] = useState<CurriculumMap | null>(null);
  const [sources, setSources] = useState<Source[]>([]);
  const [enrollments, setEnrollments] = useState<Enrollment[]>([]);
  const [learningSummary, setLearningSummary] = useState<
    Record<string, LearningCourseSummary>
  >({});
  const [summaryUnavailable, setSummaryUnavailable] = useState(false);
  const [bookmarks, setBookmarks] = useState<string[]>([]);
  const [pinnedTrackIds, setPinnedTrackIds] = useState<string[]>(() =>
    readPinnedTrackIds(),
  );
  const [error, setError] = useState("");
  const [startupError, setStartupError] = useState("");
  const [startupAttempt, setStartupAttempt] = useState(0);
  const [loading, setLoading] = useState(true);
  const [demoBannerDismissed, setDemoBannerDismissed] = useState(false);
  const [largeText, setLargeText] = useState(() =>
    readBooleanPref(LARGE_TEXT_PREF_KEY),
  );
  const [highContrast, setHighContrast] = useState(() =>
    readBooleanPref(HIGH_CONTRAST_PREF_KEY),
  );
  const [themePreference, setThemePreference] = useState<ThemePreference>(() =>
    readThemePreference(),
  );
  const [systemTheme, setSystemTheme] = useState<ResolvedTheme>(() =>
    getSystemTheme(),
  );
  const effectiveTheme = resolveTheme(themePreference, systemTheme);
  const mainRef = useRef<HTMLElement>(null);
  const quickJumpRef = useRef<HTMLDialogElement>(null);
  const hasMountedRef = useRef(false);
  const prevRouteRef = useRef(route);
  const pinnedTrackIdsRef = useRef<string[]>(pinnedTrackIds);
  pinnedTrackIdsRef.current = pinnedTrackIds;
  const prevUserIdRef = useRef<string | null | undefined>(undefined);
  const validTrackIds = useMemo(() => {
    const tracks = curriculum?.degree_tracks;
    if (!tracks || tracks.length === 0) return null;
    return new Set(tracks.map((track) => track.id));
  }, [curriculum?.degree_tracks]);
  const enrolledCourseIds = useMemo(
    () => enrollments.map((item) => item.course_id),
    [enrollments],
  );
  function updateThemePreference(next: ThemePreference) {
    setThemePreference(next);
    writeThemePreference(next);
    applyThemeMeta(next);
  }
  function toggleColorScheme() {
    updateThemePreference(
      computeComfortToggleTarget(themePreference, systemTheme),
    );
  }
  function toggleLargeText() {
    setLargeText((previous) => {
      const next = !previous;
      writeBooleanPref(LARGE_TEXT_PREF_KEY, next);
      return next;
    });
  }
  function toggleHighContrast() {
    setHighContrast((previous) => {
      const next = !previous;
      writeBooleanPref(HIGH_CONTRAST_PREF_KEY, next);
      return next;
    });
  }
  function handleTogglePinTrack(trackId: string) {
    const next = togglePinnedTrackId(pinnedTrackIdsRef.current, trackId);
    pinnedTrackIdsRef.current = next;
    writePinnedTrackIds(next);
    setPinnedTrackIds(next);
  }
  function handleClearPinnedTracks() {
    pinnedTrackIdsRef.current = [];
    clearPinnedTrackIds();
    setPinnedTrackIds([]);
  }
  useEffect(() => {
    applyThemeMeta(themePreference);
  }, [themePreference]);
  useEffect(() => {
    document.documentElement.classList.toggle("large-text", largeText);
    return () => {
      document.documentElement.classList.remove("large-text");
    };
  }, [largeText]);
  useEffect(
    () =>
      subscribeThemeChanges({
        onPreferenceChange: setThemePreference,
        onSystemThemeChange: setSystemTheme,
      }),
    [],
  );
  useEffect(
    () =>
      subscribePinnedTrackChanges((nextIds) => {
        const filtered = validTrackIds
          ? nextIds.filter((id) => validTrackIds.has(id))
          : nextIds;
        pinnedTrackIdsRef.current = filtered;
        setPinnedTrackIds(filtered);
      }),
    [validTrackIds],
  );
  useEffect(() => {
    if (!validTrackIds) return;
    const pruned = pinnedTrackIds.filter((id) => validTrackIds.has(id));
    if (pruned.length !== pinnedTrackIds.length) {
      pinnedTrackIdsRef.current = pruned;
      writePinnedTrackIds(pruned);
      setPinnedTrackIds(pruned);
    }
  }, [validTrackIds, pinnedTrackIds]);
  useEffect(() => {
    if (!sessionReady) return;
    const nextUserId = session.user?.id ?? null;
    if (
      prevUserIdRef.current !== undefined &&
      prevUserIdRef.current !== null &&
      prevUserIdRef.current !== nextUserId
    ) {
      pinnedTrackIdsRef.current = [];
      clearPinnedTrackIds();
      setPinnedTrackIds([]);
    }
    prevUserIdRef.current = nextUserId;
  }, [sessionReady, session.user?.id]);
  useEffect(() => {
    const update = () => setRoute(currentRoute());
    window.addEventListener("hashchange", update);
    return () => window.removeEventListener("hashchange", update);
  }, []);
  useEffect(() => {
    let active = true;
    setLoading(true);
    setStartupError("");
    Promise.all([api.session(), api.courses(), api.curriculum()])
      .then(([session, courses, curriculum]) => {
        if (active) {
          setSession(session);
          setSessionReady(true);
          setCourses(courses);
          setCurriculum(curriculum);
        }
      })
      .catch((error) => {
        if (active) setStartupError(errorMessage(error));
      })
      .finally(() => {
        if (active) setLoading(false);
      });
    return () => {
      active = false;
    };
  }, [startupAttempt]);
  useEffect(() => {
    let active = true;
    api
      .sources()
      .then((nextSources) => {
        if (active) {
          setSources(nextSources);
        }
      })
      .catch((reason: unknown) => {
        if (!active) return;
        console.warn(
          "Unable to load source registry",
          reason instanceof ApiError
            ? reason.status
            : reason instanceof Error
              ? reason.name
              : "error",
        );
        setSources([]);
      });
    return () => {
      active = false;
    };
  }, [startupAttempt]);
  useEffect(() => {
    setEnrollments([]);
    setBookmarks([]);
    setLearningSummary({});
    setSummaryUnavailable(false);
  }, [session.user?.id]);
  useEffect(() => {
    let active = true;
    if (!session.user) {
      setEnrollments([]);
      setBookmarks([]);
      return;
    }
    Promise.all([api.enrollments(), api.bookmarks()])
      .then(([enrollments, bookmarks]) => {
        if (active) {
          setEnrollments(enrollments);
          setBookmarks(bookmarks);
        }
      })
      .catch((error) => {
        if (active) setError(errorMessage(error));
      });
    return () => {
      active = false;
    };
  }, [session.user?.id, session.user?.is_guest]);
  useEffect(() => {
    if (!hasMountedRef.current) {
      hasMountedRef.current = true;
      prevRouteRef.current = route;
      return;
    }
    const prevRoute = prevRouteRef.current;
    prevRouteRef.current = route;
    const prevQIndex = prevRoute.indexOf("?");
    const prevPathPart =
      prevQIndex === -1 ? prevRoute : prevRoute.slice(0, prevQIndex);
    const prevSegs = prevPathPart.split("/").filter(Boolean);

    const qIndex = route.indexOf("?");
    const pathPart = qIndex === -1 ? route : route.slice(0, qIndex);
    const queryPart = qIndex === -1 ? "" : route.slice(qIndex + 1);
    const segs = pathPart.split("/").filter(Boolean);
    const isSameToolsSection = prevSegs[0] === "tools" && segs[0] === "tools";
    const isSameBenchSection = prevSegs[0] === "bench" && segs[0] === "bench";
    const isSameCourseGradebookAssessment =
      prevSegs[0] === "course" &&
      segs[0] === "course" &&
      prevSegs[1] === segs[1] &&
      prevSegs[2] === "gradebook" &&
      segs[2] === "gradebook" &&
      segs[3] === "assessment" &&
      Boolean(segs[4]);
    if (
      isSameToolsSection ||
      isSameBenchSection ||
      isSameCourseGradebookAssessment
    ) {
      return;
    }
    const isCatalogRoute =
      segs.length === 0 ||
      (segs[0] !== "course" &&
        segs[0] !== "tools" &&
        segs[0] !== "bench" &&
        segs[0] !== "account" &&
        segs[0] !== "notebook" &&
        segs[0] !== "instructor" &&
        segs[0] !== "learning" &&
        segs[0] !== "review");
    const hasTrackParam = Boolean(
      new URLSearchParams(queryPart).get("track")?.trim(),
    );
    if (!(isCatalogRoute && hasTrackParam)) {
      mainRef.current?.focus();
    }
  }, [route]);
  async function enroll(course_id: string) {
    const enrollment = await api.enroll(course_id);
    setEnrollments((previous) => [
      ...previous.filter((item) => item.course_id !== course_id),
      enrollment,
    ]);
  }
  async function upgradeEnrollment(course_id: string) {
    const enrollment = await api.upgradeEnrollment(course_id);
    setEnrollments((previous) => [
      ...previous.filter((item) => item.course_id !== course_id),
      enrollment,
    ]);
  }
  async function bookmark(id: string, saved: boolean) {
    await api.bookmark(id, saved);
    setBookmarks((previous) =>
      saved
        ? [...new Set([...previous, id])]
        : previous.filter((item) => item !== id),
    );
  }
  const qIdx = route.indexOf("?");
  const routePath = qIdx === -1 ? route : route.slice(0, qIdx);
  const routeQuery = qIdx === -1 ? "" : route.slice(qIdx + 1);
  const routeParams = new URLSearchParams(routeQuery);
  const segments = routePath.split("/").filter(Boolean);
  const courseId = segments[0] === "course" ? decode(segments[1]) : undefined;
  const archivedVersion =
    segments[2] === "version" ? decode(segments[3]) : undefined;
  const lessonSegment = archivedVersion ? 4 : 2;
  const lessonId =
    segments[lessonSegment] === "lesson"
      ? decode(segments[lessonSegment + 1])
      : undefined;
  const assessmentId =
    segments[2] === "gradebook" && segments[3] === "assessment"
      ? decode(segments[4])
      : undefined;
  const page = courseId
    ? "course"
    : segments[0] === "tools"
      ? "tools"
      : segments[0] === "bench"
        ? "bench"
        : segments[0] === "account"
          ? "account"
          : segments[0] === "notebook"
            ? "notebook"
            : segments[0] === "instructor"
              ? "instructor"
              : segments[0] === "learning"
                ? "learning"
                : segments[0] === "review"
                  ? "review"
                  : "courses";
  const isLearningPage = page === "learning";
  const hasUser = Boolean(session.user);
  const enrollmentCount = enrollments.length;
  useEffect(() => {
    if (!hasUser || enrollmentCount === 0) {
      setLearningSummary({});
      setSummaryUnavailable(false);
      return;
    }
    if (!isLearningPage) {
      return;
    }
    const controller = new AbortController();
    setSummaryUnavailable(false);
    api
      .learningSummary({ signal: controller.signal })
      .then((response) => {
        if (controller.signal.aborted) return;
        setLearningSummary(
          Object.fromEntries(
            response.courses.map((item) => [item.course_id, item]),
          ),
        );
        setSummaryUnavailable(false);
      })
      .catch((reason: unknown) => {
        if (
          controller.signal.aborted ||
          (reason instanceof Error && reason.name === "AbortError")
        ) {
          return;
        }
        console.warn(
          "Unable to load learning summary",
          reason instanceof ApiError
            ? reason.status
            : reason instanceof Error
              ? reason.name
              : "error",
        );
        setLearningSummary({});
        setSummaryUnavailable(true);
      });
    return () => {
      controller.abort();
    };
  }, [
    hasUser,
    session.user?.id,
    session.user?.is_guest,
    enrollmentCount,
    enrollments,
    isLearningPage,
  ]);
  const rawTrackParam = routeParams.get("track")?.trim() ?? "";
  const initialTrackId =
    (page === "courses" || page === "tools" || page === "bench") &&
    rawTrackParam
      ? rawTrackParam
      : undefined;
  const rawCourseParam = routeParams.get("course")?.trim() ?? "";
  const initialCourseId =
    (page === "tools" || page === "bench") && rawCourseParam
      ? rawCourseParam
      : undefined;
  const routeToolId = page === "tools" ? decode(segments[1]) : undefined;
  const routeProtocolId = page === "bench" ? decode(segments[1]) : undefined;
  const simulatorQuery =
    page === "tools" || page === "bench"
      ? stripFilterQueryParams(routeQuery)
      : "";
  const currentEnrollments = enrollments.filter((enrollment) =>
    courses.some(
      (course) =>
        course.id === enrollment.course_id &&
        course.version === enrollment.content_version,
    ),
  );
  const needsNotebookReview = enrollments.some((enrollment) =>
    courses.some(
      (course) =>
        course.id === enrollment.course_id &&
        course.version !== enrollment.content_version,
    ),
  );
  const routeChunkKey = courseId
    ? `course:${courseId}:${archivedVersion || "current"}`
    : page;
  return (
    <div
      className={`app-shell${largeText ? " large-text" : ""}${highContrast ? " high-contrast" : ""}`}
    >
      <a
        className="skip-link"
        href="#main-content"
        onClick={(event) => {
          event.preventDefault();
          mainRef.current?.focus();
          mainRef.current?.scrollIntoView();
        }}
      >
        Skip to main content
      </a>
      <aside className="sidebar">
        <a className="brand" href="#/courses">
          <span className="brand-mark" aria-hidden="true">
            ✣
          </span>
          <span>
            uniStemCourseSimulators
            <span className="brand-sub">Think · Model · Practice</span>
          </span>
        </a>
        <nav aria-label="Main navigation">
          <a
            href="#/courses"
            aria-current={page === "courses" ? "page" : undefined}
          >
            Course catalog
          </a>
          <a
            href="#/learning"
            aria-current={page === "learning" ? "page" : undefined}
          >
            My learning <span className="nav-count">{enrollments.length}</span>
          </a>
          <a
            href="#/review"
            aria-current={page === "review" ? "page" : undefined}
          >
            Daily review
          </a>
          {session.user ? (
            <a
              href="#/notebook"
              aria-current={page === "notebook" ? "page" : undefined}
            >
              My notes
            </a>
          ) : null}
          {session.can_review ? (
            <a
              href="#/instructor"
              aria-current={page === "instructor" ? "page" : undefined}
            >
              Instructor review
            </a>
          ) : null}
          <a
            href="#/tools"
            aria-current={page === "tools" ? "page" : undefined}
          >
            Study tools
          </a>
          <a
            href="#/bench"
            aria-current={page === "bench" ? "page" : undefined}
          >
            Bench practice
          </a>
          <a
            href="#/account"
            aria-current={page === "account" ? "page" : undefined}
          >
            Account and data
          </a>
        </nav>
        <div className="sidebar-note">
          <strong>Explicit maturity</strong>
          <p>
            Partial content is labeled. uniStemCourseSimulators does not confer
            credit or establish university prerequisite equivalency.
          </p>
        </div>
        <div className="legacy">
          {isStaticDemo ? (
            <>
              <a
                href="https://github.com/dylanstechmann/uniStemCourseSimulators"
                target="_blank"
                rel="noreferrer"
              >
                GitHub repository &amp; local backend{" "}
                <span className="sr-only">(opens in a new tab)</span>
              </a>
              <p>
                Personal hobby &amp; AI-assisted learning project. Run the full
                FastAPI + PostgreSQL stack locally with Docker Compose.
              </p>
            </>
          ) : (
            <>
              <a href="http://localhost:4173/" target="_blank" rel="noreferrer">
                Legacy local study tools{" "}
                <span className="sr-only">(opens in a new tab)</span>
              </a>
              <p>
                Run the preserved local reader separately; browser scores
                unverified.
              </p>
            </>
          )}
        </div>
      </aside>
      <div className="main-shell">
        <header className="topbar">
          <span className="session-status">
            {!sessionReady
              ? startupError
                ? "Session unavailable"
                : "Session loading…"
              : session.user
                ? isStaticDemo
                  ? "Browser demo session"
                  : session.user.is_guest
                    ? "Guest session"
                    : "Account session"
                : isStaticDemo
                  ? "Public demo reader"
                  : "Public reader"}
          </span>
          <div className="topbar-controls">
            <button
              type="button"
              aria-haspopup="dialog"
              onClick={() => openQuickJumpDialog(quickJumpRef.current)}
            >
              Quick jump
              <span className="kbd-hint" aria-hidden="true">
                Ctrl+K
              </span>
            </button>
            <button
              type="button"
              aria-pressed={effectiveTheme === "dark"}
              onClick={toggleColorScheme}
            >
              Dark mode
            </button>
            <button
              type="button"
              aria-pressed={largeText}
              onClick={toggleLargeText}
            >
              Larger text
            </button>
            <button
              type="button"
              aria-pressed={highContrast}
              onClick={toggleHighContrast}
            >
              Higher contrast
            </button>
            <a href="#/account">
              {session.user ? "Manage account" : "Guest / sign in"}
            </a>
          </div>
        </header>
        <main
          id="main-content"
          tabIndex={-1}
          ref={mainRef}
          className="page-content"
        >
          {isStaticDemo && !demoBannerDismissed && (
            <aside
              className="static-demo-banner"
              aria-label="Static demo mode notice"
            >
              <p className="static-demo-banner-text">
                <strong>Static GitHub Pages Demo</strong> — Personal hobby &amp;
                AI-assisted learning project. Progress, notes, flashcards, and
                formative checks are saved locally in your browser; the full
                FastAPI + PostgreSQL backend is available locally.
              </p>
              <button
                type="button"
                className="static-demo-banner-dismiss"
                onClick={() => setDemoBannerDismissed(true)}
              >
                Dismiss
              </button>
            </aside>
          )}
          {error && (
            <p className="error" role="alert">
              {error}
            </p>
          )}
          {loading ? (
            <>
              <h1>uniStemCourseSimulators</h1>
              <p role="status">Loading the learning platform…</p>
            </>
          ) : startupError ? (
            <>
              <h1>Unable to load the learning platform</h1>
              <p className="error" role="alert">
                {startupError}
              </p>
              <p>Check your connection, then try again.</p>
              <button
                className="primary"
                onClick={() => setStartupAttempt((attempt) => attempt + 1)}
              >
                Try again
              </button>
            </>
          ) : page === "account" ? (
            <ChunkErrorBoundary
              key={routeChunkKey}
              label="account settings"
              headingLevel={1}
            >
              <Suspense fallback={<p role="status">Loading account…</p>}>
                <AccountPanel
                  session={session}
                  onSession={setSession}
                  themePreference={themePreference}
                  systemTheme={systemTheme}
                  onThemeChange={updateThemePreference}
                  onClearPinnedTracks={handleClearPinnedTracks}
                />
              </Suspense>
            </ChunkErrorBoundary>
          ) : page === "review" ? (
            <ChunkErrorBoundary
              key={routeChunkKey}
              label="daily review"
              headingLevel={1}
            >
              <Suspense fallback={<p role="status">Loading daily review…</p>}>
                <DailyReviewHub
                  hasSession={sessionReady && !!session.user}
                  courses={courses}
                  enrollments={enrollments}
                  curriculum={curriculum}
                  needsVersionReview={needsNotebookReview}
                />
              </Suspense>
            </ChunkErrorBoundary>
          ) : page === "instructor" ? (
            <ChunkErrorBoundary
              key={routeChunkKey}
              label="instructor review"
              headingLevel={1}
            >
              <Suspense fallback={<p role="status">Loading view…</p>}>
                <InstructorReview />
              </Suspense>
            </ChunkErrorBoundary>
          ) : page === "tools" ? (
            <ChunkErrorBoundary
              key={routeChunkKey}
              label="study tools"
              headingLevel={1}
            >
              <Suspense fallback={<p role="status">Loading study tools…</p>}>
                <StudyTools
                  toolId={routeToolId}
                  initialQuery={simulatorQuery}
                  courses={courses}
                  degreeTracks={curriculum?.degree_tracks ?? []}
                  initialTrackId={initialTrackId}
                  courseFilter={initialCourseId}
                />
              </Suspense>
            </ChunkErrorBoundary>
          ) : page === "bench" ? (
            <ChunkErrorBoundary
              key={routeChunkKey}
              label="bench practice"
              headingLevel={1}
            >
              <Suspense fallback={<p role="status">Loading bench practice…</p>}>
                <BenchPractice
                  protocolId={routeProtocolId}
                  initialQuery={simulatorQuery}
                  courses={courses}
                  degreeTracks={curriculum?.degree_tracks ?? []}
                  initialTrackId={initialTrackId}
                  courseFilter={initialCourseId}
                />
              </Suspense>
            </ChunkErrorBoundary>
          ) : page === "notebook" ? (
            <ChunkErrorBoundary
              key={routeChunkKey}
              label="my notes"
              headingLevel={1}
            >
              <Suspense fallback={<p role="status">Loading notes…</p>}>
                <NotebookView
                  hasSession={sessionReady && !!session.user}
                  courses={courses.filter((course) =>
                    currentEnrollments.some(
                      (enrollment) => enrollment.course_id === course.id,
                    ),
                  )}
                  needsVersionReview={needsNotebookReview}
                />
              </Suspense>
            </ChunkErrorBoundary>
          ) : courseId ? (
            <ChunkErrorBoundary
              key={routeChunkKey}
              label="course workspace"
              headingLevel={1}
            >
              <Suspense fallback={<p role="status">Loading course…</p>}>
                <CourseWorkspace
                  id={courseId}
                  archivedVersion={archivedVersion}
                  lessonId={lessonId}
                  assessmentId={assessmentId}
                  showGradebook={segments[2] === "gradebook"}
                  showReview={segments[2] === "review"}
                  showCases={segments[lessonSegment] === "cases"}
                  catalog={courses}
                  curriculum={curriculum}
                  enrolledCourseIds={enrolledCourseIds}
                  enrollmentVersion={
                    enrollments.find((item) => item.course_id === courseId)
                      ?.content_version
                  }
                  enrolled={enrollments.some(
                    (item) => item.course_id === courseId,
                  )}
                  hasSession={sessionReady && !!session.user}
                  bookmarked={bookmarks.includes(courseId)}
                  sources={sources}
                  onEnroll={() => enroll(courseId)}
                  onUpgrade={() => upgradeEnrollment(courseId)}
                  onBookmark={(saved) => bookmark(courseId, saved)}
                />
              </Suspense>
            </ChunkErrorBoundary>
          ) : page === "learning" ? (
            <ChunkErrorBoundary
              key={routeChunkKey}
              label="my learning"
              headingLevel={1}
            >
              <Suspense fallback={<p role="status">Loading learning view…</p>}>
                <MyLearningView
                  courses={courses}
                  enrollments={enrollments}
                  learningSummary={learningSummary}
                  summaryUnavailable={summaryUnavailable}
                  bookmarks={bookmarks}
                  hasSession={sessionReady && !!session.user}
                  needsVersionReview={needsNotebookReview}
                  curriculum={curriculum}
                  pinnedTrackIds={pinnedTrackIds}
                  onTogglePinTrack={handleTogglePinTrack}
                />
              </Suspense>
            </ChunkErrorBoundary>
          ) : (
            <CourseCatalog
              courses={courses}
              enrollments={enrollments}
              bookmarks={bookmarks}
              hasSession={sessionReady && !!session.user}
              curriculum={curriculum}
              sources={sources}
              initialTrackId={initialTrackId}
              pinnedTrackIds={pinnedTrackIds}
              onTogglePinTrack={handleTogglePinTrack}
            />
          )}
        </main>
        <footer>
          Open-source learning tools · No accreditation or transferable credit ·
          Course depth and review status are reported explicitly.
        </footer>
      </div>
      <QuickJumpDialog
        courses={courses}
        degreeTracks={curriculum?.degree_tracks ?? []}
        dialogRef={quickJumpRef}
      />
    </div>
  );
}
