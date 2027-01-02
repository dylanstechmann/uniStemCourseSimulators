/**
 * Zero-backend GitHub Pages static demo API adapter.
 *
 * Loads compact catalog metadata upfront from `${BASE_URL}demo-data/catalog.json`
 * and lazily fetches per-course chunks (`courses/<slug>.json`) and bench protocol
 * bundles (`bench/protocols/<id>.json`) on demand, persisting all learner state
 * (enrollments, reading progress, practice attempts, notes, bookmarks, flashcards,
 * and case drafts) in browser localStorage.
 */

import type {
  Appeal,
  AssessmentAnswer,
  AssessmentPlan,
  Attempt,
  BenchAction,
  BenchProtocol,
  BenchProtocolSummary,
  BenchRun,
  CardRating,
  CardReviewResult,
  CardSchedule,
  CaseDraft,
  Course,
  CourseSummary,
  CurriculumMap,
  DailyReviewCard,
  DailyReviewQueue,
  Enrollment,
  Gradebook,
  GradedAssessment,
  GradedSubmission,
  GradedSubmissionAppeal,
  InstructorAppeal,
  InstructorGradedSubmissionAppeal,
  LearningCourseSummary,
  LearningSummaryResponse,
  Lesson,
  Note,
  NotebookNote,
  NotebookPage,
  PracticeAssessment,
  Progress,
  Question,
  ReviewQueue,
  ReviewQueueCard,
  Session,
  Source,
} from "../types";
import {
  BenchActionRejectedError,
  replayStaticBench,
  type StaticBenchProtocolBundle,
} from "./benchEngine";
import { gradeStaticAttempt, type StaticGradingKey } from "./grader";

export const STATIC_DEMO_STORAGE_KEY = "unistem:static-demo:v1";
const DEMO_RESOURCE_PREFIX = "__DEMO_RESOURCE__/";

const RETRIEVAL_POLICY_VERSION = "retrieval-schedule-v1";
const RETRIEVAL_POLICY_SUMMARY =
  "Self-rated retrieval schedule (retrieval-schedule-v1). 'Again' returns a card in 10 minutes and restarts its sequence; 'hard' grows the previous interval by 1.2x; 'good' uses 1 day, then 6 days, then the previous interval times the card's ease; 'easy' adds 30% to the good interval and raises ease. Intervals are capped at 365 days. Ratings are self-assessments: they schedule study and are not practice scores or mastery evidence.";

interface CourseMeta {
  version: string;
  title: string;
  lesson_count: number;
  question_count: number;
  card_count: number;
  objective_count: number;
  first_lesson_id: string | null;
  first_lesson_title: string | null;
  lesson_ids: string[];
}

interface CatalogBundle {
  schema_version: string;
  counts: Record<string, number>;
  courses: CourseSummary[];
  curriculum: CurriculumMap;
  course_meta: Record<string, CourseMeta>;
}

interface StoredLessonChunk {
  id: string;
  title: string;
  markdown: string;
  learning_objective_ids: string[];
  source_ids: string[];
  worked_example: string;
  question_ids: string[];
  retrieval_cards: {
    id: string;
    front: string;
    back: string;
    learning_objective_ids: string[];
  }[];
}

interface StoredPracticeAssessmentChunk {
  course_id: string;
  assessment_id: string;
  title: string;
  content_version: string;
  points: number;
  question_ids: string[];
}

interface CourseChunk {
  schema_version: string;
  course: Course;
  lessons: Record<string, StoredLessonChunk>;
  questions: Record<string, Question>;
  grading_keys: Record<string, StaticGradingKey>;
  card_digests: Record<string, string>;
  assessment_plan: AssessmentPlan;
  practice_assessments: Record<string, StoredPracticeAssessmentChunk>;
}

interface StoredCardState {
  card_sha256: string;
  last_rating: CardRating;
  review_count: number;
  repetitions: number;
  ease: number;
  interval_days: number;
  due_at: string;
  reviewed_at: string;
}

interface StaticDemoState {
  version: 1;
  activeSession: boolean;
  enrollments: Enrollment[];
  bookmarks: string[];
  progress: Record<string, Record<string, Progress>>;
  notes: Record<string, Record<string, Note>>;
  caseDrafts: Record<string, Record<string, CaseDraft>>;
  attempts: Record<string, Attempt[]>;
  cardSchedules: Record<string, Record<string, StoredCardState>>;
}

function defaultState(): StaticDemoState {
  return {
    version: 1,
    activeSession: true,
    enrollments: [],
    bookmarks: [],
    progress: {},
    notes: {},
    caseDrafts: {},
    attempts: {},
    cardSchedules: {},
  };
}

function normalizeDemoBaseUrl(): string {
  const base = import.meta.env.BASE_URL || "/";
  const withTrailing = base.endsWith("/") ? base : `${base}/`;
  return `${withTrailing}demo-data/`;
}

export function createStaticDemoApi(
  ApiErrorCtor: new (message: string, status: number) => Error,
) {
  let memoryFallbackState: StaticDemoState | null = null;
  let catalogPromise: Promise<CatalogBundle> | null = null;
  let sourcesPromise: Promise<Source[]> | null = null;
  let benchIndexPromise: Promise<BenchProtocolSummary[]> | null = null;
  const courseCache = new Map<string, Promise<CourseChunk>>();
  const benchProtocolCache = new Map<
    string,
    Promise<StaticBenchProtocolBundle>
  >();

  function readState(): StaticDemoState {
    try {
      const raw = window.localStorage.getItem(STATIC_DEMO_STORAGE_KEY);
      if (!raw) {
        const fresh = defaultState();
        writeState(fresh);
        return fresh;
      }
      const parsed = JSON.parse(raw) as Partial<StaticDemoState>;
      return {
        ...defaultState(),
        ...parsed,
        version: 1,
        activeSession: parsed.activeSession !== false,
        enrollments: Array.isArray(parsed.enrollments)
          ? parsed.enrollments
          : [],
        bookmarks: Array.isArray(parsed.bookmarks) ? parsed.bookmarks : [],
        progress: parsed.progress ?? {},
        notes: parsed.notes ?? {},
        caseDrafts: parsed.caseDrafts ?? {},
        attempts: parsed.attempts ?? {},
        cardSchedules: parsed.cardSchedules ?? {},
      };
    } catch {
      if (!memoryFallbackState) {
        memoryFallbackState = defaultState();
      }
      return memoryFallbackState;
    }
  }

  function writeState(state: StaticDemoState): void {
    memoryFallbackState = state;
    try {
      window.localStorage.setItem(
        STATIC_DEMO_STORAGE_KEY,
        JSON.stringify(state),
      );
    } catch {
      // Storage blocked or quota exceeded; retain in-memory state.
    }
  }

  function requireSession(state: StaticDemoState): void {
    if (!state.activeSession) {
      throw new ApiErrorCtor(
        "Start a local demo session in Account and data to save progress.",
        401,
      );
    }
  }

  async function fetchJson<T>(
    relPath: string,
    signal?: AbortSignal,
  ): Promise<T> {
    const url = `${normalizeDemoBaseUrl()}${relPath}`;
    const response = await fetch(url, {
      headers: { Accept: "application/json" },
      ...(signal ? { signal } : {}),
    });
    if (!response.ok) {
      throw new ApiErrorCtor(
        `Static demo data unavailable (${response.status}) for ${relPath}.`,
        response.status,
      );
    }
    return (await response.json()) as T;
  }

  function loadCatalog(): Promise<CatalogBundle> {
    if (!catalogPromise) {
      catalogPromise = fetchJson<CatalogBundle>("catalog.json").catch((err) => {
        catalogPromise = null;
        throw err;
      });
    }
    return catalogPromise;
  }

  function loadSources(): Promise<Source[]> {
    if (!sourcesPromise) {
      sourcesPromise = fetchJson<Source[]>("sources.json").catch((err) => {
        sourcesPromise = null;
        throw err;
      });
    }
    return sourcesPromise;
  }

  function loadBenchIndex(): Promise<BenchProtocolSummary[]> {
    if (!benchIndexPromise) {
      benchIndexPromise = fetchJson<BenchProtocolSummary[]>(
        "bench/protocols.json",
      ).catch((err) => {
        benchIndexPromise = null;
        throw err;
      });
    }
    return benchIndexPromise;
  }

  function loadCourseChunk(courseId: string): Promise<CourseChunk> {
    const existing = courseCache.get(courseId);
    if (existing) return existing;
    const promise = fetchJson<CourseChunk>(
      `courses/${encodeURIComponent(courseId)}.json`,
    ).catch((err) => {
      courseCache.delete(courseId);
      throw err;
    });
    courseCache.set(courseId, promise);
    return promise;
  }

  function loadBenchBundle(
    protocolId: string,
  ): Promise<StaticBenchProtocolBundle> {
    const existing = benchProtocolCache.get(protocolId);
    if (existing) return existing;
    const promise = fetchJson<StaticBenchProtocolBundle>(
      `bench/protocols/${encodeURIComponent(protocolId)}.json`,
    ).catch((err) => {
      benchProtocolCache.delete(protocolId);
      throw err;
    });
    benchProtocolCache.set(protocolId, promise);
    return promise;
  }

  function resolveResourceLinks(markdown: string): string {
    if (!markdown.includes(DEMO_RESOURCE_PREFIX)) return markdown;
    const resourceBase = `${normalizeDemoBaseUrl()}resources/`;
    return markdown.split(DEMO_RESOURCE_PREFIX).join(resourceBase);
  }

  function buildSession(state: StaticDemoState): Session {
    if (!state.activeSession) {
      return { user: null, csrf_token: null, can_review: false };
    }
    return {
      user: { id: "static-demo-learner", email: null, is_guest: true },
      csrf_token: "static-demo",
      can_review: false,
    };
  }

  function toCardSchedule(
    stored: StoredCardState | undefined,
    currentDigest: string | undefined,
    nowMs: number,
  ): { schedule: CardSchedule | null; changed: boolean } {
    if (!stored) return { schedule: null, changed: false };
    if (currentDigest && stored.card_sha256 !== currentDigest) {
      return { schedule: null, changed: true };
    }
    return {
      schedule: {
        policy_version: RETRIEVAL_POLICY_VERSION,
        last_rating: stored.last_rating,
        review_count: stored.review_count,
        repetitions: stored.repetitions,
        ease: stored.ease,
        interval_days: stored.interval_days,
        due_at: stored.due_at,
        reviewed_at: stored.reviewed_at,
        due: Date.parse(stored.due_at) <= nowMs,
      },
      changed: false,
    };
  }

  function nextCardSchedule(
    previous: StoredCardState | undefined,
    rating: CardRating,
    cardDigest: string,
    nowDate: Date,
  ): StoredCardState {
    const prevReps = previous ? previous.repetitions : 0;
    const prevEase = previous ? previous.ease : 2.5;
    const prevInterval = previous ? previous.interval_days : 0;
    const reviewedAt = nowDate.toISOString();
    const reviewCount = (previous?.review_count ?? 0) + 1;

    if (rating === "again") {
      const ease = Math.round(Math.max(1.3, prevEase - 0.2) * 100) / 100;
      const dueAt = new Date(nowDate.getTime() + 10 * 60 * 1000).toISOString();
      return {
        card_sha256: cardDigest,
        last_rating: rating,
        review_count: reviewCount,
        repetitions: 0,
        ease,
        interval_days: 0,
        due_at: dueAt,
        reviewed_at: reviewedAt,
      };
    }

    const goodInterval =
      prevReps === 0
        ? 1
        : prevReps === 1
          ? 6
          : Math.max(prevInterval + 1, prevInterval * prevEase);

    let ease = prevEase;
    let newInterval = goodInterval;
    if (rating === "hard") {
      ease = Math.max(1.3, prevEase - 0.15);
      newInterval = prevReps === 0 ? 1 : Math.max(1, prevInterval * 1.2);
    } else if (rating === "easy") {
      ease = Math.min(3.0, prevEase + 0.15);
      newInterval = prevReps === 0 ? 4 : goodInterval * 1.3;
    }

    ease = Math.round(ease * 100) / 100;
    newInterval = Math.round(Math.min(365, newInterval) * 100) / 100;
    const dueAt = new Date(
      nowDate.getTime() + newInterval * 24 * 60 * 60 * 1000,
    ).toISOString();

    return {
      card_sha256: cardDigest,
      last_rating: rating,
      review_count: reviewCount,
      repetitions: prevReps + 1,
      ease,
      interval_days: newInterval,
      due_at: dueAt,
      reviewed_at: reviewedAt,
    };
  }

  function buildCourseReviewQueue(
    chunk: CourseChunk,
    state: StaticDemoState,
  ): ReviewQueue {
    const now = new Date();
    const nowMs = now.getTime();
    const courseCards = state.cardSchedules[chunk.course.id] ?? {};
    const due: ReviewQueueCard[] = [];
    const fresh: ReviewQueueCard[] = [];
    const upcoming: ReviewQueueCard[] = [];

    for (const module of chunk.course.modules) {
      for (const lessonSummary of module.lessons) {
        const lesson = chunk.lessons[lessonSummary.id];
        if (!lesson) continue;
        for (const card of lesson.retrieval_cards) {
          const digest = chunk.card_digests[card.id];
          const { schedule, changed } = toCardSchedule(
            courseCards[card.id],
            digest,
            nowMs,
          );
          const item: ReviewQueueCard = {
            card_id: card.id,
            lesson_id: lesson.id,
            lesson_title: lesson.title,
            front: card.front,
            back: card.back,
            learning_objective_ids: card.learning_objective_ids,
            schedule,
            content_changed_since_last_review: changed,
          };
          if (!schedule) {
            fresh.push(item);
          } else if (schedule.due) {
            due.push(item);
          } else {
            upcoming.push(item);
          }
        }
      }
    }

    due.sort((a, b) =>
      (a.schedule?.due_at ?? "").localeCompare(b.schedule?.due_at ?? ""),
    );
    upcoming.sort((a, b) =>
      (a.schedule?.due_at ?? "").localeCompare(b.schedule?.due_at ?? ""),
    );

    return {
      course_id: chunk.course.id,
      content_version: chunk.course.version,
      policy_version: RETRIEVAL_POLICY_VERSION,
      policy: RETRIEVAL_POLICY_SUMMARY,
      generated_at: now.toISOString(),
      counts: {
        due: due.length,
        new: fresh.length,
        upcoming: upcoming.length,
      },
      due,
      new: fresh,
      upcoming,
      limitations:
        "Ratings schedule study timing in this browser and are not practice scores or mastery evidence.",
    };
  }

  function buildCourseGradebook(
    chunk: CourseChunk,
    state: StaticDemoState,
  ): Gradebook {
    const courseId = chunk.course.id;
    const allAttempts = (state.attempts[courseId] ?? []).filter(
      (a) => a.content_version === chunk.course.version,
    );
    const questions = Object.values(chunk.questions);
    const bestByQuestion = new Map<string, number>();
    for (const attempt of allAttempts) {
      const prev = bestByQuestion.get(attempt.question_id) ?? 0;
      if (attempt.effective_score > prev) {
        bestByQuestion.set(attempt.question_id, attempt.effective_score);
      }
    }
    const totalScore = Array.from(bestByQuestion.values()).reduce(
      (a, b) => a + b,
      0,
    );
    const maxScore = questions.reduce((a, q) => a + Number(q.points || 1), 0);

    const itemsByObj = new Map<string, Set<string>>();
    for (const q of questions) {
      for (const oid of q.learning_objective_ids) {
        if (!itemsByObj.has(oid)) itemsByObj.set(oid, new Set());
        itemsByObj.get(oid)!.add(q.id);
      }
    }

    const objectiveEvidence: Gradebook["objective_evidence"] = {};
    const allObjIds = new Set<string>([
      ...itemsByObj.keys(),
      ...chunk.course.lesson_objectives.map((o) => o.id),
    ]);

    for (const oid of allObjIds) {
      const authored = itemsByObj.get(oid) ?? new Set<string>();
      if (authored.size === 0) {
        objectiveEvidence[oid] = {
          attempts: 0,
          correct_results: 0,
          attempted_items: 0,
          item_count: 0,
          best_score: 0,
          best_possible_score: 0,
          performance: null,
          status: "no_items",
        };
        continue;
      }
      const relevant = allAttempts.filter(
        (a) => a.objective_ids.includes(oid) && authored.has(a.question_id),
      );
      const bestPerQ = new Map<string, { score: number; max: number }>();
      let correctResults = 0;
      for (const a of relevant) {
        if (a.result.correct) correctResults += 1;
        const cur = bestPerQ.get(a.question_id);
        if (!cur || a.effective_score > cur.score) {
          bestPerQ.set(a.question_id, {
            score: a.effective_score,
            max: a.max_score,
          });
        }
      }
      const attemptedItems = bestPerQ.size;
      const bestScore = Array.from(bestPerQ.values()).reduce(
        (acc, x) => acc + x.score,
        0,
      );
      const bestPossible = Array.from(bestPerQ.values()).reduce(
        (acc, x) => acc + x.max,
        0,
      );
      const performance = bestPossible > 0 ? bestScore / bestPossible : null;
      const coverage = attemptedItems / authored.size;
      const status =
        attemptedItems === 0
          ? "no_evidence"
          : attemptedItems < 3 || coverage < 0.8
            ? "insufficient_evidence"
            : performance !== null && performance >= 0.8
              ? "provisional_practice_mastery"
              : "needs_practice";

      objectiveEvidence[oid] = {
        attempts: relevant.length,
        correct_results: correctResults,
        attempted_items: attemptedItems,
        item_count: authored.size,
        best_score: Math.round(bestScore * 10000) / 10000,
        best_possible_score: Math.round(bestPossible * 10000) / 10000,
        performance:
          performance !== null ? Math.round(performance * 10000) / 10000 : null,
        status,
      };
    }

    return {
      course_id: courseId,
      assessment_role: "formative",
      aggregation: "best reviewed practice result per question",
      score: Math.round(totalScore * 10000) / 10000,
      max_score: Math.round(maxScore * 10000) / 10000,
      attempt_count: allAttempts.length,
      manual_override_count: 0,
      objective_evidence_policy: {
        version: "practice-evidence-v1",
        minimum_distinct_items: 3,
        minimum_item_coverage: 0.8,
        minimum_performance: 0.8,
      },
      objective_evidence: objectiveEvidence,
      limitations:
        "Browser-local formative study indicator in Static GitHub Pages Demo mode. Requires at least 3 distinct tagged items, 80% coverage, and 80% best points. Does not establish reasoning, transfer, course mastery, or credit.",
      course_grade: null,
    };
  }

  return {
    async session(): Promise<Session> {
      return buildSession(readState());
    },

    async guest(): Promise<Session> {
      const state = readState();
      state.activeSession = true;
      writeState(state);
      return buildSession(state);
    },

    async register(_email: string, _password: string): Promise<Session> {
      void _email;
      void _password;
      throw new ApiErrorCtor(
        "Server accounts are unavailable in Static GitHub Pages Demo mode. Use the browser-local demo session here, or run the FastAPI backend locally (`docker compose up`).",
        501,
      );
    },

    async login(_email: string, _password: string): Promise<Session> {
      void _email;
      void _password;
      throw new ApiErrorCtor(
        "Server sign-in is unavailable in Static GitHub Pages Demo mode. Use the browser-local demo session here, or run the FastAPI backend locally (`docker compose up`).",
        501,
      );
    },

    async logout(): Promise<void> {
      const state = readState();
      state.activeSession = false;
      writeState(state);
    },

    async courses(): Promise<CourseSummary[]> {
      const catalog = await loadCatalog();
      return catalog.courses;
    },

    async benchProtocols(): Promise<BenchProtocolSummary[]> {
      return loadBenchIndex();
    },

    async benchProtocol(id: string): Promise<BenchProtocol> {
      const bundle = await loadBenchBundle(id);
      return bundle.protocol;
    },

    async benchReplay(
      id: string,
      seed: number,
      mode: "guided" | "practice",
      actions: BenchAction[],
    ): Promise<BenchRun> {
      const bundle = await loadBenchBundle(id);
      try {
        return replayStaticBench(bundle, seed, mode, actions);
      } catch (err) {
        if (err instanceof BenchActionRejectedError) {
          throw new ApiErrorCtor(err.message, 422);
        }
        throw err;
      }
    },

    async curriculum(): Promise<CurriculumMap> {
      const catalog = await loadCatalog();
      return catalog.curriculum;
    },

    async course(id: string): Promise<Course> {
      const chunk = await loadCourseChunk(id);
      return {
        ...chunk.course,
        syllabus_markdown: resolveResourceLinks(chunk.course.syllabus_markdown),
      };
    },

    async archivedCourseVersions(_id: string): Promise<string[]> {
      void _id;
      return [];
    },

    async archivedCourse(_id: string, _version: string): Promise<Course> {
      void _id;
      void _version;
      throw new ApiErrorCtor(
        "Archived course package snapshots require the local FastAPI backend.",
        404,
      );
    },

    async lesson(id: string, lessonId: string): Promise<Lesson> {
      const chunk = await loadCourseChunk(id);
      const stored = chunk.lessons[lessonId];
      if (!stored) {
        throw new ApiErrorCtor("Lesson not found", 404);
      }
      return {
        id: stored.id,
        title: stored.title,
        markdown: resolveResourceLinks(stored.markdown),
        learning_objective_ids: stored.learning_objective_ids,
        source_ids: stored.source_ids,
        worked_example: stored.worked_example,
        retrieval_cards: stored.retrieval_cards,
        questions: stored.question_ids
          .map((qid) => chunk.questions[qid])
          .filter((q): q is Question => Boolean(q)),
      };
    },

    async archivedLesson(
      _id: string,
      _version: string,
      _lesson: string,
    ): Promise<Lesson> {
      void _id;
      void _version;
      void _lesson;
      throw new ApiErrorCtor(
        "Archived lesson snapshots require the local FastAPI backend.",
        404,
      );
    },

    async sources(): Promise<Source[]> {
      return loadSources();
    },

    async enrollments(): Promise<Enrollment[]> {
      const state = readState();
      if (!state.activeSession) return [];
      return [...state.enrollments];
    },

    async learningSummary(options?: {
      signal?: AbortSignal;
    }): Promise<LearningSummaryResponse> {
      const state = readState();
      if (!state.activeSession || state.enrollments.length === 0) {
        return { courses: [] };
      }
      const catalog = await loadCatalog();
      if (options?.signal?.aborted) {
        throw new DOMException("Aborted", "AbortError");
      }
      const summaries: LearningCourseSummary[] = [];
      for (const enrollment of state.enrollments) {
        const meta = catalog.course_meta[enrollment.course_id];
        if (!meta) continue;
        const chunk = await loadCourseChunk(enrollment.course_id);
        if (options?.signal?.aborted) {
          throw new DOMException("Aborted", "AbortError");
        }
        const progressMap = state.progress[enrollment.course_id] ?? {};
        const completedSet = new Set(
          Object.values(progressMap)
            .filter((p) => p.completed)
            .map((p) => p.lesson_id),
        );
        const flatLessons = chunk.course.modules.flatMap((m) => m.lessons);
        const completedLessons = flatLessons.filter((l) =>
          completedSet.has(l.id),
        ).length;
        const nextUnread = flatLessons.find((l) => !completedSet.has(l.id));
        const review = buildCourseReviewQueue(chunk, state);
        const gradebook = buildCourseGradebook(chunk, state);
        const courseAttempts = state.attempts[enrollment.course_id] ?? [];
        const attemptedQuestionIds = new Set(
          courseAttempts.map((a) => a.question_id),
        );
        const masteredObjectives = Object.values(
          gradebook.objective_evidence,
        ).filter((e) => e.status === "provisional_practice_mastery").length;

        summaries.push({
          course_id: enrollment.course_id,
          completed_lessons: completedLessons,
          total_lessons: flatLessons.length,
          due_cards: review.counts.due,
          new_cards: review.counts.new,
          scheduled_cards: review.counts.due + review.counts.upcoming,
          total_cards:
            review.counts.due + review.counts.new + review.counts.upcoming,
          attempted_questions: attemptedQuestionIds.size,
          total_questions: Object.keys(chunk.questions).length,
          provisional_mastered_objectives: masteredObjectives,
          total_objectives: Object.keys(gradebook.objective_evidence).length,
          next_lesson_id: nextUnread?.id ?? flatLessons[0]?.id ?? null,
          next_lesson_title: nextUnread?.title ?? flatLessons[0]?.title ?? null,
        });
      }
      return { courses: summaries };
    },

    async enroll(courseId: string): Promise<Enrollment> {
      const state = readState();
      requireSession(state);
      const catalog = await loadCatalog();
      const summary = catalog.courses.find((c) => c.id === courseId);
      if (!summary) {
        throw new ApiErrorCtor("Course not found", 404);
      }
      const existing = state.enrollments.find((e) => e.course_id === courseId);
      if (existing) return existing;
      const created: Enrollment = {
        course_id: courseId,
        content_version: summary.version,
        created_at: new Date().toISOString(),
      };
      state.enrollments = [...state.enrollments, created];
      writeState(state);
      return created;
    },

    async upgradeEnrollment(courseId: string): Promise<Enrollment> {
      const state = readState();
      requireSession(state);
      const catalog = await loadCatalog();
      const summary = catalog.courses.find((c) => c.id === courseId);
      if (!summary) {
        throw new ApiErrorCtor("Course not found", 404);
      }
      const updated: Enrollment = {
        course_id: courseId,
        content_version: summary.version,
        created_at: new Date().toISOString(),
      };
      state.enrollments = [
        ...state.enrollments.filter((e) => e.course_id !== courseId),
        updated,
      ];
      writeState(state);
      return updated;
    },

    async assessmentPlan(courseId: string): Promise<AssessmentPlan> {
      const chunk = await loadCourseChunk(courseId);
      return chunk.assessment_plan;
    },

    async gradedAssessment(
      _courseId: string,
      _assessmentId: string,
    ): Promise<GradedAssessment> {
      void _courseId;
      void _assessmentId;
      throw new ApiErrorCtor(
        "Protected graded assessments require the local FastAPI backend.",
        404,
      );
    },

    async practiceAssessment(
      courseId: string,
      assessmentId: string,
    ): Promise<PracticeAssessment> {
      const chunk = await loadCourseChunk(courseId);
      const item = chunk.practice_assessments[assessmentId];
      if (!item) {
        throw new ApiErrorCtor("Practice assessment not found", 404);
      }
      return {
        course_id: item.course_id,
        assessment_id: item.assessment_id,
        title: item.title,
        content_version: item.content_version,
        points: item.points,
        questions: item.question_ids
          .map((qid) => chunk.questions[qid])
          .filter((q): q is Question => Boolean(q)),
      };
    },

    async submitGradedAssessment(
      _id: string,
      _assessmentId: string,
      _responses: Record<string, AssessmentAnswer>,
      _assignmentToken?: string | null,
    ): Promise<GradedSubmission> {
      void _id;
      void _assessmentId;
      void _responses;
      void _assignmentToken;
      throw new ApiErrorCtor(
        "Graded submissions require the local FastAPI backend.",
        501,
      );
    },

    async gradedSubmissions(_id: string): Promise<GradedSubmission[]> {
      void _id;
      return [];
    },

    async requestGradedAppeal(
      _submissionId: string,
      _reason: string,
    ): Promise<GradedSubmissionAppeal> {
      void _submissionId;
      void _reason;
      throw new ApiErrorCtor(
        "Instructor appeals require the local FastAPI backend.",
        501,
      );
    },

    async gradedAppeals(): Promise<GradedSubmissionAppeal[]> {
      return [];
    },

    async instructorGradedAppeals(
      _status = "open",
    ): Promise<InstructorGradedSubmissionAppeal[]> {
      void _status;
      return [];
    },

    async reviewGradedAppeal(
      _appealId: string,
      _decision: "adjusted" | "upheld" | "declined",
      _reviewNote: string,
      _overrideScore?: number,
    ): Promise<InstructorGradedSubmissionAppeal> {
      void _appealId;
      void _decision;
      void _reviewNote;
      void _overrideScore;
      throw new ApiErrorCtor(
        "Instructor review requires the local FastAPI backend.",
        501,
      );
    },

    async progress(courseId: string): Promise<Progress[]> {
      const state = readState();
      if (!state.activeSession) return [];
      return Object.values(state.progress[courseId] ?? {});
    },

    async setProgress(
      courseId: string,
      lessonId: string,
      completed: boolean,
    ): Promise<Progress> {
      const state = readState();
      requireSession(state);
      const entry: Progress = {
        lesson_id: lessonId,
        completed,
        evidence: "learner-marked",
        updated_at: new Date().toISOString(),
      };
      state.progress[courseId] = {
        ...(state.progress[courseId] ?? {}),
        [lessonId]: entry,
      };
      writeState(state);
      return entry;
    },

    async notes(courseId: string): Promise<Note[]> {
      const state = readState();
      if (!state.activeSession) return [];
      return Object.values(state.notes[courseId] ?? {});
    },

    async notebook(
      query: string,
      courseId?: string,
      offset = 0,
    ): Promise<NotebookPage> {
      const state = readState();
      if (!state.activeSession) {
        return { items: [], total: 0, offset, limit: 50 };
      }
      const catalog = await loadCatalog();
      const enrolledSet = new Set(state.enrollments.map((e) => e.course_id));
      const normalizedQ = query.trim().toLowerCase();
      const matches: NotebookNote[] = [];

      for (const [cid, lessonMap] of Object.entries(state.notes)) {
        if (!enrolledSet.has(cid)) continue;
        if (courseId && cid !== courseId) continue;
        const meta = catalog.course_meta[cid];
        const courseTitle = meta?.title ?? cid;
        let lessonTitles: Record<string, string> = {};
        if (Object.keys(lessonMap).length > 0) {
          try {
            const chunk = await loadCourseChunk(cid);
            lessonTitles = Object.fromEntries(
              Object.values(chunk.lessons).map((l) => [l.id, l.title]),
            );
          } catch {
            // Keep lesson IDs as fallback titles.
          }
        }
        for (const note of Object.values(lessonMap)) {
          if (!note.body.trim()) continue;
          if (normalizedQ && !note.body.toLowerCase().includes(normalizedQ)) {
            continue;
          }
          matches.push({
            course_id: cid,
            course_title: courseTitle,
            lesson_id: note.lesson_id,
            lesson_title: lessonTitles[note.lesson_id] ?? note.lesson_id,
            body: note.body,
            updated_at: note.updated_at ?? new Date().toISOString(),
          });
        }
      }

      matches.sort((a, b) => b.updated_at.localeCompare(a.updated_at));
      const limit = 50;
      return {
        items: matches.slice(offset, offset + limit),
        total: matches.length,
        offset,
        limit,
      };
    },

    async saveNote(
      courseId: string,
      lessonId: string,
      body: string,
    ): Promise<Note> {
      const state = readState();
      requireSession(state);
      const entry: Note = {
        lesson_id: lessonId,
        body,
        updated_at: new Date().toISOString(),
      };
      state.notes[courseId] = {
        ...(state.notes[courseId] ?? {}),
        [lessonId]: entry,
      };
      writeState(state);
      return entry;
    },

    async caseDrafts(courseId: string): Promise<CaseDraft[]> {
      const state = readState();
      if (!state.activeSession) return [];
      return Object.values(state.caseDrafts[courseId] ?? {});
    },

    async saveCaseDraft(
      courseId: string,
      caseId: string,
      body: {
        content_version: string;
        case_sha256: string;
        response: string;
        checked_criteria: string[];
        expected_revision: number;
      },
    ): Promise<CaseDraft> {
      const state = readState();
      requireSession(state);
      const chunk = await loadCourseChunk(courseId);
      const study = (chunk.course.case_studies ?? []).find(
        (c) => c.id === caseId,
      );
      if (!study) {
        throw new ApiErrorCtor("Case study not found", 404);
      }
      const existing = state.caseDrafts[courseId]?.[caseId];
      const currentRev = existing?.revision ?? 0;
      if (body.expected_revision !== currentRev) {
        throw new ApiErrorCtor(
          "This draft changed in another tab. Reload to review the latest version.",
          409,
        );
      }
      const saved: CaseDraft = {
        id: existing?.id ?? `draft-${courseId}-${caseId}`,
        course_id: courseId,
        case_id: caseId,
        content_version: body.content_version,
        case_sha256: body.case_sha256,
        case_snapshot: study,
        response: body.response,
        checked_criteria: [...body.checked_criteria],
        revision: currentRev + 1,
        updated_at: new Date().toISOString(),
      };
      state.caseDrafts[courseId] = {
        ...(state.caseDrafts[courseId] ?? {}),
        [caseId]: saved,
      };
      writeState(state);
      return saved;
    },

    async bookmarks(): Promise<string[]> {
      const state = readState();
      if (!state.activeSession) return [];
      return [...state.bookmarks];
    },

    async bookmark(courseId: string, saved: boolean): Promise<void> {
      const state = readState();
      requireSession(state);
      state.bookmarks = saved
        ? Array.from(new Set([...state.bookmarks, courseId]))
        : state.bookmarks.filter((id) => id !== courseId);
      writeState(state);
    },

    async attempt(
      courseId: string,
      questionId: string,
      response: string | number | number[] | Record<string, string>,
      unit?: string,
      _variantToken?: string | null,
    ): Promise<Attempt> {
      void _variantToken;
      const state = readState();
      requireSession(state);
      const chunk = await loadCourseChunk(courseId);
      const key = chunk.grading_keys[questionId];
      if (!key) {
        throw new ApiErrorCtor("Question not found", 404);
      }
      const createdAt = new Date().toISOString();
      const attemptId = `demo-att-${Date.now()}-${Math.random().toString(36).slice(2, 8)}`;
      const graded = gradeStaticAttempt({
        attemptId,
        courseId,
        contentVersion: chunk.course.version,
        key,
        response,
        unit,
        createdAt,
      });
      state.attempts[courseId] = [...(state.attempts[courseId] ?? []), graded];
      writeState(state);
      return graded;
    },

    async attempts(courseId: string): Promise<Attempt[]> {
      const state = readState();
      if (!state.activeSession) return [];
      return [...(state.attempts[courseId] ?? [])];
    },

    async requestAppeal(_attemptId: string, _reason: string): Promise<Appeal> {
      void _attemptId;
      void _reason;
      throw new ApiErrorCtor(
        "Human review appeals require the local FastAPI backend.",
        501,
      );
    },

    async instructorAppeals(_status = "open"): Promise<InstructorAppeal[]> {
      void _status;
      return [];
    },

    async reviewAppeal(
      _appealId: string,
      _decision: "adjusted" | "upheld" | "declined",
      _reviewNote: string,
      _overrideScore?: number,
    ): Promise<InstructorAppeal> {
      void _appealId;
      void _decision;
      void _reviewNote;
      void _overrideScore;
      throw new ApiErrorCtor(
        "Instructor review requires the local FastAPI backend.",
        501,
      );
    },

    async gradebook(courseId: string): Promise<Gradebook> {
      const state = readState();
      requireSession(state);
      const chunk = await loadCourseChunk(courseId);
      return buildCourseGradebook(chunk, state);
    },

    async dailyReviewQueue(options?: {
      courseId?: string;
      courseIds?: string[];
      limit?: number;
      signal?: AbortSignal;
    }): Promise<DailyReviewQueue> {
      const state = readState();
      const limit = options?.limit ?? 50;
      const nowIso = new Date().toISOString();
      if (!state.activeSession || state.enrollments.length === 0) {
        return {
          policy_version: RETRIEVAL_POLICY_VERSION,
          policy: RETRIEVAL_POLICY_SUMMARY,
          generated_at: nowIso,
          counts: { due: 0, new: 0, upcoming: 0 },
          limit,
          due: [],
          new: [],
          limitations:
            "Ratings schedule study timing in this browser and are not practice scores or mastery evidence.",
        };
      }

      const filterIds =
        options?.courseIds && options.courseIds.length > 0
          ? new Set(options.courseIds)
          : options?.courseId
            ? new Set([options.courseId])
            : null;

      const targetEnrollments = state.enrollments.filter(
        (e) => !filterIds || filterIds.has(e.course_id),
      );
      const dueAll: DailyReviewCard[] = [];
      const newAll: DailyReviewCard[] = [];
      let upcomingTotal = 0;

      for (const enrollment of targetEnrollments) {
        const chunk = await loadCourseChunk(enrollment.course_id);
        if (options?.signal?.aborted) {
          throw new DOMException("Aborted", "AbortError");
        }
        const q = buildCourseReviewQueue(chunk, state);
        upcomingTotal += q.counts.upcoming;
        for (const card of q.due) {
          dueAll.push({
            ...card,
            course_id: chunk.course.id,
            course_title: chunk.course.title,
          });
        }
        for (const card of q.new) {
          newAll.push({
            ...card,
            course_id: chunk.course.id,
            course_title: chunk.course.title,
          });
        }
      }

      dueAll.sort((a, b) =>
        (a.schedule?.due_at ?? "").localeCompare(b.schedule?.due_at ?? ""),
      );

      return {
        policy_version: RETRIEVAL_POLICY_VERSION,
        policy: RETRIEVAL_POLICY_SUMMARY,
        generated_at: nowIso,
        counts: {
          due: dueAll.length,
          new: newAll.length,
          upcoming: upcomingTotal,
        },
        limit,
        due: dueAll.slice(0, limit),
        new: newAll.slice(
          0,
          Math.max(0, limit - Math.min(dueAll.length, limit)),
        ),
        limitations:
          "Ratings schedule study timing in this browser and are not practice scores or mastery evidence.",
      };
    },

    async reviewQueue(courseId: string): Promise<ReviewQueue> {
      const state = readState();
      requireSession(state);
      const chunk = await loadCourseChunk(courseId);
      return buildCourseReviewQueue(chunk, state);
    },

    async reviewCard(
      courseId: string,
      cardId: string,
      rating: CardRating,
    ): Promise<CardReviewResult> {
      const state = readState();
      requireSession(state);
      const chunk = await loadCourseChunk(courseId);
      let lessonId = "";
      for (const lesson of Object.values(chunk.lessons)) {
        if (lesson.retrieval_cards.some((c) => c.id === cardId)) {
          lessonId = lesson.id;
          break;
        }
      }
      if (!lessonId) {
        throw new ApiErrorCtor("Retrieval card not found", 404);
      }
      const digest = chunk.card_digests[cardId] ?? cardId;
      const prevMap = state.cardSchedules[courseId] ?? {};
      const prevStored =
        prevMap[cardId]?.card_sha256 === digest ? prevMap[cardId] : undefined;
      const now = new Date();
      const next = nextCardSchedule(prevStored, rating, digest, now);
      state.cardSchedules[courseId] = {
        ...prevMap,
        [cardId]: next,
      };
      writeState(state);
      return {
        card_id: cardId,
        lesson_id: lessonId,
        rating,
        schedule: {
          policy_version: RETRIEVAL_POLICY_VERSION,
          last_rating: next.last_rating,
          review_count: next.review_count,
          repetitions: next.repetitions,
          ease: next.ease,
          interval_days: next.interval_days,
          due_at: next.due_at,
          reviewed_at: next.reviewed_at,
          due: false,
        },
      };
    },

    async exportData(): Promise<unknown> {
      const state = readState();
      return {
        schema_version: "static-demo-learner-export-v1",
        mode: "static-github-pages-demo",
        exported_at: new Date().toISOString(),
        note: "Exported from browser localStorage in Static GitHub Pages Demo mode.",
        ...state,
      };
    },

    async deleteLearner(): Promise<void> {
      const cleared: StaticDemoState = {
        ...defaultState(),
        activeSession: false,
      };
      writeState(cleared);
      try {
        window.localStorage.removeItem(STATIC_DEMO_STORAGE_KEY);
      } catch {
        // Ignore storage restrictions.
      }
    },
  };
}
