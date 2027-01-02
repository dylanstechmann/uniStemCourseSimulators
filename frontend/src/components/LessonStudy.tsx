import { useMemo, useState } from "react";
import { errorMessage } from "../api";
import { benchProtocolsForCourse } from "../benchCatalog";
import { prefersReducedMotion } from "../motion";
import { studyToolsForCourse } from "../studyToolCatalog";
import type {
  Appeal,
  Attempt,
  CardRating,
  CardReviewResult,
  CardSchedule,
  Lesson,
  Note,
  Source,
} from "../types";
import { Assessment } from "./Assessment";
import { CardRatingControls } from "./CardRatingControls";
import { extractLessonHeadings, MarkdownReader } from "./MarkdownReader";
import { LessonNotes } from "./LessonNotes";

export interface LessonSequenceLink {
  id: string;
  title: string;
  href: string;
}

function jumpToSection(targetId: string) {
  const element = document.getElementById(targetId);
  if (!element) return;
  element.scrollIntoView?.({
    behavior: prefersReducedMotion() ? "auto" : "smooth",
  });
  element.focus?.({ preventScroll: true });
}

function lessonSectionIds(lessonId: string) {
  const sectionPrefix = `lesson-${lessonId.replace(/[^a-zA-Z0-9_-]+/g, "-")}`;
  return {
    headingIdPrefix: `${sectionPrefix}-h`,
    workedExampleId: `${sectionPrefix}-worked-example`,
    retrievalPracticeId: `${sectionPrefix}-retrieval-practice`,
    practiceChecksId: `${sectionPrefix}-practice-checks`,
    privateNoteId: `${sectionPrefix}-private-note`,
  };
}

export function LessonToc({ lesson }: { lesson: Lesson }) {
  const {
    headingIdPrefix,
    workedExampleId,
    retrievalPracticeId,
    practiceChecksId,
    privateNoteId,
  } = lessonSectionIds(lesson.id);

  const markdownHeadings = useMemo(
    () => extractLessonHeadings(lesson.markdown, headingIdPrefix),
    [lesson.markdown, headingIdPrefix],
  );

  const jumpTargets = useMemo(() => {
    const items: { id: string; label: string }[] = markdownHeadings.map(
      (heading) => ({
        id: heading.id,
        label: heading.text,
      }),
    );
    if (lesson.worked_example) {
      items.push({ id: workedExampleId, label: "Worked example" });
    }
    if (lesson.retrieval_cards.length > 0) {
      items.push({ id: retrievalPracticeId, label: "Retrieval practice" });
    }
    if (lesson.questions.length > 0) {
      items.push({ id: practiceChecksId, label: "Practice checks" });
    }
    items.push({ id: privateNoteId, label: "Private note" });
    return items;
  }, [
    markdownHeadings,
    lesson.worked_example,
    lesson.retrieval_cards.length,
    lesson.questions.length,
    workedExampleId,
    retrievalPracticeId,
    practiceChecksId,
    privateNoteId,
  ]);

  if (jumpTargets.length < 2) return null;

  return (
    <nav className="lesson-toc" aria-label="On this page">
      <span className="lesson-toc-title">On this page</span>
      <ul className="lesson-toc-list">
        {jumpTargets.map((target) => (
          <li key={target.id}>
            <button
              type="button"
              className="lesson-toc-button"
              onClick={() => jumpToSection(target.id)}
            >
              {target.label}
            </button>
          </li>
        ))}
      </ul>
    </nav>
  );
}

export function LessonStudy({
  courseId,
  contentVersion,
  lesson,
  enabled,
  disabledMessage,
  note,
  completed,
  attempts,
  sources,
  onAttempt,
  onAppeal,
  onSaveNote,
  onProgress,
  cardSchedules = {},
  onRateCard,
  previousLesson,
  nextLesson,
  showToc = true,
}: {
  courseId?: string;
  contentVersion?: string;
  lesson: Lesson;
  enabled: boolean;
  disabledMessage?: string;
  note?: Note;
  completed: boolean;
  attempts: Attempt[];
  sources: Source[];
  onAttempt: (
    question: string,
    response: string | number | number[] | Record<string, string>,
    unit?: string,
    variantToken?: string | null,
  ) => Promise<Attempt>;
  onAppeal: (attemptId: string, reason: string) => Promise<Appeal>;
  onSaveNote: (body: string) => Promise<void>;
  onProgress: (completed: boolean) => Promise<void>;
  cardSchedules?: Record<string, CardSchedule | null>;
  onRateCard?: (
    cardId: string,
    rating: CardRating,
  ) => Promise<CardReviewResult>;
  previousLesson?: LessonSequenceLink;
  nextLesson?: LessonSequenceLink;
  showToc?: boolean;
}) {
  const [status, setStatus] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  const pairedTools = useMemo(
    () => (courseId ? studyToolsForCourse(courseId) : []),
    [courseId],
  );
  const pairedBench = useMemo(
    () => (courseId ? benchProtocolsForCourse(courseId) : []),
    [courseId],
  );
  const hasPairedTools = pairedTools.length > 0;
  const hasPairedBench = pairedBench.length > 0;
  const pairedStripLabel =
    hasPairedTools && hasPairedBench
      ? "Paired calculators & bench labs"
      : hasPairedTools
        ? "Paired calculators"
        : "Paired bench labs";
  const pairedStripAriaLabel =
    hasPairedTools && hasPairedBench
      ? "Paired calculators and bench labs"
      : hasPairedTools
        ? "Paired calculators"
        : "Paired bench labs";

  const {
    headingIdPrefix,
    workedExampleId,
    retrievalPracticeId,
    practiceChecksId,
    privateNoteId,
  } = lessonSectionIds(lesson.id);

  async function markRead() {
    setBusy(true);
    setError("");
    try {
      await onProgress(!completed);
      setStatus(
        completed
          ? "Reading mark removed."
          : "Lesson marked as read. This is a self-report, not mastery.",
      );
    } catch (error) {
      setError(errorMessage(error));
    } finally {
      setBusy(false);
    }
  }
  return (
    <>
      <article className="card lesson-reader">
        <span className="eyebrow">Lesson · original content</span>
        <h2>{lesson.title}</h2>
        {showToc && <LessonToc lesson={lesson} />}
        <MarkdownReader headingIdPrefix={headingIdPrefix}>
          {lesson.markdown}
        </MarkdownReader>
        {lesson.worked_example && (
          <section
            id={workedExampleId}
            tabIndex={-1}
            className="worked-example"
          >
            <h3>Worked example</h3>
            <MarkdownReader>{lesson.worked_example}</MarkdownReader>
          </section>
        )}
        {lesson.retrieval_cards.length > 0 && (
          <section
            id={retrievalPracticeId}
            tabIndex={-1}
            className="retrieval-practice"
            aria-label="Retrieval practice"
          >
            <h3>Retrieval practice · self-assessment</h3>
            <p className="muted">
              Try to recall the answer before revealing it. These cards are
              practice and do not affect your grade.
              {onRateCard &&
                " Your self-ratings schedule each card in the course review queue."}
            </p>
            <ol>
              {lesson.retrieval_cards.map((card) => (
                <li key={card.id}>
                  <h4>{card.front}</h4>
                  <details aria-label={`Answer for card ${card.id}`}>
                    <summary>Reveal answer</summary>
                    <MarkdownReader>{card.back}</MarkdownReader>
                    {onRateCard && (
                      <CardRatingControls
                        cardId={card.id}
                        schedule={cardSchedules[card.id]}
                        enabled={enabled}
                        onRate={(rating) => onRateCard(card.id, rating)}
                      />
                    )}
                  </details>
                </li>
              ))}
            </ol>
          </section>
        )}
        <section className="sources">
          <h3>Source alignment references</h3>
          <ul>
            {lesson.source_ids.map((id) => {
              const source = sources.find((item) => item.id === id);
              return (
                <li key={id}>
                  {source ? (
                    <a href={source.url} rel="noreferrer" target="_blank">
                      {source.title}{" "}
                      <span className="sr-only">(opens in a new tab)</span>
                    </a>
                  ) : (
                    <span>{id}</span>
                  )}
                </li>
              );
            })}
          </ul>
          <p className="muted">
            Sources are scope comparators. They do not establish equivalent
            content depth or institutional endorsement.
          </p>
        </section>
        {courseId && (hasPairedTools || hasPairedBench) && (
          <aside
            className="lesson-paired-strip"
            aria-label={pairedStripAriaLabel}
          >
            <span className="lesson-paired-label">{pairedStripLabel}</span>
            <div className="lesson-paired-links">
              {hasPairedTools && (
                <a
                  className="lesson-paired-link"
                  href={`#/tools?course=${encodeURIComponent(courseId)}`}
                >
                  Study tools ({pairedTools.length})
                </a>
              )}
              {hasPairedBench && (
                <a
                  className="lesson-paired-link"
                  href={`#/bench?course=${encodeURIComponent(courseId)}`}
                >
                  Bench labs ({pairedBench.length})
                </a>
              )}
            </div>
          </aside>
        )}
        <button type="button" onClick={markRead} disabled={!enabled || busy}>
          {completed ? "Marked as read — undo" : "Mark as read"}
        </button>
        <p className="muted">
          Reading progress is learner-marked and separate from practice results.
        </p>
        {status && <p role="status">{status}</p>}
        {error && (
          <p role="alert" className="error">
            {error}
          </p>
        )}
      </article>
      {lesson.questions.length > 0 && (
        <div
          id={practiceChecksId}
          tabIndex={-1}
          className="lesson-practice-checks"
        >
          {lesson.questions.map((question) => (
            <Assessment
              key={question.id}
              question={question}
              enabled={enabled}
              disabledMessage={disabledMessage}
              previousAttempt={[...attempts]
                .reverse()
                .find(
                  (attempt) =>
                    attempt.question_id === question.id &&
                    (!contentVersion ||
                      attempt.content_version === contentVersion) &&
                    (attempt.response.variant_id ?? null) ===
                      (question.variant_id ?? null),
                )}
              onSubmit={(response, unit, variantToken) =>
                onAttempt(question.id, response, unit, variantToken)
              }
              onAppeal={onAppeal}
            />
          ))}
        </div>
      )}
      <div id={privateNoteId} tabIndex={-1}>
        <LessonNotes
          key={lesson.id}
          note={note}
          enabled={enabled}
          disabledMessage={disabledMessage}
          onSave={onSaveNote}
        />
      </div>
      {(previousLesson || nextLesson) && (
        <nav className="lesson-sequence card" aria-label="Lesson sequence">
          {previousLesson ? (
            <a
              className="lesson-sequence-link lesson-sequence-prev"
              href={previousLesson.href}
            >
              <span className="lesson-sequence-dir">Previous lesson</span>
              <span className="lesson-sequence-title">
                {previousLesson.title}
              </span>
            </a>
          ) : (
            <span aria-hidden="true" />
          )}
          {nextLesson ? (
            <a
              className="lesson-sequence-link lesson-sequence-next"
              href={nextLesson.href}
            >
              <span className="lesson-sequence-dir">Next lesson</span>
              <span className="lesson-sequence-title">{nextLesson.title}</span>
            </a>
          ) : null}
        </nav>
      )}
    </>
  );
}
