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

  // 1. Collect all reachable prerequisite ancestors (excluding courseId and dangling IDs)
  const reachable = new Set<string>();
  const minDist = new Map<string, number>([[courseId, 0]]);
  const bfsQueue: string[] = [courseId];

  for (let head = 0; head < bfsQueue.length; head += 1) {
    const currentId = bfsQueue[head];
    const currentNode = nodeById.get(currentId);
    const currentDist = minDist.get(currentId) ?? 0;
    for (const prereqId of currentNode?.prerequisites?.course_ids ?? []) {
      if (prereqId === courseId || !nodeById.has(prereqId)) continue;
      if (!reachable.has(prereqId)) {
        reachable.add(prereqId);
        minDist.set(prereqId, currentDist + 1);
        bfsQueue.push(prereqId);
      }
    }
  }

  if (reachable.size === 0) return [];

  // 2. Build deduplicated induced subgraph over {courseId} U reachable
  const subgraphIds = [courseId, ...reachable];
  const adjacency = new Map<string, string[]>();
  const inDegree = new Map<string, number>();
  for (const id of subgraphIds) {
    adjacency.set(id, []);
    inDegree.set(id, 0);
  }

  for (const id of subgraphIds) {
    const node = nodeById.get(id);
    const uniqueTargets = new Set<string>();
    for (const prereqId of node?.prerequisites?.course_ids ?? []) {
      if (
        prereqId === courseId ||
        prereqId === id ||
        !reachable.has(prereqId)
      ) {
        continue;
      }
      if (!uniqueTargets.has(prereqId)) {
        uniqueTargets.add(prereqId);
        adjacency.get(id)!.push(prereqId);
        inDegree.set(prereqId, (inDegree.get(prereqId) ?? 0) + 1);
      }
    }
  }

  // 3. Longest-path depth via Kahn topological relaxation, breaking cycles deterministically
  const depth = new Map<string, number>([[courseId, 0]]);
  const processed = new Set<string>();
  const ready: string[] = [courseId];

  const relax = (sourceId: string) => {
    processed.add(sourceId);
    const sourceDepth = depth.get(sourceId) ?? 0;
    for (const targetId of adjacency.get(sourceId) ?? []) {
      if (processed.has(targetId)) continue;
      const candidateDepth = sourceDepth + 1;
      if (candidateDepth > (depth.get(targetId) ?? 0)) {
        depth.set(targetId, candidateDepth);
      }
      const nextInDegree = (inDegree.get(targetId) ?? 0) - 1;
      inDegree.set(targetId, nextInDegree);
      if (nextInDegree === 0) {
        ready.push(targetId);
      }
    }
  };

  let readyHead = 0;
  while (processed.size < subgraphIds.length) {
    while (readyHead < ready.length) {
      const nextId = ready[readyHead++];
      if (!processed.has(nextId)) {
        relax(nextId);
      }
    }

    if (processed.size >= subgraphIds.length) break;

    // Cycle detected among remaining reachable nodes: pick shallowest discovered frontier node
    let bestId: string | null = null;
    let bestDepth = Number.POSITIVE_INFINITY;
    let bestMinDist = Number.POSITIVE_INFINITY;
    let bestIndex = Number.POSITIVE_INFINITY;

    for (const candidateId of reachable) {
      if (processed.has(candidateId)) continue;
      const candidateDepth = depth.get(candidateId);
      if (candidateDepth === undefined) continue;
      const candidateMinDist =
        minDist.get(candidateId) ?? Number.POSITIVE_INFINITY;
      const candidateIndex =
        indexById.get(candidateId) ?? Number.POSITIVE_INFINITY;
      if (
        candidateDepth < bestDepth ||
        (candidateDepth === bestDepth && candidateMinDist < bestMinDist) ||
        (candidateDepth === bestDepth &&
          candidateMinDist === bestMinDist &&
          candidateIndex < bestIndex)
      ) {
        bestId = candidateId;
        bestDepth = candidateDepth;
        bestMinDist = candidateMinDist;
        bestIndex = candidateIndex;
      }
    }

    if (bestId === null) break;
    relax(bestId);
  }

  // 4. Group by depth (highest-depth foundations first down to depth 1) in catalog order
  const byDepth = new Map<number, string[]>();
  for (const id of reachable) {
    const nodeDepth = depth.get(id) ?? minDist.get(id) ?? 1;
    const bucket = byDepth.get(nodeDepth);
    if (bucket) {
      bucket.push(id);
    } else {
      byDepth.set(nodeDepth, [id]);
    }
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
