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

export interface PrerequisiteTier {
  depth: number;
  courseIds: string[];
}

export function computePrerequisiteClosure(
  courseId: string,
  nodes: CurriculumNode[],
): PrerequisiteTier[] {
  const nodeById = new Map<string, CurriculumNode>();
  const indexById = new Map<string, number>();
  nodes.forEach((node, index) => {
    if (!nodeById.has(node.id)) {
      nodeById.set(node.id, node);
      indexById.set(node.id, index);
    }
  });
  if (!nodeById.has(courseId)) return [];

  // 1. Single DFS collects reachable ancestors and prunes cycle-closing back-edges
  //    so the resulting reachable subgraph is guaranteed to be a DAG.
  const visited = new Set<string>();
  const visiting = new Set<string>();
  const adjacency = new Map<string, string[]>();
  const inDegree = new Map<string, number>();

  function dfs(id: string) {
    visited.add(id);
    visiting.add(id);
    const targets: string[] = [];
    const seenTargets = new Set<string>();

    for (const prereqId of nodeById.get(id)?.prerequisites?.course_ids ?? []) {
      if (
        prereqId === courseId ||
        prereqId === id ||
        !nodeById.has(prereqId) ||
        seenTargets.has(prereqId)
      ) {
        continue;
      }
      seenTargets.add(prereqId);
      if (visiting.has(prereqId)) {
        continue;
      }
      targets.push(prereqId);
      inDegree.set(prereqId, (inDegree.get(prereqId) ?? 0) + 1);
      if (!visited.has(prereqId)) {
        dfs(prereqId);
      }
    }

    adjacency.set(id, targets);
    visiting.delete(id);
  }

  dfs(courseId);

  if (visited.size <= 1) return [];

  // 2. Standard Kahn's longest-path relaxation on the cycle-free reachable DAG
  const depth = new Map<string, number>([[courseId, 0]]);
  const ready = [courseId];
  for (let head = 0; head < ready.length; head += 1) {
    const id = ready[head];
    const nextDepth = (depth.get(id) ?? 0) + 1;
    for (const targetId of adjacency.get(id) ?? []) {
      if (nextDepth > (depth.get(targetId) ?? 0)) {
        depth.set(targetId, nextDepth);
      }
      const remaining = (inDegree.get(targetId) ?? 0) - 1;
      inDegree.set(targetId, remaining);
      if (remaining === 0) ready.push(targetId);
    }
  }

  // 3. Group by depth (deepest foundations first) preserving catalog order within tiers
  const byDepth = new Map<number, string[]>();
  for (const [id, nodeDepth] of depth) {
    if (id === courseId) continue;
    const bucket = byDepth.get(nodeDepth);
    if (bucket) bucket.push(id);
    else byDepth.set(nodeDepth, [id]);
  }

  return [...byDepth.entries()]
    .sort((a, b) => b[0] - a[0])
    .map(([tierDepth, courseIds]) => ({
      depth: tierDepth,
      courseIds: courseIds.sort(
        (a, b) => (indexById.get(a) ?? 0) - (indexById.get(b) ?? 0),
      ),
    }));
}

export function isPrerequisitesEnrolled(
  node: CurriculumNode | undefined,
  enrolledIds: ReadonlySet<string>,
): boolean {
  return (node?.prerequisites?.course_ids ?? []).every((id) =>
    enrolledIds.has(id),
  );
}
