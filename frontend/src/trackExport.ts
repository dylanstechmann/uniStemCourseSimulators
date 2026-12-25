import type { BenchProtocolMeta } from "./benchCatalog";
import type { StudyToolMeta } from "./studyToolCatalog";
import type { CurriculumNode, DegreeTrack } from "./types";

export interface TrackStudyPlanExportInput {
  track: DegreeTrack;
  nodesById: ReadonlyMap<string, CurriculumNode>;
  enrolledCourseIds: ReadonlySet<string> | readonly string[];
  studyTools: readonly Pick<
    StudyToolMeta,
    "id" | "title" | "description" | "courseIds"
  >[];
  benchProtocols: readonly Pick<
    BenchProtocolMeta,
    "id" | "title" | "courseIds"
  >[];
}

const DEFAULT_DISCLAIMER =
  "Self-study planning track only; not an academic degree, certificate, or transferable credit.";

export function buildTrackStudyPlanMarkdown({
  track,
  nodesById,
  enrolledCourseIds,
  studyTools,
  benchProtocols,
}: TrackStudyPlanExportInput): string {
  const enrolledSet =
    enrolledCourseIds instanceof Set
      ? enrolledCourseIds
      : new Set(enrolledCourseIds);

  const allTrackCourseIds = [
    ...track.foundation_course_ids,
    ...track.core_course_ids,
    ...track.advanced_or_queued_course_ids,
  ];
  const trackCourseIdSet = new Set(allTrackCourseIds);
  const enrolledCount = allTrackCourseIds.filter((id) =>
    enrolledSet.has(id),
  ).length;
  const disclaimer =
    track.non_credential_disclaimer.trim() || DEFAULT_DISCLAIMER;

  const lines: string[] = [
    `# ${track.title} — Self-Study Plan`,
    "",
    `> **Self-study notice:** ${disclaimer}`,
    "",
    `- **Goal:** ${track.goal}`,
    `- **Enrollment progress:** ${enrolledCount} of ${allTrackCourseIds.length} courses enrolled (\`[x]\` = enrolled)`,
    "",
  ];

  const stages: { heading: string; ids: string[] }[] = [
    { heading: "Foundation", ids: track.foundation_course_ids },
    { heading: "Core", ids: track.core_course_ids },
    { heading: "Advanced", ids: track.advanced_or_queued_course_ids },
  ];

  for (const stage of stages) {
    lines.push(`## ${stage.heading}`, "");
    if (stage.ids.length === 0) {
      lines.push("- _No courses listed in this stage._", "");
      continue;
    }
    for (const courseId of stage.ids) {
      const node = nodesById.get(courseId);
      const check = enrolledSet.has(courseId) ? "x" : " ";
      const title = node?.title ?? courseId;
      const meta = [courseId, node?.domain, node?.level]
        .filter(Boolean)
        .join(" · ");
      const prereqTitles = (node?.prerequisites.course_ids ?? []).map(
        (prereqId) => nodesById.get(prereqId)?.title ?? prereqId,
      );
      const prereqSuffix =
        prereqTitles.length > 0
          ? ` — Prerequisites: ${prereqTitles.join(", ")}`
          : "";
      lines.push(`- [${check}] ${title} (${meta})${prereqSuffix}`);
    }
    lines.push("");
  }

  const matchingTools = studyTools.filter((tool) =>
    tool.courseIds.some((id) => trackCourseIdSet.has(id)),
  );
  lines.push("## Linked Study Tools", "");
  if (matchingTools.length === 0) {
    lines.push("- _No linked study tools._", "");
  } else {
    for (const tool of matchingTools) {
      lines.push(`- ${tool.title} (\`${tool.id}\`) — ${tool.description}`);
    }
    lines.push("");
  }

  const matchingBench = benchProtocols.filter((protocol) =>
    protocol.courseIds.some((id) => trackCourseIdSet.has(id)),
  );
  lines.push("## Linked Bench Practice Labs", "");
  if (matchingBench.length === 0) {
    lines.push("- _No linked bench practice labs._", "");
  } else {
    for (const protocol of matchingBench) {
      lines.push(`- ${protocol.title} (\`${protocol.id}\`)`);
    }
    lines.push("");
  }

  lines.push("## Open-Source & Cost-Reducing Hands-On Projects", "");
  if (track.hands_on_projects.length === 0) {
    lines.push("- _No hands-on projects listed._", "");
  } else {
    for (const project of track.hands_on_projects) {
      const linkedCourseLabels = project.course_ids.map(
        (courseId) => nodesById.get(courseId)?.title ?? courseId,
      );
      lines.push(
        `### ${project.title}`,
        "",
        project.summary,
        "",
        `- **Cost & sourcing focus:** ${project.cost_and_sourcing_focus}`,
        `- **Linked courses:** ${
          linkedCourseLabels.length > 0
            ? linkedCourseLabels.join(", ")
            : "None listed"
        }`,
        "",
      );
    }
  }

  return `${lines.join("\n").trimEnd()}\n`;
}

export function downloadTrackStudyPlanMarkdown(
  track: Pick<DegreeTrack, "id">,
  markdown: string,
): boolean {
  if (
    typeof document === "undefined" ||
    typeof Blob === "undefined" ||
    typeof URL === "undefined" ||
    typeof URL.createObjectURL !== "function"
  ) {
    return false;
  }

  let link: HTMLAnchorElement | null = null;
  let objectUrl = "";
  let succeeded = false;
  try {
    const blob = new Blob([markdown], {
      type: "text/markdown;charset=utf-8",
    });
    objectUrl = URL.createObjectURL(blob);
    link = document.createElement("a");
    link.href = objectUrl;
    const safeId =
      track.id.replace(/[^a-zA-Z0-9._-]+/g, "-").replace(/^-+|-+$/g, "") ||
      "degree-track";
    link.download = `${safeId}-study-plan.md`;
    document.body.append(link);
    link.click();
    succeeded = true;
    return true;
  } catch (error) {
    console.warn("Failed to download track study plan Markdown:", error);
    if (objectUrl && typeof URL.revokeObjectURL === "function") {
      try {
        URL.revokeObjectURL(objectUrl);
      } catch {
        // Ignore teardown error from synthetic URL implementations.
      }
    }
    return false;
  } finally {
    link?.remove();
    if (succeeded && objectUrl && typeof URL.revokeObjectURL === "function") {
      const urlToRevoke = objectUrl;
      const revoke = () => {
        try {
          URL.revokeObjectURL(urlToRevoke);
        } catch {
          // Ignore teardown error from synthetic URL implementations.
        }
      };
      if (typeof setTimeout === "function") {
        setTimeout(revoke, 10_000);
      } else {
        revoke();
      }
    }
  }
}
