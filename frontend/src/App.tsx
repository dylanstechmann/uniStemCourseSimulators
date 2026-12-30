import {
  Suspense,
  useCallback,
  useEffect,
  useMemo,
  useRef,
  useState,
} from "react";
import { api, ApiError, errorMessage, isAbortError } from "./api";
import { benchCatalog } from "./benchCatalog";
import { stripFilterQueryParams } from "./filterQuery";
import { retryableLazy } from "./retryableLazy";
import { studyToolCatalog } from "./studyToolCatalog";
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
  const [learnerErrorCount, setLearnerErrorCount] = useState(0);
  const [retryingLearnerData, setRetryingLearnerData] = useState(false);
  const [startupError, setStartupError] = useState("");
  const [startupAttempt, setStartupAttempt] = useState(0);
  const [loading, setLoading] = useState(true);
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
  const learnerAbortRef = useRef<AbortController | null>(null);
  const learnerRetryButtonRef = useRef<HTMLButtonElement>(null);
  const retryingLearnerDataRef = useRef(false);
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
    const controller = new AbortController();
    setLoading(true);
    setStartupError("");
    Promise.all([
      api.session({ signal: controller.signal }),
      api.courses({ signal: controller.signal }),
      api.curriculum({ signal: controller.signal }),
    ])
      .then(([session, courses, curriculum]) => {
        if (!controller.signal.aborted) {
          setSession(session);
          setSessionReady(true);
          setCourses(courses);
          setCurriculum(curriculum);
        }
      })
      .catch((error) => {
        if (!controller.signal.aborted && !isAbortError(error)) {
          setStartupError(errorMessage(error));
        }
      })
      .finally(() => {
        if (!controller.signal.aborted) setLoading(false);
      });
    return () => {
      controller.abort();
    };
  }, [startupAttempt]);
  useEffect(() => {
    const controller = new AbortController();
    api
      .sources({ signal: controller.signal })
      .then((nextSources) => {
        if (!controller.signal.aborted) {
          setSources(nextSources);
        }
      })
      .catch((reason: unknown) => {
        if (controller.signal.aborted || isAbortError(reason)) return;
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
      controller.abort();
    };
  }, [startupAttempt]);
  const hasUser = Boolean(session.user);
  const loadLearnerData = useCallback(async (isRetry = false) => {
    learnerAbortRef.current?.abort();
    const controller = new AbortController();
    learnerAbortRef.current = controller;
    if (isRetry) {
      retryingLearnerDataRef.current = true;
      setRetryingLearnerData(true);
    } else {
      retryingLearnerDataRef.current = false;
      setRetryingLearnerData(false);
      setError("");
    }
    try {
      const [nextEnrollments, nextBookmarks] = await Promise.all([
        api.enrollments({ signal: controller.signal }),
        api.bookmarks({ signal: controller.signal }),
      ]);
      if (controller.signal.aborted) return;
      const active = document.activeElement;
      const shouldRestoreFocus =
        isRetry &&
        (!active ||
          active === document.body ||
          active === learnerRetryButtonRef.current);
      setEnrollments(nextEnrollments);
      setBookmarks(nextBookmarks);
      setError("");
      if (shouldRestoreFocus) {
        const heading = mainRef.current?.querySelector<HTMLElement>("h1");
        if (heading) {
          if (!heading.hasAttribute("tabindex")) {
            heading.setAttribute("tabindex", "-1");
          }
          heading.focus();
        } else {
          mainRef.current?.focus();
        }
      }
    } catch (reason: unknown) {
      if (controller.signal.aborted || isAbortError(reason)) return;
      setError(errorMessage(reason));
      setLearnerErrorCount((count) => count + 1);
    } finally {
      if (learnerAbortRef.current === controller) {
        learnerAbortRef.current = null;
        retryingLearnerDataRef.current = false;
        setRetryingLearnerData(false);
      }
    }
  }, []);
  useEffect(() => {
    setEnrollments([]);
    setBookmarks([]);
    setLearningSummary({});
    setSummaryUnavailable(false);
  }, [session.user?.id]);
  useEffect(() => {
    if (!hasUser) {
      learnerAbortRef.current?.abort();
      learnerAbortRef.current = null;
      retryingLearnerDataRef.current = false;
      setRetryingLearnerData(false);
      setEnrollments([]);
      setBookmarks([]);
      setError("");
      return;
    }
    void loadLearnerData(false);
    return () => {
      learnerAbortRef.current?.abort();
      learnerAbortRef.current = null;
      retryingLearnerDataRef.current = false;
      setRetryingLearnerData(false);
    };
  }, [hasUser, session.user?.id, session.user?.is_guest, loadLearnerData]);
  function retryLearnerData() {
    if (!hasUser || retryingLearnerDataRef.current) return;
    void loadLearnerData(true);
  }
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
        if (controller.signal.aborted || isAbortError(reason)) {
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
  const showCourseGradebook = page === "course" && segments[2] === "gradebook";
  const showCourseReview = page === "course" && segments[2] === "review";
  const showCourseCases =
    page === "course" && segments[lessonSegment] === "cases";
  useEffect(() => {
    const appName = "uniStemCourseSimulators";
    if (startupError) {
      document.title = `Unable to load · ${appName}`;
      return;
    }
    if (page === "course" && courseId) {
      const courseTitle =
        courses.find((item) => item.id === courseId)?.title ?? courseId;
      if (showCourseGradebook) {
        document.title = `Practice gradebook · ${courseTitle} · ${appName}`;
      } else if (showCourseReview) {
        document.title = `Review queue · ${courseTitle} · ${appName}`;
      } else if (showCourseCases) {
        document.title = `Case studio · ${courseTitle} · ${appName}`;
      } else if (lessonId) {
        document.title = `Lesson · ${courseTitle} · ${appName}`;
      } else {
        document.title = `${courseTitle} · ${appName}`;
      }
      return;
    }
    if (page === "tools") {
      const toolTitle = routeToolId
        ? studyToolCatalog.find((item) => item.id === routeToolId)?.title
        : undefined;
      document.title = toolTitle
        ? `${toolTitle} · Study tools · ${appName}`
        : `Study tools · ${appName}`;
      return;
    }
    if (page === "bench") {
      const protocolTitle = routeProtocolId
        ? benchCatalog.find((item) => item.id === routeProtocolId)?.title
        : undefined;
      document.title = protocolTitle
        ? `${protocolTitle} · Bench practice · ${appName}`
        : `Bench practice · ${appName}`;
      return;
    }
    const pageTitles: Record<string, string> = {
      account: "Account and data",
      learning: "My learning",
      review: "Daily review",
      notebook: "My notes",
      instructor: "Instructor review",
      courses: "Course catalog",
    };
    document.title = `${pageTitles[page] ?? "Course catalog"} · ${appName}`;
  }, [
    startupError,
    page,
    courseId,
    courses,
    showCourseGradebook,
    showCourseReview,
    showCourseCases,
    lessonId,
    routeToolId,
    routeProtocolId,
  ]);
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
          <a href="http://localhost:4173/" target="_blank" rel="noreferrer">
            Legacy local study tools{" "}
            <span className="sr-only">(opens in a new tab)</span>
          </a>
          <p>
            Run the preserved local reader separately; browser scores
            unverified.
          </p>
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
                ? session.user.is_guest
                  ? "Guest session"
                  : "Account session"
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
          {error && (
            <div className="error">
              <p key={learnerErrorCount} role="alert">
                {error}
              </p>
              {hasUser && (
                <button
                  ref={learnerRetryButtonRef}
                  type="button"
                  aria-disabled={retryingLearnerData}
                  onClick={retryLearnerData}
                >
                  {retryingLearnerData ? "Retrying…" : "Retry"}
                </button>
              )}
            </div>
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
