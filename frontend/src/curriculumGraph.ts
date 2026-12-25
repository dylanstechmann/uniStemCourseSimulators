import type {
  CourseSummary,
  CurriculumMap,
  CurriculumNode,
  DegreeTrack,
} from "./types";

type TrackGroupKind = "mission" | "discipline";
type TrackStageName = "Foundation" | "Core" | "Advanced";

export const FALLBACK_MISSION_TRACK_IDS: ReadonlySet<string> = new Set([
  "track-foundational-stem-engineering-core",
  "track-regenerative-medicine-bioengineering",
  "track-autonomous-labs-robotics",
  "track-lab-facilities-energy-nuclear-materials",
]);

export function getTrackGroup(track: DegreeTrack): TrackGroupKind {
  if (track.track_group === "mission" || track.track_group === "discipline") {
    return track.track_group;
  }
  return FALLBACK_MISSION_TRACK_IDS.has(track.id) ? "mission" : "discipline";
}

export function getTrackStages(
  track: DegreeTrack,
): { stage: TrackStageName; ids: string[] }[] {
  return [
    { stage: "Foundation", ids: track.foundation_course_ids },
    { stage: "Core", ids: track.core_course_ids },
    { stage: "Advanced", ids: track.advanced_or_queued_course_ids },
  ];
}

export function getTrackCourseIds(track: DegreeTrack): string[] {
  const seen = new Set<string>();
  const ordered: string[] = [];
  for (const { ids } of getTrackStages(track)) {
    for (const id of ids) {
      if (!seen.has(id)) {
        seen.add(id);
        ordered.push(id);
      }
    }
  }
  return ordered;
}

export function getTracksForCourse(
  curriculum: CurriculumMap | null | undefined,
  courseId: string,
): { track: DegreeTrack; stage: TrackStageName }[] {
  const tracks = curriculum?.degree_tracks ?? [];
  const matches: { track: DegreeTrack; stage: TrackStageName }[] = [];
  for (const track of tracks) {
    const matchedStage = getTrackStages(track).find(({ ids }) =>
      ids.includes(courseId),
    );
    if (matchedStage) {
      matches.push({ track, stage: matchedStage.stage });
    }
  }
  return matches;
}

export function isAuthoredCurriculumNode(
  node: CurriculumNode | undefined,
  courseSummary?: CourseSummary,
): boolean {
  if (node) {
    return Boolean(node.package_id) || node.maturity !== "catalog-only";
  }
  return Boolean(courseSummary && courseSummary.maturity !== "catalog-only");
}

export function getDownstreamUnlocks(
  curriculum: CurriculumMap | null | undefined,
  courseId: string,
): { requiredBy: CurriculumNode[]; recommendedBy: CurriculumNode[] } {
  const nodes = curriculum?.nodes ?? [];
  const requiredBy: CurriculumNode[] = [];
  const recommendedBy: CurriculumNode[] = [];

  for (const node of nodes) {
    if (node.id === courseId) continue;
    if (!isAuthoredCurriculumNode(node)) continue;

    const requiredIds = node.prerequisites?.course_ids ?? [];
    const recommendedIds = node.prerequisites?.recommended_course_ids ?? [];
    if (requiredIds.includes(courseId)) {
      requiredBy.push(node);
    } else if (recommendedIds.includes(courseId)) {
      recommendedBy.push(node);
    }
  }

  const byTitle = (a: CurriculumNode, b: CurriculumNode) =>
    a.title.localeCompare(b.title) || a.id.localeCompare(b.id);
  requiredBy.sort(byTitle);
  recommendedBy.sort(byTitle);

  return { requiredBy, recommendedBy };
}

export function isPrerequisitesEnrolled(
  node: CurriculumNode | undefined,
  enrolledIds: ReadonlySet<string>,
): boolean {
  return (node?.prerequisites?.course_ids ?? []).every((id) =>
    enrolledIds.has(id),
  );
}
