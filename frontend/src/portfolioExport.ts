import { downloadTextFile } from "./downloadFile";
import type {
  CourseSummary,
  DegreeTrack,
  Enrollment,
  LearningCourseSummary,
} from "./types";

export interface StudyPortfolioExportInput {
  courses: CourseSummary[];
  enrollments: Enrollment[];
  learningSummary?: Record<string, LearningCourseSummary>;
  summaryUnavailable?: boolean;
  bookmarks: string[];
  pinnedTrackIds?: readonly string[];
  degreeTracks?: readonly DegreeTrack[];
  generatedAt?: string;
}

const PORTFOLIO_DISCLAIMER =
  "Self-study portfolio for a personal learning project. It is not an academic transcript, certificate, or evidence of course credit; practice and objective indicators are provisional and ungraded.";

function oneLine(raw: string): string {
  return raw.replace(/[\r\n\t]+/g, " ").trim();
}

function sanitizeFilenameBase(raw: string, fallback: string): string {
  return (
    raw.replace(/[^a-zA-Z0-9._-]+/g, "-").replace(/^[.-]+|[.-]+$/g, "") ||
    fallback
  );
}

function formatGeneratedAt(raw: string): string {
  const parsed = new Date(raw);
  if (Number.isNaN(parsed.getTime())) return raw;
  return parsed.toISOString().replace(/\.\d{3}Z$/, "Z");
}

function plural(count: number, singular: string, pluralForm?: string) {
  return count === 1 ? singular : (pluralForm ?? `${singular}s`);
}

export function buildStudyPortfolioMarkdown({
  courses,
  enrollments,
  learningSummary = {},
  summaryUnavailable = false,
  bookmarks,
  pinnedTrackIds = [],
  degreeTracks = [],
  generatedAt = new Date().toISOString(),
}: StudyPortfolioExportInput): string {
  const courseById = new Map(courses.map((course) => [course.id, course]));
  const enrolledEntries = enrollments
    .map((enrollment) => {
      const course = courseById.get(enrollment.course_id);
      return course ? { course, enrollment } : null;
    })
    .filter(
      (entry): entry is { course: CourseSummary; enrollment: Enrollment } =>
        entry !== null,
    );
  const enrolledIds = new Set(enrollments.map((item) => item.course_id));
  const bookmarkedForLater = courses.filter(
    (course) => bookmarks.includes(course.id) && !enrolledIds.has(course.id),
  );
  const pinnedTrackIdSet = new Set(pinnedTrackIds);
  const pinnedTracks = degreeTracks.filter((track) =>
    pinnedTrackIdSet.has(track.id),
  );

  const lines: string[] = [
    "# uniStemCourseSimulators — Study Portfolio",
    "",
    `- **Generated:** ${formatGeneratedAt(generatedAt)}`,
    `- **Enrolled courses:** ${enrolledEntries.length}`,
    `- **Bookmarked courses:** ${bookmarks.length}`,
    `- **Pinned target tracks:** ${pinnedTracks.length}`,
    "",
    `> **Self-study notice:** ${PORTFOLIO_DISCLAIMER}`,
    "",
    "## Study goal and target tracks",
    "",
  ];

  if (pinnedTracks.length === 0) {
    lines.push(
      "- _No degree track is pinned. Pin a self-study target track from My learning or the course catalog to record a study goal here._",
      "",
    );
  } else {
    for (const track of pinnedTracks) {
      lines.push(
        `### ${oneLine(track.title)}`,
        "",
        `- **Track ID:** \`${oneLine(track.id)}\``,
        `- **Goal:** ${oneLine(track.goal)}`,
        `- **Position:** Foundation ${track.foundation_course_ids.length} · Core ${track.core_course_ids.length} · Advanced ${track.advanced_or_queued_course_ids.length} listed courses`,
        "",
      );
    }
  }

  lines.push("## Enrolled courses", "");
  if (enrolledEntries.length === 0) {
    lines.push("- _No enrollments yet._", "");
  }
  for (const { course, enrollment } of enrolledEntries) {
    const summary = learningSummary[course.id];
    const updateAvailable = enrollment.content_version !== course.version;
    lines.push(`### ${oneLine(course.title)} (\`${oneLine(course.id)}\`)`, "");
    lines.push(
      `- **Domain / level:** ${oneLine(course.domain)} · ${oneLine(course.level)}`,
      `- **Enrollment:** content v${oneLine(enrollment.content_version)} · ${updateAvailable ? `update available (v${oneLine(course.version)})` : "current"}`,
    );
    if (!summary) {
      lines.push(
        summaryUnavailable
          ? "- **Progress:** per-course reading and review counts are temporarily unavailable."
          : "- **Progress:** no learning summary has been recorded for this course yet.",
      );
    } else {
      const lessonPct =
        summary.total_lessons > 0
          ? Math.round(
              (summary.completed_lessons / summary.total_lessons) * 100,
            )
          : 0;
      lines.push(
        `- **Reading progress:** ${summary.completed_lessons} / ${summary.total_lessons} lessons marked read (${lessonPct}%)`,
      );
      if (summary.total_cards > 0) {
        lines.push(
          `- **Retrieval cards:** ${summary.due_cards} due · ${summary.new_cards} not yet reviewed · ${summary.scheduled_cards} scheduled later · ${summary.total_cards} total`,
        );
      } else {
        lines.push(
          "- **Retrieval cards:** none published for this course yet.",
        );
      }
      lines.push(
        `- **Practice attempts:** ${summary.attempted_questions} / ${summary.total_questions} practice items attempted`,
      );
      if ((summary.total_objectives ?? 0) > 0) {
        lines.push(
          `- **Objective practice indicators (provisional):** ${summary.provisional_mastered_objectives ?? 0} / ${summary.total_objectives} met`,
        );
      }
      lines.push(
        summary.next_lesson_id && summary.next_lesson_title
          ? `- **Next lesson:** ${oneLine(summary.next_lesson_title)} (\`${oneLine(summary.next_lesson_id)}\`)`
          : "- **Next lesson:** all available lessons are marked read",
      );
    }
    if (bookmarks.includes(course.id)) {
      lines.push("- **Bookmarked:** yes");
    }
    lines.push("");
  }

  lines.push("## Bookmarked for later", "");
  if (bookmarkedForLater.length === 0) {
    lines.push("- _No bookmarked courses outside current enrollments._", "");
  } else {
    for (const course of bookmarkedForLater) {
      lines.push(
        `- ${oneLine(course.title)} (\`${oneLine(course.id)}\`) · ${oneLine(course.domain)} · ${oneLine(course.level)}`,
      );
    }
    lines.push("");
  }

  const totalDue = enrolledEntries.reduce(
    (sum, { course }) => sum + (learningSummary[course.id]?.due_cards ?? 0),
    0,
  );
  lines.push(
    "## Data notes",
    "",
    `- Review counts mark ${plural(totalDue, "card")} due across enrolled courses at export time and change as you review.`,
    "- Practice attempts and objective indicators are formative study feedback; they are not a grade, mastery certification, or credit.",
    "- Pinned target tracks are stored only in this browser and are excluded from server-side learner exports.",
  );

  return `${lines.join("\n").trimEnd()}\n`;
}

export function downloadStudyPortfolioMarkdown(
  markdown: string,
  filenameBase = "uniStemCourseSimulators-study-portfolio",
): boolean {
  const safeBase = sanitizeFilenameBase(
    filenameBase,
    "uniStemCourseSimulators-study-portfolio",
  );
  return downloadTextFile(
    `${safeBase}.md`,
    markdown,
    "text/markdown;charset=utf-8",
    "Failed to download study portfolio Markdown:",
  );
}
